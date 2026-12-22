"""Mindset gio 24/12/2026: «Perché a Natale non opero». Struttura in 8 pezzi + invito in privato.
Vigilia (mercati che chiudono prima), 25/12 mercati chiusi, pochi ordini, spread più larghi, movimenti finti che prendono lo stop.
1 HOOK   CREMA       T0   OGGI NON FACCIO TRADING (timbro) · pensaci DUE VOLTE anche tu
2 INTRO  BLUEPRINT   T14  ti spiego PERCHÉ · e cosa faccio AL POSTO DEL TRADING
3 CORPO  QUADERNO    T24  fogli di calendario 24 VIGILIA / 25 CHIUSI · valigia «in vacanza» · POCHI ORDINI
4 LOOP   NERO-ROSSO  T47  ma il problema VERO non è questo
5 CORPO  TERMINALE   T54  spread che si allarga (bid/ask) · candela con lo spike che prende lo stop e torna · NON È UN MERCATO NORMALE
6 LOOP   RAGGI ORO   T91  e allora COSA FACCIO?
7 CORPO  QUADERNO    T95  lista con spunte: rileggo il DIARIO · segno gli ERRORI · REGOLE 2027 · timbro ANCHE NON OPERARE È UNA DECISIONE
8 CTA    NOTTE       T121 4 paletti, commenta SÌ o NO
9 INVITO NOTTE       T146
Base: S.music mood calmo. Transizioni: blur, wipe, whip, tear, zoom, whip_v, blur, wipe."""
import sys, os, math, json, subprocess
sys.path.insert(0, '/home/user/bot-telegram/contenuti/yardfx_video'); import yardfx as Y; import suoni as S
from PIL import Image, ImageDraw, ImageFilter
D = os.path.dirname(os.path.abspath(__file__))
WORDS = json.load(open(os.path.join(D, 'words.json')))
TIKTOK = os.environ.get('TIKTOK') == '1'
G = Y.make_groups(WORDS)
T = lambda i: WORDS[i][1]
LAST_TT = 152
TT_CUT = (WORDS[LAST_TT][2] + WORDS[LAST_TT + 1][1]) / 2
VEND = (TT_CUT - 0.25) if TIKTOK else WORDS[-1][2]
KEYS = {1, 3, 10, 11, 16, 21, 23, 27, 29, 35, 41, 45, 46, 50, 53, 58, 60, 67, 71, 75, 80, 84, 90, 94, 98, 100, 104, 107, 111, 114, 117, 120}
CUTS = [0, T(14), T(24), T(47), T(54), T(91), T(95), T(121), T(146), VEND + 0.3]
OUT_LEN = 3.8 if TIKTOK else 2.6; DUR = CUTS[-1] + OUT_LEN
TRANS = ['blur', 'wipe', 'whip', 'tear', 'zoom', 'whip_v', 'blur', 'wipe']
TD = 0.4
EV = []
def ev(t, n, g=1.0): EV.append((round(t, 3), n, g))
SP = Y.sprite; CX = Y.SAFE_CX; INK = Y.INK
def big(b, s, xy, size, col, font=Y.BIG): ImageDraw.Draw(b).text(xy, s, font=Y.F(font, size), fill=col, anchor='mm')
def title(b, parts, y, cx=CX): Y.mixed_title(ImageDraw.Draw(b), parts, y, cx=cx)
def cs_from(path): return [{'o': o, 'h': h, 'l': l, 'c': c, 'g': c >= o} for o, h, l, c in path]

