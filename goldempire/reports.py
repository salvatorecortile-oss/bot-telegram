"""
Report giornaliero / settimanale / mensile e buongiorno (orari Europe/Rome).

- Buongiorno: lun-ven alle 06:00
- Giornaliero: lun-ven alle 23:00 (operazioni chiuse oggi)
- Settimanale: sabato alle 10:00 (operazioni chiuse da lunedi')
- Mensile: ultimo giorno del mese alle 23:00 (operazioni chiuse dal giorno 1)
"""
import calendar
import re
from datetime import datetime, time, timedelta, timezone

try:
    from zoneinfo import ZoneInfo
    ITALY_TZ = ZoneInfo("Europe/Rome")
except Exception:  # Windows senza il pacchetto tzdata
    ITALY_TZ = None

import database as db
from config import (LOT_SIZE, PIP_SIZE, REPORT_ACCOUNT_PROFIT, REPORT_FROM_MT5, REPORT_LOT_NOTE,
                    REPORT_OPEN_IN_PIPS)
from messages import (
    DAILY_REPORT_TEMPLATE,
    MONTHLY_REPORT_TEMPLATE,
    WEEKLY_REPORT_TEMPLATE,
)

# Operazione chiusa tra -19,9 e +19,9 pips (o BE preso) = BE: non conta ne' come
# vincente ne' come persa (e nemmeno nel win rate), ma i suoi pips restano nel totale.
_BE_PIPS = 20.0

_MONTHS = {1: "GEN", 2: "FEB", 3: "MAR", 4: "APR", 5: "MAG", 6: "GIU",
           7: "LUG", 8: "AGO", 9: "SET", 10: "OTT", 11: "NOV", 12: "DIC"}

# Se il PC era spento all'orario previsto, il messaggio parte comunque
# entro questa finestra; oltre viene saltato (niente report "vecchi").
LATE_WINDOW = timedelta(hours=3)


def now_italy():
    return datetime.now(ITALY_TZ) if ITALY_TZ else datetime.now().astimezone()


def _local_midnight(day):
    naive = datetime.combine(day, time(0, 0))
    return naive.replace(tzinfo=ITALY_TZ) if ITALY_TZ else naive.astimezone()


def _fmt_day(day):
    return f"{day.day} {_MONTHS[day.month]}"


def _open_positions_mt5():
    """Posizioni aperte sull'oro sul conto (tutte, anche a mano) come righe del report, o None."""
    if not REPORT_FROM_MT5:
        return None
    try:
        import mt5_executor as mt5x
        positions = mt5x.get_symbol_positions_checked()
    except Exception:
        return None
    return [{"direction": "BUY" if int(p.type) == 0 else "SELL", "position_ticket": int(p.ticket), "pos": p}
            for p in positions]


def _open_list(rows=None):
    """Elenco delle operazioni aperte, con lotti e profitto/perdita attuale da MT5."""
    if rows is None:
        rows = db.get_open_signals()
    if not rows:
        return ""

    # Profitto e lotti attuali da MT5 (se MT5 non e' collegato, mostra solo i dati del segnale).
    positions = {}
    try:
        import mt5_executor as mt5x
        positions = {int(p.ticket): p for p in mt5x.get_bot_positions()}
    except Exception:
        pass

    lines = []
    total = 0.0
    shown = False
    for r in rows:
        line = f"• XAUUSD {r['direction']}"
        p = r.get("pos") or positions.get(int(r["position_ticket"] or 0))
        if p is not None:
            shown = True
            if REPORT_OPEN_IN_PIPS:
                # Pips "running": uguali su ogni conto, non dipendono da lotto e valuta.
                sign = 1 if r["direction"] == "BUY" else -1
                pips = (float(p.price_current) - float(p.price_open)) * sign / PIP_SIZE
                total += pips
                line += f" {round(pips):+d} pips"
            else:
                total += float(p.profit)
                line += f" {float(p.profit):+.2f} $"
        lines.append(line)

    text = "\n".join(lines) + "\n"
    if shown:
        text += (f"\n💰 Flottante totale: {round(total):+d} pips\n" if REPORT_OPEN_IN_PIPS
                 else f"\n💰 Flottante totale: {total:+.2f} $\n")
    return text


def _is_be(r):
    return r["status"] == "CLOSED_BE" or abs(r["pips"]) < _BE_PIPS


def _stats(rows, open_rows=None):
    operations = len(rows)
    wins = sum(1 for r in rows if not _is_be(r) and r["pips"] > 0)
    losses = sum(1 for r in rows if not _is_be(r) and r["pips"] < 0)
    return {
        "operations": operations,
        "wins": wins,
        "losses": losses,
        "be": sum(1 for r in rows if _is_be(r)),
        "win_rate": (wins / (wins + losses) * 100.0) if (wins + losses) else 0.0,
        "pips": sum(r["pips"] for r in rows),
        # Operazioni ancora aperte al momento del report.
        "open_operations": len(open_rows) if open_rows is not None else len(db.get_open_signals()),
        "open_list": _open_list(open_rows),
    }


