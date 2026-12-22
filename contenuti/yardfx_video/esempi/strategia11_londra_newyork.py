"""Strategia base #11: Londra o New York? (ven 18/12/2026). Struttura in 8 pezzi + invito in privato.
Esempio didattico: due finestre (ora italiana) Londra 9:00 e New York 14:30-15:30; regola H1 trend + rottura M15 del massimo/minimo della notte,
buy limit / sell limit sul retest, stop oltre l'ultimo minimo/massimo, take profit 2 volte il rischio. Trappola: operare quando il mercato dorme.
1 HOOK   NERO-ORO   T0   STESSA STRATEGIA · ORARIO DIVERSO (orologio) · RISULTATO DIVERSO · conta QUANDO ENTRI
2 INTRO  POSTER     T10  strategia BASE #11 + 11 candeline · LONDRA o NEW YORK? · i miei ORARI · PER COMPRARE / PER VENDERE
3 CORPO  QUADERNO   T27  barra delle ore: DUE FINESTRE ora italiana · LONDRA 9:00 · NEW YORK 14:30-15:30 · ORDINI · le candele si allungano
4 LOOP   NERO-ROSSO T58  ma serve anche UNA REGOLA
5 CORPO  TERMINALE  T63  PER COMPRARE (verde): H1 RIALZISTA · range della NOTTE · M15 chiude sopra · BUY LIMIT · RETEST · STOP LOSS · TAKE PROFIT 2 VOLTE
6 CORPO  PROGETTO   T104 PER VENDERE (rosso) a gesso: H1 RIBASSISTA · chiude sotto il MINIMO · SELL LIMIT · STOP LOSS · TAKE PROFIT · A NEW YORK range della MATTINA
7 LOOP   RAGGI ROSSI T143 e qui c'è la TRAPPOLA
8 CORPO  CREMA      T148 il MERCATO DORME: pausa pranzo 12-14 e sera dopo le 19 (zone rosse) · candele piccole, false rotture, spread · COME EVITARLA ✓✓
9 CTA    NOTTE      T185 4 paletti, commenta CHECKLIST
10 INVITO NOTTE     T200 scrivimi in privato (TikTok) / + link in bio (Instagram) · outro
Base: S.music_minimal (mai usata nelle ultime settimane). Transizioni: tear, blur, whip_v, zoom, wipe, whip, tear, blur, zoom."""
import sys, os, math, json, subprocess
sys.path.insert(0, '/home/user/bot-telegram/contenuti/yardfx_video'); import yardfx as Y; import suoni as S
from PIL import Image, ImageDraw, ImageFilter
D = os.path.dirname(os.path.abspath(__file__))
WORDS = json.load(open(os.path.join(D, 'words.json')))
TIKTOK = os.environ.get('TIKTOK') == '1'
G = Y.make_groups(WORDS)
T = lambda i: WORDS[i][1]
LAST_TT = 206
TT_CUT = (WORDS[LAST_TT][2] + WORDS[LAST_TT + 1][1]) / 2
VEND = (TT_CUT - 0.3 + 0.05) if TIKTOK else WORDS[-1][2]
KEYS = {1, 3, 5, 9, 14, 17, 21, 23, 26, 34, 36, 37, 39, 42, 45, 48, 52, 57, 62, 64, 66, 68, 71, 74, 80, 85, 86, 91, 92, 93, 97, 98, 101, 103, 105, 107, 109,
        112, 119, 120, 123, 124, 128, 129, 132, 137, 140, 147, 152, 154, 156, 158, 164, 165, 166, 168, 169, 171, 173, 176, 177, 180, 182, 184}
CUTS = [0, T(10), T(27), T(58), T(63), T(104), T(143), T(148), T(185), T(200), VEND + 0.3]
OUT_LEN = 3.8 if TIKTOK else 2.6; DUR = CUTS[-1] + OUT_LEN
TRANS = ['tear', 'blur', 'whip_v', 'zoom', 'wipe', 'whip', 'tear', 'blur', 'zoom']
TD = 0.4
EV = []
def ev(t, n, g=1.0): EV.append((round(t, 3), n, g))
SP = Y.sprite; CX = Y.SAFE_CX; INK = Y.INK
def big(b, s, xy, size, col, font=Y.BIG): ImageDraw.Draw(b).text(xy, s, font=Y.F(font, size), fill=col, anchor='mm')
def title(b, parts, y, cx=CX): Y.mixed_title(ImageDraw.Draw(b), parts, y, cx=cx)
def didattico(d, dark=True): d.text((CX, 1500), 'esempio didattico', font=Y.F(Y.SANS, 30), fill=(150, 150, 150) if dark else (120, 112, 100), anchor='mm')
def cs_from(path): return [{'o': o, 'h': h, 'l': l, 'c': c, 'g': c >= o} for o, h, l, c in path]

WORDS[39][0] = '9:00,'

