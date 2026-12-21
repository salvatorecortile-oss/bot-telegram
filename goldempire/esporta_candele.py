"""
Esporta le candele di MT5 in CSV (per i backtest). Non apre e non chiude nulla: legge soltanto.

Avvio (dalla cartella del bot, con MT5 aperto; il bot puo' restare acceso):
    py esporta_candele.py            ultimi 730 giorni (2 anni)
    py esporta_candele.py 365        ultimi 365 giorni

Scrive in data/:
    candele_M15.csv     candele da 15 minuti
    candele_M1.csv      candele da 1 minuto (se il broker le ha per tutto il periodo)
Colonne: time (ora server MT5, secondi), open, high, low, close, tick_volume, spread
"""
import csv
import sys
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path

import MetaTrader5 as mt5

from config import MT5_PATH, MT5_SYMBOL

OUT = Path(__file__).resolve().parent / "data"


def _fetch(timeframe, start, end):
    for _ in range(5):  # la prima richiesta a volte fa solo partire lo scaricamento dello storico
        rates = mt5.copy_rates_range(MT5_SYMBOL, timeframe, start, end)
        if rates is not None and len(rates):
            return list(rates)
        time.sleep(2)
    return []


def export(name, timeframe, start, end):
    # a pezzi da 20 giorni: MT5 rifiuta le richieste troppo grandi ("Invalid params")
    rates, seen, t = [], set(), start
    while t < end:
        t2 = min(t + timedelta(days=20), end)
        for r in _fetch(timeframe, t, t2):
            if int(r["time"]) not in seen:
                seen.add(int(r["time"]))
                rates.append(r)
        t = t2
    rates.sort(key=lambda r: int(r["time"]))
    if not rates:
        print(f"❌ {name}: nessuna candela ({mt5.last_error()})")
        return
    path = OUT / f"candele_{name}.csv"
    with open(path, "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["time", "open", "high", "low", "close", "tick_volume", "spread"])
        for r in rates:
            w.writerow([int(r["time"]), r["open"], r["high"], r["low"], r["close"],
                        int(r["tick_volume"]), int(r["spread"])])
    first = datetime.fromtimestamp(int(rates[0]["time"]), timezone.utc).strftime("%d/%m/%Y")
    last = datetime.fromtimestamp(int(rates[-1]["time"]), timezone.utc).strftime("%d/%m/%Y")
    print(f"✅ {name}: {len(rates)} candele dal {first} al {last} -> {path}")


def main():
    days = int(sys.argv[1]) if len(sys.argv) > 1 else 730
    ok = mt5.initialize(path=MT5_PATH) if MT5_PATH else mt5.initialize()
    if not ok:
        print(f"❌ MT5 non collegato: {mt5.last_error()}")
        return
    try:
        mt5.symbol_select(MT5_SYMBOL, True)
        OUT.mkdir(exist_ok=True)
        end = datetime.now(timezone.utc) + timedelta(days=1)
        start = end - timedelta(days=days + 1)
        print(f"Simbolo {MT5_SYMBOL}, ultimi {days} giorni...")
        export("M15", mt5.TIMEFRAME_M15, start, end)
        export("M1", mt5.TIMEFRAME_M1, start, end)
    finally:
        mt5.shutdown()


if __name__ == "__main__":
    main()
