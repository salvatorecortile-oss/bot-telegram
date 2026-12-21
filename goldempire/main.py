"""
BOT GOLD EMPIRE -> canale Telegram + MetaTrader 5

1. Legge i messaggi del canale "Gold empire signals room".
2. VENDI/COMPRA XAUUSD   -> apre subito a mercato su MT5 (SL = Stop,
                            TP = Obiettivo / Obiettivo 1) e pubblica il
                            segnale riformattato nel tuo canale con l'entry reale.
3. OBIETTIVO RAGGIUNTO   -> chiude (se MT5 non l'ha gia' chiusa al TP).
4. STOP A PAREGGIO       -> sposta lo SL al prezzo d'ingresso reale (BE).
5. STOP                  -> chiude (se MT5 non l'ha gia' chiusa allo SL).
6. CHIUSA                -> chiude subito a mercato.

Gli aggiornamenti sono collegati al segnale tramite la reply Telegram
(riserva: ultimo "SIGNAL N" ancora aperto). BUY e SELL possono essere
aperti contemporaneamente: ogni segnale e' una posizione a se'.

Avvio:  python main.py
"""
import asyncio
from types import SimpleNamespace
import json
import os
import re
import logging
import sys
import time
from datetime import datetime, timezone

from telethon import events

import database as db
from config import (
    COMMAND_PREFIX,
    DESTINATION_CHAT,
    LOG_FILE,
    LOT_SIZE,
    MAGIC_NUMBER,
    MAX_ENTRY_DISTANCE,
    MAX_SIGNAL_AGE_SECONDS,
    EXTRA_MANUAL_MAGICS,
    MANUAL_IN_REPORTS,
    MIRROR_LOT_MULTIPLIER,
    OPEN_EDIT_FIRST_LEVELS,
    MIRROR_MANUAL,
    MIRROR_MAX_DELAY_SECONDS,
    MONITOR_INTERVAL_SECONDS,
    EXCLUDED_SIGNALS,
    FOLLOW_WAIT_SECONDS,
    FREE_CLOSE_COOLDOWN_MINUTES,
    FREE_CLOSE_ENABLED,
    LOW_PRIORITY_SIGNALS,
    MAX_PER_DIRECTION,
    ONE_PER_FAMILY,
    RISK_DAILY_LOSS_PCT,
    RISK_MONTHLY_LOSS_PCT,
    PENDING_EXPIRY_MINUTES,
    PUBLISH_TO_CHANNEL,
    REVERSAL_SIGNALS,
    MT5_SYMBOL,
    PIP_SIZE,
    SOURCE_CHAT,
    TRADING_ENABLED,
    EA_PAUSE_FILE,
    EA_PAUSE_WITH_BOT,
)
from messages import (
    calculate_pips,
    classify_stop_close,
    help_message,
    paused_message,
    play_message,
    restart_message,
    stopped_message,
)
import signal_parser as sp
from signal_parser import parse_signal


def setup_logging():
    logger = logging.getLogger()
    logger.setLevel(logging.INFO)
    if logger.handlers:
        return logger
    formatter = logging.Formatter(
        "%(asctime)s.%(msecs)03d | %(levelname)s | %(message)s",
        datefmt="%d/%m/%Y %H:%M:%S",
    )
    for handler in (logging.StreamHandler(), logging.FileHandler(LOG_FILE, encoding="utf-8")):
        handler.setFormatter(formatter)
        logger.addHandler(handler)
    logging.getLogger("telethon").setLevel(logging.WARNING)
    return logger


logger = setup_logging()

# Import dopo il logging: telegram_client si ferma subito se manca la config.
from telegram_client import client  # noqa: E402
from telegram_sender import (  # noqa: E402
    send_be_applied_message,
    send_close_message,
    send_open_message,
    edit_open_message,
    send_sl_updated_message,
    send_text,
    send_tp_updated_message,
)
import reports  # noqa: E402
import messages  # noqa: E402
from messages import GOOD_MORNING_MESSAGE_TEMPLATE  # noqa: E402
import mt5_executor as mt5x  # noqa: E402
import sync  # noqa: E402


# ============================================================
# STATO
# ============================================================
# RUNNING -> normale | PAUSED -> nessun nuovo trade, gestisce gli aperti
# STOPPED -> posizioni chiuse, non ascolta piu' il canale
BOT_STATE = "RUNNING"
MT5_READY = False

_locks = {}


def get_lock(source_message_id):
    lock = _locks.get(source_message_id)
    if lock is None:
        lock = asyncio.Lock()
        _locks[source_message_id] = lock
    return lock


def current_pip_size():
    return mt5x.pip_size() if TRADING_ENABLED and MT5_READY else PIP_SIZE


# ============================================================
# APERTURA
# ============================================================

async def handle_open(message, signal):
    """
    Apre il segnale. Sul conto principale (SYNC_ROLE=master) scrive anche nel
    file condiviso se l'ha aperto o no: le copie aprono solo quello che ha
    aperto il principale.
    """
    opened = await _handle_open(message, signal)
    if sync.IS_MASTER and opened is not None:
        sync.publish(message.id, "OPEN" if opened else "SKIP")


def signal_family(signal_no):
    """5.3 -> 5 (tutti i 5.x sono la famiglia 5), 6 -> 6, None -> None."""
    return None if signal_no is None else int(float(signal_no))


def _fmt_signal_no(n):
    return str(int(n)) if float(n) == int(n) else str(n)


def excluded_reason(signal_no):
    """Motivo se il segnale e' escluso da EXCLUDED_SIGNALS (famiglia intera o singolo 5.x)."""
    if signal_no is None:
        return None
    family = signal_family(signal_no)
    if float(family) in EXCLUDED_SIGNALS:
        return f"SIGNAL {family} escluso (EXCLUDED_SIGNALS)"
    if float(signal_no) in EXCLUDED_SIGNALS:
        return f"SIGNAL {_fmt_signal_no(signal_no)} escluso (EXCLUDED_SIGNALS)"
    return None


def open_limit_reason(signal):
    """
    Regole di apertura (conto principale o bot senza SYNC). None = si puo' aprire.
    - massimo MAX_PER_DIRECTION operazioni per direzione (BUY / SELL)
    - massimo 1 operazione per famiglia di segnale e direzione (5.x = famiglia 5)
    - segnali a priorita' bassa (SIGNAL 4) solo se nella direzione non c'e' nulla
    - segnali esclusi mai
    """
    family = signal_family(signal.get("signal_no"))
    direction = signal["direction"]
    excluded = excluded_reason(signal.get("signal_no"))
    if excluded:
        return excluded
    # Le operazioni aperte a mano (salvate con numero negativo) non tolgono posto ai segnali.
    same_dir = [r for r in db.get_open_signals() + db.get_pending_signals()
                if r["direction"] == direction and r["source_message_id"] > 0]
    if MAX_PER_DIRECTION and len(same_dir) >= MAX_PER_DIRECTION:
        return f"gia' {len(same_dir)} operazioni {direction} aperte (massimo {MAX_PER_DIRECTION})"
    if ONE_PER_FAMILY and family is not None:
        for r in same_dir:
            if signal_family(r["signal_no"]) == family:
                return f"SIGNAL {family} {direction} gia' aperto (SIGNAL {r['signal_no']})"
    if family in LOW_PRIORITY_SIGNALS and same_dir:
        return (f"SIGNAL {family} ha priorita' bassa: si apre solo se non ci sono altre {direction} "
                f"(aperte: {', '.join(str(r['signal_no']) for r in same_dir)})")
    return None


async def wait_master_decision(source_id):
    """Copia: aspetta che il principale dica se ha aperto il segnale ('OPEN'/'SKIP'/None)."""
    deadline = time.monotonic() + FOLLOW_WAIT_SECONDS
    while True:
        decision = await asyncio.to_thread(sync.find_decision, source_id)
        if decision is not None or time.monotonic() >= deadline:
            return decision
        await asyncio.sleep(0.5)


async def _handle_open(message, signal):
    """True = aperta (o ordine pendente piazzato), False = non aperta, None = gia' gestita."""
    source_id = message.id

    # SIGNAL 5 / 6 (stop and reverse): prima si chiudono le operazioni dello
    # stesso SIGNAL nella direzione opposta, anche se il segnale e' in ritardo.
    if is_reversal_signal(signal):
        await close_opposite_for_reversal(signal, source_id)

    # "Se dovesse arrivare un altro segnale N di oggi non lo apriamo"
    if signal.get("signal_no") is not None and db.was_sent(block_key(signal["signal_no"])):
        logger.warning("🚫 SIGNAL %s BLOCCATO PER OGGI dal canale: #%s non aperto.",
                       signal["signal_no"], source_id)
        if db.insert_signal(source_id, signal):
            db.set_status(source_id, "BLOCKED_BY_CHANNEL")
            return False
        return None

    age = (datetime.now(timezone.utc) - message.date).total_seconds()
    if age > MAX_SIGNAL_AGE_SECONDS:
        if db.get_signal(source_id) is not None:
            return None  # segnale gia' gestito, ora solo modificato dalla Sala: niente da fare
        logger.warning("⏭️ SEGNALE #%s TROPPO VECCHIO (%.0fs): ignorato.", source_id, age)
        return False

    async with get_lock(source_id):
        if not db.insert_signal(source_id, signal):
            return None  # gia' gestito

        logger.info(
            "🎯 SIGNAL %s | %s XAUUSD | Ingresso %.2f | SL %.2f | TP %s%s | #%s",
            signal["signal_no"], signal["direction"], signal["entry"], signal["sl"],
            f"{signal['tp']:.2f}" if signal["tp"] else "nessuno (chiusura a segnale)",
            f" (obiettivo 1 di {signal['targets_total']})" if signal["targets_total"] > 1 else "",
            source_id,
        )

        if BOT_STATE == "PAUSED":
            logger.warning("⏸️ BOT IN PAUSA: trade non aperto | #%s", source_id)
            db.set_status(source_id, "PAUSED_NO_NEW_TRADE")
            return False

        if sync.IS_FOLLOWER:
            # Copia: apre solo se il conto principale ha aperto lo stesso segnale.
            decision = await wait_master_decision(source_id)
            if decision != "OPEN":
                logger.info("⏭️ SIGNAL %s non aperto: %s | #%s", signal["signal_no"],
                            "il conto principale non l'ha aperto" if decision == "SKIP"
                            else "nessuna conferma dal conto principale", source_id)
                db.set_status(source_id, "NOT_OPENED_BY_MASTER")
                return False
        else:
            pause = risk_pause_reason()
            if pause:
                logger.warning("🛑 PROTEZIONE CONTO: trade non aperto (%s) | #%s", pause, source_id)
                db.set_status(source_id, "PAUSED_RISK", error=pause)
                return False
            limit = open_limit_reason(signal)
            if limit:
                logger.info("⏭️ SIGNAL %s %s non aperto: %s | #%s",
                            signal["signal_no"], signal["direction"], limit, source_id)
                db.set_status(source_id, "SKIPPED_LIMIT", error=limit)
                return False

        if TRADING_ENABLED:
            if not MT5_READY:
                logger.error("❌ MT5 NON PRONTO: trade non aperto | #%s", source_id)
                db.set_status(source_id, "MT5_NOT_READY")
                return False
            try:
                if signal.get("order_type", "MARKET") == "MARKET":
                    result = await asyncio.to_thread(mt5x.open_market_order, signal)
                else:
                    result = await asyncio.to_thread(mt5x.place_pending_order, signal)
            except ValueError as exc:
                logger.warning("⏭️ TRADE NON APERTO | #%s | %s", source_id, exc)
                db.set_status(source_id, "SKIPPED", error=str(exc))
                return False
            except Exception as exc:
                logger.exception("❌ ERRORE APERTURA | #%s", source_id)
                db.set_status(source_id, "ERROR", error=str(exc))
                # Ordine eseguito ma ticket non trovato: la posizione c'e' (verra'
                # recuperata dal controllo periodico), quindi le copie aprono lo stesso.
                return "ticket della posizione non trovato" in str(exc)
            if isinstance(result, mt5x.PendingResult):
                db.mark_pending(source_id, result.order_ticket)
                logger.info(
                    "🕓 %s %s PIAZZATO | Order %s @ %.2f | pubblicato nel canale quando viene eseguito",
                    signal["direction"], signal["order_type"], result.order_ticket, result.price,
                )
                return True
            position_ticket, open_price = result.position_ticket, result.price
            volume, sl, tp = result.volume, result.sl, result.tp
            logger.info(
                "✅ APERTO SU MT5 | Position %s | %s %.2f lotti @ %.2f",
                position_ticket, signal["direction"], volume, open_price,
            )
        else:
            # Modalita' TEST: nessun ordine, si usa l'ingresso del segnale.
            position_ticket, open_price = None, signal["entry"]
            volume, sl, tp = 0.0, signal["sl"], signal["tp"]
            logger.info(
                "🧪 TEST (nessun ordine MT5) | apertura simulata @ %.2f%s", open_price,
                f" (ordine {signal['order_type']} considerato eseguito)"
                if signal.get("order_type", "MARKET") != "MARKET" else "",
            )

        db.mark_opened(source_id, position_ticket, open_price, volume, sl, tp)
        await publish_open(source_id, signal["direction"], open_price, sl, tp)
        return True


