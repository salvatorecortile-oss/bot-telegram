"""Invio dei messaggi nel canale di destinazione."""
import messages
import notifier
from config import DESTINATION_CHAT, PUBLISH_TO_CHANNEL
from messages import (
    format_be_applied_message,
    format_close_message,
    format_open_message,
    format_sl_updated_message,
    format_tp_updated_message,
)
from telegram_client import client


async def _send(text, silent=True, reply_to=None):
    """Con PUBLISH_TO_CHANNEL=false non scrive niente nel canale e restituisce None."""
    if not PUBLISH_TO_CHANNEL:
        return None
    sent = await client.send_message(
        DESTINATION_CHAT,
        text,
        parse_mode="html",
        silent=silent,
        reply_to=reply_to,
    )
    await notifier.notify(text)
    return sent


async def send_open_message(direction, entry, sl, tp):
    return await _send(format_open_message(direction, entry, sl, tp), silent=False)


async def edit_open_message(message_id, direction, entry, sl, tp):
    """Riscrive il messaggio di apertura gia' pubblicato (es. con lo SL messo dopo)."""
    if not PUBLISH_TO_CHANNEL or not message_id:
        return None
    text = format_open_message(direction, entry, sl, tp)
    edited = await client.edit_message(DESTINATION_CHAT, int(message_id), text, parse_mode="html")
    await notifier.notify(text, title="✏️ Apertura aggiornata nel canale")
    return edited


async def send_be_applied_message(sl, reply_to=None):
    return await _send(format_be_applied_message(sl), reply_to=reply_to)


async def send_tp_updated_message(tp, reply_to=None):
    return await _send(format_tp_updated_message(tp), reply_to=reply_to)


async def send_sl_updated_message(sl, in_profit, reply_to=None):
    return await _send(format_sl_updated_message(sl, in_profit), reply_to=reply_to)


# Chiusura tra -19,9 e +19,9 pips (TP escluso): "OPERAZIONE CHIUSA A BE", senza pips.
# Il testo si puo' personalizzare in messages.py con CLOSED_BE_MESSAGE_TEMPLATE.
BE_PIPS = 20.0
_CLOSED_BE_DEFAULT = "⚪ <b>OPERAZIONE CHIUSA A BE</b>"


async def send_close_message(close_status, pips, close_price, reply_to=None):
    if close_status not in ("CLOSED_TP", "CLOSED_BE") and pips is not None and abs(float(pips)) < BE_PIPS:
        text = getattr(messages, "CLOSED_BE_MESSAGE_TEMPLATE", _CLOSED_BE_DEFAULT)
        return await _send(text, reply_to=reply_to)
    return await _send(format_close_message(close_status, pips, close_price), reply_to=reply_to)


async def send_text(text):
    """Report e buongiorno."""
    return await _send(text)
