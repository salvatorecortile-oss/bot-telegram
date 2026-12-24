//+------------------------------------------------------------------+
//|                                              GoldTitan3_EA.mq5   |
//|  3 strategie su XAUUSD M15: Fair Value Gap, Candela grande       |
//|  (rimbalzo), Incrocio MACD. Stesse regole del backtest 2026.     |
//|  Usare prima SOLO su conto DEMO.                                 |
//+------------------------------------------------------------------+
#property copyright "YardFX"
#property version   "1.04"
#property description "FVG + Rimbalzo + MACD su XAUUSD M15 - sessione NY, chiusura a fine giornata"

#include <Trade\Trade.mqh>

//--- Generale
input group "Generale"
input double InpLot            = 0.01;     // Lotti per ogni trade
input long   InpMagicBase      = 770000;   // Magic base (FVG=+1, Rimbalzo=+2, MACD=+3)
input string InpSessionStart   = "15:00";  // Inizio sessione (ora server MT5)
input string InpSessionEnd     = "22:30";  // Fine sessione + chiusura di tutto (ora server)
input int    InpMaxSpreadPts   = 0;        // Spread massimo in punti (0 = nessun filtro)
input int    InpSlippagePts    = 50;       // Slippage massimo in punti
input bool   InpWriteLog       = true;     // Scrive il registro CSV in MQL5\Files
input int    InpATRPeriod      = 14;       // Periodo ATR (M15)
input string InpPauseFile      = "GoldTitan3_pausa.txt"; // File pausa da Telegram in MQL5\Files ("" = spento)

//--- Trend H1
input group "Trend H1 (EMA veloce sopra/sotto EMA lenta)"
input int    InpH1FastEMA      = 50;
input int    InpH1SlowEMA      = 200;

//--- Fair Value Gap
input group "Fair Value Gap"
input bool   InpUseFVG         = true;
input double InpFvgMinGapATR   = 0.25;     // Gap minimo in ATR
input int    InpFvgWindowBars  = 12;       // Candele M15 di validita' (12 = 3 ore)
input int    InpFvgEMA         = 200;      // EMA filtro su M15
input double InpFvgSL_ATR      = 3.0;      // Stop in ATR
input double InpFvgTP_ATR      = 5.0;      // Take in ATR
input bool   InpFvgAtrPrevBar  = true;     // ATR della candela 2 (come l'app) invece della 3

//--- Candela grande (rimbalzo)
input group "Candela molto grande (rimbalzo)"
input bool   InpUseRimb        = true;
input double InpRimbATRMult    = 2.0;      // Candela > X volte l'ATR
input double InpRimbNear       = 0.25;     // Chiusura nel 25% vicino a min/max
input double InpRimbSL_USD     = 10.0;     // Stop in $
input double InpRimbTP_USD     = 20.0;     // Take in $

//--- MACD
input group "Incrocio MACD"
input bool   InpUseMACD        = true;
input int    InpMacdFast       = 5;
input int    InpMacdSlow       = 35;
input int    InpMacdSignal     = 5;
input double InpMacdSL_ATR     = 1.5;      // Stop in ATR
input double InpMacdTP_ATR     = 2.0;      // Take in ATR
input bool   InpMacdOppExit    = true;     // Chiude al primo incrocio contrario
input double InpMacdBE_ATR     = 0.5;      // Break-even quando guadagna X ATR (0 = spento)
input double InpMacdBEOff_ATR  = 0.1;      // Stop a break-even: ingresso + X ATR (copre lo spread)
input string InpMacdSkipFrom   = "15:15";  // Niente ingressi MACD da (ora server, "" = spento)
input string InpMacdSkipTo     = "15:45";  // ...fino a (dati USA delle 14:30 italiane)

//--- costanti
#define S_FVG  1
#define S_RIMB 2
#define S_MACD 3
#define NBARS  1200

string SN[4] = {"", "FVG", "RIMBALZO", "MACD"};

//--- globali
CTrade   trade;
int      hH1Fast = INVALID_HANDLE, hH1Slow = INVALID_HANDLE;
int      sessStart = 900, sessEnd = 1350;
int      macdSkipFrom = -1, macdSkipTo = -1;
datetime lastBarTime = 0;
datetime busyUntil[4];      // tempo della candela in cui la posizione si e' chiusa
bool     hadPos[4];

MqlRates R[];
double   ATRv[], MACv[], SIGv[], EMAv[];
int      nBars = 0;

