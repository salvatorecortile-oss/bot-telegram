"""
Prova delle notifiche personali.
1) Crea un bot con @BotFather, aprilo su Telegram e premi AVVIA.
2) Nel .env:  NOTIFY_BOT_TOKEN=<token di BotFather>
              NOTIFY_CHAT_ID=<il tuo ID Telegram>
   Il tuo ID e' il numero scritto nel log all'avvio del bot:
   "Telegram collegato come ... (ID 123456789)"
3) Lancia:  py notify_test.py   -> ti arriva un messaggio di prova dal tuo bot
"""
import asyncio

import notifier
from config import NOTIFY_BOT_TOKEN, NOTIFY_CHAT_ID


async def main():
    if not NOTIFY_BOT_TOKEN:
        print("Manca NOTIFY_BOT_TOKEN nel .env (il token che ti da' @BotFather).")
        return
    if not NOTIFY_CHAT_ID:
        print("Manca NOTIFY_CHAT_ID nel .env: e' il numero 'ID' che il bot scrive nel log all'avvio "
              "(\"Telegram collegato come ... (ID 123456789)\").")
        return
    await notifier._send("✅ <b>Notifiche Gold Empire attive</b>\nDa ora ricevi qui ogni messaggio del canale.")
    print("Messaggio di prova inviato: controlla Telegram.")
    await notifier._client.disconnect()


asyncio.run(main())
