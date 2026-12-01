"""
Lettura dei feed RSS.
"""
import calendar
import hashlib
import html
import logging
import re
import threading
import time

import feedparser
import requests

import config
from classifier import publisher_tier

log = logging.getLogger("news_bot")

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                  "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36",
}


def clean_text(text):
    """Toglie HTML e spazi in eccesso."""
    text = re.sub(r"<[^>]+>", " ", text or "")
    text = html.unescape(text)
    return re.sub(r"\s+", " ", text).strip()


def _repeats_title(title, summary):
    """True se il riassunto ripete solo il titolo."""
    return not summary or summary.lower().startswith(title.lower()[:60])


def _published(entry):
    for key in ("published_parsed", "updated_parsed"):
        value = entry.get(key)
        if value:
            return float(calendar.timegm(value))
    return time.time()


def parse_feed(content, feed):
    """Trasforma il contenuto di un feed nella lista di notizie."""
    parsed = feedparser.parse(content)
    items = []
    for entry in parsed.entries[:40]:
        title = clean_text(entry.get("title"))
        if not title:
            continue
        source = feed["name"]
        tier = feed["tier"]
        # Google News mette la testata in fondo al titolo: "Titolo - Reuters"
        publisher = (entry.get("source") or {}).get("title")
        if publisher:
            source = publisher
            # L'affidabilità è quella della testata reale, non della ricerca.
            tier = publisher_tier(publisher)
            if title.endswith(" - " + publisher):
                title = title[: -len(" - " + publisher)].strip()
        link = entry.get("link", "")
        summary = clean_text(entry.get("summary"))
        if publisher or _repeats_title(title, summary):
            summary = ""  # su Google News il riassunto è solo il titolo ripetuto
        uid = hashlib.sha1((link or title).encode("utf-8")).hexdigest()
        items.append({
            "uid": uid,
            "title": title,
            "summary": summary[:400],
            "link": link,
            "source": source,
            "tier": tier,
            "category": feed["category"],
            "published": _published(entry),
        })
    return items


# Google News blocca chi fa troppe richieste (errore 429 "Too Many Requests"):
# le sue ricerche si rifanno ogni GOOGLE_NEWS_MINUTES, una alla volta, e una
# ricerca bloccata viene messa in pausa (10 minuti, poi sempre di più fino a 1 ora).
_google_lock = threading.Lock()
_next_allowed = {}   # nome del feed -> quando si può rileggere
_pause = {}          # nome del feed -> pausa attuale dopo un 429 (secondi)


def _is_google_news(feed):
    return "news.google.com" in feed["url"]


def fetch_feed(feed, timeout=20):
    """Scarica un feed. In caso di errore (o di pausa) ritorna una lista vuota."""
    name = feed["name"]
    if time.time() < _next_allowed.get(name, 0):
        return []
    if _is_google_news(feed):
        with _google_lock:            # una richiesta a Google alla volta
            items = _download(feed, timeout)
            time.sleep(1)
        return items
    return _download(feed, timeout)


def _download(feed, timeout):
    name = feed["name"]
    try:
        response = requests.get(feed["url"], headers=HEADERS, timeout=timeout)
        if response.status_code == 429:
            pause = min(_pause.get(name, 300) * 2, 3600)          # 10 min, 20, 40, 60
            retry_after = response.headers.get("Retry-After", "")
            if retry_after.isdigit():
                pause = max(pause, int(retry_after))
            _pause[name] = pause
            _next_allowed[name] = time.time() + pause
            log.warning("Feed %s: troppe richieste, lo riprovo tra %d minuti.", name, pause // 60)
            return []
        response.raise_for_status()
        _pause.pop(name, None)
        if _is_google_news(feed):
            _next_allowed[name] = time.time() + config.GOOGLE_NEWS_MINUTES * 60
        return parse_feed(response.content, feed)
    except Exception as exc:
        log.warning("Feed %s non disponibile: %s", name, exc)
        return []