struct Gap
  {
   datetime          t;       // apertura della candela che ha creato il gap
   int               dir;     // +1 rialzista, -1 ribassista
   double            mid;     // meta' del vuoto
   double            atr;     // ATR alla creazione
   datetime          expiry;  // fine validita'
  };
Gap gaps[];

bool     pausedCache = false;
datetime pausedCheckedAt = 0;

datetime trendCacheBar = 0;
int      trendCacheVal = 0;

//+------------------------------------------------------------------+
int ParseHM(string s)
  {
   string p[];
   if(StringSplit(s, ':', p) != 2) return -1;
   return (int)StringToInteger(p[0]) * 60 + (int)StringToInteger(p[1]);
  }

int MinOfDay(datetime t)
  {
   MqlDateTime d;
   TimeToStruct(t, d);
   return d.hour * 60 + d.min;
  }

int DayKey(datetime t)
  {
   MqlDateTime d;
   TimeToStruct(t, d);
   return d.year * 1000 + d.day_of_year;
  }

bool InSess(datetime barOpen)
  {
   int m = MinOfDay(barOpen);
   return (m >= sessStart && m < sessEnd);
  }

bool BeforeSessEndNow()
  {
   return MinOfDay(TimeCurrent()) < sessEnd;
  }

long MagicOf(int s) { return InpMagicBase + s; }

//+------------------------------------------------------------------+
//| Pausa da Telegram: se esiste il file InpPauseFile (creato dal     |
//| bot Gold Empire con il comando pausa_ea) non apre trade nuovi.    |
//| Le posizioni aperte restano gestite (fine giornata, MACD).        |
//+------------------------------------------------------------------+
bool IsPaused()
  {
   if(InpPauseFile == "") return false;
   datetime now = TimeLocal();
   if(now != pausedCheckedAt)          // controlla il file al massimo una volta al secondo
     {
      pausedCheckedAt = now;
      pausedCache = FileIsExist(InpPauseFile);
     }
   return pausedCache;
  }

//+------------------------------------------------------------------+
//| Registro                                                          |
//+------------------------------------------------------------------+
void Log(int s, string action, int dir, double sig, double fill, double sl, double tp, double atr, string note)
  {
   string ds = (dir > 0 ? "BUY" : (dir < 0 ? "SELL" : ""));
   PrintFormat("[%s] %s %s segnale=%.2f eseguito=%.2f SL=%.2f TP=%.2f ATR=%.2f %s",
               SN[s], action, ds, sig, fill, sl, tp, atr, note);
   if(!InpWriteLog) return;
   int h = FileOpen("GoldTitan3_log.csv", FILE_READ | FILE_WRITE | FILE_CSV | FILE_ANSI | FILE_SHARE_READ, ';');
   if(h == INVALID_HANDLE) return;
   if(FileSize(h) == 0)
      FileWrite(h, "Ora server", "Strategia", "Azione", "Direzione", "Prezzo segnale",
                "Prezzo eseguito", "SL", "TP", "ATR", "Note");
   FileSeek(h, 0, SEEK_END);
   FileWrite(h, TimeToString(TimeCurrent(), TIME_DATE | TIME_SECONDS), SN[s], action, ds,
             DoubleToString(sig, 2), DoubleToString(fill, 2), DoubleToString(sl, 2),
             DoubleToString(tp, 2), DoubleToString(atr, 2), note);
   FileClose(h);
  }

//+------------------------------------------------------------------+
//| Serie M15: ATR (Wilder), MACD (EMA/EMA, segnale EMA), EMA filtro  |
//+------------------------------------------------------------------+
bool LoadSeries()
  {
   ArraySetAsSeries(R, false);
   int n = CopyRates(_Symbol, PERIOD_M15, 0, NBARS, R);
   if(n < 300) return false;
   nBars = n;
   ArrayResize(ATRv, n);
   ArrayResize(MACv, n);
   ArrayResize(SIGv, n);
   ArrayResize(EMAv, n);

   double kf = 2.0 / (InpMacdFast + 1.0);
   double ks = 2.0 / (InpMacdSlow + 1.0);
   double kg = 2.0 / (InpMacdSignal + 1.0);
   double ke = 2.0 / (InpFvgEMA + 1.0);
   double a = 0, ef = R[0].close, es = R[0].close, sg = 0, e2 = R[0].close;

   for(int i = 0; i < n; i++)
     {
      double tr;
      if(i == 0) tr = R[i].high - R[i].low;
      else
         tr = MathMax(R[i].high - R[i].low,
                      MathMax(MathAbs(R[i].high - R[i - 1].close), MathAbs(R[i].low - R[i - 1].close)));
      if(i == 0) a = tr;
      else       a = a + (tr - a) / InpATRPeriod;
      ATRv[i] = a;

      if(i > 0)
        {
         ef = ef + kf * (R[i].close - ef);
         es = es + ks * (R[i].close - es);
         e2 = e2 + ke * (R[i].close - e2);
        }
      MACv[i] = ef - es;
      if(i == 0) sg = MACv[0];
      else       sg = sg + kg * (MACv[i] - sg);
      SIGv[i] = sg;
      EMAv[i] = e2;
     }
   return true;
  }

