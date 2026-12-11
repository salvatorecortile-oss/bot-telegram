"""
Test senza internet e senza Telegram:  python test_news.py
"""
import tempfile
import time
from datetime import datetime
from pathlib import Path

import classifier
import messages
from fetcher import parse_feed
from news_engine import NewsEngine
from storage import Storage

RSS = """<?xml version="1.0"?><rss version="2.0"><channel><title>t</title>
<item><title>Fed cuts rates by 50 basis points in surprise move - Reuters</title>
<link>https://example.com/1</link><source url="https://reuters.com">Reuters</source>
<pubDate>{now}</pubDate><description>Fed cuts rates by 50 basis points</description></item>
<item><title>Best fitness tips for traders - Blog</title>
<link>https://example.com/2</link><source url="https://blog.com">Blog</source>
<pubDate>{now}</pubDate></item>
</channel></rss>"""


def item(uid, title, source, tier=2, category="geopolitica", age=0):
    return {"uid": uid, "title": title, "summary": "", "link": "https://x/" + uid,
            "source": source, "tier": tier, "category": category,
            "published": time.time() - age}


def test_classifier():
    assert classifier.classify("Fed cuts rates by 25 basis points") == "critical"
    assert classifier.classify("US CPI rises more than expected in September") == "high"
    assert classifier.classify("Gold hits record high above $4,000") == "critical"
    assert classifier.classify("Actor wins award at film festival") == "info"
    assert classifier.classify("Company warns of weaker sales") == "info"   # "war" non in "warns"
    assert classifier.classify("Gold price prediction for next week") == "info"


def test_topics():
    """Dicembre 2026: SOLO oro (XAU), petrolio e dollaro (DXY)."""
    t = classifier.topic
    assert t("Gold jumps 2% as Fed signals cuts") == "oro"
    assert t("Gold miners rally as bullion hits record") == "oro"
    assert t("WTI jumps 5% as US crude inventories plunge") == "petrolio"
    assert t("Oil jumps 5% as US imposes new sanctions on Iran oil") == "petrolio"
    # 7 dicembre: solo notizie americane
    assert t("China's central bank adds gold to reserves in November as prices tumble") is None
    assert t("Russia says OPEC+ will keep current oil output quotas through 2027") is None
    assert t("Oil surges 6% after attack on Saudi refinery") is None
    assert t("Houthis attack oil tankers in the Red Sea") is None
    assert t("Dollar slides as yen jumps after BOJ hike") is None
    assert t("Gold slips as ECB holds rates") is None
    assert t("Rupee's anti-AI trade tailwind offers cushion against dollar's biggest rally this year") is None
    assert t("A 67-year-old woman moved $100,000 from her IRA into gold the day it hit an all-time high") is None
    # ...ma un record dell'oro passa anche se nel titolo c'è un altro paese
    assert t("Gold hits record high above $4,500 as Iran tensions escalate") == "oro"
    assert t("Dollar index hits 3-month high after strong jobs data") == "dollaro"
    assert t("Fed cuts rates by 50bp; dollar slides, gold jumps") == "oro"
    # 2 dicembre: notizie arrivate nel canale che NON dovevano partire
    assert t("Commodity stocks lift FTSE 100 to record high") is None
    assert t("Bitcoin slides below $80,000 as dollar strengthens") is None
    assert t("Canada takes Trump's new tariff threat seriously, negotiator says") is None
    # Altri esclusi
    assert t("Fed holds rates steady, Powell signals cuts") is None, "Fed senza oro/dollaro: no"
    assert t("Wall Street plunges as tech stocks tumble") is None
    assert t("Lebanon arrests Syrian general") is None
    assert t("Iran launches missiles at US base in Iraq") is None
    assert t("Australian dollar falls after RBA decision") is None
    assert t("Gold miners rally on strong earnings") is None
    assert t("Dollar Tree shares fall") is None
    assert t("Gold Coast tourism booms") is None


