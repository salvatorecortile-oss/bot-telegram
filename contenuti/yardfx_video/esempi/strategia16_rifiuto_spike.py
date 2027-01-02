"""Strategia base #16: il rifiuto dello spike (gio 7/1/2027 ore 10:00). Nata dalla regola 1 del 2027 (aspetto la conferma).
Pronuncia: spike -> «spàik» (dizionario). Obiettivo il doppio dello stop, come le strategie precedenti.
1 HOOK      NOTTE      T0   BUCA IL SUPPORTO · TORNA DENTRO · È LÌ CHE ENTRO
2 INTRO     POSTER     T16  STRATEGIA BASE #16 · IL RIFIUTO DELLO SPIKE · COMPRARE / VENDERE / L'ERRORE
3 COS'È     QUADERNO   T38  coda lunga oltre il livello · chiude dentro · RIFIUTATO
4 ACQUISTO  TERMINALE  T69  H1 sale · supporto · spike verde chiuso sopra · COMPRO · STOP sotto la punta · OBIETTIVO 2x
5 VENDITA   TERMINALE  T109 H1 scende · resistenza · spike rosso chiuso sotto · VENDO · STOP sopra la punta · OBIETTIVO 2x
6 LOOP      NERO-ROSSO T143 C'È UN ERRORE · QUASI TUTTI
7 TRAPPOLA  BLUEPRINT  T151 CANDELA ANCORA APERTA · sembra uno spike · chiude fuori: ROTTURA · ASPETTA LA CHIUSURA
8 RIASSUNTO NOTTE      T179 5 righe · PROVALA IN DEMO
9 CTA T201 (CHECKLIST) · 10 INVITO T220
MUSICA: S.music_deep, music_db -20 (6/1 carillon, 5/1 piano)."""
import sys, os, math, json, subprocess
sys.path.insert(0, '/home/user/bot-telegram/contenuti/yardfx_video'); import yardfx as Y; import suoni as S
from PIL import Image, ImageDraw
D = os.path.dirname(os.path.abspath(__file__))
WORDS = json.load(open(os.path.join(D, 'words.json')))
TIKTOK = os.environ.get('TIKTOK') == '1'
G = Y.make_groups(WORDS)
T = lambda i: WORDS[i][1]
LAST_TT = 226
TT_CUT = (WORDS[LAST_TT][2] + WORDS[LAST_TT + 1][1]) / 2
VEND = (TT_CUT - 0.25) if TIKTOK else WORDS[-1][2]
KEYS = {2, 4, 7, 10, 15, 19, 23, 27, 29, 37, 39, 41, 48, 53, 58, 60, 68, 70, 75, 83, 87, 92, 95, 97, 103, 108, 110, 115, 123, 128, 131, 137, 142, 146, 150, 152, 159, 162, 168, 172, 174, 177, 178, 182, 184, 189, 193, 196, 200}
CUTS = [0, T(16), T(38), T(69), T(109), T(143), T(151), T(179), T(201), T(220), VEND + 0.3]
OUT_LEN = 3.8 if TIKTOK else 2.6; DUR = CUTS[-1] + OUT_LEN
TRANS = ['zoom', 'tear', 'whip', 'wipe', 'whip_v', 'blur', 'zoom', 'wipe', 'zoom']
TD = 0.4
EV = []
def ev(t, n, g=1.0): EV.append((round(t, 3), n, g))
SP = Y.sprite; CX = Y.SAFE_CX; INK = Y.INK; E = Y.ease
def big(b, s, xy, size, col, font=Y.BIG): ImageDraw.Draw(b).text(xy, s, font=Y.F(font, size), fill=col, anchor='mm')
def title(b, parts, y, cx=CX): Y.mixed_title(ImageDraw.Draw(b), parts, y, cx=cx)
def card(b, box, fill, line, txt=None, size=60, col=None):
    d = ImageDraw.Draw(b); d.rounded_rectangle(box, radius=22, fill=fill, outline=line, width=5)
    if txt: big(b, txt, ((box[0] + box[2]) / 2, (box[1] + box[3]) / 2), size, col or line)
    return b
