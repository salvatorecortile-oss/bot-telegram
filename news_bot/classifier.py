"""
Filtro di importanza delle notizie.

È la versione Python del classificatore a parole chiave di World Monitor
(shared/threat-keyword-classifier.ts): ogni titolo riceve un livello
critical / high / medium / low / info.

In più ci sono parole chiave per oro e macro (Fed, CPI, payrolls...),
perché sono le notizie che interessano la community.

Il punteggio finale (score) somma:
- il livello della notizia
- l'affidabilità della fonte (tier)
- quante fonti diverse riportano la stessa notizia (conferme)
- un bonus se parla di oro
"""
import re

CRITICAL = [
    # --- da World Monitor ---
    "nuclear strike", "nuclear attack", "nuclear war", "invasion",
    "declaration of war", "declares war", "declared war", "all-out war",
    "full-scale war", "martial law", "coup",
    "chemical attack", "biological attack", "dirty bomb", "mass casualty",
    "massive strikes", "military strikes", "retaliatory strikes",
    "launches strikes", "strikes on iran", "strikes iran", "attack on iran",
    "attacks iran", "attack iran", "bombs iran",
    "iran retaliates", "iran strikes", "iran launches", "iran attacks",
    "pandemic declared", "health emergency", "nato article 5",
    "nuclear meltdown", "major combat operations",
    # --- oro / macro ---
    "emergency rate cut", "emergency rate hike", "emergency meeting",
    "fed cuts rates", "fed cuts interest rates", "fed raises rates",
    "fed raises interest rates", "fed hikes rates", "fed hikes interest rates",
    "gold hits record", "gold record high", "gold hits all-time high",
    "gold all-time high", "record high for gold", "gold tops $",
    "bank run", "bank collapse", "debt default", "stock market crash",
    "flash crash", "powell resigns", "powell fired", "fires powell",
]

HIGH = [
    # --- da World Monitor ---
    "armed conflict", "airstrike", "airstrikes", "air strike",
    "air strikes", "drone strike", "drone strikes", "missile", "missiles",
    "troops deployed", "military escalation", "military operation",
    "ground offensive", "war with iran", "war on iran", "bombing", "bombardment", "shelling", "casualties",
    "killed in", "hostage", "terrorist", "terror attack", "assassination",
    "genocide", "ethnic cleansing", "strike on", "strikes on", "attack on",
    "attacks on", "launched attack", "launches attack", "explosions",
    "retaliatory strike", "retaliatory attack", "preemptive strike",
    "military offensive", "ballistic missile", "cruise missile",
    # --- oro / macro ---
    "powell", "us cpi", "u.s. cpi", "cpi data", "cpi report", "core cpi",
    "consumer price index", "nonfarm payrolls", "jobs report", "core pce",
    "pce inflation", "gold surges", "gold soars", "gold jumps", "gold plunges",
    "gold tumbles", "gold slumps", "gold crashes", "gold rallies",
    "gold sinks", "gold spikes", "opec cut", "government shutdown",
    "debt ceiling", "new tariffs", "tariffs on",
]

# Decisioni di Fed e BCE (le parole possono non essere vicine nel titolo).
HIGH_REGEX = [
    re.compile(r"\b(fed|federal reserve|fomc|ecb|european central bank)\b.*"
               r"\b(cuts?|hikes?|raises?|holds?|keeps?|leaves?|pauses?|decision)\b"),
    # Attacchi a petroliere e navi (muovono subito il petrolio).
    re.compile(r"\b(attacks?|attacked|strikes?|struck|hits?|seizes?|seized|targets?|targeted)\b.*"
               r"\b(tankers?|oil ships?|cargo ships?|vessels?|shipping)\b"),
    re.compile(r"\b(strait of hormuz|hormuz)\b"),
]

