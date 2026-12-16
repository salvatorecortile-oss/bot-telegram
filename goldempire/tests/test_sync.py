"""
Test dell'allineamento tra conto principale (master) e copia (follower).
Avvio: python tests/test_sync.py
"""
import asyncio
import os
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
sys.path.insert(0, HERE)

SYNC_FILE = os.environ.setdefault("SYNC_TEST_FILE", os.path.join(tempfile.gettempdir(), f"sync_test_{os.getpid()}.db"))


async def _pass(coro_fn, seconds=0.3):
    task = asyncio.create_task(coro_fn())
    await asyncio.sleep(seconds)
    task.cancel()
    try:
        await task
    except asyncio.CancelledError:
        pass


async def master():
    os.environ.update({"SYNC_FILE": SYNC_FILE, "SYNC_ROLE": "master"})
    import test_flow as F
    tg, mt5 = F.install_fakes(True)
    import database as db
    db.set_db_path(os.path.join(tempfile.mkdtemp(), "m.db"))
    import main
    import sync
    db.init_database()
    main.MT5_READY = True
    T = __import__("test_parser")

    mt5.bid, mt5.ask = 4100.00, 4100.30
    await main.source_message_handler(F.event(F.msg(10, T.ENTRA_53_SELL)))
    mt5.bid, mt5.ask = 4155.00, 4155.30
    await main.source_message_handler(F.event(F.msg(11, T.SIGNAL_4_BUY)))
    r10, r11 = db.get_signal(10), db.get_signal(11)
    mt5.bid, mt5.ask = 4100.00, 4100.30
    # SL spostato a mano, poi BE a mano (SL all'ingresso), TP messo a mano, poi chiusura a mano
    mt5.positions[r10["position_ticket"]].sl = 4200.00
    await _pass(main.monitor_closures)
    mt5.positions[r10["position_ticket"]].sl = r10["open_price"]
    await _pass(main.monitor_closures)
    mt5.positions[r10["position_ticket"]].tp = 4000.00
    await _pass(main.monitor_closures)
    mt5.broker_close(r11["position_ticket"], 4110.00, mt5.DEAL_REASON_EXPERT)   # chiusa a mano su MT5
    await _pass(main.monitor_closures)
    events = [(e["source_message_id"], e["kind"], e["value"]) for e in sync.read_after(0)]
    assert events == [(10, "OPEN", None), (11, "OPEN", None), (10, "SL", 4200.0), (10, "BE", None),
                      (10, "TP", 4000.0), (11, "CLOSE", None)], events
    print("OK - master: scrive", events)

    # Operazione aperta A MANO sul principale (SL del segnale, ingresso piu' tardi): collegata e comunicata
    from types import SimpleNamespace
    sig = F.msg(20, T.ENTRA_56_BUY_REAL)
    sig.date = sig.date.replace(hour=max(0, sig.date.hour - 1))
    tg.history = [sig]
    tg.dest_history = []
    mt5.next_ticket += 1
    t = mt5.next_ticket
    mt5.positions[t] = SimpleNamespace(ticket=t, magic=0, symbol="XAUUSD", type=mt5.POSITION_TYPE_BUY, volume=0.01,
                                       price_open=3970.00, price_current=3970.00, sl=3933.79, tp=0.0, profit=0.0,
                                       time=t, time_msc=t)
    await main.adopt_manual_positions()
    adopt = [e for e in sync.read_after(0) if e["kind"] == "ADOPT"]
    assert len(adopt) == 1 and adopt[0]["source_message_id"] == 20, adopt
    assert adopt[0]["data"]["direction"] == "BUY" and adopt[0]["data"]["sl"] == 3933.79, adopt
    print("OK - master: operazione manuale collegata e comunicata alle copie", adopt[0]["data"])