def test_real_headlines():
    import config

    def score(title, tier, sources):
        return classifier.base_score(title, tier) + classifier.confirm_bonus(sources)

    instant = [
        ("Gold hits record high above $4,500 as Iran tensions escalate", 2, 1),
        ("Gold jumps 2% as dollar slides", 1, 1),
        ("Gold jumps 2% as dollar slides", 2, 2),
        ("Fed cuts rates by 50bp; dollar slides, gold jumps", 1, 1),
        ("WTI jumps 5% as US crude inventories plunge", 1, 1),
        ("Oil jumps 5% as US imposes new sanctions on Iran oil", 1, 1),
        ("Dollar index hits 3-month high after strong jobs data", 1, 1),
        ("DXY slides 1% after soft CPI", 1, 1),
        ("DXY slides 1% after soft CPI", 3, 3),
    ]
    for title, tier, sources in instant:
        assert score(title, tier, sources) >= config.INSTANT_THRESHOLD, title
    not_instant = [
        ("Gold steady ahead of Fed minutes", 2, 3),               # oro senza movimento
        ("Gold price prediction for next week", 3, 2),
        ("Dollar edges higher in quiet trade", 2, 2),             # dollaro senza movimento vero
        ("Gold jumps 2% as dollar slides", 3, 1),                # fonte minore da sola
    ]
    for title, tier, sources in not_instant:
        assert score(title, tier, sources) < config.INSTANT_THRESHOLD, title


def test_december_3_examples():
    """3 dicembre 2026: notizie arrivate nel canale (screenshot)."""
    import config

    def score(title, source, sources=1):
        return (classifier.base_score(title, classifier.publisher_tier(source))
                + classifier.confirm_bonus(sources))

    # Da NON mandare
    bad = [
        ("Citi expects Laopu Gold to widen discounts in December; gross margin may fall to 38%, "
         "stock still a Buy", "BigGo Finance"),
        ("Gold has crashed 31%: what 50 years of history tell investors about buying now or waiting",
         "TradingView"),
        ("Exclusive: Indian lenders seek RBI relief as gold price crash strains borrowers", "Reuters"),
        ("Gold resists 5% US Treasury yields as soft ADP data lifts gold price", "FXStreet"),
        ("Gold dips after rally as focus shifts to US jobs report", "Reuters"),
        ("Oil rises 1% as traders weigh supply", "Reuters"),
        # 7 dicembre: notizie di altri paesi
        ("China's central bank (PBOC) adds gold to reserves in November as prices tumble", "Bloomberg.com"),
        ("Russia says OPEC+ will keep current oil output quotas through 2027", "Reuters"),
        ("Oil extends two-day rally on intensifying clashes in Strait of Hormuz", "Bloomberg.com"),
        # 3 dicembre: articolo "di colore" con Hormuz nel titolo
        ("From Hormuz to Huang: the most mispronounced words of a difficult year", "Reuters"),
        # 11 dicembre: storia personale e valuta indiana
        ("A 67-year-old woman moved $100,000 from her IRA into gold the same day it hit an all-time "
         "high. Now it's worth $71,125 and selling would lock in the loss", "Yahoo Finance"),
        ("Rupee's anti-AI trade tailwind offers cushion against dollar's biggest rally this year",
         "Bloomberg"),
    ]
    for title, source in bad:
        assert score(title, source) < config.INSTANT_THRESHOLD, title
    # Da mandare
    good = [
        ("Gold gains $54, silver jumps over 3% despite rising yields, hawkish Fed expectations "
         "- Kitco PM report", "Kitco"),
        ("Gold hits record high above $4,500", "Kitco"),
    ]
    for title, source in good:
        assert score(title, source) >= config.INSTANT_THRESHOLD, title
    # "5%" dei rendimenti non è un movimento dell'oro; "31%" in 50 anni non è un movimento di giornata
    assert classifier.market_move_level("gold resists 5% treasury yields", "oro") is None
    assert classifier.market_move_level("gold has crashed 31% over 50 years", "oro") is None
    assert classifier.market_move_level("gold gains $54 in a day", "oro") == "high"


