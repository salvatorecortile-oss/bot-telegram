"""
Test del benvenuto mandato dal TUO account (Telegram simulato).
Avvio: python tests/test_guardiano.py
"""
import asyncio
import os
import sys
import tempfile
from types import SimpleNamespace

CARTELLA = tempfile.mkdtemp()
# Valori finti: niente connessione a Telegram, sessioni in una cartella temporanea.
os.environ.update({
    "TELEGRAM_API_ID": "1", "TELEGRAM_API_HASH": "x", "BOT_TOKEN": "1:x",
    "BOT_SESSION_NAME": os.path.join(CARTELLA, "bot"),
    "GUARDIANO_SESSION_NAME": os.path.join(CARTELLA, "utente"),
    "BENVENUTO_DAL_MIO_ACCOUNT": "true", "ADMIN_USER_ID": "999",
    "BENVENUTO_ATTESA_SECONDI": "0", "BENVENUTO_PAUSA_SECONDI": "0",
})
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import captcha  # noqa: E402
import guardiano  # noqa: E402
from telethon.tl import functions  # noqa: E402


class FintoUtente:
    """Il tuo account, simulato."""

    def __init__(self, conosciuti=(), iscritti=(), errore_invio=None):
        self.conosciuti = set(conosciuti)
        self.iscritti = list(iscritti)
        self.errore_invio = errore_invio
        self.inviati = []
        self.richieste = []

    async def get_input_entity(self, x):
        if isinstance(x, SimpleNamespace):
            return f"peer:{x.id}"
        if x in self.conosciuti:
            return f"peer:{x}"
        raise ValueError("non conosciuto")

    async def iter_participants(self, chat_id, limit=None):
        for u in self.iscritti:
            yield u

    async def send_message(self, peer, testo, link_preview=True):
        if self.errore_invio:
            raise self.errore_invio
        self.inviati.append((peer, testo))

    async def __call__(self, richiesta):
        self.richieste.append(richiesta)


avvisi = []


async def finto_avviso(testo):
    avvisi.append(testo)


async def finto_sleep(_):
    return None


guardiano.avvisa_admin = finto_avviso
guardiano.asyncio.sleep = finto_sleep


def sfida(username=""):
    s = captcha.nuova_sfida(0, 60, 2)
    s.dati.update(nome="Mario Rossi", username=username, chat_id=-100123, titolo="Community")
    return s


def esegui(coro):
    asyncio.run(coro)


# 1) Persona gia' conosciuta dal tuo account -> messaggio + chat segnata da leggere
guardiano.utente = u = FintoUtente(conosciuti={42})
esegui(guardiano.benvenuto_dal_mio_account(sfida(), 42, "Ciao!"))
assert u.inviati == [("peer:42", "Ciao!")], u.inviati
assert len(u.richieste) == 1 and isinstance(u.richieste[0], functions.messages.MarkDialogUnreadRequest)
assert u.richieste[0].unread is True and u.richieste[0].peer.peer == "peer:42"
assert avvisi == []

# 2) Non conosciuta ma con username -> la trova per username
guardiano.utente = u = FintoUtente(conosciuti={"mario"})
esegui(guardiano.benvenuto_dal_mio_account(sfida("mario"), 43, "Ciao!"))
assert u.inviati == [("peer:mario", "Ciao!")]

# 3) Senza username -> la cerca tra gli ultimi iscritti della community
guardiano.utente = u = FintoUtente(iscritti=[SimpleNamespace(id=7), SimpleNamespace(id=44)])
esegui(guardiano.benvenuto_dal_mio_account(sfida(), 44, "Ciao!"))
assert u.inviati == [("peer:44", "Ciao!")]

# 4) Non la trova -> nessun messaggio, ti avvisa di scrivergli a mano
guardiano.utente = u = FintoUtente(iscritti=[SimpleNamespace(id=7)])
esegui(guardiano.benvenuto_dal_mio_account(sfida(), 45, "Ciao!"))
assert u.inviati == [] and len(avvisi) == 1 and "a mano" in avvisi[0] and "tg://user?id=45" in avvisi[0]

# 5) Errore di Telegram (es. privacy della persona) -> ti avvisa, il bot non si blocca
avvisi.clear()
guardiano.utente = u = FintoUtente(conosciuti={46}, errore_invio=RuntimeError("privacy"))
esegui(guardiano.benvenuto_dal_mio_account(sfida(), 46, "Ciao!"))
assert len(avvisi) == 1 and "privacy" in avvisi[0] and u.richieste == []

# 6) Cancellazione del messaggio del captcha dopo il "Fatto"
cancellati = []


class FintoBot:
    async def delete_messages(self, chat, ids, revoke=False):
        cancellati.append((chat, ids, revoke))


guardiano.bot = FintoBot()
esegui(guardiano.cancella_captcha(42, 555))
assert cancellati == [(42, [555], True)], cancellati

print("test_guardiano: OK")
