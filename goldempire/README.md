# Bot Gold Empire → canale Telegram + MT5

Bot **indipendente**: ha il suo `.env`, la sua sessione Telegram, il suo database
(`data/goldempire.db`), i suoi log (`logs/bot.log`) e un suo MAGIC NUMBER su MT5.

## Cosa fa

| Messaggio del canale "Gold empire signals room" | Azione del bot |
|---|---|
| `SIGNAL N ⬇️ VENDI XAUUSD` / `⬆️ COMPRA XAUUSD` | Apre **subito a mercato** su MT5 con SL = *Stop* e TP = *Obiettivo* (o *Obiettivo 1* se sono più obiettivi). Pubblica nel tuo canale il segnale riformattato con l'**entry reale**. |
| `✅ OBIETTIVO RAGGIUNTO` | Chiude la posizione (se MT5 non l'ha già chiusa al TP) → "TAKE PROFIT RAGGIUNTO" |
| `⚪ STOP A PAREGGIO` | Sposta lo SL al **tuo** prezzo d'ingresso reale → "BE ATTIVATO" |
| `❌ STOP` | Chiude la posizione (se MT5 non l'ha già chiusa allo SL) → "STOP LOSS PRESO" (o "BE PRESO" se era a pareggio) |
| `🏁 CHIUSA` | Chiude subito a mercato → "OPERAZIONE CHIUSA IN PROFITTO / PERDITA" |

- `BUY LIMIT` / `SELL LIMIT` / `BUY STOP` / `SELL STOP`: piazza un **ordine pendente** al prezzo di Ingresso con SL e TP.
  Nel tuo canale il segnale esce solo **quando l'ordine viene eseguito** (con l'entry reale). Se il prezzo ha già raggiunto
  l'ingresso apre subito a mercato. Se il canale lo annulla, o manda TP/STOP/CHIUSA prima dell'esecuzione, l'ordine viene tolto
  senza messaggi; dopo `PENDING_EXPIRY_MINUTES` (default 24 ore) senza esecuzione viene annullato.
- **SIGNAL 5 e SIGNAL 6 (stop and reverse, `REVERSAL_SIGNALS=5,6`)**: ogni segnale apre la sua operazione (anche più
  nella stessa direzione). Un SIGNAL 5 nella direzione opposta **chiude prima tutte le operazioni del SIGNAL 5** aperte
  nell'altra direzione (pubblicando la chiusura di ognuna) e poi apre la nuova. Il 5 chiude solo il 5, il 6 solo il 6;
  gli altri SIGNAL (con TP/SL) non vengono mai chiusi da un segnale opposto. Se il segnale arriva in ritardo o il bot è
  in pausa, le operazioni opposte vengono chiuse lo stesso ma la nuova non viene aperta.
- **Chiusure scritte a parole: disattivate di default** (`FREE_CLOSE_ENABLED=false`). Il bot chiude solo con i
  messaggi ufficiali della sala (CHIUDI ORA / STOP / OBIETTIVO con il numero del SIGNAL, in reply al segnale).
  Con `FREE_CLOSE_ENABLED=true` torna a valere la regola qui sotto.
- **Chiusure scritte a parole** ("Chiudiamo…", "Chiudete…", anche se il messaggio viene modificato): in reply a un segnale
  chiude quell'operazione; senza reply chiude l'operazione aperta **più recente**. Frasi con "non", "domani", "al TP", "se…"
  o domande vengono ignorate. Dopo una chiusura senza reply, per `FREE_CLOSE_COOLDOWN_MINUTES` (default 10) altri messaggi
  simili senza reply vengono ignorati (il canale spesso scrive 2 messaggi per la stessa chiusura). Lo stesso vale nei
  10 minuti dopo una **chiusura ufficiale** (CHIUDI ORA / STOP / OBIETTIVO): commenti come "Chiudiamo ora, portiamo a
  casa" sono doppioni e non chiudono un'altra operazione. Vale per tutti i SIGNAL, anche 5 e 6.
- **Regole di apertura** (conto principale): massimo `MAX_PER_DIRECTION` (2) operazioni BUY e 2 SELL insieme;
  una sola per famiglia e direzione (tutti i 5.x sono la famiglia 5, quindi max 1 BUY e 1 SELL del SIGNAL 5);
  il SIGNAL 4 (`LOW_PRIORITY_SIGNALS`) si apre solo se nella sua direzione non c'è niente, così non toglie mai il
  posto a 5, 6 o 7; `EXCLUDED_SIGNALS` per non aprire mai un segnale: un numero intero blocca tutta la famiglia
  (`5` = tutti i 5.x), un numero con decimale solo quel segnale (`EXCLUDED_SIGNALS=5.4,5.5,5.6`). Non si apre se il prezzo è a più di
  `MAX_ENTRY_DISTANCE` $ dall'ingresso. Nel canale esce solo il segnale delle operazioni aperte davvero.
- **Protezione del conto** (conto principale): conta solo le operazioni **chiuse** (saldo, non equity). Saldo a
  −`RISK_DAILY_LOSS_PCT`% (6) rispetto all'inizio della giornata → nuove aperture in pausa fino al giorno dopo;
  −`RISK_MONTHLY_LOSS_PCT`% (20) nel mese → pausa fino al mese dopo. Una perdita ancora aperta non ferma il bot.
  Depositi e prelievi non contano: un prelievo abbassa il punto di partenza e la regola vale sul saldo rimasto.
  Quando scatta, oltre all'avviso nei Messaggi salvati, nel canale esce "🛑 PROTEZIONE CONTO – Operazioni in pausa"
  (testo personalizzabile in `messages.py` con `RISK_PAUSE_CHANNEL_MESSAGE_TEMPLATE`).
  Le aperte restano gestite; avviso nei Messaggi salvati; `play` la toglie.
- **Copie (SYNC_ROLE=follower)**: aprono un segnale solo se il conto principale l'ha aperto (conferma nel file
  condiviso, attesa massima `FOLLOW_WAIT_SECONDS`); se il principale è in pausa, spento o salta il segnale, le copie
  non aprono. Chiusure, SL, BE e TP del principale vengono copiati.