def crossed(d, box, a, col=Y.RED): Y.stroke(d, [(box[0], box[1]), (box[0] + (box[2] - box[0]) * a, box[1] + (box[3] - box[1]) * a)], 1, col, 10, seed=4)
def head(b, n, s, dark=True, size=72):
    d = ImageDraw.Draw(b); Y.number_badge(d, n, (175, 290), 1.0, Y.GOLD if dark else Y.GOLDK)
    d.text((245, 290), s, font=Y.F(Y.BIG, size), fill=Y.WHITE if dark else INK, anchor='lm'); return b
def candle(d, x, o, c, h, l, w=34, col=None):
    col = col or (Y.GREEN if c >= o else Y.RED)
    d.line([(x, h), (x, l)], fill=col, width=5); d.rectangle((x - w / 2, min(o, c), x + w / 2, max(o, c) if abs(o - c) > 4 else min(o, c) + 4), fill=col)

def cndl(d, x, o, c, h, l, w, Yp, col):
    d.line([(x, Yp(h)), (x, Yp(l))], fill=col, width=5)
    y1, y2 = sorted((Yp(o), Yp(c))); d.rectangle((x - w / 2, y1, x + w / 2, max(y2, y1 + 4)), fill=col)

# grafico del trade (acquisto; la vendita è lo specchio verticale): (apertura, chiusura, massimo, minimo)
PATH = [(96, 100, 100.8, 95.4), (100, 104, 104.8, 99.4), (104, 108, 108.7, 103.5), (108, 112, 112.8, 107.5), (112, 115, 115.7, 111.5),
        (115, 112, 115.5, 111.4), (112, 108, 112.4, 107.5), (108, 104.5, 108.5, 104), (104.5, 101.6, 105, 101)]
SPK = (101.6, 102.6, 103.2, 96.8); SUP = 100; STOP_P = 96.3; ENTRY = SPK[1]; TGT = ENTRY + 2 * (ENTRY - STOP_P)
def trade_chart(img, t, t0, tLev, tSpk, tIn, tStop, tTgt, sell=False):
    box = (150, 470, 930, 1210); d = ImageDraw.Draw(img)
    d.rounded_rectangle(box, radius=22, fill=(16, 18, 24), outline=(70, 70, 80), width=3)
    lo, hi = 93, 119; top, bot = box[1] + 30, box[3] - 30
    Yp = (lambda p: top + (p - lo) / (hi - lo) * (bot - top)) if sell else (lambda p: bot - (p - lo) / (hi - lo) * (bot - top))
    n = len(PATH); k = min(n, int((t - t0) / max(0.2, tSpk - t0 - 0.3) * n) + 1) if t > t0 else 0
    X = lambda i: 210 + i * 62
    for i in range(k):
        o, c, h, l = PATH[i]; cndl(d, X(i), o, c, h, l, 30, Yp, Y.GREEN if (c > o) != sell else Y.RED)
    if t > tLev:
        y = Yp(SUP); a = E((t - tLev) / 0.5)
        for xx in range(170, int(170 + 740 * a), 28): d.line([(xx, y), (xx + 16, y)], fill=Y.ICE, width=4)
        d.text((400, y + (-32 if sell else 32)), 'RESISTENZA' if sell else 'SUPPORTO', font=Y.F(Y.BIG, 36), fill=Y.ICE, anchor='lm')
    xs = X(n)
    if t > tSpk:
        a = E((t - tSpk) / 0.9); o, c, h, l = SPK
        low = o - (o - l) * min(1, a * 1.6); close = o + (c - o) * max(0, (a - 0.6) / 0.4)
        col = Y.GREEN if not sell else Y.RED
        d.line([(xs, Yp(max(h, close))), (xs, Yp(low))], fill=col, width=5)
        y1, y2 = sorted((Yp(o), Yp(close))); d.rectangle((xs - 17, y1, xs + 17, max(y2, y1 + 4)), fill=col)
        if a >= 1:
            ya, yb = sorted((Yp(h), Yp(l))); d.rounded_rectangle((xs - 34, ya - 14, xs + 34, yb + 14), radius=14, outline=Y.GOLD, width=4)
    if t > tIn:
        y = Yp(ENTRY); d.line([(xs + 30, y), (910, y)], fill=Y.WHITE, width=4)
        d.rounded_rectangle((xs + 45, y - 30, xs + 215, y + 30), radius=28, fill=Y.RED if sell else Y.GREEN)
        d.text((xs + 130, y), 'VENDO' if sell else 'COMPRO', font=Y.F(Y.BIG, 38), fill=(255, 255, 255), anchor='mm')
    if t > tStop:
        y = Yp(STOP_P); d.line([(xs - 60, y), (910, y)], fill=Y.RED, width=5)
        d.text((905, y + (-26 if sell else 26)), 'STOP', font=Y.F(Y.BIG, 34), fill=Y.RED, anchor='rm')
    if t > tTgt:
        y = Yp(TGT); d.line([(xs - 60, y), (910, y)], fill=Y.GREEN, width=5)
        d.text((905, y + (26 if sell else -26)), 'OBIETTIVO', font=Y.F(Y.BIG, 36), fill=Y.GREEN, anchor='rm')
    return img

