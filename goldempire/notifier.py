"""
Notifiche personali: un bot Telegram (creato con @BotFather) ti manda in chat privata
una copia dei messaggi pubblicati nel canale. Arrivano con il suono perche' le manda
un altro account (il bot), non il tuo.
"""
import asyncio
import json
import logging
import urllib.parse
import urllib.request

from config import NOTIFY_BOT_TOKEN, NOTIFY_CHAT_ID

logger = logging.getLogger(__name__)


def enabled():
    return bool(NOTIFY_BOT_TOKEN and NOTIFY_CHAT_ID)


def _call(method, params, timeout=10):
    url = f"https://api.telegram.org/bot{NOTIFY_BOT_TOKEN}/{method}"
    data = urllib.parse.urlencode(params).encode()
    with urllib.request.urlopen(urllib.request.Request(url, data=data), timeout=timeout) as resp:
        return json.loads(resp.read().decode())


def send_sync(text):
    return _call("sendMessage", {"chat_id": NOTIFY_CHAT_ID, "text": text, "parse_mode": "HTML",
                                 "disable_web_page_preview": "true"})


async def notify(text, title="🔔 Canale Elite"):
    """Manda la notifica senza mai bloccare o rompere il bot (un errore finisce solo nel log)."""
    if not enabled() or not text:
        return
    try:
        await asyncio.to_thread(send_sync, f"<b>{title}</b>\n\n{text}")
    except Exception as exc:  # noqa: BLE001
        logger.warning("⚠️ Notifica Telegram non inviata: %s", exc)
