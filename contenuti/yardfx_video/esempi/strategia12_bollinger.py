"""Strategia base #12: le bande di Bollinger in laterale (mar 22/12/2026). Struttura in 8 pezzi + invito in privato.
Esempio didattico con bande vere (20 periodi, 2 deviazioni) calcolate sulle chiusure (dati.py). Regola: H1 laterale (niente massimi e
minimi crescenti, rimbalza tra due livelli) -> entrata su M15: tocca la banda bassa e chiude dentro = buy a mercato, stop sotto il minimo,
take profit sulla linea di mezzo; tocca la banda alta e chiude dentro = sell a mercato, stop sopra il massimo, take profit sulla linea di mezzo.
Trappola: usarla quando parte un trend (bande che si allargano, candele che chiudono fuori). Come evitarla: se le bande si aprono, non operi contro.
Collegata alla trappola della #3 (EMA in laterale = falsi segnali).
1 HOOK   NOTTE      T0   canale luminoso con il prezzo che rimbalza · DI LATO · quasi tutte le STRATEGIE SBAGLIANO (X rosse) · QUESTA NO
2 INTRO  POSTER     T12  strategia BASE #12 + 12 candeline · BANDE DI BOLLINGER · QUANDO COMPRARE / VENDERE / STARE FUORI
3 CORPO  QUADERNO   T28  la TRAPPOLA della #3: EMA intrecciate in laterale, X sugli incroci, FALSI SEGNALI -> BANDE DI BOLLINGER,
                         20 PERIODI · 2 DEVIAZIONI · disegno: LINEA DI MEZZO = MEDIA ULTIME 20 CANDELE · BORDI · TORNA INDIETRO
4 LOOP   NERO-ROSSO T76  ma la parte che CONTA · L'ENTRATA
5 CORPO  TERMINALE  T83  H1: niente massimi e minimi crescenti, DUE LIVELLI, LATERALE -> M15 PER COMPRARE: tocca la BANDA BASSA,
                         CHIUDE DENTRO, BUY A MERCATO, STOP LOSS sotto il minimo, TAKE PROFIT sulla linea di mezzo
6 CORPO  CREMA      T128 PER VENDERE (a mano): tocca la BANDA ALTA, CHIUDE DENTRO, SELL A MERCATO, STOP LOSS sopra il massimo, TAKE PROFIT
7 LOOP   NERO       T155 però c'è una TRAPPOLA (lettere che salgono, lampo rosso)
8 CORPO  PROGETTO   T164 parte un TREND: le bande SI ALLARGANO, le candele CHIUDONO FUORI 1-2-3-4 · COME EVITARLA: bande aperte = NON OPERI CONTRO
9 CTA    NOTTE      T191 SALVALO + 4 paletti, commenta CHECKLIST
10 INVITO NOTTE     T206 scrivimi in privato (TikTok) / + link in bio (Instagram) · outro
Base: S.music_synth. Transizioni: zoom, whip, blur, tear, whip_v, wipe, blur, whip, zoom."""
import sys, os, math, json, subprocess
sys.path.insert(0, '/home/user/bot-telegram/contenuti/yardfx_video'); import yardfx as Y; import suoni as S
from PIL import Image, ImageDraw, ImageFilter
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D)
import dati_bollinger as dati
WORDS = json.load(open(os.path.join(D, 'words.json')))
TIKTOK = os.environ.get('TIKTOK') == '1'
G = Y.make_groups(WORDS)
T = lambda i: WORDS[i][1]
LAST_TT = 212
TT_CUT = (WORDS[LAST_TT][2] + WORDS[LAST_TT + 1][1]) / 2
VEND = (TT_CUT - 0.25) if TIKTOK else WORDS[-1][2]
KEYS = {4, 8, 9, 11, 17, 19, 21, 23, 27, 30, 33, 36, 38, 40, 41, 47, 48, 49, 51, 52, 56, 59, 63, 65, 68, 75, 80, 82, 84, 86, 88, 89, 92, 97, 101, 103,
        106, 109, 112, 114, 116, 117, 121, 122, 127, 129, 132, 136, 139, 141, 143, 144, 148, 149, 154, 158, 163, 168, 172, 177, 180, 182, 187, 190,
        196, 197, 201, 203, 205}
CUTS = [0, T(12), T(28), T(76), T(83), T(128), T(155), T(164), T(191), T(206), VEND + 0.3]
OUT_LEN = 3.8 if TIKTOK else 2.6; DUR = CUTS[-1] + OUT_LEN
TRANS = ['zoom', 'whip', 'blur', 'tear', 'whip_v', 'wipe', 'blur', 'whip', 'zoom']
TD = 0.4
EV = []
def ev(t, n, g=1.0): EV.append((round(t, 3), n, g))
SP = Y.sprite; CX = Y.SAFE_CX; INK = Y.INK
BAND = (120, 150, 255)
def big(b, s, xy, size, col, font=Y.BIG): ImageDraw.Draw(b).text(xy, s, font=Y.F(font, size), fill=col, anchor='mm')
def title(b, parts, y, cx=CX): Y.mixed_title(ImageDraw.Draw(b), parts, y, cx=cx)
def didattico(d, y=1440, dark=True): d.text((CX, y), 'esempio didattico', font=Y.F(Y.SANS, 30), fill=(150, 150, 150) if dark else (120, 112, 100), anchor='mm')
def cs_from(bars): return [{'o': o, 'h': h, 'l': l, 'c': c, 'g': c >= o} for o, h, l, c in bars]
def dashes(d, x0, x1, y, col, w=4, on=14, gap=12):
    xx = x0
    while xx < x1: d.line([(xx, y), (min(xx + on, x1), y)], fill=col, width=w); xx += on + gap
def label_r(d, s, x1, y, col, size=36, txt=Y.DARK):
    tw = d.textlength(s, font=Y.F(Y.COND, size)); d.rounded_rectangle((x1 - tw - 30, y - 26, x1, y + 26), radius=10, fill=col)
    d.text((x1 - 15, y), s, font=Y.F(Y.COND, size), fill=txt, anchor='rm')