def is_reversal_signal(signal):
    """
    Inversione automatica solo per le strategie senza TP del SIGNAL 5
    (5.1 ... 5.8, o "SIGNAL 5" del vecchio formato), sempre sul numero esatto:
    un 5.3 chiude solo un 5.3. I segnali con TP (es. SIGNAL 4 e 6) non si
    chiudono mai con un segnale nuovo: solo con TP/SL o "CHIUDI ORA".
    """
    signal_no = signal.get("signal_no")
    if signal_no is None or signal.get("tp"):
        return False
    return int(signal_no) in REVERSAL_SIGNALS


async def close_opposite_for_reversal(signal, source_id):
    """
    Nuovo SIGNAL N BUY -> chiude tutti i SELL del SIGNAL N (e viceversa),
    pubblicando la chiusura di ciascuno. Gli altri SIGNAL non vengono toccati.
    """
    opposite = "SELL" if signal["direction"] == "BUY" else "BUY"
    rows = db.get_active_by_signal_no(signal["signal_no"], opposite)
    if not rows:
        return
    if db.get_signal(source_id) is not None:
        return  # messaggio gia' gestito

    logger.info(
        "🔄 INVERSIONE SIGNAL %s -> %s | chiudo %d operazioni %s",
        signal["signal_no"], signal["direction"], len(rows), opposite,
    )
    for row in rows:
        row_id = row["source_message_id"]
        async with get_lock(row_id):
            current = db.get_signal(row_id)
            live = TRADING_ENABLED and (current["position_ticket"] or current["order_ticket"])
            if live and not MT5_READY:
                logger.error("❌ MT5 NON PRONTO: inversione non eseguita per #%s", row_id)
                continue
            try:
                if current["status"] == db.PENDING_STATUS:
                    if live:
                        await asyncio.to_thread(mt5x.cancel_pending_order, current["order_ticket"])
                    db.finish_pending(row_id, "CANCELED")
                    logger.info("🚫 INVERSIONE: ordine pendente #%s annullato", row_id)
                    continue
                if current["status"] != db.OPEN_STATUS:
                    continue
                if live:
                    if await asyncio.to_thread(mt5x.is_position_open, current["position_ticket"]):
                        price = await asyncio.to_thread(mt5x.close_position, current["position_ticket"])
                        await finalize_close(current, "CLOSED_MANUAL", price)
                    else:
                        await finalize_if_closed_on_mt5(current)
                else:
                    # Modalita' TEST: chiusura simulata all'ingresso del nuovo segnale.
                    await finalize_close(current, "CLOSED_MANUAL", signal["entry"])
            except Exception:
                logger.exception("❌ ERRORE CHIUSURA PER INVERSIONE | #%s", row_id)


async def publish_open(source_id, direction, open_price, sl, tp):
    try:
        sent = await send_open_message(direction, open_price, sl, tp)
        if sent is None:
            return  # PUBLISH_TO_CHANNEL=false: nessun messaggio nel canale
        db.set_destination_message(source_id, sent.id)
        logger.info("📤 SEGNALE PUBBLICATO | Destination #%s", sent.id)
    except Exception:
        logger.exception("❌ ERRORE INVIO SEGNALE NEL CANALE | #%s", source_id)


# ============================================================
# ORDINI PENDENTI (LIMIT / STOP)
# ============================================================

async def refresh_pending(row):
    """
    Controlla un ordine pendente: se eseguito lo registra e lo pubblica nel
    canale con l'entry reale; se annullato dal broker o scaduto lo chiude.
    Da chiamare con il lock del segnale.
    """
    source_id = row["source_message_id"]
    fill = await asyncio.to_thread(mt5x.check_pending_order, row["order_ticket"])

    if fill is None:
        if PENDING_EXPIRY_MINUTES > 0 and row["pending_since"]:
            age = datetime.now(timezone.utc) - datetime.fromisoformat(row["pending_since"])
            if age.total_seconds() > PENDING_EXPIRY_MINUTES * 60:
                if await asyncio.to_thread(mt5x.cancel_pending_order, row["order_ticket"]):
                    db.finish_pending(source_id, "EXPIRED")
                    logger.info("⌛ ORDINE PENDENTE SCADUTO E ANNULLATO | Order %s | #%s",
                                row["order_ticket"], source_id)
        return

    if not fill["filled"]:
        db.finish_pending(source_id, "CANCELED")
        logger.info("🚫 ORDINE PENDENTE ANNULLATO SU MT5 | Order %s | #%s", row["order_ticket"], source_id)
        return

    db.mark_opened(source_id, fill["position_ticket"], fill["price"], fill["volume"], row["sl"], row["tp"])
    logger.info(
        "✅ ORDINE %s ESEGUITO | Position %s | %s @ %.2f",
        row["order_type"], fill["position_ticket"], row["direction"], fill["price"],
    )
    await publish_open(source_id, row["direction"], fill["price"], row["sl"], row["tp"])


# ============================================================
# AGGIORNAMENTI (TP / BE / STOP / CHIUSA)
# ============================================================

async def reply_is_unknown_open(reply_to):
    """
    True se il messaggio a cui si risponde e' un'APERTURA che questo bot non ha
    (es. segnale arrivato mentre la VPS era spenta): in quel caso l'aggiornamento
    riguarda quel segnale e non va applicato a un'altra operazione dello stesso SIGNAL.
    """
    try:
        original = await client.get_messages(SOURCE_CHAT, ids=int(reply_to))
    except Exception:
        logger.exception("❌ Messaggio #%s (a cui si risponde) non leggibile: aggiornamento ignorato", reply_to)
        return True
    if original is None:
        return False
    parsed = parse_signal(getattr(original, "raw_text", "") or "")
    return bool(parsed and parsed["action"] == "OPEN")


def find_signal_row(message, signal):
    reply_to = getattr(message, "reply_to_msg_id", None)
    if reply_to:
        row = db.get_signal(reply_to)
        if row is not None:
            return row
    # Riserva: messaggio non in reply (o reply a un messaggio sconosciuto).
    return db.get_latest_open_by_signal_no(signal.get("signal_no"))


async def finalize_close(row, close_status, close_price):
    """Registra la chiusura (una sola volta) e la comunica nel canale."""
    pips = calculate_pips(row["open_price"], close_price, row["direction"], current_pip_size())
    if close_status == "CLOSED_SL":
        close_status = classify_stop_close(pips, bool(row["be_applied"]))
        if close_status == "CLOSED_SL" and pips > 0:
            # Stop spostato in profitto e poi colpito: e' una chiusura in
            # profitto, non uno "STOP LOSS PRESO".
            close_status = "CLOSED_STOP_PROFIT"

    if not db.claim_close(row["source_message_id"], close_status, close_price, pips):
        return
    sync.publish(row["source_message_id"], "CLOSE")

    logger.info(
        "🏁 %s | SIGNAL %s %s | Position %s | Chiusura %.2f | %+.1f pips",
        close_status, row["signal_no"], row["direction"], row["position_ticket"],
        close_price, pips,
    )
    try:
        await send_close_message(
            close_status, pips, close_price, reply_to=row["destination_message_id"],
        )
    except Exception:
        logger.exception("❌ ERRORE INVIO MESSAGGIO DI CHIUSURA | #%s", row["source_message_id"])


async def finalize_if_closed_on_mt5(row):
    """La posizione non c'e' piu' su MT5: legge lo storico e chiude il record."""
    info = await asyncio.to_thread(mt5x.get_closed_position_info, row["position_ticket"])
    if info is None:
        return False
    if info["is_tp"]:
        status = "CLOSED_TP"
    elif info["is_sl"]:
        status = "CLOSED_SL"
    else:
        status = "CLOSED_EXTERNAL"
    await finalize_close(row, status, info["price"])
    return True


async def handle_update(message, signal, row=None):
    action = signal["action"]
    if row is None:
        reply_to = getattr(message, "reply_to_msg_id", None)
        if reply_to and db.get_signal(reply_to) is None and await reply_is_unknown_open(reply_to):
            logger.info("⏭️ %s SIGNAL %s ignorato | #%s | e' in risposta al segnale #%s, che questo bot "
                        "non ha aperto: non tocca altre operazioni.", action, signal.get("signal_no"),
                        message.id, reply_to)
            return
        row = find_signal_row(message, signal)
    if row is None or row["status"] not in (db.OPEN_STATUS, db.PENDING_STATUS):
        logger.info(
            "⏭️ %s SIGNAL %s ignorato | #%s | nessuna operazione aperta collegata.",
            action, signal.get("signal_no"), message.id,
        )
        return

    source_id = row["source_message_id"]
    async with get_lock(source_id):
        row = db.get_signal(source_id)
        if row["status"] not in (db.OPEN_STATUS, db.PENDING_STATUS):
            return

        logger.info("📩 %s | SIGNAL %s | collegato al segnale #%s", action, signal.get("signal_no"), source_id)

        if row["status"] == db.PENDING_STATUS:
            # Ordine non ancora eseguito: annullato, chiuso o stop -> lo si toglie.
            if not MT5_READY:
                logger.error("❌ MT5 NON PRONTO: %s non eseguito | #%s", action, source_id)
                return
            if action in ("BREAKEVEN", "MOVE_SL"):
                logger.info("⏭️ %s ignorato: ordine #%s ancora pendente.", action, source_id)
                return
            try:
                cancelled = await asyncio.to_thread(mt5x.cancel_pending_order, row["order_ticket"])
            except Exception:
                logger.exception("❌ ERRORE ANNULLAMENTO ORDINE PENDENTE | #%s", source_id)
                return
            if cancelled:
                db.finish_pending(source_id, "CANCELED")
                logger.info("🚫 ORDINE PENDENTE ANNULLATO (%s) | Order %s | #%s",
                            action, row["order_ticket"], source_id)
                return
            # Non c'e' piu' tra i pendenti: probabilmente appena eseguito.
            await refresh_pending(row)
            row = db.get_signal(source_id)
            if row["status"] != db.OPEN_STATUS:
                return

        live = TRADING_ENABLED and row["position_ticket"] is not None
        if live:
            mt5x.register_ticket(row["position_ticket"])
            if not MT5_READY:
                logger.error("❌ MT5 NON PRONTO: %s non eseguito | #%s", action, source_id)
                return
            still_open = await asyncio.to_thread(mt5x.is_position_open, row["position_ticket"])
            if not still_open:
                # Gia' chiusa da MT5 (TP/SL broker): comunica la chiusura reale.
                await finalize_if_closed_on_mt5(row)
                return

        if action == "MOVE_SL":
            # "🟡 SPOSTA LO STOP": lo SL va al nuovo prezzo, l'operazione resta aperta.
            new_sl = signal.get("new_sl")
            open_price = float(row["open_price"])
            if not new_sl or abs(float(new_sl) - open_price) > open_price * 0.2:
                logger.warning("⚠️ SPOSTA LO STOP ignorato | #%s | prezzo non valido: %s", source_id, new_sl)
                return
            if live:
                try:
                    new_sl = await asyncio.to_thread(mt5x.move_stop_loss, row["position_ticket"], new_sl)
                except ValueError as exc:
                    logger.warning("⚠️ SPOSTA LO STOP NON APPLICABILE | #%s | %s", source_id, exc)
                    return
                except Exception:
                    logger.exception("❌ ERRORE SPOSTA LO STOP | #%s", source_id)
                    return
            logger.info("🟡 STOP SPOSTATO | SIGNAL %s | Nuovo SL %.2f", row["signal_no"], float(new_sl))
            # Registra il nuovo SL e manda il messaggio (BE ATTIVATO se in profitto).
            await check_sl_change(row, float(new_sl))
            return

        if action == "BREAKEVEN":
            # BE = prezzo d'ingresso REALE della nostra posizione.
            new_sl = float(row["open_price"])
            if live:
                try:
                    new_sl = await asyncio.to_thread(mt5x.move_stop_loss, row["position_ticket"], new_sl)
                except ValueError as exc:
                    logger.warning("⚠️ BE NON APPLICABILE | #%s | %s", source_id, exc)
                    return
                except Exception:
                    logger.exception("❌ ERRORE BE | #%s", source_id)
                    return
            db.mark_breakeven(source_id, new_sl)
            sync.publish(source_id, "BE")
            logger.info("🛡️ BE ATTIVATO | SIGNAL %s | Nuovo SL %.2f", row["signal_no"], new_sl)
            try:
                await send_be_applied_message(new_sl, reply_to=row["destination_message_id"])
            except Exception:
                logger.exception("❌ ERRORE INVIO MESSAGGIO BE | #%s", source_id)
            return

        status = {
            "TP_HIT": "CLOSED_TP", "SL_HIT": "CLOSED_SL",
            "CLOSE": "CLOSED_MANUAL", "CANCEL": "CLOSED_MANUAL",
        }[action]
        if live:
            try:
                close_price = await asyncio.to_thread(mt5x.close_position, row["position_ticket"])
            except Exception:
                logger.exception("❌ ERRORE CHIUSURA | #%s", source_id)
                # Forse si e' chiusa nel frattempo: il monitor la registrera'.
                return
        else:
            close_price = signal.get("exit_price") or row["open_price"]

        await finalize_close(row, status, close_price)