MEDIUM = [
    "protest", "protests", "riot", "riots", "unrest", "military exercise",
    "naval exercise", "arms deal", "diplomatic crisis", "ambassador recalled",
    "expel diplomats", "trade war", "tariff", "tariffs", "recession",
    "inflation", "market crash", "flood", "flooding", "wildfire", "volcano",
    "eruption", "outbreak", "epidemic", "oil spill", "pipeline explosion",
    "blackout", "power outage", "internet outage", "treasury yields",
    "dollar index", "gdp", "unemployment", "ecb", "bank of japan",
    "war", "sanctions", "embargo", "fomc", "rate decision", "rate cut",
    "rate cuts", "rate hike", "rate hikes", "lagarde", "cpi", "pce",
    "payrolls", "safe haven", "safe-haven", "gold reserves",
    "central bank gold", "opec+", "cyber attack", "cyberattack",
    # catastrofi naturali: contano poco per oro e dollaro
    "earthquake", "tsunami", "hurricane", "typhoon", "tropical storm",
]

LOW = [
    "election", "vote", "referendum", "summit", "treaty", "agreement",
    "negotiation", "talks", "ceasefire", "peace deal", "climate change",
    "vaccine", "virus", "interest rate", "regulation",
]

# Titoli da scartare sempre (gossip, sport, articoli "consigli"...).
EXCLUSIONS = [
    # da World Monitor
    "protein", "couples", "relationship", "dating", "diet", "fitness",
    "recipe", "cooking", "shopping", "fashion", "celebrity", "movie",
    "tv show", "sports", "game", "concert", "festival", "wedding",
    "vacation", "travel tips", "life hack", "self-care", "wellness",
    "strikes deal", "strikes agreement", "strikes partnership",
    # aggiunte per l'oro: articoli spam di previsioni/consigli
    "price prediction", "price forecast", "stocks to buy", "should you buy",
    "how to", "podcast", "quiz", "horoscope", "football", "soccer",
    "star wars", "war of words", "price war", "culture war", "bidding war",
    # articoli che non sono notizie nuove
    "earnings call", "transcript", "quarterly results", "dies at", "obituary",
    "live updates", "explained", "explainer", "as it happened",
    "in memory", "anniversary", "memorial", "commemorat",
    # articoli "di colore" e di fine anno
    "mispronounc", "year in review", "in pictures", "in photos", "the year in",
    "words of the year", "best of 20", "look back", "looking back",
]

# Live blog (es. "... – Europe live"): non sono notizie singole.
LIVE_BLOG = re.compile(r"\blive$")

# Articoli "in attesa di..." o ipotesi: valgono meno di un fatto avvenuto.
PREVIEW = re.compile(
    r"\b(could|might|ahead of|in focus|braces? for|awaits?|set to|expected to|"
    r"likely to|eyes|looms?|preview)\b"
)
PREVIEW_PENALTY = 20

# Notizie economiche: contano solo se riguardano i grandi mercati che muovono l'oro.
# "L'inflazione in Ghana" o "la banca centrale del Vietnam" restano fuori.
ECONOMIC = re.compile(
    r"\b(inflation|cpi|pce|gdp|rates?|central bank|yields?|bonds?|tariffs?|"
    r"payrolls|jobs|unemployment|recession|monetary|currency)\b"
)
MAJOR_MARKETS = re.compile(
    r"\b(us|u\.s\.|usa|united states|america|american|fed|federal reserve|fomc|"
    r"powell|treasury|treasuries|dollar|dxy|greenback|xau|wall street|trump|white house|ecb|"
    r"lagarde|euro ?zone|china|chinese|beijing|pboc|japan|boj|opec|gold|bullion|"
    r"oil|crude|global|world)\b"
)
MINOR_MARKET_PENALTY = 20

# Le notizie fuori dagli argomenti (vedi topic()) non superano questo punteggio.
NOT_RELEVANT_CAP = 40

# Titoli che iniziano così sono approfondimenti, video o opinioni.
EXCLUDED_STARTS = (
    "how ", "why ", "what ", "who ", "video", "watch", "opinion", "analysis",
    "explainer", "podcast", "column", "editorial", "letters",
)

