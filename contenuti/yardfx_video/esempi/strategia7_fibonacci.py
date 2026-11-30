"""Strategia base #7: il ritracciamento di Fibonacci 50-61,8% — voce Speechify «salvatore» (accelerata 8%), esce mar 1/12/2026 ore 10.
S1 NOTTE      T0    il prezzo torna sempre INDIETRO: linea luminosa che sale e ritraccia · DOVE SI FERMA (zona oro) · PIÙ SPESSO
S2 QUADERNO   T11   'strategia BASE' + 7 candeline + #7 · il RITRACCIAMENTO di FIBONACCI · disegno a mano: spinta in su + freccia tratteggiata indietro
S3 NOTTE      T26   Fibonacci luminoso: dal MINIMO al MASSIMO, linee 50% e 61,8% e LA ZONA accesa tra le due
S4 TERMINALE  T45   due schede: H1 (le candele da un'ora) = DIREZIONE  ->  M15 = FIBONACCI + ENTRATA
S5 TERMINALE  T60   esempio didattico PER COMPRARE: H1 massimi e minimi crescenti · M15 spinta, zona 50-61,8%, CANDELA VERDE, BUY A MERCATO, STOP LOSS sotto il minimo, TAKE PROFIT sul massimo
S6 QUADERNO   T98   PER VENDERE a mano: H1 massimi e minimi decrescenti · spinta in giù, il prezzo risale nella zona, CANDELA ROSSA, SELL A MERCATO, STOP LOSS sopra il massimo, TAKE PROFIT sul minimo
S7 ROSSO -> QUADERNO T134  TRAPPOLA: LATERALE, SENZA UNA SPINTA CHIARA · come EVITARLA: ✓ solo dopo una SPINTA NETTA ✓ a favore del TREND DI H1
S8 RAGGI BLU  T159  scrivimi CHECKLIST in privato (notifica del messaggio) · GRATIS
S9 NOTTE      T168  se ti è stata UTILE + 4 paletti (FIBONACCI) · outro
Novità: livelli di Fibonacci luminosi con la zona accesa, schede H1 -> M15, raggi blu per l'invito in privato."""
import sys, os, math, json, random
sys.path.insert(0, '/home/user/bot-telegram/contenuti/yardfx_video'); import yardfx as Y; import suoni as S
from PIL import Image, ImageDraw, ImageFilter
D = os.path.dirname(os.path.abspath(__file__))
WORDS = json.load(open(os.path.join(D, 'words.json'))); G = Y.make_groups(WORDS)
T = lambda i: WORDS[i][1]
VEND = WORDS[-1][2]
KEYS = {4, 8, 10, 14, 16, 18, 21, 25, 27, 29, 31, 33, 35, 41, 44, 46, 53, 55, 59, 61, 63, 65, 69, 76, 81, 83, 85, 87, 90, 94, 97, 99, 101, 105, 112, 117, 119, 121, 123, 126, 130, 133,
        135, 139, 143, 145, 148, 152, 156, 158, 160, 162, 167, 172, 173, 177, 179, 181}
CUTS = [0, T(11), T(26), T(45), T(60), T(98), T(134), T(159), T(168), VEND + 0.3]
OUT_LEN = 4.2; DUR = CUTS[-1] + OUT_LEN
TRANS = ['blur', 'zoom', 'whip', 'wipe', 'whip_v', 'zoom', 'blur', 'whip']
TD = 0.4; TIKTOK = os.environ.get('TIKTOK') == '1'
EV = []
def ev(t, n, g=1.0): EV.append((round(t, 3), n, g))
SP = Y.sprite
def big(b, s, xy, size, col, font=Y.BIG): ImageDraw.Draw(b).text(xy, s, font=Y.F(font, size), fill=col, anchor='mm')
def chip(d, s, xy, col, size=44):
    f = Y.F(Y.COND, size); tw = d.textlength(s, font=f); x, y = xy
    d.rounded_rectangle((x - tw / 2 - 26, y - size * .8, x + tw / 2 + 26, y + size * .8), radius=size, fill=tuple(int(v * .22) for v in col), outline=col, width=4)
    d.text((x, y), s, font=f, fill=col, anchor='mm')
def glow_line(img, pts, col, w, prog, blur=12):
    if prog <= 0: return img
    k = max(2, int(len(pts) * min(1, prog))); m = Image.new('L', (Y.W, Y.H), 0); ImageDraw.Draw(m).line(pts[:k], fill=255, width=w, joint='curve')
    img = Image.composite(Image.new('RGB', (Y.W, Y.H), tuple(int(v * 0.6) for v in col)), img, m.filter(ImageFilter.GaussianBlur(blur)))
    return Image.composite(Image.new('RGB', (Y.W, Y.H), col), img, m)
def candle(d, x, o, c, h, l, w=26, col=None):
    col = col or ((47, 179, 106) if c <= o else (224, 72, 62))
    d.line([(x, h), (x, l)], fill=col, width=4); d.rectangle((x - w / 2, min(o, c), x + w / 2, max(o, c) + 2), fill=col)
