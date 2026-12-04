"""
Configurazione del bot notizie.

Tutti i valori si cambiano dal file .env (vedi .env.example).
Questo bot NON usa MT5 e NON fa trading: pubblica solo notizie.
"""
import os
from pathlib import Path

try:
    from dotenv import load_dotenv
    load_dotenv(Path(__file__).resolve().parent / ".env")
except ImportError:
    pass

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
LOG_DIR = BASE_DIR / "logs"
DATA_DIR.mkdir(exist_ok=True)
LOG_DIR.mkdir(exist_ok=True)

DB_PATH = DATA_DIR / "news.db"
LOG_FILE = LOG_DIR / "news_bot.log"


def _bool(name, default):
    return os.getenv(name, default).strip().lower() in {"1", "true", "yes", "on"}


# =========================
# TELEGRAM (Telethon, account utente)
# =========================
API_ID = int(os.getenv("TELEGRAM_API_ID", "0"))
API_HASH = os.getenv("TELEGRAM_API_HASH", "")
SESSION_NAME = str(BASE_DIR / os.getenv("NEWS_SESSION_NAME", "news_bot"))
NEWS_CHANNEL = int(os.getenv("NEWS_CHANNEL", "0"))

# =========================
# ORARI
# =========================
TIMEZONE = os.getenv("TIMEZONE", "Europe/Rome")
MORNING_HOUR = int(os.getenv("MORNING_HOUR", "6"))
MORNING_MINUTE = int(os.getenv("MORNING_MINUTE", "0"))
# Giorni in cui esce il buongiorno: 0 = lunedì ... 6 = domenica (di base lunedì-venerdì).
# Vuoto (RECAP_DAYS=) = nessun buongiorno.
RECAP_DAYS = {int(d) for d in os.getenv("RECAP_DAYS", "0,1,2,3,4").split(",") if d.strip()}

# Calendario economico della settimana (solo USD).
# WEEKLY_DAY: 0 = lunedì, 1 = martedì, ... 6 = domenica.
WEEKLY_ENABLED = os.getenv("WEEKLY_ENABLED", "true").strip().lower() in {"1", "true", "yes", "on"}
WEEKLY_DAY = int(os.getenv("WEEKLY_DAY", "0"))
WEEKLY_HOUR = int(os.getenv("WEEKLY_HOUR", "10"))
WEEKLY_MINUTE = int(os.getenv("WEEKLY_MINUTE", "0"))
# Analisi del giorno su XAU/USD: alle 12:00, solo nei giorni con news rosse USD.
ANALYSIS_ENABLED = os.getenv("ANALYSIS_ENABLED", "true").strip().lower() in {"1", "true", "yes", "on"}
ANALYSIS_HOUR = int(os.getenv("ANALYSIS_HOUR", "12"))
ANALYSIS_MINUTE = int(os.getenv("ANALYSIS_MINUTE", "0"))
# Account Myfxbook per il sentiment (SOLO nel .env, mai nel codice). Vuoti = niente sentiment.
MYFXBOOK_EMAIL = os.getenv("MYFXBOOK_EMAIL", "").strip()
MYFXBOOK_PASSWORD = os.getenv("MYFXBOOK_PASSWORD", "").strip()

# Fissa il calendario in alto nel canale (e toglie quello della settimana prima).
WEEKLY_PIN = os.getenv("WEEKLY_PIN", "true").strip().lower() in {"1", "true", "yes", "on"}

POLL_SECONDS = int(os.getenv("POLL_SECONDS", "120"))
# Le ricerche su Google News si rifanno al massimo ogni N minuti (evita l'errore 429).
GOOGLE_NEWS_MINUTES = int(os.getenv("GOOGLE_NEWS_MINUTES", "10"))
QUIET_HOURS = os.getenv("QUIET_HOURS", "").strip()

# =========================
# FILTRO IMPORTANZA
# =========================
INSTANT_THRESHOLD = int(os.getenv("INSTANT_THRESHOLD", "90"))
# Argomenti delle ULTIM'ORA (togli "petrolio" per non riceverle più sul petrolio).
NEWS_TOPICS = {t.strip() for t in os.getenv("NEWS_TOPICS", "oro,dollaro,petrolio").split(",") if t.strip()}
# Dopo un'ULTIM'ORA su un argomento, per N minuti non ne parte un'altra sullo stesso
# argomento, a meno che non sia enorme (record, crollo/rally fortissimo). 0 = nessuna pausa.
TOPIC_PAUSE_MINUTES = int(os.getenv("TOPIC_PAUSE_MINUTES", "0"))
# Testate minime per una ULTIM'ORA: 1 = solo agenzie (Reuters, Bloomberg...),
# 2 = + grandi testate (CNBC, Kitco, FT...), 3 = + siti di mercato (FXStreet, Investing...).
MAX_SOURCE_TIER = int(os.getenv("MAX_SOURCE_TIER", "3"))
# Quante notizie "ULTIM'ORA" al massimo al giorno (dalla mezzanotte). 0 = nessun limite.
# Se in un controllo ci sono più notizie importanti insieme, parte solo la più importante.
MAX_ALERTS_PER_DAY = int(os.getenv("MAX_ALERTS_PER_DAY", "0"))

# Notizie più vecchie di così non vengono mai inviate come "istantanee".
MAX_INSTANT_AGE_HOURS = 3
# Il riepilogo del mattino guarda le notizie delle ultime N ore.
RECAP_WINDOW_HOURS = 24

# =========================
# TRADUZIONE (DeepL API Free)
# =========================
# Chiave gratuita da https://www.deepl.com/pro-api (piano "DeepL API Free").
# Se manca, o se la quota mensile gratuita finisce, si usa Google Translate gratuito.
DEEPL_API_KEY = os.getenv("DEEPL_API_KEY", "").strip()

DRY_RUN = _bool("DRY_RUN", "false")
