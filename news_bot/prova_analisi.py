"""
Prova l'analisi del giorno su XAU/USD.

    python prova_analisi.py                  -> analisi di oggi, mostrata qui senza pubblicarla
    python prova_analisi.py 2026-12-09       -> analisi di un altro giorno di questa settimana
    python prova_analisi.py --invia          -> la pubblica nel canale (NEWS_CHANNEL)
    python prova_analisi.py --sentiment      -> prova solo il collegamento a Myfxbook
"""
import asyncio
import re
import sys
from datetime import datetime

import analisi
import calendario
import config
import messages
import myfxbook

if "--sentiment" in sys.argv:
    if not config.MYFXBOOK_EMAIL:
        sys.exit("Metti MYFXBOOK_EMAIL e MYFXBOOK_PASSWORD nel file .env")
    print("Sentiment XAU/USD:", myfxbook.xau_sentiment() or "non disponibile (vedi il log sopra)")
    sys.exit()

now = datetime.now(calendario.TZ)
for arg in sys.argv[1:]:
    if re.match(r"\d{4}-\d{2}-\d{2}$", arg):
        now = datetime.fromisoformat(arg).replace(hour=12, tzinfo=calendario.TZ)

text = analisi.build_daily_analysis(now)
if not text:
    sys.exit(f"Nessuna news rossa USD il {now:%d/%m/%Y}: il bot non manderebbe l'analisi.")
print(re.sub(r"<[^>]+>", "", text))

if "--invia" in sys.argv:
    from telethon import TelegramClient

    async def send():
        async with TelegramClient(config.SESSION_NAME, config.API_ID, config.API_HASH) as client:
            await client.get_dialogs()
            channel = await client.get_entity(config.NEWS_CHANNEL)
            for part in messages.split_message(text):
                await client.send_message(channel, part, parse_mode="html", link_preview=False)
            print(f"\nInviata in: {getattr(channel, 'title', config.NEWS_CHANNEL)}")

    asyncio.run(send())
