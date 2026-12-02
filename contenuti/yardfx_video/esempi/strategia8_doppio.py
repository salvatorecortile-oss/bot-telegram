"""Strategia base #8: doppio minimo e doppio massimo — voce Speechify «salvatore» (accelerata 8%), esce gio 3/12/2026 ore 10.
VARIATO (richiesta di Salvatore del 2/12: «cambia sfondi, musica, un po' di tutto»): nuovo mondo PROGETTO (blueprint blu con linee a gesso),
mondo POSTER per l'intro, base musicale nuova DEEP HOUSE (S.music_deep), transizione «carta strappata», tutto dentro la ZONA SICURA TikTok (x 110-900).
S1 PROGETTO  T0    il prezzo che SBATTE DUE VOLTE sullo stesso PUNTO (W a gesso, due tocchi che pulsano) · TI STA PARLANDO
S2 POSTER    T12   'strategia BASE #8' + 8 candeline · DOPPIO MINIMO (W) · DOPPIO MASSIMO (M) · TIME FRAME M15 · LIVELLO H1
S3 TERMINALE T35   esempio didattico PER COMPRARE: due minimi, massimo in mezzo, candela M15 chiude sopra, BUY A MERCATO, STOP LOSS sotto i minimi, TAKE PROFIT = altezza
S4 PROGETTO  T77   PER VENDERE a gesso: due massimi, minimo in mezzo, candela rossa chiude sotto, SELL A MERCATO, STOP LOSS sopra, TAKE PROFIT = altezza verso il basso
S5 ROSSO -> PROGETTO T114  TRAPPOLA: entrare sul secondo minimo prima della rottura, il prezzo SCENDE ANCORA · come EVITARLA: ✓ aspetta la chiusura oltre il livello in mezzo
S6 PROGETTO  T140  se ti è stata UTILE + 4 paletti (commenta CHECKLIST) · outro"""
import sys, os, math, json, random
sys.path.insert(0, '/home/user/bot-telegram/contenuti/yardfx_video'); import yardfx as Y; import suoni as S
from PIL import Image, ImageDraw, ImageFilter
D = os.path.dirname(os.path.abspath(__file__))
WORDS = json.load(open(os.path.join(D, 'words.json'))); G = Y.make_groups(WORDS)
T = lambda i: WORDS[i][1]
VEND = WORDS[-1][2]
KEYS = {3, 5, 8, 11, 15, 18, 22, 28, 34, 36, 38, 43, 45, 48, 50, 54, 56, 58, 60, 62, 64, 68, 73, 76, 78, 80, 82, 85, 87, 91, 93, 95, 97, 99, 101, 105, 110, 113,
        115, 118, 122, 126, 127, 129, 132, 134, 139, 144, 145, 149, 151, 159}
CUTS = [0, T(12), T(35), T(77), T(114), T(140), VEND + 0.3]
OUT_LEN = 4.2; DUR = CUTS[-1] + OUT_LEN
TRANS = ['tear', 'zoom', 'tear', 'whip_v', 'blur']
TD = 0.4; TIKTOK = os.environ.get('TIKTOK') == '1'
EV = []
def ev(t, n, g=1.0): EV.append((round(t, 3), n, g))
SP = Y.sprite; CX = Y.SAFE_CX; CH = Y.CHALK
def big(b, s, xy, size, col, font=Y.BIG): ImageDraw.Draw(b).text(xy, s, font=Y.F(font, size), fill=col, anchor='mm')
def title(b, parts, y): Y.mixed_title(ImageDraw.Draw(b), parts, y, cx=CX)
def chip(d, s, xy, col, size=44):
    f = Y.F(Y.COND, size); tw = d.textlength(s, font=f); x, y = xy
    d.rounded_rectangle((x - tw / 2 - 26, y - size * .8, x + tw / 2 + 26, y + size * .8), radius=size, fill=tuple(int(v * .22) for v in col), outline=col, width=4)
    d.text((x, y), s, font=f, fill=col, anchor='mm')
