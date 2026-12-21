"""
Test della pausa dell'EA da Telegram (comandi pausa_ea / play_ea e status).
Avvio: python tests/test_ea_pause.py
"""
import asyncio
import os
import sys
import tempfile
from types import SimpleNamespace

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
sys.path.insert(0, HERE)

DATA_PATH = tempfile.mkdtemp()
os.environ.update({"EA_PAUSE_FILE": "GoldTitan3_pausa.txt", "EA_PAUSE_WITH_BOT": "true",
                   "COMMAND_PREFIX": "bot10_"})


class Cmd:
    def __init__(self, text):
        self.raw_text = text
        self.replies = []

    async def reply(self, text, **kwargs):
        self.replies.append(text)


async def run():
    import test_flow as F
    tg, mt5 = F.install_fakes(True)
    mt5.terminal_info = lambda: SimpleNamespace(data_path=DATA_PATH)
    import database as db
    db.set_db_path(os.path.join(tempfile.mkdtemp(), "ea.db"))
    import main
    db.init_database()
    main.MT5_READY = True
    pause_file = os.path.join(DATA_PATH, "MQL5", "Files", "GoldTitan3_pausa.txt")

    async def cmd(text):
        ev = Cmd(text)
        await main.saved_messages_handler(ev)
        return "\n".join(ev.replies)

    out = await cmd("bot10_pausa_ea")
    assert os.path.exists(pause_file) and "EA in pausa" in out, out
    assert main.BOT_STATE != "PAUSED"          # pausa_ea non ferma il bot
    assert "IN PAUSA" in await cmd("bot10_status")
    out = await cmd("bot10_play_ea")
    assert not os.path.exists(pause_file) and "EA riattivato" in out, out
    assert "attivo" in await cmd("bot10_status")

    # EA_PAUSE_WITH_BOT=true: pausa/play del bot comandano anche l'EA
    await cmd("bot10_pausa")
    assert main.BOT_STATE == "PAUSED" and os.path.exists(pause_file)
    await cmd("bot10_play")
    assert main.BOT_STATE == "RUNNING" and not os.path.exists(pause_file)

    # MT5 non collegato: nessun errore, solo avviso
    main.MT5_READY = False
    assert "non collegato" in await cmd("bot10_pausa_ea")
    assert not os.path.exists(pause_file)

    # funzione spenta
    main.MT5_READY = True
    main.EA_PAUSE_FILE = ""
    assert "non configurata" in await cmd("bot10_pausa_ea")
    print("✅ test_ea_pause OK")


asyncio.run(run())
