"""Strategia base #14: la candela engulfing (sab 2/1/2027 ore 10:00). Nata dalla regola 1 del 2027 (aspetto la conferma).
Pronuncia: sempre «una/la engulfing», mai «un'engulfing» (con l'apostrofo il dizionario non la corregge).
1 HOOK      NOTTE      T0   la candela che si mangia quella prima · ENGULFING · SOLO IN UN POSTO PRECISO
2 INTRO     POSTER     T17  STRATEGIA BASE #14 · COMPRARE / VENDERE / L'ERRORE
3 COS'È     QUADERNO   T33  il corpo copre tutto il corpo · ENGULFING VERDE · ENGULFING ROSSA
4 ACQUISTO  TERMINALE  T72  H1 sale · supporto · engulfing verde chiusa · COMPRO · STOP sotto · OBIETTIVO 2x
5 VENDITA   TERMINALE  T109 H1 scende · resistenza · engulfing rossa chiusa · VENDO · STOP sopra · OBIETTIVO 2x
6 LOOP      NERO-ROSSO T144 C'È UN ERRORE · QUASI TUTTI
7 TRAPPOLA  BLUEPRINT  T152 IN MEZZO AL NULLA · TRAPPOLA · COME EVITARLA: livello + candela chiusa
8 RIASSUNTO NOTTE      T183 4 schede · PROVALA IN DEMO
9 CTA T201 (CHECKLIST) · 10 INVITO T220
MUSICA: S.music_cinematic, music_db -20 (1/1 keys, 31/12 synth)."""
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
KEYS = {4, 9, 16, 20, 24, 26, 32, 37, 42, 43, 50, 58, 62, 69, 73, 78, 86, 92, 93, 99, 101, 106, 110, 115, 123, 129, 130, 134, 136, 141, 147, 151, 153, 158, 168, 170, 175, 182, 189, 196, 200}
CUTS = [0, T(17), T(33), T(72), T(109), T(144), T(152), T(183), T(201), T(220), VEND + 0.3]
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

def pair(d, cx, cy, green, a, w=46, s=1.0):
    """coppia rossa+verde (green=True) o verde+rossa: la seconda copre tutto il corpo della prima"""
    c1 = Y.RED if green else Y.GREEN; c2 = Y.GREEN if green else Y.RED
    x1, x2 = cx - 45 * s, cx + 45 * s
    d.line([(x1, cy - 95 * s), (x1, cy + 95 * s)], fill=c1, width=5); d.rectangle((x1 - w / 2 * s, cy - 60 * s, x1 + w / 2 * s, cy + 60 * s), fill=c1)
    if a > 0:
        h = 120 * s * a
        d.line([(x2, cy - 150 * s * a), (x2, cy + 150 * s * a)], fill=c2, width=6); d.rectangle((x2 - (w + 14) / 2 * s, cy - h, x2 + (w + 14) / 2 * s, cy + h), fill=c2)

