"""
Analisi del giorno su XAU/USD, pubblicata alle 12:00 nei giorni con news rosse USD.

Gratis, senza AI: prende dal calendario ForexFactory le news ad alto impatto USD
di oggi (orario, previsione, precedente) e costruisce il messaggio con frasi già
scritte per ogni tipo di dato:
- cosa si aspetta il mercato (confronto previsione / dato precedente)
- scenari su XAU (dati più forti / più deboli / in linea)
- avviso sulla volatilità, sentiment Myfxbook, disclaimer.

Per cambiare i testi: le costanti TESTO_... e i dizionari qui sotto.
"""
import re
from datetime import datetime
from html import escape as _html_escape

import calendario
import config
import myfxbook
from messages import format_date

# =====================================================================
#  TESTI — modifica qui titolo, sezioni e disclaimer.
# =====================================================================
TESTO_TITOLO = "📊 <b>ANALISI DEL GIORNO · XAU/USD</b>"
TESTO_ASPETTATIVE = "📌 <b>Cosa si aspetta il mercato</b>"
TESTO_SCENARI = "🔀 <b>SCENARI SU XAU</b>"
TESTO_VOLATILITA = ("⚠️ <b>Attenzione alla volatilità</b>\n"
                    "Nei minuti prima e dopo le {orari} sono possibili spike, spread più larghi\n"
                    "e slippage. Valuta bene size e stop.")
TESTO_DISCLAIMER = ("ℹ️ <i>Questa analisi ha solo scopo informativo e non costituisce consulenza "
                    "finanziaria né sollecitazione all'investimento. Il trading comporta rischi "
                    "elevati: ogni decisione è a tua responsabilità.</i>")
# =====================================================================

# Tipi di dato. "normale": dato più alto = dollaro più forte = oro sotto pressione.
# "inverso": dato più alto = dollaro più debole (disoccupazione, sussidi).
# "tassi": decisione Fed sui tassi. "fed": discorsi, comunicati, verbali (senza numeri).
_TIPI = [
    (r"unemployment rate", "inverso", "disoccupazione", "disoccupazione"),
    (r"unemployment claims|jobless claims", "inverso", "sussidi", "richieste di sussidi"),
    (r"federal funds rate", "tassi", "tassi Fed", "tassi"),
    (r"fomc|fed chair|powell|speaks|testifies|minutes|press conference|economic projections",
     "fed", "Fed", "Fed"),
    (r"average hourly earnings|employment cost", "normale", "salari", "salari"),
    (r"non-farm|adp|jolts", "normale", "lavoro", "posti di lavoro"),
    (r"cpi|pce|ppi|price index|inflation", "normale", "inflazione", "inflazione"),
    (r"gdp", "normale", "crescita", "PIL"),
    (r"retail sales", "normale", "consumi", "vendite al dettaglio"),
    (r"pmi|ism|manufacturing|services|durable|production|confidence|sentiment|housing|home sales",
     "normale", "crescita", "attività economica"),
]

# Nome breve per le condizioni degli scenari ("NFP sopra 180K").
_NOMI_BREVI = {
    "Non-Farm Employment Change": "NFP",
    "ADP Non-Farm Employment Change": "ADP",
    "Unemployment Rate": "disoccupazione",
    "Unemployment Claims": "sussidi",
    "Average Hourly Earnings m/m": "salari",
    "CPI m/m": "CPI", "CPI y/y": "CPI annuale",
    "Core CPI m/m": "CPI core", "Core CPI y/y": "CPI core annuale",
    "Core PCE Price Index m/m": "PCE core", "PCE Price Index m/m": "PCE",
    "PPI m/m": "PPI", "Core PPI m/m": "PPI core",
    "Advance GDP q/q": "PIL", "Prelim GDP q/q": "PIL", "Final GDP q/q": "PIL",
    "Retail Sales m/m": "vendite", "Core Retail Sales m/m": "vendite core",
    "ISM Manufacturing PMI": "ISM manifatturiero", "ISM Services PMI": "ISM servizi",
    "JOLTS Job Openings": "JOLTS", "Federal Funds Rate": "tassi",
}


def escape(text):
    return _html_escape(text, quote=False)


def _tipo(title):
    lower = title.lower()
    for pattern, tipo, famiglia, parola in _TIPI:
        if re.search(pattern, lower):
            return tipo, famiglia, parola
    return "normale", "dato", "dato"


def _valore(text):
    """'180K' -> 180000, '4.2%' -> 4.2, '-0.1%' -> -0.1. None se non è un numero."""
    m = re.match(r"^\s*([<>]?)(-?\d+(?:\.\d+)?)\s*([KMBT%]?)", text or "")
    if not m:
        return None
    number = float(m.group(2))
    mult = {"K": 1e3, "M": 1e6, "B": 1e9, "T": 1e12}.get(m.group(3), 1)
    return number * mult


def _breve(e):
    return _NOMI_BREVI.get(e["title"], calendario.italian_name(e["title"]))