def big_spike(d, cx, lev_y, a, col=Y.GREEN, ink=Y.WHITE, s=1.0, close_in=True):
    """candela grande: corpo piccolo sopra il livello, coda lunga che scende sotto (a = avanzamento 0..1)"""
    top = lev_y - 170 * s; tail = lev_y + 190 * s * min(1, a * 1.5)
    d.line([(cx, top - 30 * s), (cx, tail)], fill=col, width=int(8 * s))
    if close_in: d.rectangle((cx - 40 * s, top, cx + 40 * s, top + 70 * s), fill=col)
    return tail

# 1 HOOK
def s1(t):
    img = Y.night_bg(t); img = Y.dust(img, t, 60, 3, Y.GOLD, 70)
    d = ImageDraw.Draw(img); ly = 700
    for xx in range(170, 910, 28): d.line([(xx, ly), (xx + 16, ly)], fill=Y.ICE, width=5)
    d.text((180, ly - 34), 'SUPPORTO', font=Y.F(Y.BIG, 40), fill=Y.ICE, anchor='lm')
    a = E(t / max(0.5, T(4)))
    tail = big_spike(d, CX + 120, ly, a, Y.GREEN, s=1.2, close_in=t > T(6))
    if t > T(2): img = SP(img, lambda b: big(b, 'BUCA IL SUPPORTO', (CX, 300), 84, Y.WHITE), t, T(2), enter='drop', idle='float', seed=1)
    if t > T(6): img = SP(img, lambda b: big(b, 'E TORNA DENTRO', (CX, 1050), 96, Y.GREEN), t, T(6), enter='stamp', idle='breathe', seed=2, dur=0.3)
    if t > T(11): img = SP(img, lambda b: Y.stamp(b, "È LÌ CHE ENTRO", (CX, 1220), 110, Y.GOLD, -5), t, T(11), enter='stamp', idle='wobble', seed=3, dur=0.3, amp=0.4)
    img = Y.camera(img, t, 0, punches=[T(2), T(7), T(10), T(15)], shakes=[T(4)])
    return Y.color_flash(img, t, [T(6)], Y.GREEN, 0.12, 0.22), True
ev(0, 'boom', 0.5); ev(0.05, 'whoosh', 0.4); ev(T(2), 'glitch', 0.4); ev(T(6), 'swoosh_up', 0.6); ev(T(7), 'stamp', 0.6); ev(T(11), 'stamp', 0.8)