# 1 HOOK crema
def s1(t):
    img = Y.cream_bg()
    img = SP(img, lambda b: big(b, 'OGGI', (CX, 420), 170, INK), t, -0.4, enter='drop', idle='float', seed=1)
    img = SP(img, lambda b: Y.stamp(b, 'NON FACCIO TRADING', (CX, 620), 88, Y.RED, -5), t, 0.25, enter='stamp', idle='wobble', seed=2, dur=0.3, amp=0.4)
    if t > T(4): img = SP(img, lambda b: title(b, [("e se fai trading sull'oro", 'serif', 62, INK)], 860), t, T(4), enter='rise', idle='float', seed=3)
    if t > T(9): img = SP(img, lambda b: title(b, [('pensaci', 'serif', 76, INK), ('DUE VOLTE', 'big', 120, Y.GOLDK)], 1010), t, T(9), enter='pop', idle='breathe', seed=4)
    if t > T(12):
        img = SP(img, lambda b: title(b, [('anche', 'serif', 70, INK), ('TU', 'big', 120, INK)], 1170), t, T(12), enter='stamp', idle='float', seed=5, dur=0.3)
        Y.stroke(ImageDraw.Draw(img), [(420, 1250), (680, 1244)], Y.ease((t - T(12)) / 0.4), Y.GOLDK, 7, seed=3)
    img = Y.camera(img, t, 0, punches=[0.25, T(9), T(13)], shakes=[0.25])
    return Y.color_flash(img, t, [0.25], Y.RED, 0.12, 0.22), False
ev(0, 'boom', 0.5); ev(0.05, 'whoosh', 0.5); ev(0.25, 'stamp', 0.9); ev(T(4), 'swoosh_up', 0.4); ev(T(9), 'pop', 0.6); ev(T(12), 'stamp', 0.6); ev(T(13), 'click', 0.4)

# 2 BLUEPRINT
def s2(t):
    img = Y.blueprint_bg(t)
    img = SP(img, lambda b: title(b, [('ti spiego', 'serif', 84, Y.WHITE), ('PERCHÉ', 'big', 150, Y.GOLD)], 560), t, T(14), enter='drop', idle='float', seed=6)
    if t > T(17): img = SP(img, lambda b: title(b, [('e cosa faccio', 'serif', 76, Y.WHITE)], 800), t, T(17), enter='rise', idle='float', seed=7)
    if t > T(20): img = SP(img, lambda b: big(b, 'AL POSTO DEL TRADING', (CX, 940), 96, Y.WHITE), t, T(20), enter='stamp', idle='breathe', seed=8, dur=0.3)
    img = Y.camera(img, t, CUTS[1], punches=[T(16), T(21)], shakes=[T(21)])
    return Y.color_flash(img, t, [T(16)], Y.GOLD, 0.1, 0.2), True
ev(T(14), 'click', 0.6); ev(T(16), 'pop_hi', 0.6); ev(T(17), 'swoosh_up', 0.4); ev(T(20), 'stamp', 0.7)

# 3 QUADERNO: calendario + pochi ordini
def sheet(b, x, top, n, sub, col):
    d = ImageDraw.Draw(b); d.rounded_rectangle((x - 170, 240, x + 170, 520), radius=24, fill=(255, 255, 255), outline=INK, width=5)
    d.rounded_rectangle((x - 170, 240, x + 170, 320), radius=24, fill=col); d.rectangle((x - 170, 290, x + 170, 320), fill=col)
    d.text((x, 282), top, font=Y.F(Y.MONO, 36), fill=Y.WHITE, anchor='mm'); d.text((x, 420), n, font=Y.F(Y.BIG, 130), fill=INK, anchor='mm')
def suitcase(d, cx, cy, s):
    d.rounded_rectangle((cx - s, cy - s * 0.6, cx + s, cy + s * 0.6), radius=22, fill=Y.GOLDK, outline=INK, width=5)
    d.rounded_rectangle((cx - s * 0.35, cy - s * 0.85, cx + s * 0.35, cy - s * 0.6), radius=12, outline=INK, width=6)
    for k in (-0.5, 0.5): d.line([(cx + k * s, cy - s * 0.6), (cx + k * s, cy + s * 0.6)], fill=INK, width=5)