async def follower():
    os.environ.update({"SYNC_FILE": SYNC_FILE, "SYNC_ROLE": "follower", "PUBLISH_TO_CHANNEL": "false"})
    import test_flow as F
    tg, mt5 = F.install_fakes(True)
    import database as db
    db.set_db_path(os.path.join(tempfile.mkdtemp(), "f.db"))
    import main
    db.init_database()
    main.MT5_READY = True
    T = __import__("test_parser")

    # Stessi segnali (stessi id del canale sorgente), prezzi del broker un po' diversi
    mt5.bid, mt5.ask = 4100.40, 4100.70
    await main.source_message_handler(F.event(F.msg(10, T.ENTRA_53_SELL)))
    mt5.bid, mt5.ask = 4155.40, 4155.70
    await main.source_message_handler(F.event(F.msg(11, T.SIGNAL_4_BUY)))
    r10, r11 = db.get_signal(10), db.get_signal(11)
    mt5.bid, mt5.ask = 4090.00, 4090.30
    p10 = mt5.positions[r10["position_ticket"]]

    await _pass(main.sync_follower_loop, 2.5)
    assert db.get_signal(11)["status"] == "CLOSED_MANUAL" and r11["position_ticket"] not in mt5.positions
    assert p10.sl == r10["open_price"] == 4100.40, (p10.sl, r10["open_price"])   # BE al SUO ingresso
    assert p10.tp == 4000.00
    assert db.get_signal(10)["be_applied"] == 1 and db.get_signal(10)["tp"] == 4000.00
    assert tg.sent == []                                                       # la copia non scrive nel canale
    # Gli eventi gia' applicati non vengono riapplicati
    p10.sl = 4300.00
    await _pass(main.sync_follower_loop, 2.5)
    assert p10.sl == 4300.00
    print("OK - follower: chiusura, SL, BE (al proprio ingresso) e TP copiati; 0 messaggi nel canale.")

    # Operazione manuale sulla copia SENZA SL, ingresso diverso: aperta solo dopo -> si collega appena compare
    from types import SimpleNamespace
    assert db.get_signal(20) is None
    assert "20" in main._pending_adopts()          # l'ADOPT e' arrivato prima della posizione: in attesa
    mt5.next_ticket += 1
    t = mt5.next_ticket
    mt5.positions[t] = SimpleNamespace(ticket=t, magic=0, symbol="XAUUSD", type=mt5.POSITION_TYPE_BUY, volume=0.01,
                                       price_open=3897.63, price_current=3897.63, sl=0.0, tp=0.0, profit=0.0,
                                       time=t, time_msc=t)
    # una posizione di un ALTRO bot (magic diverso) nella stessa direzione non va toccata
    mt5.next_ticket += 1
    other = mt5.next_ticket
    mt5.positions[other] = SimpleNamespace(ticket=other, magic=26090102, symbol="XAUUSD", type=mt5.POSITION_TYPE_BUY,
                                           volume=0.01, price_open=3899.0, price_current=3899.0, sl=0.0, tp=0.0,
                                           profit=0.0, time=other, time_msc=other)
    await _pass(main.sync_follower_loop, 2.5)
    r = db.get_signal(20)
    assert r and r["status"] == "OPENED" and r["position_ticket"] == t, r
    assert mt5.positions[t].sl == 3933.79 and mt5.positions[other].sl == 0.0
    assert "20" not in main._pending_adopts()
    print("OK - follower: operazione manuale senza SL collegata al segnale del principale e SL copiato.")

    # Operazione aperta a mano sulla copia, SENZA SL/TP e ingresso lontano, che il principale
    # NON ha collegato (nessun ADOPT): la copia trova da sola il segnale per direzione e orario.
    import sqlite3
    import time as _time
    from datetime import timedelta
    now = F.msg(0, "").date
    s30, s31, s32 = (F.msg(i, T.ENTRA_53_SELL) for i in (30, 31, 32))
    s30.date, s31.date, s32.date = now - timedelta(hours=3), now - timedelta(hours=1), now + timedelta(minutes=30)
    tg.history = [s32, s31, s30]
    with sqlite3.connect(SYNC_FILE) as c:   # il principale ha aperto il 30 e poi spostato lo SL
        c.execute("INSERT INTO sync_events (source_message_id, kind, value, created_at) VALUES (30, 'OPEN', NULL, '')")
        c.execute("INSERT INTO sync_events (source_message_id, kind, value, created_at) VALUES (30, 'SL', 4200, '')")
    main.mt5x.MT5_SYMBOL = "XAUUSD"
    mt5.next_ticket += 1
    t2 = mt5.next_ticket
    mt5.positions[t2] = SimpleNamespace(ticket=t2, magic=0, symbol="XAUUSD", type=mt5.POSITION_TYPE_SELL, volume=0.01,
                                        price_open=4060.00, price_current=4060.00, sl=0.0, tp=0.0, profit=0.0,
                                        time=int(_time.time()) - 600, time_msc=0)
    await main.adopt_manual_positions()
    r30 = db.get_signal(30)
    assert r30 and r30["status"] == "OPENED" and r30["position_ticket"] == t2, r30
    assert mt5.positions[t2].sl == 4200.0 and r30["sl"] == 4200.0, (mt5.positions[t2].sl, r30)
    assert db.get_signal(31) is None and db.get_signal(32) is None
    print("OK - follower: operazione manuale senza SL collegata da sola (direzione + orario) e SL del principale messo.")

    # Senza nessuna informazione dal principale: prende il segnale piu' recente prima dell'apertura (31)
    mt5.next_ticket += 1
    t3 = mt5.next_ticket
    mt5.positions[t3] = SimpleNamespace(ticket=t3, magic=0, symbol="XAUUSD", type=mt5.POSITION_TYPE_SELL, volume=0.01,
                                        price_open=4050.00, price_current=4050.00, sl=0.0, tp=0.0, profit=0.0,
                                        time=int(_time.time()) - 300, time_msc=0)
    await main.adopt_manual_positions()
    r31 = db.get_signal(31)
    assert r31 and r31["position_ticket"] == t3 and mt5.positions[t3].sl == 4350.0, (r31, mt5.positions[t3].sl)
    assert db.get_signal(32) is None
    print("OK - follower: senza dati del principale usa SL/TP del segnale Telegram.")