# grafico del trade: prezzi (o, c); buy = salita, ritorno sul supporto 100, rossa piccola, engulfing verde
BUY = [(96, 100), (100, 104), (104, 108), (108, 112), (112, 115), (115, 112), (112, 108), (108, 104), (104, 101), (101.5, 100.3), (100, 106.5)]
SUP = 99.6
def trade_chart(img, t, t0, tLev, tEng, tIn, tStop, tTgt, sell=False):
    box = (150, 470, 930, 1210); d = ImageDraw.Draw(img)
    d.rounded_rectangle(box, radius=22, fill=(16, 18, 24), outline=(70, 70, 80), width=3)
    lo, hi = 90, 128
    f = (lambda p: 220 - p) if sell else (lambda p: p)
    Yp = lambda p: box[3] - 30 - (f(p) - (220 - hi if sell else lo)) / (hi - lo) * (box[3] - box[1] - 60)
    n_base = len(BUY) - 1
    k = min(n_base, int((t - t0) / max(0.1, (tEng - t0 - 0.3)) * n_base) + 1) if t > t0 else 0
    if t >= tEng: k = len(BUY)
    for i in range(k):
        o, c = BUY[i]; x = 210 + i * 52
        oo, cc = Yp(o), Yp(c); up = (c > o) != sell
        col = Y.GREEN if up else Y.RED
        hh, ll = min(oo, cc) - 14, max(oo, cc) + 14
        if i == len(BUY) - 1:
            a = E((t - tEng) / 0.35); mid = (oo + cc) / 2; half = abs(oo - cc) / 2 * a
            d.line([(x, mid - (half + 14 * a)), (x, mid + half + 14 * a)], fill=col, width=5); d.rectangle((x - 19, mid - half, x + 19, mid + half), fill=col)
            if a > 0.9: d.rounded_rectangle((x - 80, min(oo, cc) - 40, x + 30, max(oo, cc) + 40), radius=14, outline=Y.GOLD, width=4)
        else:
            d.line([(x, hh), (x, ll)], fill=col, width=4); d.rectangle((x - 15, min(oo, cc), x + 15, max(oo, cc) + (2 if abs(oo - cc) < 3 else 0)), fill=col)
    xe = 210 + (len(BUY) - 1) * 52
    if t > tLev:
        y = Yp(SUP); a = E((t - tLev) / 0.5)
        for xx in range(170, int(170 + 740 * a), 28): d.line([(xx, y), (xx + 16, y)], fill=Y.ICE, width=4)
        d.text((180, y + (-32 if sell else 30)), 'RESISTENZA' if sell else 'SUPPORTO', font=Y.F(Y.BIG, 36), fill=Y.ICE, anchor='lm')
    entry = BUY[-1][1]; stop = 98.6; risk = entry - stop; tgt = entry + 2 * risk
    if t > tIn:
        y = Yp(entry); d.line([(xe + 30, y), (910, y)], fill=Y.WHITE, width=4)
        d.rounded_rectangle((xe + 50, y - 32, xe + 250, y + 32), radius=30, fill=Y.RED if sell else Y.GREEN)
        d.text((xe + 150, y), 'VENDO' if sell else 'COMPRO', font=Y.F(Y.BIG, 40), fill=(255, 255, 255), anchor='mm')
    if t > tStop:
        y = Yp(stop); d.line([(xe - 40, y), (910, y)], fill=Y.RED, width=5)
        d.text((905, y + (-26 if sell else 26)), 'STOP', font=Y.F(Y.BIG, 34), fill=Y.RED, anchor='rm')
    if t > tTgt:
        y = Yp(tgt); d.line([(xe - 40, y), (910, y)], fill=Y.GREEN, width=5)
        d.text((905, y + (26 if sell else -26)), 'OBIETTIVO', font=Y.F(Y.BIG, 36), fill=Y.GREEN, anchor='rm')
    return img

# 1 HOOK
def s1(t):
    img = Y.night_bg(t); img = Y.dust(img, t, 60, 3, Y.GOLD, 70)
    d = ImageDraw.Draw(img)
    pair(d, CX, 620, True, E((t - T(3)) / 0.4) if t > T(3) else 0, s=1.4)
    img = SP(img, lambda b: big(b, 'SI MANGIA QUELLA PRIMA', (CX, 300), 70, Y.WHITE), t, T(3), enter='drop', idle='float', seed=1) if t > T(3) else img
    if t > T(8): img = SP(img, lambda b: big(b, 'ENGULFING', (CX, 960), 150, Y.GOLD), t, T(8), enter='stamp', idle='breathe', seed=2, dur=0.3)
    if t > T(11): img = SP(img, lambda b: Y.pill(ImageDraw.Draw(b), 'FUNZIONA SOLO IN UN POSTO', (CX, 1130), Y.RED, 54, filled=True) or b, t, T(11), enter='pop', idle='breathe', seed=3)
    img = Y.camera(img, t, 0, punches=[T(4), T(9), T(16)], shakes=[T(4)])
    return Y.color_flash(img, t, [T(4)], Y.GREEN, 0.12, 0.22), True
ev(0, 'boom', 0.5); ev(0.05, 'whoosh', 0.4); ev(T(3), 'swoosh_up', 0.5); ev(T(4), 'stamp', 0.7); ev(T(8), 'stamp', 0.7); ev(T(11), 'pop', 0.5)