def band(img, y0, y1, col, a, x0=110, x1=970):
    if a <= 0: return img
    lay = Image.new('RGBA', (Y.W, Y.H), (0, 0, 0, 0)); ImageDraw.Draw(lay).rectangle((x0, y0, x0 + (x1 - x0) * a, y1), fill=col + (int(70 + 25 * math.sin(time_k[0] * 4)),))
    img = img.convert('RGBA'); img.alpha_composite(lay); return img.convert('RGB')
time_k = [0]
def dline(d, x0, x1, y, col, a, w=4):
    xe = x0 + (x1 - x0) * a
    for xx in range(int(x0), int(xe), 24): d.line([(xx, y), (min(xx + 14, xe), y)], fill=col, width=w)
def tag(d, s, x, y, col, fg=Y.DARK, size=34, anchor='rm'):
    f = Y.F(Y.COND, size); tw = d.textlength(s, font=f)
    if anchor == 'rm': d.rounded_rectangle((x - tw - 24, y - 23, x, y + 23), radius=8, fill=col); d.text((x - 12, y), s, font=f, fill=fg, anchor='rm')
    else: d.rounded_rectangle((x, y - 23, x + tw + 24, y + 23), radius=8, fill=col); d.text((x + 12, y), s, font=f, fill=fg, anchor='lm')