//+------------------------------------------------------------------+
//| Trend H1: ultima candela H1 CHIUSA prima dell'ora della candela   |
//+------------------------------------------------------------------+
int TrendAt(datetime barOpen)
  {
   int sh = iBarShift(_Symbol, PERIOD_H1, barOpen, false);
   if(sh < 0) return 0;
   double f[1], s[1];
   if(CopyBuffer(hH1Fast, 0, sh + 1, 1, f) != 1) return 0;
   if(CopyBuffer(hH1Slow, 0, sh + 1, 1, s) != 1) return 0;
   if(f[0] > s[0]) return 1;
   if(f[0] < s[0]) return -1;
   return 0;
  }

//+------------------------------------------------------------------+
//| Posizioni                                                         |
//+------------------------------------------------------------------+
bool HasPos(int s, ulong &ticket)
  {
   for(int i = PositionsTotal() - 1; i >= 0; i--)
     {
      ulong tk = PositionGetTicket(i);
      if(tk == 0) continue;
      if(PositionGetString(POSITION_SYMBOL) == _Symbol && PositionGetInteger(POSITION_MAGIC) == MagicOf(s))
        {
         ticket = tk;
         return true;
        }
     }
   return false;
  }

bool HasPos(int s)
  {
   ulong tk;
   return HasPos(s, tk);
  }

bool OpenTrade(int s, int dir, double slDist, double tpDist, double sigPrice, double atr)
  {
   if(IsPaused())
     {
      Log(s, "SALTATO", dir, sigPrice, 0, 0, 0, atr, "EA in pausa da Telegram");
      return false;
     }
   if(InpMaxSpreadPts > 0 && SymbolInfoInteger(_Symbol, SYMBOL_SPREAD) > InpMaxSpreadPts)
     {
      Log(s, "SALTATO", dir, sigPrice, 0, 0, 0, atr, "spread troppo alto");
      return false;
     }
   trade.SetExpertMagicNumber(MagicOf(s));
   double price = (dir > 0 ? SymbolInfoDouble(_Symbol, SYMBOL_ASK) : SymbolInfoDouble(_Symbol, SYMBOL_BID));
   double sl = NormalizeDouble(price - dir * slDist, _Digits);
   double tp = NormalizeDouble(price + dir * tpDist, _Digits);
   bool ok = (dir > 0 ? trade.Buy(InpLot, _Symbol, 0, sl, tp, SN[s])
                      : trade.Sell(InpLot, _Symbol, 0, sl, tp, SN[s]));
   if(ok && (trade.ResultRetcode() == TRADE_RETCODE_DONE || trade.ResultRetcode() == TRADE_RETCODE_PLACED))
     {
      double fill = trade.ResultPrice();
      if(fill <= 0 && trade.ResultDeal() > 0 && HistoryDealSelect(trade.ResultDeal()))
         fill = HistoryDealGetDouble(trade.ResultDeal(), DEAL_PRICE);
      if(fill <= 0) fill = price;
      Log(s, "APERTO", dir, sigPrice, fill, sl, tp, atr, "");
      hadPos[s] = true;
      return true;
     }
   Log(s, "ERRORE", dir, sigPrice, 0, sl, tp, atr,
       "retcode " + IntegerToString(trade.ResultRetcode()) + " " + trade.ResultRetcodeDescription());
   return false;
  }

void ClosePos(int s, string reason)
  {
   ulong tk;
   if(!HasPos(s, tk)) return;
   trade.SetExpertMagicNumber(MagicOf(s));
   if(trade.PositionClose(tk, InpSlippagePts))
      Log(s, "CHIUSURA RICHIESTA", 0, 0, trade.ResultPrice(), 0, 0, 0, reason);
  }