- **Copia identica delle operazioni a mano** (`MIRROR_MANUAL=true` nel `.env` del principale **e** delle copie):
  ogni operazione sull'oro aperta a mano sul principale viene aperta anche sulle copie, **con lo stesso lotto**
  (moltiplicato per `MIRROR_LOT_MULTIPLIER` della copia, es. 10 su un conto cent),
  SL e TP, anche se va contro le regole del bot (es. terzo BUY) o non è un segnale della sala. SL/TP modificati,
  chiusure parziali e chiusura vengono copiati; anche le chiusure parziali a mano delle operazioni dei segnali.
  Non vengono copiate le operazioni già aperte all'attivazione, né quelle arrivate alla copia dopo più di
  `MIRROR_MAX_DELAY_SECONDS` (300). Con questa funzione attiva non aprire a mano anche sulle copie.
  Il principale pubblica anche nel canale l'apertura dell'operazione manuale, gli SL/TP modificati e la chiusura
  (in reply). Se poi viene collegata a un segnale, prosegue sullo stesso messaggio. Non scrivere più l'apertura a mano.
  Se l'apri senza SL (o senza TP), il primo SL/TP che imposti **modifica il messaggio di apertura** invece di
  mandarne uno nuovo; le modifiche successive escono come messaggio in reply (`OPEN_EDIT_FIRST_LEVELS=true`).
- **EA esterni** (`EXTRA_MANUAL_MAGICS=111,222,333` sul principale): le operazioni con quei magic number sono trattate
  come quelle aperte a mano (pubblicate nel canale, copiate, salvate), ma non vengono mai collegate ai segnali della sala.
- **Pausa dell'EA da Telegram** (`EA_PAUSE_FILE=GoldTitan3_pausa.txt`, EA `ea/GoldTitan3_EA.mq5` versione 1.03 nello
  stesso MT5 del bot): nei Messaggi salvati `bot10_pausa_ea` mette in pausa l'EA (non apre trade nuovi, quelle aperte
  continua a gestirle e chiuderle alle 22:30), `bot10_play_ea` lo riattiva, `bot10_status` mostra "EA: IN PAUSA/attivo".
  Il bot crea/cancella il file nella cartella `MQL5\Files` del terminale, l'EA lo controlla prima di aprire; la pausa
  resta anche dopo un riavvio. I segnali che arrivano durante la pausa vengono saltati (non aperti in ritardo).
  Con `EA_PAUSE_WITH_BOT=true` anche `bot10_pausa` / `bot10_play` comandano l'EA insieme al bot.