# barra delle ore (ora italiana), 8 -> 21
HX0, HX1 = 150, 880
def hx(h): return HX0 + (h - 8) / 13 * (HX1 - HX0)
def hour_bar(d, y, prog, col, w=6):
    d.line([(HX0, y), (HX0 + (HX1 - HX0) * Y.ease(prog), y)], fill=col, width=w)
def zone(img, h0, h1, y0, y1, prog, col):
    return Y.hatched_zone(img, (hx(h0), y0, hx(h1), y1), prog, col, glow=False)

# 1 HOOK nero-oro
def s1(t):
    img = Y.dark_bg(t, 11); img = Y.light_sweep(img, t + 0.4, 3.0, 200, 28)
    img = SP(img, lambda b: title(b, [('stessa', 'serif', 80, Y.WHITE), ('STRATEGIA', 'big', 120, Y.GOLD)], 330), t, -0.4, enter='drop', idle='float', seed=1)
    if t > T(2):
        img = Y.clock_hands(img, 300, 640, 110, t, Y.GOLD, 0.8)
        img = SP(img, lambda b: (big(b, 'ORARIO', (640, 600), 88, Y.WHITE), big(b, 'DIVERSO', (640, 690), 88, Y.GOLD))[0], t, T(2), enter='right', idle='float', seed=2)
    if t > T(4):
        def res(b):
            d = ImageDraw.Draw(b)
            d.rounded_rectangle((150, 830, 880, 1000), radius=30, fill=(28, 24, 18), outline=Y.GOLD, width=4)
            d.text((CX, 915), 'RISULTATO DIVERSO', font=Y.F(Y.BIG, 84), fill=Y.WHITE, anchor='mm')
        img = SP(img, res, t, T(4), enter='stamp', idle='breathe', seed=3, dur=0.3)
    if t > T(6):
        img = SP(img, lambda b: title(b, [("sull'oro conta", 'serif', 66, Y.WHITE)], 1140), t, T(6), enter='rise', idle='float', seed=4)
    if t > T(8):
        img = SP(img, lambda b: big(b, 'QUANDO ENTRI', (CX, 1290), 118, Y.GOLD), t, T(8), enter='stamp', idle='wobble', seed=5, dur=0.3, amp=0.4)
    img = Y.camera(img, t, 0, punches=[T(2), T(4), T(8)], shakes=[T(8)])
    return Y.color_flash(img, t, [T(8)], Y.GOLD, 0.14, 0.25), True
ev(0, 'boom', 0.6); ev(0.05, 'stamp', 0.5); ev(T(2), 'swipe', 0.6); ev(T(2) + 0.1, 'tick', 0.5); ev(T(4), 'stamp', 0.7); ev(T(6), 'swoosh_up', 0.4); ev(T(8), 'boom', 0.5); ev(T(8) + 0.05, 'stamp', 0.8)

# 2 POSTER: strategia base #11
def s2(t):
    img = Y.poster_bg(t); d = ImageDraw.Draw(img)
    Y.chapter_candles(d, 11, 11, False, '', Y.ease((t - T(10)) / 0.8))
    img = SP(img, lambda b: title(b, [('strategia', 'serif', 76, INK), ('BASE', 'big', 110, INK), ('#11', 'big', 110, Y.GOLDK)], 330), t, T(10), enter='drop', idle='float', seed=6)
    if t > T(14): img = SP(img, lambda b: big(b, 'LONDRA', (CX, 540), 150, INK), t, T(14), enter='left', idle='float', seed=7)
    if t > T(15): img = SP(img, lambda b: title(b, [('o', 'serif', 90, INK)], 680), t, T(15), enter='pop', idle='float', seed=8)
    if t > T(16): img = SP(img, lambda b: big(b, 'NEW YORK?', (CX, 800), 150, Y.GOLDK), t, T(16), enter='right', idle='breathe', seed=9)
    if t > T(18): img = Y.word_stack(img, [('ecco i miei', 'small', T(18)), ('ORARI', 'big', T(21))], CX, 950, t)
    if t > T(22): img = SP(img, lambda b: Y.chip(ImageDraw.Draw(b), 'PER COMPRARE', (150, 1260), True) or b, t, T(22), enter='left', idle='float', seed=10)
    if t > T(25): img = SP(img, lambda b: Y.chip(ImageDraw.Draw(b), 'PER VENDERE', (520, 1260), False) or b, t, T(25), enter='right', idle='float', seed=11)
    img = Y.camera(img, t, CUTS[1], punches=[T(14), T(16), T(21), T(25)], shakes=[T(16)])
    return Y.color_flash(img, t, [T(16)], Y.GOLD, 0.12, 0.22), False
ev(T(10), 'pop', 0.6); [ev(T(10) + k * 0.07, 'tick', 0.25) for k in range(11)]; ev(T(14), 'swipe', 0.6); ev(T(15), 'pop', 0.4); ev(T(16), 'boom', 0.4); ev(T(16) + 0.05, 'stamp', 0.6)
ev(T(18), 'swoosh_up', 0.4); ev(T(21), 'pop_hi'); ev(T(22), 'pop', 0.6); ev(T(25), 'pop', 0.6)