# 2 INTRO
def s2(t):
    img = Y.poster_bg(t)
    img = SP(img, lambda b: (big(b, 'STRATEGIA BASE', (CX, 330), 84, INK), big(b, '#14', (CX, 460), 170, Y.GOLDK))[0] or b, t, T(17), enter='drop', idle='float', seed=4)
    for k, (s_, tt, col) in enumerate([('QUANDO COMPRARE', T(23), Y.GREEN_K), ('QUANDO VENDERE', T(25), Y.RED), ("L'ERRORE CHE LA RENDE INUTILE", T(28), INK)]):
        if t > tt: img = SP(img, lambda b, s_=s_, k=k, col=col: card(b, (150, 620 + k * 160, 930, 750 + k * 160), (255, 255, 255), col, s_, 52 if k < 2 else 44, col), t, tt, enter='rise', idle='float', seed=5 + k)
    img = Y.camera(img, t, CUTS[1], punches=[T(20), T(24), T(26), T(32)], push=0.03)
    return img, False
ev(T(17), 'click', 0.6); ev(T(20), 'stamp', 0.5); ev(T(23), 'swoosh_up', 0.4); ev(T(25), 'swoosh_up', 0.4); ev(T(28), 'alert', 0.4)

# 3 COS'È (quaderno)
def s3(t):
    img = Y.grid_paper()
    img = SP(img, lambda b: head(b, 1, "COS'È", dark=False, size=84), t, T(33), enter='left', idle='float', seed=8)
    d = ImageDraw.Draw(img)
    if t > T(35):
        pair(d, CX, 600, True, E((t - T(37)) / 0.5) if t > T(37) else 0, s=1.2)
        if t > T(42): Y.hand(d, 'il corpo copre tutto il corpo', (CX, 830), 58, (40, 90, 170), E((t - T(42)) / 0.8))
    if t > T(49):
        img = SP(img, lambda b: (pair(ImageDraw.Draw(b), 330, 1070, True, E((t - T(51)) / 0.4) if t > T(51) else 0, s=0.8), ImageDraw.Draw(b).text((330, 1250), 'ENGULFING VERDE', font=Y.F(Y.BIG, 46), fill=Y.GREEN_K, anchor='mm'))[0] or b, t, T(49), enter='pop', idle='float', seed=9)
    if t > T(61):
        img = SP(img, lambda b: (pair(ImageDraw.Draw(b), 750, 1070, False, E((t - T(63)) / 0.4) if t > T(63) else 0, s=0.8), ImageDraw.Draw(b).text((750, 1250), 'ENGULFING ROSSA', font=Y.F(Y.BIG, 46), fill=Y.RED, anchor='mm'))[0] or b, t, T(61), enter='pop', idle='float', seed=10)
    img = Y.camera(img, t, CUTS[2], punches=[T(37), T(42), T(50), T(58), T(62), T(69)], push=0.03)
    return img, False
ev(T(33), 'click', 0.6); ev(T(37), 'swoosh_up', 0.5); ev(T(42), 'whoosh', 0.3); ev(T(49), 'pop', 0.5); ev(T(51), 'swoosh_up', 0.4); ev(T(61), 'pop', 0.5); ev(T(63), 'swoosh_up', 0.4)

# 4 ACQUISTO
def s4(t):
    img = Y.term_bg(); img = Y.dust(img, t, 20, 5, Y.GREEN, 20)
    img = SP(img, lambda b: (card(b, (150, 250, 600, 350), (10, 50, 30), Y.GREEN, 'PER COMPRARE', 54, Y.GREEN)), t, T(72), enter='left', idle='float', seed=11)
    if t > T(75): img = SP(img, lambda b: Y.pill(ImageDraw.Draw(b), 'H1 SALE', (790, 300), Y.GREEN, 48, filled=True) or b, t, T(75), enter='pop', idle='breathe', seed=12)
    if t > T(79): img = SP(img, lambda b: ImageDraw.Draw(b).text((170, 420), 'M15', font=Y.F(Y.BIG, 44), fill=Y.MUTE, anchor='lm') or b, t, T(79), enter='none', idle='float', seed=13)
    img = trade_chart(img, t, T(79), T(85), T(89), T(93), T(98), T(104))
    if t > T(89): img = SP(img, lambda b: (big(b, 'ENGULFING VERDE CHIUSA', (CX, 1290), 60, Y.GREEN), big(b, 'STOP SOTTO · OBIETTIVO IL DOPPIO', (CX, 1370), 46, Y.WHITE) if t > T(104) else None)[0], t, T(89), enter='rise', idle='float', seed=14)
    img = Y.camera(img, t, CUTS[3], punches=[T(73), T(78), T(86), T(92), T(93), T(99), T(106)], push=0.03)
    return img, True