# 2 INTRO
def s2(t):
    img = Y.poster_bg(t)
    img = SP(img, lambda b: (big(b, 'STRATEGIA BASE', (CX, 310), 84, INK), big(b, '#16', (CX, 440), 170, Y.GOLDK))[0] or b, t, T(16), enter='drop', idle='float', seed=4)
    if t > T(20): img = SP(img, lambda b: title(b, [('il rifiuto dello', 'serif', 64, INK), ('SPIKE', 'big', 100, Y.GOLDK)], 620), t, T(20), enter='rise', idle='float', seed=5)
    for k, (s_, tt, col) in enumerate([('QUANDO COMPRARE', T(26), Y.GREEN_K), ('QUANDO VENDERE', T(28), Y.RED), ("L'ERRORE CHE TI FA PRENDERE LO STOP", T(31), INK)]):
        if t > tt: img = SP(img, lambda b, s_=s_, k=k, col=col: card(b, (150, 750 + k * 150, 930, 870 + k * 150), (255, 255, 255), col, s_, 52 if k < 2 else 40, col), t, tt, enter='rise', idle='float', seed=6 + k)
    img = Y.camera(img, t, CUTS[1], punches=[T(19), T(23), T(27), T(29), T(37)], push=0.03)
    return img, False
ev(T(16), 'click', 0.6); ev(T(19), 'stamp', 0.5); ev(T(20), 'swoosh_up', 0.4); ev(T(26), 'swoosh_up', 0.4); ev(T(28), 'swoosh_up', 0.4); ev(T(31), 'alert', 0.4)

# 3 COS'È (quaderno)
def s3(t):
    img = Y.grid_paper()
    img = SP(img, lambda b: head(b, 1, "COS'È", dark=False, size=84), t, T(38), enter='left', idle='float', seed=8)
    d = ImageDraw.Draw(img); ly = 720
    if t > T(41):
        for xx in range(170, 910, 26): d.line([(xx, ly), (xx + 14, ly)], fill=(40, 90, 170), width=5)
        d.text((180, ly - 30), 'LIVELLO', font=Y.F(Y.BIG, 38), fill=(40, 90, 170), anchor='lm')
        big_spike(d, 560, ly, E((t - T(41)) / 0.8), Y.GREEN_K, s=1.3, close_in=t > T(54))
    if t > T(47): Y.hand(d, 'coda lunga', (760, 880), 54, Y.RED, E((t - T(47)) / 0.6))
    if t > T(50): Y.hand(d, 'esce oltre il livello', (760, 960), 44, INK, E((t - T(50)) / 0.6))
    if t > T(55): Y.hand(d, 'chiude dentro', (760, 560), 54, Y.GREEN_K, E((t - T(55)) / 0.6))
    if t > T(59): img = SP(img, lambda b: big(b, 'LA CODA TI DICE:', (CX, 1120), 64, INK), t, T(59), enter='rise', idle='float', seed=9)
    if t > T(66): img = SP(img, lambda b: Y.stamp(b, 'PREZZO RIFIUTATO', (CX, 1250), 96, Y.RED, -4), t, T(67), enter='stamp', idle='wobble', seed=10, dur=0.3, amp=0.4) if t > T(67) else img
    img = Y.camera(img, t, CUTS[2], punches=[T(41), T(48), T(53), T(58), T(60), T(68)], shakes=[T(68)], push=0.03)
    return Y.color_flash(img, t, [T(67)], Y.RED, 0.1, 0.2), False
ev(T(38), 'click', 0.6); ev(T(41), 'whoosh', 0.5); ev(T(47), 'pop', 0.4); ev(T(50), 'click', 0.3); ev(T(54), 'swoosh_up', 0.5); ev(T(59), 'pop', 0.4); ev(T(67), 'stamp', 0.8)