# 3 QUADERNO: le due finestre
SMALL = [(8.5, 18), (10.5, 30), (11.3, 22), (12.3, 14), (13.0, 12), (13.7, 16), (16.3, 34), (17.2, 24), (18.2, 18), (19.4, 10), (20.2, 9)]
TALL = [(9.2, 120), (9.8, 90), (14.75, 150), (15.25, 110)]
def s3(t):
    img = Y.grid_paper(); d = ImageDraw.Draw(img)
    img = SP(img, lambda b: title(b, [('due', 'serif', 80, INK), ('FINESTRE', 'big', 120, Y.GOLDK)], 300), t, T(27), enter='drop', idle='float', seed=12)
    if t > T(35): img = SP(img, lambda b: Y.pill(ImageDraw.Draw(b), 'ORA ITALIANA', (CX, 400), Y.GOLDK, 38, filled=True) or b, t, T(35), enter='pop', idle='float', seed=13)
    yb = 1000; d = ImageDraw.Draw(img)
    hour_bar(d, yb, (t - T(27)) / 0.8, INK)
    if t > T(37): img = zone(img, 9, 10, 560, yb, (t - T(37)) / 0.5, Y.GOLDK)
    if t > T(40): img = zone(img, 14.5, 15.5, 560, yb, (t - T(40)) / 0.5, Y.GOLDK)
    d = ImageDraw.Draw(img)
    if t > T(37):
        img = SP(img, lambda b: (big(b, 'LONDRA', (hx(9.5), 1070), 58, INK, Y.COND), big(b, '9:00', (hx(9.5), 1140), 70, Y.GOLDK))[0], t, T(37), enter='rise', idle='float', seed=14)
    if t > T(41):
        img = SP(img, lambda b: (big(b, 'NEW YORK', (hx(15), 1070), 58, INK, Y.COND), big(b, '14:30-15:30', (hx(15), 1140), 62, Y.GOLDK))[0], t, T(41), enter='rise', idle='float', seed=15)
    d = ImageDraw.Draw(img)
    grow = Y.ease((t - T(55)) / 0.7) if t > T(55) else 0
    if t > T(49):
        for k, (h, ht) in enumerate(SMALL + TALL):
            t0 = T(49) + k * 0.06
            if t < t0: continue
            if k >= len(SMALL): ht = 26 + (ht - 26) * grow
            p = Y.ease((t - t0) / 0.3); x = hx(h); top = yb - 40 - ht * p
            col = Y.GREEN_K if k % 2 == 0 else Y.RED
            d.line([(x, top - 12), (x, yb - 28)], fill=INK, width=3); d.rectangle((x - 13, top, x + 13, yb - 40), fill=col)
    if t > T(52): img = SP(img, lambda b: Y.pill(ImageDraw.Draw(b), 'ORDINI', (hx(12), 640), Y.GOLDK, 40, filled=True) or b, t, T(52), enter='pop', idle='float', seed=16)
    d = ImageDraw.Draw(img)
    if t > T(52):
        a = Y.ease((t - T(52)) / 0.4)
        Y.arrow(d, hx(11.2), 680, hx(9.8), 760, a, INK, 5, 17); Y.arrow(d, hx(12.8), 680, hx(14.3), 760, a, INK, 5, 18)
    if t > T(55): img = SP(img, lambda b: title(b, [('le candele', 'serif', 62, INK), ('SI ALLUNGANO', 'big', 84, Y.GOLDK)], 1330), t, T(55), enter='rise', idle='float', seed=19)
    img = Y.camera(img, t, CUTS[2], punches=[T(37), T(41), T(45), T(48), T(52), T(57)], shakes=[T(57)], push=0.03)
    return Y.color_flash(img, t, [T(57)], Y.GOLD, 0.12, 0.22), False
ev(T(27), 'click', 0.6); ev(T(29), 'whoosh', 0.4); ev(T(35), 'pop_hi', 0.5); ev(T(37), 'swipe', 0.6); ev(T(39), 'ding', 0.5); ev(T(40), 'swipe', 0.6); ev(T(45), 'ding', 0.5); ev(T(48), 'ding', 0.5)
[ev(T(49) + k * 0.06, 'tick', 0.2) for k in range(15)]; ev(T(52), 'pop', 0.6); ev(T(52) + 0.1, 'whoosh', 0.4); ev(T(55), 'swoosh_up', 0.5); ev(T(57), 'boom', 0.35)

# 4 LOOP nero-rosso
def s4(t):
    img = Y.red_silhouette_bg(t)
    img = SP(img, lambda b: title(b, [('ma serve', 'serif', 84, Y.WHITE), ('ANCHE', 'big', 120, Y.WHITE)], 660), t, T(58), enter='drop', idle='float', seed=20)
    if t > T(61): img = SP(img, lambda b: big(b, 'UNA REGOLA', (CX, 860), 150, Y.GOLD), t, T(61), enter='stamp', idle='wobble', seed=21, dur=0.3, amp=0.4)
    img = Y.camera(img, t, CUTS[3], punches=[T(59), T(62)], shakes=[T(62)])
    return Y.color_flash(img, t, [T(62)], Y.RED, 0.15, 0.28), True