GOLD_WORDS = re.compile(r"\b(gold|xau|xauusd|bullion|precious metals?)\b")

LEVEL_POINTS = {"critical": 100, "high": 60, "medium": 35, "low": 15, "info": 0}
TIER_POINTS = {1: 20, 2: 5, 3: 0, 4: -10}
CONFIRM_POINTS = 10      # per ogni fonte in più che riporta la stessa notizia
CONFIRM_MAX = 30


def _pattern(keyword):
    # Inizio parola obbligatorio; le parole corte devono essere intere
    # (così "war" non scatta su "award" o "warn").
    escaped = re.escape(keyword)
    if len(keyword) <= 5:
        return re.compile(r"(?<![\w-])" + escaped + r"(?![\w-])")
    return re.compile(r"(?<![\w-])" + escaped)


_LEVELS = [
    ("critical", [_pattern(k) for k in CRITICAL]),
    ("high", [_pattern(k) for k in HIGH]),
    ("medium", [_pattern(k) for k in MEDIUM]),
    ("low", [_pattern(k) for k in LOW]),
]

# Come World Monitor: azione militare + obiettivo strategico => critical.
_ESCALATION_ACTIONS = re.compile(
    r"\b(attack|attacks|attacked|strikes|struck|bomb|bombs|bombed|"
    r"bombing|missile|missiles|retaliates|retaliation|invaded|invades)\b"
)
_ESCALATION_TARGETS = re.compile(
    # Russia/Ucraina non c'è: gli attacchi lì sono quotidiani e non sono "ultim'ora".
    r"\b(iran|tehran|china|beijing|taiwan|north korea|"
    r"pyongyang|nato|us base|us forces|us military)\b"
)


def classify(title):
    """Ritorna il livello della notizia: critical/high/medium/low/info."""
    lower = title.lower()
    if any(ex in lower for ex in EXCLUSIONS):
        return "info"
    stripped = lower.rstrip()
    if stripped.endswith("?") or lower.startswith(EXCLUDED_STARTS) or LIVE_BLOG.search(stripped):
        return "info"
    for level, patterns in _LEVELS:
        if level == "high" and any(r.search(lower) for r in HIGH_REGEX):
            return "high"
        if any(p.search(lower) for p in patterns):
            if (level == "high" and _ESCALATION_ACTIONS.search(lower)
                    and _ESCALATION_TARGETS.search(lower)):
                return "critical"
            return level
    return "info"


# Affidabilità per testata (come i "tier" di World Monitor). Serve per le notizie
# di Google News, dove la testata reale può essere qualsiasi sito.
PUBLISHER_TIERS = {
    "reuters": 1, "associated press": 1, "ap news": 1, "bloomberg": 1,
    "federal reserve": 1, "european central bank": 1, "european commission": 1,
    "afp": 1, "iaea": 1, "who": 1, "world health organization": 1,
    "bbc": 2, "bbc news": 2, "cnn": 2, "cnbc": 2, "financial times": 2,
    "the wall street journal": 2, "wall street journal": 2, "wsj": 2,
    "the new york times": 2, "new york times": 2, "the washington post": 2,
    "the guardian": 2, "al jazeera": 2, "nikkei asia": 2, "the economist": 2,
    "politico": 2, "axios": 2, "marketwatch": 2, "kitco": 1, "kitco news": 1,
    "barron's": 2, "fox business": 2, "abc news": 2, "nbc news": 2, "cbs news": 2,
    "sky news": 2, "euronews": 2, "dw": 2, "france 24": 2, "the telegraph": 2,
    "fxstreet": 3, "investing.com": 3, "investing": 3, "yahoo finance": 4, "seeking alpha": 3,
    "oilprice": 3, "argus": 2, "s&p global": 2, "the wall street journal": 2,
    "fxempire": 3, "newsquawk": 3, "forexlive": 3, "benzinga": 3, "business insider": 3,
}


