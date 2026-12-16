"""
Prova delle notifiche personali.
1) Crea un bot con @BotFather e metti il token nel .env:  NOTIFY_BOT_TOKEN=...
2) Apri il tuo bot su Telegram e premi AVVIA (o scrivigli "ciao").
3) Lancia:  py notify_test.py   -> ti mostra il tuo NOTIFY_CHAT_ID da mettere nel .env
4) Rilancia: py notify_test.py   -> ti arriva un messaggio di prova
"""
import notifier
from config import NOTIFY_BOT_TOKEN, NOTIFY_CHAT_ID

if not NOTIFY_BOT_TOKEN:
    print("Manca NOTIFY_BOT_TOKEN nel .env (il token che ti da' @BotFather).")
elif not NOTIFY_CHAT_ID:
    updates = notifier._call("getUpdates", {}).get("result", [])
    chats = {}
    for u in updates:
        chat = (u.get("message") or u.get("my_chat_member") or {}).get("chat") or {}
        if chat.get("id"):
            chats[chat["id"]] = chat.get("first_name") or chat.get("title") or ""
    if not chats:
        print("Nessun messaggio trovato: apri il tuo bot su Telegram, premi AVVIA, poi rilancia.")
    for cid, name in chats.items():
        print(f"Trovato: {name}  ->  metti nel .env:  NOTIFY_CHAT_ID={cid}")
else:
    notifier.send_sync("✅ <b>Notifiche Gold Empire attive</b>\nDa ora ricevi qui ogni messaggio del canale.")
    print("Messaggio di prova inviato: controlla Telegram.")
