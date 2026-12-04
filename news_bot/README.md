# Bot Notizie — canale Community

Bot **solo notizie**: niente MT5, niente trade.
Pubblica nel canale Community, con il tuo account Telegram (Telethon, **non** BotFather):

- 🚨 **ULTIM'ORA** appena escono, **solo su oro (XAU), petrolio e dollaro (DXY)** e solo se importanti;
- ☀️ **dal lunedì al venerdì alle 6:00** il buongiorno (saluto, data, frase del giorno, "Buon trading");
- 📅 **ogni lunedì alle 10:00** il calendario economico USA della settimana;
- 📊 **alle 12:00 dei giorni con news rosse USD** l'analisi del giorno su XAU/USD.

## Calendario economico del lunedì

Ogni **lunedì alle 10:00** il bot pubblica il calendario dei dati economici USA della settimana
(impatto 🔴 alto e 🟠 medio, orari italiani), preso gratis da ForexFactory:

- 🔴 **appuntamenti più importanti**: giorno, ora, previsione, dato precedente e cosa succede
  di solito a dollaro e oro se il dato esce sopra o sotto le attese;
- 🟠 **altri dati**: elenco giorno per giorno.

Prova senza pubblicare: `python prova_calendario.py` (con `--invia` lo pubblica nel canale).
Giorno e ora si cambiano nel `.env` (`WEEKLY_DAY`, `WEEKLY_HOUR`, `WEEKLY_MINUTE`);
`WEEKLY_ENABLED=false` lo disattiva. Il calendario viene **fissato** in alto nel canale
(quello della settimana prima viene tolto dai fissati); `WEEKLY_PIN=false` lo evita.
Testi e spiegazioni sono in `calendario.py`: le righe `TESTO_...` in cima al file.

## Analisi del giorno (XAU/USD)

Alle 12:00, solo nei giorni con news **rosse USD** nel calendario ForexFactory, il bot pubblica:
orari e dati (previsione/precedente), cosa si aspetta il mercato, **scenari su XAU** (dati più
forti/più deboli/in linea; per la Fed "più restrittiva/più accomodante"), avviso sulla
volatilità, **sentiment Myfxbook** (% long/short su XAU) e il disclaimer. Senza AI, gratis.

- Sentiment: metti `MYFXBOOK_EMAIL` e `MYFXBOOK_PASSWORD` nel `.env` (mai nel codice).
- Prova: `python prova_analisi.py` (oggi), `python prova_analisi.py 2026-12-09` (un altro giorno
  della settimana), `python prova_analisi.py --sentiment` (solo Myfxbook), `--invia` per pubblicarla.
- Orario: `ANALYSIS_HOUR` / `ANALYSIS_MINUTE`; `ANALYSIS_ENABLED=false` la disattiva.
- Testi, scenari e disclaimer: costanti `TESTO_...` in `analisi.py`.

## Da dove arrivano le notizie