ev(T(58), 'riser', 0.3); ev(T(61), 'stamp'); ev(T(62), 'glitch', 0.4)

# 5 TERMINALE: per comprare
P5 = [(3704, 3709, 3701, 3707), (3707, 3712, 3705, 3709), (3709, 3710, 3700, 3702), (3702, 3708, 3701, 3707), (3707, 3710, 3706, 3709)]
BRK = (3709, 3718, 3708, 3717); RET = (3717, 3718, 3711.8, 3714); UP = [(3714, 3721, 3713, 3720), (3720, 3727, 3719, 3726)]
def block(d, s, col, y=290):
    d.rounded_rectangle((150, y - 60, 880, y + 60), radius=26, fill=tuple(int(v * 0.25) for v in col), outline=col, width=5)
    d.text((CX, y), s, font=Y.F(Y.BIG, 86), fill=col, anchor='mm')
def s5(t):
    img = Y.term_bg(); img = Y.dust(img, t, 20, 13, Y.ICE, 25)
    img = SP(img, lambda b: block(ImageDraw.Draw(b), 'PER COMPRARE', Y.GREEN) or b, t, T(63), enter='drop', idle='float', seed=22)
    if t > T(65):
        def h1(b):
            d = ImageDraw.Draw(b); Y.key_box(d, 'H1', (230, 430), 60, 1)
            d.text((300, 430), 'TREND RIALZISTA', font=Y.F(Y.BIG, 60), fill=Y.GREEN, anchor='lm')
        img = SP(img, h1, t, T(65), enter='left', idle='float', seed=23)
    path = list(P5)
    if t > T(79): path.append(BRK)
    if t > T(89): path.append(RET)
    if t > T(97): path += UP
    lv = []
    if t > T(85): lv.append((3712, 'BUY LIMIT', Y.GOLD))
    if t > T(92): lv.append((3705, 'STOP LOSS', Y.RED))
    if t > T(97): lv.append((3726, 'TAKE PROFIT', Y.GREEN))
    box = (170, 560, 880, 1200); n = 9; step = 560 / n
    d = ImageDraw.Draw(img); d.rounded_rectangle((box[0] - 20, box[1] - 40, box[2] + 20, box[3] + 40), radius=22, fill=(20, 19, 24), outline=(50, 46, 40), width=2)
    cb = (box[0], box[1], box[0] + step * len(path), box[3])
    py = Y.candles_chart(img, cs_from(path), cb, 3696, 3730, 1.0 if t > T(70) else Y.ease((t - T(66)) / 0.8), panel=False)
    d = ImageDraw.Draw(img)
    for p, lab, col in lv:
        y = py(p)
        for xx in range(box[0], box[2], 26): d.line([(xx, y), (xx + 14, y)], fill=col, width=4)
        tw = d.textlength(lab, font=Y.F(Y.COND, 36)); d.rounded_rectangle((box[2] - tw - 30, y - 26, box[2], y + 26), radius=10, fill=col)
        d.text((box[2] - 15, y), lab, font=Y.F(Y.COND, 36), fill=Y.DARK, anchor='rm')
    if t > T(69):
        a = Y.ease((t - T(69)) / 0.5); xr = box[0] + 2 + (5 * step) * a
        for yy in (py(3712), py(3700)):
            for xx in range(box[0], int(xr), 20): d.line([(xx, yy), (xx + 10, yy)], fill=Y.ICE, width=3)
        if T(71) < t < T(85): img = SP(img, lambda b: Y.pill(ImageDraw.Draw(b), 'MASSIMO DELLA NOTTE', (box[0] + 2.6 * step, py(3712) - 70), Y.ICE, 30) or b, t, T(71), enter='pop', idle='float', seed=24)
        if t > T(74): img = SP(img, lambda b: Y.pill(ImageDraw.Draw(b), 'MINIMO DELLA NOTTE', (box[0] + 2.6 * step, py(3700) + 50), Y.ICE, 30) or b, t, T(74), enter='pop', idle='float', seed=25)
    d = ImageDraw.Draw(img)
    if t > T(77):
        def m15(b):
            d = ImageDraw.Draw(b); Y.key_box(d, 'M15', (240, 1300), 56, 1); d.text((310, 1300), 'CANDELA', font=Y.F(Y.COND, 50), fill=Y.ICE, anchor='lm')
        img = SP(img, m15, t, T(77), enter='pop', idle='float', seed=26)
    if t > T(81): Y.tag_pointer(ImageDraw.Draw(img), 'CHIUDE SOPRA', (box[0] + 12 + 5 * step, py(3718)), (420, py(3724)), Y.ease((t - T(81)) / 0.4), Y.GREEN)
    if t > T(89): Y.tag_pointer(ImageDraw.Draw(img), 'RETEST', (box[0] + 12 + 6 * step, py(3711.8)), (640, py(3707)), Y.ease((t - T(89)) / 0.4), Y.GOLD)
    if t > T(99): img = SP(img, lambda b: big(b, '2 VOLTE IL RISCHIO', (CX, 1395), 66, Y.GREEN), t, T(99), enter='stamp', idle='breathe', seed=27, dur=0.3)
    ImageDraw.Draw(img).text((CX, 1222), 'esempio didattico', font=Y.F(Y.SANS, 28), fill=(150, 150, 150), anchor='mm')
    img = Y.camera(img, t, CUTS[4], punches=[T(66), T(71), T(74), T(80), T(85), T(91), T(92), T(97), T(103)], shakes=[T(92)], push=0.03)
    img = Y.color_flash(img, t, [T(92)], Y.RED, 0.1, 0.2)
    return Y.color_flash(img, t, [T(103)], Y.GREEN, 0.1, 0.2), True