# ============================================================
# HANDLER CANALE SORGENTE
# ============================================================

# ============================================================
# CHIUSURE SCRITTE A PAROLE ("Chiudiamo...", senza SIGNAL N)
# ============================================================

_last_free_close = {"at": 0.0}
# Ultima chiusura ufficiale del canale (CHIUDI ORA / STOP / OBIETTIVO): i commenti
# "chiudiamo, portiamo a casa" scritti subito dopo sono doppioni, non nuove chiusure.
_last_official_close = {"at": 0.0}


async def handle_free_close(message, reply_only=False, signal_no=None):
    """
    Vale per tutti i SIGNAL (anche 5 e 6):
    - in reply a un segnale -> chiude quell'operazione
    - senza reply -> chiude l'operazione aperta piu' recente
    - "Non apriamo" (reply_only) -> solo in reply: chiude quel segnale
    """
    if not FREE_CLOSE_ENABLED:
        logger.info("⏭️ Messaggio #%s a parole (chiusura) ignorato: il bot chiude solo con i messaggi "
                    "ufficiali della sala (FREE_CLOSE_ENABLED=false).", message.id)
        return
    key = f"freeclose:{message.id}"
    if db.was_sent(key):
        return  # stesso messaggio gia' gestito (es. poi modificato)
    db.mark_sent(key)

    row = None
    reply_to = getattr(message, "reply_to_msg_id", None)
    if reply_to:
        row = db.get_signal(reply_to)
        if row is None and await reply_is_unknown_open(reply_to):
            logger.info("⏭️ CHIUSURA A PAROLE #%s ignorata: e' in risposta al segnale #%s, che questo bot "
                        "non ha aperto.", message.id, reply_to)
            return
    if row is None:
        if reply_only:
            logger.info("⏭️ 'NON APRIAMO' #%s ignorato: non e' in risposta a un segnale.", message.id)
            return
        elapsed = time.monotonic() - _last_free_close["at"]
        if _last_free_close["at"] and elapsed < FREE_CLOSE_COOLDOWN_MINUTES * 60:
            logger.info("⏭️ CHIUSURA A PAROLE #%s ignorata: chiusura gia' fatta %.0f secondi fa.",
                        message.id, elapsed)
            return
        elapsed = time.monotonic() - _last_official_close["at"]
        if _last_official_close["at"] and elapsed < FREE_CLOSE_COOLDOWN_MINUTES * 60:
            logger.info("⏭️ CHIUSURA A PAROLE #%s ignorata: e' un commento alla chiusura ufficiale di %.0f "
                        "secondi fa, non chiude altre operazioni.", message.id, elapsed)
            return
        candidates = db.get_open_signals()
        if signal_no is not None:
            # "Chiudiamo il segnale 6": solo le operazioni di quel SIGNAL.
            candidates = [r for r in candidates if r["signal_no"] == signal_no]
        if not candidates:
            logger.info("⏭️ CHIUSURA A PAROLE #%s: nessuna operazione aperta da chiudere.", message.id)
            return
        row = max(candidates, key=lambda r: (r["opened_at"] or "", r["source_message_id"]))

    logger.info("✂️ CHIUSURA A PAROLE #%s -> SIGNAL %s %s (#%s)",
                message.id, row["signal_no"], row["direction"], row["source_message_id"])
    _last_free_close["at"] = time.monotonic()
    await handle_update(
        message,
        {"action": "CLOSE", "symbol": "XAUUSD", "signal_no": row["signal_no"],
         "exit_price": None, "pips": None},
        row=row,
    )


def block_key(signal_no):
    return f"block:{signal_no}:{reports.now_italy().date().isoformat()}"


def handle_block(message, signal):
    """Blocca le nuove aperture di quel SIGNAL fino a mezzanotte (ora italiana)."""
    db.mark_sent(block_key(signal["signal_no"]))
    logger.warning("🚫 SIGNAL %s: il canale ha detto di non aprirlo piu' oggi (#%s). Bloccato fino a mezzanotte.",
                   signal["signal_no"], message.id)


async def source_edited_handler(event):
    """
    Messaggi modificati: chiusure scritte a parole, blocchi e aperture. Un
    segnale corretto subito dopo l'invio viene aperto se la prima versione non
    era leggibile (mai due volte: ogni messaggio apre al massimo un'operazione).
    """
    if BOT_STATE == "STOPPED":
        return
    signal = parse_signal(event.message.raw_text or "")
    if signal is not None and signal["action"] == "OPEN":
        try:
            await handle_open(event.message, signal)
        except Exception:
            logger.exception("❌ ERRORE APERTURA DA MESSAGGIO MODIFICATO #%s", event.message.id)
    elif signal is not None and signal["action"] == "BLOCK_SIGNAL":
        handle_block(event.message, signal)
    elif signal is not None and signal["action"] == "FREE_CLOSE":
        try:
            await handle_free_close(event.message, signal.get("reply_only", False), signal.get("signal_no"))
        except Exception:
            logger.exception("❌ ERRORE GESTIONE MESSAGGIO MODIFICATO #%s", event.message.id)


async def source_message_handler(event):
    if BOT_STATE == "STOPPED":
        return
    message = event.message
    signal = parse_signal(message.raw_text or "")
    if signal is None:
        logger.info("ℹ️ Messaggio #%s non operativo: ignorato.", message.id)
        return
    try:
        if signal["action"] == "BLOCK_SIGNAL":
            handle_block(message, signal)
        elif signal["action"] == "FREE_CLOSE":
            await handle_free_close(message, signal.get("reply_only", False), signal.get("signal_no"))
        elif signal["action"] == "OPEN":
            await handle_open(message, signal)
        else:
            if signal["action"] in ("TP_HIT", "SL_HIT", "CLOSE"):
                _last_official_close["at"] = time.monotonic()
            await handle_update(message, signal)
    except Exception:
        logger.exception("❌ ERRORE GESTIONE MESSAGGIO #%s", message.id)


# ============================================================
# MONITOR: chiusure fatte da MT5 (TP/SL raggiunti, chiusure manuali)
# ============================================================

async def monitor_closures():
    while True:
        try:
            if TRADING_ENABLED and MT5_READY and BOT_STATE != "STOPPED":
                for row in db.get_pending_signals():
                    async with get_lock(row["source_message_id"]):
                        current = db.get_signal(row["source_message_id"])
                        if current["status"] == db.PENDING_STATUS:
                            await refresh_pending(current)
                for row in db.get_open_signals():
                    if row["position_ticket"] is None:
                        continue
                    mt5x.register_ticket(row["position_ticket"])
                    async with get_lock(row["source_message_id"]):
                        current = db.get_signal(row["source_message_id"])
                        if current["status"] != db.OPEN_STATUS:
                            continue
                        levels = await asyncio.to_thread(mt5x.get_position_levels, current["position_ticket"])
                        if levels is None:
                            await finalize_if_closed_on_mt5(current)
                        else:
                            mt5_sl, mt5_tp = levels
                            await check_sl_change(current, mt5_sl)
                            await check_tp_change(current, mt5_tp)
        except asyncio.CancelledError:
            raise
        except Exception:
            logger.exception("❌ ERRORE MONITOR")
        await asyncio.sleep(MONITOR_INTERVAL_SECONDS)


async def _edit_open_post(row, sl, tp):
    """
    Primo SL/TP di un'operazione APERTA A MANO (collegata a un segnale) che non li aveva:
    corregge il messaggio di apertura. True se fatto.
    """
    if not OPEN_EDIT_FIRST_LEVELS or not PUBLISH_TO_CHANNEL or not row.get("destination_message_id"):
        return False
    if not db.was_sent(f"adopted:{row['source_message_id']}"):
        return False  # segnale aperto dal bot: lo SL/TP messo a mano esce come messaggio, come sempre
    try:
        await edit_open_message(row["destination_message_id"], row["direction"], float(row["open_price"]), sl, tp)
        return True
    except Exception:
        logger.exception("❌ Messaggio di apertura non modificabile | #%s: mando il messaggio normale",
                         row["source_message_id"])
        return False


async def check_tp_change(row, mt5_tp):
    """TP cambiato a mano su MT5: lo registra e lo comunica in reply al segnale."""
    known_tp = float(row["tp"] or 0.0)
    if abs(mt5_tp - known_tp) < 0.005:
        return
    db.update_tp(row["source_message_id"], mt5_tp)
    sync.publish(row["source_message_id"], "TP", mt5_tp)
    if not known_tp and mt5_tp and await _edit_open_post(row, sl=float(row["sl"] or 0.0), tp=mt5_tp):
        logger.info("✏️ Primo TP %.2f scritto nel messaggio di apertura | SIGNAL %s", mt5_tp, row["signal_no"])
        return
    logger.info(
        "🎯 TP MODIFICATO SU MT5 | SIGNAL %s %s | Position %s | %s -> %s",
        row["signal_no"], row["direction"], row["position_ticket"],
        f"{known_tp:.2f}" if known_tp else "nessuno", f"{mt5_tp:.2f}" if mt5_tp else "nessuno",
    )
    try:
        await send_tp_updated_message(mt5_tp, reply_to=row["destination_message_id"])
    except Exception:
        logger.exception("❌ ERRORE INVIO MESSAGGIO TP | #%s", row["source_message_id"])


async def check_sl_change(row, mt5_sl):
    """
    SL cambiato a mano su MT5:
    - portato all'ingresso o in profitto la prima volta -> "BE ATTIVATO"
    - spostato ma ancora in perdita -> "STOP LOSS IMPOSTATO A ..."
    - spostato di nuovo quando era gia' in profitto -> "STOP LOSS IN PROFITTO A ..."
    """
    known_sl = float(row["sl"] or 0.0)
    if abs(mt5_sl - known_sl) < 0.005:
        return
    source_id = row["source_message_id"]
    open_price = float(row["open_price"])
    if row["direction"] == "BUY":
        in_profit = bool(mt5_sl) and mt5_sl >= open_price - 0.005
    else:
        in_profit = bool(mt5_sl) and mt5_sl <= open_price + 0.005

    # Allineamento: SL all'ingresso (±0,30 $) = BE, l'altro conto lo mette al SUO ingresso.
    if mt5_sl and abs(mt5_sl - open_price) <= 0.30:
        sync.publish(source_id, "BE")
    else:
        sync.publish(source_id, "SL", mt5_sl)
    logger.info(
        "🛡️ SL MODIFICATO SU MT5 | SIGNAL %s %s | Position %s | %s -> %s%s",
        row["signal_no"], row["direction"], row["position_ticket"],
        f"{known_sl:.2f}" if known_sl else "nessuno", f"{mt5_sl:.2f}" if mt5_sl else "nessuno",
        " (in profitto)" if in_profit else "",
    )
    if not known_sl and mt5_sl and await _edit_open_post(row, sl=mt5_sl, tp=float(row["tp"] or 0.0)):
        db.update_sl(source_id, mt5_sl)
        logger.info("✏️ Primo SL %.2f scritto nel messaggio di apertura | SIGNAL %s", mt5_sl, row["signal_no"])
        return
    try:
        if in_profit and not row["be_applied"]:
            db.mark_breakeven(source_id, mt5_sl)
            await send_be_applied_message(mt5_sl, reply_to=row["destination_message_id"])
        else:
            db.update_sl(source_id, mt5_sl)
            await send_sl_updated_message(mt5_sl, in_profit, reply_to=row["destination_message_id"])
    except Exception:
        logger.exception("❌ ERRORE INVIO MESSAGGIO SL | #%s", source_id)


