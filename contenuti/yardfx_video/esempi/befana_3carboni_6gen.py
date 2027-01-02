"""La Befana e i 3 carboni del trading (mer 6/1/2027 ore 10:00, al posto di «I miei 4 numeri», in attesa degli screenshot MT5).
3 errori: entrare senza stop · raddoppiare il lotto per recuperare · entrare nei primi minuti dopo una news (aggancio al NFP di ven 8/1 14:30).
Nessuna promessa di guadagno: «il carbone resta fuori dal tuo conto» + «il trading comporta sempre dei rischi».
1 HOOK    NOTTE      T0   carbone · TE LO PORTI DA SOLO · 3 ERRORI
2 INTRO   POSTER     T25  GLI ERRORI CHE VEDO PIÙ SPESSO · IL TERZO: IL PIÙ PERICOLOSO · QUESTO VENERDÌ
3 UNO     TERMINALE  T44  ENTRARE SENZA STOP · crollo senza freno · SETTIMANE DI LAVORO · LO STOP PRIMA DI ENTRARE
4 LOOP    NERO-ROSSO T80  IL SECONDO È PEGGIO · DOPO UNA PERDITA
5 DUE     QUADERNO   T91  RADDOPPIARE IL LOTTO · 1 lotto stop → 2 lotti stop · LA PERDITA RADDOPPIA · LOTTO UGUALE
6 LOOP    RAGGI ORO  T125 E IL TERZO? · VENERDÌ
7 TRE     TERMINALE  T133 PRIMI MINUTI DOPO UNA NEWS · VEN 14:30 NFP · candele impazzite · COSTO PER ENTRARE · A CANDELA CHIUSA
8 FRASE   NOTTE      T174 3 carboni barrati · IL CARBONE RESTA FUORI · IL TRADING COMPORTA RISCHI
9 CTA T199 (CARBONE) · 10 INVITO T218
MUSICA: S.music_carillon, music_db -20 (5/1 piano, 4/1 guitar)."""
import sys, os, math, json, subprocess
sys.path.insert(0, '/home/user/bot-telegram/contenuti/yardfx_video'); import yardfx as Y; import suoni as S
from PIL import Image, ImageDraw
D = os.path.dirname(os.path.abspath(__file__))
WORDS = json.load(open(os.path.join(D, 'words.json')))
TIKTOK = os.environ.get('TIKTOK') == '1'
G = Y.make_groups(WORDS)
T = lambda i: WORDS[i][1]
LAST_TT = 224
TT_CUT = (WORDS[LAST_TT][2] + WORDS[LAST_TT + 1][1]) / 2
VEND = (TT_CUT - 0.25) if TIKTOK else WORDS[-1][2]
KEYS = {1, 4, 9, 13, 18, 21, 24, 31, 33, 37, 43, 45, 48, 53, 58, 65, 69, 71, 73, 79, 84, 90, 92, 95, 97, 101, 104, 109, 117, 124, 127, 128, 132, 134, 138, 141, 146, 149, 152, 158, 165, 169, 173, 175, 177, 181, 187, 192, 198}
CUTS = [0, T(25), T(44), T(80), T(91), T(125), T(133), T(174), T(199), T(218), VEND + 0.3]
OUT_LEN = 3.8 if TIKTOK else 2.6; DUR = CUTS[-1] + OUT_LEN
TRANS = ['zoom', 'tear', 'whip', 'wipe', 'blur', 'whip_v', 'zoom', 'wipe', 'zoom']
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

COAL = (46, 44, 48); COAL2 = (70, 68, 74)
def coal(d, cx, cy, s=1.0):
    """mucchietto di carbone: 5 sassi scuri con riflessi"""
    for dx, dy, r in ((-60, 20, 55), (0, 0, 70), (60, 25, 55), (-25, -50, 45), (35, -45, 42)):
        x, y, r = cx + dx * s, cy + dy * s, r * s
        d.polygon([(x - r, y), (x - r * 0.6, y - r * 0.8), (x + r * 0.3, y - r), (x + r, y - r * 0.2), (x + r * 0.7, y + r * 0.7), (x - r * 0.4, y + r * 0.8)], fill=COAL, outline=COAL2)
        d.line([(x - r * 0.4, y - r * 0.5), (x + r * 0.1, y - r * 0.7)], fill=(120, 118, 125), width=max(2, int(4 * s)))
