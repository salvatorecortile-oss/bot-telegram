"""
Prova il filtro SENZA pubblicare nulla su Telegram.

    python prova_filtro.py            -> mostra le notizie con il loro punteggio
    python prova_filtro.py --traduci  -> in più traduce in italiano quelle che
                                         verrebbero pubblicate (prova di DeepL)

Legenda:
- [SUBITO]   = verrebbe inviata subito nel canale
- [quasi]    = argomento giusto ma non abbastanza importante
- [scarta]   = scartata
- [scarta]   = argomento che non interessa (geopolitica generale, politica, cronaca...)
Utile per regolare INSTANT_THRESHOLD nel file .env.
"""
import sys
import tempfile
from pathlib import Path

import config
from news_engine import NewsEngine, fetch_all
from storage import Storage

translate = "--traduci" in sys.argv
if translate:
    from translator import to_italian

with tempfile.TemporaryDirectory() as tmp:
    storage = Storage(Path(tmp) / "prova.db")
    engine = NewsEngine(storage)
    items = fetch_all()
    print(f"Notizie lette: {len(items)}\n")
    engine.ingest(items)
    infos = [engine.story_info(s["id"]) for s in storage.stories_since(0)]
    infos = [i for i in infos if i and i["score"] >= 30]
    infos.sort(key=lambda i: i["score"], reverse=True)
    for i in infos[:60]:
        if i["score"] >= config.INSTANT_THRESHOLD:
            tag = "[SUBITO] "
        elif i["category"]:
            tag = "[quasi]  "
        else:
            tag = "[scarta] "
        print(f"{tag} {i['score']:>3}  {i['level']:<8} {str(i['category']):<9} "
              f"{i['num_sources']} fonti  {i['title'][:90]}  ({i['source']})")
        if translate and i["score"] >= config.INSTANT_THRESHOLD:
            print(f"            IT: {to_italian(i['title'])}")
    storage.db.close()