def dline(d, x0, x1, y, col, a, w=4):
    xe = x0 + (x1 - x0) * a
    for xx in range(int(x0), int(xe), 24): d.line([(xx, y), (min(xx + 14, xe), y)], fill=col, width=w)
def tag(d, s, x, y, col, fg=Y.DARK, size=32):
    f = Y.F(Y.COND, size); tw = d.textlength(s, font=f); d.rounded_rectangle((x - tw - 24, y - 22, x, y + 22), radius=8, fill=col); d.text((x - 12, y), s, font=f, fill=fg, anchor='rm')
def vheight(d, x, y0, y1, col, a, lab=None):
    if a <= 0: return
    ye = y0 + (y1 - y0) * a; d.line([(x, y0), (x, ye)], fill=col, width=5)
    for yy in (y0,): d.line([(x - 16, yy), (x + 16, yy)], fill=col, width=5)
    if a >= 1:
        d.line([(x - 16, y1), (x + 16, y1)], fill=col, width=5)
        if lab: d.text((x - 24, (y0 + y1) / 2), lab, font=Y.F(Y.COND, 34), fill=col, anchor='rm')
def candle(d, x, o, c, h, l, w=30, col=None):
    col = col or (Y.GREEN if c <= o else Y.RED)
    d.line([(x, h), (x, l)], fill=col, width=4); d.rectangle((x - w / 2, min(o, c), x + w / 2, max(o, c) + 2), fill=col)

# ---------- S1 PROGETTO: sbatte due volte ----------
W1 = [(150, 640), (260, 820), (330, 760), (420, 1080), (520, 860), (620, 1080), (720, 820), (860, 600)]
def s1(t):
    img = Y.blueprint_bg(t); img = Y.dust(img, t, 30, 3, (150, 190, 240), 35)
    img = Y.blur_in(img, lambda b: title(b, [('quando il prezzo', 'serif', 84, CH)], 300), t, -0.4, 0.3, 'float', 1)
    img = SP(img, lambda b: big(b, 'SBATTE', (CX, 420), 150, Y.GOLD), t, -0.3, enter='stamp', idle='breathe', seed=2, dur=0.3)
    d = ImageDraw.Draw(img)
    Y.stroke(d, W1, Y.ease((t + 0.3) / 2.6), CH, 8, seed=5, amp=1.5)
    if t > T(4):
        dline(d, 300, 840, 1100, Y.GOLD, Y.ease((t - T(4)) / 0.4), 5)
        for k, (x, y) in enumerate([W1[3], W1[5]]):
            if t > T(4) + k * 0.4: img = Y.pulse_rings(img, x, y, t - T(4) - k * 0.4, Y.GOLD, 1.1, 2, 120, 3); d = ImageDraw.Draw(img); Y.number_badge(d, k + 1, (x, y + 60), Y.ease((t - T(4) - k * 0.4) / 0.3), Y.GOLD)
    img = SP(img, lambda b: title(b, [('DUE VOLTE', 'big', 110, CH)], 1190), t, T(4), enter='pop', idle='float', seed=3)
    img = SP(img, lambda b: title(b, [('sullo stesso', 'serif', 72, CH), ('PUNTO', 'big', 96, Y.GOLD)], 1300), t, T(6), enter='rise', idle='float', seed=4)
    img = SP(img, lambda b: Y.key_box(ImageDraw.Draw(b), 'TI STA PARLANDO', (CX, 1410), 62, Y.ease((t - T(9)) / 0.35)), t, T(9), enter='stamp', idle='breathe', seed=5, dur=0.3)
    img = Y.camera(img, t, 0, punches=[T(3), T(4) + 0.4, T(8), T(11)], shakes=[T(4) + 0.4])
    return Y.color_flash(img, t, [T(4), T(9)], Y.GOLD, 0.14, 0.3), True