def badge(b, n, s, dark=True, size=64):
    d = ImageDraw.Draw(b); coal(d, 190, 290, 0.45)
    d.text((190, 290), str(n), font=Y.F(Y.BIG, 56), fill=Y.GOLD, anchor='mm')
    d.text((275, 290), s, font=Y.F(Y.BIG, size), fill=Y.WHITE if dark else INK, anchor='lm'); return b

# 1 HOOK
def s1(t):
    img = Y.night_bg(t); img = Y.dust(img, t, 70, 3, Y.WHITE, 60)
    img = SP(img, lambda b: title(b, [('la', 'serif', 80, Y.WHITE), ('BEFANA', 'big', 130, Y.GOLD)], 300), t, -0.3, enter='drop', idle='float', seed=1)
    if t > T(4): img = SP(img, lambda b: coal(ImageDraw.Draw(b), CX, 560, 1.3) or b, t, T(4), enter='stamp', idle='float', seed=2, dur=0.3)
    if t > T(4): img = SP(img, lambda b: big(b, 'CARBONE', (CX, 720), 90, Y.MUTE), t, T(4), enter='rise', idle='float', seed=3)
    if t > T(10): img = SP(img, lambda b: title(b, [('nel trading', 'serif', 64, Y.WHITE)], 880), t, T(10), enter='rise', idle='float', seed=4)
    if t > T(14): img = SP(img, lambda b: big(b, 'TE LO PORTI DA SOLO', (CX, 990), 92, Y.RED), t, T(14), enter='stamp', idle='wobble', seed=5, dur=0.3)
    if t > T(19): img = SP(img, lambda b: Y.stamp(b, '3 ERRORI', (CX, 1170), 140, Y.GOLD, -5), t, T(19), enter='stamp', idle='wobble', seed=6, dur=0.3, amp=0.4)
    img = Y.camera(img, t, 0, punches=[T(1), T(4), T(9), T(18), T(21)], shakes=[T(18)])
    return Y.color_flash(img, t, [T(14)], Y.RED, 0.12, 0.22), True
ev(0, 'boom', 0.5); ev(0.05, 'trin', 0.5); ev(T(4), 'stamp', 0.7); ev(T(10), 'whoosh', 0.4); ev(T(14), 'boom', 0.4); ev(T(14) + 0.05, 'stamp', 0.6); ev(T(19), 'stamp', 0.8)

# 2 INTRO
def s2(t):
    img = Y.poster_bg(t)
    img = SP(img, lambda b: (big(b, 'GLI ERRORI', (CX, 340), 110, INK), title(b, [('che vedo', 'serif', 70, INK), ('PIÙ SPESSO', 'big', 90, Y.GOLDK)], 470))[0] or b, t, T(25), enter='drop', idle='float', seed=7)
    for k, (s_, tt) in enumerate([('1', T(25) + 0.3), ('2', T(25) + 0.5), ('3', T(32))]):
        if t > tt:
            img = SP(img, lambda b, s_=s_, k=k: (coal(ImageDraw.Draw(b), 330 + k * 210, 700, 0.75), big(b, s_, (330 + k * 210, 700), 70, Y.GOLD))[0] or b, t, tt, enter='pop', idle='float', seed=8 + k)
    if t > T(33): img = SP(img, lambda b: Y.stamp(b, 'IL PIÙ PERICOLOSO', (CX, 930), 88, Y.RED, -4), t, T(36), enter='stamp', idle='wobble', seed=11, dur=0.3, amp=0.4) if t > T(36) else img
    if t > T(39): img = SP(img, lambda b: Y.pill(ImageDraw.Draw(b), 'PUOI FARLO QUESTO VENERDÌ', (CX, 1090), Y.GOLDK, 52, filled=True) or b, t, T(39), enter='pop', idle='breathe', seed=12)
    img = Y.camera(img, t, CUTS[1], punches=[T(29), T(33), T(37), T(43)], shakes=[T(37)], push=0.03)
    return Y.color_flash(img, t, [T(36)], Y.RED, 0.1, 0.2), False