def _is_total_line(line):
    """La riga "TOT ... PIPS" del report (non "Flottante totale")."""
    return re.search(r"\bTOT\b", line.upper()) is not None and "PIPS" in line.upper()


_CURRENCY = {"EUR": "€", "USD": "$", "GBP": "£"}


def _account_profit_line(start_day, end_day_exclusive):
    """'💶 Profitto conto (0,01 lotti): +24,51 €' dal conto MT5, oppure '' se non disponibile."""
    if not REPORT_ACCOUNT_PROFIT:
        return ""
    try:
        import mt5_executor as mt5x
        start = _local_midnight(start_day).astimezone(timezone.utc)
        end = _local_midnight(end_day_exclusive).astimezone(timezone.utc)
        result = mt5x.closed_profit_between(start, end)
    except Exception:
        return ""
    if result is None:
        return ""
    profit, currency = result
    symbol = _CURRENCY.get(str(currency).upper(), str(currency))
    icon = "💶" if symbol == "€" else "💵"
    amount = f"{profit:+,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")
    lots = f"{LOT_SIZE:.2f}".replace(".", ",")
    return f"{icon} Profitto conto ({lots} lotti): {amount} {symbol}"


def _render(template, account_line="", **values):
    """Report con la riga BE: se il template di messages.py non ha {be}, la aggiunge sotto "Perse"."""
    text = template.format(**values)
    if "{be}" not in template:
        lines = text.split("\n")
        for i, line in enumerate(lines):
            if "Perse:" in line:
                lines.insert(i + 1, f"⚪ BE: {values['be']}")
                break
        text = "\n".join(lines)
    if account_line:
        lines = text.split("\n")
        for i, line in enumerate(lines):
            if _is_total_line(line):
                lines.insert(i + 1, account_line)
                break
        text = "\n".join(lines)
    if REPORT_LOT_NOTE:
        lines = text.split("\n")
        for i, line in enumerate(lines):
            if _is_total_line(line):
                lines.insert(i + 1, REPORT_LOT_NOTE)
                break
        text = "\n".join(lines)
    return text


def _rows(start_day, end_day_exclusive):
    start = _local_midnight(start_day).astimezone(timezone.utc)
    end = _local_midnight(end_day_exclusive).astimezone(timezone.utc)
    if REPORT_FROM_MT5:
        # Le operazioni vere del conto: tutte quelle chiuse su MT5, anche aperte a mano.
        try:
            import mt5_executor as mt5x
            closed = mt5x.closed_positions_between(start, end)
            if closed is not None:
                return [{"status": "CLOSED_MT5", "pips": r["pips"], "direction": r["direction"]} for r in closed]
        except Exception:
            pass
    return db.get_closed_between(start, end)


def _report_stats(start_day, end_day_exclusive):
    return _stats(_rows(start_day, end_day_exclusive), _open_positions_mt5())


def daily_report_text(day):
    stats = _report_stats(day, day + timedelta(days=1))
    return _render(DAILY_REPORT_TEMPLATE, account_line=_account_profit_line(day, day + timedelta(days=1)),
                   date=day.strftime("%d/%m/%Y"), **stats)


def weekly_report_text(day):
    """Settimana (lunedi'-venerdi') che contiene `day`; se e' weekend, quella appena finita."""
    monday = day - timedelta(days=day.weekday())
    friday = monday + timedelta(days=4)
    stats = _report_stats(monday, monday + timedelta(days=7))
    return _render(WEEKLY_REPORT_TEMPLATE, account_line=_account_profit_line(monday, monday + timedelta(days=7)),
                   date_range=f"{_fmt_day(monday)} - {_fmt_day(friday)}", **stats)


def monthly_report_text(day):
    first = day.replace(day=1)
    last = day.replace(day=calendar.monthrange(day.year, day.month)[1])
    stats = _report_stats(first, last + timedelta(days=1))
    return _render(MONTHLY_REPORT_TEMPLATE, account_line=_account_profit_line(first, last + timedelta(days=1)),
                   date_range=f"{_fmt_day(first)} - {_fmt_day(last)}", **stats)


def due_messages(now):
    """
    Messaggi programmati da inviare adesso: lista di (chiave, tipo, giorno).
    La chiave serve a non inviarli mai due volte (anche dopo un riavvio).
    """
    today = now.date()
    weekday = today.weekday()  # 0 = lunedi'
    last_day = calendar.monthrange(today.year, today.month)[1]
    schedule = []
    if weekday < 5:
        schedule.append(("morning", time(6, 0)))
        schedule.append(("daily", time(23, 0)))
    if weekday == 5:
        schedule.append(("weekly", time(10, 0)))
    if today.day == last_day:
        schedule.append(("monthly", time(23, 0)))

    due = []
    for kind, at in schedule:
        target = datetime.combine(today, at, tzinfo=now.tzinfo)
        if target <= now < target + LATE_WINDOW:
            due.append((f"{kind}:{today.isoformat()}", kind, today))
    return due