def s3(t):
    img = Y.grid_paper()
    img = SP(img, lambda b: sheet(b, 320, 'DICEMBRE', '24', '', Y.GOLDK) or b, t, T(24), enter='left', idle='float', seed=9)
    if t > T(27): img = SP(img, lambda b: big(b, 'VIGILIA', (320, 590), 74, Y.GOLDK), t, T(27), enter='pop', idle='float', seed=10)
    if t > T(31): img = SP(img, lambda b: sheet(b, 710, 'DICEMBRE', '25', '', Y.RED) or b, t, T(31), enter='right', idle='float', seed=11)
    if t > T(29): img = SP(img, lambda b: big(b, 'NATALE', (710, 590), 74, Y.RED), t, max(T(29), T(31)), enter='pop', idle='float', seed=12)
    if t > T(35): img = SP(img, lambda b: Y.stamp(b, 'CHIUSI', (710, 400), 96, Y.RED, -10), t, T(35), enter='stamp', idle='wobble', seed=13, dur=0.3, amp=0.4)
    if t > T(37):
        img = SP(img, lambda b: suitcase(ImageDraw.Draw(b), 300, 850, 110) or b, t, T(37), enter='drop', idle='float', seed=14)
        Y.hand(ImageDraw.Draw(img), 'molti trader', (680, 810), 52, INK, Y.ease((t - T(37)) / 0.6))
    if t > T(41): img = SP(img, lambda b: big(b, 'IN VACANZA', (680, 890), 80, Y.GOLDK), t, T(41), enter='pop', idle='float', seed=15)
    if t > T(45):
        def few(b):
            d = ImageDraw.Draw(b); d.rounded_rectangle((170, 1060, 860, 1300), radius=26, fill=(255, 255, 255), outline=INK, width=5)
            d.text((CX, 1110), 'ORDINI SUL MERCATO', font=Y.F(Y.COND, 44), fill=(110, 104, 92), anchor='mm')
            for k, (lab, w, col) in enumerate((('NORMALE', 440, INK), ('NATALE', 110, Y.RED))):
                y = 1180 + k * 70; a = Y.ease((t - T(45) - k * 0.3) / 0.6)
                d.text((200, y), lab, font=Y.F(Y.BIG, 40), fill=col, anchor='lm')
                d.rounded_rectangle((380, y - 20, 380 + w * a, y + 20), radius=10, fill=col)
        img = SP(img, few, t, T(45), enter='rise', idle='float', seed=16)
    if t > T(46): img = SP(img, lambda b: Y.stamp(b, 'POCHI ORDINI', (CX, 1365), 74, Y.RED, -4), t, T(46), enter='stamp', idle='wobble', seed=17, dur=0.3, amp=0.4)
    img = Y.camera(img, t, CUTS[2], punches=[T(27), T(31), T(35), T(41), T(46)], shakes=[T(35), T(46)], push=0.03)
    return Y.color_flash(img, t, [T(35)], Y.RED, 0.1, 0.2), False
ev(T(24), 'swipe', 0.6); ev(T(27), 'pop', 0.6); ev(T(29), 'trin', 0.5); ev(T(31), 'swipe', 0.6); ev(T(35), 'stamp', 0.8); ev(T(37), 'whoosh', 0.5); ev(T(38), 'click', 0.4)
ev(T(41), 'pop', 0.6); ev(T(45), 'swoosh_up', 0.5); ev(T(46), 'stamp', 0.8)

# 4 LOOP nero-rosso
def s4(t):
    img = Y.red_silhouette_bg(t)
    img = SP(img, lambda b: title(b, [('ma il', 'serif', 84, Y.WHITE), ('PROBLEMA', 'big', 130, Y.WHITE)], 680), t, T(47), enter='drop', idle='float', seed=18)
    if t > T(50): img = SP(img, lambda b: big(b, 'VERO', (CX, 840), 130, Y.RED), t, T(50), enter='stamp', idle='wobble', seed=19, dur=0.3, amp=0.4)
    if t > T(51): img = SP(img, lambda b: title(b, [('non è', 'serif', 70, Y.WHITE), ('QUESTO', 'big', 110, Y.GOLD)], 1030), t, T(51), enter='rise', idle='float', seed=20)
    img = Y.camera(img, t, CUTS[3], punches=[T(49), T(53)], shakes=[T(50)])
    return Y.color_flash(img, t, [T(50)], Y.RED, 0.15, 0.28), True
