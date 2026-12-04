"""
BOT NOTIZIE - avvio:  python main.py

Cosa fa:
1. ogni POLL_SECONDS legge le fonti di World Monitor (oro, macro, geopolitica, mondo);
2. se esce una notizia davvero importante la pubblica SUBITO nel canale, tradotta in italiano;
3. ogni mattina alle 6:00 pubblica il buongiorno con il riepilogo delle notizie più importanti;
4. la sera non invia nessun riepilogo.

Nessun collegamento a MT5, nessun trade.
"""
import asyncio
import logging
import sys
import time
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

from telethon import TelegramClient, errors

import analisi
import calendario
import config
import messages
from news_engine import NewsEngine, fetch_all
from storage import Storage
from translator import to_italian

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[
        logging.FileHandler(config.LOG_FILE, encoding="utf-8"),
        logging.StreamHandler(),
    ],
)
log = logging.getLogger("news_bot")

TZ = ZoneInfo(config.TIMEZONE)


def disable_windows_quick_edit():
    """
    Su Windows, cliccando nella finestra del Prompt dei comandi si entra in
    "Modifica rapida" (titolo "Seleziona") e il programma si BLOCCA finché non
    si preme un tasto. Qui la disattiviamo solo per questa finestra, così il
    bot non si ferma più se qualcuno clicca o copia il log.
    """
    if sys.platform != "win32":
        return
    try:
        import ctypes
        kernel32 = ctypes.windll.kernel32
        handle = kernel32.GetStdHandle(-10)          # input della console
        mode = ctypes.c_uint32()
        if kernel32.GetConsoleMode(handle, ctypes.byref(mode)):
            ENABLE_QUICK_EDIT_MODE = 0x0040
            ENABLE_EXTENDED_FLAGS = 0x0080
            kernel32.SetConsoleMode(handle, (mode.value & ~ENABLE_QUICK_EDIT_MODE) | ENABLE_EXTENDED_FLAGS)
            log.info("Modifica rapida della finestra disattivata (cliccare non blocca più il bot).")
    except Exception:
        log.warning("Non riesco a disattivare la Modifica rapida della finestra.")


def in_quiet_hours(now):
    """True se siamo nelle ore di silenzio (QUIET_HOURS, es. "23-6")."""
    if not config.QUIET_HOURS:
        return False
    try:
        start, end = (int(x) for x in config.QUIET_HOURS.split("-"))
    except ValueError:
        return False
    hour = now.hour
    if start <= end:
        return start <= hour < end
    return hour >= start or hour < end