async def master_mirror():
    """Copia identica delle operazioni aperte A MANO sul principale (MIRROR_MANUAL=true)."""
    os.environ.update({"SYNC_FILE": SYNC_FILE, "SYNC_ROLE": "master"})
    import test_flow as F
    tg, mt5 = F.install_fakes(True)
    import database as db
    db.set_db_path(os.path.join(tempfile.mkdtemp(), "m2.db"))
    import main
    import sync
    import json
    from types import SimpleNamespace
    db.init_database()
    main.MT5_READY = True
    main.MIRROR_MANUAL = True
    main.MANUAL_IN_REPORTS = False      # prima parte: solo copia e messaggi (comportamento senza database)
    T = __import__("test_parser")

    def manual(direction, volume, sl, tp):
        mt5.next_ticket += 1
        t = mt5.next_ticket
        mt5.positions[t] = SimpleNamespace(ticket=t, magic=0, symbol="XAUUSD", volume=volume, price_open=4100.0,
                                           type=mt5.POSITION_TYPE_BUY if direction == "BUY" else mt5.POSITION_TYPE_SELL,
                                           price_current=4100.0, sl=sl, tp=tp, profit=0.0, time=t, time_msc=t)
        return t

    mt5.bid, mt5.ask = 4100.00, 4100.30
    n0 = len(tg.sent)
    old = manual("BUY", 0.01, 4050.0, 0.0)              # gia' aperta all'attivazione: NON copiata
    await main.master_mirror_once()
    m1 = manual("SELL", 0.03, 4150.0, 4000.0)           # nuova, contro le regole: copiata identica
    m2 = manual("BUY", 0.02, 4060.0, 4200.0)
    await main.master_mirror_once()
    mt5.positions[m1].sl = 4140.0                          # SL spostato a mano
    await main.master_mirror_once()
    mt5.positions[m1].volume = 0.01                        # chiusura parziale a mano (0,02)
    await main.master_mirror_once()
    mt5.broker_close(m1, 4090.0, mt5.DEAL_REASON_EXPERT)   # chiusa a mano
    await main.master_mirror_once()
    # Nel canale: apertura m1, apertura m2, SL di m1 (in reply), chiusura di m1 (in reply)
    posts = tg.sent[n0:]
    assert len(posts) == 4, [m.text for m in posts]
    assert "SELL" in posts[0].text and "BUY" in posts[1].text, posts
    assert posts[2].reply_to == posts[0].id and posts[3].reply_to == posts[0].id, posts
    assert "PROFITTO" in posts[3].text and "100" in posts[3].text, posts[3].text
    assert str(m2) in json.loads(db.get_setting("mirror_posts")) and str(m1) not in json.loads(db.get_setting("mirror_posts"))
    # Aperta SENZA SL e TP: il primo SL e il primo TP modificano il messaggio di apertura (niente messaggi nuovi);
    # lo SL spostato dopo esce come messaggio normale
    m3 = manual("SELL", 0.01, 0.0, 0.0)
    await main.master_mirror_once()
    n = len(tg.sent)
    open_post = tg.sent[-1]
    mt5.positions[m3].sl = 4150.0
    await main.master_mirror_once()
    assert len(tg.sent) == n and tg.edits[-1][0] == open_post.id and "4150" in tg.edits[-1][1], tg.edits
    mt5.positions[m3].tp = 4000.0
    await main.master_mirror_once()
    assert len(tg.sent) == n and "4000" in tg.edits[-1][1] and "4150" in tg.edits[-1][1], tg.edits
    mt5.positions[m3].sl = 4130.0
    await main.master_mirror_once()
    assert len(tg.sent) == n + 1 and tg.sent[-1].reply_to == open_post.id and "4130" in tg.sent[-1].text
    # Operazione di un segnale chiusa in parte a mano sul principale
    await main.source_message_handler(F.event(F.msg(40, T.ENTRA_53_SELL)))
    r40 = db.get_signal(40)
    mt5.positions[r40["position_ticket"]].volume = 0.02
    db.update_volume(40, 0.02)
    await main.master_mirror_once()                        # niente: volume uguale
    mt5.positions[r40["position_ticket"]].volume = 0.01
    await main.master_mirror_once()
    ev = [(e["source_message_id"], e["kind"], e["value"]) for e in sync.read_after(0)
          if e["kind"].startswith("MIRROR_") or e["kind"] == "PARTIAL"]
    assert not any(s == old for s, _, _ in ev), ev
    assert ev == [(m1, "MIRROR_OPEN", None), (m2, "MIRROR_OPEN", None), (m1, "MIRROR_SLTP", None),
                  (m1, "MIRROR_PARTIAL", 0.02), (m1, "MIRROR_CLOSE", None), (m3, "MIRROR_OPEN", None),
                  (m3, "MIRROR_SLTP", None), (m3, "MIRROR_SLTP", None), (m3, "MIRROR_SLTP", None),
                  (40, "PARTIAL", 0.01)], ev
    # Se MT5 non risponde (positions_get = None) non deve chiudere nulla sulle copie
    real = mt5.positions_get
    mt5.positions_get = lambda ticket=None, symbol=None: None
    try:
        await main.master_mirror_once()
        raise AssertionError("doveva fallire")
    except RuntimeError:
        pass
    mt5.positions_get = real
    assert len([e for e in sync.read_after(0) if e["kind"] == "MIRROR_CLOSE"]) == 1
    # MANUAL_IN_REPORTS=true: l'operazione manuale e' salvata nel database come le altre
    main.MANUAL_IN_REPORTS = True
    mt5.bid, mt5.ask = 4100.00, 4100.30
    m4 = manual("SELL", 0.01, 4150.0, 0.0)
    await main.master_mirror_once()
    row = db.get_signal(-m4)
    assert row and row["status"] == "OPENED" and row["position_ticket"] == m4 and row["destination_message_id"], row
    open_post = row["destination_message_id"]
    assert main.open_limit_reason({"signal_no": 4, "direction": "SELL"}) is None   # non toglie posto ai segnali
    n = len(tg.sent)
    mt5.positions[m4].sl = 4140.0
    await main.master_mirror_once()
    await _pass(main.monitor_closures)
    assert len(tg.sent) == n + 1 and tg.sent[-1].reply_to == open_post and "4140" in tg.sent[-1].text, tg.sent[n:]
    mt5.broker_close(m4, 4090.0, mt5.DEAL_REASON_EXPERT)
    await main.master_mirror_once()
    await _pass(main.monitor_closures)
    row = db.get_signal(-m4)
    assert row["status"] == "CLOSED_EXTERNAL" and abs(row["pips"] - 100) < 1e-6, row
    assert len(tg.sent) == n + 2 and tg.sent[-1].reply_to == open_post and "PROFITTO" in tg.sent[-1].text
    import reports
    from datetime import date
    reports.REPORT_FROM_MT5 = False      # qui si controlla il database del bot
    rep = reports.daily_report_text(reports.now_italy().date())
    assert "Vincenti: 1" in rep, rep
    # Manuale salvata che poi corrisponde a un segnale della sala (stesso SL): passa sotto il segnale
    sig = F.msg(60, T.ENTRA_56_BUY_REAL)
    tg.history = [sig]
    tg.dest_history = []
    m5 = manual("BUY", 0.01, 3933.79, 0.0)
    await main.master_mirror_once()
    post5 = db.get_signal(-m5)["destination_message_id"]
    await main.adopt_manual_positions()
    assert db.get_signal(-m5) is None and db.get_signal(60)["position_ticket"] == m5, db.get_signal(60)
    assert db.get_signal(60)["destination_message_id"] == post5
    # Operazione di un EA esterno (magic indicato nel .env): trattata come manuale, mai collegata alla sala
    main.EXTRA_MANUAL_MAGICS = {777001}
    mt5.next_ticket += 1
    ea = mt5.next_ticket
    mt5.positions[ea] = SimpleNamespace(ticket=ea, magic=777001, symbol="XAUUSD", volume=0.02, price_open=4100.0,
                                        type=mt5.POSITION_TYPE_SELL, price_current=4100.0, sl=4150.0, tp=0.0,
                                        profit=0.0, time=ea, time_msc=ea)
    await main.master_mirror_once()
    assert db.get_signal(-ea) and db.get_signal(-ea)["status"] == "OPENED"
    assert any(e["kind"] == "MIRROR_OPEN" and e["source_message_id"] == ea for e in sync.read_after(0))
    other = mt5.next_ticket + 1                              # magic di un altro programma: ignorato
    mt5.positions[other] = SimpleNamespace(ticket=other, magic=555, symbol="XAUUSD", volume=0.01, price_open=4100.0,
                                           type=mt5.POSITION_TYPE_SELL, price_current=4100.0, sl=0.0, tp=0.0,
                                           profit=0.0, time=other, time_msc=other)
    mt5.next_ticket += 1
    await main.master_mirror_once()
    assert db.get_signal(-other) is None
    mt5.broker_close(ea, 4100.0, mt5.DEAL_REASON_EXPERT)
    mt5.positions.pop(other)
    await main.master_mirror_once()
    await _pass(main.monitor_closures)
    print("OK - principale: operazione manuale salvata nel database, SL e chiusura nel canale, nel report.")

    print("OK - principale: operazioni manuali (apertura, SL, parziale, chiusura) e parziali dei segnali scritti.")