def _aspettativa(e):
    """Una frase su cosa si aspetta il mercato, confrontando previsione e precedente."""
    tipo, famiglia, parola = _tipo(e["title"])
    if tipo == "fed":
        return None
    prev, fc = _valore(e["previous"]), _valore(e["forecast"])
    if prev is None or fc is None:
        return None
    nf, np_ = calendario._number(e["forecast"]), calendario._number(e["previous"])
    if tipo == "tassi":
        if fc < prev:
            return f"taglio dei tassi atteso (da {np_} a {nf})"
        if fc > prev:
            return f"rialzo dei tassi atteso (da {np_} a {nf})"
        return f"tassi attesi invariati al {nf}"
    if fc == prev:
        return f"{parola} stabile ({nf}, come il dato precedente)"
    su = fc > prev
    frasi = {
        "lavoro": ("più posti di lavoro", "meno posti di lavoro"),
        "inflazione": ("inflazione in aumento", "inflazione in calo"),
        "salari": ("salari in accelerazione", "salari in rallentamento"),
        "disoccupazione": ("disoccupazione in aumento", "disoccupazione in calo"),
        "sussidi": ("più richieste di sussidi", "meno richieste di sussidi"),
        "crescita": (f"{parola} in miglioramento", f"{parola} in rallentamento"),
        "consumi": ("vendite in aumento", "vendite in calo"),
    }
    alto, basso = frasi.get(famiglia, (f"{parola} in aumento", f"{parola} in calo"))
    return f"{alto if su else basso} rispetto al dato precedente ({nf} contro {np_})"


def _condizioni(dati, forte):
    """Es. ['NFP sopra 180K', 'disoccupazione sotto 4,2%'] per lo scenario 'dati forti'."""
    out = []
    for e in dati:
        if not e["forecast"]:
            continue
        tipo, _, _ = _tipo(e["title"])
        sopra = forte if tipo in ("normale", "tassi") else not forte
        out.append(f"{_breve(e)} {'sopra' if sopra else 'sotto'} {calendario._number(e['forecast'])}")
    return out[:3]


def _prezzo(value):
    """4120.5 -> '4.121' (formato italiano, senza decimali)."""
    return f"{value:,.0f}".replace(",", ".")


def format_analysis(events, now, sentiment=None):
    """Messaggio dell'analisi (HTML). events = news rosse USD di oggi, già in orario italiano."""
    lines = [TESTO_TITOLO, format_date(now), ""]
    for e in events:
        lines.append(f"🔴 <b>Ore {e['when']:%H:%M}</b> · {escape(calendario.italian_name(e['title']))}")
        numbers = calendario._numbers(e)
        if numbers:
            lines.append(f"   {numbers}")

    aspettative = [a for a in (_aspettativa(e) for e in events) if a]
    if aspettative:
        lines += ["", TESTO_ASPETTATIVE]
        frase = "; ".join(aspettative)
        lines.append(escape(frase[0].upper() + frase[1:] + "."))

    dati = [e for e in events if _tipo(e["title"])[0] in ("normale", "inverso")]
    tassi = [e for e in events if _tipo(e["title"])[0] == "tassi"]
    fed = [e for e in events if _tipo(e["title"])[0] == "fed"]
    lines += ["", TESTO_SCENARI]
    if dati:
        forti = _condizioni(dati, True)
        deboli = _condizioni(dati, False)
        lines.append("⬆️ Dati più forti delle attese"
                     + (f" ({escape(', '.join(forti))})" if forti else "") + ":")
        lines.append("   dollaro più forte, possibile pressione ribassista sull'oro.")
        lines.append("⬇️ Dati più deboli delle attese"
                     + (f" ({escape(', '.join(deboli))})" if deboli else "") + ":")
        lines.append("   dollaro più debole, possibile spinta rialzista sull'oro.")
        lines.append("↔️ Dati in linea: reazione limitata, il mercato guarda ai dettagli.")
    if tassi or fed:
        if dati:
            lines.append("")
        livello = next((calendario._number(e["forecast"]) for e in tassi if e["forecast"]), None)
        if tassi and livello:
            alto = f"Tassi sopra {livello} o Fed più restrittiva delle attese"
            basso = f"Tassi sotto {livello} o Fed più accomodante delle attese"
            linea = f"Tassi al {livello} e nessuna sorpresa: reazione limitata."
        else:
            alto = "Fed più restrittiva delle attese"
            basso = "Fed più accomodante delle attese"
            linea = "Nessuna sorpresa: reazione limitata."
        lines.append(f"⬆️ {escape(alto)}:")
        lines.append("   dollaro più forte, possibile pressione ribassista sull'oro.")
        lines.append(f"⬇️ {escape(basso)}:")
        lines.append("   dollaro più debole, possibile spinta rialzista sull'oro.")
        lines.append(f"↔️ {escape(linea)}")

    orari = sorted({f"{e['when']:%H:%M}" for e in events})
    testo_orari = orari[0] if len(orari) == 1 else ", ".join(orari[:-1]) + " e " + orari[-1]
    lines += ["", TESTO_VOLATILITA.format(orari=testo_orari)]

    if sentiment and sentiment.get("long") is not None and sentiment.get("short") is not None:
        lines += ["", f"👥 <b>Sentiment XAU/USD</b> (Myfxbook): "
                      f"{sentiment['long']:.0f}% long · {sentiment['short']:.0f}% short"]
        prezzi = []
        if sentiment.get("avg_long"):
            prezzi.append(f"long {_prezzo(sentiment['avg_long'])}")
        if sentiment.get("avg_short"):
            prezzi.append(f"short {_prezzo(sentiment['avg_short'])}")
        if prezzi:
            lines.append("   Prezzo medio di entrata: " + " · ".join(prezzi))

    lines += ["", TESTO_DISCLAIMER]
    return "\n".join(lines)


def todays_red_events(raw_events, now):
    """News rosse USD di oggi (orario italiano)."""
    return [e for e in calendario.usd_events(raw_events)
            if e["impact"] == calendario.IMPATTO_ALTO and e["when"].date() == now.date()]


def build_daily_analysis(now=None):
    """Messaggio di oggi, oppure None se oggi non ci sono news rosse USD."""
    now = now or datetime.now(calendario.TZ)
    events = todays_red_events(calendario.fetch_calendar(), now)
    if not events:
        return None
    sentiment = myfxbook.xau_sentiment() if config.MYFXBOOK_EMAIL else None
    return format_analysis(events, now, sentiment)
