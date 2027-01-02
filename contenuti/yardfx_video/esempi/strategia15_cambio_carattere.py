"""Strategia base #15: cambio di carattere e ritorno al 50% (mar 5/1/2027 ore 10:00). Nata dalla regola 1 del 2027 (aspetto la conferma).
Pronuncia: «cambio di carattere», mai «change of character». Obiettivo il doppio dello stop, come le strategie precedenti.
1 HOOK      NOTTE      T0   IL TREND CAMBIA FACCIA · NON ENTRO SUBITO · 50% a metà
2 INTRO     POSTER     T16  STRATEGIA BASE #15 · COMPRARE / VENDERE / L'ERRORE DI ENTRARE TROPPO PRESTO
3 COS'È     QUADERNO   T34  massimi sempre più bassi · rompe l'ultimo massimo · CAMBIO DI CARATTERE · 50% della spinta
4 ACQUISTO  TERMINALE  T72  trend scendeva · ULTIMO MASSIMO rotto · 50% · candela verde chiusa · COMPRO · STOP sotto la spinta · OBIETTIVO 2x
5 VENDITA   TERMINALE  T111 tutto al contrario (grafico specchiato) · VENDO · STOP sopra · OBIETTIVO 2x
6 LOOP      NERO-ROSSO T151 C'È UN ERRORE · QUASI TUTTI
7 TRAPPOLA  BLUEPRINT  T159 ENTRO SUBITO in cima · TORNA INDIETRO · STOP LONTANISSIMO · COME EVITARLA: 50% + conferma chiusa
8 RIASSUNTO NOTTE      T193 5 righe · PROVALA IN DEMO
9 CTA T216 (CHECKLIST) · 10 INVITO T235
MUSICA: S.music_piano, music_db -20 (4/1 guitar, 3/1 clock)."""
import sys, os, math, json, subprocess
sys.path.insert(0, '/home/user/bot-telegram/contenuti/yardfx_video'); import yardfx as Y; import suoni as S
from PIL import Image, ImageDraw
D = os.path.dirname(os.path.abspath(__file__))
WORDS = json.load(open(os.path.join(D, 'words.json')))
TIKTOK = os.environ.get('TIKTOK') == '1'
G = Y.make_groups(WORDS)
T = lambda i: WORDS[i][1]
LAST_TT = 241
TT_CUT = (WORDS[LAST_TT][2] + WORDS[LAST_TT + 1][1]) / 2
VEND = (TT_CUT - 0.25) if TIKTOK else WORDS[-1][2]
KEYS = {3, 8, 15, 19, 23, 25, 33, 39, 44, 51, 55, 60, 66, 68, 73, 76, 82, 89, 96, 99, 103, 110, 115, 118, 124, 131, 136, 139, 143, 150, 154, 158, 160, 162, 167, 172, 177, 179, 186, 192, 196, 201, 204, 208, 211, 215}
CUTS = [0, T(16), T(34), T(72), T(111), T(151), T(159), T(193), T(216), T(235), VEND + 0.3]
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

# grafico del trade (acquisto; la vendita è lo specchio verticale): (apertura, chiusura)
PATH = [(126, 121), (121, 116), (116, 119), (119, 113), (113, 109), (109, 112), (112, 104), (104, 98.5),
        (98.5, 105), (105, 113.5), (113.5, 118), (118, 114), (114, 110), (110, 108.3), (108.3, 110.5)]