ev(T(47), 'riser', 0.3); ev(T(49), 'pop', 0.5); ev(T(50), 'stamp', 0.8); ev(T(51), 'whoosh', 0.5); ev(T(53), 'glitch', 0.3)

# 5 TERMINALE: spread + spike che prende lo stop
P5 = [(3600, 3606, 3594, 3603), (3603, 3609, 3598, 3601), (3601, 3607, 3596, 3604), (3604, 3608, 3599, 3600), (3600, 3604, 3570, 3602), (3602, 3610, 3598, 3606), (3606, 3612, 3601, 3609)]
def s5(t):
    img = Y.term_bg(); img = Y.dust(img, t, 20, 13, Y.ICE, 25)
    def spread(b):
        d = ImageDraw.Draw(b); a = Y.ease((t - T(58)) / 1.0) if t > T(58) else 0
        g = 60 + 150 * a
        d.text((CX, 260), 'SPREAD', font=Y.F(Y.BIG, 70), fill=Y.WHITE, anchor='mm')
        for side, lab, col in ((-1, 'BID', Y.RED), (1, 'ASK', Y.GREEN)):
            x = CX + side * g; d.rounded_rectangle((x - 70, 320, x + 70, 400), radius=16, fill=col)
            d.text((x, 360), lab, font=Y.F(Y.BIG, 46), fill=Y.DARK, anchor='mm')
        if a > 0: Y.arrow(d, CX - 20, 450, CX - g + 40, 450, 1, Y.GOLD, 6, 1); Y.arrow(d, CX + 20, 450, CX + g - 40, 450, 1, Y.GOLD, 6, 2)
    img = SP(img, spread, t, T(54), enter='drop', idle='float', seed=21)
    if t > T(59): img = SP(img, lambda b: big(b, 'SI ALLARGA', (CX, 520), 76, Y.GOLD), t, T(59), enter='stamp', idle='breathe', seed=22, dur=0.3)
    bx = (190, 640, 860, 1150); n = len(P5); step = (bx[2] - bx[0]) / n
    d = ImageDraw.Draw(img); d.rounded_rectangle((bx[0] - 30, bx[1] - 30, bx[2] + 30, bx[3] + 30), radius=22, fill=(20, 19, 24), outline=(50, 46, 40), width=2)
    if t > T(62):
        k = 4 if t < T(66) else (5 if t < T(72) else 7)
        py = Y.candles_chart(img, cs_from(P5[:k]), (bx[0], bx[1], bx[0] + step * k, bx[3]), 3560, 3620, Y.ease((t - T(62)) / 0.6) if t < T(66) else 1.0, panel=False)
        d = ImageDraw.Draw(img); ys = py(3585)
        for xx in range(bx[0], bx[2], 26): d.line([(xx, ys), (xx + 14, ys)], fill=Y.RED, width=4)
        d.rounded_rectangle((bx[2] - 130, ys - 24, bx[2], ys + 24), radius=10, fill=Y.RED); d.text((bx[2] - 65, ys), 'STOP', font=Y.F(Y.COND, 36), fill=Y.DARK, anchor='mm')
        if t > T(67): Y.tag_pointer(ImageDraw.Draw(img), 'MOVIMENTO FINTO', (bx[0] + 4.5 * step, py(3572)), (330, py(3572)), Y.ease((t - T(67)) / 0.4), Y.GOLD)
        if t > T(71): img = SP(img, lambda b: Y.stamp(b, 'STOP PRESO', (380, py(3617)), 54, Y.RED, -6), t, T(71), enter='stamp', idle='wobble', seed=23, dur=0.3, amp=0.4)
        if t > T(74): Y.tag_pointer(ImageDraw.Draw(img), 'E TORNA INDIETRO', (bx[0] + 6.5 * step, py(3601)), (560, py(3590)), Y.ease((t - T(74)) / 0.4), Y.GREEN)
    if t > T(76):
        def nm(b):
            d = ImageDraw.Draw(b); d.rounded_rectangle((150, 1230, 880, 1330), radius=24, fill=(40, 20, 20), outline=Y.RED, width=4)
            d.text((CX, 1280), 'NON È UN MERCATO NORMALE', font=Y.F(Y.BIG, 58), fill=Y.WHITE, anchor='mm')
        img = SP(img, nm, t, T(76), enter='rise', idle='float', seed=24)
    if t > T(82): img = SP(img, lambda b: title(b, [('le mie', 'serif', 54, Y.WHITE), ('REGOLE', 'big', 80, Y.GOLD), ('sono per un mercato normale', 'serif', 46, Y.WHITE)], 1420), t, T(82), enter='rise', idle='float', seed=25)
    ImageDraw.Draw(img).text((CX, 1185), 'esempio didattico', font=Y.F(Y.SANS, 28), fill=(150, 150, 150), anchor='mm')
    img = Y.camera(img, t, CUTS[4], punches=[T(58), T(60), T(67), T(71), T(75), T(80), T(84)], shakes=[T(71)], push=0.03)
    img = Y.color_flash(img, t, [T(71)], Y.RED, 0.12, 0.22)
    return Y.color_flash(img, t, [T(90)], Y.GOLD, 0.1, 0.2), True