ev(T(25), 'click', 0.6); ev(T(25) + 0.3, 'pop', 0.4); ev(T(25) + 0.5, 'pop', 0.4); ev(T(32), 'pop_hi', 0.5); ev(T(36), 'stamp', 0.8); ev(T(39), 'swoosh_up', 0.4)

# 3 UNO: senza stop
def s3(t):
    img = Y.term_bg(); img = Y.dust(img, t, 20, 5, Y.RED, 20)
    img = SP(img, lambda b: badge(b, 1, 'ENTRARE SENZA STOP', size=62), t, T(44), enter='left', idle='float', seed=13)
    d = ImageDraw.Draw(img); box = (150, 420, 930, 1000)
    d.rounded_rectangle(box, radius=22, fill=(16, 18, 24), outline=(70, 70, 80), width=3)
    if t > T(46):
        d.rounded_rectangle((180, 470, 380, 520), radius=24, fill=Y.GREEN); d.text((280, 495), 'COMPRO', font=Y.F(Y.BIG, 34), fill=(255, 255, 255), anchor='mm')
        for xx in range(180, 900, 26): d.line([(xx, 540), (xx + 14, 540)], fill=(150, 150, 160), width=3)
    if t > T(49): d.text((905, 505), 'NESSUNO STOP', font=Y.F(Y.BIG, 36), fill=Y.MUTE, anchor='rm')
    if t > T(55):
        pts = [(190, 540), (280, 520), (360, 600), (430, 580), (520, 700), (600, 680), (690, 820), (770, 800), (880, 960)]
        a = E((t - T(55)) / max(0.6, T(62) - T(55))); n = max(2, int(len(pts) * a) + 1)
        Y.stroke(d, pts[:n], 1, Y.RED, 8, seed=3)
        if a > 0.95: Y.dashed_arrow(d, 880, 560, 880, 940, E((t - T(62)) / 0.4), Y.RED, 5, 16)
    if t > T(63): img = SP(img, lambda b: big(b, 'UNA SOLA OPERAZIONE', (CX, 1080), 66, Y.WHITE), t, T(63), enter='rise', idle='float', seed=14)
    if t > T(67): img = SP(img, lambda b: Y.stamp(b, 'SETTIMANE DI LAVORO', (CX, 1210), 80, Y.RED, -4), t, T(69), enter='stamp', idle='wobble', seed=15, dur=0.3, amp=0.4) if t > T(69) else img
    if t > T(72): img = SP(img, lambda b: card(b, (150, 1320, 930, 1430), (10, 50, 30), Y.GREEN, 'LO STOP PRIMA DI ENTRARE. SEMPRE.', 50, Y.GREEN), t, T(72), enter='pop', idle='float', seed=16)
    img = Y.camera(img, t, CUTS[2], punches=[T(45), T(48), T(53), T(58), T(65), T(71), T(73), T(79)], shakes=[T(69)], push=0.03)
    return Y.color_flash(img, t, [T(69)], Y.RED, 0.12, 0.22), True
ev(T(44), 'swipe', 0.6); ev(T(46), 'pop', 0.5); ev(T(49), 'click', 0.4); ev(T(55), 'whoosh', 0.5); ev(T(62), 'alert', 0.5); ev(T(63), 'pop', 0.4); ev(T(69), 'stamp', 0.8); ev(T(72), 'ding', 0.6); ev(T(79), 'pop_hi', 0.5)