def publisher_tier(publisher, default=4):
    name = (publisher or "").strip().lower()
    for suffix in (".com", ".co.uk", ".org"):
        if name.endswith(suffix):
            name = name[: -len(suffix)]
    return PUBLISHER_TIERS.get(name, default)


def is_about_gold(title):
    return bool(GOLD_WORDS.search(title.lower()))


def base_score(title, tier):
    """Punteggio di una singola notizia (senza contare le conferme)."""
    lower = title.lower()
    level = effective_level(title)
    score = LEVEL_POINTS[level] + TIER_POINTS.get(tier, -10)
    tp = topic(title)
    if tp:
        score += TOPIC_BONUS[tp]
    if PREVIEW.search(lower):
        score -= PREVIEW_PENALTY
    if ECONOMIC.search(lower) and not MAJOR_MARKETS.search(lower):
        score -= MINOR_MARKET_PENALTY
    return score


def confirm_bonus(num_sources):
    """Bonus per le fonti in più che riportano la stessa notizia."""
    return min(CONFIRM_MAX, max(0, num_sources - 1) * CONFIRM_POINTS)


# ---------- Riconoscere la stessa notizia da fonti diverse ----------

_STOPWORDS = set("""
the a an and or of to in on for with at by from as is are was were be been
its it this that after before over amid into about says said say new more
than will would could may might has have had not but his her their they
what who why how when where us u.s
""".split())


def keywords(title):
    words = re.findall(r"[a-z0-9$%]+", title.lower())
    return {w for w in words if len(w) >= 3 and w not in _STOPWORDS}


def same_story(words_a, words_b):
    """True se due titoli parlano molto probabilmente della stessa notizia."""
    if not words_a or not words_b:
        return False
    common = len(words_a & words_b)
    return (common >= 3
            and common / min(len(words_a), len(words_b)) >= 0.6
            and common / max(len(words_a), len(words_b)) >= 0.4)


def similar_story(words_a, words_b):
    """
    Confronto più largo di same_story, usato prima di mandare un'ULTIM'ORA:
    basta che metà delle parole importanti coincida per considerarla un doppione.
    """
    if not words_a or not words_b:
        return False
    common = len(words_a & words_b)
    return common >= 3 and common / min(len(words_a), len(words_b)) >= 0.5


# =====================================================================
#  ARGOMENTI DELLE ULTIM'ORA (dicembre 2026)
#  Il bot pubblica SOLO notizie su oro (XAU), petrolio e dollaro (DXY).
#  Tutto il resto viene scartato; Fed, Trump o geopolitica passano solo se
#  il titolo parla anche di oro, petrolio o dollaro.
# =====================================================================

_GOLD = re.compile(r"(?<![\w-])(gold|xau|xauusd|xau/usd|bullion|precious metals?)(?![\w-])")
# "oro" che non è il prezzo dell'oro: Gold Coast, medaglie, minatori e azioni aurifere...
_GOLD_FALSE = re.compile(
    r"gold (coast|medal|card|cup|rush|standard bearer)|olympic|golden|"
    r"gold (miners?|mining|mine|stocks?|shares|producers?|explorer)|"
    r"(miners?|mining|mine) .*gold|gold.* (miners?|mining stocks?)"
)
# Parole che indicano sicuramente il prezzo dell'oro (valgono anche se si parla di minatori).
_GOLD_PRICE = re.compile(r"bullion|\bxau|spot gold|gold prices?|gold futures|gold (hits|tops) (record|\$)")
_DOLLAR = re.compile(
    r"(?<![\w-])(dollar index|dxy|greenback|u\.?s\.? dollar|dollar)(?![\w-])"
)
# "dollar" che non è l'indice del dollaro: negozi, cifre, criptovalute...
_DOLLAR_FALSE = re.compile(
    r"dollar (tree|general|store|shave)|(million|billion|trillion)[- ]dollar|"
    r"bitcoin|crypto|ether(eum)?|stablecoins?|tether|solana|\bxrp\b|"
    r"australian dollar|canadian dollar|new zealand dollar|hong kong dollar|taiwan dollar|singapore dollar"
)
_OIL = re.compile(
    r"(?<![\w-])(oil|crude|brent|wti|opec\+?|tankers?|hormuz|refiner(y|ies)|"
    r"oil fields?|petroleum)(?![\w-])"
)
_OIL_FALSE = re.compile(r"olive oil|palm oil|cooking oil|oil painting|essential oil|oil spill")