ev(T(54), 'swipe', 0.6); ev(T(58), 'whoosh', 0.5); ev(T(59), 'stamp', 0.6); [ev(T(62) + k * 0.12, 'tick', 0.25) for k in range(4)]; ev(T(66), 'glitch', 0.4); ev(T(67), 'alert', 0.5)
ev(T(71), 'stamp', 0.8); ev(T(74), 'swoosh_up', 0.5); ev(T(75), 'pop_hi', 0.4); ev(T(76), 'pop', 0.6); ev(T(82), 'swoosh_up', 0.4); ev(T(90), 'ding', 0.5)

# 6 LOOP raggi oro
def s6(t):
    img = Y.sunburst_bg(t); img = Y.dust(img, t, 40, 5, Y.GOLD, 40)
    img = SP(img, lambda b: title(b, [('e allora', 'serif', 84, Y.WHITE)], 720), t, T(91), enter='drop', idle='float', seed=26)
    if t > T(93): img = Y.letter_rise(img, 'COSA FACCIO?', (CX, 900), 140, Y.GOLD, t, T(93))
    img = Y.camera(img, t, CUTS[5], punches=[T(93)], shakes=[T(94)])
    return Y.color_flash(img, t, [T(93)], Y.GOLD, 0.14, 0.26), True
ev(T(91), 'riser', 0.35); ev(T(93), 'boom', 0.45); ev(T(94), 'pop', 0.5)