# 4 LOOP
def s4(t):
    img = Y.red_silhouette_bg(t)
    img = SP(img, lambda b: title(b, [('il secondo è', 'serif', 80, Y.WHITE)], 620), t, T(80), enter='drop', idle='float', seed=17)
    if t > T(83): img = SP(img, lambda b: big(b, 'ANCORA PEGGIO', (CX, 780), 130, Y.WHITE), t, T(83), enter='stamp', idle='wobble', seed=18, dur=0.3)
    if t > T(87): img = Y.letter_rise(img, 'DOPO UNA PERDITA', (CX, 960), 100, Y.RED, t, T(87))
    img = Y.camera(img, t, CUTS[3], punches=[T(84), T(90)], shakes=[T(84)])
    return Y.color_flash(img, t, [T(84)], Y.RED, 0.14, 0.26), True
ev(T(80), 'riser', 0.3); ev(T(83), 'stamp', 0.7); ev(T(87), 'boom', 0.4)

# 5 DUE: raddoppiare il lotto
def lotbox(b, x, y, lab, w, col, txt):
    d = ImageDraw.Draw(b); d.rounded_rectangle((x - w / 2, y - 70, x + w / 2, y + 70), radius=20, fill=(255, 255, 255), outline=col, width=6)
    d.text((x, y - 18), lab, font=Y.F(Y.BIG, 64), fill=col, anchor='mm'); d.text((x, y + 40), txt, font=Y.F(Y.MONO, 30), fill=INK, anchor='mm'); return b
def s5(t):
    img = Y.grid_paper()
    img = SP(img, lambda b: badge(b, 2, 'RADDOPPIARE IL LOTTO', dark=False, size=62), t, T(91), enter='left', idle='float', seed=19)
    if t > T(98): img = SP(img, lambda b: lotbox(b, 290, 520, '1 LOTTO', 300, INK, 'operazione 1'), t, T(98), enter='pop', idle='float', seed=20)
    if t > T(100): img = SP(img, lambda b: Y.stamp(b, 'STOP', (290, 650), 60, Y.RED, -8), t, T(100), enter='stamp', idle='wobble', seed=21, dur=0.3, amp=0.3)
    d = ImageDraw.Draw(img)
    if t > T(102): Y.hand(d, 'voglio rifarmi subito', (CX, 760), 48, (40, 90, 170), E((t - T(102)) / 0.8))
    if t > T(105): img = SP(img, lambda b: lotbox(b, 720, 520, '2 LOTTI', 380, Y.RED, 'operazione 2'), t, T(105), enter='pop', idle='float', seed=22)
    d = ImageDraw.Draw(img)
    if t > T(105): Y.arrow(d, 450, 520, 520, 520, E((t - T(105)) / 0.3), INK, 6, 9)
    if t > T(110): img = SP(img, lambda b: Y.stamp(b, 'STOP', (720, 650), 60, Y.RED, -8), t, T(111), enter='stamp', idle='wobble', seed=23, dur=0.3, amp=0.3) if t > T(111) else img
    if t > T(115): img = SP(img, lambda b: big(b, 'LA PERDITA RADDOPPIA', (CX, 900), 80, Y.RED), t, T(115), enter='stamp', idle='wobble', seed=24, dur=0.3)
    if t > T(118): img = SP(img, lambda b: card(b, (150, 1040, 930, 1160), (230, 245, 235), Y.GREEN_K, 'DOPO UNO STOP: LOTTO UGUALE', 56, Y.GREEN_K), t, T(118), enter='rise', idle='float', seed=25)
    img = Y.camera(img, t, CUTS[4], punches=[T(92), T(95), T(101), T(104), T(109), T(117), T(124)], shakes=[T(117)], push=0.03)
    return Y.color_flash(img, t, [T(115)], Y.RED, 0.1, 0.2), False
ev(T(91), 'click', 0.6); ev(T(98), 'pop', 0.5); ev(T(100), 'stamp', 0.6); ev(T(102), 'whoosh', 0.3); ev(T(105), 'swoosh_up', 0.5); ev(T(111), 'stamp', 0.7); ev(T(115), 'boom', 0.4); ev(T(118), 'ding', 0.6)