ev(T(72), 'swipe', 0.6); ev(T(75), 'pop', 0.5); ev(T(79), 'swoosh_up', 0.3); ev(T(85), 'click', 0.4); ev(T(89), 'stamp', 0.6); ev(T(93), 'ding', 0.5); ev(T(98), 'alert', 0.4); ev(T(104), 'coin', 0.5)

# 5 VENDITA
def s5(t):
    img = Y.term_bg(); img = Y.dust(img, t, 20, 7, Y.RED, 20)
    img = SP(img, lambda b: (card(b, (150, 250, 600, 350), (60, 14, 14), Y.RED, 'PER VENDERE', 54, Y.RED)), t, T(109), enter='left', idle='float', seed=15)
    if t > T(112): img = SP(img, lambda b: Y.pill(ImageDraw.Draw(b), 'H1 SCENDE', (790, 300), Y.RED, 48, filled=True) or b, t, T(112), enter='pop', idle='breathe', seed=16)
    if t > T(116): img = SP(img, lambda b: ImageDraw.Draw(b).text((170, 420), 'M15', font=Y.F(Y.BIG, 44), fill=Y.MUTE, anchor='lm') or b, t, T(116), enter='none', idle='float', seed=17)
    img = trade_chart(img, t, T(116), T(122), T(126), T(130), T(133), T(139), sell=True)
    if t > T(126): img = SP(img, lambda b: (big(b, 'ENGULFING ROSSA CHIUSA', (CX, 1290), 60, Y.RED), big(b, 'STOP SOPRA · OBIETTIVO IL DOPPIO', (CX, 1370), 46, Y.WHITE) if t > T(139) else None)[0], t, T(126), enter='rise', idle='float', seed=18)
    img = Y.camera(img, t, CUTS[4], punches=[T(110), T(115), T(123), T(129), T(130), T(134), T(141)], push=0.03)
    return img, True
ev(T(109), 'swipe', 0.6); ev(T(112), 'pop', 0.5); ev(T(116), 'swoosh_up', 0.3); ev(T(122), 'click', 0.4); ev(T(126), 'stamp', 0.6); ev(T(130), 'ding', 0.5); ev(T(133), 'alert', 0.4); ev(T(139), 'coin', 0.5)

# 6 LOOP
def s6(t):
    img = Y.red_silhouette_bg(t)
    img = SP(img, lambda b: title(b, [("c'è un", 'serif', 90, Y.WHITE), ('ERRORE', 'big', 140, Y.WHITE)], 640), t, T(144), enter='drop', idle='float', seed=19)
    if t > T(148): img = Y.letter_rise(img, 'LO FANNO QUASI TUTTI', (CX, 860), 96, Y.RED, t, T(148))
    img = Y.camera(img, t, CUTS[5], punches=[T(147), T(151)], shakes=[T(151)])
    return Y.color_flash(img, t, [T(151)], Y.RED, 0.12, 0.22), True
ev(T(144), 'riser', 0.3); ev(T(147), 'pop', 0.5); ev(T(148), 'boom', 0.4)

# 7 TRAPPOLA + come evitarla
def s7(t):
    img = Y.blueprint_bg(t)
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((150, 300, 930, 820), radius=22, fill=(14, 22, 44), outline=(70, 90, 130), width=3)
    vals = [(108, 110), (110, 107), (107, 109), (109, 106), (106, 108), (108, 105), (105, 109), (109, 107), (107, 104), (104.5, 110.5)]
    for i, (o, c) in enumerate(vals):
        x = 210 + i * 75; yo, yc = 560 - (o - 107) * 28, 560 - (c - 107) * 28; col = Y.GREEN if c > o else Y.RED
        d.line([(x, min(yo, yc) - 18), (x, max(yo, yc) + 18)], fill=col, width=4); d.rectangle((x - 17, min(yo, yc), x + 17, max(yo, yc)), fill=col)
    if t > T(154): d.text((CX, 760), 'NESSUN LIVELLO VICINO', font=Y.F(Y.BIG, 44), fill=Y.MUTE, anchor='mm')
    if t > T(153): img = SP(img, lambda b: Y.stamp(b, 'TRAPPOLA', (CX, 560), 120, Y.RED, -7), t, T(153), enter='stamp', idle='wobble', seed=20, dur=0.3, amp=0.4)
    if t > T(156): img = SP(img, lambda b: big(b, 'IN MEZZO AL NULLA', (CX, 920), 80, Y.WHITE), t, T(156), enter='rise', idle='float', seed=21)
    if t > T(169):
        img = SP(img, lambda b: card(b, (150, 1030, 930, 1130), (10, 50, 30), Y.GREEN, 'COME EVITARLA', 58, Y.GREEN), t, T(169), enter='pop', idle='float', seed=22)
        if t > T(172): img = SP(img, lambda b: big(b, 'SOLO SU UN LIVELLO', (CX, 1220), 62, Y.WHITE), t, T(172), enter='rise', idle='float', seed=23)
        if t > T(177): img = SP(img, lambda b: big(b, 'SOLO A CANDELA CHIUSA', (CX, 1310), 62, Y.GOLD), t, T(177), enter='rise', idle='float', seed=24)
    img = Y.camera(img, t, CUTS[6], punches=[T(153), T(158), T(168), T(170), T(175), T(182)], shakes=[T(153)], push=0.03)
    return Y.color_flash(img, t, [T(153)], Y.RED, 0.1, 0.2), True