LASTH, LOW, TOP = 112, 98, 118; MID = (LOW + TOP) / 2; STOP_P = 97; ENTRY = PATH[-1][1]; TGT = ENTRY + 2 * (ENTRY - STOP_P)
def trade_chart(img, t, tA, tB, tLev, t50, tD, tConf, tIn, tStop, tTgt, sell=False):
    box = (150, 450, 930, 1210); d = ImageDraw.Draw(img)
    d.rounded_rectangle(box, radius=22, fill=(16, 18, 24), outline=(70, 70, 80), width=3)
    lo, hi = 93, 140; top, bot = box[1] + 30, box[3] - 30
    Yp = (lambda p: top + (p - lo) / (hi - lo) * (bot - top)) if sell else (lambda p: bot - (p - lo) / (hi - lo) * (bot - top))
    def cnt(a, b, n0, n1):
        if t < a: return n0
        return n0 + min(n1 - n0, int((t - a) / max(0.2, b - a) * (n1 - n0)) + 1)
    k = cnt(tA, tB, 0, 8)
    if t > tLev: k = cnt(tLev, tLev + 0.9, 8, 11)
    if t > t50: k = cnt(t50, tD, 11, 14)
    if t > tConf: k = 15
    X = lambda i: 190 + i * 40
    for i in range(k):
        o, c = PATH[i]; oo, cc = Yp(o), Yp(c); col = Y.GREEN if (c > o) != sell else Y.RED
        if i == 14:
            a = E((t - tConf) / 0.35); mid = (oo + cc) / 2; half = abs(oo - cc) / 2 * a
            d.line([(X(i), mid - half - 14 * a), (X(i), mid + half + 14 * a)], fill=col, width=5); d.rectangle((X(i) - 13, mid - half, X(i) + 13, mid + half), fill=col)
            if a > 0.9: d.rounded_rectangle((X(i) - 28, min(oo, cc) - 30, X(i) + 28, max(oo, cc) + 30), radius=12, outline=Y.GOLD, width=4)
        else:
            d.line([(X(i), min(oo, cc) - 12), (X(i), max(oo, cc) + 12)], fill=col, width=4); d.rectangle((X(i) - 12, min(oo, cc), X(i) + 12, max(oo, cc)), fill=col)
    if t > tLev:
        y = Yp(LASTH); a = E((t - tLev) / 0.5)
        for xx in range(X(5), int(X(5) + (905 - X(5)) * a), 26): d.line([(xx, y), (xx + 14, y)], fill=Y.ICE, width=4)
        if t < tIn: d.text((905, y + (30 if sell else -30)), 'ULTIMO MINIMO' if sell else 'ULTIMO MASSIMO', font=Y.F(Y.BIG, 32), fill=Y.ICE, anchor='rm')
    if t > tLev + 1.0:
        a = E((t - tLev - 1.0) / 0.4); y = Yp(LASTH)
        Y.circle(d, X(9), y, 34, 34, a, Y.GOLD, 5, 3)
    if t > t50:
        y = Yp(MID); a = E((t - t50) / 0.5)
        d.line([(X(8), y), (X(8) + (905 - X(8)) * a, y)], fill=Y.GOLD, width=5)
        d.rounded_rectangle((X(8) - 110, y - 26, X(8) - 20, y + 26), radius=10, fill=Y.GOLD); d.text((X(8) - 65, y), '50%', font=Y.F(Y.BIG, 38), fill=Y.DARK, anchor='mm')
    if t > tIn:
        y = Yp(ENTRY); d.line([(X(14) + 20, y), (910, y)], fill=Y.WHITE, width=4)
        d.rounded_rectangle((X(14) + 30, y - 30, X(14) + 175, y + 30), radius=28, fill=Y.RED if sell else Y.GREEN)
        d.text((X(14) + 102, y), 'VENDO' if sell else 'COMPRO', font=Y.F(Y.BIG, 36), fill=(255, 255, 255), anchor='mm')
    if t > tStop:
        y = Yp(STOP_P); d.line([(X(6), y), (910, y)], fill=Y.RED, width=5)
        d.text((905, y + (-26 if sell else 26)), 'STOP', font=Y.F(Y.BIG, 34), fill=Y.RED, anchor='rm')
    if t > tTgt:
        y = Yp(TGT); d.line([(X(6), y), (910, y)], fill=Y.GREEN, width=5)
        d.text((905, y + (26 if sell else -26)), 'OBIETTIVO', font=Y.F(Y.BIG, 36), fill=Y.GREEN, anchor='rm')
    return img