//+------------------------------------------------------------------+
//| Fine giornata: chiude tutto dopo l'orario o se di un altro giorno |
//+------------------------------------------------------------------+
void EodCheck()
  {
   datetime now = TimeCurrent();
   bool after = (MinOfDay(now) >= sessEnd);
   for(int s = 1; s <= 3; s++)
     {
      ulong tk;
      if(!HasPos(s, tk)) continue;
      datetime opened = (datetime)PositionGetInteger(POSITION_TIME);
      if(after || DayKey(opened) != DayKey(now))
         ClosePos(s, "Fine giornata");
     }
  }

//+------------------------------------------------------------------+
//| Registra quando una posizione sparisce (SL/TP/chiusura)           |
//+------------------------------------------------------------------+
void TrackBusy()
  {
   datetime b0 = iTime(_Symbol, PERIOD_M15, 0);
   for(int s = 1; s <= 3; s++)
     {
      bool h = HasPos(s);
      if(hadPos[s] && !h) busyUntil[s] = b0;
      hadPos[s] = h;
     }
  }

//+------------------------------------------------------------------+
//| FVG: creazione dei gap                                            |
//+------------------------------------------------------------------+
bool GapExists(datetime t, int dir)
  {
   for(int g = 0; g < ArraySize(gaps); g++)
      if(gaps[g].t == t && gaps[g].dir == dir) return true;
   return false;
  }

void AddGap(datetime t, int dir, double mid, double atr)
  {
   if(GapExists(t, dir)) return;
   int n = ArraySize(gaps);
   ArrayResize(gaps, n + 1);
   gaps[n].t = t;
   gaps[n].dir = dir;
   gaps[n].mid = mid;
   gaps[n].atr = atr;
   gaps[n].expiry = t + (InpFvgWindowBars + 1) * PeriodSeconds(PERIOD_M15);
  }

void RemoveGap(int g)
  {
   int n = ArraySize(gaps);
   for(int k = g; k < n - 1; k++) gaps[k] = gaps[k + 1];
   ArrayResize(gaps, n - 1);
  }

void PruneGaps()
  {
   datetime b0 = iTime(_Symbol, PERIOD_M15, 0);
   for(int g = ArraySize(gaps) - 1; g >= 0; g--)
      if(b0 >= gaps[g].expiry) RemoveGap(g);
  }

void DetectGapAt(int i)   // i = candela chiusa (terza delle tre)
  {
   if(i < 2) return;
   double a = (InpFvgAtrPrevBar ? ATRv[i - 1] : ATRv[i]);
   // rialzista: minimo di i sopra il massimo di i-2
   if(R[i].low > R[i - 2].high && (R[i].low - R[i - 2].high) >= InpFvgMinGapATR * a && R[i].close > EMAv[i])
      AddGap(R[i].time, 1, (R[i].low + R[i - 2].high) / 2.0, a);
   // ribassista: massimo di i sotto il minimo di i-2
   if(R[i].high < R[i - 2].low && (R[i - 2].low - R[i].high) >= InpFvgMinGapATR * a && R[i].close < EMAv[i])
      AddGap(R[i].time, -1, (R[i].high + R[i - 2].low) / 2.0, a);
  }

//+------------------------------------------------------------------+
//| All'avvio: scarta i gap il cui segnale e' gia' scattato prima     |
//| (prezzo gia' tornato a meta' gap in sessione e con trend giusto), |
//| cosi' un riavvio non apre in ritardo un segnale gia' passato.     |
//+------------------------------------------------------------------+
void DropTouchedGaps()
  {
   for(int g = ArraySize(gaps) - 1; g >= 0; g--)
     {
      bool used = false;
      for(int k = 0; k < nBars && !used; k++)   // include la candela in corso
        {
         if(R[k].time <= gaps[g].t || R[k].time >= gaps[g].expiry) continue;
         bool touch = (gaps[g].dir > 0 ? R[k].low <= gaps[g].mid : R[k].high >= gaps[g].mid);
         if(!touch || !InSess(R[k].time)) continue;
         int tv = TrendAt(R[k].time);              // 0 = dati H1 non pronti: per prudenza lo scarta
         if(tv == gaps[g].dir || tv == 0) used = true;
        }
      if(used)
        {
         Print("[FVG] gap delle ", TimeToString(gaps[g].t), " gia' scattato prima dell'avvio: ignorato");
         RemoveGap(g);
        }
     }
  }

