"""
Configurazione bot Gold Empire -> canale Telegram + MetaTrader 5.

Le credenziali NON stanno in questo file: vanno nel file .env di questa
cartella (copia .env.example in .env e compilalo).
"""
import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

try:
    from dotenv import load_dotenv
    load_dotenv(BASE_DIR / ".env")
except ImportError:
    pass

DATA_DIR = BASE_DIR / "data"
LOG_DIR = BASE_DIR / "logs"
DATA_DIR.mkdir(exist_ok=True)
LOG_DIR.mkdir(exist_ok=True)

DB_PATH = DATA_DIR / "goldempire.db"
LOG_FILE = LOG_DIR / "bot.log"


def _bool(name, default):
    return os.getenv(name, default).strip().lower() in {"1", "true", "yes", "on"}


# =========================
# TELEGRAM
# =========================
API_ID = int(os.getenv("TELEGRAM_API_ID", "0") or 0)
API_HASH = os.getenv("TELEGRAM_API_HASH", "")
SESSION_NAME = os.getenv("TELEGRAM_SESSION_NAME", "goldempire_session")

# Canale sorgente "Gold empire signals room" e tuo canale di destinazione.
SOURCE_CHAT = int(os.getenv("TELEGRAM_SOURCE_CHAT", "0") or 0)
DESTINATION_CHAT = int(os.getenv("TELEGRAM_DESTINATION_CHAT", "0") or 0)

# false = il bot legge il canale sorgente e opera su MT5, ma NON scrive niente
# nel canale di destinazione (niente segnali, chiusure, report, buongiorno).
# Utile per una seconda copia del bot su un altro conto.
PUBLISH_TO_CHANNEL = _bool("PUBLISH_TO_CHANNEL", "true")

# Notifiche per te: un bot Telegram (creato con @BotFather) ti manda in chat privata una copia
# di ogni messaggio pubblicato nel canale, CON il suono. Vuoti = disattivate.
NOTIFY_BOT_TOKEN = os.getenv("NOTIFY_BOT_TOKEN", "").strip()
NOTIFY_CHAT_ID = os.getenv("NOTIFY_CHAT_ID", "").strip()

# Allineamento tra due conti sulla stessa macchina (es. Fortune Prime -> PU Prime).
# SYNC_FILE = percorso del file condiviso (uguale nei due .env); vuoto = disattivato.
# SYNC_ROLE = master (il conto principale: scrive cosa fa) oppure follower
# (la copia: chiude / sposta SL / BE / TP come il master).
SYNC_FILE = os.getenv("SYNC_FILE", "").strip()
SYNC_ROLE = os.getenv("SYNC_ROLE", "").strip().lower()

# ---- Regole di apertura (valgono sul conto principale / bot senza SYNC) ----
def _families(name, default):
    return {int(float(n)) for n in os.getenv(name, default).replace(";", ",").split(",") if n.strip()}


# Massimo operazioni aperte per direzione (2 = max 2 BUY e 2 SELL). 0 = nessun limite.
MAX_PER_DIRECTION = int(os.getenv("MAX_PER_DIRECTION", "2") or 0)
# Una sola operazione per famiglia di segnale e direzione (tutti i 5.x = famiglia 5).
ONE_PER_FAMILY = _bool("ONE_PER_FAMILY", "true")
# Segnali a priorita' bassa: si aprono solo se nella loro direzione non c'e' nulla di aperto.
LOW_PRIORITY_SIGNALS = _families("LOW_PRIORITY_SIGNALS", "4")
# Segnali da non aprire mai. Numero intero = tutta la famiglia (5 = tutti i 5.x),
# numero con decimale = solo quel segnale (5.6 = solo il SIGNAL 5.6).
# Es. EXCLUDED_SIGNALS=5.4,5.5,5.6
EXCLUDED_SIGNALS = {float(n) for n in os.getenv("EXCLUDED_SIGNALS", "").replace(";", ",").split(",") if n.strip()}

# ---- Protezione del conto (pausa automatica; 0 = disattivata) ----
RISK_DAILY_LOSS_PCT = float(os.getenv("RISK_DAILY_LOSS_PCT", "6") or 0)
RISK_MONTHLY_LOSS_PCT = float(os.getenv("RISK_MONTHLY_LOSS_PCT", "20") or 0)

# Copia identica delle operazioni aperte A MANO sul principale (stesso lotto, SL/TP,
# chiusure anche parziali). true su principale E copie per attivarla.
MIRROR_MANUAL = _bool("MIRROR_MANUAL", "false")
# Copia: lotto = lotto del principale x questo numero (es. conto cent: 10 -> 0.01 diventa 0.10).
MIRROR_LOT_MULTIPLIER = float(os.getenv("MIRROR_LOT_MULTIPLIER", "1") or 1)
# Report: operazioni ancora aperte mostrate in pips ("+30 pips running") invece che in $/€.
REPORT_OPEN_IN_PIPS = _bool("REPORT_OPEN_IN_PIPS", "true")
# Report: operazioni prese dallo STORICO di MT5 del conto (tutte quelle chiuse, anche a mano)
# invece che dal database del bot. false = dal database.
REPORT_FROM_MT5 = _bool("REPORT_FROM_MT5", "true")
# Report: riga con il profitto reale del conto (da MT5, nella valuta del conto) sotto il totale pips.
REPORT_ACCOUNT_PROFIT = _bool("REPORT_ACCOUNT_PROFIT", "true")
# Report: riga facoltativa sotto il totale pips (vuoto = nessuna riga, di default).
REPORT_LOT_NOTE = os.getenv("REPORT_LOT_NOTE", "").strip()