ev(0, 'boom', 0.6); ev(0.05, 'stamp', 0.5); ev(0.1, 'riser', 0.3); ev(T(3), 'pop'); ev(T(4), 'ding', 0.7); ev(T(4) + 0.4, 'ding', 0.8); ev(T(6), 'swoosh_up', 0.5); ev(T(8), 'pop_hi'); ev(T(9), 'stamp', 0.7)

# ---------- S2 POSTER: strategia base #8 ----------
def s2(t):
    img = Y.poster_bg(t)
    img = SP(img, lambda b: title(b, [('strategia', 'serif', 92, Y.INK), ('BASE', 'big', 106, Y.INK)], 300), t, CUTS[1], enter='drop', idle='float', seed=6)
    for k in range(8):
        if t > T(13) + k * 0.06: img = SP(img, lambda b, k=k: Y.gold_candle(b, 220 + k * 48, 345, 450, 365 + k * 3, 420, 28, 1), t, T(13) + k * 0.06, enter='drop', idle='float', seed=40 + k)
    img = SP(img, lambda b: big(b, '#8', (720, 400), 112, Y.GOLDK), t, T(15), enter='spin', idle='breathe', seed=7)
    d = ImageDraw.Draw(img)
    if t > T(17):
        Y.stroke(d, [(170, 560), (240, 720), (300, 640), (360, 720), (430, 560)], Y.ease((t - T(17)) / 0.6), Y.GREEN_K, 8, seed=8)
        img = SP(img, lambda b: Y.mixed_title(ImageDraw.Draw(b), [('DOPPIO MINIMO', 'big', 66, Y.INK)], 665, cx=670), t, T(17), enter='left', idle='float', seed=9); d = ImageDraw.Draw(img)
        d.text((660, 670), '', font=Y.F(Y.BIG, 10))
    if t > T(21):
        Y.stroke(d, [(170, 960), (240, 800), (300, 880), (360, 800), (430, 960)], Y.ease((t - T(21)) / 0.6), Y.RED, 8, seed=10)
    img = SP(img, lambda b: Y.mixed_title(ImageDraw.Draw(b), [('DOPPIO', 'big', 76, Y.INK)], 640, cx=650), t, T(17), enter='left', idle='float', seed=9) if False else img
    if t > T(21): img = SP(img, lambda b: Y.mixed_title(ImageDraw.Draw(b), [('DOPPIO MASSIMO', 'big', 66, Y.INK)], 905, cx=670), t, T(21), enter='right', idle='float', seed=11)
    img = SP(img, lambda b: chip(ImageDraw.Draw(b), 'TIME FRAME M15', (CX, 1130), Y.GOLDK, 50), t, T(26), enter='pop', idle='float', seed=12)
    img = SP(img, lambda b: Y.stamp(b, 'SOPRA UN LIVELLO DI H1', (CX, 1300), 66, Y.RED, -4), t, T(31), enter='stamp', idle='wobble', seed=13, dur=0.3, amp=0.4)
    img = Y.camera(img, t, CUTS[1], punches=[T(15), T(18), T(22), T(28), T(32)], shakes=[T(32)], push=0.04)
    return Y.color_flash(img, t, [T(18)], Y.GREEN, 0.1, 0.2), False
ev(CUTS[1], 'swipe', 0.6); ev(CUTS[1] + 0.05, 'pop'); [ev(T(13) + k * 0.06, 'pop_hi', 0.35) for k in range(8)]; ev(T(15), 'ding', 0.6); ev(T(17), 'swipe', 0.5); ev(T(18), 'click', 0.5)
ev(T(21), 'swipe', 0.5); ev(T(22), 'click', 0.5); ev(T(26), 'pop'); ev(T(28), 'pop_hi', 0.5); ev(T(31), 'stamp'); ev(T(34), 'pop', 0.4)