class NewsBot:
    def __init__(self):
        self.storage = Storage()
        self.engine = NewsEngine(self.storage)
        self.client = TelegramClient(
            config.SESSION_NAME, config.API_ID, config.API_HASH,
            connection_retries=5, retry_delay=2, auto_reconnect=True,
        )
        self.channel = None

    async def send(self, text):
        """Pubblica il messaggio e ritorna i messaggi Telegram inviati."""
        if config.DRY_RUN:
            log.info("[DRY_RUN] Messaggio non inviato:\n%s", text)
            return []
        sent = []
        for part in messages.split_message(text):
            while True:
                try:
                    sent.append(await self.client.send_message(
                        self.channel, part, parse_mode="html", link_preview=False
                    ))
                    break
                except errors.FloodWaitError as exc:
                    log.warning("Telegram chiede di aspettare %s secondi", exc.seconds)
                    await asyncio.sleep(exc.seconds + 1)
        return sent

    async def pin_weekly(self, message):
        """Fissa il calendario nuovo e toglie dai fissati quello della settimana prima."""
        old_id = self.storage.get_meta("pinned_weekly_id")
        try:
            if old_id:
                await self.client.unpin_message(self.channel, int(old_id))
            await self.client.pin_message(self.channel, message, notify=False)
            self.storage.set_meta("pinned_weekly_id", message.id)
            log.info("Calendario fissato in alto nel canale.")
        except errors.RPCError as exc:
            log.warning("Non riesco a fissare il calendario (%s): serve il permesso di "
                        "fissare i messaggi nel canale/gruppo.", exc.__class__.__name__)

    # ---------- notizie istantanee ----------
    async def poll_news(self):
        first_run = self.storage.get_meta("initialized") is None
        items = await asyncio.to_thread(fetch_all)
        touched = self.engine.ingest(items)
        log.info("Lette %d notizie, %d nuove storie/aggiornamenti", len(items), len(touched))

        if first_run:
            # Primo avvio in assoluto: non inviamo tutto l'arretrato,
            # le notizie restano solo per il riepilogo del mattino.
            for sid in touched:
                self.storage.mark_sent(sid, 0)
            self.storage.set_meta("initialized", "1")
            log.info("Primo avvio: notizie attuali memorizzate senza inviarle.")
            return

        now_local = datetime.now(TZ)
        if in_quiet_hours(now_local):
            return

        # Controlliamo tutte le storie recenti non ancora inviate: così una notizia
        # confermata più tardi da altre fonti
        # può partire al giro successivo.
        since = time.time() - config.MAX_INSTANT_AGE_HOURS * 3600
        recent_ids = [s["id"] for s in self.storage.stories_since(since)]
        midnight = now_local.replace(hour=0, minute=0, second=0, microsecond=0).timestamp()
        candidates = self.engine.instant_candidates(recent_ids)
        if not candidates:
            return
        # Se arrivano più notizie importanti insieme, parte solo la più importante.
        # Le altre non vengono più inviate come ULTIM'ORA: restano per il riepilogo.
        best, others = candidates[0], candidates[1:]
        for info in others:
            self.storage.mark_sent(info["story_id"], 0)
            log.info("Saltata (insieme a una più importante, score %d): %s",
                     info["score"], info["title"])
        # MAX_ALERTS_PER_DAY=0 vuol dire nessun limite.
        if (config.MAX_ALERTS_PER_DAY > 0
                and self.storage.alerts_sent_since(midnight) >= config.MAX_ALERTS_PER_DAY):
            log.info("Già inviate %d ultim'ora oggi: le altre vanno nel riepilogo di domani.",
                     config.MAX_ALERTS_PER_DAY)
            return
        title_it = await asyncio.to_thread(to_italian, best["title"])
        # Solo il titolo: niente sottotitolo o pezzi di articolo, per tutte le fonti.
        text = messages.format_alert(
            best["level"], best["category"], title_it, "",
            best["source"], best["num_sources"], best["link"],
        )
        try:
            await self.send(text)
        except errors.RPCError as exc:
            log.error("Telegram non accetta il messaggio nel canale %s: %s. "
                      "Controlla NEWS_CHANNEL e che il tuo account possa scriverci.",
                      config.NEWS_CHANNEL, exc.__class__.__name__)
            return
        self.storage.mark_sent(best["story_id"], time.time())
        log.info("Inviata (score %d): %s", best["score"], best["title"])

    async def heartbeat_loop(self):
        """Una riga all'ora nel log: se mancano, il bot era fermo o il PC spento."""
        while True:
            await asyncio.sleep(3600)
            log.info("Bot attivo.")

    async def news_loop(self):
        while True:
            try:
                await self.poll_news()
                self.storage.cleanup()
            except Exception:
                log.exception("Errore durante il controllo delle notizie")
            await asyncio.sleep(config.POLL_SECONDS)

    # ---------- buongiorno delle 6:00 ----------
    async def send_morning(self, now_local):
        await self.send(messages.format_morning(now_local))
        log.info("Buongiorno inviato.")

    async def morning_loop(self):
        while True:
            try:
                now_local = datetime.now(TZ)
                start = now_local.replace(
                    hour=config.MORNING_HOUR, minute=config.MORNING_MINUTE,
                    second=0, microsecond=0,
                )
                today = now_local.date().isoformat()
                # Finestra di 1 ora: se il PC era spento alle 6:00 ma riparte
                # entro le 7:00, il buongiorno viene comunque inviato una volta.
                # Sabato e domenica (giorni fuori da RECAP_DAYS) niente buongiorno.
                if (now_local.weekday() in config.RECAP_DAYS
                        and start <= now_local < start + timedelta(hours=1)
                        and self.storage.get_meta("last_morning") != today):
                    await self.send_morning(now_local)
                    self.storage.set_meta("last_morning", today)
            except Exception:
                log.exception("Errore durante l'invio del buongiorno")
            await asyncio.sleep(30)

    # ---------- analisi del giorno (news rosse USD) ----------
    async def analysis_loop(self):
        while True:
            wait = 30
            try:
                now_local = datetime.now(TZ)
                start = now_local.replace(
                    hour=config.ANALYSIS_HOUR, minute=config.ANALYSIS_MINUTE,
                    second=0, microsecond=0,
                )
                today = now_local.date().isoformat()
                # Una volta al giorno, entro un'ora dall'orario (se il PC era spento).
                if (start <= now_local < start + timedelta(hours=1)
                        and self.storage.get_meta("last_analysis") != today):
                    text = await asyncio.to_thread(analisi.build_daily_analysis, now_local)
                    if text:
                        await self.send(text)
                        log.info("Analisi del giorno inviata.")
                    else:
                        log.info("Oggi nessuna news rossa USD: niente analisi.")
                    self.storage.set_meta("last_analysis", today)
            except Exception:
                log.exception("Errore durante l'analisi del giorno: riprovo tra 5 minuti")
                wait = 300
            await asyncio.sleep(wait)

    # ---------- calendario economico del lunedì ----------
    async def weekly_loop(self):
        while True:
            wait = 30
            try:
                now_local = datetime.now(TZ)
                start = now_local.replace(
                    hour=config.WEEKLY_HOUR, minute=config.WEEKLY_MINUTE,
                    second=0, microsecond=0,
                )
                year, week, _ = now_local.isocalendar()
                week_key = f"{year}-W{week}"
                # Come il buongiorno: finestra di 1 ora, una sola volta a settimana.
                if (now_local.weekday() == config.WEEKLY_DAY
                        and start <= now_local < start + timedelta(hours=1)
                        and self.storage.get_meta("last_weekly") != week_key):
                    text = await asyncio.to_thread(calendario.build_weekly_message, now_local)
                    sent = await self.send(text)
                    self.storage.set_meta("last_weekly", week_key)
                    if sent and config.WEEKLY_PIN:
                        await self.pin_weekly(sent[0])
                    log.info("Calendario economico della settimana inviato.")
            except Exception:
                log.exception("Errore durante l'invio del calendario: riprovo tra 5 minuti")
                wait = 300
            await asyncio.sleep(wait)

    # ---------- avvio ----------
    async def run(self):
        if not config.API_ID or not config.API_HASH:
            raise SystemExit("Configura TELEGRAM_API_ID e TELEGRAM_API_HASH nel file .env")
        if not config.NEWS_CHANNEL:
            raise SystemExit("Configura NEWS_CHANNEL nel file .env (usa trova_canale.py)")

        await self.client.connect()
        if not await self.client.is_user_authorized():
            raise SystemExit("Account non collegato: esegui prima  python login.py")

        await self.client.get_dialogs()  # carica i canali per trovare l'ID
        self.channel = await self.client.get_entity(config.NEWS_CHANNEL)
        title = getattr(self.channel, "title", config.NEWS_CHANNEL)
        # Un gruppo "normale" trasformato in supergruppo resta visibile con il vecchio ID,
        # ma non si può più scriverci: Telegram risponde PeerIdInvalidError.
        if getattr(self.channel, "deactivated", False) or getattr(self.channel, "migrated_to", None):
            raise SystemExit(
                f"Il gruppo '{title}' (ID {config.NEWS_CHANNEL}) è stato trasformato in "
                "supergruppo e il vecchio ID non funziona più. Lancia trova_canale.py e "
                "metti in NEWS_CHANNEL il nuovo ID (quello che inizia con -100)."
            )
        log.info("Bot notizie avviato. Canale: %s (ID %s)", title, config.NEWS_CHANNEL)
        if config.DRY_RUN:
            log.info("Modalità DRY_RUN attiva: nessun messaggio verrà pubblicato.")
        if config.DEEPL_API_KEY:
            log.info("Traduzione: DeepL API Free.")
        else:
            log.info("DEEPL_API_KEY non impostata: traduzione con Google Translate gratuito.")

        loops = [self.news_loop(), self.morning_loop(), self.heartbeat_loop()]
        if config.WEEKLY_ENABLED:
            loops.append(self.weekly_loop())
        if config.ANALYSIS_ENABLED:
            loops.append(self.analysis_loop())
        await asyncio.gather(*loops)


if __name__ == "__main__":
    disable_windows_quick_edit()
    try:
        asyncio.run(NewsBot().run())
    except KeyboardInterrupt:
        log.info("Bot fermato.")