Il bot legge direttamente le **stesse fonti RSS di [World Monitor](https://www.worldmonitor.app)**,
prese dal suo codice open source: Reuters, AP, BBC, Al Jazeera, CNBC, Financial Times,
Federal Reserve, IAEA, OMS, Kitco, più le ricerche di Google News su oro, banche centrali,
inflazione, dazi, dollaro e petrolio.
Le fonti sono in `feeds.py`, divise in 4 categorie: 🥇 Oro · 🏦 Macro · 🌍 Geopolitica · 📰 Mondo.

## Come sceglie le notizie importanti

**1. Argomento** (`classifier.topic()`): solo tre.

| Argomento | Esempi |
|---|---|
| 🥇 Oro (XAU) | oro a record, oro +2%, prezzo dell'oro che crolla |
| 🛢️ Petrolio | petrolio +3%, decisioni OPEC+, attacchi a petroliere/raffinerie, Hormuz |
| 💵 Dollaro (DXY) | indice del dollaro ai massimi/minimi, dollaro che sale o scende forte |

Tutto il resto viene scartato (Borse, Bitcoin, dazi, politica, geopolitica). Fed, Trump o guerre
passano solo se il titolo parla anche di oro, petrolio o dollaro.
Esclusi anche: azioni di minatori d'oro, dollaro australiano/canadese, Bitcoin contro dollaro.

**2. Solo il prezzo**: per oro, petrolio e dollaro conta il **movimento di prezzo vero**
(oro ≥ 1,5% o ≥ 40$, record; dollaro ≥ 0,8%, nuovi massimi/minimi; petrolio solo decisioni
OPEC+, attacchi/chiusure come Hormuz, movimenti ≥ 5%). Vengono scartate: previsioni e target
degli analisti, società e azioni, mercato fisico locale (India, sconti, gioielli), prestiti,
articoli storici o "conviene comprare?".

**3. Fonte affidabile**: serve almeno una testata di livello 1–3 (`MAX_SOURCE_TIER`); i siti
minori da soli non fanno partire ULTIM'ORA.

**4. Pausa per argomento** (disattivata, `TOPIC_PAUSE_MINUTES=0`): se messa, es. 120, dopo
un'ULTIM'ORA sull'oro per 2 ore non ne parte un'altra sull'oro, salvo notizie enormi.

- punteggio ≥ `INSTANT_THRESHOLD` (90) → **ULTIM'ORA**

Nessun limite giornaliero (`MAX_ALERTS_PER_DAY=0`). La stessa notizia non parte mai due volte
(controllo sulle ULTIM'ORA delle ultime 24 ore, anche con parole diverse); se nello stesso
momento ci sono più notizie importanti parte solo la più importante.

## Traduzione in italiano: DeepL API Free (gratis)

Il bot traduce **solo le notizie che pubblica**: delle ULTIM'ORA solo il titolo.

1. Vai su <https://www.deepl.com/pro-api> e scegli il piano **DeepL API Free** (0 €).
   DeepL chiede una carta solo per verificare l'identità: il piano Free **non addebita nulla**
   e quando finisce la quota mensile si ferma, non passa a pagamento.
2. Nel tuo account DeepL apri **API Keys** e copia la chiave (finisce con `:fx`).
3. Incollala nel `.env`: `DEEPL_API_KEY=...:fx`
4. Prova: `python prova_filtro.py --traduci`

La quota gratuita è di **500.000 caratteri al mese**. Il bot ne usa circa 1.000–3.000 al giorno,
quindi ne resta in abbondanza. Se la chiave manca o la quota finisce, il bot usa
Google Translate gratuito; se non funziona neanche quello, pubblica il titolo in inglese.

## Installazione (Windows)

Dentro la cartella `news_bot`:

```bat
pip install -r requirements.txt
copy .env.example .env
```

Apri `.env` e inserisci `TELEGRAM_API_ID` e `TELEGRAM_API_HASH` (gli stessi del bot MT5).

1. Collega il tuo account (una sola volta):
   ```bat
   python login.py
   ```
2. Trova l'ID del canale e mettilo in `NEWS_CHANNEL` nel `.env`
   (per ora il canale di test "news": `-1004400822982`):
   ```bat
   python trova_canale.py
   ```
   Il tuo account deve essere **admin del canale** con il permesso di pubblicare.
3. (Consigliato) Guarda quali notizie passerebbero il filtro, senza pubblicare nulla:
   ```bat
   python prova_filtro.py
   python prova_filtro.py --traduci
   ```
4. Avvia il bot:
   ```bat
   python main.py
   ```

Per le prove puoi mettere `DRY_RUN=true` nel `.env`: il bot scrive i messaggi solo nel log
(`logs/news_bot.log`) senza pubblicarli.

Al **primo avvio** il bot memorizza le notizie già uscite senza inviarle (per non riempire il canale):
da quel momento invia solo quelle nuove.

## Regolazioni utili (`.env`)

- Troppe ULTIM'ORA? Alza `INSTANT_THRESHOLD` (es. 100) o metti un limite con `MAX_ALERTS_PER_DAY`.
- Troppo poche? Abbassa `INSTANT_THRESHOLD` (es. 80).
- Vuoi silenzio di notte? `QUIET_HOURS=23-6`.
- Orario del buongiorno: `MORNING_HOUR` e `MORNING_MINUTE`.
- Testi del buongiorno e formato dei messaggi: `messages.py`.

## Test senza internet

```bat
python test_news.py
```

## Note

- Il bot notizie usa una sessione Telegram separata (`news_bot.session`), quindi può girare insieme al bot MT5.
- **Non condividere mai** `.env` e `*.session`.