# ---------- S3 TERMINALE: esempio didattico, acquisto ----------
PR = [3650, 3640, 3628, 3618, 3608, 3602, 3612, 3626, 3636, 3640, 3630, 3620, 3610, 3603, 3612, 3624, 3634, 3649, 3658, 3667, 3676, 3681]
MINS, NECKI, BRK = (5, 13), 9, 17; LOWP, NECK = 3600, 3641
def s3(t):
    img = Y.term_bg(); img = Y.light_sweep(img, t + 1.5, 3.4, 200, 30); img = Y.dust(img, t, 25, 11, Y.ICE, 30)
    img = SP(img, lambda b: Y.hand(ImageDraw.Draw(b), 'esempio didattico', (CX, 270), 64, Y.GOLD, Y.ease((t - T(35)) / 0.6)), t, T(35), enter='none', idle='float', seed=14)
    img = SP(img, lambda b: Y.key_box(ImageDraw.Draw(b), 'PER COMPRARE', (CX, 370), 66, Y.ease((t - T(37)) / 0.35), Y.GREEN), t, T(37), enter='pop', idle='breathe', seed=15)
    x0, x1, y0, y1 = 130, 880, 520, 1150; LO, HI = 3585, 3695
    py = lambda p: y1 - (p - LO) / (HI - LO) * (y1 - y0); step = (x1 - x0) / len(PR); px = lambda i: x0 + (i + .5) * step
    d = ImageDraw.Draw(img); d.rounded_rectangle((x0 - 25, y0 - 50, x1 + 25, y1 + 25), radius=22, fill=Y.CARD, outline=Y.CARD_LINE, width=2)
    d.text((x0, y0 - 25), 'M15', font=Y.F(Y.MONO, 26), fill=Y.MUTE, anchor='lm')
    if t < T(55): k = int(3 + (BRK - 3) * Y.ease((t - CUTS[2]) / (T(50) - CUTS[2])))
    elif t < T(69): k = BRK + 1
    else: k = int(BRK + 1 + (len(PR) - BRK - 1) * Y.ease((t - T(69)) / 1.0))
    o = PR[0] + 3
    for i in range(min(k, len(PR))):
        c = PR[i]; h = max(o, c) + 3; l = min(o, c) - 3
        if i in MINS: l = LOWP
        if i == NECKI: h = NECK
        candle(d, px(i), py(o), py(c), py(h), py(l), step * 0.62, Y.GREEN if c >= o else Y.RED); o = c
    if t > T(43):
        for j, i in enumerate(MINS):
            Y.circle(d, px(i), py(LOWP) + 6, 34, 34, Y.ease((t - T(43) - j * 0.3) / 0.4), Y.GOLD, 5, 30 + j)
        if t > T(45): Y.tag_pointer(d, 'DUE MINIMI', (px(MINS[1]), py(LOWP) + 30), (px(MINS[1]) + 60, y1 - 10), (t - T(45)) / 0.4, Y.GOLD, Y.DARK, 30)
    if t > T(48):
        dline(d, px(NECKI) - 40, x1, py(NECK), Y.WHITE, Y.ease((t - T(48)) / 0.5))
        if t > T(50): tag(d, 'MASSIMO IN MEZZO', x1, py(NECK) - 36, Y.WHITE)
    if t > T(55):
        img = Y.pulse_rings(img, px(BRK), py(PR[BRK]), t - T(55), Y.GREEN, 1.1, 2, 90, 3); d = ImageDraw.Draw(img)
        Y.tag_pointer(d, 'CHIUDE SOPRA', (px(BRK), py(PR[BRK]) - 20), (px(BRK) - 140, y0 + 20), (t - T(55)) / 0.4, Y.GREEN, Y.DARK, 30)
    if t > T(59): chip(d, 'BUY A MERCATO', (CX, 1250), Y.GREEN, 46)
    if t > T(63):
        dline(d, px(MINS[0]), x1, py(LOWP - 6), Y.RED, Y.ease((t - T(63)) / 0.4))
        if t > T(64) + 0.2: tag(d, 'STOP LOSS', x1, py(LOWP - 6) + 30, Y.RED)
    if t > T(69):
        vheight(d, px(MINS[1]) + 6, py(NECK), py(LOWP), Y.GOLD, Y.ease((t - T(69)) / 0.4))
        vheight(d, px(BRK) + 40, py(NECK), py(NECK + (NECK - LOWP)), Y.GREEN, Y.ease((t - T(71)) / 0.5))
        if t > T(71): dline(d, px(BRK), x1, py(NECK + (NECK - LOWP)), Y.GREEN, Y.ease((t - T(71)) / 0.4))
        if t > T(73): tag(d, 'TAKE PROFIT', x1, py(NECK + (NECK - LOWP)) - 30, Y.GREEN)
    if t > T(71): img = SP(img, lambda b: Y.mixed_title(ImageDraw.Draw(b), [("l'altezza della", 'serif', 60, Y.MUTE), ('FIGURA', 'big', 80, Y.GOLD)], 1380, cx=CX), t, T(71), enter='rise', idle='float', seed=16)
    img = Y.camera(img, t, CUTS[2], punches=[T(38), T(43), T(48), T(55), T(59), T(64), T(71)], shakes=[T(55)], push=0.04)
    img = Y.color_flash(img, t, [T(55), T(73)], Y.GREEN, 0.12, 0.24); return Y.color_flash(img, t, [T(64)], Y.RED, 0.1, 0.2), True