# 4 ACQUISTO
def s4(t):
    img = Y.term_bg(); img = Y.dust(img, t, 20, 5, Y.GREEN, 20)
    img = SP(img, lambda b: (card(b, (150, 250, 600, 350), (10, 50, 30), Y.GREEN, 'PER COMPRARE', 54, Y.GREEN)), t, T(69), enter='left', idle='float', seed=11)
    if t > T(72): img = SP(img, lambda b: Y.pill(ImageDraw.Draw(b), 'H1 SALE', (790, 300), Y.GREEN, 48, filled=True) or b, t, T(72), enter='pop', idle='breathe', seed=12)
    if t > T(76): img = SP(img, lambda b: ImageDraw.Draw(b).text((170, 420), 'M15', font=Y.F(Y.BIG, 44), fill=Y.MUTE, anchor='lm') or b, t, T(76), enter='none', idle='float', seed=13)
    img = trade_chart(img, t, T(76), T(83), T(84), T(93), T(98), T(104))
    if t > T(89): img = SP(img, lambda b: (big(b, 'CODA SOTTO · CHIUSURA SOPRA', (CX, 1290), 58, Y.GREEN), big(b, 'STOP SOTTO LA PUNTA · OBIETTIVO IL DOPPIO', (CX, 1370), 42, Y.WHITE) if t > T(104) else None)[0], t, T(89), enter='rise', idle='float', seed=14)
    img = Y.camera(img, t, CUTS[3], punches=[T(70), T(75), T(83), T(87), T(92), T(95), T(103), T(108)], push=0.03)
    return img, True
ev(T(69), 'swipe', 0.6); ev(T(72), 'pop', 0.5); ev(T(76), 'swoosh_up', 0.3); ev(T(83), 'click', 0.4); ev(T(84), 'glitch', 0.4); ev(T(89), 'stamp', 0.6); ev(T(93), 'ding', 0.5); ev(T(98), 'alert', 0.4); ev(T(104), 'coin', 0.5)

# 5 VENDITA
def s5(t):
    img = Y.term_bg(); img = Y.dust(img, t, 20, 7, Y.RED, 20)
    img = SP(img, lambda b: (card(b, (150, 250, 600, 350), (60, 14, 14), Y.RED, 'PER VENDERE', 54, Y.RED)), t, T(109), enter='left', idle='float', seed=15)
    if t > T(112): img = SP(img, lambda b: Y.pill(ImageDraw.Draw(b), 'H1 SCENDE', (790, 300), Y.RED, 48, filled=True) or b, t, T(112), enter='pop', idle='breathe', seed=16)
    if t > T(116): img = SP(img, lambda b: ImageDraw.Draw(b).text((170, 420), 'M15', font=Y.F(Y.BIG, 44), fill=Y.MUTE, anchor='lm') or b, t, T(116), enter='none', idle='float', seed=17)
    img = trade_chart(img, t, T(116), T(121), T(122), T(129), T(132), T(138), sell=True)
    if t > T(125): img = SP(img, lambda b: (big(b, 'CODA SOPRA · CHIUSURA SOTTO', (CX, 1290), 58, Y.RED), big(b, 'STOP SOPRA LA PUNTA · OBIETTIVO IL DOPPIO', (CX, 1370), 42, Y.WHITE) if t > T(138) else None)[0], t, T(125), enter='rise', idle='float', seed=18)
    img = Y.camera(img, t, CUTS[4], punches=[T(110), T(115), T(123), T(128), T(131), T(137), T(142)], push=0.03)
    return img, True
ev(T(109), 'swipe', 0.6); ev(T(112), 'pop', 0.5); ev(T(116), 'swoosh_up', 0.3); ev(T(121), 'click', 0.4); ev(T(122), 'glitch', 0.4); ev(T(125), 'stamp', 0.6); ev(T(129), 'ding', 0.5); ev(T(132), 'alert', 0.4); ev(T(138), 'coin', 0.5)