def test_source_and_pause():
    import config
    assert config.TOPIC_PAUSE_MINUTES == 0, "di base nessuna pausa"
    config.TOPIC_PAUSE_MINUTES = 120          # prova della pausa, se attivata dal .env
    with tempfile.TemporaryDirectory() as tmp:
        storage = Storage(Path(tmp) / "t.db")
        engine = NewsEngine(storage)
        # Sito minore da solo: no, anche se il movimento è enorme
        t1 = engine.ingest([item("a", "Brent crude soars 12% after attack on South Pars gas field",
                                 "EnergyNow.com", tier=4)])
        assert engine.instant_candidates(t1) == []
        # Pausa per argomento: dopo un'ULTIM'ORA sull'oro, un'altra normale sull'oro aspetta...
        t2 = engine.ingest([item("b", "Gold jumps 2% as dollar slides on Fed bets", "Reuters", tier=1)])
        first = engine.instant_candidates(t2)
        assert len(first) == 1
        storage.mark_sent(first[0]["story_id"], time.time())
        t3 = engine.ingest([item("c", "Bullion extends gains, up 1.8% on weaker yields", "Bloomberg", tier=1)])
        assert engine.instant_candidates(t3) == [], "pausa di 2 ore sull'oro"
        # ...ma una notizia enorme passa lo stesso
        t4 = engine.ingest([item("d", "Gold hits record high above $4,800", "Kitco", tier=1)])
        assert len(engine.instant_candidates(t4)) == 1
        # Il dollaro non è in pausa
        t5 = engine.ingest([item("e", "Dollar index hits 3-month high after strong jobs data", "Reuters", tier=1)])
        assert len(engine.instant_candidates(t5)) == 1
        storage.db.close()
    config.TOPIC_PAUSE_MINUTES = 0


def test_parse_feed():
    now = time.strftime("%a, %d %b %Y %H:%M:%S GMT", time.gmtime())
    items = parse_feed(RSS.format(now=now).encode(), {"name": "GN", "tier": 1, "category": "macro"})
    assert len(items) == 2
    assert items[0]["title"] == "Fed cuts rates by 50 basis points in surprise move"
    assert items[0]["source"] == "Reuters"
    assert items[0]["summary"] == ""


def test_engine():
    with tempfile.TemporaryDirectory() as tmp:
        storage = Storage(Path(tmp) / "t.db")
        engine = NewsEngine(storage)

        # Oro da fonte minore: da sola non basta...
        t1 = engine.ingest([item("a", "Gold jumps 2% as dollar slides on Fed bets", "FXStreet", tier=3)])
        assert engine.instant_candidates(t1) == []
        # ...ma se la riporta Reuters, parte.
        t2 = engine.ingest([item("b", "Gold jumps 2% as dollar slides on Fed rate bets", "Reuters", tier=1)])
        assert t1 == t2, "stessa storia"
        cands = engine.instant_candidates(t2)
        assert len(cands) == 1 and cands[0]["category"] == "oro"
        storage.mark_sent(cands[0]["story_id"], time.time())
        assert engine.instant_candidates(t2) == [], "non deve essere inviata due volte"

        # Geopolitica senza petrolio/oro: mai, anche se grave e confermata
        t3 = engine.ingest([
            item("c", "Iran launches missiles at US base in Iraq", "Reuters", tier=1),
            item("d", "Iran fires missiles at US base in Iraq", "AP News", tier=1),
        ])
        assert engine.instant_candidates(t3) == []
        # Notizie vecchie: no
        t4 = engine.ingest([item("e", "WTI jumps 6% after explosion at Texas refinery", "Reuters", tier=1,
                                 age=5 * 3600)])
        assert engine.instant_candidates(t4) == [], "troppo vecchia per l'invio immediato"
        storage.db.close()