# 7 QUADERNO: la lista
ITEMS = [(95, 'RILEGGO IL MIO DIARIO', 'di trading dell\'anno', 98), (102, 'SEGNO GLI ERRORI', 'che ho ripetuto', 104), (108, 'PREPARO LE REGOLE', 'per il 2027', 111)]
def s7(t):
    img = Y.grid_paper()
    img = SP(img, lambda b: title(b, [('al posto del', 'serif', 64, INK), ('TRADING', 'big', 100, Y.GOLDK)], 300), t, T(95), enter='drop', idle='float', seed=27)
    d = ImageDraw.Draw(img)
    for k, (i0, head, sub, ick) in enumerate(ITEMS):
        if t < T(i0): continue
        y = 500 + k * 220
        img = SP(img, lambda b, k=k, head=head, sub=sub, y=y: (Y.number_badge(ImageDraw.Draw(b), k + 1, (210, y), 1.0, Y.GOLDK),
                 ImageDraw.Draw(b).text((290, y - 25), head, font=Y.F(Y.BIG, 64), fill=INK, anchor='lm'),
                 ImageDraw.Draw(b).text((292, y + 45), sub, font=Y.F(Y.SERIF, 46), fill=(110, 104, 92), anchor='lm'))[0] or b,
                 t, T(i0), enter='left', idle='float', seed=28 + k)
        if t > T(ick):
            d = ImageDraw.Draw(img); a = Y.ease((t - T(ick)) / 0.4)
            Y.stroke(d, [(820, y), (845, y + 30), (845 + 45 * a, y + 30 - 70 * a)], 1, Y.GREEN_K, 9, seed=k + 5)
    if t > T(115): img = SP(img, lambda b: Y.stamp(b, 'ANCHE NON OPERARE', (CX, 1215), 82, Y.RED, -4), t, T(115), enter='stamp', idle='wobble', seed=31, dur=0.3, amp=0.4)
    if t > T(119): img = SP(img, lambda b: title(b, [('è una', 'serif', 64, INK), ('DECISIONE', 'big', 100, Y.GOLDK)], 1420), t, T(119), enter='pop', idle='breathe', seed=32)
    img = Y.camera(img, t, CUTS[6], punches=[T(98), T(104), T(111), T(114), T(117), T(120)], shakes=[T(117)], push=0.03)
    return Y.color_flash(img, t, [T(120)], Y.GOLD, 0.12, 0.22), False
ev(T(95), 'swipe', 0.6); ev(T(98), 'click', 0.5); ev(T(102), 'swipe', 0.5); ev(T(104), 'click', 0.5); ev(T(108), 'swipe', 0.5); ev(T(111), 'click', 0.5); ev(T(114), 'pop_hi', 0.5)
ev(T(115), 'stamp', 0.8); ev(T(119), 'pop', 0.6); ev(T(120), 'ding', 0.6)

# 8 CTA NOTTE
CTA_T = [T(126), T(127), T(131), T(140)]
def s8(t):
    img = Y.night_bg(t); img = Y.dust(img, t, 50, 17, Y.GOLD, 55)
    img = SP(img, lambda b: title(b, [('se ti è stata', 'serif', 80, Y.WHITE), ('UTILE', 'big', 110, Y.GOLD)], 260), t, T(121), enter='drop', idle='float', seed=33)
    img = Y.cta_four(img, t, CTA_T, 'SÌ/NO', y0=560)
    return Y.camera(img, t, CUTS[7], punches=CTA_T + [T(137)], push=0.03), True
ev(T(121), 'pop'); ev(T(125), 'pop_hi', 0.5); ev(CTA_T[0], 'pop'); ev(CTA_T[1], 'pop_hi'); ev(CTA_T[1] + 0.05, 'bubble', 0.6); ev(CTA_T[2], 'bubble'); ev(T(137), 'pop', 0.6); ev(CTA_T[3], 'swoosh_up'); ev(CTA_T[3] + 0.1, 'coin')

# 9 INVITO IN PRIVATO
def bubble_icon(d, cx, cy, s, col):
    d.rounded_rectangle((cx - s, cy - s * 0.7, cx + s, cy + s * 0.55), radius=int(s * 0.35), outline=col, width=10)
    d.polygon([(cx - s * 0.45, cy + s * 0.5), (cx - s * 0.75, cy + s * 0.95), (cx - s * 0.1, cy + s * 0.5)], fill=col)
    for k in (-1, 0, 1): d.ellipse((cx + k * s * 0.45 - 12, cy - 12 - s * 0.08, cx + k * s * 0.45 + 12, cy + 12 - s * 0.08), fill=col)
def link_icon(d, cx, cy, s, col):
    for dx in (-0.35, 0.35): d.rounded_rectangle((cx + dx * s - s * 0.45, cy - s * 0.22, cx + dx * s + s * 0.45, cy + s * 0.22), radius=int(s * 0.22), outline=col, width=10)