# 1 HOOK
def s1(t):
    img = Y.night_bg(t); img = Y.dust(img, t, 60, 3, Y.GOLD, 70)
    img = SP(img, lambda b: big(b, 'IL TREND CAMBIA FACCIA', (CX, 300), 76, Y.WHITE), t, -0.3, enter='drop', idle='float', seed=1)
    d = ImageDraw.Draw(img)
    pts = [(200, 430), (300, 620), (370, 540), (470, 760), (540, 680), (630, 860), (800, 470)]
    Y.stroke(d, pts[:max(2, int(len(pts) * E(t / 1.4)) + 1)], 1, Y.RED, 9, seed=2)
    if t > 1.2: Y.stroke(d, [(630, 860), (800, 470)], E((t - 1.2) / 0.4), Y.GREEN, 11, seed=3)
    if t > T(6): img = SP(img, lambda b: Y.pill(ImageDraw.Draw(b), 'NON ENTRO SUBITO', (CX, 980), Y.RED, 60, filled=True) or b, t, T(6), enter='pop', idle='breathe', seed=3)
    if t > T(9): img = SP(img, lambda b: big(b, 'ASPETTO CHE TORNI', (CX, 1110), 74, Y.WHITE), t, T(9), enter='rise', idle='float', seed=4)
    if t > T(14): img = SP(img, lambda b: Y.stamp(b, 'A METÀ · 50%', (CX, 1260), 120, Y.GOLD, -5), t, T(14), enter='stamp', idle='wobble', seed=5, dur=0.3, amp=0.4)
    img = Y.camera(img, t, 0, punches=[1.3, T(8), T(15)], shakes=[T(15)])
    return Y.color_flash(img, t, [T(14)], Y.GOLD, 0.12, 0.22), True
ev(0, 'boom', 0.5); ev(0.05, 'whoosh', 0.4); ev(1.2, 'swoosh_up', 0.6); ev(T(6), 'pop', 0.6); ev(T(9), 'swoosh_up', 0.4); ev(T(14), 'stamp', 0.8)

# 2 INTRO
def s2(t):
    img = Y.poster_bg(t)
    img = SP(img, lambda b: (big(b, 'STRATEGIA BASE', (CX, 330), 84, INK), big(b, '#15', (CX, 460), 170, Y.GOLDK))[0] or b, t, T(16), enter='drop', idle='float', seed=4)
    for k, (s_, tt, col) in enumerate([('QUANDO COMPRARE', T(22), Y.GREEN_K), ('QUANDO VENDERE', T(24), Y.RED), ("L'ERRORE: ENTRARE TROPPO PRESTO", T(27), INK)]):
        if t > tt: img = SP(img, lambda b, s_=s_, k=k, col=col: card(b, (150, 620 + k * 160, 930, 750 + k * 160), (255, 255, 255), col, s_, 52 if k < 2 else 42, col), t, tt, enter='rise', idle='float', seed=5 + k)
    img = Y.camera(img, t, CUTS[1], punches=[T(19), T(23), T(25), T(33)], push=0.03)
    return img, False
ev(T(16), 'click', 0.6); ev(T(19), 'stamp', 0.5); ev(T(22), 'swoosh_up', 0.4); ev(T(24), 'swoosh_up', 0.4); ev(T(27), 'alert', 0.4)