- **Operazioni manuali nel database** (`MANUAL_IN_REPORTS=true`, di default): ogni operazione aperta a mano viene
  salvata come le altre, quindi entra nei report (vincenti/perse/BE, pips, "ancora aperte") e la sua chiusura esce nel
  canale. Non occupa posto nel limite per direzione dei segnali. Se poi corrisponde a un segnale della sala (stesso SL),
  viene collegata a quel segnale mantenendo lo stesso messaggio nel canale.
- **Operazioni aperte a mano**: il bot le collega al segnale con stessa direzione e stesso SL/TP (o ingresso
  vicino). Sulle copie, se il principale ne ha collegata una, la copia collega la sua e mette lo stesso SL/TP.
  Se invece non c'è nessuna corrispondenza (es. aperta a mano senza SL/TP, ingresso diverso) la copia, dopo
  ~11 minuti, sceglie da sola il segnale della stessa direzione arrivato prima dell'apertura e non ancora
  chiuso (preferendo quelli aperti anche sul principale, poi il più recente) e mette SL/TP: quelli più
  aggiornati del principale (SL spostato, BE, TP) o, se mancano, quelli del segnale Telegram.
- Gli aggiornamenti vengono collegati al segnale tramite la **reply** di Telegram
  (riserva: ultimo `SIGNAL N` ancora aperto, ma **non** se la reply è a un segnale che il bot non ha aperto,
  es. arrivato a VPS spenta: in quel caso l'aggiornamento viene ignorato). Nel tuo canale escono in reply al segnale copiato.
- BUY e SELL possono essere aperti **contemporaneamente** (serve un conto MT5 *hedging*).
- Se MT5 chiude da solo (TP/SL raggiunto) il bot se ne accorge e pubblica il messaggio, senza doppioni.
- I pip sono calcolati dai prezzi reali MT5 (1 pip = 0,10 $, come il canale).
- Il segnale non viene aperto se il prezzo ha già superato Stop o Obiettivo, o se il messaggio è più vecchio di `MAX_SIGNAL_AGE_SECONDS`.

## Installazione (Windows, nella cartella `goldempire`)

```bat
cd goldempire
pip install -r requirements.txt
copy .env.example .env
```

Compila `.env`:
- `TELEGRAM_API_ID`, `TELEGRAM_API_HASH` (da https://my.telegram.org)
- `TELEGRAM_SOURCE_CHAT` (canale Gold Empire) e `TELEGRAM_DESTINATION_CHAT` (tuo canale)
  → per trovare gli ID: `python get_chats.py`
- `MT5_LOGIN`, `MT5_PASSWORD`, `MT5_SERVER`, `MT5_PATH`, `MT5_SYMBOL` (es. `XAUUSD` o `XAUUSD-P` a seconda del broker)
- `LOT_SIZE`

Se MT5 non si connette (rotellina / timeout): `python diagnose_mt5.py` con MT5 aperto e loggato.

Primo login Telegram: `python telegram_login.py` (QR code) oppure direttamente `python main.py` (chiede numero e codice).

> Se usi **lo stesso conto MT5** degli altri bot va bene: il MAGIC NUMBER diverso tiene separate le posizioni.
> Se usi **un altro conto**, serve un'altra installazione del terminale MT5 e il suo percorso in `MT5_PATH`.

## Avvio

```bat
python main.py
```

### Prova senza aprire ordini
Con `TRADING_ENABLED=false` il bot legge il canale e pubblica tutti i messaggi nel tuo canale
usando i prezzi scritti nei messaggi del canale sorgente, **senza** toccare MT5.
Quando è tutto ok metti `TRADING_ENABLED=true`.

## Messaggi programmati (ora italiana)

| Messaggio | Quando |
|---|---|
| Buongiorno | lunedì–venerdì alle 06:00 |
| Report giornaliero | lunedì–venerdì alle 23:00 (operazioni chiuse oggi) |
| Report settimanale | sabato alle 10:00 (operazioni chiuse da lunedì) |
| Report mensile | ultimo giorno del mese alle 23:00 |

Se il PC era spento all'orario previsto, il messaggio parte appena il bot si riavvia (entro 3 ore). Ogni messaggio parte una sola volta.
I testi si modificano in `messages.py`.

**Notifiche per te:** i messaggi del canale li pubblica il tuo account, quindi Telegram non ti avvisa. Con un bot
creato con @BotFather (`NOTIFY_BOT_TOKEN`, `NOTIFY_CHAT_ID` = il tuo ID scritto nel log all'avvio, prova con
`py notify_test.py`) ricevi in privato, con il
suono, una copia di ogni messaggio pubblicato.

**Report dallo storico MT5** (`REPORT_FROM_MT5=true`, di default): il bot che pubblica conta le operazioni chiuse
e quelle aperte leggendole direttamente da MT5 del suo conto, quindi il report corrisponde sempre al conto (anche
le operazioni aperte a mano o a bot spento). Se MT5 non risponde usa il database del bot.

**Report:** le operazioni ancora aperte sono mostrate in pips ("+30 pips running", `REPORT_OPEN_IN_PIPS`) ; sotto il totale si
può aggiungere una riga con `REPORT_LOT_NOTE` (di default nessuna).
Sotto il totale pips c'è anche il **profitto reale del conto principale** letto da MT5, nella valuta del conto
(`💶 Profitto conto (0,01 lotti): +24,51 €`, `REPORT_ACCOUNT_PROFIT=true`).

**BE:** un'operazione chiusa tra −19,9 e +19,9 pips (TP escluso) è un BE: nel canale esce "OPERAZIONE CHIUSA A BE"
(senza pips), nei report c'è la riga "⚪ BE" sotto "Perse". Le BE non contano nel win rate (vincenti ÷ (vincenti + perse)),
ma i loro pips restano nel TOT PIPS. Da +20 pips è vincente, da −20 è persa.

## Comandi (scrivili in "Messaggi salvati" di Telegram; prefisso in `COMMAND_PREFIX` del .env, NON usare `bot2_` che è dell'altro bot)

`bot3_play`, `bot3_pausa`, `bot3_stop` (chiude tutte le posizioni del bot e si ferma), `bot3_riavvio` (chiude tutto e riparte), `bot3_status`,
`bot3_report` / `bot3_reportw` / `bot3_reportm` (invia subito il report giornaliero / settimanale / mensile), `bot3_comandi`.

## Test (senza Telegram né MT5)

```bat
python tests\test_parser.py
python tests\test_flow.py
python tests\test_reports.py
```

## Esportare le candele per i backtest

Dalla cartella del bot, con MT5 aperto (legge soltanto, il bot può restare acceso):

```
py esporta_candele.py          (ultimi 2 anni)
py esporta_candele.py 365      (ultimi 365 giorni)
```

Crea `data/candele_M15.csv` e `data/candele_M1.csv` (ora server MT5). Se escono meno anni del previsto:
in MT5 **Strumenti → Opzioni → Grafici → Barre massime nel grafico = Unlimited**, riavvia MT5 e rilancia.

## Analisi dei segnali (quali tenere e quali bloccare)

Dalla cartella del bot, con MT5 aperto (il bot può restare acceso):

```
py analisi_segnali.py                 (dal 15/10/2026)
py analisi_segnali.py 2026-11-01      (da un'altra data)
py analisi_segnali.py offline         (rifà l'analisi coi dati già scaricati)
```

Unisce due fonti: **la sala** (tutti i messaggi del canale sorgente, ogni segnale ricostruito con ingresso,
SL/TP, BE, stop spostati, chiusure e inversioni, usando le candele M1 di MT5 per SL/TP toccati senza messaggio)
e **il bot** (le operazioni vere del database, con il profitto reale MT5). Mostra i risultati per famiglia,
per singolo segnale (5.1, 5.2 … separati), per direzione, per mese e per orario, come si chiudono, cosa
succede escludendo un segnale, quali segnali il bot non ha aperto e perché, e il giudizio
(TENERE / DEBOLE / BLOCCARE / POCHI DATI). Salva in `data/`: `analisi_segnali.txt`, `analisi_sala.csv`,
`analisi_segnali.csv`, `sala_messaggi.json`, `sala_prezzi_m1.csv`. Legge soltanto: non tocca operazioni né
impostazioni. Per bloccare: `EXCLUDED_SIGNALS=5.6` (solo il 5.6) o `EXCLUDED_SIGNALS=5` (tutti i 5.x) nel `.env` del
principale.