def boll(img, bars, bb, box, lo, hi, nprog=1.0, bprog=1.0, mid_col=Y.GOLD, band_col=BAND, fill=True, cw=None):
    """candele + bande di Bollinger (linee sui centri delle candele). Ritorna (py, xs)."""
    x0, y0, x1, y1 = box; n = len(bars); step = (x1 - x0) / n
    py = lambda p: y1 - (p - lo) / (hi - lo) * (y1 - y0)
    xs = [x0 + 12 + i * step for i in range(n)]
    k = max(2, int(n * Y.ease(bprog)))
    if bprog > 0 and fill:
        lay = Image.new('RGBA', (Y.W, Y.H), (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
        poly = [(xs[i], py(bb[i][0])) for i in range(k)] + [(xs[i], py(bb[i][2])) for i in reversed(range(k))]
        ld.polygon(poly, fill=band_col + (38,)); img = img.convert('RGBA'); img.alpha_composite(lay); img = img.convert('RGB')
    Y.candles_chart(img, cs_from(bars), (x0, y0, x0 + step * n, y1), lo, hi, nprog, panel=False)
    d = ImageDraw.Draw(img)
    if bprog > 0:
        for j in (0, 2): d.line([(xs[i], py(bb[i][j])) for i in range(k)], fill=band_col, width=5, joint='curve')
        for i in range(k - 1):
            if i % 2 == 0: d.line([(xs[i], py(bb[i][1])), (xs[i + 1], py(bb[i + 1][1]))], fill=mid_col, width=4)
    return img, py, xs

# ---------- dati ----------
BUY, BBB = dati.segnale('buy'); I0 = 31; BUY, BBB = BUY[I0:], BBB[I0:]      # 14 candele: segnale = indice 9
SIG = 9
SELL = [[7400 - o, 7400 - l, 7400 - h, 7400 - c] for o, h, l, c in BUY]; BBS = [(7400 - c, 7400 - m, 7400 - a) for a, m, c in BBB]
TRB, TRBB = dati.trend(); TRB, TRBB = TRB[22:], TRBB[22:]                 # 18 candele: le ultime 8 in trend
LAT = dati.laterale(7, 26, 3700, 7.5)

# 1 HOOK NOTTE: il canale e il prezzo che rimbalza
CH_T, CH_B = 760, 1060
def chan_pts(t):
    pts = []; n = 9; xs = [140 + i * 95 for i in range(n)]
    for i, x in enumerate(xs): pts.append((x, CH_T + 20 if i % 2 else CH_B - 20))
    return pts
def s1(t):
    img = Y.night_bg(t); img = Y.dust(img, t, 30, 3, Y.GOLD, 35)
    lay = Image.new('RGB', (Y.W, Y.H), (0, 0, 0)); ld = ImageDraw.Draw(lay)
    wob = lambda x, ph: 10 * math.sin(x / 120 + t * 1.6 + ph)
    for y0, ph in ((CH_T, 0), (CH_B, 1.4)): ld.line([(x, y0 + wob(x, ph)) for x in range(120, 921, 20)], fill=BAND, width=7)
    ld.line([(x, (CH_T + CH_B) / 2 + wob(x, 0.7)) for x in range(120, 921, 20)], fill=Y.GOLD, width=4)
    pts = chan_pts(t); prog = min(1, (t + 0.6) / 2.6); m = 2 + (len(pts) - 2) * Y.ease(prog)
    sub = pts[:int(m)] + ([(pts[int(m) - 1][0] + (pts[min(int(m), len(pts) - 1)][0] - pts[int(m) - 1][0]) * (m % 1), pts[int(m) - 1][1] + (pts[min(int(m), len(pts) - 1)][1] - pts[int(m) - 1][1]) * (m % 1))] if m < len(pts) else [])
    ld.line(sub, fill=Y.WHITE, width=8, joint='curve')
    glow = lay.filter(ImageFilter.GaussianBlur(14))
    img = Image.fromarray(__import__('numpy').clip(__import__('numpy').asarray(img, dtype='int16') + __import__('numpy').asarray(glow, dtype='int16') * 1.3 + __import__('numpy').asarray(lay, dtype='int16'), 0, 255).astype('uint8'))
    img = SP(img, lambda b: title(b, [("quando l'oro va", 'serif', 78, Y.WHITE), ('DI LATO', 'big', 150, Y.GOLD)], 330), t, -0.4, enter='drop', idle='float', seed=1)
    d = ImageDraw.Draw(img)
    if t > T(5):
        img = SP(img, lambda b: (big(b, 'QUASI TUTTE', (CX, 1200), 70, Y.WHITE, Y.COND), big(b, 'LE STRATEGIE', (CX, 1275), 88, Y.WHITE))[0], t, T(5), enter='rise', idle='float', seed=2)
    if t > T(9):
        d = ImageDraw.Draw(img)
        for k, (x, y) in enumerate(pts[1:7]):
            if t > T(9) + k * 0.08: Y.stroke(d, [(x - 22, y - 22), (x + 22, y + 22)], 1, Y.RED, 8, seed=k); Y.stroke(d, [(x + 22, y - 22), (x - 22, y + 22)], 1, Y.RED, 8, seed=k + 9)
        img = SP(img, lambda b: big(b, 'SBAGLIANO', (CX, 1380), 110, Y.RED), t, T(9), enter='stamp', idle='wobble', seed=3, dur=0.3, amp=0.4)
    if t > T(10): img = SP(img, lambda b: Y.stamp(b, 'QUESTA NO.', (CX, 590), 96, Y.GREEN, -5), t, T(10), enter='stamp', idle='breathe', seed=4, dur=0.3)
    img = Y.camera(img, t, 0, punches=[T(4), T(9), T(10)], shakes=[T(9)])
    img = Y.color_flash(img, t, [T(9)], Y.RED, 0.12, 0.22)
    return Y.color_flash(img, t, [T(10)], Y.GREEN, 0.14, 0.25), True
ev(0, 'boom', 0.6); ev(0.05, 'whoosh', 0.5); [ev(0.2 + k * 0.28, 'tick', 0.3) for k in range(8)]; ev(T(4), 'pop', 0.5); ev(T(5), 'swoosh_up', 0.4)
[ev(T(9) + k * 0.08, 'click', 0.3) for k in range(6)]; ev(T(9), 'alert', 0.5); ev(T(10), 'stamp', 0.8); ev(T(11), 'ding', 0.5)

# 2 POSTER: strategia base #12
def s2(t):
    img = Y.poster_bg(t); d = ImageDraw.Draw(img)
    Y.chapter_candles(d, 12, 12, False, '', Y.ease((t - T(12)) / 0.8))
    img = SP(img, lambda b: title(b, [('strategia', 'serif', 76, INK), ('BASE', 'big', 110, INK), ('#12', 'big', 110, Y.GOLDK)], 330), t, T(12), enter='drop', idle='float', seed=6)
    if t > T(16): img = Y.word_stack(img, [('le bande di', 'small', T(16)), ('BOLLINGER', 'big', T(19))], CX, 560, t)
    rows = [(T(20), 'QUANDO COMPRARE', Y.GREEN_K), (T(22), 'QUANDO VENDERE', Y.RED), (T(25), 'QUANDO STARE FUORI', Y.GOLDK)]
    for k, (t0, s, col) in enumerate(rows):
        if t < t0: continue
        y = 930 + k * 150
        def card(b, y=y, s=s, col=col):
            d = ImageDraw.Draw(b); d.rounded_rectangle((170, y - 58, 870, y + 58), radius=28, outline=col, width=6, fill=(246, 238, 220))
            d.text((CX, y), s, font=Y.F(Y.BIG, 74), fill=col, anchor='mm')
        img = SP(img, card, t, t0, enter='left' if k % 2 == 0 else 'right', idle='float', seed=7 + k)
    img = Y.camera(img, t, CUTS[1], punches=[T(15), T(19), T(21), T(23), T(26)], shakes=[T(19)])
    return Y.color_flash(img, t, [T(19)], Y.GOLD, 0.12, 0.22), False
ev(T(12), 'pop', 0.6); [ev(T(12) + k * 0.07, 'tick', 0.25) for k in range(12)]; ev(T(16), 'swoosh_up', 0.4); ev(T(19), 'boom', 0.4); ev(T(19) + 0.05, 'stamp', 0.6)
ev(T(20), 'swipe', 0.6); ev(T(22), 'swipe', 0.6); ev(T(25), 'swipe', 0.6); ev(T(27), 'ding', 0.4)

# 3 QUADERNO: trappola della #3 -> bande di Bollinger
def s3(t):
    img = Y.grid_paper()
    if t < T(42):
        img = SP(img, lambda b: title(b, [('ricordi la', 'serif', 70, INK), ('TRAPPOLA', 'big', 120, Y.RED)], 300), t, T(28), enter='drop', idle='float', seed=12)
        if t > T(31): img = SP(img, lambda b: big(b, 'DELLA #3?', (CX, 430), 90, INK), t, T(31), enter='pop', idle='float', seed=13)
        d = ImageDraw.Draw(img)
        p = Y.ease((t - T(34)) / 1.2) if t > T(34) else 0
        if p > 0:
            xs = list(range(170, int(170 + 700 * p), 14))
            Y.stroke(d, [(x, 820 + 26 * math.sin(x / 38)) for x in xs] or [(170, 820)] * 2, 1, (60, 120, 220), 6, seed=1, amp=1)
            Y.stroke(d, [(x, 820 + 26 * math.sin(x / 38 - 1.3)) for x in xs] or [(170, 820)] * 2, 1, (230, 140, 40), 6, seed=2, amp=1)
        if t > T(36):
            img = SP(img, lambda b: Y.hand(ImageDraw.Draw(b), 'EMA in laterale', (CX, 640), 64, INK) or b, t, T(36), enter='pop', idle='float', seed=14)
        d = ImageDraw.Draw(img)
        if t > T(39):
            xs = [x for x in range(170, 870) if abs(math.sin(x / 38) - math.sin(x / 38 - 1.3)) < 0.03][::3]
            for k, x in enumerate(xs[:7]):
                y = 820 + 26 * math.sin(x / 38); pp = Y.ease((t - T(39) - k * 0.1) / 0.25)
                Y.stroke(d, [(x - 22, y - 22), (x + 22, y + 22)], pp, Y.RED, 8, seed=k); Y.stroke(d, [(x + 22, y - 22), (x - 22, y + 22)], pp, Y.RED, 8, seed=k + 9)
        if t > T(40): img = SP(img, lambda b: Y.stamp(b, 'FALSI SEGNALI', (CX, 1080), 100, Y.RED, -5), t, T(40), enter='stamp', idle='wobble', seed=15, dur=0.3, amp=0.4)
        img = Y.camera(img, t, CUTS[2], punches=[T(30), T(33), T(36), T(40)], shakes=[T(40)], push=0.03)
        return Y.color_flash(img, t, [T(40)], Y.RED, 0.1, 0.2), False
    img = SP(img, lambda b: title(b, [('qui uso le', 'serif', 66, INK), ('BANDE DI BOLLINGER', 'big', 92, Y.GOLDK)], 290), t, T(42), enter='drop', idle='float', seed=16)
    if t > T(48): img = SP(img, lambda b: Y.pill(ImageDraw.Draw(b), '20 PERIODI', (330, 430), Y.GOLDK, 40, filled=True) or b, t, T(48), enter='pop', idle='float', seed=17)
    if t > T(51): img = SP(img, lambda b: Y.pill(ImageDraw.Draw(b), '2 DEVIAZIONI', (690, 430), Y.GOLDK, 40, filled=True) or b, t, T(51), enter='pop', idle='float', seed=18)
    d = ImageDraw.Draw(img); x0, x1, ym = 170, 860, 860
    f = lambda x, ph=0: 14 * math.sin(x / 140 + ph)
    if t > T(53):
        p = Y.ease((t - T(53)) / 0.8); Y.stroke(d, [(x, ym + f(x)) for x in range(x0, int(x0 + (x1 - x0) * p) + 2, 20)] or [(x0, ym)] * 2, 1, Y.GOLDK, 7, seed=3, amp=1)
        img = SP(img, lambda b: Y.pill(ImageDraw.Draw(b), 'LINEA DI MEZZO', (CX, ym), Y.GOLDK, 38, filled=True) or b, t, T(54), enter='pop', idle='float', seed=19)
    if t > T(59):
        def media(b):
            d = ImageDraw.Draw(b); d.rounded_rectangle((200, 1290, 840, 1400), radius=24, fill=(255, 250, 238), outline=Y.GOLDK, width=4)
            d.text((CX, 1320), 'MEDIA DELLE ULTIME', font=Y.F(Y.COND, 46), fill=INK, anchor='mm'); d.text((CX, 1370), '20 CANDELE', font=Y.F(Y.BIG, 58), fill=Y.GOLDK, anchor='mm')
        img = SP(img, media, t, T(59), enter='rise', idle='float', seed=20)
    d = ImageDraw.Draw(img)
    if t > T(64):
        p = Y.ease((t - T(64)) / 0.7)
        for k, off in enumerate((-170, 170)):
            Y.stroke(d, [(x, ym + off + f(x) * 1.3) for x in range(x0, int(x0 + (x1 - x0) * p) + 2, 20)] or [(x0, ym)] * 2, 1, (60, 100, 220), 7, seed=4 + k, amp=1)
    if t > T(68):
        img = SP(img, lambda b: (big(b, 'BORDO', (300, ym - 220), 56, (60, 100, 220), Y.COND), big(b, 'BORDO', (300, ym + 222), 56, (60, 100, 220), Y.COND))[0], t, T(68), enter='pop', idle='float', seed=21)
    d = ImageDraw.Draw(img)
    if t > T(70):
        pts = [(x0 + 40 + i * 78, ym + (150 if i % 2 else -150) + f(x0 + 40 + i * 78)) for i in range(9)]
        p = Y.ease((t - T(70)) / 1.6); m = max(2, int(2 + 7 * p)); Y.stroke(d, pts[:m], 1, INK, 5, seed=7)
    if t > T(73):
        img = SP(img, lambda b: Y.pill(ImageDraw.Draw(b), 'TORNA INDIETRO', (CX, 1190), Y.GREEN_K, 40, filled=True) or b, t, T(73), enter='stamp', idle='breathe', seed=22, dur=0.3)
        d = ImageDraw.Draw(img); a = Y.ease((t - T(73)) / 0.4)
        Y.arrow(d, 640, ym - 150, 640, ym - 70, a, Y.GREEN_K, 6, 4); Y.arrow(d, 400, ym + 150, 400, ym + 70, a, Y.GREEN_K, 6, 5)
    img = Y.camera(img, t, T(42), punches=[T(45), T(47), T(48), T(51), T(53), T(59), T(64), T(68), T(73)], shakes=[T(47)], push=0.03)
    return Y.color_flash(img, t, [T(47)], Y.GOLD, 0.1, 0.2), False
ev(T(28), 'click', 0.6); ev(T(30), 'alert', 0.4); ev(T(31), 'pop', 0.5); ev(T(34), 'whoosh', 0.4); ev(T(36), 'pop_hi', 0.5); [ev(T(39) + k * 0.1, 'click', 0.3) for k in range(5)]
ev(T(40), 'stamp', 0.7); ev(T(42), 'swipe', 0.6); ev(T(47), 'boom', 0.35); ev(T(48), 'pop', 0.6); ev(T(51), 'pop', 0.6); ev(T(53), 'whoosh', 0.4); ev(T(54), 'pop_hi', 0.4)
ev(T(59), 'swoosh_up', 0.5); ev(T(64), 'whoosh', 0.5); ev(T(68), 'pop', 0.5); [ev(T(70) + k * 0.2, 'tick', 0.25) for k in range(7)]; ev(T(73), 'stamp', 0.6); ev(T(75), 'ding', 0.5)

# 4 LOOP nero-rosso
def s4(t):
    img = Y.red_silhouette_bg(t)
    img = SP(img, lambda b: title(b, [('ma la parte che', 'serif', 80, Y.WHITE), ('CONTA', 'big', 130, Y.WHITE)], 660), t, T(76), enter='drop', idle='float', seed=23)
    if t > T(81): img = SP(img, lambda b: big(b, "È L'ENTRATA", (CX, 880), 140, Y.GOLD), t, T(81), enter='stamp', idle='wobble', seed=24, dur=0.3, amp=0.4)
    img = Y.camera(img, t, CUTS[3], punches=[T(80), T(82)], shakes=[T(82)])
    return Y.color_flash(img, t, [T(82)], Y.RED, 0.15, 0.28), True
ev(T(76), 'riser', 0.3); ev(T(80), 'pop', 0.5); ev(T(81), 'stamp'); ev(T(82), 'glitch', 0.4)

# 5 TERMINALE: H1 laterale -> M15 per comprare
BOX = (170, 560, 760, 1150)
def s5(t):
    img = Y.term_bg(); img = Y.dust(img, t, 20, 13, Y.ICE, 25)
    if t < T(98):
        def h1(b):
            d = ImageDraw.Draw(b); Y.key_box(d, 'H1', (230, 300), 64, 1); d.text((310, 300), 'TIME FRAME', font=Y.F(Y.BIG, 62), fill=Y.ICE, anchor='lm')
        img = SP(img, h1, t, T(83), enter='left', idle='float', seed=25)
        d = ImageDraw.Draw(img); d.rounded_rectangle((150, 470, 880, 1130), radius=22, fill=(20, 19, 24), outline=(50, 46, 40), width=2)
        cl = LAT; bars = dati.build(cl, 7)
        py = Y.candles_chart(img, cs_from(bars), (175, 540, 860, 1060), 3684, 3716, Y.ease((t - T(84)) / 1.0), panel=False)
        d = ImageDraw.Draw(img)
        if t > T(85):
            def cr(b):
                d = ImageDraw.Draw(b); d.text((CX, 1220), 'NIENTE MASSIMI E MINIMI', font=Y.F(Y.BIG, 64), fill=Y.WHITE, anchor='mm')
                d.text((CX, 1300), 'CRESCENTI', font=Y.F(Y.BIG, 80), fill=Y.RED, anchor='mm')
            img = SP(img, cr, t, T(85), enter='rise', idle='float', seed=26)
            if t > T(89): Y.stroke(ImageDraw.Draw(img), [(330, 1300), (700, 1290)], Y.ease((t - T(89)) / 0.3), Y.RED, 8, seed=2)
        d = ImageDraw.Draw(img)
        if t > T(92):
            a = Y.ease((t - T(92)) / 0.5)
            for p in (3709, 3691): dashes(d, 175, 175 + 685 * a, py(p), Y.GOLD, 4)
            if t > T(94): img = SP(img, lambda b: Y.pill(ImageDraw.Draw(b), 'DUE LIVELLI', (CX, 500), Y.GOLD, 36, filled=True) or b, t, T(94), enter='pop', idle='float', seed=27)
        if t > T(97): img = SP(img, lambda b: Y.stamp(b, 'LATERALE', (CX, 800), 120, Y.GOLD, -5), t, T(97), enter='stamp', idle='wobble', seed=28, dur=0.3, amp=0.4)
        img = Y.camera(img, t, CUTS[4], punches=[T(84), T(86), T(89), T(92), T(95), T(97)], shakes=[T(97)], push=0.03)
        return Y.color_flash(img, t, [T(97)], Y.GOLD, 0.1, 0.2), True
    def m15(b):
        d = ImageDraw.Draw(b); Y.key_box(d, 'M15', (235, 300), 58, 1); d.text((315, 300), 'ENTRATA', font=Y.F(Y.BIG, 62), fill=Y.ICE, anchor='lm')
    img = SP(img, m15, t, T(98), enter='right', idle='float', seed=29)
    if t > T(102):
        def blk(b):
            d = ImageDraw.Draw(b); d.rounded_rectangle((150, 380, 880, 470), radius=24, fill=(12, 45, 28), outline=Y.GREEN, width=5)
            d.text((CX, 425), 'PER COMPRARE', font=Y.F(Y.BIG, 70), fill=Y.GREEN, anchor='mm')
        img = SP(img, blk, t, T(102), enter='drop', idle='float', seed=30)
    d = ImageDraw.Draw(img); d.rounded_rectangle((150, 510, 880, 1280), radius=22, fill=(20, 19, 24), outline=(50, 46, 40), width=2)
    nshow = SIG if t < T(105) else (SIG + 1 if t < T(124) else SIG + 1 + min(4, int((t - T(124)) / 0.35) + 1))
    bars = BUY[:nshow]; bb = BBB[:nshow]
    img, py, xs = boll(img, bars, bb, (BOX[0], BOX[1], BOX[0] + (BOX[2] - BOX[0]) * nshow / len(BUY), BOX[3]), 3672, 3716, 1.0 if t > T(100) else Y.ease((t - T(98)) / 0.8), Y.ease((t - T(99)) / 0.8))
    d = ImageDraw.Draw(img)
    if t > T(106): Y.tag_pointer(d, 'TOCCA LA BANDA BASSA', (xs[SIG], py(BUY[SIG][2])), (330, 1200), Y.ease((t - T(106)) / 0.4), BAND, size=34)
    if t > T(111):
        Y.circle(d, xs[SIG], py(BUY[SIG][3]) + 10, 30, 42, Y.ease((t - T(111)) / 0.4), Y.GREEN, 5, 3)
        img = SP(img, lambda b: Y.pill(ImageDraw.Draw(b), 'CHIUDE DENTRO', (xs[SIG] + 130, py(BUY[SIG][3]) + 75), Y.GREEN, 32, filled=True) or b, t, T(111), enter='pop', idle='float', seed=31)
    d = ImageDraw.Draw(img)
    lv = []
    if t > T(113): lv.append((BUY[SIG][3], 'BUY A MERCATO', Y.GOLD))
    if t > T(117): lv.append((BUY[SIG][2] - 2.0, 'STOP LOSS', Y.RED))
    if t > T(122): lv.append((BBB[SIG][1], 'TAKE PROFIT', Y.GREEN))
    for p, lab, col in lv:
        y = py(p); dashes(d, xs[SIG] - 10, 870, y, col, 4); label_r(d, lab, 875, y, col, 34)
    if t > T(119): img = SP(img, lambda b: Y.hand(ImageDraw.Draw(b), 'sotto il minimo', (xs[SIG] - 190, py(BUY[SIG][2] - 2)), 42, Y.RED) or b, t, T(119), enter='pop', idle='float', seed=32)
    didattico(ImageDraw.Draw(img), 1250)
    img = Y.camera(img, t, T(98), punches=[T(101), T(103), T(106), T(109), T(111), T(113), T(117), T(122), T(126)], shakes=[T(117)], push=0.03)
    img = Y.color_flash(img, t, [T(117)], Y.RED, 0.1, 0.2)
    return Y.color_flash(img, t, [T(126)], Y.GREEN, 0.1, 0.2), True
ev(T(83), 'swipe', 0.6); [ev(T(84) + k * 0.04, 'tick', 0.15) for k in range(0, 25, 3)]; ev(T(85), 'pop', 0.5); ev(T(89), 'alert', 0.4); ev(T(92), 'whoosh', 0.4); ev(T(94), 'pop_hi', 0.5); ev(T(97), 'stamp', 0.7)
ev(T(98), 'swipe', 0.6); ev(T(99), 'whoosh', 0.4); ev(T(102), 'pop', 0.6); ev(T(105), 'click', 0.6); ev(T(106), 'pop_hi', 0.5); ev(T(111), 'ding', 0.5); ev(T(113), 'stamp', 0.6)
ev(T(117), 'alert', 0.5); ev(T(119), 'pop', 0.4); ev(T(122), 'pop', 0.6); [ev(T(124) + k * 0.35, 'tick', 0.3) for k in range(4)]; ev(T(126), 'coin', 0.5)

# 6 CREMA: per vendere, disegnato a mano
def s6(t):
    img = Y.cream_bg(); img = Y.dust(img, t, 15, 31, Y.GOLDK, 20)
    def blk(b):
        d = ImageDraw.Draw(b); d.rounded_rectangle((150, 240, 880, 350), radius=28, fill=(250, 226, 220), outline=Y.RED, width=6)
        d.text((CX, 295), 'PER VENDERE', font=Y.F(Y.BIG, 84), fill=Y.RED, anchor='mm')
    img = SP(img, blk, t, T(128), enter='drop', idle='float', seed=34)
    if t > T(131):
        def m15(b):
            d = ImageDraw.Draw(b); Y.key_box(d, 'M15', (235, 430), 54, 1); d.text((315, 430), 'CANDELA', font=Y.F(Y.COND, 54), fill=INK, anchor='lm')
        img = SP(img, m15, t, T(131), enter='left', idle='float', seed=35)
    nshow = SIG if t < T(133) else (SIG + 1 if t < T(150) else SIG + 1 + min(4, int((t - T(150)) / 0.35) + 1))
    box = (BOX[0], 560, BOX[0] + (BOX[2] - BOX[0]) * nshow / len(SELL), 1150)
    img, py, xs = boll(img, SELL[:nshow], BBS[:nshow], box, 3684, 3728, 1.0 if t > T(130) else Y.ease((t - T(128)) / 0.8), Y.ease((t - T(129)) / 0.8), mid_col=Y.GOLDK, band_col=(60, 100, 220))
    d = ImageDraw.Draw(img); s = SELL[SIG]
    if t > T(133): Y.tag_pointer(d, 'TOCCA LA BANDA ALTA', (xs[SIG], py(s[1])), (330, 560), Y.ease((t - T(133)) / 0.4), (60, 100, 220), Y.WHITE, 34)
    if t > T(137):
        Y.circle(d, xs[SIG], py(s[3]) - 10, 30, 42, Y.ease((t - T(137)) / 0.4), Y.RED, 6, 5)
        img = SP(img, lambda b: Y.pill(ImageDraw.Draw(b), 'CHIUDE DENTRO', (xs[SIG] + 130, py(s[3]) - 75), Y.RED, 32, filled=True) or b, t, T(137), enter='pop', idle='float', seed=36)
    d = ImageDraw.Draw(img); lv = []
    if t > T(140): lv.append((s[3], 'SELL A MERCATO', Y.GOLDK))
    if t > T(144): lv.append((s[1] + 2.0, 'STOP LOSS', Y.RED))
    if t > T(149): lv.append((BBS[SIG][1], 'TAKE PROFIT', Y.GREEN_K))
    for p, lab, col in lv:
        y = py(p); Y.stroke(d, [(xs[SIG] - 10, y), (870, y)], 1, col, 5, seed=int(p) % 7, amp=1); label_r(d, lab, 875, y, col, 34, Y.WHITE)
    didattico(ImageDraw.Draw(img), 1250, False)
    img = Y.camera(img, t, CUTS[5], punches=[T(129), T(131), T(133), T(136), T(138), T(140), T(144), T(149), T(153)], shakes=[T(144)], push=0.03)
    img = Y.color_flash(img, t, [T(144)], Y.RED, 0.1, 0.2)
    return Y.color_flash(img, t, [T(153)], Y.GREEN, 0.1, 0.2), False
ev(T(128), 'swipe', 0.6); ev(T(129), 'whoosh', 0.4); ev(T(131), 'pop', 0.5); ev(T(133), 'click', 0.6); ev(T(134), 'pop_hi', 0.4); ev(T(137), 'ding', 0.5); ev(T(140), 'stamp', 0.6)
ev(T(144), 'alert', 0.5); ev(T(146), 'pop', 0.4); ev(T(149), 'pop', 0.6); [ev(T(150) + k * 0.35, 'tick', 0.3) for k in range(4)]; ev(T(153), 'coin', 0.5)

# 7 LOOP nero
def s7(t):
    img = Y.dark_bg(t, 5); img = Y.light_sweep(img, t + 0.2, 2.4, 160, 20); img = Y.dust(img, t, 40, 5, Y.RED, 40)
    img = SP(img, lambda b: title(b, [("però c'è una", 'serif', 84, Y.WHITE)], 680), t, T(155), enter='drop', idle='float', seed=39)
    if t > T(158): img = Y.letter_rise(img, 'TRAPPOLA', (CX, 880), 180, Y.RED, t, T(158))
    if t > T(160): img = SP(img, lambda b: title(b, [('in cui cadono', 'serif', 66, Y.WHITE), ('QUASI TUTTI', 'big', 90, Y.GOLD)], 1080), t, T(160), enter='rise', idle='float', seed=40)
    img = Y.camera(img, t, CUTS[6], punches=[T(158), T(162)], shakes=[T(158)])
    return Y.color_flash(img, t, [T(158)], Y.RED, 0.15, 0.3), True
ev(T(155), 'riser', 0.35); ev(T(158), 'boom', 0.5); ev(T(158) + 0.05, 'stamp', 0.6); ev(T(160), 'swoosh_up', 0.4); ev(T(162), 'pop', 0.5)

# 8 PROGETTO: parte un trend
def s8(t):
    img = Y.blueprint_bg(t); img = Y.dust(img, t, 25, 21, Y.WHITE, 30)
    if t < T(181):
        img = SP(img, lambda b: title(b, [('quando parte un', 'serif', 70, Y.WHITE), ('TREND', 'big', 120, Y.GOLD)], 290), t, T(164), enter='drop', idle='float', seed=41)
        n0 = 10; n = n0 if t < T(169) else min(len(TRB), n0 + 1 + int((t - T(169)) / ((T(180) - T(169)) / 8)))
        box = (170, 500, 170 + 640 * n / len(TRB), 1180)
        img, py, xs = boll(img, TRB[:n], TRBB[:n], box, 3672, 3768, 1.0 if t > T(166) else Y.ease((t - T(164)) / 0.8), 1.0, mid_col=Y.GOLD, band_col=(200, 220, 255))
        d = ImageDraw.Draw(img)
        if t > T(170):
            a = Y.ease((t - T(170)) / 0.5); x = xs[min(n, len(xs)) - 1] + 30
            Y.arrow(d, x, py(TRBB[n - 1][1]) - 40, x, py(TRBB[n - 1][0]) - 30 * a, a, Y.GOLD, 6, 3); Y.arrow(d, x, py(TRBB[n - 1][1]) + 40, x, py(TRBB[n - 1][2]) + 30 * a, a, Y.GOLD, 6, 4)
            img = SP(img, lambda b: big(b, 'SI ALLARGANO', (CX, 1260), 84, Y.GOLD), t, T(170), enter='stamp', idle='breathe', seed=42, dur=0.3)
        d = ImageDraw.Draw(img)
        if t > T(175):
            for k in range(n0, n):
                if TRB[k][3] > TRBB[k][0]:
                    Y.number_badge(d, str(sum(1 for j in range(n0, k + 1) if TRB[j][3] > TRBB[j][0])), (xs[k], py(TRB[k][1]) - 40), 1, Y.RED)
            img = SP(img, lambda b: big(b, 'CHIUDONO FUORI', (CX, 1370), 76, Y.WHITE), t, T(175), enter='rise', idle='float', seed=43)
        img = Y.camera(img, t, CUTS[7], punches=[T(166), T(168), T(172), T(176), T(178), T(180)], shakes=[T(172)], push=0.03)
        return Y.color_flash(img, t, [T(172)], Y.GOLD, 0.1, 0.2), True
    img = SP(img, lambda b: title(b, [('come', 'serif', 80, Y.WHITE), ('EVITARLA', 'big', 130, Y.GREEN)], 330), t, T(181), enter='drop', idle='float', seed=44)
    if t > T(183):
        def rule(b):
            d = ImageDraw.Draw(b); d.rounded_rectangle((150, 560, 880, 900), radius=30, fill=(14, 30, 60), outline=Y.WHITE, width=4)
            d.text((CX, 640), 'SE LE BANDE', font=Y.F(Y.BIG, 80), fill=Y.WHITE, anchor='mm')
            if t > T(186): d.text((CX, 760), 'SI APRONO', font=Y.F(Y.BIG, 110), fill=Y.GOLD, anchor='mm')
            if t > T(186):
                a = Y.ease((t - T(186)) / 0.5); Y.arrow(d, CX - 40, 845, CX - 40 - 200 * a, 845, a, Y.GOLD, 6, 1); Y.arrow(d, CX + 40, 845, CX + 40 + 200 * a, 845, a, Y.GOLD, 6, 2)
        img = SP(img, rule, t, T(183), enter='rise', idle='float', seed=45)
    if t > T(188): img = SP(img, lambda b: Y.stamp(b, 'NON OPERI CONTRO', (CX, 1120), 96, Y.RED, -4), t, T(188), enter='stamp', idle='wobble', seed=46, dur=0.3, amp=0.4)
    img = Y.camera(img, t, T(181), punches=[T(182), T(184), T(187), T(189)], shakes=[T(189)], push=0.03)
    return Y.color_flash(img, t, [T(182)], Y.GREEN, 0.12, 0.22), True
ev(T(164), 'swipe', 0.6); ev(T(166), 'pop', 0.5); ev(T(168), 'boom', 0.35); [ev(T(169) + k * (T(180) - T(169)) / 8, 'tick', 0.35) for k in range(8)]; ev(T(170), 'stamp', 0.6); ev(T(175), 'alert', 0.4)
ev(T(181), 'swipe', 0.6); ev(T(182), 'ding', 0.6); ev(T(183), 'pop', 0.6); ev(T(186), 'whoosh', 0.5); ev(T(188), 'stamp', 0.8)

# 9 CTA NOTTE (+ SALVALO)
CTA_T = [T(197), T(198), T(202), T(205)]
def s9(t):
    img = Y.night_bg(t); img = Y.dust(img, t, 50, 17, Y.GOLD, 55)
    img = SP(img, lambda b: title(b, [('se ti è stata', 'serif', 80, Y.WHITE), ('UTILE', 'big', 110, Y.GOLD)], 230), t, T(191), enter='drop', idle='float', seed=49)
    if t > T(196): img = SP(img, lambda b: Y.pill(ImageDraw.Draw(b), 'SALVALO', (CX, 345), Y.GOLD, 46, filled=True) or b, t, T(196), enter='stamp', idle='breathe', seed=50, dur=0.3)
    img = Y.cta_four(img, t, CTA_T, 'CHECKLIST', y0=560)
    return Y.camera(img, t, CUTS[8], punches=[T(196)] + CTA_T, push=0.03), True
ev(T(191), 'pop'); ev(T(195), 'pop_hi', 0.5); ev(T(196), 'stamp', 0.6); ev(CTA_T[0], 'pop'); ev(CTA_T[1], 'pop_hi'); ev(CTA_T[1] + 0.05, 'bubble', 0.6); ev(CTA_T[2], 'bubble'); ev(T(203), 'pop', 0.6); ev(CTA_T[3], 'swoosh_up'); ev(CTA_T[3] + 0.1, 'coin')

# 10 INVITO IN PRIVATO
def bubble_icon(d, cx, cy, s, col):
    d.rounded_rectangle((cx - s, cy - s * 0.7, cx + s, cy + s * 0.55), radius=int(s * 0.35), outline=col, width=10)
    d.polygon([(cx - s * 0.45, cy + s * 0.5), (cx - s * 0.75, cy + s * 0.95), (cx - s * 0.1, cy + s * 0.5)], fill=col)
    for k in (-1, 0, 1): d.ellipse((cx + k * s * 0.45 - 12, cy - 12 - s * 0.08, cx + k * s * 0.45 + 12, cy + 12 - s * 0.08), fill=col)
def link_icon(d, cx, cy, s, col):
    for dx in (-0.35, 0.35): d.rounded_rectangle((cx + dx * s - s * 0.45, cy - s * 0.22, cx + dx * s + s * 0.45, cy + s * 0.22), radius=int(s * 0.22), outline=col, width=10)
def s10(t):
    img = Y.night_bg(t); img = Y.light_beams(img, t); img = Y.dust(img, t, 40, 23, Y.GOLD, 45)
    img = SP(img, lambda b: title(b, [('se vuoi più', 'serif', 76, Y.WHITE), ('INFORMAZIONI', 'big', 104, Y.GOLD)], 330), t, T(206), enter='drop', idle='float', seed=47)
    if t > T(210):
        img = SP(img, lambda b: bubble_icon(ImageDraw.Draw(b), CX, 620, 130, Y.WHITE) or b, t, T(210), enter='pop', idle='float', seed=48)
        img = SP(img, lambda b: big(b, 'SCRIVIMI IN PRIVATO', (CX, 860), 92, Y.WHITE), t, T(210) + 0.1, enter='stamp', idle='breathe', seed=49, dur=0.3)
    if not TIKTOK and t > T(213):
        img = SP(img, lambda b: title(b, [('o', 'serif', 70, Y.WHITE)], 1010), t, T(213), enter='pop', idle='float', seed=50)
        img = SP(img, lambda b: link_icon(ImageDraw.Draw(b), CX, 1160, 120, Y.GOLD) or b, t, T(216), enter='pop', idle='float', seed=51)
        img = SP(img, lambda b: big(b, 'CLICCA IL LINK IN BIO', (CX, 1330), 88, Y.GOLD), t, T(214), enter='stamp', idle='breathe', seed=52, dur=0.3)
    img = Y.camera(img, t, CUTS[9], punches=[T(209), T(210), T(216)], push=0.03)
    return Y.color_flash(img, t, [T(210)], Y.GOLD, 0.1, 0.2), True
ev(T(206), 'pop'); ev(T(209), 'pop_hi', 0.5); ev(T(210), 'bubble'); ev(T(210) + 0.1, 'stamp', 0.6)
if not TIKTOK: ev(T(213), 'pop', 0.5); ev(T(216), 'click', 0.7); ev(T(214), 'stamp', 0.6)

def outro(t):
    c = CUTS[-2]; s = t - c; img = Y.night_bg(t); img = Y.light_beams(img, t); img = Y.dust(img, t, 50, 19, Y.GOLD, 60)
    img = Y.pulse_rings(img, Y.W // 2, 700, s, Y.GOLD, 1.4, 3, 420)
    img = Y.logo_reveal(img, t, c + 0.05, Y.W // 2, 700, 400)
    img = Y.telegram_cta(img, t, c + 1.2, 1150, line='' if TIKTOK else 'CERCAMI SU TELEGRAM')
    img = Y.camera(img, t, c, punches=[c + 0.6, c + 1.75], shakes=[c + 1.75], push=0.05)
    return Y.flash(img, t, [c], 0.18), True
c = CUTS[-2]
ev(c, 'boom', 0.8); ev(c + 0.05, 'whoosh', 0.8); ev(c + 0.6, 'trin', 0.8); ev(c + 0.75, 'swoosh_up', 0.5); ev(c + 1.2, 'whoosh', 0.9); ev(c + 1.45, 'pop'); ev(c + 1.75, 'stamp', 0.7); ev(c + 1.8, 'coin')
for c in CUTS[1:-1]: ev(c - 0.15, 'whoosh', 0.9)

SC = [s1, s2, s3, s4, s5, s6, s7, s8, s9, s10]
def scene(t):
    for i in range(len(SC)):
        if CUTS[i] <= t < CUTS[i + 1]: return SC[i](t)
    return outro(t)
def frame(t):
    img, dark = scene(t)
    for i, c in enumerate(CUTS[1:-1]):
        if c <= t < c + TD and i < len(TRANS):
            prev, _ = scene(c - 0.01); p = (t - c) / TD
            img = {'whip': lambda: Y.whip(prev, img, p, 1), 'whip_v': lambda: Y.whip_v(prev, img, p, 1), 'blur': lambda: Y.blur_cross(prev, img, p), 'zoom': lambda: Y.zoom_through(prev, img, p), 'wipe': lambda: Y.circle_wipe(prev, img, p), 'tear': lambda: Y.tear_wipe(prev, img, p)}[TRANS[i]]()
    img = Y.captions_pop(img, t, WORDS, G, KEYS, dark, end=CUTS[8] - 0.05)
    Y.disclaimer(ImageDraw.Draw(img), dark)
    return img
def _f(i): return frame(i / Y.FPS).tobytes()
def enc(out, n0, n1):
    from multiprocessing import Pool
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{Y.W}x{Y.H}', '-r', str(Y.FPS), '-i', '-',
                          '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '18', '-preset', 'medium', out], stdin=subprocess.PIPE)
    with Pool(4) as pool:
        for b in pool.imap(_f, range(n0, n1), chunksize=4): p.stdin.write(b)
    p.stdin.close(); p.wait()
NAME = 'yardfx_strategia12_bollinger'
if __name__ == '__main__':
    m = sys.argv[1]; tag = 'tt' if TIKTOK else 'ig'
    if m == 'preview':
        Y.contact_sheet(frame, [float(x) for x in sys.argv[2:]], os.path.join(D, 'preview.png'), w=int(os.environ.get('PW', '180')))
    elif m == 'main':
        enc(os.path.join(D, 'main.mp4'), 0, int(CUTS[9] * Y.FPS))
    elif m == 'tail':
        enc(os.path.join(D, f'tail_{tag}.mp4'), int(CUTS[9] * Y.FPS), int(DUR * Y.FPS))
    elif m == 'mix':
        S.music_synth(os.path.join(D, f'base_{tag}.wav'), DUR)
        v = os.path.join(D, 'voce.mp3')
        if TIKTOK:
            v = os.path.join(D, 'voce_tt.wav'); Y.cut_voice(os.path.join(D, 'voce.mp3'), WORDS, LAST_TT, v)
        a = S.mix(os.path.join(D, f'audio_{tag}.m4a'), DUR, voce=v, musica=os.path.join(D, f'base_{tag}.wav'), eventi=EV, music_db=-17)
        lst = os.path.join(D, f'list_{tag}.txt'); open(lst, 'w').write(f"file 'main.mp4'\nfile 'tail_{tag}.mp4'\n")
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-i', a, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'copy', '-shortest', '-movflags', '+faststart',
                        os.path.join(D, f'{NAME}_{"tiktok" if TIKTOK else "instagram"}.mp4')], check=True)
        print('ok', DUR, len(EV))