# 3 COS'È (quaderno)
QP = [(170, 460), (270, 680), (340, 590), (450, 820), (520, 730), (620, 960), (760, 640)]
def s3(t):
    img = Y.grid_paper()
    img = SP(img, lambda b: head(b, 1, 'IL CAMBIO DI CARATTERE', dark=False, size=66), t, T(34), enter='left', idle='float', seed=8)
    d = ImageDraw.Draw(img)
    if t > T(40):
        a = E((t - T(40)) / max(0.5, T(51) - T(40))); n = 2 + int(4 * a)
        Y.stroke(d, QP[:min(6, n)], 1, INK, 8, seed=5)
        for (x, y) in (QP[2], QP[4]):
            if t > T(48): d.ellipse((x - 10, y - 10, x + 10, y + 10), fill=Y.RED)
    if t > T(48): Y.hand(d, 'massimi sempre più bassi', (CX, 1110), 50, (40, 90, 170), E((t - T(48)) / 0.8))
    if t > T(53):
        Y.stroke(d, [QP[5], QP[6]], E((t - T(53)) / 0.5), Y.GREEN_K, 10, seed=6)
        for xx in range(520, 880, 24): d.line([(xx, 730), (xx + 12, 730)], fill=(40, 90, 170), width=4)
        d.text((905, 765), 'ULTIMO MASSIMO', font=Y.F(Y.BIG, 26), fill=(40, 90, 170), anchor='rm')
    if t > T(55): Y.circle(d, 721, 730, 40, 40, E((t - T(55)) / 0.4), Y.RED, 5, 7)
    if t > T(57): img = SP(img, lambda b: Y.stamp(b, 'CAMBIO DI CARATTERE', (CX, 1230), 80, Y.RED, -4), t, T(57), enter='stamp', idle='wobble', seed=9, dur=0.3, amp=0.4)
    d = ImageDraw.Draw(img)
    if t > T(62):
        a = E((t - T(62)) / 0.5); d.line([(620, 800), (620 + 280 * a, 800)], fill=Y.GOLDK, width=6)
        d.line([(900, 640), (900, 960)], fill=Y.GOLDK, width=3)
        d.text((915, 800), '50%', font=Y.F(Y.BIG, 44), fill=Y.GOLDK, anchor='lm') if a > 0.9 else None
    if t > T(66): img = SP(img, lambda b: Y.pill(ImageDraw.Draw(b), 'IL 50% DELLA SPINTA', (CX, 1350), Y.GOLDK, 50, filled=True) or b, t, T(66), enter='pop', idle='breathe', seed=10)
    img = Y.camera(img, t, CUTS[2], punches=[T(39), T(44), T(51), T(55), T(60), T(66), T(68)], push=0.03)
    return img, False
ev(T(34), 'click', 0.6); ev(T(40), 'swoosh_up', 0.4); ev(T(48), 'pop', 0.4); ev(T(53), 'swoosh_up', 0.5); ev(T(55), 'pop_hi', 0.5); ev(T(57), 'stamp', 0.8); ev(T(62), 'whoosh', 0.4); ev(T(66), 'ding', 0.5)

# 4 ACQUISTO
def s4(t):
    img = Y.term_bg(); img = Y.dust(img, t, 20, 5, Y.GREEN, 20)
    img = SP(img, lambda b: (card(b, (150, 250, 600, 350), (10, 50, 30), Y.GREEN, 'PER COMPRARE', 54, Y.GREEN)), t, T(72), enter='left', idle='float', seed=11)
    if t > T(75): img = SP(img, lambda b: Y.pill(ImageDraw.Draw(b), 'PRIMA SCENDEVA', (770, 300), Y.RED, 42, filled=True) or b, t, T(75), enter='pop', idle='breathe', seed=12)
    img = trade_chart(img, t, T(74), T(79), T(80), T(83), T(91), T(93), T(97), T(100), T(106))
    if t > T(93): img = SP(img, lambda b: (big(b, 'CANDELA VERDE CHIUSA SUL 50%', (CX, 1290), 54, Y.GREEN), big(b, 'STOP SOTTO LA SPINTA · OBIETTIVO IL DOPPIO', (CX, 1370), 40, Y.WHITE) if t > T(106) else None)[0], t, T(93), enter='rise', idle='float', seed=14)
    img = Y.camera(img, t, CUTS[3], punches=[T(73), T(76), T(82), T(89), T(96), T(99), T(103), T(110)], push=0.03)
    return img, True
ev(T(72), 'swipe', 0.6); ev(T(74), 'swoosh_up', 0.3); ev(T(75), 'pop', 0.5); ev(T(80), 'click', 0.4); ev(T(81), 'pop_hi', 0.5); ev(T(83), 'whoosh', 0.3); ev(T(93), 'stamp', 0.6); ev(T(97), 'ding', 0.5); ev(T(100), 'alert', 0.4); ev(T(106), 'coin', 0.5)