# ============================================================
# ADOZIONE OPERAZIONI APERTE A MANO
# ============================================================
# Se un segnale e' stato aperto a mano su MT5 (es. il bot l'aveva perso), il
# bot lo riconosce confrontando la posizione con i segnali di apertura degli
# ultimi giorni del canale (stessa direzione + stesso SL, o stesso TP, e
# ingresso vicino) e da quel momento lo gestisce come se l'avesse aperto lui:
# CHIUDI ORA, SPOSTA LO STOP, inversione, TP/SL, report.

ADOPT_LOOKBACK_HOURS = 72
ADOPT_PRICE_TOLERANCE = 1.0     # $ di differenza ammessa su SL/TP
ADOPT_ENTRY_TOLERANCE = 15.0    # $ di differenza ammessa sull'ingresso


async def recent_open_signals():
    """Segnali di apertura del canale delle ultime ADOPT_LOOKBACK_HOURS ore."""
    since = datetime.now(timezone.utc).timestamp() - ADOPT_LOOKBACK_HOURS * 3600
    found = []
    async for message in client.iter_messages(SOURCE_CHAT, limit=400):
        if message.date.timestamp() < since:
            break
        signal = parse_signal(message.raw_text or "")
        if signal is not None and signal["action"] == "OPEN":
            found.append((message, signal))
    return found


def _match_score(position, signal):
    """None se la posizione non corrisponde al segnale, altrimenti la distanza dall'ingresso."""
    is_buy = int(position.type) == 0  # POSITION_TYPE_BUY
    if signal["direction"] != ("BUY" if is_buy else "SELL"):
        return None
    entry_gap = abs(float(position.price_open) - float(signal["entry"]))
    pos_sl, pos_tp = float(position.sl or 0.0), float(position.tp or 0.0)
    sl_match = pos_sl and abs(pos_sl - float(signal["sl"])) <= ADOPT_PRICE_TOLERANCE
    tp_match = pos_tp and signal.get("tp") and abs(pos_tp - float(signal["tp"])) <= ADOPT_PRICE_TOLERANCE
    # Ingresso lontano (aperta a mano piu' tardi): va bene solo se SL o TP coincidono.
    if entry_gap > ADOPT_ENTRY_TOLERANCE and not (sl_match or tp_match):
        return None
    # Senza SL/TP impostati: solo se l'ingresso e' praticamente lo stesso.
    if not (sl_match or tp_match or (not pos_sl and not pos_tp and entry_gap <= 3.0)):
        return None
    return entry_gap


_unmatched_logged = set()

# Stati di un segnale che il bot non ha aperto: un'operazione aperta a mano puo' collegarsi.
_FREE_STATUSES = ("RECEIVED", "SKIPPED", "ERROR", "MT5_NOT_READY", "PAUSED_NO_NEW_TRADE",
                  "BLOCKED_BY_CHANNEL", "NOT_OPENED_BY_MASTER", "SKIPPED_LIMIT", "PAUSED_RISK")


def _signal_free(source_id):
    row = db.get_signal(source_id)
    return row is None or row["status"] in _FREE_STATUSES


async def _follower_fallback(position, signals, used, server_now):
    """
    Copia, operazione aperta a mano senza SL/TP riconoscibili: sceglie il segnale
    della stessa direzione arrivato prima dell'apertura, non chiuso sul principale,
    preferendo quelli che il principale ha aperto (o collegato). Restituisce
    ((score, message, signal), (sl, tp)) oppure None.
    """
    direction = "BUY" if int(position.type) == 0 else "SELL"
    events = await asyncio.to_thread(sync.events_by_source)
    # Ora di apertura della posizione in UTC (l'orario del server MT5 ha un fuso suo).
    offset = round((server_now - time.time()) / 900) * 900 if server_now else 0
    opened_utc = int(position.time) - offset
    best = None
    for message, signal in signals:
        if message.id in used or signal["direction"] != direction or not _signal_free(message.id):
            continue
        history = events.get(message.id, [])
        if any(kind == "CLOSE" for kind, _, _ in history):
            continue  # gia' chiuso sul conto principale
        if message.date.timestamp() > opened_utc + 300:
            continue  # segnale arrivato dopo l'apertura della posizione
        on_master = any(kind in ("OPEN", "ADOPT") for kind, _, _ in history)
        key = (1 if on_master else 0, message.date.timestamp())
        if best is None or key > best[0]:
            best = (key, message, signal)
    if best is None:
        return None
    _, message, signal = best
    # Livelli: quelli del segnale, aggiornati con le ultime modifiche del principale.
    sl, tp = float(signal["sl"] or 0.0), float(signal.get("tp") or 0.0)
    for kind, value, data in events.get(message.id, []):
        if kind == "ADOPT" and data:
            sl, tp = float(data.get("sl") or sl), float(data.get("tp") or 0.0)
        elif kind == "SL":
            sl = float(value or 0.0)
        elif kind == "BE":
            sl = float(position.price_open)
        elif kind == "TP":
            tp = float(value or 0.0)
    logger.info("🔎 Posizione %s %s @ %.2f senza SL/TP riconoscibili: collegata al SIGNAL %s (#%s) "
                "per direzione e orario%s", position.ticket, direction, float(position.price_open),
                signal["signal_no"], message.id, " (aperto anche sul principale)" if best[0][0] else "")
    return (0, message, signal), (sl, tp)


async def adopt_manual_positions():
    open_rows = db.get_open_signals()
    known = {int(r["position_ticket"]) for r in open_rows if r["position_ticket"] and r["source_message_id"] > 0}
    # Operazioni manuali salvate senza segnale: se poi corrispondono a un segnale della sala, si collegano.
    manual_rows = {int(r["position_ticket"]): r for r in open_rows
                   if r["position_ticket"] and r["source_message_id"] < 0}
    for ticket in manual_rows:
        mt5x.register_ticket(ticket)
    # Copie identiche delle operazioni manuali del principale: le gestisce la copia, non i segnali.
    known_mirror = mirror_tickets()
    for ticket in known_mirror:
        mt5x.register_ticket(ticket)
    for ticket in known:
        mt5x.register_ticket(ticket)

    now = await asyncio.to_thread(mt5x.server_time)
    candidates = [
        p for p in await asyncio.to_thread(mt5x.get_symbol_positions)
        # Le posizioni aperte da meno di 2 minuti le sta ancora gestendo l'apertura normale.
        if not now or int(p.time) < now - 120
    ]
    candidates = [
        p for p in candidates
        # Aperte a mano, oppure aperte dal bot ma rimaste senza ticket nel database
        # (es. "ticket della posizione non trovato" subito dopo l'esecuzione).
        if int(p.ticket) not in known and int(p.ticket) not in known_mirror
        and int(p.magic) not in EXTRA_MANUAL_MAGICS
    ]
    if not candidates:
        # Operazioni manuali gia' collegate in un avvio precedente: cerca comunque
        # il post di apertura scritto a mano nel canale.
        await link_recent_destination_posts()
        return

    signals = await recent_open_signals()
    used = set()
    for position in candidates:
        best = None
        for message, signal in signals:
            if message.id in used:
                continue
            if not _signal_free(message.id):
                continue  # segnale gia' gestito (aperto o chiuso) dal bot
            score = _match_score(position, signal)
            if score is not None and (best is None or score < best[0]):
                best = (score, message, signal)
        levels = None
        if (best is None and sync.IS_FOLLOWER and int(position.magic) == 0
                # prima lascia al principale un giro di controllo (ogni 10 min) per collegarla lui
                and (not now or int(position.time) < now - 660)):
            # Copia: SL/TP non corrispondono (es. aperta a mano senza stop). Cerca da sola
            # il segnale per direzione e orario, preferendo quelli aperti sul principale.
            found = await _follower_fallback(position, signals, used, now)
            if found:
                best, levels = found
        if best is None:
            if int(position.ticket) in manual_rows:
                continue  # gia' salvata come operazione manuale: va bene cosi'
            if int(position.ticket) not in _unmatched_logged:
                _unmatched_logged.add(int(position.ticket))
                logger.info(
                    "ℹ️ Posizione %s %s @ %.2f (SL %.2f, TP %.2f) non collegata: nessun segnale con "
                    "stessa direzione e stesso SL/TP nelle ultime %s ore.",
                    position.ticket, "BUY" if int(position.type) == 0 else "SELL",
                    float(position.price_open), float(position.sl or 0.0), float(position.tp or 0.0),
                    ADOPT_LOOKBACK_HOURS,
                )
            continue
        _, message, signal = best
        used.add(message.id)
        manual = manual_rows.get(int(position.ticket))
        if manual is not None:
            # Era salvata come manuale: passa sotto il segnale, con lo stesso messaggio nel canale.
            db.delete_signal(manual["source_message_id"])
        db.insert_signal(message.id, signal)
        if manual is not None and manual["destination_message_id"]:
            db.set_destination_message(message.id, manual["destination_message_id"])
        mt5x.register_ticket(position.ticket)
        if levels is not None:
            # SL/TP del segnale (o gli ultimi del conto principale) messi sulla posizione.
            try:
                sl_set, tp_set = await asyncio.to_thread(mt5x.set_levels, position.ticket, levels[0] or None,
                                                         levels[1] or 0.0)
                position = SimpleNamespace(**{**{k: getattr(position, k) for k in
                                                 ("ticket", "type", "volume", "price_open", "magic")},
                                              "sl": sl_set, "tp": tp_set})
            except Exception:
                logger.exception("❌ SL/TP non applicabili alla posizione %s", position.ticket)
        tp = float(position.tp or 0.0) or None
        db.mark_opened(message.id, int(position.ticket), float(position.price_open),
                       float(position.volume), float(position.sl or 0.0), tp)
        logger.info(
            "🤝 OPERAZIONE APERTA A MANO COLLEGATA | Position %s %s @ %.2f -> SIGNAL %s (#%s)",
            position.ticket, signal["direction"], float(position.price_open), signal["signal_no"], message.id,
        )
        # L'apertura nel canale la pubblica l'utente a mano: il bot la riconosce
        # (link_destination_post) e risponde a quel messaggio con TP/SL/chiusure.
        db.mark_sent(f"adopted:{message.id}")
        post = _json_setting("mirror_posts").get(str(int(position.ticket)))
        if post and not db.get_signal(message.id)["destination_message_id"]:
            # Apertura gia' pubblicata nel canale dal bot (operazione manuale): stesso messaggio.
            db.set_destination_message(message.id, post["post"])
        # Le copie collegano la loro operazione manuale nella stessa direzione e
        # le mettono lo stesso SL/TP del conto principale.
        sync.publish(message.id, "ADOPT", data={
            "direction": signal["direction"], "signal_no": signal["signal_no"],
            "entry": signal["entry"], "sl": float(position.sl or 0.0) or signal["sl"],
            "tp": tp or 0.0,
        })

    await link_recent_destination_posts()


# ---- Messaggio di apertura pubblicato A MANO nel canale di destinazione ----

def _adopted_without_post(direction=None):
    """
    Operazioni aperte che non hanno ancora un messaggio nel canale: aperte a
    mano (anche collegate da una versione precedente del bot) o con l'invio
    fallito. Quelle appena aperte dal bot (meno di 2 minuti) si escludono:
    il loro messaggio lo sta pubblicando il bot stesso.
    """
    limit = datetime.now(timezone.utc).timestamp() - 120
    rows = []
    for r in db.get_open_signals():
        if r["destination_message_id"] is not None:
            continue
        if direction is not None and r["direction"] != direction:
            continue
        adopted = db.was_sent(f"adopted:{r['source_message_id']}")
        opened = datetime.fromisoformat(r["opened_at"]).timestamp() if r["opened_at"] else 0
        if adopted or opened < limit:
            rows.append(r)
    return rows


