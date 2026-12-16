"""
Notifiche personali: un bot Telegram (creato con @BotFather) ti manda in chat privata
una copia dei messaggi pubblicati nel canale. Arrivano con il suono perche' le manda
un altro account (il bot), non il tuo.

Il bot si collega a Telegram con lo stesso sistema del bot principale (Telethon),
non via HTTPS: cosi' funziona anche se sulla VPS un antivirus/firewall controlla le
connessioni web.
"""
import asyncio
import logging

from config import API_HASH, API_ID, BASE_DIR, NOTIFY_BOT_TOKEN, NOTIFY_CHAT_ID

logger = logging.getLogger(__name__)

_client = None
_lock = asyncio.Lock()


def enabled():
    return bool(NOTIFY_BOT_TOKEN and NOTIFY_CHAT_ID)


async def _bot():
    global _client
    async with _lock:
        if _client is None or not _client.is_connected():
            from telethon import TelegramClient
            client = TelegramClient(str(BASE_DIR / "notify_bot"), API_ID, API_HASH)
            await client.start(bot_token=NOTIFY_BOT_TOKEN)
            _client = client
        return _client


async def _send(text):
    client = await _bot()
    await client.send_message(int(NOTIFY_CHAT_ID), text, parse_mode="html", link_preview=False)


async def notify(text, title="🔔 Canale Elite"):
    """Manda la notifica senza mai bloccare o rompere il bot (un errore finisce solo nel log)."""
    if not enabled() or not text:
        return
    try:
        await asyncio.wait_for(_send(f"<b>{title}</b>\n\n{text}"), timeout=30)
    except Exception as exc:  # noqa: BLE001
        logger.warning("⚠️ Notifica Telegram non inviata: %s", exc)
