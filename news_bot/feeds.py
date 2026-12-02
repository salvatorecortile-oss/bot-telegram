"""
Fonti delle notizie.

Sono le stesse fonti RSS che usa World Monitor (worldmonitor.app), prese dal
suo codice open source (src/config/feeds.ts). Il bot le legge direttamente,
senza passare dal sito.

Ogni fonte ha:
- name: nome mostrato nel messaggio
- url: indirizzo del feed RSS
- tier: affidabilità come in World Monitor
        1 = agenzie e fonti ufficiali (Reuters, AP, Fed...)
        2 = grandi testate (BBC, CNN, CNBC...)
        3 = fonti specializzate
        4 = aggregatori
- category: "oro", "macro", "geopolitica" oppure "mondo"

Per aggiungere o togliere una fonte basta modificare la lista FEEDS.
"""
from urllib.parse import quote_plus


def google_news(query):
    """Feed di Google News per una ricerca (come fa World Monitor)."""
    return (
        "https://news.google.com/rss/search?q="
        + quote_plus(query)
        + "&hl=en-US&gl=US&ceid=US:en"
    )


FEEDS = [
    # ---------- ORO E METALLI ----------
    {"name": "Gold & Metals", "tier": 2, "category": "oro",
     "url": google_news('(gold price OR "spot gold" OR "gold futures" OR XAUUSD OR bullion) when:1d')},
    {"name": "Kitco News", "tier": 2, "category": "oro",
     "url": google_news("site:kitco.com (gold OR silver OR metals) when:1d")},
    {"name": "Reuters Gold", "tier": 1, "category": "oro",
     "url": google_news("site:reuters.com gold when:1d")},

    # ---------- PETROLIO E DOLLARO ----------
    {"name": "Reuters Oil", "tier": 1, "category": "petrolio",
     "url": google_news("site:reuters.com (oil OR crude OR OPEC) when:1d")},
    {"name": "Reuters Dollar", "tier": 1, "category": "dollaro",
     "url": google_news("site:reuters.com (dollar OR DXY) when:1d")},

    # ---------- MERCATI (il filtro tiene solo oro, petrolio e dollaro) ----------
    {"name": "Dollar Watch", "tier": 2, "category": "macro",
     "url": google_news('("dollar index" OR DXY OR "US dollar") when:1d')},
    {"name": "Reuters Business", "tier": 1, "category": "macro",
     "url": google_news("site:reuters.com business markets when:1d")},
    {"name": "CNBC", "tier": 2, "category": "macro",
     "url": "https://www.cnbc.com/id/100003114/device/rss/rss.html"},
    {"name": "Financial Times", "tier": 2, "category": "macro",
     "url": "https://www.ft.com/rss/home"},
    {"name": "Oil & Gas", "tier": 2, "category": "macro",
     "url": google_news('(oil price OR OPEC OR "crude oil" OR Brent OR WTI) when:1d')},

    # ---------- GEOPOLITICA ----------
    {"name": "Reuters World", "tier": 1, "category": "geopolitica",
     "url": google_news("site:reuters.com world when:1d")},
    {"name": "AP News", "tier": 1, "category": "geopolitica",
     "url": google_news("site:apnews.com when:1d")},


    # ---------- MONDO ----------
    {"name": "BBC World", "tier": 2, "category": "mondo",
     "url": "https://feeds.bbci.co.uk/news/world/rss.xml"},
]

# Etichette dei messaggi: l'argomento lo decide classifier.topic().
from classifier import TOPIC_LABELS as CATEGORY_LABELS  # noqa: E402