TOPIC_LABELS = {
    "oro": "🥇 Oro",
    "petrolio": "🛢️ Petrolio",
    "dollaro": "💵 Dollaro",
}
TOPIC_BONUS = {"oro": 15, "petrolio": 15, "dollaro": 15}


def topic(title):
    name = _topic(title)
    return name if name in config_topics() else None


def config_topics():
    import config
    return config.NEWS_TOPICS


# Solo notizie americane: se il titolo parla di un altro paese (o di sue istituzioni)
# e non degli USA, la notizia viene scartata. Oro e dollaro "puri" (senza paesi nel
# titolo, es. "Gold hits record high") restano: XAU e DXY sono prezzati in dollari.
_FOREIGN = re.compile(
    r"(?<![\w-])(china|chinese|beijing|pboc|yuan|hong kong|russia|russian|moscow|kremlin|putin|"
    r"opec\+?|saudi|riyadh|aramco|iran|iranian|tehran|south pars|israel|israeli|gaza|hormuz|"
    r"red sea|houthis?|yemen|iraq|kuwait|uae|qatar|libya|nigeria|venezuela|norway|"
    r"india|indian|rbi|japan|japanese|boj|yen|tokyo|korea|korean|australia|australian|rba|"
    r"europe|european|ecb|euro ?zone|euro|germany|german|france|french|italy|italian|"
    r"britain|british|uk|u\.k\.|bank of england|boe|sterling|pound|swiss|switzerland|snb|"
    r"canada|canadian|mexico|mexican|brazil|turkey|turkish|ukraine|ukrainian|"
    r"singapore|dubai|london|shanghai|swiss franc|loonie|aussie|"
    r"rupee|rupees|won|peso|pesos|lira|ringgit|rupiah|baht|rand|real|reais|zloty|forint|"
    r"krona|krone|franc|rouble|ruble|shekel|dirham|riyal|naira|cedi|emerging[- ]market|"
    r"asian currencies|em currencies)(?![\w-])"
)
_AMERICAN = re.compile(
    r"(?<![\w-])(us|u\.s\.|usa|united states|american|america|fed|federal reserve|fomc|"
    r"powell|treasury|treasuries|wall street|white house|trump|washington|dxy|dollar index|"
    r"greenback|nonfarm|payrolls|jobs report|cpi|pce|jobless|eia|wti|nymex|comex|"
    r"new york|texas|gulf of mexico|biden|congress|senate)(?![\w-])"
)


def is_american(title):
    """False se il titolo parla di un altro paese e non degli USA."""
    lower = title.lower()
    return not _FOREIGN.search(lower) or bool(_AMERICAN.search(lower))


def _topic(title):
    """
    Argomento della notizia per le ULTIM'ORA: 'oro', 'petrolio', 'dollaro',
    oppure None (notizia scartata). Nient'altro: Fed, Trump, Borse, geopolitica
    passano solo se parlano anche di oro, petrolio o dollaro.
    """
    lower = title.lower()
    if not is_price_news(title):
        return None
    name = None
    if _GOLD.search(lower) and (_GOLD_PRICE.search(lower) or not _GOLD_FALSE.search(lower)):
        name = "oro"
    elif _OIL.search(lower) and not _OIL_FALSE.search(lower):
        name = "petrolio"
    elif _DOLLAR.search(lower) and not _DOLLAR_FALSE.search(lower):
        name = "dollaro"
    if name and not is_american(title):
        # Notizia di un altro paese: passa solo se oro o dollaro fanno un movimento
        # enorme (record storico, +/-4,5% o più), che conta comunque per XAU.
        if not (name in ("oro", "dollaro") and market_move_level(title, name) == "critical"):
            return None
    return name