def _read_destination_post(text):
    """Direzione, ingresso e SL di un messaggio di apertura scritto a mano nel canale."""
    clean = sp._clean(text)
    direction = re.search(r"\b(BUY|SELL|COMPRA|VENDI)\b", clean.upper())
    if not direction:
        return None
    entry = sp._number_after(r"\b(?:ENTRY|INGRESSO|ENTRATA|PREZZO)\b", clean)
    sl = sp._labeled_sl(clean) or sp._number_after(r"\b(?:STOP\s*LOSS|STOP|SL)\b", clean)
    if entry is None and sl is None:
        return None
    return {"direction": "SELL" if direction.group(1) in ("SELL", "VENDI") else "BUY", "entry": entry, "sl": sl}


def link_destination_post(message):
    """Collega il post scritto a mano all'operazione aperta a mano corrispondente."""
    post = _read_destination_post(message.raw_text or "")
    if post is None or db.is_destination_used(message.id):
        return False  # non e' un'apertura, o e' il messaggio di un'altra operazione
    best = None
    for row in _adopted_without_post(post["direction"]):
        # Stesso SL (±1 $); se uno dei due non ha lo SL, ingresso quasi uguale (±3 $).
        # Un post con SL diverso e' di un'altra operazione, anche se l'ingresso e' vicino.
        if post["sl"] is not None and row["sl"]:
            gap = abs(float(row["sl"]) - post["sl"])
            if gap > ADOPT_PRICE_TOLERANCE:
                continue
        elif post["entry"] is not None:
            gap = abs(float(row["open_price"]) - post["entry"])
            if gap > 3.0:
                continue
        else:
            continue
        if best is None or gap < best[0]:
            best = (gap, row)
    if best is None:
        return False
    row = best[1]
    db.set_destination_message(row["source_message_id"], message.id)
    logger.info("🔗 POST MANUALE NEL CANALE COLLEGATO | Destination #%s -> SIGNAL %s %s",
                message.id, row["signal_no"], row["direction"])
    return True


async def link_recent_destination_posts():
    """Cerca tra gli ultimi messaggi del canale il post scritto a mano (anche se gia' inviato)."""
    if not PUBLISH_TO_CHANNEL or not _adopted_without_post():
        return
    async for message in client.iter_messages(DESTINATION_CHAT, limit=100):
        if not _adopted_without_post():
            break
        link_destination_post(message)

    # Nessun post nel canale per un'operazione aperta a mano: lo pubblica il bot,
    # come un segnale normale, con entry/SL/TP reali della posizione su MT5.
    for row in _adopted_without_post():
        levels = None
        if TRADING_ENABLED and MT5_READY and row["position_ticket"]:
            levels = await asyncio.to_thread(mt5x.get_position_levels, row["position_ticket"])
        if levels is None and TRADING_ENABLED:
            continue  # posizione gia' chiusa: ci pensa il monitor
        sl, tp = levels if levels else (float(row["sl"] or 0.0), float(row["tp"] or 0.0))
        logger.info(
            "📤 OPERAZIONE APERTA A MANO SENZA POST NEL CANALE: pubblico il segnale | SIGNAL %s %s @ %.2f",
            row["signal_no"], row["direction"], float(row["open_price"]),
        )
        await publish_open(row["source_message_id"], row["direction"], float(row["open_price"]), sl, tp or None)


async def destination_message_handler(event):
    await asyncio.sleep(1)
    # Apertura di un'operazione manuale pubblicata dal bot stesso: non e' un post "a mano".
    if any(int(v["post"]) == int(event.message.id) for v in _json_setting("mirror_posts").values()):
        return
    if PUBLISH_TO_CHANNEL and _adopted_without_post():
        try:
            link_destination_post(event.message)
        except Exception:
            logger.exception("❌ ERRORE COLLEGAMENTO POST MANUALE #%s", event.message.id)


async def adopt_loop():
    """All'avvio (appena MT5 e' pronto) e poi ogni 10 minuti."""
    while True:
        try:
            if TRADING_ENABLED and MT5_READY and BOT_STATE != "STOPPED":
                await adopt_manual_positions()
                await asyncio.sleep(600)
                continue
        except asyncio.CancelledError:
            raise
        except Exception:
            logger.exception("❌ ERRORE COLLEGAMENTO OPERAZIONI APERTE A MANO")
        await asyncio.sleep(15)


# ============================================================
# ALLINEAMENTO CON IL CONTO PRINCIPALE (bot follower)
# ============================================================

async def apply_sync_event(event):
    """Fa sulla nostra operazione quello che il conto principale ha fatto sulla sua."""
    if event["kind"].startswith("MIRROR_") or event["kind"] == "PARTIAL":
        if MIRROR_MANUAL:
            await apply_mirror_event(event)
        return
    if event["kind"] == "ADOPT":
        if MIRROR_MANUAL:
            return  # con la copia identica l'operazione manuale l'ha gia' aperta MIRROR_OPEN
        await follow_master_adoption(event["source_message_id"], event.get("data") or {})
        return
    if event["kind"] not in ("CLOSE", "SL", "BE", "TP"):
        return  # OPEN / SKIP: li usa l'apertura (wait_master_decision)
    row = db.get_signal(event["source_message_id"])
    if row is None or row["status"] not in (db.OPEN_STATUS, db.PENDING_STATUS):
        return  # su questo conto quell'operazione non c'e' (o e' gia' chiusa)
    source_id = row["source_message_id"]
    kind = event["kind"]
    async with get_lock(source_id):
        row = db.get_signal(source_id)
        if row["status"] == db.PENDING_STATUS:
            if kind == "CLOSE":
                await asyncio.to_thread(mt5x.cancel_pending_order, row["order_ticket"])
                db.finish_pending(source_id, "CANCELED")
                logger.info("🔁 ALLINEATO: ordine pendente #%s annullato come sul conto principale", source_id)
            return
        if row["status"] != db.OPEN_STATUS or not row["position_ticket"]:
            return
        ticket = row["position_ticket"]
        mt5x.register_ticket(ticket)
        if not await asyncio.to_thread(mt5x.is_position_open, ticket):
            await finalize_if_closed_on_mt5(row)
            return
        if kind == "CLOSE":
            price = await asyncio.to_thread(mt5x.close_position, ticket)
            logger.info("🔁 ALLINEATO: SIGNAL %s %s chiusa come sul conto principale",
                        row["signal_no"], row["direction"])
            await finalize_close(row, "CLOSED_MANUAL", price)
        elif kind in ("SL", "BE"):
            new_sl = float(row["open_price"]) if kind == "BE" else float(event["value"] or 0.0)
            new_sl, _ = await asyncio.to_thread(mt5x.set_levels, ticket, new_sl, None)
            logger.info("🔁 ALLINEATO: SIGNAL %s %s -> %s a %.2f",
                        row["signal_no"], row["direction"], "BE" if kind == "BE" else "SL", new_sl)
            await check_sl_change(row, new_sl)
        elif kind == "TP":
            new_tp = float(event["value"] or 0.0)
            _, new_tp = await asyncio.to_thread(mt5x.set_levels, ticket, None, new_tp)
            logger.info("🔁 ALLINEATO: SIGNAL %s %s -> TP %s",
                        row["signal_no"], row["direction"], f"{new_tp:.2f}" if new_tp else "tolto")
            await check_tp_change(row, new_tp)


# Operazioni manuali collegate dal principale ma non ancora trovate su questa copia
# (es. aperta a mano qui qualche minuto dopo): si riprova finche' compare (max 72 ore).
def _pending_adopts():
    try:
        return json.loads(db.get_setting("pending_adopts", "{}") or "{}")
    except ValueError:
        return {}


async def follow_master_adoption(source_id, data, retry=False):
    """
    Il principale ha collegato una sua operazione aperta a mano al segnale
    source_id: la copia collega la SUA posizione manuale nella stessa direzione
    (la piu' recente non ancora gestita) e le mette lo stesso SL/TP.
    """
    pending = _pending_adopts()
    row = db.get_signal(source_id)
    if row is not None and row["status"] in (db.OPEN_STATUS, db.PENDING_STATUS):
        pending.pop(str(source_id), None)
        db.set_setting("pending_adopts", json.dumps(pending))
        return  # su questo conto e' gia' gestita
    direction = data.get("direction")
    wanted_type = 0 if direction == "BUY" else 1  # POSITION_TYPE_BUY / SELL
    known = {int(r["position_ticket"]) for r in db.get_open_signals() if r["position_ticket"]}
    known |= mirror_tickets()
    candidates = [p for p in await asyncio.to_thread(mt5x.get_symbol_positions)
                  if int(p.ticket) not in known and int(p.type) == wanted_type
                  and int(p.magic) in (0, int(MAGIC_NUMBER))]  # a mano (magic 0) o del bot, mai di altri bot
    if not candidates:
        if not retry:
            logger.info("ℹ️ Il conto principale ha collegato una %s aperta a mano (SIGNAL %s): "
                        "su questo conto non c'e' ancora, la aspetto.", direction, data.get("signal_no"))
        data = dict(data, since=data.get("since") or time.time())
        if time.time() - data["since"] < ADOPT_LOOKBACK_HOURS * 3600:
            pending[str(source_id)] = data
        else:
            pending.pop(str(source_id), None)
        db.set_setting("pending_adopts", json.dumps(pending))
        return
    position = max(candidates, key=lambda p: getattr(p, "time_msc", p.time))
    sl = float(data.get("sl") or 0.0)
    tp = float(data.get("tp") or 0.0)
    mt5x.register_ticket(position.ticket)
    try:
        sl, tp = await asyncio.to_thread(mt5x.set_levels, position.ticket, sl or None, tp)
    except Exception:
        logger.exception("❌ SL/TP del conto principale non applicabili alla posizione %s", position.ticket)
        sl, tp = float(position.sl or 0.0), float(position.tp or 0.0)
    signal = {"direction": direction, "entry": data.get("entry") or float(position.price_open),
              "sl": sl, "tp": tp or None, "signal_no": data.get("signal_no")}
    db.insert_signal(source_id, signal)
    db.mark_opened(source_id, int(position.ticket), float(position.price_open),
                   float(position.volume), sl, tp or None)
    db.mark_sent(f"adopted:{source_id}")
    pending.pop(str(source_id), None)
    db.set_setting("pending_adopts", json.dumps(pending))
    logger.info("🔁 ALLINEATO: posizione %s %s @ %.2f aperta a mano collegata al SIGNAL %s come sul "
                "conto principale (SL %.2f, TP %s)", position.ticket, direction, float(position.price_open),
                data.get("signal_no"), sl, f"{tp:.2f}" if tp else "nessuno")


# ============================================================
# COPIA IDENTICA DELLE OPERAZIONI APERTE A MANO (MIRROR_MANUAL=true)
# ============================================================
# Principale: ogni 2 secondi guarda le sue posizioni aperte a mano (magic 0) e scrive
# nel file condiviso apertura, SL/TP, chiusure parziali e chiusura. Guarda anche il
# lotto delle operazioni dei segnali (chiusure parziali fatte a mano).
# Copia: apre la stessa operazione (stesso lotto, SL, TP) e la gestisce uguale.

def is_manual_magic(magic):
    """Operazione "manuale" per il bot: aperta a mano (magic 0) o da un EA indicato nel .env."""
    return int(magic) == 0 or int(magic) in EXTRA_MANUAL_MAGICS


def _json_setting(key):
    try:
        return json.loads(db.get_setting(key, "") or "{}")
    except ValueError:
        return {}


def mirror_tickets():
    """Ticket delle copie identiche aperte su questo conto."""
    return {int(v) for v in _json_setting("mirror_map").values()}


_mirror_missing = {}


