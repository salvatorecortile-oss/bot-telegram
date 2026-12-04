"""
Sentiment dei trader su XAU/USD dal "Community Outlook" di Myfxbook (gratis).

Serve un account Myfxbook: email e password vanno SOLO nel file .env
(MYFXBOOK_EMAIL, MYFXBOOK_PASSWORD), mai nel codice.

API usata:
  https://www.myfxbook.com/api/login.json?email=...&password=...   -> session
  https://www.myfxbook.com/api/get-community-outlook.json?session=... -> symbols
Se qualcosa non va (credenziali mancanti, sito irraggiungibile...) ritorna None
e l'analisi esce lo stesso, solo senza la riga del sentiment.
"""
import logging

import requests

import config

log = logging.getLogger("news_bot")

API = "https://www.myfxbook.com/api"
SYMBOL = "XAUUSD"

_session = None


def _login():
    global _session
    response = requests.get(f"{API}/login.json", timeout=20, params={
        "email": config.MYFXBOOK_EMAIL, "password": config.MYFXBOOK_PASSWORD,
    })
    data = response.json()
    if data.get("error"):
        log.warning("Myfxbook: login non riuscito (%s).", data.get("message", ""))
        _session = None
    else:
        _session = data.get("session")
    return _session


def _outlook():
    response = requests.get(f"{API}/get-community-outlook.json", timeout=20,
                            params={"session": _session})
    return response.json()


def _number(value):
    try:
        return float(value)
    except (TypeError, ValueError):
        return None


def xau_sentiment():
    """
    Ritorna un dict con long/short (percentuali) e, se disponibili, prezzo medio
    di entrata e numero di posizioni. None se non disponibile.
    """
    if not config.MYFXBOOK_EMAIL or not config.MYFXBOOK_PASSWORD:
        return None
    try:
        if not _session and not _login():
            return None
        data = _outlook()
        if data.get("error"):                 # sessione scaduta: nuovo login
            if not _login():
                return None
            data = _outlook()
        for symbol in data.get("symbols", []):
            if str(symbol.get("name", "")).upper().replace("/", "") == SYMBOL:
                return {
                    "long": _number(symbol.get("longPercentage")),
                    "short": _number(symbol.get("shortPercentage")),
                    "avg_long": _number(symbol.get("avgLongPrice")),
                    "avg_short": _number(symbol.get("avgShortPrice")),
                    "long_positions": _number(symbol.get("longPositions")),
                    "short_positions": _number(symbol.get("shortPositions")),
                }
        log.warning("Myfxbook: %s non trovato nel Community Outlook.", SYMBOL)
    except Exception as exc:
        log.warning("Myfxbook non disponibile: %s", exc.__class__.__name__)
    return None