//+------------------------------------------------------------------+
//| FVG: ingresso al tocco di meta' gap (controllo a ogni tick)       |
//+------------------------------------------------------------------+
void FvgTick()
  {
   if(!InpUseFVG) return;
   if(HasPos(S_FVG)) return;
   datetime b0 = iTime(_Symbol, PERIOD_M15, 0);
   if(b0 <= busyUntil[S_FVG]) return;
   if(!InSess(b0) || !BeforeSessEndNow()) return;
   if(ArraySize(gaps) == 0) return;

   if(trendCacheBar != b0)
     {
      int tv = TrendAt(b0);
      if(tv == 0) return;       // dati H1 non pronti: riprova al prossimo tick
      trendCacheVal = tv;
      trendCacheBar = b0;
     }
   int tr = trendCacheVal;
   double bid = SymbolInfoDouble(_Symbol, SYMBOL_BID);

   for(int g = 0; g < ArraySize(gaps); g++)
     {
      if(b0 <= gaps[g].t || b0 >= gaps[g].expiry) continue;
      if(gaps[g].dir != tr) continue;
      bool touch = (gaps[g].dir > 0 ? bid <= gaps[g].mid : bid >= gaps[g].mid);
      if(!touch) continue;
      int    d   = gaps[g].dir;
      double mid = gaps[g].mid;
      double atr = gaps[g].atr;
      // in pausa il gap si scarta: alla ripresa non apre in ritardo un segnale gia' passato
      if(OpenTrade(S_FVG, d, InpFvgSL_ATR * atr, InpFvgTP_ATR * atr, mid, atr) || IsPaused())
         RemoveGap(g);
      return;
     }
  }

//+------------------------------------------------------------------+
//| Rimbalzo: controllo alla chiusura della candela                   |
//+------------------------------------------------------------------+
void RimbOnBar(int i)
  {
   if(!InpUseRimb) return;
   if(HasPos(S_RIMB)) return;
   if(R[i].time <= busyUntil[S_RIMB]) return;
   if(!InSess(R[i].time) || !BeforeSessEndNow()) return;
   double rng = R[i].high - R[i].low;
   double a   = ATRv[i - 1];
   if(rng <= 0 || rng <= InpRimbATRMult * a) return;
   double pos = (R[i].close - R[i].low) / rng;
   int tr = TrendAt(R[i].time);
   int d = 0;
   if(pos <= InpRimbNear && tr > 0) d = 1;            // chiude vicino al minimo, trend H1 su -> BUY
   if(pos >= 1.0 - InpRimbNear && tr < 0) d = -1;     // chiude vicino al massimo, trend H1 giu' -> SELL
   if(d != 0)
      OpenTrade(S_RIMB, d, InpRimbSL_USD, InpRimbTP_USD, R[i].close, a);
  }

//+------------------------------------------------------------------+
//| MACD: uscita all'incrocio contrario + ingresso                    |
//+------------------------------------------------------------------+
void MacdOnBar(int i)
  {
   if(!InpUseMACD) return;
   bool up = (MACv[i] > SIGv[i] && MACv[i - 1] <= SIGv[i - 1]);
   bool dn = (MACv[i] < SIGv[i] && MACv[i - 1] >= SIGv[i - 1]);

   ulong tk;
   if(InpMacdOppExit && HasPos(S_MACD, tk))
     {
      if(PositionSelectByTicket(tk))
        {
         int pdir = (PositionGetInteger(POSITION_TYPE) == POSITION_TYPE_BUY ? 1 : -1);
         if((pdir > 0 && dn) || (pdir < 0 && up))
           {
            ClosePos(S_MACD, "Incrocio contrario");
            busyUntil[S_MACD] = R[i].time;
            hadPos[S_MACD] = false;
           }
        }
     }

   if(HasPos(S_MACD)) return;
   if(R[i].time <= busyUntil[S_MACD]) return;
   if(!InSess(R[i].time) || !BeforeSessEndNow()) return;
   double a = ATRv[i];
   if(macdSkipFrom >= 0 && ((up && MACv[i] > 0) || (dn && MACv[i] < 0)))
     {
      int m = MinOfDay(iTime(_Symbol, PERIOD_M15, 0));
      if(m >= macdSkipFrom && m < macdSkipTo)
        {
         Log(S_MACD, "SALTATO", (up ? 1 : -1), R[i].close, 0, 0, 0, a,
             "fascia " + InpMacdSkipFrom + "-" + InpMacdSkipTo + " (dati USA)");
         return;
        }
     }
   if(up && MACv[i] > 0)
      OpenTrade(S_MACD, 1, InpMacdSL_ATR * a, InpMacdTP_ATR * a, R[i].close, a);
   else if(dn && MACv[i] < 0)
      OpenTrade(S_MACD, -1, InpMacdSL_ATR * a, InpMacdTP_ATR * a, R[i].close, a);
  }