async def master_mirror_once():
    positions = await asyncio.to_thread(mt5x.get_symbol_positions_checked)
    manual = {int(p.ticket): p for p in positions if is_manual_magic(p.magic)}
    first_run = db.get_setting("mirror_master_state") is None
    state = _json_setting("mirror_master_state")
    if first_run:
        # Attivazione: le operazioni manuali gia' aperte non vengono copiate.
        state = {str(t): {"volume": float(p.volume), "sl": float(p.sl or 0), "tp": float(p.tp or 0)}
                 for t, p in manual.items()}
        db.set_setting("mirror_master_state", json.dumps(state))
        logger.info("🪞 Controllo operazioni manuali attivo (%d gia' aperte: non copiate ne' salvate).", len(state))
        return
    changed = False
    for ticket, p in manual.items():
        key = str(ticket)
        _mirror_missing.pop(key, None)
        now = {"volume": float(p.volume), "sl": float(p.sl or 0), "tp": float(p.tp or 0)}
        old = state.get(key)
        direction = "BUY" if int(p.type) == 0 else "SELL"
        if old is None:
            sync.publish(ticket, "MIRROR_OPEN", data={**now, "direction": direction, "at": time.time()})
            logger.info("🪞 Operazione manuale %s %s %.2f lotti (SL %.2f, TP %.2f) -> copiata sui conti copia",
                        ticket, direction, now["volume"], now["sl"], now["tp"])
            state[key] = now
            changed = True
            await _manual_post_open(ticket, direction, float(p.price_open), now["sl"], now["tp"])
            _save_manual_row(p, direction)
            continue
        if now["volume"] < old["volume"] - 1e-6:
            sync.publish(ticket, "MIRROR_PARTIAL", value=round(old["volume"] - now["volume"], 2),
                         data={"left": now["volume"]})
            logger.info("🪞 Chiusura parziale manuale %s: %.2f lotti -> copiata", ticket, old["volume"] - now["volume"])
        if abs(now["sl"] - old["sl"]) > 1e-6 or abs(now["tp"] - old["tp"]) > 1e-6:
            sync.publish(ticket, "MIRROR_SLTP", data={"sl": now["sl"], "tp": now["tp"]})
            logger.info("🪞 SL/TP manuale %s -> SL %.2f TP %.2f copiati", ticket, now["sl"], now["tp"])
            await _manual_post_levels(ticket, old, now)
        if now != old:
            state[key] = now
            changed = True
    for key in [k for k in state if int(k) not in manual]:
        # Chiusa: confermata dallo storico, oppure assente da 5 controlli di fila.
        _mirror_missing[key] = _mirror_missing.get(key, 0) + 1
        closed = await asyncio.to_thread(mt5x.get_closed_position_info, int(key))
        if closed is None and _mirror_missing[key] < 5:
            continue
        sync.publish(int(key), "MIRROR_CLOSE")
        logger.info("🪞 Operazione manuale %s chiusa -> chiusa anche sui conti copia", key)
        await _manual_post_close(int(key), closed)
        state.pop(key)
        _mirror_missing.pop(key, None)
        changed = True
    # Operazioni dei segnali: chiusura parziale fatta a mano sul principale.
    by_ticket = {int(p.ticket): p for p in positions}
    for row in db.get_open_signals():
        p = by_ticket.get(int(row["position_ticket"] or 0))
        if p is None or is_manual_magic(p.magic) or not row["volume"]:
            continue
        if float(p.volume) < float(row["volume"]) - 1e-6:
            closed_volume = round(float(row["volume"]) - float(p.volume), 2)
            sync.publish(row["source_message_id"], "PARTIAL", value=closed_volume, data={"left": float(p.volume)})
            db.update_volume(row["source_message_id"], float(p.volume))
            logger.info("🪞 Chiusura parziale SIGNAL %s %s: %.2f lotti -> copiata",
                        row["signal_no"], row["direction"], closed_volume)
    if changed:
        db.set_setting("mirror_master_state", json.dumps(state))


# ---- Messaggi nel canale per le operazioni aperte A MANO sul principale ----
# Se l'operazione viene collegata a un segnale della sala, da quel momento i messaggi
# (SL, TP, chiusura) li manda la gestione normale del segnale, in reply allo stesso post.

def _save_manual_row(position, direction):
    """Operazione aperta a mano: record nel database (numero negativo = -ticket) come le altre."""
    if not MANUAL_IN_REPORTS or _manual_linked(position.ticket):
        return
    row_id = -int(position.ticket)
    db.insert_signal(row_id, {"signal_no": None, "direction": direction, "entry": float(position.price_open),
                              "sl": float(position.sl or 0.0), "tp": float(position.tp or 0.0) or None,
                              "order_type": "MANUAL"})
    db.mark_opened(row_id, int(position.ticket), float(position.price_open), float(position.volume),
                   float(position.sl or 0.0), float(position.tp or 0.0) or None)
    db.mark_sent(f"adopted:{row_id}")
    post = _manual_post(position.ticket)
    if post:
        db.set_destination_message(row_id, post["post"])
        # Da qui SL/TP e chiusura li gestisce il record (messaggi in reply allo stesso post).
        posts = _json_setting("mirror_posts")
        posts.pop(str(int(position.ticket)), None)
        db.set_setting("mirror_posts", json.dumps(posts))
    mt5x.register_ticket(position.ticket)
    logger.info("📒 Operazione manuale %s %s @ %.2f salvata nel database (report e chiusure)",
                position.ticket, direction, float(position.price_open))


def _manual_post(ticket):
    return _json_setting("mirror_posts").get(str(int(ticket)))


def _manual_linked(ticket):
    return db.get_by_position_ticket(ticket) is not None


async def _manual_post_open(ticket, direction, open_price, sl, tp):
    if not PUBLISH_TO_CHANNEL or _manual_linked(ticket) or _manual_post(ticket):
        return
    try:
        sent = await send_open_message(direction, open_price, sl, tp)
    except Exception:
        logger.exception("❌ ERRORE MESSAGGIO APERTURA (operazione manuale %s)", ticket)
        return
    if sent is None:
        return
    posts = _json_setting("mirror_posts")
    posts[str(int(ticket))] = {"post": sent.id, "direction": direction, "open": open_price}
    db.set_setting("mirror_posts", json.dumps(posts))
    logger.info("📤 Operazione manuale %s %s @ %.2f pubblicata nel canale | Destination #%s",
                ticket, direction, open_price, sent.id)


async def _manual_post_levels(ticket, old, now):
    post = _manual_post(ticket)
    if not PUBLISH_TO_CHANNEL or not post or _manual_linked(ticket):
        return
    first_sl = not old["sl"] and now["sl"]
    first_tp = not old["tp"] and now["tp"]
    if OPEN_EDIT_FIRST_LEVELS and (first_sl or first_tp):
        try:
            await edit_open_message(post["post"], post["direction"], post["open"], now["sl"], now["tp"])
            logger.info("✏️ Messaggio di apertura dell'operazione manuale %s aggiornato (SL %.2f, TP %.2f)",
                        ticket, now["sl"], now["tp"])
            # Gia' scritto nell'apertura: niente messaggio per il livello appena messo.
            old = {**old, "sl": now["sl"] if first_sl else old["sl"], "tp": now["tp"] if first_tp else old["tp"]}
        except Exception:
            logger.exception("❌ Messaggio di apertura non modificabile (operazione manuale %s)", ticket)
    try:
        if abs(now["sl"] - old["sl"]) > 1e-6:
            sign = 1 if post["direction"] == "BUY" else -1
            in_profit = bool(now["sl"]) and (now["sl"] - post["open"]) * sign > 0
            await send_sl_updated_message(now["sl"], in_profit, reply_to=post["post"])
        if abs(now["tp"] - old["tp"]) > 1e-6:
            await send_tp_updated_message(now["tp"], reply_to=post["post"])
    except Exception:
        logger.exception("❌ ERRORE MESSAGGIO SL/TP (operazione manuale %s)", ticket)


async def _manual_post_close(ticket, closed):
    posts = _json_setting("mirror_posts")
    post = posts.pop(str(int(ticket)), None)
    if post is None:
        return
    if MANUAL_IN_REPORTS and not _manual_linked(ticket) and closed:
        # Operazione manuale aperta prima di questo aggiornamento: entra comunque nel report.
        sign = 1 if post["direction"] == "BUY" else -1
        row_id = -int(ticket)
        db.insert_signal(row_id, {"signal_no": None, "direction": post["direction"], "entry": post["open"],
                                  "sl": 0.0, "tp": None, "order_type": "MANUAL"})
        db.mark_opened(row_id, int(ticket), post["open"], 0.0, 0.0, None)
        db.set_destination_message(row_id, post["post"])
        db.mark_sent(f"adopted:{row_id}")
        db.set_setting("mirror_posts", json.dumps(posts))
        await finalize_close(db.get_signal(row_id), "CLOSED_TP" if closed.get("is_tp") else
                             "CLOSED_SL" if closed.get("is_sl") else "CLOSED_EXTERNAL", float(closed["price"]))
        logger.info("📒 Operazione manuale %s salvata per i report (%+.1f pips)", ticket,
                    (float(closed["price"]) - post["open"]) * sign / current_pip_size())
        return
    db.set_setting("mirror_posts", json.dumps(posts))
    if not PUBLISH_TO_CHANNEL or _manual_linked(ticket) or not closed:
        return
    price = float(closed["price"])
    pips = calculate_pips(post["open"], price, post["direction"], current_pip_size())
    status = "CLOSED_TP" if closed.get("is_tp") else "CLOSED_SL" if closed.get("is_sl") else "CLOSED_MANUAL"
    try:
        await send_close_message(status, pips, price, reply_to=post["post"])
        logger.info("📤 Chiusura operazione manuale %s pubblicata nel canale (%+.1f pips)", ticket, pips)
    except Exception:
        logger.exception("❌ ERRORE MESSAGGIO CHIUSURA (operazione manuale %s)", ticket)


async def master_mirror_loop():
    while True:
        try:
            if TRADING_ENABLED and MT5_READY:
                await master_mirror_once()
        except asyncio.CancelledError:
            raise
        except Exception:
            logger.exception("❌ ERRORE COPIA OPERAZIONI MANUALI")
        await asyncio.sleep(2)


async def _partial_amount(ticket, event):
    """Lotti da chiudere per restare con lo stesso lotto rimasto sul principale."""
    left = (event.get("data") or {}).get("left")
    if left is None:
        return round(float(event["value"] or 0) * MIRROR_LOT_MULTIPLIER, 2)
    left = float(left) * MIRROR_LOT_MULTIPLIER
    for p in await asyncio.to_thread(mt5x.get_symbol_positions):
        if int(p.ticket) == int(ticket):
            return round(float(p.volume) - float(left), 2)
    return 0.0


async def apply_mirror_event(event):
    """Copia: fa sulla sua operazione identica quello che il principale ha fatto a mano."""
    kind, data = event["kind"], event.get("data") or {}
    if kind == "PARTIAL":
        row = db.get_signal(event["source_message_id"])
        if row is None or row["status"] != db.OPEN_STATUS or not row["position_ticket"]:
            return
        ticket = int(row["position_ticket"])
        mt5x.register_ticket(ticket)
        if not await asyncio.to_thread(mt5x.is_position_open, ticket):
            return
        to_close = await _partial_amount(ticket, event)
        if to_close <= 0:
            return  # gia' allineata (es. evento riletto)
        await asyncio.to_thread(mt5x.close_position, ticket, to_close)
        left = await asyncio.to_thread(mt5x.get_symbol_positions)
        for p in left:
            if int(p.ticket) == ticket:
                db.update_volume(row["source_message_id"], float(p.volume))
        logger.info("🔁 ALLINEATO: SIGNAL %s %s chiusura parziale di %.2f lotti come sul principale",
                    row["signal_no"], row["direction"], float(event["value"] or 0))
        return
    mirror_map = _json_setting("mirror_map")
    key = str(event["source_message_id"])
    if kind == "MIRROR_OPEN":
        if key in mirror_map:
            return
        age = time.time() - float(data.get("at") or 0)
        if age > MIRROR_MAX_DELAY_SECONDS:
            logger.info("⏭️ Copia operazione manuale %s saltata: aperta sul principale %.0f secondi fa.", key, age)
            return
        ticket, price, volume, sl, tp = await asyncio.to_thread(
            mt5x.open_mirror_order, data["direction"], float(data["volume"]) * MIRROR_LOT_MULTIPLIER,
            data.get("sl"), data.get("tp"))
        mirror_map[key] = ticket
        db.set_setting("mirror_map", json.dumps(mirror_map))
        mt5x.register_ticket(ticket)
        logger.info("🔁 COPIA OPERAZIONE MANUALE | %s %.2f lotti @ %.2f | SL %.2f TP %.2f | Position %s (principale %s)",
                    data["direction"], volume, price, sl, tp, ticket, key)
        return
    ticket = mirror_map.get(key)
    if ticket is None:
        return
    mt5x.register_ticket(ticket)
    if not await asyncio.to_thread(mt5x.is_position_open, ticket):
        if kind == "MIRROR_CLOSE":
            mirror_map.pop(key, None)
            db.set_setting("mirror_map", json.dumps(mirror_map))
        return
    if kind == "MIRROR_SLTP":
        sl, tp = await asyncio.to_thread(mt5x.set_levels, ticket, float(data.get("sl") or 0), float(data.get("tp") or 0))
        logger.info("🔁 ALLINEATO: operazione manuale %s -> SL %.2f TP %.2f", ticket, sl, tp)
    elif kind == "MIRROR_PARTIAL":
        to_close = await _partial_amount(ticket, event)
        if to_close <= 0:
            return
        await asyncio.to_thread(mt5x.close_position, ticket, to_close)
        logger.info("🔁 ALLINEATO: operazione manuale %s chiusura parziale di %.2f lotti", ticket, float(event["value"] or 0))
    elif kind == "MIRROR_CLOSE":
        price = await asyncio.to_thread(mt5x.close_position, ticket)
        mirror_map.pop(key, None)
        db.set_setting("mirror_map", json.dumps(mirror_map))
        logger.info("🔁 ALLINEATO: operazione manuale %s chiusa a %.2f come sul principale", ticket, price)