ev(CUTS[2], 'swipe'); ev(T(35), 'click', 0.6); [ev(CUTS[2] + 0.2 + k * 0.2, 'tick', 0.3) for k in range(14)]; ev(T(37), 'pop_hi'); ev(T(43), 'pop'); ev(T(43) + 0.3, 'pop', 0.7); ev(T(45), 'swipe', 0.4)
ev(T(48), 'swoosh_up', 0.5); ev(T(50), 'click', 0.5); ev(T(55), 'ding'); ev(T(59), 'coin', 0.7); ev(T(63), 'alert', 0.6); ev(T(69), 'riser', 0.3); ev(T(71), 'swoosh_up', 0.5); ev(T(73), 'trin', 0.6)

# ---------- S4 PROGETTO: vendita a gesso ----------
M = [(150, 1120), (280, 640), (400, 880), (530, 650), (660, 900), (720, 960)]
NECKY, TOPY = 880, 640
def s4(t):
    img = Y.blueprint_bg(t); img = Y.dust(img, t, 30, 7, (150, 190, 240), 35)
    img = SP(img, lambda b: title(b, [('per', 'serif', 88, CH), ('VENDERE', 'big', 120, Y.RED)], 300), t, T(77), enter='drop', idle='float', seed=17)
    d = ImageDraw.Draw(img)
    Y.stroke(d, M[:5], Y.ease((t - T(78)) / 1.2), CH, 8, seed=18, amp=1.5)
    if t > T(79):
        for j, (x, y) in enumerate([M[1], M[3]]): Y.circle(d, x, y - 6, 40, 40, Y.ease((t - T(79) - j * 0.3) / 0.4), Y.GOLD, 5, 50 + j)
        if t > T(80): d.text((CX, 470), 'DUE MASSIMI', font=Y.F(Y.BIG, 60), fill=Y.GOLD, anchor='mm')
    if t > T(84):
        dline(d, 330, 880, NECKY, CH, Y.ease((t - T(84)) / 0.5))
        if t > T(85): d.text((340, NECKY + 40), 'MINIMO IN MEZZO', font=Y.F(Y.COND, 36), fill=CH, anchor='lm')
    if t > T(91):
        p = Y.ease((t - T(91)) / 0.6); candle(d, 730, 860, 860 + 140 * p, 850, 870 + 140 * p, 40, Y.RED)
        if t > T(93): d.text((790, 1080), 'CHIUDE SOTTO', font=Y.F(Y.BIG, 48), fill=Y.RED, anchor='mm')
    if t > T(97): chip(d, 'SELL A MERCATO', (CX, 1210), Y.RED, 46)
    if t > T(100):
        Y.stroke(d, [(220, TOPY - 50), (880, TOPY - 50)], Y.ease((t - T(100)) / 0.4), Y.RED, 6, seed=35)
        if t > T(101) + 0.2: d.text((880, TOPY - 90), 'STOP LOSS', font=Y.F(Y.BIG, 46), fill=Y.RED, anchor='rm')
    if t > T(106):
        vheight(d, 600, TOPY + 10, NECKY, Y.GOLD, Y.ease((t - T(106)) / 0.4))
        vheight(d, 820, NECKY, NECKY + (NECKY - TOPY), Y.GREEN, Y.ease((t - T(108)) / 0.5))
        if t > T(110): d.text((CX, 1340), 'TAKE PROFIT: ALTEZZA VERSO IL BASSO', font=Y.F(Y.BIG, 50), fill=Y.GREEN, anchor='mm')
    img = Y.camera(img, t, CUTS[3], punches=[T(78), T(80), T(85), T(91), T(97), T(101), T(110)], shakes=[T(91)], push=0.04)
    img = Y.color_flash(img, t, [T(78), T(91)], Y.RED, 0.12, 0.22); return Y.color_flash(img, t, [T(110)], Y.GREEN, 0.1, 0.2), True