ev(T(63), 'swipe', 0.6); ev(T(65), 'pop', 0.6); [ev(T(66) + k * 0.15, 'tick', 0.25) for k in range(5)]; ev(T(69), 'whoosh', 0.4); ev(T(71), 'pop_hi', 0.5); ev(T(74), 'pop_hi', 0.5)
ev(T(77), 'pop', 0.5); ev(T(79), 'click', 0.6); ev(T(81), 'ding', 0.5); ev(T(85), 'stamp', 0.6); ev(T(89), 'click', 0.6); ev(T(91), 'pop_hi', 0.5); ev(T(92), 'alert', 0.5)
ev(T(97), 'pop', 0.6); ev(T(99), 'stamp', 0.6); ev(T(103), 'coin', 0.5)

# 6 PROGETTO: per vendere, a gesso
def s6(t):
    img = Y.blueprint_bg(t); img = Y.dust(img, t, 25, 21, Y.WHITE, 30)
    img = SP(img, lambda b: block(ImageDraw.Draw(b), 'PER VENDERE', Y.RED) or b, t, T(104), enter='drop', idle='float', seed=28)
    if t > T(106):
        def h1(b):
            d = ImageDraw.Draw(b); Y.key_box(d, 'H1', (230, 430), 60, 1)
            d.text((300, 430), 'TREND RIBASSISTA', font=Y.F(Y.BIG, 60), fill=Y.RED, anchor='lm')
        img = SP(img, h1, t, T(106), enter='left', idle='float', seed=29)
    d = ImageDraw.Draw(img); W_ = Y.WHITE
    yH, yL, yS, yT = 700, 840, 735, 1050
    yS = 690
    if t > T(110):
        a = Y.ease((t - T(110)) / 0.5)
        Y.stroke(d, [(170, yH), (170 + 360 * a, yH)], 1, (190, 205, 235), 3, seed=1)
        Y.stroke(d, [(170, yL), (170 + 360 * a, yL)], 1, (190, 205, 235), 3, seed=2)
    pts = [(170, 780), (230, 720), (290, 820), (350, 760), (410, 835), (470, 745), (520, 800), (580, 930), (650, yL), (720, 960), (840, yT)]
    k = 0
    if t > T(110): k = 8 * Y.ease((t - T(110)) / 1.6)
    if t > T(119): k = 9
    if t > T(128): k = 9 + 2 * Y.ease((t - T(128)) / 0.6)
    if k >= 2: Y.stroke(d, pts[:max(2, int(k))], 1, W_, 7, seed=4)
    if t > T(115): img = SP(img, lambda b: Y.pill(ImageDraw.Draw(b), 'MINIMO DELLA NOTTE', (330, yL + 50), Y.WHITE, 30) or b, t, T(115), enter='pop', idle='float', seed=30)
    if t > T(113): img = SP(img, lambda b: big(b, 'CHIUDE SOTTO', (400, 965), 46, Y.WHITE, Y.COND), t, T(113), enter='pop', idle='float', seed=31)
    d = ImageDraw.Draw(img)
    if t > T(119):
        Y.stroke(d, [(530, yL), (530 + 330 * Y.ease((t - T(119)) / 0.4), yL)], 1, Y.GOLD, 6, seed=6)
        img = SP(img, lambda b: big(b, 'SELL LIMIT', (760, yL - 40), 54, Y.GOLD), t, T(119), enter='stamp', idle='breathe', seed=32, dur=0.3)
    d = ImageDraw.Draw(img)
    if t > T(123):
        Y.circle(d, 470, 745, 40, 32, Y.ease((t - T(123)) / 0.4), Y.GOLD, 5, 7)
        Y.stroke(d, [(170, yS), (170 + 690 * Y.ease((t - T(123)) / 0.4), yS)], 1, Y.RED, 7, seed=8)
        img = SP(img, lambda b: big(b, 'STOP LOSS', (720, yS - 45), 56, Y.RED), t, T(123), enter='stamp', idle='breathe', seed=33, dur=0.3)
    d = ImageDraw.Draw(img)
    if t > T(128):
        Y.stroke(d, [(170, yT), (170 + 690 * Y.ease((t - T(128)) / 0.4), yT)], 1, Y.GREEN, 7, seed=10)
        img = SP(img, lambda b: big(b, 'TAKE PROFIT', (330, yT + 50), 56, Y.GREEN), t, T(128), enter='pop', idle='float', seed=34)
    if t > T(130): img = SP(img, lambda b: big(b, '2 VOLTE IL RISCHIO', (CX, 1175), 74, Y.WHITE), t, T(130), enter='stamp', idle='breathe', seed=35, dur=0.3)
    if t > T(135):
        def ny(b):
            d = ImageDraw.Draw(b); d.rounded_rectangle((150, 1250, 880, 1395), radius=30, fill=(14, 30, 60), outline=Y.GOLD, width=4)
            d.text((CX, 1292), 'A NEW YORK', font=Y.F(Y.BIG, 56), fill=Y.GOLD, anchor='mm')
            if t > T(140): d.text((CX, 1355), 'RANGE DELLA MATTINA', font=Y.F(Y.COND, 50), fill=Y.WHITE, anchor='mm')
        img = SP(img, ny, t, T(135), enter='rise', idle='float', seed=36)
    didattico(ImageDraw.Draw(img))
    img = Y.camera(img, t, CUTS[5], punches=[T(107), T(113), T(119), T(123), T(128), T(131), T(137), T(140)], shakes=[T(123)], push=0.03)
    img = Y.color_flash(img, t, [T(123)], Y.RED, 0.1, 0.2)
    return Y.color_flash(img, t, [T(134)], Y.GREEN, 0.1, 0.2), True