async def sync_follower_loop():
    """Ogni 2 secondi applica le novita' del conto principale (file SYNC_FILE)."""
    while True:
        try:
            if TRADING_ENABLED and MT5_READY and BOT_STATE != "STOPPED":
                # Il punto di lettura e' legato al file: se il principale cambia (nuovo
                # SYNC_FILE, che riparte da 1) la copia rilegge il file nuovo dall'inizio.
                key = "sync_last_id:" + os.path.normcase(os.path.abspath(sync.SYNC_FILE))
                last_id = int(db.get_setting(key, "0"))
                if last_id and last_id > await asyncio.to_thread(sync.max_id):
                    logger.warning("⚠️ File di allineamento ricreato: rileggo dall'inizio.")
                    last_id = 0
                for event in await asyncio.to_thread(sync.read_after, last_id):
                    try:
                        await apply_sync_event(event)
                    except Exception:
                        logger.exception("❌ ERRORE ALLINEAMENTO (%s su #%s)",
                                         event["kind"], event["source_message_id"])
                    db.set_setting(key, event["id"])
                for source_id, data in _pending_adopts().items():
                    await follow_master_adoption(int(source_id), data, retry=True)
        except asyncio.CancelledError:
            raise
        except Exception:
            logger.exception("❌ ERRORE LETTURA FILE DI ALLINEAMENTO")
        await asyncio.sleep(2)


# ============================================================
# PROTEZIONE DEL CONTO (giornata -6%, mese -20%)
# ============================================================
# Sul conto principale (o bot senza SYNC). Le copie non aprono nulla che il
# principale non apra, quindi si fermano insieme a lui.

def _risk_pause_label(pause):
    kind, _, period = pause.partition(":")
    if kind == "daily":
        return f"perdita giornaliera oltre il {RISK_DAILY_LOSS_PCT:g}% (fino a domani)"
    return f"perdita mensile oltre il {RISK_MONTHLY_LOSS_PCT:g}% (fino al mese prossimo o {COMMAND_PREFIX}play)"


# Messaggio nel canale quando scatta la protezione. Si puo' personalizzare in messages.py
# con RISK_PAUSE_CHANNEL_MESSAGE_TEMPLATE ({reason} = motivo, {until} = fino a quando).
_RISK_PAUSE_CHANNEL_DEFAULT = (
    "🛑 <b>PROTEZIONE CONTO</b>\n\n"
    "Operazioni in pausa: {reason}.\n"
    "Nessuna nuova operazione fino a {until}.\n"
    "Le operazioni già aperte restano gestite."
)


def risk_pause_channel_text(pause):
    kind, _, _ = pause.partition(":")
    if kind == "daily":
        reason = f"raggiunta la perdita giornaliera del {RISK_DAILY_LOSS_PCT:g}%"
        until = "domani"
    else:
        reason = f"raggiunta la perdita mensile del {RISK_MONTHLY_LOSS_PCT:g}%"
        until = "inizio del prossimo mese"
    template = getattr(messages, "RISK_PAUSE_CHANNEL_MESSAGE_TEMPLATE", _RISK_PAUSE_CHANNEL_DEFAULT)
    return template.format(reason=reason, until=until)


def risk_pause_reason():
    """Motivo della pausa automatica in corso, None se non c'e'."""
    pause = db.get_setting("risk_pause", "")
    if not pause:
        return None
    kind, _, period = pause.partition(":")
    today = reports.now_italy().date().isoformat()
    if (kind == "daily" and period == today) or (kind == "monthly" and period == today[:7]):
        return _risk_pause_label(pause)
    db.set_setting("risk_pause", "")  # periodo finito: la pausa si toglie da sola
    return None


async def check_account_risk():
    balance, equity = await asyncio.to_thread(mt5x.account_snapshot)
    # Depositi e prelievi: non sono guadagni o perdite di trading.
    try:
        cash = await asyncio.to_thread(mt5x.balance_operations_total)
    except Exception:
        logger.exception("❌ Storico depositi/prelievi non leggibile")
        cash = None
    today = reports.now_italy().date().isoformat()
    month = today[:7]
    # Saldo di partenza del giorno e del mese (registrato al primo controllo).
    if db.get_setting("risk_day") != today:
        db.set_setting("risk_day", today)
        db.set_setting("risk_day_start", balance)
        db.set_setting("risk_day_cash", "" if cash is None else cash)
    if db.get_setting("risk_month") != month:
        db.set_setting("risk_month", month)
        db.set_setting("risk_month_start", balance)
        db.set_setting("risk_month_cash", "" if cash is None else cash)
    if cash is not None:
        for key in ("risk_day_cash", "risk_month_cash"):
            if db.get_setting(key) in (None, ""):
                db.set_setting(key, cash)  # prima volta (bot aggiornato a giornata gia' iniziata)
    if risk_pause_reason():
        return
    day_start = float(db.get_setting("risk_day_start", balance))
    month_start = float(db.get_setting("risk_month_start", balance))
    if cash is not None:
        # Un prelievo abbassa il punto di partenza (un deposito lo alza): la regola vale
        # sul saldo rimasto, e il prelievo non conta come perdita.
        day_start += cash - float(db.get_setting("risk_day_cash") or cash)
        month_start += cash - float(db.get_setting("risk_month_cash") or cash)
    # Conta solo le operazioni CHIUSE (saldo): una perdita ancora aperta non ferma il bot.
    day_pct = (balance - day_start) / day_start * 100 if day_start else 0.0
    month_pct = (balance - month_start) / month_start * 100 if month_start else 0.0
    pause = None
    if (RISK_MONTHLY_LOSS_PCT and month_pct <= -RISK_MONTHLY_LOSS_PCT
            and db.get_setting("risk_ack_month") != month):
        pause = f"monthly:{month}"
    elif (RISK_DAILY_LOSS_PCT and day_pct <= -RISK_DAILY_LOSS_PCT
            and db.get_setting("risk_ack_day") != today):
        pause = f"daily:{today}"
    if pause:
        db.set_setting("risk_pause", pause)
        text = (f"🛑 <b>PROTEZIONE CONTO: NUOVE APERTURE IN PAUSA</b>\n"
                f"Motivo: {_risk_pause_label(pause)}\n"
                f"Giornata: {day_pct:+.1f}% | Mese: {month_pct:+.1f}% (saldo {balance:.2f}, solo operazioni chiuse)\n"
                f"Le operazioni aperte restano gestite. Per ripartire subito: {COMMAND_PREFIX}play")
        logger.warning("🛑 PROTEZIONE CONTO ATTIVATA | %s | giorno %+.1f%% mese %+.1f%%",
                       pause, day_pct, month_pct)
        try:
            await client.send_message("me", text, parse_mode="html")
        except Exception:
            logger.exception("❌ ERRORE AVVISO PROTEZIONE CONTO")
        # Avviso anche nel canale dei segnali (solo il bot che pubblica, una volta per pausa).
        if PUBLISH_TO_CHANNEL and not db.was_sent(f"riskpause:{pause}"):
            db.mark_sent(f"riskpause:{pause}")
            try:
                sent = await send_text(risk_pause_channel_text(pause))
                logger.info("📨 PROTEZIONE CONTO PUBBLICATA NEL CANALE | Destination #%s", sent.id)
            except Exception:
                logger.exception("❌ ERRORE MESSAGGIO PROTEZIONE CONTO NEL CANALE")


async def risk_loop():
    while True:
        try:
            if TRADING_ENABLED and MT5_READY and not sync.IS_FOLLOWER:
                await check_account_risk()
        except asyncio.CancelledError:
            raise
        except Exception:
            logger.exception("❌ ERRORE CONTROLLO PROTEZIONE CONTO")
        await asyncio.sleep(30)


async def mt5_connection_keeper():
    """Connette MT5 all'avvio e riprova ogni 30s se non e' disponibile."""
    global MT5_READY
    while True:
        if not MT5_READY:
            MT5_READY = await asyncio.to_thread(mt5x.connect_mt5)
            if not MT5_READY:
                logger.error("❌ MT5 non disponibile: nuovo tentativo tra 30 secondi.")
        await asyncio.sleep(30)


# ============================================================
# REPORT E BUONGIORNO PROGRAMMATI
# ============================================================

def scheduled_text(kind, day):
    if kind == "morning":
        return GOOD_MORNING_MESSAGE_TEMPLATE
    if kind == "daily":
        return reports.daily_report_text(day)
    if kind == "weekly":
        return reports.weekly_report_text(day)
    return reports.monthly_report_text(day)


async def scheduler():
    """Buongiorno lun-ven 06:00, giornaliero lun-ven 23:00, settimanale sabato
    10:00, mensile ultimo giorno del mese 23:00 (ora italiana)."""
    while True:
        try:
            if BOT_STATE != "STOPPED" and PUBLISH_TO_CHANNEL:
                for key, kind, day in reports.due_messages(reports.now_italy()):
                    if db.was_sent(key):
                        continue
                    # Segnato prima dell'invio: mai due volte, anche se Telegram e' lento.
                    db.mark_sent(key)
                    try:
                        sent = await send_text(scheduled_text(kind, day))
                        logger.info("📨 %s INVIATO | Destination #%s", kind.upper(), sent.id)
                    except Exception:
                        logger.exception("❌ ERRORE INVIO %s", kind.upper())
        except asyncio.CancelledError:
            raise
        except Exception:
            logger.exception("❌ ERRORE SCHEDULER REPORT")
        await asyncio.sleep(20)


# ============================================================
# COMANDI DA "MESSAGGI SALVATI"
# ============================================================

async def close_all_open_trades():
    closed, errors = 0, 0
    for row in db.get_pending_signals():
        async with get_lock(row["source_message_id"]):
            try:
                if TRADING_ENABLED and MT5_READY:
                    await asyncio.to_thread(mt5x.cancel_pending_order, row["order_ticket"])
                db.finish_pending(row["source_message_id"], "CANCELED")
            except Exception:
                errors += 1
                logger.exception("❌ ERRORE ANNULLAMENTO PENDENTE | #%s", row["source_message_id"])
    for row in db.get_open_signals():
        async with get_lock(row["source_message_id"]):
            current = db.get_signal(row["source_message_id"])
            if current["status"] != db.OPEN_STATUS:
                continue
            try:
                if TRADING_ENABLED and current["position_ticket"] is not None:
                    if await asyncio.to_thread(mt5x.is_position_open, current["position_ticket"]):
                        price = await asyncio.to_thread(mt5x.close_position, current["position_ticket"])
                        await finalize_close(current, "CLOSED_MANUAL", price)
                    else:
                        await finalize_if_closed_on_mt5(current)
                else:
                    db.claim_close(current["source_message_id"], "CLOSED_MANUAL", None, None)
                closed += 1
            except Exception:
                errors += 1
                logger.exception("❌ ERRORE CHIUSURA DA COMANDO | #%s", row["source_message_id"])
    return closed, errors


STATE_LABELS = {"RUNNING": "▶️ ATTIVO", "PAUSED": "⏸️ IN PAUSA", "STOPPED": "🛑 FERMATO"}