# 5 VENDITA
def s5(t):
    img = Y.term_bg(); img = Y.dust(img, t, 20, 7, Y.RED, 20)
    img = SP(img, lambda b: (card(b, (150, 250, 600, 350), (60, 14, 14), Y.RED, 'PER VENDERE', 54, Y.RED)), t, T(111), enter='left', idle='float', seed=15)
    if t > T(116): img = SP(img, lambda b: Y.pill(ImageDraw.Draw(b), 'PRIMA SALIVA', (770, 300), Y.GREEN, 42, filled=True) or b, t, T(116), enter='pop', idle='breathe', seed=16)
    img = trade_chart(img, t, T(112), T(118), T(122), T(125), T(131), T(133), T(137), T(140), T(146), sell=True)
    if t > T(133): img = SP(img, lambda b: (big(b, 'CANDELA ROSSA CHIUSA SUL 50%', (CX, 1290), 54, Y.RED), big(b, 'STOP SOPRA LA SPINTA · OBIETTIVO IL DOPPIO', (CX, 1370), 40, Y.WHITE) if t > T(146) else None)[0], t, T(133), enter='rise', idle='float', seed=18)
    img = Y.camera(img, t, CUTS[4], punches=[T(115), T(118), T(124), T(131), T(136), T(139), T(143), T(150)], push=0.03)
    return img, True
ev(T(111), 'swipe', 0.6); ev(T(112), 'swoosh_up', 0.3); ev(T(116), 'pop', 0.5); ev(T(122), 'click', 0.4); ev(T(123), 'pop_hi', 0.5); ev(T(125), 'whoosh', 0.3); ev(T(133), 'stamp', 0.6); ev(T(137), 'ding', 0.5); ev(T(140), 'alert', 0.4); ev(T(146), 'coin', 0.5)

# 6 LOOP
def s6(t):
    img = Y.red_silhouette_bg(t)
    img = SP(img, lambda b: title(b, [("c'è un", 'serif', 90, Y.WHITE), ('ERRORE', 'big', 140, Y.WHITE)], 640), t, T(151), enter='drop', idle='float', seed=19)
    if t > T(155): img = Y.letter_rise(img, 'LO FANNO QUASI TUTTI', (CX, 860), 96, Y.RED, t, T(155))
    img = Y.camera(img, t, CUTS[5], punches=[T(154), T(158)], shakes=[T(158)])
    return Y.color_flash(img, t, [T(158)], Y.RED, 0.12, 0.22), True
ev(T(151), 'riser', 0.3); ev(T(154), 'pop', 0.5); ev(T(155), 'boom', 0.4)

# 7 TRAPPOLA + come evitarla
def s7(t):
    img = Y.blueprint_bg(t)
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((150, 300, 930, 860), radius=22, fill=(14, 22, 44), outline=(70, 90, 130), width=3)
    pts = [(190, 420), (290, 620), (360, 560), (460, 790), (600, 430)]
    Y.stroke(d, pts, 1, Y.WHITE, 7, seed=8)
    if t > T(161):
        d.rounded_rectangle((440, 350, 640, 405), radius=26, fill=Y.RED); d.text((540, 378), 'ENTRO SUBITO', font=Y.F(Y.BIG, 34), fill=(255, 255, 255), anchor='mm')
    if t > T(168): Y.dashed_arrow(d, 600, 430, 760, 640, E((t - T(168)) / 0.5), Y.RED, 5, 16)
    if t > T(170): d.text((905, 690), 'TORNA INDIETRO', font=Y.F(Y.BIG, 36), fill=Y.RED, anchor='rm')
    if t > T(174):
        a = E((t - T(174)) / 0.4); d.line([(180, 810), (180 + 720 * a, 810)], fill=Y.RED, width=5)
        d.text((845, 770), 'STOP', font=Y.F(Y.BIG, 34), fill=Y.RED, anchor='rm')
    if t > T(176): img = SP(img, lambda b: big(b, 'STOP LONTANISSIMO', (CX, 940), 76, Y.GOLD), t, T(176), enter='rise', idle='float', seed=21)
    if t > T(160): img = SP(img, lambda b: Y.stamp(b, 'TRAPPOLA', (CX, 240), 100, Y.RED, -5), t, T(160), enter='stamp', idle='wobble', seed=20, dur=0.3, amp=0.4)
    if t > T(178):
        img = SP(img, lambda b: card(b, (150, 1030, 930, 1130), (10, 50, 30), Y.GREEN, 'COME EVITARLA', 58, Y.GREEN), t, T(178), enter='pop', idle='float', seed=22)
        if t > T(180): img = SP(img, lambda b: big(b, 'ASPETTA IL RITORNO AL 50%', (CX, 1220), 58, Y.WHITE), t, T(180), enter='rise', idle='float', seed=23)
        if t > T(187): img = SP(img, lambda b: big(b, 'E LA CANDELA DI CONFERMA CHIUSA', (CX, 1310), 52, Y.GOLD), t, T(187), enter='rise', idle='float', seed=24)
    img = Y.camera(img, t, CUTS[6], punches=[T(160), T(162), T(167), T(172), T(177), T(179), T(186), T(192)], shakes=[T(160)], push=0.03)
    return Y.color_flash(img, t, [T(160)], Y.RED, 0.1, 0.2), True