# 6 LOOP raggi oro
def s6(t):
    img = Y.sunburst_bg(t); img = Y.dust(img, t, 40, 5, Y.GOLD, 40)
    img = SP(img, lambda b: title(b, [('e il', 'serif', 90, Y.WHITE), ('TERZO?', 'big', 150, Y.GOLD)], 720), t, T(125), enter='drop', idle='float', seed=26)
    if t > T(128): img = SP(img, lambda b: big(b, 'VENERDÌ LO RISCHIANO IN TANTI', (CX, 930), 64, Y.WHITE), t, T(128), enter='rise', idle='float', seed=27)
    img = Y.camera(img, t, CUTS[5], punches=[T(127), T(132)], shakes=[T(127)])
    return Y.color_flash(img, t, [T(127)], Y.GOLD, 0.14, 0.26), True
ev(T(125), 'riser', 0.35); ev(T(127), 'boom', 0.45); ev(T(128), 'whoosh', 0.4)

# 7 TRE: primi minuti dopo una news
SPIKE = [(100, 101), (101, 100.5), (100.5, 101.2), (101.2, 108), (108, 97), (97, 105), (105, 99), (99, 103)]
def s7(t):
    img = Y.term_bg(); img = Y.dust(img, t, 20, 7, Y.ICE, 20)
    img = SP(img, lambda b: badge(b, 3, 'PRIMI MINUTI DOPO UNA NEWS', size=52), t, T(133), enter='left', idle='float', seed=28)
    if t > T(142): img = SP(img, lambda b: Y.pill(ImageDraw.Draw(b), 'VENERDÌ 14:30 · NFP', (CX, 420), Y.GOLD, 50, filled=True) or b, t, T(142), enter='pop', idle='breathe', seed=29)
    d = ImageDraw.Draw(img); box = (150, 490, 930, 1060)
    d.rounded_rectangle(box, radius=22, fill=(16, 18, 24), outline=(70, 70, 80), width=3)
    Yp = lambda p: 1020 - (p - 95) / 15 * 480
    k = 3 if t < T(150) else min(len(SPIKE), 3 + int((t - T(150)) / 0.35) + 1)
    for i in range(k):
        o, c = SPIKE[i]; x = 240 + i * 90; col = Y.GREEN if c > o else Y.RED
        hi, lo = max(o, c) + (1.5 if i >= 3 else 0.3), min(o, c) - (1.5 if i >= 3 else 0.3)
        d.line([(x, Yp(hi)), (x, Yp(lo))], fill=col, width=5); d.rectangle((x - 24, Yp(max(o, c)), x + 24, Yp(min(o, c))), fill=col)
    if t > T(147):
        x = 240 + 3 * 90 - 45; d.line([(x, 510), (x, 1040)], fill=Y.GOLD, width=3); d.text((x + 10, 530), '14:30', font=Y.F(Y.COND, 34), fill=Y.GOLD, anchor='lm')
    if t > T(155): img = SP(img, lambda b: big(b, 'SU E GIÙ', (760, 580), 60, Y.RED), t, T(155), enter='stamp', idle='wobble', seed=30, dur=0.3)
    if t > T(160): img = SP(img, lambda b: Y.pill(ImageDraw.Draw(b), 'IL COSTO PER ENTRARE SI ALLARGA', (CX, 1140), Y.RED, 44) or b, t, T(160), enter='pop', idle='float', seed=31)
    if t > T(166): img = SP(img, lambda b: card(b, (150, 1230, 930, 1350), (10, 50, 30), Y.GREEN, 'IO ASPETTO: DECIDO A CANDELA CHIUSA', 46, Y.GREEN), t, T(166), enter='rise', idle='float', seed=32)
    img = Y.camera(img, t, CUTS[6], punches=[T(134), T(138), T(141), T(146), T(149), T(152), T(158), T(165), T(169), T(173)], shakes=[T(152)], push=0.03)
    return Y.color_flash(img, t, [T(150) + 0.35], Y.RED, 0.1, 0.2), True
ev(T(133), 'swipe', 0.6); ev(T(142), 'pop', 0.5); ev(T(147), 'click', 0.4); [ev(T(150) + 0.35 * k, 'glitch' if k % 2 else 'alert', 0.35) for k in range(5)]; ev(T(155), 'stamp', 0.6); ev(T(160), 'pop', 0.4); ev(T(166), 'ding', 0.6)