# Movimenti forti di oro, petrolio e dollaro: "gold jumps 2%", "oil hits 3-month high"...
_MOVE_VERB = (r"(rises?|rose|gains?|gained|jumps?|jumped|climbs?|climbed|surges?|surged|soars?|soared|"
              r"rall(?:y|ies|ied)|spikes?|spiked|advances?|adds?|up|"
              r"falls?|fell|drops?|dropped|slides?|slid|sinks?|sank|slumps?|slumped|plunges?|plunged|"
              r"tumbles?|tumbled|crash(?:es|ed)?|loses?|lost|sheds?|down|declines?|declined|"
              r"rising|gaining|jumping|climbing|surging|soaring|rallying|spiking|advancing|"
              r"falling|dropping|sliding|sinking|slumping|plunging|tumbling|crashing|losing|declining)")
# Percentuale SOLO se attaccata al verbo di movimento: "gold jumps 2%" sì,
# "gold resists 5% Treasury yields" no (quel 5% è il livello dei rendimenti).
_MOVE_PERCENT = re.compile(_MOVE_VERB + r"\s+(?:by\s+)?(?:more than\s+|over\s+|nearly\s+|almost\s+|about\s+)?"
                           r"(\d+(?:[.,]\d+)?)\s?%")
# Movimento in dollari dell'oro: "gold gains $54"
_MOVE_DOLLARS = re.compile(_MOVE_VERB + r"\s+(?:by\s+)?(?:more than\s+|over\s+|nearly\s+|about\s+)?"
                           r"(?:us)?\$\s?(\d+(?:[.,]\d+)?)")
_MOVE_WORDS = re.compile(
    r"(?<![\w-])(surges?|soars?|jumps?|spikes?|plunges?|plummets?|tumbles?|"
    r"slumps?|crash(es)?|sinks?|skyrockets?|biggest (daily |weekly )?(gain|drop|fall|rise))(?![\w-])"
)
_NEW_EXTREME = re.compile(
    r"record|all-time high|\d+-(week|month|year) (high|low)|(week|month|year|decade) (high|low)|highest since|lowest since"
)
_OPEC_DECISION = re.compile(r"opec\+?.*(cut|cuts|hike|raise|raises|increase|boost|output|production|quota)")
# Attacchi o chiusure che toccano il petrolio (Hormuz, giacimenti, raffinerie, petroliere).
_OIL_SHOCK = re.compile(
    # Hormuz conta solo se succede qualcosa lì (chiusura, scontri, attacchi, navi bloccate...)
    r"hormuz.*(clos|block|shut|attack|clash|seiz|tanker|ship|vessel|mine|strike|threat|disrupt|"
    r"traffic|escalat|fight|navy|missile|drone)"
    r"|(clos|block|shut|attack|clash|seiz|mine|strike|threat|disrupt|escalat|fight|missile|drone)\w*.*hormuz"
    r"|(attack|attacks|attacked|strike|strikes|struck|drone|missile|blast|explosion|fire|seiz)\w*"
    r".*(refiner|oil ?field|gas ?field|pipeline|tanker|terminal|facility|facilities|south pars|abqaiq)"
)
# Soglie: sotto non è un movimento importante; sopra il "massimo" non è un movimento
# di giornata ma un dato storico ("l'oro è crollato del 31% in 50 anni").
MOVE_THRESHOLD = {"oro": 1.5, "petrolio": 5.0, "dollaro": 0.8}
MOVE_MAX = {"oro": 10.0, "petrolio": 25.0, "dollaro": 5.0}
_GOLD_RECORD = re.compile(
    r"(hits?|sets?|touch(es)?|reach(es)?|new|fresh|at|to) (a |an )?(new |fresh )?(record|all-time high)"
)
GOLD_DOLLAR_MOVE = 40       # oro: +/- 40$ o più = movimento importante