async def follower_mirror():
    os.environ.update({"SYNC_FILE": SYNC_FILE, "SYNC_ROLE": "follower", "PUBLISH_TO_CHANNEL": "false"})
    import test_flow as F
    tg, mt5 = F.install_fakes(True)
    import database as db
    db.set_db_path(os.path.join(tempfile.mkdtemp(), "f2.db"))
    import main
    import json
    db.init_database()
    main.MT5_READY = True
    main.MIRROR_MANUAL = True
    T = __import__("test_parser")
    # Copia che prima leggeva il file di un ALTRO principale (punto di lettura vecchio e alto):
    # deve leggere comunque il file nuovo dall'inizio
    db.set_setting("sync_last_id", 999)
    mt5.bid, mt5.ask = 4100.40, 4100.70
    await main.source_message_handler(F.event(F.msg(40, T.ENTRA_53_SELL)))
    p40 = mt5.positions[db.get_signal(40)["position_ticket"]]
    p40.volume = 0.02
    db.update_volume(40, 0.02)
    await _pass(main.sync_follower_loop, 2.5)
    mirror = json.loads(db.get_setting("mirror_map"))
    copies = [p for p in mt5.positions.values() if p.ticket != p40.ticket]
    assert len(copies) == 3, copies                        # m1 e m4 aperte e chiuse; m2, m3, m5 ancora aperte
    c = copies[0]
    assert copies[1].sl == 4130.0 and copies[1].tp == 4000.0, copies[1]  # m3: SL/TP messi dopo, copiati
    assert c.type == mt5.POSITION_TYPE_BUY and c.volume == 0.02 and c.sl == 4060.0 and c.tp == 4200.0, c
    assert len(mirror) == 3 and list(mirror.values()) == [p.ticket for p in copies], mirror
    closed_m1 = [d for d in mt5.deals if d.entry == mt5.DEAL_ENTRY_OUT]
    assert len(closed_m1) >= 2                             # parziale + chiusura della copia di m1 (+ parziale del 40)
    assert p40.volume == 0.01 and db.get_signal(40)["volume"] == 0.01, (p40.volume, db.get_signal(40))
    # La copia identica non viene "collegata" a un segnale dall'adozione
    await main.adopt_manual_positions()
    assert db.get_open_signals()[0]["source_message_id"] == 40 and len(db.get_open_signals()) == 1
    # Operazione manuale del principale arrivata troppo tardi (copia spenta piu' di 5 minuti): non aperta
    n = len(mt5.positions)
    await main.apply_mirror_event({"id": 0, "source_message_id": 777, "kind": "MIRROR_OPEN", "value": None,
                                   "data": {"direction": "BUY", "volume": 0.01, "sl": 0, "tp": 0, "at": 1.0}})
    assert len(mt5.positions) == n and "777" not in json.loads(db.get_setting("mirror_map"))
    # Conto cent: lotto del principale x10 (0,01 -> 0,10), anche per le chiusure parziali
    main.MIRROR_LOT_MULTIPLIER = 10
    await main.apply_mirror_event({"id": 0, "source_message_id": 888, "kind": "MIRROR_OPEN", "value": None,
                                   "data": {"direction": "SELL", "volume": 0.03, "sl": 0, "tp": 0, "at": __import__("time").time()}})
    cent = mt5.positions[json.loads(db.get_setting("mirror_map"))["888"]]
    assert abs(cent.volume - 0.3) < 1e-9, cent.volume
    await main.apply_mirror_event({"id": 0, "source_message_id": 888, "kind": "MIRROR_PARTIAL", "value": 0.02,
                                   "data": {"left": 0.01}})
    assert abs(cent.volume - 0.1) < 1e-9, cent.volume
    await main.apply_mirror_event({"id": 0, "source_message_id": 888, "kind": "MIRROR_CLOSE", "value": None, "data": None})
    assert cent.ticket not in mt5.positions
    main.MIRROR_LOT_MULTIPLIER = 1
    # Evento riletto (es. dopo un riavvio): la chiusura parziale non viene rifatta
    await main.apply_mirror_event({"id": 0, "source_message_id": 40, "kind": "PARTIAL", "value": 0.01,
                                   "data": {"left": 0.01}})
    assert p40.volume == 0.01, p40.volume
    # File ricreato (punto di lettura oltre l'ultimo evento): si riparte da 0
    import sync
    db.set_setting("sync_last_id:" + os.path.normcase(os.path.abspath(sync.SYNC_FILE)), 10 ** 6)
    await _pass(main.sync_follower_loop, 2.5)
    assert p40.volume == 0.01 and len(json.loads(db.get_setting("mirror_map"))) == 3
    print("OK - copia: operazione manuale del principale aperta identica (lotto, SL, TP), parziale e chiusura copiate.")


if __name__ == "__main__":
    if len(sys.argv) > 1:
        asyncio.run({"master": master, "follower": follower, "master_mirror": master_mirror,
                     "follower_mirror": follower_mirror}[sys.argv[1]]())
    else:
        if os.path.exists(SYNC_FILE):
            os.remove(SYNC_FILE)
        subprocess.run([sys.executable, __file__, "master"], check=True)
        subprocess.run([sys.executable, __file__, "follower"], check=True)
        subprocess.run([sys.executable, __file__, "master_mirror"], check=True)
        subprocess.run([sys.executable, __file__, "follower_mirror"], check=True)
        os.remove(SYNC_FILE)