ev(T(159), 'swipe', 0.5); ev(T(160), 'stamp', 0.9); ev(T(161), 'pop', 0.4); ev(T(168), 'whoosh', 0.4); ev(T(174), 'alert', 0.5); ev(T(176), 'glitch', 0.4); ev(T(178), 'ding', 0.6); ev(T(180), 'pop', 0.4); ev(T(187), 'pop', 0.4)

# 8 RIASSUNTO
def s8(t):
    img = Y.night_bg(t); img = Y.dust(img, t, 40, 13, Y.GOLD, 45)
    img = SP(img, lambda b: big(b, 'RIASSUNTO', (CX, 250), 90, Y.GOLD), t, T(193), enter='drop', idle='float', seed=25)
    rows = [('1', 'CAMBIO DI CARATTERE', T(194), Y.GOLD), ('2', 'RITORNO AL 50%', T(197), Y.ICE), ('3', 'CANDELA DI CONFERMA', T(202), Y.GREEN), ('4', 'STOP OLTRE LA SPINTA', T(205), Y.RED), ('5', 'OBIETTIVO: IL DOPPIO', T(209), Y.GOLD)]
    img = Y.summary_arrows(img, rows, t, y0=370, gap=125)
    if t > T(212): img = SP(img, lambda b: Y.pill(ImageDraw.Draw(b), 'PROVALA PRIMA IN DEMO', (CX, 1080), Y.GOLD, 56, filled=True) or b, t, T(212), enter='stamp', idle='breathe', seed=26, dur=0.3)
    img = Y.camera(img, t, CUTS[7], punches=[T(194), T(197), T(202), T(205), T(209), T(215)], push=0.03)
    return img, True
ev(T(193), 'whoosh', 0.4); [ev(x, 'swipe', 0.35) for x in (T(194), T(197), T(202), T(205), T(209))]; ev(T(212), 'stamp', 0.6)

# 9 CTA
CTA_T = [T(222), T(223), T(227), T(230)]
def s9(t):
    img = Y.night_bg(t); img = Y.dust(img, t, 50, 17, Y.GOLD, 55)
    img = SP(img, lambda b: title(b, [('se ti è stato', 'serif', 80, Y.WHITE), ('UTILE', 'big', 110, Y.GOLD)], 230), t, T(216), enter='drop', idle='float', seed=46)
    if t > T(221): img = SP(img, lambda b: Y.pill(ImageDraw.Draw(b), 'SALVALO', (CX, 345), Y.GOLD, 46, filled=True) or b, t, T(221), enter='stamp', idle='breathe', seed=47, dur=0.3)
    img = Y.cta_four(img, t, CTA_T, 'CHECKLIST', y0=560)
    return Y.camera(img, t, CUTS[8], punches=[T(221)] + CTA_T, push=0.03), True
ev(T(216), 'pop'); ev(T(220), 'pop_hi', 0.5); ev(T(221), 'stamp', 0.6); ev(CTA_T[0], 'pop'); ev(CTA_T[1], 'pop_hi'); ev(CTA_T[1] + 0.05, 'bubble', 0.6); ev(CTA_T[2], 'bubble'); ev(CTA_T[3], 'swoosh_up'); ev(CTA_T[3] + 0.1, 'coin')

# 9 INVITO IN PRIVATO
def bubble_icon(d, cx, cy, s, col):
    d.rounded_rectangle((cx - s, cy - s * 0.7, cx + s, cy + s * 0.55), radius=int(s * 0.35), outline=col, width=10)
    d.polygon([(cx - s * 0.45, cy + s * 0.5), (cx - s * 0.75, cy + s * 0.95), (cx - s * 0.1, cy + s * 0.5)], fill=col)
    for k in (-1, 0, 1): d.ellipse((cx + k * s * 0.45 - 12, cy - 12 - s * 0.08, cx + k * s * 0.45 + 12, cy + 12 - s * 0.08), fill=col)