ev(CUTS[3], 'whoosh', 0.7); ev(T(77), 'swoosh_up', 0.6); ev(T(78), 'riser', 0.25); ev(T(79), 'pop'); ev(T(80), 'pop_hi', 0.6); ev(T(84), 'swipe', 0.5); ev(T(85), 'click', 0.5)
ev(T(91), 'boom', 0.5); ev(T(93), 'ding', 0.6); ev(T(97), 'pop'); ev(T(100), 'alert', 0.6); ev(T(106), 'riser', 0.3); ev(T(108), 'swoosh_up', 0.5); ev(T(110), 'trin', 0.5)

# ---------- S5 trappola -> come evitarla ----------
TW = [(150, 640), (300, 1000), (430, 780), (560, 1000)]
def s5(t):
    if t < T(128):
        img = Y.red_silhouette_bg(t)
        img = SP(img, lambda b: Y.stamp(b, 'TRAPPOLA', (CX, 340), 120, Y.RED, -5), t, T(115), enter='stamp', idle='wobble', seed=19, dur=0.3, amp=0.4)
        d = ImageDraw.Draw(img)
        Y.stroke(d, TW, Y.ease((t - T(115)) / 0.8), Y.WHITE, 7, seed=20)
        if t > T(118):
            img = Y.pulse_rings(img, 560, 1000, t - T(118), Y.GOLD, 1.0, 2, 90, 3); d = ImageDraw.Draw(img)
            d.text((560, 1080), 'ENTRO QUI?', font=Y.F(Y.BIG, 56), fill=Y.GOLD, anchor='mm')
        if t > T(120): img = SP(img, lambda b: title(b, [('prima della', 'serif', 72, Y.WHITE), ('ROTTURA', 'big', 96, Y.RED)], 560), t, T(120), enter='left', idle='float', seed=21)
        d = ImageDraw.Draw(img)
        if t > T(124):
            Y.stroke(d, [(560, 1000), (640, 950), (720, 1150), (840, 1300)], Y.ease((t - T(124)) / 0.6), Y.RED, 8, seed=22)
            Y.stroke(d, [(510, 950), (610, 1050)], Y.ease((t - T(126)) / 0.3), Y.RED, 10, seed=23); Y.stroke(d, [(610, 950), (510, 1050)], Y.ease((t - T(126) - 0.15) / 0.3), Y.RED, 10, seed=24)
        img = SP(img, lambda b: big(b, 'SCENDE ANCORA', (CX, 1430), 96, Y.RED), t, T(126), enter='pop', idle='wobble', seed=25, amp=0.5)
        img = Y.camera(img, t, CUTS[4], punches=[T(115), T(118), T(126)], shakes=[T(115), T(127)])
        return Y.color_flash(img, t, [T(115), T(127)], Y.RED, 0.15, 0.3), True
    img = Y.blueprint_bg(t)
    img = SP(img, lambda b: title(b, [('come', 'serif', 96, CH), ('EVITARLA', 'big', 124, Y.GREEN)], 330), t, T(128), enter='drop', idle='float', seed=26)
    def row(b):
        d = ImageDraw.Draw(b); y = 560; d.rounded_rectangle((120, y - 80, 900, y + 80), radius=26, fill=(10, 30, 62), outline=Y.GREEN, width=5)
        Y.mixed_title(d, [('aspetta la', 'serif', 56, CH), ('CHIUSURA', 'big', 82, Y.GREEN)], y + 26, cx=560)
        a = Y.ease((t - T(132)) / 0.35)
        if a > 0: Y.icon(d, 'spunta', 190, y, 80, a, Y.GREEN, 10, 3)
        return b
    img = SP(img, row, t, T(130), enter='left', idle='float', seed=27, amp=0.5)
    d = ImageDraw.Draw(img)
    if t > T(135):
        dline(d, 200, 860, 980, CH, Y.ease((t - T(135)) / 0.4), 5); d.text((860, 940), 'LIVELLO IN MEZZO', font=Y.F(Y.COND, 36), fill=CH, anchor='rm')
        p = Y.ease((t - T(137)) / 0.6); candle(d, 520, 1060, 1060 - 160 * p, 1060 - 175 * p, 1075, 44, Y.GREEN)
    img = SP(img, lambda b: title(b, [('oltre il', 'serif', 70, CH), ('LIVELLO', 'big', 90, Y.GOLD)], 1260), t, T(135), enter='rise', idle='float', seed=28)
    img = Y.camera(img, t, T(128), punches=[T(129), T(132), T(137), T(139)], shakes=[T(132)], push=0.04)
    img = Y.flash(img, t, [T(128)], 0.18)
    return Y.color_flash(img, t, [T(132), T(139)], Y.GREEN, 0.12, 0.22), True