def test_no_duplicate_alerts():
    """Mai due ULTIM'ORA sullo stesso fatto, anche se i titoli sono diversi."""
    with tempfile.TemporaryDirectory() as tmp:
        storage = Storage(Path(tmp) / "t.db")
        engine = NewsEngine(storage)
        t1 = engine.ingest([item("a", "WTI jumps 6% after explosion at Texas refinery", "Reuters", tier=1)])
        first = engine.instant_candidates(t1)
        assert len(first) == 1
        storage.mark_sent(first[0]["story_id"], time.time())
        t2 = engine.ingest([
            item("b", "Texas refinery explosion sends US oil prices soaring 6%", "CNBC", tier=2),
            item("c", "US crude jumps 6% as blast hits Texas refinery", "Bloomberg", tier=1),
        ])
        assert engine.instant_candidates(t2) == [], "doppione di una ULTIM'ORA già inviata"
        storage.db.close()


def test_translator():
    import translator

    class FakeDeepL:
        def translate_text(self, text, target_lang):
            assert target_lang == "IT"
            return type("R", (), {"text": "La Fed taglia i tassi"})()

    translator._deepl = FakeDeepL()
    translator._cache.clear()
    assert translator.to_italian("Fed cuts rates") == "La Fed taglia i tassi"
    assert translator.to_italian("") == ""


def test_calendar():
    import calendario
    raw = [  # stesso formato del calendario ForexFactory
        {"title": "Bank Holiday", "country": "USD", "date": "2026-10-12T00:00:00-04:00",
         "impact": "Holiday", "forecast": "", "previous": ""},
        {"title": "CPI m/m", "country": "USD", "date": "2026-10-15T08:30:00-04:00",
         "impact": "High", "forecast": "0.3%", "previous": "0.4%"},
        {"title": "Unemployment Claims", "country": "USD", "date": "2026-10-16T08:30:00-04:00",
         "impact": "Medium", "forecast": "225K", "previous": "219K"},
        {"title": "FOMC Member Waller Speaks", "country": "USD", "date": "2026-10-16T13:00:00-04:00",
         "impact": "Medium", "forecast": "", "previous": ""},
        {"title": "German ZEW Economic Sentiment", "country": "EUR", "date": "2026-10-14T05:00:00-04:00",
         "impact": "High", "forecast": "", "previous": ""},
        {"title": "Retail Sales m/m", "country": "USD", "date": "2026-10-16T08:30:00-04:00",
         "impact": "Low", "forecast": "", "previous": ""},
    ]
    events = calendario.usd_events(raw)
    assert [e["title"] for e in events] == [
        "Bank Holiday", "CPI m/m", "Unemployment Claims", "FOMC Member Waller Speaks"]
    assert events[1]["when"].strftime("%H:%M") == "14:30", "orario italiano (08:30 New York = 14:30 Roma)"
    text = calendario.format_calendar(events, events[0]["when"])
    assert "Giovedì 15 ore 14:30</b> · CPI (inflazione USA) mensile" in text
    assert "Previsione 0,3% · Precedente 0,4%" in text
    assert "oro sotto pressione" in text
    assert "Festività: banche USA chiuse" in text
    assert "Discorso di Waller (membro Fed)" in text
    assert "ZEW" not in text and "Vendite al dettaglio" not in text
    assert "12 – 16 ottobre 2026" in text, "sempre da lunedì a venerdì della settimana corrente"
    assert "Previsione 225K · Precedente 219K" in text, "numeri anche per i dati arancioni"
    # Anche se i dati sono solo giovedì e venerdì, il titolo mostra tutta la settimana
    late = [e for e in events if e["when"].day >= 16]
    assert "12 – 16 ottobre 2026" in calendario.format_calendar(late, events[0]["when"])


