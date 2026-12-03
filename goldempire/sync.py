"""
Allineamento tra due bot sulla stessa macchina (es. Fortune Prime -> PU Prime).

Il bot "master" scrive in un file SQLite condiviso (SYNC_FILE) cosa succede alle
sue operazioni: chiusura, SL spostato, BE, TP cambiato. Il bot "follower" legge
il file e fa lo stesso sulla sua operazione collegata allo STESSO segnale del
canale sorgente (stesso source_message_id: i due bot leggono lo stesso canale).
"""
import json
import sqlite3
from datetime import datetime, timezone

from config import SYNC_FILE, SYNC_ROLE

IS_MASTER = bool(SYNC_FILE) and SYNC_ROLE == "master"
IS_FOLLOWER = bool(SYNC_FILE) and SYNC_ROLE == "follower"


def _connect():
    conn = sqlite3.connect(SYNC_FILE, timeout=30)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA journal_mode=WAL")
    conn.execute("PRAGMA busy_timeout=30000")
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS sync_events (
            id                INTEGER PRIMARY KEY AUTOINCREMENT,
            source_message_id INTEGER NOT NULL,
            kind              TEXT NOT NULL,   -- CLOSE, SL, BE, TP
            value             REAL,
            created_at        TEXT
        )
        """
    )
    # Colonna aggiunta dopo (file gia' esistenti): dati extra in JSON (es. ADOPT).
    columns = {r["name"] for r in conn.execute("PRAGMA table_info(sync_events)")}
    if "data" not in columns:
        conn.execute("ALTER TABLE sync_events ADD COLUMN data TEXT")
    return conn


def publish(source_message_id, kind, value=None, data=None):
    """
    Solo il master scrive. kind: OPEN / SKIP (segnale aperto o no), CLOSE,
    SL (value=prezzo), BE, TP (value=prezzo, 0=nessuno), ADOPT (operazione
    aperta a mano collegata a un segnale; data = direzione, SL, TP, segnale).
    """
    if not IS_MASTER:
        return
    with _connect() as conn:
        conn.execute(
            "INSERT INTO sync_events (source_message_id, kind, value, created_at, data) VALUES (?, ?, ?, ?, ?)",
            (int(source_message_id), kind, None if value is None else float(value),
             datetime.now(timezone.utc).isoformat(), None if data is None else json.dumps(data)),
        )


def find_decision(source_message_id):
    """Cosa ha deciso il principale su un segnale: 'OPEN', 'SKIP' o None (non ancora)."""
    with _connect() as conn:
        row = conn.execute(
            "SELECT kind FROM sync_events WHERE source_message_id = ? AND kind IN ('OPEN', 'SKIP') "
            "ORDER BY id DESC LIMIT 1",
            (int(source_message_id),),
        ).fetchone()
        return row["kind"] if row else None


def events_by_source():
    """{source_message_id: [(kind, value, data), ...]} in ordine: storia di ogni segnale sul principale."""
    out = {}
    for event in read_after(0):
        out.setdefault(event["source_message_id"], []).append((event["kind"], event["value"], event["data"]))
    return out


def max_id():
    """Ultimo numero di evento scritto nel file (0 se vuoto)."""
    with _connect() as conn:
        row = conn.execute("SELECT MAX(id) AS m FROM sync_events").fetchone()
        return int(row["m"] or 0)


def read_after(last_id):
    with _connect() as conn:
        rows = conn.execute(
            "SELECT * FROM sync_events WHERE id > ? ORDER BY id", (int(last_id),)
        ).fetchall()
        events = [dict(r) for r in rows]
        for event in events:
            event["data"] = json.loads(event["data"]) if event.get("data") else None
        return events