# ---------- S1 NOTTE: il prezzo torna indietro ----------
HOOK = [(120 + i * 28, 1300 - 640 * min(1, i / 15) + (240 * min(1, (i - 15) / 7) if i > 15 else 0) - (170 * (i - 23) / 7 if i > 23 else 0) + 14 * math.sin(i * 1.7)) for i in range(31)]
def s1(t):
    time_k[0] = t
    img = Y.night_bg(t); img = Y.light_beams(img, t); img = Y.dust(img, t, 45, 3, Y.GOLD, 45)
    img = Y.blur_in(img, lambda b: Y.mixed_title(ImageDraw.Draw(b), [('il prezzo torna', 'serif', 90, Y.WHITE)], 330), t, -0.4, 0.35, 'float', 1)
    img = SP(img, lambda b: big(b, 'SEMPRE INDIETRO', (Y.W // 2, 440), 120, Y.GOLD), t, -0.3, enter='pop', idle='breathe', seed=2)
    if t > T(5): img = band(img, 880, 960, Y.GOLD, Y.ease((t - T(5)) / 0.5))
    img = glow_line(img, HOOK, Y.WHITE, 8, (t + 0.4) / 2.4, 10)
    if t > T(6):
        x, y = HOOK[22]; img = Y.pulse_rings(img, x, y, t - T(6), Y.GOLD, 1.1, 2, 160, 3)
    img = SP(img, lambda b: Y.mixed_title(ImageDraw.Draw(b), [('ecco', 'serif', 80, Y.MUTE), ('DOVE SI FERMA', 'big', 100, Y.WHITE)], 1360), t, T(5), enter='rise', idle='float', seed=3)
    img = SP(img, lambda b: Y.key_box(ImageDraw.Draw(b), 'PIÙ SPESSO', (Y.W // 2, 1460), 66, Y.ease((t - T(9)) / 0.35)), t, T(9), enter='stamp', idle='breathe', seed=4, dur=0.3)
    img = Y.camera(img, t, 0, punches=[T(4), T(8), T(10)], shakes=[T(8)])
    return Y.color_flash(img, t, [T(8)], Y.GOLD, 0.15, 0.3), True
ev(0, 'boom', 0.6); ev(0.05, 'whoosh', 0.6); ev(0.1, 'riser', 0.3); ev(T(4), 'pop'); ev(T(5), 'swoosh_up', 0.5); ev(T(6), 'ding', 0.6); ev(T(8), 'boom', 0.5); ev(T(9), 'stamp', 0.7)

# ---------- S2 QUADERNO: strategia base #7 ----------
def s2(t):
    img = Y.grid_paper()
    img = SP(img, lambda b: Y.mixed_title(ImageDraw.Draw(b), [('strategia', 'serif', 92, Y.INK), ('BASE', 'big', 106, Y.INK)], 290), t, CUTS[1], enter='drop', idle='float', seed=6)
    for k in range(7):
        if t > T(13) + k * 0.07:
            img = SP(img, lambda b, k=k: Y.gold_candle(b, 300 + k * 54, 335, 450, 360 + k * 4, 420, 32, 1), t, T(13) + k * 0.07, enter='drop', idle='float', seed=40 + k)
    img = SP(img, lambda b: big(b, '#7', (740, 395), 112, Y.GOLDK), t, T(14), enter='spin', idle='breathe', seed=7)
    img = SP(img, lambda b: Y.mixed_title(ImageDraw.Draw(b), [('il', 'serif', 80, Y.MUTE), ('RITRACCIAMENTO', 'big', 104, Y.INK)], 590), t, T(16), enter='left', idle='float', seed=8)
    img = SP(img, lambda b: Y.mixed_title(ImageDraw.Draw(b), [('di', 'serif', 80, Y.MUTE), ('FIBONACCI', 'big', 120, Y.GOLDK)], 720), t, T(18), enter='right', idle='float', seed=9)
    d = ImageDraw.Draw(img)
    if t > T(21):
        Y.stroke(d, [(200, 1300), (330, 1170), (430, 1200), (620, 900)], Y.ease((t - T(21)) / 0.6), Y.GREEN_K, 9, seed=31, amp=1.5)
        Y.hand(d, 'spinta', (330, 1000), 62, Y.GREEN_K, Y.ease((t - T(21)) / 0.5))
    if t > T(24):
        Y.dashed_arrow(d, 640, 900, 840, 1120, Y.ease((t - T(24)) / 0.5), Y.RED)
        Y.hand(d, 'torna indietro', (840, 1190), 58, Y.RED, Y.ease((t - T(24)) / 0.6))
    img = Y.camera(img, t, CUTS[1], punches=[T(14), T(16), T(18), T(21), T(25)], shakes=[T(18)], push=0.04)
    return Y.color_flash(img, t, [T(18)], Y.GOLD, 0.12, 0.22), False
ev(CUTS[1], 'swoosh_up', 0.6); ev(CUTS[1] + 0.05, 'pop'); [ev(T(13) + k * 0.07, 'pop_hi', 0.4) for k in range(7)]; ev(T(14), 'ding', 0.6); ev(T(16), 'swipe', 0.5); ev(T(18), 'swipe', 0.5)
ev(T(18) + 0.05, 'trin', 0.5); ev(T(21), 'riser', 0.3); ev(T(21) + 0.1, 'click', 0.5); ev(T(24), 'whoosh', 0.5); ev(T(25), 'pop', 0.5)

# ---------- S3 NOTTE: i livelli ----------
YMAX, YMIN = 620, 1320
Y50 = YMAX + 0.5 * (YMIN - YMAX); Y618 = YMAX + 0.618 * (YMIN - YMAX)
def s3(t):
    time_k[0] = t
    img = Y.night_bg(t); img = Y.dust(img, t, 45, 13, Y.GOLD, 40); img = Y.spotlight(img, Y.W // 2, 60, 1250, 620, 35)
    img = SP(img, lambda b: Y.mixed_title(ImageDraw.Draw(b), [('tracci', 'serif', 90, Y.MUTE), ('FIBONACCI', 'big', 120, Y.GOLD)], 330), t, T(26), enter='drop', idle='float', seed=10)
    if t > T(43): img = band(img, Y50, Y618, Y.GOLD, Y.ease((t - T(43)) / 0.5), 300, 940)
    elif t > T(35): img = band(img, Y50, Y618, Y.GOLD, Y.ease((t - T(35)) / 0.5) * 0.6, 300, 940)
    d = ImageDraw.Draw(img)
    a = Y.ease((t - T(28)) / 0.9)
    if a > 0:
        pts = [(180, YMIN), (180 + 60 * a, YMIN - (YMIN - YMAX) * a)]
    img = glow_line(img, [(180 + 60 * k / 20, YMIN - (YMIN - YMAX) * k / 20 + 12 * math.sin(k)) for k in range(21)], Y.GREEN, 8, (t - T(28)) / 1.0, 10)
    d = ImageDraw.Draw(img)
    if t > T(29): dline(d, 300, 940, YMIN, Y.WHITE, Y.ease((t - T(29)) / 0.4)); tag(d, 'MINIMO', 940, YMIN, Y.WHITE, size=36)
    if t > T(31): dline(d, 300, 940, YMAX, Y.WHITE, Y.ease((t - T(31)) / 0.4)); tag(d, 'MASSIMO', 940, YMAX, Y.WHITE, size=36)
    if t > T(41): dline(d, 300, 940, Y50, Y.GOLD, Y.ease((t - T(41)) / 0.4), 5); tag(d, '50%', 300, Y50 - 2, Y.GOLD, size=40, anchor='lm')
    if t > T(44): dline(d, 300, 940, Y618, Y.GOLD, Y.ease((t - T(44)) / 0.4), 5); tag(d, '61,8%', 300, Y618 + 2, Y.GOLD, size=40, anchor='lm')
    if t > T(35): img = SP(img, lambda b: Y.mixed_title(ImageDraw.Draw(b), [('la', 'serif', 80, Y.MUTE), ('ZONA', 'big', 110, Y.GOLD)], 1450), t, T(35), enter='pop', idle='breathe', seed=11)
    img = Y.camera(img, t, CUTS[2], punches=[T(27), T(29), T(31), T(35), T(41), T(44)], shakes=[T(44)])
    return Y.color_flash(img, t, [T(44)], Y.GOLD, 0.15, 0.3), True
ev(CUTS[2], 'whoosh', 0.7); ev(T(26), 'pop'); ev(T(28), 'riser', 0.3); ev(T(29), 'click', 0.7); ev(T(31), 'click', 0.7); ev(T(31) + 0.05, 'pop_hi', 0.5); ev(T(35), 'swoosh_up', 0.6); ev(T(35) + 0.05, 'pop')
ev(T(41), 'ding', 0.6); ev(T(44), 'ding', 0.8); ev(T(44) + 0.05, 'boom', 0.5)

# ---------- S4 TERMINALE: H1 direzione, M15 entrata ----------
def panel(b, t, t0, x0, y0, tf, sub, lab, up_pts, col):
    d = ImageDraw.Draw(b); a = Y.ease((t - t0) / 0.5)
    d.rounded_rectangle((x0, y0, x0 + 430, y0 + 620), radius=26, fill=Y.CARD, outline=col, width=4)
    d.text((x0 + 215, y0 + 80), tf, font=Y.F(Y.BIG, 110), fill=col, anchor='mm')
    if sub: d.text((x0 + 215, y0 + 160), sub, font=Y.F(Y.SERIF, 44), fill=Y.MUTE, anchor='mm')
    r = random.Random(len(tf)); p = 0
    for i, v in enumerate(up_pts[:max(1, int(len(up_pts) * a))]):
        o = p if i else v - 4; c = v; x = x0 + 50 + i * (330 / len(up_pts)); col2 = Y.GREEN if c >= o else Y.RED
        yo, yc = y0 + 470 - o, y0 + 470 - c; d.line([(x, min(yo, yc) - 10), (x, max(yo, yc) + 10)], fill=col2, width=3)
        d.rectangle((x - 9, min(yo, yc), x + 9, max(yo, yc) + 2), fill=col2); p = c
    return b
def s4(t):
    img = Y.term_bg(); img = Y.light_sweep(img, t, 3.2, 200, 35); img = Y.dust(img, t, 30, 7, Y.ICE, 30)
    H1 = [0, 30, 20, 60, 45, 90, 75, 120, 105, 150, 140, 180]
    M15 = [100, 120, 140, 150, 135, 125, 118, 130, 150, 170, 180, 195]
    img = SP(img, lambda b: panel(b, t, T(46), 70, 380, 'H1', "le candele da un'ora" if t > T(48) else '', '', H1, Y.GOLD), t, T(45), enter='left', idle='float', seed=12, amp=0.4)
    if t > T(53): img = SP(img, lambda b: Y.key_box(ImageDraw.Draw(b), 'DIREZIONE', (285, 1080), 60, Y.ease((t - T(53)) / 0.35)), t, T(53), enter='pop', idle='breathe', seed=13)
    if t > T(54):
        img = SP(img, lambda b: panel(b, t, T(55), 580, 380, 'M15', '', '', M15, Y.ICE), t, T(54), enter='right', idle='float', seed=14, amp=0.4)
        Y.dashed_arrow(ImageDraw.Draw(img), 505, 690, 575, 690, Y.ease((t - T(54)) / 0.4), Y.WHITE)
    if t > T(57): img = SP(img, lambda b: chip(ImageDraw.Draw(b), 'FIBONACCI', (795, 1080), Y.GOLD, 44), t, T(57), enter='pop', idle='float', seed=15)
    if t > T(59): img = SP(img, lambda b: Y.key_box(ImageDraw.Draw(b), 'ENTRATA', (795, 1200), 60, Y.ease((t - T(59)) / 0.35), Y.ICE), t, T(59), enter='pop', idle='breathe', seed=16)
    img = Y.camera(img, t, CUTS[3], punches=[T(46), T(53), T(55), T(59)], shakes=[T(59)])
    return Y.color_flash(img, t, [T(53), T(59)], Y.GOLD, 0.12, 0.25), True
ev(CUTS[3], 'swipe'); ev(T(45), 'pop'); ev(T(46), 'pop_hi'); [ev(T(46) + k * 0.08, 'tick', 0.3) for k in range(8)]; ev(T(48), 'click', 0.5); ev(T(53), 'ding', 0.7)
ev(T(54), 'swipe', 0.6); ev(T(55), 'pop_hi'); [ev(T(55) + k * 0.08, 'tick', 0.3) for k in range(8)]; ev(T(57), 'pop'); ev(T(59), 'ding', 0.8)

# ---------- S5 TERMINALE: esempio didattico, acquisto ----------
PR = [3606, 3602, 3604, 3600, 3610, 3622, 3631, 3645, 3656, 3664, 3674, 3680, 3672, 3665, 3657, 3650, 3642, 3636, 3646, 3655, 3663, 3671, 3678, 3684]
LOWI, HIGHI, ZI, CI = 3, 11, 17, 18; PMIN, PMAX = 3598, 3682
F50 = PMAX - 0.5 * (PMAX - PMIN); F618 = PMAX - 0.618 * (PMAX - PMIN)
def s5(t):
    time_k[0] = t
    img = Y.term_bg(); img = Y.light_sweep(img, t + 1.5, 3.4, 200, 30); img = Y.dust(img, t, 25, 11, Y.ICE, 30)
    img = SP(img, lambda b: Y.hand(ImageDraw.Draw(b), 'esempio didattico', (Y.W // 2, 260), 66, Y.GOLD, Y.ease((t - T(60)) / 0.6)), t, T(60), enter='none', idle='float', seed=16)
    img = SP(img, lambda b: Y.key_box(ImageDraw.Draw(b), 'PER COMPRARE', (Y.W // 2, 365), 70, Y.ease((t - T(62)) / 0.35), Y.GREEN), t, T(62), enter='pop', idle='breathe', seed=17)
    x0, x1, y0, y1 = 110, 990, 600, 1200; LO, HI = 3585, 3700
    py = lambda p: y1 - (p - LO) / (HI - LO) * (y1 - y0); step = (x1 - x0) / len(PR); px = lambda i: x0 + (i + .5) * step
    d = ImageDraw.Draw(img); d.rounded_rectangle((x0 - 30, y0 - 50, x1 + 30, y1 + 30), radius=22, fill=Y.CARD, outline=Y.CARD_LINE, width=2)
    if t > T(64): d.text((x0, y0 - 22), 'M15', font=Y.F(Y.MONO, 26), fill=Y.MUTE, anchor='lm')
    if t > T(64): img = SP(img, lambda b: chip(ImageDraw.Draw(b), 'H1: MASSIMI E MINIMI CRESCENTI', (Y.W // 2, 470), Y.GREEN, 36), t, T(64), enter='drop', idle='float', seed=18)
    if t > T(76): img = band(img, py(F50), py(F618), Y.GOLD, Y.ease((t - T(76)) / 0.5), x0, x1)
    d = ImageDraw.Draw(img)
    if t > T(76): tag(d, '50%', x1, py(F50), Y.GOLD, size=28); tag(d, '61,8%', x1, py(F618), Y.GOLD, size=28)
    if t < T(72): k = int(3 + (HIGHI + 1 - 3) * Y.ease((t - CUTS[4]) / (T(72) - CUTS[4])))
    elif t < T(78): k = int(HIGHI + 1 + (ZI + 1 - HIGHI - 1) * Y.ease((t - T(72)) / (T(76) + 0.3 - T(72))))
    elif t < T(93): k = CI + 1
    else: k = int(CI + 1 + (len(PR) - CI - 1) * Y.ease((t - T(93)) / 1.2))
    o = PR[0] - 3
    for i in range(min(k, len(PR))):
        c = PR[i]; h = max(o, c) + 3; l = min(o, c) - 3
        if i == LOWI: l = PMIN
        if i == HIGHI: h = PMAX
        if i == ZI: l = 3632
        col = (47, 179, 106) if c >= o else (224, 72, 62); x = px(i)
        d.line([(x, py(h)), (x, py(l))], fill=col, width=3); ya, yb = sorted([py(o), py(c)]); d.rectangle((x - step * .32, ya, x + step * .32, max(yb, ya + 3)), fill=col); o = c
    if t > T(81):
        img = Y.pulse_rings(img, px(CI), py(PR[CI]), t - T(81), Y.GREEN, 1.1, 2, 100, 3); d = ImageDraw.Draw(img)
        Y.tag_pointer(d, 'CANDELA VERDE', (px(CI), py(PR[CI]) - 20), (px(CI) - 150, y0 + 40), (t - T(81)) / 0.4, Y.GREEN, Y.DARK, 32)
    if t > T(83): chip(d, 'BUY A MERCATO', (Y.W // 2, 1330), Y.GREEN, 48)
    if t > T(86):
        ys = py(PMIN - 3); dline(d, px(LOWI), x1, ys, Y.RED, Y.ease((t - T(86)) / 0.4))
        if t > T(87) + 0.2: tag(d, 'STOP LOSS', x1, ys, Y.RED)
    if t > T(93):
        yt = py(PMAX); dline(d, px(HIGHI), x1, yt, Y.GREEN, Y.ease((t - T(93)) / 0.4))
        if t > T(94) + 0.2: tag(d, 'TAKE PROFIT', x1, yt - 40, Y.GREEN)
    img = Y.camera(img, t, CUTS[4], punches=[T(62), T(65), T(76), T(81), T(83), T(87), T(94)], shakes=[T(81)], push=0.04)
    img = Y.color_flash(img, t, [T(81), T(94)], Y.GREEN, 0.12, 0.24); return Y.color_flash(img, t, [T(87)], Y.RED, 0.1, 0.2), True
ev(CUTS[4], 'swipe'); ev(T(60), 'click', 0.6); [ev(CUTS[4] + 0.2 + k * 0.15, 'tick', 0.3) for k in range(10)]; ev(T(62), 'pop_hi'); ev(T(64), 'swoosh_up', 0.5); ev(T(65), 'pop', 0.6)
[ev(T(72) + k * 0.15, 'tick', 0.3) for k in range(6)]; ev(T(76), 'riser', 0.3); ev(T(76) + 0.1, 'ding', 0.5); ev(T(81), 'ding'); ev(T(83), 'coin', 0.7); ev(T(86), 'alert', 0.6); ev(T(93), 'swoosh_up', 0.5); ev(T(94), 'trin', 0.6)

# ---------- S6 QUADERNO: la vendita a mano ----------
SH, SL = 560, 1080; Z50 = SH + 0.5 * (SL - SH); Z618 = SL - 0.618 * (SL - SH)
def s6(t):
    time_k[0] = t
    img = Y.grid_paper()
    img = SP(img, lambda b: Y.mixed_title(ImageDraw.Draw(b), [('per', 'serif', 88, Y.INK), ('VENDERE', 'big', 120, Y.RED)], 300), t, T(98), enter='drop', idle='float', seed=19)
    if t > T(100): img = SP(img, lambda b: Y.hand(ImageDraw.Draw(b), 'H1: massimi e minimi decrescenti', (Y.W // 2, 410), 52, Y.RED, Y.ease((t - T(100)) / 0.8)), t, T(100), enter='none', idle='float', seed=20)
    if t > T(111):
        lay = Image.new('RGBA', (Y.W, Y.H), (0, 0, 0, 0)); ImageDraw.Draw(lay).rectangle((150, Z618, 150 + 800 * Y.ease((t - T(111)) / 0.5), Z50), fill=Y.GOLD + (80,))
        img = img.convert('RGBA'); img.alpha_composite(lay); img = img.convert('RGB')
    d = ImageDraw.Draw(img)
    if t > T(106): d.text((90, 500), 'M15', font=Y.F(Y.MONO, 34), fill=Y.MUTE, anchor='lm')
    Y.stroke(d, [(160, SH + 20), (250, SH), (330, 700), (380, 660), (470, 900), (520, 870), (580, SL)], Y.ease((t - T(106)) / 1.0), Y.INK, 7, seed=31, amp=1.5)
    if t > T(110): Y.stroke(d, [(580, SL), (640, 900), (680, 940), (740, Z618 + 25)], Y.ease((t - T(110)) / 0.8), Y.INK, 7, seed=32, amp=1.5)
    if t > T(111): d.text((960, Z50 + 30), '50%', font=Y.F(Y.CAVEAT if hasattr(Y, 'CAVEAT') else Y.SERIF, 46), fill=Y.GOLDK, anchor='rm'); d.text((960, Z618 - 26), '61,8%', font=Y.F(Y.SERIF, 46), fill=Y.GOLDK, anchor='rm')
    if t > T(117):
        p = Y.ease((t - T(117)) / 0.6); candle(d, 800, Z618 + 20, Z618 + 20 + 170 * p, Z618 - 10, Z618 + 40 + 170 * p, 44, Y.RED)
        Y.tag_pointer(d, 'CANDELA ROSSA', (825, Z618 + 120), (640, 1215), (t - T(117)) / 0.4, Y.RED, Y.WHITE, 32)
    if t > T(119): chip(d, 'SELL A MERCATO', (Y.W // 2, 1290), Y.RED, 46)
    if t > T(122):
        Y.stroke(d, [(160, SH - 40), (1000, SH - 40)], Y.ease((t - T(122)) / 0.4), Y.RED, 6, seed=35)
        if t > T(123) + 0.2: d.text((1000, SH - 80), 'STOP LOSS', font=Y.F(Y.BIG, 46), fill=Y.RED, anchor='rm')
    if t > T(129):
        Y.stroke(d, [(580, SL + 20), (1000, SL + 20)], Y.ease((t - T(129)) / 0.4), Y.GREEN_K, 6, seed=36)
        if t > T(130) + 0.2: d.text((1000, SL + 66), 'TAKE PROFIT', font=Y.F(Y.BIG, 46), fill=Y.GREEN_K, anchor='rm')
    img = Y.camera(img, t, CUTS[5], punches=[T(99), T(105), T(112), T(117), T(119), T(123), T(130)], shakes=[T(117)], push=0.04)
    img = Y.color_flash(img, t, [T(99), T(117)], Y.RED, 0.12, 0.22); return Y.color_flash(img, t, [T(130)], Y.GREEN, 0.1, 0.2), False
ev(CUTS[5], 'whoosh', 0.7); ev(T(98), 'swoosh_up', 0.6); ev(T(99), 'pop'); ev(T(100), 'click', 0.5); ev(T(106), 'riser', 0.25); ev(T(110), 'swipe', 0.5); ev(T(111), 'ding', 0.5)
ev(T(117), 'boom', 0.5); ev(T(118), 'ding', 0.6); ev(T(119), 'pop'); ev(T(122), 'alert', 0.6); ev(T(129), 'swoosh_up', 0.5); ev(T(130), 'trin', 0.5)

# ---------- S7 trappola e come evitarla ----------
def s7(t):
    if t < T(144):
        img = Y.red_silhouette_bg(t)
        img = SP(img, lambda b: Y.stamp(b, 'TRAPPOLA', (Y.W // 2, 360), 120, Y.RED, -5), t, T(135), enter='stamp', idle='wobble', seed=22, dur=0.3, amp=0.4)
        img = Y.letter_rise(img, 'LATERALE', (Y.W // 2, 580), 130, Y.WHITE, t, T(139))
        d = ImageDraw.Draw(img)
        if t > T(139):
            pts = [(120 + i * 28, 900 + 70 * math.sin(i * 1.3) * (1 if i % 3 else 0.6)) for i in range(31)]
            d.line(pts[:max(2, int(31 * Y.ease((t - T(139)) / 1.2)))], fill=Y.GOLD, width=8, joint='curve')
            d.line([(120, 820), (960, 820)], fill=(120, 120, 130), width=2); d.line([(120, 980), (960, 980)], fill=(120, 120, 130), width=2)
        img = SP(img, lambda b: Y.mixed_title(ImageDraw.Draw(b), [('senza una', 'serif', 80, Y.WHITE), ('SPINTA CHIARA', 'big', 100, Y.RED)], 1260), t, T(140), enter='pop', idle='wobble', seed=23, amp=0.5)
        img = Y.camera(img, t, CUTS[6], punches=[T(135), T(139), T(143)], shakes=[T(135), T(143)])
        return Y.color_flash(img, t, [T(135), T(143)], Y.RED, 0.15, 0.3), True
    img = Y.grid_paper()
    img = SP(img, lambda b: Y.mixed_title(ImageDraw.Draw(b), [('come', 'serif', 96, Y.INK), ('EVITARLA', 'big', 124, Y.GREEN_K)], 330), t, T(144), enter='drop', idle='float', seed=24)
    def row(b, y, parts, t0):
        d = ImageDraw.Draw(b); d.rounded_rectangle((70, y - 80, 1010, y + 80), radius=26, fill=Y.WHITE, outline=Y.GREEN_K, width=5)
        Y.mixed_title(d, parts, y + 26, cx=600); a = Y.ease((t - t0) / 0.35)
        if a > 0: Y.icon(d, 'spunta', 150, y, 80, a, Y.GREEN_K, 10, 3)
    img = SP(img, lambda b: row(b, 580, [('solo dopo una', 'serif', 56, Y.INK), ('SPINTA NETTA', 'big', 80, Y.GREEN_K)], T(152)), t, T(146), enter='left', idle='float', seed=25, amp=0.5)
    if t > T(153): img = SP(img, lambda b: row(b, 810, [('a favore del', 'serif', 56, Y.INK), ('TREND DI H1', 'big', 80, Y.GREEN_K)], T(158)), t, T(153), enter='right', idle='float', seed=26, amp=0.5)
    if t > T(152):
        d = ImageDraw.Draw(img); Y.stroke(d, [(250, 1300), (420, 1150), (520, 1180), (760, 980)], Y.ease((t - T(152)) / 0.6), Y.GREEN_K, 9, seed=37, amp=1.5)
    img = Y.camera(img, t, T(144), punches=[T(145), T(152), T(156), T(158)], shakes=[T(152)], push=0.04)
    img = Y.flash(img, t, [T(144)], 0.18)
    return Y.color_flash(img, t, [T(152), T(158)], Y.GREEN, 0.12, 0.22), False
ev(CUTS[6], 'boom', 0.5); ev(T(135), 'stamp'); ev(T(135) + 0.05, 'glitch', 0.5); ev(T(139), 'swoosh_up', 0.5); ev(T(139) + 0.1, 'riser', 0.3); ev(T(140), 'pop'); ev(T(143), 'alert', 0.5)
ev(T(144), 'whoosh', 0.8); ev(T(145), 'pop'); ev(T(146), 'swipe', 0.5); ev(T(152), 'ding'); ev(T(153), 'swipe', 0.5); ev(T(156), 'pop', 0.5); ev(T(158), 'ding')

# ---------- S8 RAGGI BLU: scrivimi CHECKLIST ----------
def s8(t):
    img = Y.sunburst_bg(t, col=(20, 50, 120), col2=(8, 14, 34)); img = Y.dust(img, t, 40, 5, Y.ICE, 40)
    img = SP(img, lambda b: Y.mixed_title(ImageDraw.Draw(b), [('scrivimi', 'serif', 100, Y.WHITE)], 420), t, T(159), enter='drop', idle='float', seed=27)
    img = SP(img, lambda b: Y.glow_text(b, 'CHECKLIST', (Y.W // 2, 590), 190, Y.GOLD, (130, 90, 20)), t, T(160), enter='stamp', idle='breathe', seed=28, dur=0.3)
    img = SP(img, lambda b: Y.mixed_title(ImageDraw.Draw(b), [('in', 'serif', 90, Y.WHITE), ('PRIVATO', 'big', 120, Y.WHITE)], 800), t, T(161), enter='rise', idle='float', seed=29)
    img = Y.notification(img, 'Messaggi', '@yard.fx', 'CHECKLIST', 900, (t - T(162)) / 0.4, Y.GOLD)
    img = SP(img, lambda b: Y.key_box(ImageDraw.Draw(b), 'GRATIS', (Y.W // 2, 1250), 90, Y.ease((t - T(167)) / 0.35)), t, T(167), enter='stamp', idle='breathe', seed=30, dur=0.3)
    img = Y.camera(img, t, CUTS[7], punches=[T(160), T(162), T(167)], shakes=[T(160)])
    return Y.color_flash(img, t, [T(160), T(167)], Y.GOLD, 0.14, 0.3), True
ev(CUTS[7], 'swoosh_up', 0.6); ev(T(159), 'pop'); ev(T(160), 'stamp', 0.7); ev(T(160) + 0.05, 'ding', 0.6); ev(T(161), 'swoosh_up', 0.5); ev(T(162), 'bubble'); ev(T(167), 'coin')

# ---------- S9 CTA ----------
CTA_T = [T(173), T(176), T(178), T(181)]
def s9(t):
    img = Y.night_bg(t); img = Y.dust(img, t, 50, 17, Y.GOLD, 55)
    img = SP(img, lambda b: Y.mixed_title(ImageDraw.Draw(b), [('se ti è stata', 'serif', 90, Y.WHITE), ('UTILE', 'big', 110, Y.GOLD)], 420), t, CUTS[8], enter='drop', idle='float', seed=33)
    img = Y.cta_four(img, t, CTA_T, 'FIBONACCI', y0=640)
    return Y.camera(img, t, CUTS[8], punches=CTA_T, push=0.03), True
ev(CUTS[8], 'swoosh_up'); ev(T(172), 'pop'); ev(CTA_T[0], 'pop'); ev(CTA_T[1], 'pop_hi'); ev(CTA_T[1] + 0.05, 'bubble', 0.6); ev(CTA_T[2], 'bubble'); ev(T(179), 'pop', 0.5); ev(CTA_T[3], 'swoosh_up'); ev(CTA_T[3] + 0.1, 'coin')

def outro(t):
    s = t - CUTS[9]; img = Y.night_bg(t); img = Y.light_beams(img, t); img = Y.dust(img, t, 50, 19, Y.GOLD, 60)
    img = Y.pulse_rings(img, Y.W // 2, 700, s, Y.GOLD, 1.4, 3, 420)
    img = Y.logo_reveal(img, t, CUTS[9] + 0.05, Y.W // 2, 700, 400)
    img = Y.telegram_cta(img, t, CUTS[9] + 1.2, 1150, line='' if TIKTOK else 'CERCAMI SU TELEGRAM')
    img = Y.camera(img, t, CUTS[9], punches=[CUTS[9] + 0.6, CUTS[9] + 1.75], shakes=[CUTS[9] + 1.75], push=0.05)
    return Y.flash(img, t, [CUTS[9]], 0.18), True
ev(CUTS[9], 'boom', 0.8); ev(CUTS[9] + 0.05, 'whoosh', 0.8); ev(CUTS[9] + 0.6, 'trin', 0.8); ev(CUTS[9] + 0.75, 'swoosh_up', 0.5)
ev(CUTS[9] + 1.2, 'whoosh', 0.9); ev(CUTS[9] + 1.45, 'pop'); ev(CUTS[9] + 1.75, 'stamp', 0.7); ev(CUTS[9] + 1.8, 'coin')
for c in CUTS[1:-1]: ev(c - 0.15, 'whoosh', 0.9)

SC = [s1, s2, s3, s4, s5, s6, s7, s8, s9]
def scene(t):
    for i in range(len(SC)):
        if CUTS[i] <= t < CUTS[i + 1]: return SC[i](t)
    return outro(t)
def frame(t):
    img, dark = scene(t)
    for i, c in enumerate(CUTS[1:-1]):
        if c <= t < c + TD and i < len(TRANS):
            prev, _ = scene(c - 0.01); p = (t - c) / TD
            img = {'whip': lambda: Y.whip(prev, img, p, 1), 'whip_v': lambda: Y.whip_v(prev, img, p, 1), 'blur': lambda: Y.blur_cross(prev, img, p), 'zoom': lambda: Y.zoom_through(prev, img, p), 'wipe': lambda: Y.circle_wipe(prev, img, p)}[TRANS[i]]()
    img = Y.captions_pop(img, t, WORDS, G, KEYS, dark, end=CUTS[8] - 0.05)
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
NAME = 'yardfx_strategia7_fibonacci'
if __name__ == '__main__':
    import subprocess
    m = sys.argv[1]
    if m == 'preview':
        Y.contact_sheet(frame, [float(x) for x in sys.argv[2:]], os.path.join(D, 'preview.png'), w=180)
    elif m == 'main':
        enc(os.path.join(D, 'main.mp4'), 0, int(CUTS[9] * Y.FPS))
    elif m == 'outro':
        enc(os.path.join(D, 'outro_tt.mp4' if TIKTOK else 'outro_ig.mp4'), int(CUTS[9] * Y.FPS), int(DUR * Y.FPS))
    elif m == 'mix':
        S.music(os.path.join(D, 'base.wav'), DUR, 96, 'tensione')
        a = S.mix(os.path.join(D, 'audio.m4a'), DUR, voce=os.path.join(D, 'voce.mp3'), musica=os.path.join(D, 'base.wav'), eventi=EV, music_db=-16)
        for tag in ['ig', 'tt']:
            lst = os.path.join(D, f'list_{tag}.txt'); open(lst, 'w').write(f"file 'main.mp4'\nfile 'outro_{tag}.mp4'\n")
            subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-i', a, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'copy', '-shortest', '-movflags', '+faststart',
                            os.path.join(D, f'{NAME}_{"instagram" if tag == "ig" else "tiktok"}.mp4')], check=True)
        print('ok', DUR, len(EV))