# 6 LOOP
def s6(t):
    img = Y.red_silhouette_bg(t)
    img = SP(img, lambda b: title(b, [("c'è un", 'serif', 90, Y.WHITE), ('ERRORE', 'big', 140, Y.WHITE)], 640), t, T(143), enter='drop', idle='float', seed=19)
    if t > T(147): img = Y.letter_rise(img, 'LO FANNO QUASI TUTTI', (CX, 860), 96, Y.RED, t, T(147))
    img = Y.camera(img, t, CUTS[5], punches=[T(146), T(150)], shakes=[T(150)])
    return Y.color_flash(img, t, [T(150)], Y.RED, 0.12, 0.22), True
ev(T(143), 'riser', 0.3); ev(T(146), 'pop', 0.5); ev(T(147), 'boom', 0.4)

# 7 TRAPPOLA + come evitarla
def s7(t):
    img = Y.blueprint_bg(t)
    d = ImageDraw.Draw(img); ly = 540
    d.rounded_rectangle((150, 300, 930, 860), radius=22, fill=(14, 22, 44), outline=(70, 90, 130), width=3)
    for xx in range(180, 900, 26): d.line([(xx, ly), (xx + 14, ly)], fill=Y.ICE, width=4)
    d.text((190, ly - 28), 'SUPPORTO', font=Y.F(Y.BIG, 34), fill=Y.ICE, anchor='lm')
    cx = 540; top = 400
    # fase 1: candela aperta con coda sotto (sembra uno spike); fase 2: il corpo scende e chiude sotto
    if t > T(152):
        a = E((t - T(152)) / 0.6); d.line([(cx, top), (cx, ly + 200 * a)], fill=Y.MUTE, width=7)
        body_bot = top + 60 if t < T(165) else top + 60 + (ly + 170 - top - 60) * E((t - T(165)) / 0.6)
        col = (150, 150, 160) if t < T(165) else Y.RED
        d.rectangle((cx - 40, top, cx + 40, body_bot), fill=col)
    if t > T(153) and t < T(170): d.text((880, 380), 'CANDELA ANCORA APERTA', font=Y.F(Y.BIG, 36), fill=Y.GOLD, anchor='rm')
    if t > T(160) and t < T(165): d.text((880, 700), 'SEMBRA UNO SPIKE...', font=Y.F(Y.BIG, 40), fill=Y.WHITE, anchor='rm')
    if t > T(153): img = SP(img, lambda b: Y.stamp(b, 'TRAPPOLA', (CX, 215), 90, Y.RED, -4), t, T(152), enter='stamp', idle='wobble', seed=20, dur=0.3, amp=0.4)
    if t > T(166): img = SP(img, lambda b: big(b, 'CHIUDE FUORI: ROTTURA', (CX, 940), 76, Y.RED), t, T(170), enter='stamp', idle='wobble', seed=21, dur=0.3) if t > T(170) else img
    if t > T(173):
        img = SP(img, lambda b: card(b, (150, 1040, 930, 1140), (10, 50, 30), Y.GREEN, 'COME EVITARLA', 58, Y.GREEN), t, T(173), enter='pop', idle='float', seed=22)
        if t > T(175): img = SP(img, lambda b: big(b, 'ASPETTA LA CHIUSURA', (CX, 1240), 70, Y.WHITE), t, T(175), enter='rise', idle='float', seed=23)
        if t > T(178): img = SP(img, lambda b: big(b, 'SEMPRE.', (CX, 1340), 80, Y.GOLD), t, T(178), enter='stamp', idle='breathe', seed=24, dur=0.3)
    img = Y.camera(img, t, CUTS[6], punches=[T(152), T(159), T(162), T(168), T(172), T(174), T(178)], shakes=[T(170)], push=0.03)
    return Y.color_flash(img, t, [T(170)], Y.RED, 0.1, 0.2), True