def status_text():
    rows = db.get_open_signals()
    risk = risk_pause_reason() if not sync.IS_FOLLOWER else None
    lines = [
        f"<b>STATO BOT:</b> {STATE_LABELS.get(BOT_STATE, BOT_STATE)}"
        + (f"\n🛑 <b>PROTEZIONE CONTO:</b> nuove aperture in pausa, {risk}" if risk else ""),
        f"<b>MT5:</b> {'collegato' if MT5_READY else ('modalita TEST' if not TRADING_ENABLED else 'NON collegato')}",
    ]
    ea_line = ea_status_line()
    if ea_line:
        lines.append(ea_line)
    lines += [
        f"<b>Operazioni aperte ({len(rows)}):</b>",
    ]
    profit_by_ticket = {}
    if TRADING_ENABLED and MT5_READY:
        try:
            profit_by_ticket = {int(p.ticket): float(p.profit) for p in mt5x.get_bot_positions()}
        except Exception:
            logger.exception("❌ ERRORE LETTURA POSIZIONI")
    for row in rows:
        profit = profit_by_ticket.get(int(row["position_ticket"] or 0))
        profit_txt = f" | {profit:+.2f} $" if profit is not None else ""
        tp_txt = f"{row['tp']:.2f}" if row["tp"] else "a segnale"
        lines.append(
            f"• SIGNAL {row['signal_no']} {row['direction']} @ {row['open_price']:.2f} "
            f"| SL {row['sl'] or 0:.2f} | TP {tp_txt}{' | BE' if row['be_applied'] else ''}{profit_txt}"
        )
    if not rows:
        lines.append("Nessuna")
    pending = db.get_pending_signals()
    if pending:
        lines.append(f"\n<b>Ordini pendenti ({len(pending)}):</b>")
        for row in pending:
            tp_txt = f"{row['tp']:.2f}" if row["tp"] else "a segnale"
            lines.append(
                f"• SIGNAL {row['signal_no']} {row['direction']} {row['order_type']} @ {row['entry_signal']:.2f} "
                f"| SL {row['sl'] or 0:.2f} | TP {tp_txt}"
            )
    return "\n".join(lines)


def set_ea_pause(paused):
    """Mette in pausa/riattiva l'EA creando o cancellando il suo file di pausa. Ritorna il testo di risposta."""
    if not EA_PAUSE_FILE:
        return ("⚠️ Pausa EA non configurata: aggiungi nel .env <code>EA_PAUSE_FILE=GoldTitan3_pausa.txt</code> "
                "e riavvia il bot.")
    if not TRADING_ENABLED or not MT5_READY:
        return "⚠️ MT5 non collegato: non posso cambiare lo stato dell'EA."
    try:
        path = mt5x.set_ea_pause(EA_PAUSE_FILE, paused)
    except Exception as exc:
        logger.exception("❌ ERRORE PAUSA EA")
        return f"❌ Errore pausa EA: {exc}"
    logger.info("%s EA %s (%s)", "⏸️" if paused else "▶️", "in PAUSA" if paused else "RIATTIVATO", path)
    if paused:
        return ("⏸️ <b>EA in pausa</b>: non apre operazioni nuove.\n"
                "Quelle già aperte le gestisce e chiude normalmente.\n"
                f"Per riattivarlo: {COMMAND_PREFIX}play_ea")
    return "▶️ <b>EA riattivato</b>: torna ad aprire operazioni."


def ea_status_line():
    if not EA_PAUSE_FILE or not TRADING_ENABLED or not MT5_READY:
        return ""
    try:
        return f"<b>EA:</b> {'⏸️ IN PAUSA' if mt5x.is_ea_paused(EA_PAUSE_FILE) else '▶️ attivo'}"
    except Exception:
        return "<b>EA:</b> stato sconosciuto"


async def saved_messages_handler(event):
    global BOT_STATE
    text = (event.raw_text or "").strip().lower()
    if not text.startswith(COMMAND_PREFIX):
        return
    command = text[len(COMMAND_PREFIX):].strip()
    try:
        if command == "play":
            BOT_STATE = "RUNNING"
            pause = db.get_setting("risk_pause", "")
            if pause:
                # Ripartenza manuale dopo la protezione del conto: non riscatta nello stesso giorno/mese.
                today = reports.now_italy().date().isoformat()
                db.set_setting("risk_ack_day" if pause.startswith("daily") else "risk_ack_month",
                               today if pause.startswith("daily") else today[:7])
                db.set_setting("risk_pause", "")
                logger.info("▶️ Protezione conto tolta a mano (%s)", pause)
            await event.reply(play_message(COMMAND_PREFIX), parse_mode="html")
            if EA_PAUSE_WITH_BOT and EA_PAUSE_FILE:
                await event.reply(set_ea_pause(False), parse_mode="html")
        elif command == "pausa":
            BOT_STATE = "PAUSED"
            await event.reply(paused_message(COMMAND_PREFIX), parse_mode="html")
            if EA_PAUSE_WITH_BOT and EA_PAUSE_FILE:
                await event.reply(set_ea_pause(True), parse_mode="html")
        elif command in {"pausa_ea", "pausaea"}:
            await event.reply(set_ea_pause(True), parse_mode="html")
        elif command in {"play_ea", "playea"}:
            await event.reply(set_ea_pause(False), parse_mode="html")
        elif command == "stop":
            closed, errors = await close_all_open_trades()
            BOT_STATE = "STOPPED"
            await event.reply(stopped_message(COMMAND_PREFIX, closed, errors), parse_mode="html")
        elif command == "riavvio":
            closed, errors = await close_all_open_trades()
            BOT_STATE = "RUNNING"
            await event.reply(restart_message(COMMAND_PREFIX, closed, errors), parse_mode="html")
        elif command in {"report", "reportw", "reportm"}:
            kind = {"report": "daily", "reportw": "weekly", "reportm": "monthly"}[command]
            text = scheduled_text(kind, reports.now_italy().date())
            if PUBLISH_TO_CHANNEL:
                await send_text(text)
                await event.reply(f"✅ Report {kind} inviato nel canale.")
            else:
                # Bot che non pubblica: il report arriva solo qui nei Messaggi salvati.
                await event.reply(text, parse_mode="html")
        elif command == "status":
            await event.reply(status_text(), parse_mode="html")
        else:
            await event.reply(help_message(COMMAND_PREFIX), parse_mode="html")
    except Exception:
        logger.exception("❌ ERRORE COMANDO %s", command)


# ============================================================
# AVVIO
# ============================================================

async def main():
    if not SOURCE_CHAT or (PUBLISH_TO_CHANNEL and not DESTINATION_CHAT):
        logger.error(
            "❌ Imposta TELEGRAM_SOURCE_CHAT e TELEGRAM_DESTINATION_CHAT nel file .env "
            "(usa get_chats.py per trovare gli ID)."
        )
        sys.exit(1)

    db.init_database()

    logger.info("=" * 60)
    logger.info("🚀 BOT GOLD EMPIRE -> MT5")
    logger.info("SOURCE      : %s", SOURCE_CHAT)
    logger.info("DESTINATION : %s", DESTINATION_CHAT if PUBLISH_TO_CHANNEL
                else "NESSUNA (PUBLISH_TO_CHANNEL=false: non scrive nel canale)")
    logger.info("TRADING     : %s", "ATTIVO" if TRADING_ENABLED else "DISATTIVATO (modalita TEST)")
    logger.info("SIMBOLO     : %s | Lotto %.2f | Magic %s", MT5_SYMBOL, LOT_SIZE, MAGIC_NUMBER)
    logger.info("INVERSIONE  : SIGNAL %s (il segnale opposto chiude quelli dello stesso numero)",
                ", ".join(str(n) for n in sorted(REVERSAL_SIGNALS)) or "nessuno")
    logger.info("ETA' MAX    : %.0fs | Distanza max ingresso: %s",
                MAX_SIGNAL_AGE_SECONDS, f"{MAX_ENTRY_DISTANCE:.2f} $" if MAX_ENTRY_DISTANCE else "nessun limite")
    logger.info("COMANDI     : %scomandi (in Messaggi salvati)", COMMAND_PREFIX)
    if not sync.IS_FOLLOWER:
        logger.info("REGOLE      : max %s per direzione | 1 per famiglia: %s | priorita' bassa: %s | esclusi: %s",
                    MAX_PER_DIRECTION or "nessun limite", "si" if ONE_PER_FAMILY else "no",
                    ", ".join(map(str, sorted(LOW_PRIORITY_SIGNALS))) or "nessuno",
                    ", ".join(_fmt_signal_no(n) for n in sorted(EXCLUDED_SIGNALS)) or "nessuno")
        logger.info("PROTEZIONE  : pausa a -%g%% al giorno, -%g%% al mese (0 = disattivata)",
                    RISK_DAILY_LOSS_PCT, RISK_MONTHLY_LOSS_PCT)
    if sync.IS_MASTER:
        logger.info("ALLINEAMENTO: CONTO PRINCIPALE (scrive in %s)", sync.SYNC_FILE)
    elif sync.IS_FOLLOWER:
        logger.info("ALLINEAMENTO: COPIA del conto principale (legge %s)", sync.SYNC_FILE)
    if sync.IS_MASTER or sync.IS_FOLLOWER:
        logger.info("COPIA MANUALI: %s", f"ATTIVA (MIRROR_MANUAL=true, lotto x{MIRROR_LOT_MULTIPLIER:g})"
                    if MIRROR_MANUAL else "SPENTA (manca MIRROR_MANUAL=true nel .env)")
    if EA_PAUSE_FILE:
        logger.info("PAUSA EA    : %spausa_ea / %splay_ea (file %s)%s", COMMAND_PREFIX, COMMAND_PREFIX,
                    EA_PAUSE_FILE, " | segue anche pausa/play del bot" if EA_PAUSE_WITH_BOT else "")
    if EXTRA_MANUAL_MAGICS:
        logger.info("EA ESTERNI  : magic %s trattati come operazioni a mano",
                    ", ".join(str(m) for m in sorted(EXTRA_MANUAL_MAGICS)))
    logger.info("PROGRAMMATI : buongiorno lun-ven 06:00 | report giornaliero lun-ven 23:00 | "
                "settimanale sabato 10:00 | mensile ultimo giorno 23:00")
    logger.info("=" * 60)

    await client.start()
    me = await client.get_me()
    logger.info("👤 Telegram collegato come %s (ID %s)", me.first_name, me.id)

    # Carica i dialoghi cosi' Telethon conosce gli ID dei canali.
    await client.get_dialogs()
    chats = [("SOURCE", SOURCE_CHAT)]
    if PUBLISH_TO_CHANNEL:
        chats.append(("DESTINATION", DESTINATION_CHAT))
    for label, chat_id in chats:
        try:
            entity = await client.get_entity(chat_id)
            logger.info("✅ %s: %s", label, getattr(entity, "title", chat_id))
        except Exception:
            logger.error("❌ %s %s non raggiungibile: l'account e' iscritto al canale?", label, chat_id)
            sys.exit(1)

    client.add_event_handler(source_message_handler, events.NewMessage(chats=SOURCE_CHAT))
    client.add_event_handler(source_edited_handler, events.MessageEdited(chats=SOURCE_CHAT))
    if PUBLISH_TO_CHANNEL:
        client.add_event_handler(destination_message_handler, events.NewMessage(chats=DESTINATION_CHAT))
    client.add_event_handler(saved_messages_handler, events.NewMessage(chats="me"))

    tasks = [asyncio.create_task(monitor_closures()), asyncio.create_task(scheduler())]
    if TRADING_ENABLED:
        tasks.append(asyncio.create_task(mt5_connection_keeper()))
        tasks.append(asyncio.create_task(adopt_loop()))
        if sync.IS_FOLLOWER:
            tasks.append(asyncio.create_task(sync_follower_loop()))
        if not sync.IS_FOLLOWER and (MIRROR_MANUAL and sync.IS_MASTER or MANUAL_IN_REPORTS):
            tasks.append(asyncio.create_task(master_mirror_loop()))
        if (RISK_DAILY_LOSS_PCT or RISK_MONTHLY_LOSS_PCT) and not sync.IS_FOLLOWER:
            tasks.append(asyncio.create_task(risk_loop()))

    logger.info("👂 In ascolto del canale Gold Empire...")
    try:
        await client.run_until_disconnected()
    finally:
        for task in tasks:
            task.cancel()


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        logger.info("👋 Bot fermato.")