ev(T(104), 'swipe', 0.6); ev(T(106), 'pop', 0.6); [ev(T(110) + k * 0.2, 'click', 0.25) for k in range(8)]; ev(T(113), 'pop', 0.5); ev(T(115), 'pop_hi', 0.5)
ev(T(119), 'stamp', 0.6); ev(T(123), 'alert', 0.5); ev(T(123) + 0.05, 'stamp', 0.5); ev(T(128), 'whoosh', 0.5); ev(T(130), 'stamp', 0.6); ev(T(134), 'coin', 0.5); ev(T(135), 'swoosh_up', 0.5); ev(T(140), 'ding', 0.5)

# 7 LOOP raggi rossi
def s7(t):
    img = Y.sunburst_bg(t, (110, 22, 18), (36, 8, 8)); img = Y.dust(img, t, 40, 5, Y.GOLD, 40)
    img = SP(img, lambda b: title(b, [("e qui c'è la", 'serif', 84, Y.WHITE)], 700), t, T(143), enter='drop', idle='float', seed=37)
    if t > T(147): img = Y.letter_rise(img, 'TRAPPOLA', (CX, 900), 180, Y.GOLD, t, T(147))
    img = Y.camera(img, t, CUTS[6], punches=[T(147)], shakes=[T(147)])
    return Y.color_flash(img, t, [T(147)], Y.RED, 0.15, 0.3), True
ev(T(143), 'riser', 0.35); ev(T(147), 'boom', 0.5); ev(T(147) + 0.05, 'stamp', 0.6)

# 8 CREMA: il mercato dorme, e come evitarla
def xmark(d, x, y, col, p, seed):
    Y.stroke(d, [(x - 22, y - 22), (x + 22, y + 22)], p, col, 8, seed=seed); Y.stroke(d, [(x + 22, y - 22), (x - 22, y + 22)], p, col, 8, seed=seed + 1)