ev(T(151), 'swipe', 0.5); ev(T(152), 'stamp', 0.9); ev(T(153), 'click', 0.4); ev(T(160), 'pop', 0.4); ev(T(165), 'glitch', 0.4); ev(T(170), 'stamp', 0.8); ev(T(173), 'ding', 0.6); ev(T(175), 'pop', 0.4); ev(T(178), 'stamp', 0.5)

# 8 RIASSUNTO
def s8(t):
    img = Y.night_bg(t); img = Y.dust(img, t, 40, 13, Y.GOLD, 45)
    img = SP(img, lambda b: big(b, 'RIASSUNTO', (CX, 250), 90, Y.GOLD), t, T(179), enter='drop', idle='float', seed=25)
    rows = [('1', 'TREND SU H1 E LIVELLO', T(180), Y.GOLD), ('2', 'CODA OLTRE IL LIVELLO', T(184), Y.ICE), ('3', 'CHIUSURA DENTRO', T(188), Y.GREEN), ('4', 'STOP OLTRE LA CODA', T(190), Y.RED), ('5', 'OBIETTIVO: IL DOPPIO', T(194), Y.GOLD)]
    img = Y.summary_arrows(img, rows, t, y0=370, gap=125)
    if t > T(197): img = SP(img, lambda b: Y.pill(ImageDraw.Draw(b), 'PROVALA PRIMA IN DEMO', (CX, 1080), Y.GOLD, 56, filled=True) or b, t, T(197), enter='stamp', idle='breathe', seed=26, dur=0.3)
    img = Y.camera(img, t, CUTS[7], punches=[T(180), T(184), T(188), T(190), T(194), T(200)], push=0.03)
    return img, True
ev(T(179), 'whoosh', 0.4); [ev(x, 'swipe', 0.35) for x in (T(180), T(184), T(188), T(190), T(194))]; ev(T(197), 'stamp', 0.6)

# 9 CTA
CTA_T = [T(207), T(208), T(212), T(215)]
def s9(t):
    img = Y.night_bg(t); img = Y.dust(img, t, 50, 17, Y.GOLD, 55)
    img = SP(img, lambda b: title(b, [('se ti è stato', 'serif', 80, Y.WHITE), ('UTILE', 'big', 110, Y.GOLD)], 230), t, T(201), enter='drop', idle='float', seed=46)
    if t > T(206): img = SP(img, lambda b: Y.pill(ImageDraw.Draw(b), 'SALVALO', (CX, 345), Y.GOLD, 46, filled=True) or b, t, T(206), enter='stamp', idle='breathe', seed=47, dur=0.3)
    img = Y.cta_four(img, t, CTA_T, 'CHECKLIST', y0=560)
    return Y.camera(img, t, CUTS[8], punches=[T(206)] + CTA_T, push=0.03), True
ev(T(201), 'pop'); ev(T(205), 'pop_hi', 0.5); ev(T(206), 'stamp', 0.6); ev(CTA_T[0], 'pop'); ev(CTA_T[1], 'pop_hi'); ev(CTA_T[1] + 0.05, 'bubble', 0.6); ev(CTA_T[2], 'bubble'); ev(CTA_T[3], 'swoosh_up'); ev(CTA_T[3] + 0.1, 'coin')

# 9 INVITO IN PRIVATO
def bubble_icon(d, cx, cy, s, col):
    d.rounded_rectangle((cx - s, cy - s * 0.7, cx + s, cy + s * 0.55), radius=int(s * 0.35), outline=col, width=10)
    d.polygon([(cx - s * 0.45, cy + s * 0.5), (cx - s * 0.75, cy + s * 0.95), (cx - s * 0.1, cy + s * 0.5)], fill=col)
    for k in (-1, 0, 1): d.ellipse((cx + k * s * 0.45 - 12, cy - 12 - s * 0.08, cx + k * s * 0.45 + 12, cy + 12 - s * 0.08), fill=col)