def s9(t):
    img = Y.night_bg(t); img = Y.light_beams(img, t); img = Y.dust(img, t, 40, 23, Y.GOLD, 45)
    img = SP(img, lambda b: title(b, [('se vuoi più', 'serif', 76, Y.WHITE), ('INFORMAZIONI', 'big', 104, Y.GOLD)], 330), t, T(146), enter='drop', idle='float', seed=34)
    if t > T(150):
        img = SP(img, lambda b: bubble_icon(ImageDraw.Draw(b), CX, 620, 130, Y.WHITE) or b, t, T(150), enter='pop', idle='float', seed=35)
        img = SP(img, lambda b: big(b, 'SCRIVIMI IN PRIVATO', (CX, 860), 92, Y.WHITE), t, T(150) + 0.1, enter='stamp', idle='breathe', seed=36, dur=0.3)
    if not TIKTOK and t > T(153):
        img = SP(img, lambda b: title(b, [('o', 'serif', 70, Y.WHITE)], 1010), t, T(153), enter='pop', idle='float', seed=37)
        img = SP(img, lambda b: link_icon(ImageDraw.Draw(b), CX, 1160, 120, Y.GOLD) or b, t, T(156), enter='pop', idle='float', seed=38)
        img = SP(img, lambda b: big(b, 'CLICCA IL LINK IN BIO', (CX, 1330), 88, Y.GOLD), t, T(154), enter='stamp', idle='breathe', seed=39, dur=0.3)
    img = Y.camera(img, t, CUTS[8], punches=[T(149), T(150), T(156)], push=0.03)
    return Y.color_flash(img, t, [T(150)], Y.GOLD, 0.1, 0.2), True
ev(T(146), 'pop'); ev(T(149), 'pop_hi', 0.5); ev(T(150), 'bubble'); ev(T(150) + 0.1, 'stamp', 0.6)
if not TIKTOK: ev(T(153), 'pop', 0.5); ev(T(156), 'click', 0.7); ev(T(154), 'stamp', 0.6)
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
            img = {'whip': lambda: Y.whip(prev, img, p, 1), 'whip_v': lambda: Y.whip_v(prev, img, p, 1), 'blur': lambda: Y.blur_cross(prev, img, p), 'zoom': lambda: Y.zoom_through(prev, img, p), 'wipe': lambda: Y.circle_wipe(prev, img, p), 'tear': lambda: Y.tear_wipe(prev, img, p)}[TRANS[i]]()
    img = Y.captions_pop(img, t, WORDS, G, KEYS, dark, end=CUTS[7] - 0.05)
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
NAME = 'yardfx_mindset_natale_24dic'
if __name__ == '__main__':
    m = sys.argv[1]; tag = 'tt' if TIKTOK else 'ig'
    if m == 'preview':
        Y.contact_sheet(frame, [float(x) for x in sys.argv[2:]], os.path.join(D, 'preview.png'), w=int(os.environ.get('PW','180')))
    elif m == 'main':
        enc(os.path.join(D, 'main.mp4'), 0, int(CUTS[8] * Y.FPS))
    elif m == 'tail':
        enc(os.path.join(D, f'tail_{tag}.mp4'), int(CUTS[8] * Y.FPS), int(DUR * Y.FPS))
    elif m == 'mix':
        S.music(os.path.join(D, f'base_{tag}.wav'), DUR, mood='calmo', seed=24)
        v = os.path.join(D, 'voce.mp3')
        if TIKTOK:
            v = os.path.join(D, 'voce_tt.wav'); Y.cut_voice(os.path.join(D, 'voce.mp3'), WORDS, LAST_TT, v)
        a = S.mix(os.path.join(D, f'audio_{tag}.m4a'), DUR, voce=v, musica=os.path.join(D, f'base_{tag}.wav'), eventi=EV, music_db=-20)
        lst = os.path.join(D, f'list_{tag}.txt'); open(lst, 'w').write(f"file 'main.mp4'\nfile 'tail_{tag}.mp4'\n")
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-i', a, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'copy', '-shortest', '-movflags', '+faststart',
                        os.path.join(D, f'{NAME}_{"tiktok" if TIKTOK else "instagram"}.mp4')], check=True)
        print('ok', DUR, len(EV))
