"""
Il "cervello" del bot: raccoglie le notizie, raggruppa quelle uguali,
calcola l'importanza e decide cosa inviare.

Non contiene codice Telegram, così si può provare da solo (vedi prova_filtro.py).
"""
import logging
import time
from concurrent.futures import ThreadPoolExecutor

import classifier
import config
from feeds import FEEDS
from fetcher import fetch_feed

log = logging.getLogger("news_bot")


def fetch_all(feeds=FEEDS):
    """Scarica tutte le fonti in parallelo."""
    with ThreadPoolExecutor(max_workers=4) as pool:
        results = pool.map(fetch_feed, feeds)
    items = []
    for feed_items in results:
        items.extend(feed_items)
    return items


class NewsEngine:
    def __init__(self, storage):
        self.storage = storage

    def ingest(self, items, now=None):
        """
        Salva le notizie nuove e le aggancia alla "storia" giusta
        (stessa notizia da fonti diverse = stessa storia).
        Ritorna gli id delle storie toccate.
        """
        now = now or time.time()
        recent = [
            (row["story_id"], classifier.keywords(row["title"]))
            for row in self.storage.recent_items(now - 24 * 3600)
        ]
        touched = set()
        for item in items:
            if self.storage.has_item(item["uid"]):
                continue
            # Notizie troppo vecchie: le ignoriamo del tutto.
            if item["published"] < now - config.RECAP_WINDOW_HOURS * 3600:
                continue
            words = classifier.keywords(item["title"])
            story_id = next(
                (sid for sid, other in recent if classifier.same_story(words, other)),
                None,
            )
            if story_id is None:
                story_id = self.storage.new_story(now)
            score = classifier.base_score(item["title"], item["tier"])
            self.storage.add_item(item, story_id, score, now)
            recent.append((story_id, words))
            touched.add(story_id)
        return touched

    def story_info(self, story_id):
        """Riassume una storia: notizia migliore, numero di fonti, punteggio."""
        rows = self.storage.story_items(story_id)
        if not rows:
            return None
        best = rows[0]
        sources = {r["source"].lower() for r in rows}
        score = best["base_score"] + classifier.confirm_bonus(len(sources))
        # Solo notizie su oro, petrolio, dollaro, Fed/dati USA, Trump (economia)
        # e Borse. Tutto il resto, geopolitica compresa, viene scartato.
        category = classifier.topic(best["title"])
        if category is None:
            score = min(score, classifier.NOT_RELEVANT_CAP)
        # Serve almeno una testata affidabile (siti minori da soli non bastano).
        if min(r["tier"] for r in rows) > config.MAX_SOURCE_TIER:
            score = min(score, classifier.NOT_RELEVANT_CAP)
        return {
            "story_id": story_id,
            "title": best["title"],
            "summary": best["summary"],
            "link": best["link"],
            "source": best["source"],
            "category": category,
            "level": classifier.effective_level(best["title"]),
            "num_sources": len(sources),
            "score": score,
            "published": min(r["published"] for r in rows),
        }

    def instant_candidates(self, story_ids, now=None):
        """Storie da inviare subito, dalla più importante."""
        now = now or time.time()
        already_sent = [classifier.keywords(t)
                        for t in self.storage.sent_titles_since(now - 24 * 3600)]
        out = []
        for sid in story_ids:
            story = self.storage.story(sid)
            if story is None or story["sent_at"] is not None:
                continue
            info = self.story_info(sid)
            if info is None or info["score"] < config.INSTANT_THRESHOLD:
                continue
            if info["published"] < now - config.MAX_INSTANT_AGE_HOURS * 3600:
                continue
            # Mai due ULTIM'ORA sullo stesso fatto nelle ultime 24 ore.
            words = set()
            for row in self.storage.story_items(sid):
                words |= classifier.keywords(row["title"])
            if any(classifier.similar_story(words, other) for other in already_sent):
                continue
            out.append(info)
        out = [i for i in out if not self._topic_paused(i, now)]
        out.sort(key=lambda i: i["score"], reverse=True)
        return out

    def _topic_paused(self, info, now):
        """
        Pausa per argomento: dopo un'ULTIM'ORA sull'oro, per TOPIC_PAUSE_MINUTES
        non ne parte un'altra sull'oro, salvo notizie enormi (livello critical).
        """
        if config.TOPIC_PAUSE_MINUTES <= 0 or info["level"] == "critical":
            return False
        since = now - config.TOPIC_PAUSE_MINUTES * 60
        for sid in self.storage.sent_story_ids_since(since):
            sent = self.story_info(sid)
            if sent and sent["category"] == info["category"]:
                return True
        return False