ev(CUTS[4], 'boom', 0.5); ev(T(115), 'stamp'); ev(T(115) + 0.05, 'glitch', 0.5); ev(T(118), 'pop'); ev(T(120), 'swipe', 0.5); ev(T(124), 'riser', 0.3); ev(T(126), 'alert', 0.6); ev(T(127), 'boom', 0.5)
ev(T(128), 'whoosh', 0.8); ev(T(129), 'pop'); ev(T(130), 'swipe', 0.5); ev(T(132), 'ding'); ev(T(135), 'click', 0.6); ev(T(137), 'swoosh_up', 0.5); ev(T(139), 'ding', 0.7)

# ---------- S6 CTA ----------
CTA_T = [T(145), T(148), T(150), T(159)]
def s6(t):
    img = Y.blueprint_bg(t); img = Y.dust(img, t, 40, 17, Y.GOLD, 45)
    img = SP(img, lambda b: title(b, [('se ti è stata', 'serif', 90, CH), ('UTILE', 'big', 110, Y.GOLD)], 420), t, CUTS[5], enter='drop', idle='float', seed=33)
    img = Y.cta_four(img, t, CTA_T, 'CHECKLIST', y0=640)
    return Y.camera(img, t, CUTS[5], punches=CTA_T, push=0.03), True