def link_icon(d, cx, cy, s, col):
    for dx in (-0.35, 0.35): d.rounded_rectangle((cx + dx * s - s * 0.45, cy - s * 0.22, cx + dx * s + s * 0.45, cy + s * 0.22), radius=int(s * 0.22), outline=col, width=10)
def s10(t):
    img = Y.night_bg(t); img = Y.light_beams(img, t); img = Y.dust(img, t, 40, 23, Y.GOLD, 45)
    img = SP(img, lambda b: title(b, [('se vuoi più', 'serif', 76, Y.WHITE), ('INFORMAZIONI', 'big', 104, Y.GOLD)], 330), t, T(235), enter='drop', idle='float', seed=34)
    if t > T(239):
        img = SP(img, lambda b: bubble_icon(ImageDraw.Draw(b), CX, 620, 130, Y.WHITE) or b, t, T(239), enter='pop', idle='float', seed=35)
        img = SP(img, lambda b: big(b, 'SCRIVIMI IN PRIVATO', (CX, 860), 76, Y.WHITE), t, T(239) + 0.1, enter='stamp', idle='breathe', seed=36, dur=0.3)
    if not TIKTOK and t > T(242):
        img = SP(img, lambda b: title(b, [('o', 'serif', 70, Y.WHITE)], 1010), t, T(242), enter='pop', idle='float', seed=37)
        img = SP(img, lambda b: link_icon(ImageDraw.Draw(b), CX, 1160, 120, Y.GOLD) or b, t, T(245), enter='pop', idle='float', seed=38)
        img = SP(img, lambda b: big(b, 'CLICCA IL LINK IN BIO', (CX, 1330), 76, Y.GOLD), t, T(243), enter='stamp', idle='breathe', seed=39, dur=0.3)
    img = Y.camera(img, t, CUTS[9], punches=[T(238), T(239), T(245)], push=0.03)
    return Y.color_flash(img, t, [T(239)], Y.GOLD, 0.1, 0.2), True
ev(T(235), 'pop'); ev(T(238), 'pop_hi', 0.5); ev(T(239), 'bubble'); ev(T(239) + 0.1, 'stamp', 0.6)
if not TIKTOK: ev(T(242), 'pop', 0.5); ev(T(245), 'click', 0.7); ev(T(243), 'stamp', 0.6)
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
NAME = 'yardfx_strategia15_cambio_carattere_5gen'
if __name__ == '__main__':
    m = sys.argv[1]; tag = 'tt' if TIKTOK else 'ig'
    if m == 'preview':
        Y.contact_sheet(frame, [float(x) for x in sys.argv[2:]], os.path.join(D, 'preview.png'), w=int(os.environ.get('PW','180')))
    elif m == 'main':
        enc(os.path.join(D, 'main.mp4'), 0, int(CUTS[9] * Y.FPS))
    elif m == 'tail':
        enc(os.path.join(D, f'tail_{tag}.mp4'), int(CUTS[9] * Y.FPS), int(DUR * Y.FPS))
    elif m == 'mix':
        S.music_piano(os.path.join(D, f'base_{tag}.wav'), DUR)
        v = os.path.join(D, 'voce.mp3')
        if TIKTOK:
            v = os.path.join(D, 'voce_tt.wav'); Y.cut_voice(os.path.join(D, 'voce.mp3'), WORDS, LAST_TT, v)
        a = S.mix(os.path.join(D, f'audio_{tag}.m4a'), DUR, voce=v, musica=os.path.join(D, f'base_{tag}.wav'), eventi=EV, music_db=-20)
        lst = os.path.join(D, f'list_{tag}.txt'); open(lst, 'w').write(f"file 'main.mp4'\nfile 'tail_{tag}.mp4'\n")
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-i', a, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'copy', '-shortest', '-movflags', '+faststart',
                        os.path.join(D, f'{NAME}_{"tiktok" if TIKTOK else "instagram"}.mp4')], check=True)
        print('ok', DUR, len(EV))