//+------------------------------------------------------------------+
//| MACD: break-even. Quando l'operazione guadagna InpMacdBE_ATR x    |
//| ATR (ATR dell'ingresso, ricavato da TP), lo stop va a ingresso +  |
//| InpMacdBEOff_ATR x ATR. Si sposta una sola volta, mai indietro.   |
//+------------------------------------------------------------------+
void MacdBreakEven()
  {
   if(InpMacdBE_ATR <= 0 || InpMacdTP_ATR <= 0) return;
   ulong tk;
   if(!HasPos(S_MACD, tk) || !PositionSelectByTicket(tk)) return;
   double open = PositionGetDouble(POSITION_PRICE_OPEN);
   double sl   = PositionGetDouble(POSITION_SL);
   double tp   = PositionGetDouble(POSITION_TP);
   if(tp <= 0) return;                          // TP tolto a mano: non so l'ATR, non tocco
   bool   buy  = (PositionGetInteger(POSITION_TYPE) == POSITION_TYPE_BUY);
   double atr  = MathAbs(tp - open) / InpMacdTP_ATR;
   double bid  = SymbolInfoDouble(_Symbol, SYMBOL_BID);
   double ask  = SymbolInfoDouble(_Symbol, SYMBOL_ASK);
   double gain = (buy ? bid - open : open - ask);
   if(gain < InpMacdBE_ATR * atr) return;
   double be = NormalizeDouble(open + (buy ? 1 : -1) * InpMacdBEOff_ATR * atr, _Digits);
   if(buy ? (sl >= be - _Point) : (sl > 0 && sl <= be + _Point)) return;   // gia' a break-even
   double minDist = (SymbolInfoInteger(_Symbol, SYMBOL_TRADE_STOPS_LEVEL) + 1) * _Point;
   if(buy ? (bid - be < minDist) : (be - ask < minDist)) return;           // troppo vicino: riprova dopo
   static datetime lastTry = 0;                 // se il broker rifiuta, riprova ogni 10 secondi
   if(TimeCurrent() - lastTry < 10) return;
   lastTry = TimeCurrent();
   trade.SetExpertMagicNumber(MagicOf(S_MACD));
   if(trade.PositionModify(tk, be, tp))
      Log(S_MACD, "BREAK-EVEN", (buy ? 1 : -1), 0, open, be, tp, atr, "stop spostato a ingresso");
  }

//+------------------------------------------------------------------+
void ShowStatus()
  {
   string txt = "GoldTitan3 EA  |  sessione " + InpSessionStart + "-" + InpSessionEnd + " (server)\n";
   if(IsPaused())
      txt += ">>> IN PAUSA da Telegram: nessun trade nuovo <<<\n";
   for(int s = 1; s <= 3; s++)
      txt += SN[s] + ": " + (HasPos(s) ? "IN POSIZIONE" : "in attesa") + "\n";
   txt += "Gap FVG attivi: " + IntegerToString(ArraySize(gaps));
   if(InpMacdBE_ATR > 0) txt += "\nMACD: break-even a +" + DoubleToString(InpMacdBE_ATR, 2) + " ATR";
   if(macdSkipFrom >= 0) txt += "\nMACD: niente ingressi " + InpMacdSkipFrom + "-" + InpMacdSkipTo;
   Comment(txt);
  }