ev(CUTS[5], 'swoosh_up'); ev(T(144), 'pop'); ev(CTA_T[0], 'pop'); ev(CTA_T[1], 'pop_hi'); ev(CTA_T[1] + 0.05, 'bubble', 0.6); ev(CTA_T[2], 'bubble'); ev(T(154), 'pop', 0.5); ev(CTA_T[3], 'swoosh_up'); ev(CTA_T[3] + 0.1, 'coin')

def outro(t):
    s = t - CUTS[6]; img = Y.night_bg(t); img = Y.light_beams(img, t); img = Y.dust(img, t, 50, 19, Y.GOLD, 60)
    img = Y.pulse_rings(img, Y.W // 2, 700, s, Y.GOLD, 1.4, 3, 420)
    img = Y.logo_reveal(img, t, CUTS[6] + 0.05, Y.W // 2, 700, 400)
    img = Y.telegram_cta(img, t, CUTS[6] + 1.2, 1150, line='' if TIKTOK else 'CERCAMI SU TELEGRAM')
    img = Y.camera(img, t, CUTS[6], punches=[CUTS[6] + 0.6, CUTS[6] + 1.75], shakes=[CUTS[6] + 1.75], push=0.05)
    return Y.flash(img, t, [CUTS[6]], 0.18), True
ev(CUTS[6], 'boom', 0.8); ev(CUTS[6] + 0.05, 'whoosh', 0.8); ev(CUTS[6] + 0.6, 'trin', 0.8); ev(CUTS[6] + 0.75, 'swoosh_up', 0.5)
ev(CUTS[6] + 1.2, 'whoosh', 0.9); ev(CUTS[6] + 1.45, 'pop'); ev(CUTS[6] + 1.75, 'stamp', 0.7); ev(CUTS[6] + 1.8, 'coin')
for c in CUTS[1:-1]: ev(c - 0.15, 'whoosh', 0.9)

SC = [s1, s2, s3, s4, s5, s6]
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
    img = Y.captions_pop(img, t, WORDS, G, KEYS, dark, end=CUTS[5] - 0.05)
    Y.disclaimer(ImageDraw.Draw(img), dark)
    return img
def _f(i): return frame(i / Y.FPS).tobytes()
def enc(out, n0, n1):
    import subprocess
    from multiprocessing import Pool
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{Y.W}x{Y.H}', '-r', str(Y.FPS), '-i', '-',
                          '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '18', '-preset', 'medium', out], stdin=subprocess.PIPE)
    with Pool(4) as pool:
        for b in pool.imap(_f, range(n0, n1), chunksize=4): p.stdin.write(b)
    p.stdin.close(); p.wait()
NAME = 'yardfx_strategia8_doppio'
if __name__ == '__main__':
    import subprocess
    m = sys.argv[1]
    if m == 'preview':
        Y.contact_sheet(frame, [float(x) for x in sys.argv[2:]], os.path.join(D, 'preview.png'), w=180)
    elif m == 'main':
        enc(os.path.join(D, 'main.mp4'), 0, int(CUTS[6] * Y.FPS))
    elif m == 'outro':
        enc(os.path.join(D, 'outro_tt.mp4' if TIKTOK else 'outro_ig.mp4'), int(CUTS[6] * Y.FPS), int(DUR * Y.FPS))
    elif m == 'mix':
        S.music_deep(os.path.join(D, 'base.wav'), DUR, 120)
        a = S.mix(os.path.join(D, 'audio.m4a'), DUR, voce=os.path.join(D, 'voce.mp3'), musica=os.path.join(D, 'base.wav'), eventi=EV, music_db=-17)
        for tag in ['ig', 'tt']:
            lst = os.path.join(D, f'list_{tag}.txt'); open(lst, 'w').write(f"file 'main.mp4'\nfile 'outro_{tag}.mp4'\n")
            subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-i', a, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'copy', '-shortest', '-movflags', '+faststart',
                            os.path.join(D, f'{NAME}_{"instagram" if tag == "ig" else "tiktok"}.mp4')], check=True)
        print('ok', DUR, len(EV))