def link_icon(d, cx, cy, s, col):
    for dx in (-0.35, 0.35): d.rounded_rectangle((cx + dx * s - s * 0.45, cy - s * 0.22, cx + dx * s + s * 0.45, cy + s * 0.22), radius=int(s * 0.22), outline=col, width=10)
def s10(t):
    img = Y.night_bg(t); img = Y.light_beams(img, t); img = Y.dust(img, t, 40, 23, Y.GOLD, 45)
    img = SP(img, lambda b: title(b, [('se vuoi più', 'serif', 76, Y.WHITE), ('INFORMAZIONI', 'big', 104, Y.GOLD)], 330), t, T(220), enter='drop', idle='float', seed=34)
    if t > T(224):
        img = SP(img, lambda b: bubble_icon(ImageDraw.Draw(b), CX, 620, 130, Y.WHITE) or b, t, T(224), enter='pop', idle='float', seed=35)
        img = SP(img, lambda b: big(b, 'SCRIVIMI IN PRIVATO', (CX, 860), 76, Y.WHITE), t, T(224) + 0.1, enter='stamp', idle='breathe', seed=36, dur=0.3)
    if not TIKTOK and t > T(227):
        img = SP(img, lambda b: title(b, [('o', 'serif', 70, Y.WHITE)], 1010), t, T(227), enter='pop', idle='float', seed=37)
        img = SP(img, lambda b: link_icon(ImageDraw.Draw(b), CX, 1160, 120, Y.GOLD) or b, t, T(230), enter='pop', idle='float', seed=38)
        img = SP(img, lambda b: big(b, 'CLICCA IL LINK IN BIO', (CX, 1330), 76, Y.GOLD), t, T(228), enter='stamp', idle='breathe', seed=39, dur=0.3)
    img = Y.camera(img, t, CUTS[9], punches=[T(223), T(224), T(230)], push=0.03)
    return Y.color_flash(img, t, [T(224)], Y.GOLD, 0.1, 0.2), True
ev(T(220), 'pop'); ev(T(223), 'pop_hi', 0.5); ev(T(224), 'bubble'); ev(T(224) + 0.1, 'stamp', 0.6)
if not TIKTOK: ev(T(227), 'pop', 0.5); ev(T(230), 'click', 0.7); ev(T(228), 'stamp', 0.6)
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
NAME = 'yardfx_strategia16_rifiuto_spike_7gen'
if __name__ == '__main__':
    m = sys.argv[1]; tag = 'tt' if TIKTOK else 'ig'
    if m == 'preview':
        Y.contact_sheet(frame, [float(x) for x in sys.argv[2:]], os.path.join(D, 'preview.png'), w=int(os.environ.get('PW','180')))
    elif m == 'main':
        enc(os.path.join(D, 'main.mp4'), 0, int(CUTS[9] * Y.FPS))
    elif m == 'tail':
        enc(os.path.join(D, f'tail_{tag}.mp4'), int(CUTS[9] * Y.FPS), int(DUR * Y.FPS))
    elif m == 'mix':
        S.music_deep(os.path.join(D, f'base_{tag}.wav'), DUR)
        v = os.path.join(D, 'voce.mp3')
        if TIKTOK:
            v = os.path.join(D, 'voce_tt.wav'); Y.cut_voice(os.path.join(D, 'voce.mp3'), WORDS, LAST_TT, v)
        a = S.mix(os.path.join(D, f'audio_{tag}.m4a'), DUR, voce=v, musica=os.path.join(D, f'base_{tag}.wav'), eventi=EV, music_db=-20)
        lst = os.path.join(D, f'list_{tag}.txt'); open(lst, 'w').write(f"file 'main.mp4'\nfile 'tail_{tag}.mp4'\n")
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-i', a, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'copy', '-shortest', '-movflags', '+faststart',
                        os.path.join(D, f'{NAME}_{"tiktok" if TIKTOK else "instagram"}.mp4')], check=True)
        print('ok', DUR, len(EV))