//+------------------------------------------------------------------+
int OnInit()
  {
   sessStart = ParseHM(InpSessionStart);
   sessEnd   = ParseHM(InpSessionEnd);
   macdSkipFrom = -1; macdSkipTo = -1;
   if(InpMacdSkipFrom != "" && InpMacdSkipTo != "")
     {
      macdSkipFrom = ParseHM(InpMacdSkipFrom);
      macdSkipTo   = ParseHM(InpMacdSkipTo);
      if(macdSkipFrom < 0 || macdSkipTo <= macdSkipFrom)
        {
         Print("Fascia MACD non valida (InpMacdSkipFrom/InpMacdSkipTo)");
         return INIT_PARAMETERS_INCORRECT;
        }
     }
   if(sessStart < 0 || sessEnd < 0 || sessStart >= sessEnd)
     {
      Print("Orari di sessione non validi");
      return INIT_PARAMETERS_INCORRECT;
     }
   hH1Fast = iMA(_Symbol, PERIOD_H1, InpH1FastEMA, 0, MODE_EMA, PRICE_CLOSE);
   hH1Slow = iMA(_Symbol, PERIOD_H1, InpH1SlowEMA, 0, MODE_EMA, PRICE_CLOSE);
   if(hH1Fast == INVALID_HANDLE || hH1Slow == INVALID_HANDLE)
     {
      Print("Impossibile creare le EMA H1");
      return INIT_FAILED;
     }
   trade.SetTypeFillingBySymbol(_Symbol);
   trade.SetDeviationInPoints(InpSlippagePts);

   for(int s = 0; s < 4; s++)
     {
      busyUntil[s] = 0;
      hadPos[s] = (s > 0 ? HasPos(s) : false);
     }

   // ricostruisce i gap ancora validi delle ultime candele
   if(LoadSeries())
     {
      int last = nBars - 2;
      for(int i = MathMax(2, last - InpFvgWindowBars); i <= last; i++)
         DetectGapAt(i);
      PruneGaps();
      DropTouchedGaps();
     }
   lastBarTime = iTime(_Symbol, PERIOD_M15, 0);
   Print("GoldTitan3 EA avviato su ", _Symbol, " - gap FVG attivi: ", ArraySize(gaps),
         (IsPaused() ? " - IN PAUSA da Telegram" : ""));
   ShowStatus();
   return INIT_SUCCEEDED;
  }

void OnDeinit(const int reason)
  {
   if(hH1Fast != INVALID_HANDLE) IndicatorRelease(hH1Fast);
   if(hH1Slow != INVALID_HANDLE) IndicatorRelease(hH1Slow);
   Comment("");
  }

//+------------------------------------------------------------------+
void OnTick()
  {
   EodCheck();
   TrackBusy();
   MacdBreakEven();

   static bool lastPaused = false;
   bool p = IsPaused();
   if(p != lastPaused)
     {
      lastPaused = p;
      Print(p ? "EA IN PAUSA da Telegram: nessun trade nuovo" : "EA RIATTIVATO da Telegram");
      ShowStatus();
     }

   datetime b0 = iTime(_Symbol, PERIOD_M15, 0);
   if(b0 != 0 && b0 != lastBarTime)
     {
      lastBarTime = b0;
      if(LoadSeries())
        {
         int i = nBars - 2;            // ultima candela M15 chiusa
         if(R[nBars - 1].time == b0 && i >= 2)
           {
            MacdOnBar(i);
            RimbOnBar(i);
            DetectGapAt(i);
           }
        }
      PruneGaps();
      ShowStatus();
     }

   FvgTick();
  }

//+------------------------------------------------------------------+
//| Registra le chiusure (SL, TP, manuali, EA)                        |
//+------------------------------------------------------------------+
void OnTradeTransaction(const MqlTradeTransaction &trans, const MqlTradeRequest &request, const MqlTradeResult &result)
  {
   if(trans.type != TRADE_TRANSACTION_DEAL_ADD) return;
   if(!HistoryDealSelect(trans.deal)) return;
   long magic = HistoryDealGetInteger(trans.deal, DEAL_MAGIC);
   int s = (int)(magic - InpMagicBase);
   if(s < 1 || s > 3) return;
   if(HistoryDealGetInteger(trans.deal, DEAL_ENTRY) != DEAL_ENTRY_OUT) return;
   long reason = HistoryDealGetInteger(trans.deal, DEAL_REASON);
   string why = (reason == DEAL_REASON_SL ? "Stop" : (reason == DEAL_REASON_TP ? "Take" : "Chiusura EA/manuale"));
   double price  = HistoryDealGetDouble(trans.deal, DEAL_PRICE);
   double profit = HistoryDealGetDouble(trans.deal, DEAL_PROFIT);
   Log(s, "CHIUSO", 0, 0, price, 0, 0, 0, why + " | profitto " + DoubleToString(profit, 2));
  }
//+------------------------------------------------------------------+