def s8(t):
    img = Y.cream_bg(); d = ImageDraw.Draw(img)
    yb = 820
    if t < T(172):
        img = SP(img, lambda b: title(b, [('quando il', 'serif', 66, INK), ('MERCATO', 'big', 100, INK)], 290), t, T(148), enter='drop', idle='float', seed=38)
        if t > T(152): img = SP(img, lambda b: big(b, 'DORME', (CX, 400), 120, Y.RED), t, T(152), enter='stamp', idle='wobble', seed=39, dur=0.3, amp=0.4)
        d = ImageDraw.Draw(img); hour_bar(d, yb, (t - T(148)) / 0.6, INK)
        if t > T(153):
            img = zone(img, 12, 14, 560, yb, (t - T(153)) / 0.5, Y.RED)
            img = SP(img, lambda b: (big(b, 'PAUSA PRANZO', (hx(13), 880), 46, Y.RED, Y.COND), big(b, '12-14', (hx(13), 940), 56, INK))[0], t, T(153), enter='rise', idle='float', seed=40)
        if t > T(160):
            img = zone(img, 19, 21, 560, yb, (t - T(160)) / 0.5, Y.RED)
            img = SP(img, lambda b: (big(b, 'SERA', (hx(20), 880), 46, Y.RED, Y.COND), big(b, 'DOPO LE 19', (hx(19.6), 940), 52, INK))[0], t, T(160), enter='rise', idle='float', seed=41)
        rows = [(T(165), 'CANDELE PICCOLE'), (T(167), 'FALSE ROTTURE'), (T(169), 'SPREAD PIÙ LARGO')]
        for k, (t0, s) in enumerate(rows):
            if t < t0: continue
            y = 1090 + k * 130
            img = SP(img, lambda b, y=y, s=s: (ImageDraw.Draw(b).text((240, y), s, font=Y.F(Y.BIG, 72), fill=INK, anchor='lm')) or b, t, t0, enter='left', idle='float', seed=42 + k)
            xmark(ImageDraw.Draw(img), 180, y, Y.RED, Y.ease((t - t0) / 0.3), 60 + 2 * k)
        img = Y.camera(img, t, CUTS[7], punches=[T(152), T(156), T(164), T(165), T(167), T(169)], shakes=[T(152)], push=0.03)
        return Y.color_flash(img, t, [T(152)], Y.RED, 0.12, 0.22), False
    img = SP(img, lambda b: title(b, [('come', 'serif', 76, INK), ('EVITARLA', 'big', 120, Y.GREEN_K)], 300), t, T(172), enter='drop', idle='float', seed=45)
    d = ImageDraw.Draw(img)
    if t > T(174):
        hour_bar(d, yb, (t - T(174)) / 0.5, INK)
        img = zone(img, 9, 10, 560, yb, (t - T(175)) / 0.4, Y.GOLDK); img = zone(img, 14.5, 15.5, 560, yb, (t - T(176)) / 0.4, Y.GOLDK)
        img = SP(img, lambda b: (ImageDraw.Draw(b).text((240, 1010), 'SOLO LE DUE FINESTRE', font=Y.F(Y.BIG, 70), fill=INK, anchor='lm')) or b, t, T(174), enter='left', idle='float', seed=46)
        Y.stroke(ImageDraw.Draw(img), [(150, 1015), (175, 1042), (215, 980)], Y.ease((t - T(174)) / 0.3), Y.GREEN_K, 9, seed=70)
    if t > T(178):
        def lat(b):
            d = ImageDraw.Draw(b); Y.key_box(d, 'H1', (300, 1200), 64, 1)
            d.text((380, 1200), 'LATERALE?', font=Y.F(Y.BIG, 70), fill=INK, anchor='lm')
        img = SP(img, lat, t, T(178), enter='left', idle='float', seed=47)
        Y.stroke(ImageDraw.Draw(img), [(150, 1205), (175, 1232), (215, 1170)], Y.ease((t - T(178)) / 0.3), Y.GREEN_K, 9, seed=71)
    if t > T(183): img = SP(img, lambda b: Y.stamp(b, 'NON OPERI', (CX, 1380), 120, Y.RED, -4), t, T(183), enter='stamp', idle='wobble', seed=48, dur=0.3, amp=0.4)
    img = Y.camera(img, t, T(172), punches=[T(173), T(177), T(180), T(184)], shakes=[T(184)], push=0.03)
    return Y.color_flash(img, t, [T(173)], Y.GREEN, 0.12, 0.22), False
ev(T(148), 'click', 0.6); ev(T(149), 'whoosh', 0.4); ev(T(152), 'boom', 0.4); ev(T(152) + 0.05, 'stamp', 0.7); ev(T(153), 'swipe', 0.5); ev(T(156), 'tick', 0.5); ev(T(160), 'swipe', 0.5); ev(T(164), 'tick', 0.5)
ev(T(165), 'alert', 0.4); ev(T(167), 'alert', 0.4); ev(T(169), 'alert', 0.4)
ev(T(172), 'swipe', 0.6); ev(T(173), 'ding', 0.6); ev(T(174), 'pop', 0.6); ev(T(175), 'click', 0.4); ev(T(176), 'click', 0.4); ev(T(178), 'pop', 0.6); ev(T(183), 'stamp', 0.7)

# 9 CTA NOTTE (+ SALVALO)
CTA_T = [T(191), T(192), T(196), T(199)]
def s9(t):
    img = Y.night_bg(t); img = Y.dust(img, t, 50, 17, Y.GOLD, 55)
    img = SP(img, lambda b: title(b, [('se ti è stata', 'serif', 80, Y.WHITE), ('UTILE', 'big', 110, Y.GOLD)], 230), t, T(185), enter='drop', idle='float', seed=49)
    if t > T(190): img = SP(img, lambda b: Y.pill(ImageDraw.Draw(b), 'SALVALO', (CX, 345), Y.GOLD, 46, filled=True) or b, t, T(190), enter='stamp', idle='breathe', seed=50, dur=0.3)
    img = Y.cta_four(img, t, CTA_T, 'CHECKLIST', y0=560)
    return Y.camera(img, t, CUTS[8], punches=[T(190)] + CTA_T, push=0.03), True