def market_move_level(title, topic_name):
    """
    Livello extra per i movimenti di prezzo: 'critical' per movimenti enormi
    o record dell'oro, 'high' per movimenti forti, None altrimenti.
    Petrolio (più severo): solo decisioni OPEC+, attacchi/chiusure, movimenti >= 5%.
    """
    if topic_name not in MOVE_THRESHOLD:
        return None
    lower = title.lower()
    if topic_name == "petrolio":
        if _OPEC_DECISION.search(lower) or _OIL_SHOCK.search(lower):
            return "high"
    percents = [float(m[-1].replace(",", ".")) for m in _MOVE_PERCENT.findall(lower)]
    percents = [p for p in percents if p <= MOVE_MAX[topic_name]]
    biggest = max(percents) if percents else 0.0
    if biggest >= 3 * MOVE_THRESHOLD[topic_name]:
        return "critical"
    if topic_name == "oro":
        if _GOLD_RECORD.search(lower):
            return "critical"
        dollars = [float(m[-1].replace(",", ".")) for m in _MOVE_DOLLARS.findall(lower)]
        if dollars and max(dollars) >= GOLD_DOLLAR_MOVE:
            return "high"
    if biggest >= MOVE_THRESHOLD[topic_name]:
        return "high"
    if topic_name != "petrolio" and (_NEW_EXTREME.search(lower) or _MOVE_WORDS.search(lower)):
        return "high"
    return None


# Notizie che parlano di oro/petrolio/dollaro ma NON del prezzo di mercato:
# previsioni e target degli analisti, società e titoli azionari, mercato fisico
# locale (India, sconti, gioielli), prestiti, articoli storici o "conviene comprare?".
_NOT_PRICE_NEWS = re.compile(
    r"(?<![\w-])(forecasts?|predicts?|prediction|price targets?|target price|rating|"
    r"rated|upgrades?|downgrades?|buy|sell rating|overweight|underweight|"
    r"margins?|shares|earnings|profits?|revenue|ipo|dividend|"
    r"discounts?|jewel(le)?ry|jewellers?|retail demand|wedding|festive|"
    r"india|indian|rbi|lenders?|borrowers?|loans?|"
    r"years of history|history (tells|shows|says)|lessons?|should you|time to buy|opportunity|"
    # storie personali e finanza personale ("una donna di 67 anni ha spostato l'IRA in oro...")
    r"\d+-year-old|year-old|ira|401\(?k\)?|retirement|retiree|retire[ds]?|savings|nest egg|"
    r"personal finance|millionaire|my|wife|husband|"
    r"lock in|should i|"
    r"what .* (tell|tells|says|say) .*investors|investors? (should|must))(?![\w-])"
)


def is_price_news(title):
    """False per le notizie 'di contorno' su oro/petrolio/dollaro (vedi _NOT_PRICE_NEWS)."""
    return not _NOT_PRICE_NEWS.search(title.lower())


_LEVEL_ORDER = ["info", "low", "medium", "high", "critical"]


def effective_level(title):
    """Livello finale: parole chiave + movimenti di mercato (oro, petrolio, dollaro, Borse)."""
    if is_excluded(title):
        return "info"
    level = classify(title)
    tp = topic(title)
    if tp is not None and level != "critical":
        # Oro, petrolio, dollaro: conta solo il movimento di prezzo vero, non le
        # parole "macro" nel titolo (es. "in attesa del rapporto sull'occupazione").
        level = "info"
    extra = market_move_level(title, tp)
    if extra and _LEVEL_ORDER.index(extra) > _LEVEL_ORDER.index(level):
        return extra
    return level


def is_excluded(title):
    """True se il titolo è da scartare sempre (gossip, spiegoni, live blog...)."""
    lower = title.lower()
    stripped = lower.rstrip()
    return (any(ex in lower for ex in EXCLUSIONS) or stripped.endswith("?")
            or lower.startswith(EXCLUDED_STARTS) or bool(LIVE_BLOG.search(stripped)))