def test_daily_analysis():
    import analisi
    import calendario
    raw = [  # formato ForexFactory: venerdì con NFP (orari di New York)
        {"title": "Non-Farm Employment Change", "country": "USD", "date": "2026-12-04T08:30:00-05:00",
         "impact": "High", "forecast": "180K", "previous": "150K"},
        {"title": "Unemployment Rate", "country": "USD", "date": "2026-12-04T08:30:00-05:00",
         "impact": "High", "forecast": "4.2%", "previous": "4.2%"},
        {"title": "Average Hourly Earnings m/m", "country": "USD", "date": "2026-12-04T08:30:00-05:00",
         "impact": "High", "forecast": "0.3%", "previous": "0.4%"},
        {"title": "Revised UoM Consumer Sentiment", "country": "USD", "date": "2026-12-04T10:00:00-05:00",
         "impact": "Medium", "forecast": "55.0", "previous": "55.1"},
        {"title": "German Factory Orders m/m", "country": "EUR", "date": "2026-12-04T02:00:00-05:00",
         "impact": "High", "forecast": "", "previous": ""},
    ]
    friday = datetime(2026, 12, 4, 12, 0, tzinfo=calendario.TZ)
    events = analisi.todays_red_events(raw, friday)
    assert [e["title"] for e in events] == [
        "Non-Farm Employment Change", "Unemployment Rate", "Average Hourly Earnings m/m"]
    text = analisi.format_analysis(events, friday, {"long": 62, "short": 38,
                                                    "avg_long": 4120.5, "avg_short": 4190.2})
    assert "Ore 14:30</b> · NFP" in text
    assert "Più posti di lavoro rispetto al dato precedente (180K contro 150K)" in text
    assert "disoccupazione stabile" in text and "salari in rallentamento" in text
    assert "NFP sopra 180K, disoccupazione sotto 4,2%, salari sopra 0,3%" in text, "disoccupazione al contrario"
    assert "possibile pressione ribassista sull'oro" in text
    assert "62% long · 38% short" in text
    assert "Prezzo medio di entrata: long 4.120 · short 4.190" in text or \
        "Prezzo medio di entrata: long 4.121 · short 4.190" in text
    assert "non costituisce consulenza finanziaria" in text
    assert "hawkish" not in text.lower() and "dovish" not in text.lower()
    # Senza sentiment la riga non c'è; nei giorni senza news rosse niente analisi
    assert "Sentiment" not in analisi.format_analysis(events, friday, None)
    assert analisi.todays_red_events(raw, datetime(2026, 12, 3, 12, 0, tzinfo=calendario.TZ)) == []
    # Giorno della Fed: tassi e conferenza in un unico blocco
    fed_raw = [
        {"title": "Federal Funds Rate", "country": "USD", "date": "2026-12-16T14:00:00-05:00",
         "impact": "High", "forecast": "4.25%", "previous": "4.50%"},
        {"title": "FOMC Press Conference", "country": "USD", "date": "2026-12-16T14:30:00-05:00",
         "impact": "High", "forecast": "", "previous": ""},
    ]
    wed = datetime(2026, 12, 16, 12, 0, tzinfo=calendario.TZ)
    fed_text = analisi.format_analysis(analisi.todays_red_events(fed_raw, wed), wed)
    assert "Taglio dei tassi atteso (da 4,50% a 4,25%)" in fed_text
    assert "Tassi sopra 4,25% o Fed più restrittiva delle attese" in fed_text
    assert "Dati più forti" not in fed_text
    assert "20:00 e 20:30" in fed_text


def test_messages():
    text = messages.format_morning(datetime(2026, 10, 6, 6, 0))
    assert "Buongiorno a tutti" in text and "Martedì 6 ottobre 2026" in text
    assert text.strip().endswith("Buon trading 📈")
    assert "<a href" not in text, "niente più elenco di notizie nel buongiorno"
    alert = messages.format_alert("critical", "oro", "L'oro <vola>", "", "Reuters", 2, "https://r")
    assert "ULTIM'ORA" in alert and "🥇 Oro" in alert and "confermata da 2 fonti" in alert
    assert "&lt;vola&gt;" in alert
    parts = messages.split_message("riga\n" * 3000)
    assert all(len(p) <= 4000 for p in parts)


if __name__ == "__main__":
    for test in (test_classifier, test_topics, test_real_headlines, test_december_3_examples,
                 test_source_and_pause, test_parse_feed, test_engine,
                 test_no_duplicate_alerts, test_translator, test_calendar, test_daily_analysis, test_messages):
        test()
        print("OK", test.__name__)