ev(T(152), 'swipe', 0.5); ev(T(153), 'stamp', 0.9); ev(T(156), 'pop', 0.4); ev(T(166), 'glitch', 0.4); ev(T(169), 'ding', 0.6); ev(T(172), 'pop', 0.4); ev(T(177), 'pop', 0.4)

# 8 RIASSUNTO
def s8(t):
    img = Y.night_bg(t); img = Y.dust(img, t, 40, 13, Y.GOLD, 45)
    img = SP(img, lambda b: big(b, 'RIASSUNTO', (CX, 250), 90, Y.GOLD), t, T(183), enter='drop', idle='float', seed=25)
    rows = [('1', 'TREND SU H1', T(184), Y.GOLD), ('2', 'SU UN LIVELLO', T(187), Y.ICE), ('3', 'ENGULFING CHIUSA', T(188), Y.GREEN), ('4', 'OBIETTIVO: IL DOPPIO DELLO STOP', T(190), Y.RED)]
    img = Y.summary_arrows(img, rows, t, y0=380, gap=135)
    if t > T(197): img = SP(img, lambda b: Y.pill(ImageDraw.Draw(b), 'PROVALA PRIMA IN DEMO', (CX, 1050), Y.GOLD, 56, filled=True) or b, t, T(197), enter='stamp', idle='breathe', seed=26, dur=0.3)
    img = Y.camera(img, t, CUTS[7], punches=[T(184), T(187), T(189), T(196), T(200)], push=0.03)
    return img, True
ev(T(183), 'whoosh', 0.4); [ev(x, 'swipe', 0.35) for x in (T(184), T(187), T(188), T(190))]; ev(T(197), 'stamp', 0.6)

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
NAME = 'yardfx_strategia14_engulfing_2gen'
if __name__ == '__main__':
    m = sys.argv[1]; tag = 'tt' if TIKTOK else 'ig'
    if m == 'preview':
        Y.contact_sheet(frame, [float(x) for x in sys.argv[2:]], os.path.join(D, 'preview.png'), w=int(os.environ.get('PW','180')))
    elif m == 'main':
        enc(os.path.join(D, 'main.mp4'), 0, int(CUTS[9] * Y.FPS))
    elif m == 'tail':
        enc(os.path.join(D, f'tail_{tag}.mp4'), int(CUTS[9] * Y.FPS), int(DUR * Y.FPS))
    elif m == 'mix':
        S.music_cinematic(os.path.join(D, f'base_{tag}.wav'), DUR)
        v = os.path.join(D, 'voce.mp3')
        if TIKTOK:
            v = os.path.join(D, 'voce_tt.wav'); Y.cut_voice(os.path.join(D, 'voce.mp3'), WORDS, LAST_TT, v)
        a = S.mix(os.path.join(D, f'audio_{tag}.m4a'), DUR, voce=v, musica=os.path.join(D, f'base_{tag}.wav'), eventi=EV, music_db=-20)
        lst = os.path.join(D, f'list_{tag}.txt'); open(lst, 'w').write(f"file 'main.mp4'\nfile 'tail_{tag}.mp4'\n")
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-i', a, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'copy', '-shortest', '-movflags', '+faststart',
                        os.path.join(D, f'{NAME}_{"tiktok" if TIKTOK else "instagram"}.mp4')], check=True)
        print('ok', DUR, len(EV))