# 8 FRASE finale
def s8(t):
    img = Y.night_bg(t); img = Y.dust(img, t, 50, 13, Y.WHITE, 45)
    rows = [('NIENTE STOP', T(174)), ('LOTTO RADDOPPIATO', T(176)), ('NEWS NEI PRIMI MINUTI', T(178))]
    for k, (s_, tt) in enumerate(rows):
        if t < tt: continue
        y = 330 + k * 150
        img = SP(img, lambda b, s_=s_, y=y: (coal(ImageDraw.Draw(b), 230, y, 0.45), ImageDraw.Draw(b).text((310, y), s_, font=Y.F(Y.BIG, 64), fill=Y.WHITE, anchor='lm'))[0] or b, t, tt, enter='left', idle='float', seed=33 + k)
        if t > T(182): Y.stroke(ImageDraw.Draw(img), [(290, y), (290 + 600 * E((t - T(182) - k * 0.15) / 0.3), y)], 1, Y.RED, 8, seed=k + 3)
    if t > T(185): img = SP(img, lambda b: (big(b, 'IL CARBONE RESTA', (CX, 860), 90, Y.GOLD), big(b, 'FUORI DAL TUO CONTO', (CX, 970), 80, Y.WHITE))[0] or b, t, T(185), enter='stamp', idle='breathe', seed=36, dur=0.3)
    if t > T(193): img = SP(img, lambda b: Y.pill(ImageDraw.Draw(b), 'IL TRADING COMPORTA SEMPRE DEI RISCHI', (CX, 1120), Y.MUTE, 40) or b, t, T(193), enter='pop', idle='float', seed=37)
    img = Y.camera(img, t, CUTS[7], punches=[T(175), T(177), T(181), T(187), T(192)], push=0.03)
    return img, True
ev(T(174), 'swipe', 0.4); ev(T(176), 'swipe', 0.4); ev(T(178), 'swipe', 0.4); ev(T(182), 'glitch', 0.4); ev(T(185), 'trin', 0.6); ev(T(193), 'pop', 0.4)

# 9 CTA
CTA_T = [T(205), T(206), T(210), T(213)]
def s9(t):
    img = Y.night_bg(t); img = Y.dust(img, t, 50, 17, Y.GOLD, 55)
    img = SP(img, lambda b: title(b, [('se ti è stato', 'serif', 80, Y.WHITE), ('UTILE', 'big', 110, Y.GOLD)], 230), t, T(199), enter='drop', idle='float', seed=46)
    if t > T(204): img = SP(img, lambda b: Y.pill(ImageDraw.Draw(b), 'SALVALO', (CX, 345), Y.GOLD, 46, filled=True) or b, t, T(204), enter='stamp', idle='breathe', seed=47, dur=0.3)
    img = Y.cta_four(img, t, CTA_T, 'CARBONE', y0=560)
    return Y.camera(img, t, CUTS[8], punches=[T(204)] + CTA_T, push=0.03), True
ev(T(199), 'pop'); ev(T(203), 'pop_hi', 0.5); ev(T(204), 'stamp', 0.6); ev(CTA_T[0], 'pop'); ev(CTA_T[1], 'pop_hi'); ev(CTA_T[1] + 0.05, 'bubble', 0.6); ev(CTA_T[2], 'bubble'); ev(CTA_T[3], 'swoosh_up'); ev(CTA_T[3] + 0.1, 'coin')

# 9 INVITO IN PRIVATO
def bubble_icon(d, cx, cy, s, col):
    d.rounded_rectangle((cx - s, cy - s * 0.7, cx + s, cy + s * 0.55), radius=int(s * 0.35), outline=col, width=10)
    d.polygon([(cx - s * 0.45, cy + s * 0.5), (cx - s * 0.75, cy + s * 0.95), (cx - s * 0.1, cy + s * 0.5)], fill=col)
    for k in (-1, 0, 1): d.ellipse((cx + k * s * 0.45 - 12, cy - 12 - s * 0.08, cx + k * s * 0.45 + 12, cy + 12 - s * 0.08), fill=col)