# Magic number di EA esterni le cui operazioni vanno trattate come quelle aperte a mano
# (pubblicate nel canale, copiate sulle copie, salvate). Es. EXTRA_MANUAL_MAGICS=111,222,333
EXTRA_MANUAL_MAGICS = {int(n) for n in os.getenv("EXTRA_MANUAL_MAGICS", "").replace(";", ",").split(",")
                       if n.strip()}

# Pausa dell'EA (es. GoldTitan3) da Telegram: nome del file che l'EA controlla in MQL5\Files del
# terminale MT5 del bot. Vuoto = funzione spenta. Es. EA_PAUSE_FILE=GoldTitan3_pausa.txt
EA_PAUSE_FILE = os.getenv("EA_PAUSE_FILE", "").strip()
# true = anche i comandi pausa/play del bot mettono in pausa/riattivano l'EA
EA_PAUSE_WITH_BOT = _bool("EA_PAUSE_WITH_BOT", "false")

# Operazioni aperte A MANO: salvate nel database come le altre (report, "ancora aperte",
# chiusura nel canale). false = come prima (solo copia e messaggi).
MANUAL_IN_REPORTS = _bool("MANUAL_IN_REPORTS", "true")

# Operazione aperta senza SL (o senza TP): il primo SL/TP impostato MODIFICA il messaggio
# di apertura nel canale invece di mandare un messaggio nuovo. false = messaggio nuovo.
OPEN_EDIT_FIRST_LEVELS = _bool("OPEN_EDIT_FIRST_LEVELS", "true")
# La copia non apre un'operazione manuale del principale piu' vecchia di cosi' (secondi).
MIRROR_MAX_DELAY_SECONDS = float(os.getenv("MIRROR_MAX_DELAY_SECONDS", "300"))

# Copia (SYNC_ROLE=follower): secondi di attesa della conferma di apertura del principale.
FOLLOW_WAIT_SECONDS = float(os.getenv("FOLLOW_WAIT_SECONDS", "20"))

# Comandi da "Messaggi salvati" (es. bot3_status, bot3_pausa ...). Non usare bot2_ (e' dell'altro bot).
COMMAND_PREFIX = os.getenv("COMMAND_PREFIX", "bot3_").strip().lower()

# =========================
# MT5
# =========================
MT5_PATH = os.getenv("MT5_PATH", r"C:\Program Files\MetaTrader 5\terminal64.exe")
MT5_LOGIN = int(os.getenv("MT5_LOGIN", "0") or 0)
MT5_PASSWORD = os.getenv("MT5_PASSWORD", "")
MT5_SERVER = os.getenv("MT5_SERVER", "")

# =========================
# TRADING
# =========================
# false = modalita' TEST: copia i messaggi nel canale ma NON apre ordini
# (usa i prezzi scritti nei messaggi del canale sorgente).
TRADING_ENABLED = _bool("TRADING_ENABLED", "true")

MT5_SYMBOL = os.getenv("MT5_SYMBOL", "XAUUSD")
LOT_SIZE = float(os.getenv("LOT_SIZE", "0.01"))
DEVIATION = int(os.getenv("DEVIATION", "50"))
MAGIC_NUMBER = int(os.getenv("MAGIC_NUMBER", "26090110"))
ORDER_COMMENT = os.getenv("ORDER_COMMENT", "GoldEmpire")

# Un segnale di apertura piu' vecchio di cosi' (secondi) viene ignorato
# (es. messaggi recuperati dopo una disconnessione).
MAX_SIGNAL_AGE_SECONDS = float(os.getenv("MAX_SIGNAL_AGE_SECONDS", "120"))

# Distanza massima (in $) tra prezzo di mercato e "Ingresso" del segnale.
# 0 = nessun limite: si apre sempre a mercato.
MAX_ENTRY_DISTANCE = float(os.getenv("MAX_ENTRY_DISTANCE", "0"))

# Ordini pendenti (BUY/SELL LIMIT, BUY/SELL STOP): dopo quanti minuti
# vengono annullati se non eseguiti (0 = restano finche' il canale non li annulla).
PENDING_EXPIRY_MINUTES = float(os.getenv("PENDING_EXPIRY_MINUTES", "1440"))

# Segnali "stop and reverse" (strategia senza TP): un nuovo SIGNAL N in una
# direzione chiude prima tutte le operazioni aperte dello stesso SIGNAL N
# nella direzione opposta. Es. REVERSAL_SIGNALS=5,6
REVERSAL_SIGNALS = {
    int(n) for n in os.getenv("REVERSAL_SIGNALS", "5,6").replace(";", ",").split(",") if n.strip()
}

# Chiusure scritte a parole ("Chiudo ora", "Chiudiamo...", "Non apriamo" in reply).
# false = ignorate: il bot chiude SOLO con i messaggi ufficiali della sala
# (CHIUDI ORA / STOP / OBIETTIVO con il numero del SIGNAL, in reply al segnale).
FREE_CLOSE_ENABLED = _bool("FREE_CLOSE_ENABLED", "false")

# Chiusure scritte a parole senza reply ("Chiudiamo..."): dopo una chiusura,
# per questi minuti altri messaggi simili vengono ignorati (il canale spesso
# scrive 2 messaggi per la stessa chiusura).
FREE_CLOSE_COOLDOWN_MINUTES = float(os.getenv("FREE_CLOSE_COOLDOWN_MINUTES", "10"))

# Dimensione di 1 pip su XAUUSD (0,10 $ come il canale: 35,24 $ = 352,4 pips).
PIP_SIZE = float(os.getenv("PIP_SIZE", "0.1"))

# Ogni quanti secondi il monitor controlla le posizioni chiuse da MT5.
MONITOR_INTERVAL_SECONDS = float(os.getenv("MONITOR_INTERVAL_SECONDS", "3"))