ev(T(185), 'pop'); ev(T(189), 'pop_hi', 0.5); ev(T(190), 'stamp', 0.6); ev(CTA_T[0], 'pop'); ev(CTA_T[1], 'pop_hi'); ev(CTA_T[1] + 0.05, 'bubble', 0.6); ev(CTA_T[2], 'bubble'); ev(T(195), 'pop', 0.6); ev(CTA_T[3], 'swoosh_up'); ev(CTA_T[3] + 0.1, 'coin')

# 10 INVITO IN PRIVATO
def bubble_icon(d, cx, cy, s, col):
    d.rounded_rectangle((cx - s, cy - s * 0.7, cx + s, cy + s * 0.55), radius=int(s * 0.35), outline=col, width=10)
    d.polygon([(cx - s * 0.45, cy + s * 0.5), (cx - s * 0.75, cy + s * 0.95), (cx - s * 0.1, cy + s * 0.5)], fill=col)
    for k in (-1, 0, 1): d.ellipse((cx + k * s * 0.45 - 12, cy - 12 - s * 0.08, cx + k * s * 0.45 + 12, cy + 12 - s * 0.08), fill=col)
def link_icon(d, cx, cy, s, col):
    for dx in (-0.35, 0.35): d.rounded_rectangle((cx + dx * s - s * 0.45, cy - s * 0.22, cx + dx * s + s * 0.45, cy + s * 0.22), radius=int(s * 0.22), outline=col, width=10)
def s10(t):
    img = Y.night_bg(t); img = Y.light_beams(img, t); img = Y.dust(img, t, 40, 23, Y.GOLD, 45)
    img = SP(img, lambda b: title(b, [('se vuoi più', 'serif', 76, Y.WHITE), ('INFORMAZIONI', 'big', 104, Y.GOLD)], 330), t, T(200), enter='drop', idle='float', seed=47)
    if t > T(204):
        img = SP(img, lambda b: bubble_icon(ImageDraw.Draw(b), CX, 620, 130, Y.WHITE) or b, t, T(204), enter='pop', idle='float', seed=48)
        img = SP(img, lambda b: big(b, 'SCRIVIMI IN PRIVATO', (CX, 860), 92, Y.WHITE), t, T(204) + 0.1, enter='stamp', idle='breathe', seed=49, dur=0.3)
    if not TIKTOK and t > T(207):
        img = SP(img, lambda b: title(b, [('o', 'serif', 70, Y.WHITE)], 1010), t, T(207), enter='pop', idle='float', seed=50)
        img = SP(img, lambda b: link_icon(ImageDraw.Draw(b), CX, 1160, 120, Y.GOLD) or b, t, T(210), enter='pop', idle='float', seed=51)
        img = SP(img, lambda b: big(b, 'CLICCA IL LINK IN BIO', (CX, 1330), 88, Y.GOLD), t, T(208), enter='stamp', idle='breathe', seed=52, dur=0.3)
    img = Y.camera(img, t, CUTS[9], punches=[T(203), T(204), T(210)], push=0.03)
    return Y.color_flash(img, t, [T(204)], Y.GOLD, 0.1, 0.2), True
ev(T(200), 'pop'); ev(T(203), 'pop_hi', 0.5); ev(T(204), 'bubble'); ev(T(204) + 0.1, 'stamp', 0.6)
if not TIKTOK: ev(T(207), 'pop', 0.5); ev(T(210), 'click', 0.7); ev(T(208), 'stamp', 0.6)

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
NAME = 'yardfx_strategia11_londra_newyork'
if __name__ == '__main__':
    m = sys.argv[1]; tag = 'tt' if TIKTOK else 'ig'
    if m == 'preview':
        Y.contact_sheet(frame, [float(x) for x in sys.argv[2:]], os.path.join(D, 'preview.png'), w=int(os.environ.get('PW', '180')))
    elif m == 'main':
        enc(os.path.join(D, 'main.mp4'), 0, int(CUTS[9] * Y.FPS))
    elif m == 'tail':
        enc(os.path.join(D, f'tail_{tag}.mp4'), int(CUTS[9] * Y.FPS), int(DUR * Y.FPS))
    elif m == 'mix':
        S.music_minimal(os.path.join(D, f'base_{tag}.wav'), DUR)
        v = os.path.join(D, 'voce.mp3')
        if TIKTOK:
            v = os.path.join(D, 'voce_tt.wav'); Y.cut_voice(os.path.join(D, 'voce.mp3'), WORDS, LAST_TT, v)
        a = S.mix(os.path.join(D, f'audio_{tag}.m4a'), DUR, voce=v, musica=os.path.join(D, f'base_{tag}.wav'), eventi=EV, music_db=-20)
        lst = os.path.join(D, f'list_{tag}.txt'); open(lst, 'w').write(f"file 'main.mp4'\nfile 'tail_{tag}.mp4'\n")
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-i', a, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'copy', '-shortest', '-movflags', '+faststart',
                        os.path.join(D, f'{NAME}_{"tiktok" if TIKTOK else "instagram"}.mp4')], check=True)
        print('ok', DUR, len(EV))