def link_icon(d, cx, cy, s, col):
    for dx in (-0.35, 0.35): d.rounded_rectangle((cx + dx * s - s * 0.45, cy - s * 0.22, cx + dx * s + s * 0.45, cy + s * 0.22), radius=int(s * 0.22), outline=col, width=10)
def s10(t):
    img = Y.night_bg(t); img = Y.light_beams(img, t); img = Y.dust(img, t, 40, 23, Y.GOLD, 45)
    img = SP(img, lambda b: title(b, [('se vuoi più', 'serif', 76, Y.WHITE), ('INFORMAZIONI', 'big', 104, Y.GOLD)], 330), t, T(218), enter='drop', idle='float', seed=34)
    if t > T(222):
        img = SP(img, lambda b: bubble_icon(ImageDraw.Draw(b), CX, 620, 130, Y.WHITE) or b, t, T(222), enter='pop', idle='float', seed=35)
        img = SP(img, lambda b: big(b, 'SCRIVIMI IN PRIVATO', (CX, 860), 76, Y.WHITE), t, T(222) + 0.1, enter='stamp', idle='breathe', seed=36, dur=0.3)
    if not TIKTOK and t > T(225):
        img = SP(img, lambda b: title(b, [('o', 'serif', 70, Y.WHITE)], 1010), t, T(225), enter='pop', idle='float', seed=37)
        img = SP(img, lambda b: link_icon(ImageDraw.Draw(b), CX, 1160, 120, Y.GOLD) or b, t, T(228), enter='pop', idle='float', seed=38)
        img = SP(img, lambda b: big(b, 'CLICCA IL LINK IN BIO', (CX, 1330), 76, Y.GOLD), t, T(226), enter='stamp', idle='breathe', seed=39, dur=0.3)
    img = Y.camera(img, t, CUTS[9], punches=[T(221), T(222), T(228)], push=0.03)
    return Y.color_flash(img, t, [T(222)], Y.GOLD, 0.1, 0.2), True
ev(T(218), 'pop'); ev(T(221), 'pop_hi', 0.5); ev(T(222), 'bubble'); ev(T(222) + 0.1, 'stamp', 0.6)
if not TIKTOK: ev(T(225), 'pop', 0.5); ev(T(228), 'click', 0.7); ev(T(226), 'stamp', 0.6)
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
NAME = 'yardfx_befana_3carboni_6gen'
if __name__ == '__main__':
    m = sys.argv[1]; tag = 'tt' if TIKTOK else 'ig'
    if m == 'preview':
        Y.contact_sheet(frame, [float(x) for x in sys.argv[2:]], os.path.join(D, 'preview.png'), w=int(os.environ.get('PW','180')))
    elif m == 'main':
        enc(os.path.join(D, 'main.mp4'), 0, int(CUTS[9] * Y.FPS))
    elif m == 'tail':
        enc(os.path.join(D, f'tail_{tag}.mp4'), int(CUTS[9] * Y.FPS), int(DUR * Y.FPS))
    elif m == 'mix':
        S.music_carillon(os.path.join(D, f'base_{tag}.wav'), DUR)
        v = os.path.join(D, 'voce.mp3')
        if TIKTOK:
            v = os.path.join(D, 'voce_tt.wav'); Y.cut_voice(os.path.join(D, 'voce.mp3'), WORDS, LAST_TT, v)
        a = S.mix(os.path.join(D, f'audio_{tag}.m4a'), DUR, voce=v, musica=os.path.join(D, f'base_{tag}.wav'), eventi=EV, music_db=-20)
        lst = os.path.join(D, f'list_{tag}.txt'); open(lst, 'w').write(f"file 'main.mp4'\nfile 'tail_{tag}.mp4'\n")
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-i', a, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'copy', '-shortest', '-movflags', '+faststart',
                        os.path.join(D, f'{NAME}_{"tiktok" if TIKTOK else "instagram"}.mp4')], check=True)
        print('ok', DUR, len(EV))
