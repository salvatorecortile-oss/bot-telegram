"""Anteprima settimana 21-25 dicembre 2026 (lun 21/12): settimana di Natale, mercato sottile. Struttura in 8 pezzi + invito in privato.
Fonti (19/12): oro intorno a 3.700 (tracker e analisi del 17-18/12); BEA: PCE (Personal Income and Outlays, novembre) e PIL Q3 terza stima
mercoledì 23/12 alle 8:30 ET = 14:30 ora italiana; 24/12 chiusura anticipata, 25/12 mercati chiusi. Livelli tondi 3.750 / 3.650, sondaggio SOPRA o SOTTO 3.700.
1 HOOK   NOTTE      T0   l'oro è a 3.700 (glow) · il mercato VA IN VACANZA · timbro FINTE ROTTURE
2 INTRO  POSTER     T17  i GIORNI da segnare (pillole LUN-VEN) · i LIVELLI che guardo io
3 CORPO  TERMINALE  T28  linea del tempo a nodi, MER 14:30 acceso · scheda PCE «l'inflazione che guarda la FED» · scheda PIL AMERICANO · L'UNICO DATO FORTE
4 LOOP   NERO-ROSSO T50  il PERICOLO VERO è UN ALTRO
5 CORPO  QUADERNO   T57  GIO 24 VIGILIA «di solito chiudono prima» · VEN 25 NATALE timbro CHIUSI · POCHI ORDINI · SPREAD SI ALLARGA · rottura disegnata che rientra: FINTE
6 LOOP   RAGGI ORO  T85  QUALI LIVELLI GUARDO?
7 CORPO  TERMINALE  T90  grafico H1 tra 3.650 e 3.750 · CHIUSURA H1 FUORI DAL LIVELLO · PRIMA SPINTA barrata · zona LATERALE · NON OPERO
8 CTA    NOTTE      T117 SALVALO + 4 paletti, commenta SOPRA o SOTTO
9 INVITO NOTTE      T153 scrivimi in privato (TikTok) / + link in bio (Instagram) · outro
Base: S.music_cinematic. Transizioni: zoom, tear, whip, blur, wipe, whip_v, tear, zoom."""
import sys, os, math, json, subprocess
sys.path.insert(0, '/home/user/bot-telegram/contenuti/yardfx_video'); import yardfx as Y; import suoni as S
from PIL import Image, ImageDraw, ImageFilter
D = os.path.dirname(os.path.abspath(__file__))
WORDS = json.load(open(os.path.join(D, 'words.json')))
TIKTOK = os.environ.get('TIKTOK') == '1'
G = Y.make_groups(WORDS)
T = lambda i: WORDS[i][1]
LAST_TT = 159
TT_CUT = (WORDS[LAST_TT][2] + WORDS[LAST_TT + 1][1]) / 2
VEND = (TT_CUT - 0.3 + 0.05) if TIKTOK else WORDS[-1][2]
KEYS = {4, 12, 16, 21, 24, 28, 30, 34, 35, 39, 42, 47, 52, 56, 57, 60, 66, 67, 69, 71, 74, 76, 78, 81, 84, 88, 91, 94, 97, 100, 103, 107, 113, 116}
CUTS = [0, T(17), T(28), T(50), T(57), T(85), T(90), T(117), T(153), VEND + 0.3]
OUT_LEN = 3.8 if TIKTOK else 2.6; DUR = CUTS[-1] + OUT_LEN
TRANS = ['zoom', 'tear', 'whip', 'blur', 'wipe', 'whip_v', 'tear', 'zoom']
TD = 0.4
EV = []
def ev(t, n, g=1.0): EV.append((round(t, 3), n, g))
SP = Y.sprite; CX = Y.SAFE_CX; INK = Y.INK
def big(b, s, xy, size, col, font=Y.BIG): ImageDraw.Draw(b).text(xy, s, font=Y.F(font, size), fill=col, anchor='mm')
def title(b, parts, y, cx=CX): Y.mixed_title(ImageDraw.Draw(b), parts, y, cx=cx)
def cs_from(path): return [{'o': o, 'h': h, 'l': l, 'c': c, 'g': c >= o} for o, h, l, c in path]

# 1 HOOK NOTTE
def s1(t):
    img = Y.night_bg(t); img = Y.dust(img, t, 50, 3, Y.GOLD, 50)
    img = SP(img, lambda b: title(b, [("l'oro è intorno a", 'serif', 76, Y.WHITE)], 380), t, -0.4, enter='drop', idle='float', seed=1)
    img = Y.glow_text(img, '3.700', (CX, 560), 240, Y.GOLD)
    if t > T(6): img = SP(img, lambda b: title(b, [('questa settimana il', 'serif', 58, Y.WHITE)], 790), t, T(6), enter='rise', idle='float', seed=2)
    if t > T(9): img = SP(img, lambda b: big(b, 'MERCATO', (CX, 890), 110, Y.WHITE), t, T(9), enter='pop', idle='float', seed=3)
    if t > T(10): img = SP(img, lambda b: big(b, 'VA IN VACANZA', (CX, 1020), 110, Y.ICE), t, T(10), enter='stamp', idle='breathe', seed=4, dur=0.3)
    if t > T(13): img = SP(img, lambda b: title(b, [('occhio alle', 'serif', 58, Y.WHITE)], 1180), t, T(13), enter='rise', idle='float', seed=5)
    if t > T(15): img = SP(img, lambda b: Y.stamp(b, 'FINTE ROTTURE', (CX, 1320), 120, Y.RED, -5), t, T(15), enter='stamp', idle='wobble', seed=6, dur=0.3, amp=0.4)
    img = Y.camera(img, t, 0, punches=[0.6, T(10), T(15)], shakes=[T(15)])
    img = Y.color_flash(img, t, [0.6], Y.GOLD, 0.1, 0.2)
    return Y.color_flash(img, t, [T(15)], Y.RED, 0.14, 0.25), True
ev(0, 'boom', 0.6); ev(0.05, 'whoosh', 0.5); ev(0.6, 'coin', 0.6); ev(T(6), 'swoosh_up', 0.4); ev(T(9), 'pop', 0.6); ev(T(10), 'stamp', 0.6); ev(T(13), 'whoosh', 0.4); ev(T(15), 'boom', 0.4); ev(T(15) + 0.05, 'stamp', 0.8)

# 2 POSTER: i giorni e i livelli
def s2(t):
    img = Y.poster_bg(t)
    img = SP(img, lambda b: title(b, [('ecco i', 'serif', 76, INK), ('GIORNI', 'big', 130, Y.GOLDK)], 400), t, T(17), enter='drop', idle='float', seed=7)
    if t > T(20): img = SP(img, lambda b: title(b, [('da segnare', 'serif', 70, INK)], 510), t, T(20), enter='rise', idle='float', seed=8)
    d = ImageDraw.Draw(img)
    if t > T(19): Y.day_pills(d, ['LUN', 'MAR', 'MER', 'GIO', 'VEN'], 680, None, (), t, T(19), False)
    if t > T(23): img = SP(img, lambda b: title(b, [('e i', 'serif', 76, INK), ('LIVELLI', 'big', 130, INK)], 980), t, T(23), enter='rise', idle='float', seed=9)
    if t > T(25): img = SP(img, lambda b: title(b, [('che guardo', 'serif', 70, INK), ('IO', 'big', 110, Y.GOLDK)], 1130), t, T(25), enter='stamp', idle='breathe', seed=10, dur=0.3)
    img = Y.camera(img, t, CUTS[1], punches=[T(19), T(24), T(27)], shakes=[T(27)])
    return Y.color_flash(img, t, [T(27)], Y.GOLD, 0.1, 0.2), False
ev(T(17), 'click', 0.6); ev(T(19), 'swipe', 0.5); [ev(T(19) + k * 0.08, 'tick', 0.3) for k in range(5)]; ev(T(20), 'swoosh_up', 0.4); ev(T(23), 'pop', 0.6); ev(T(25), 'stamp', 0.6); ev(T(27), 'ding', 0.5)

# 3 TERMINALE: mercoledì PCE + PIL
DAYS5 = [('LUN', '21', ''), ('MAR', '22', ''), ('MER', '23', '14:30'), ('GIO', '24', ''), ('VEN', '25', '')]
def card(b, y, head, sub, col):
    d = ImageDraw.Draw(b); d.rounded_rectangle((150, y - 80, 880, y + 80), radius=28, fill=(26, 28, 36), outline=col, width=4)
    d.text((200, y - 25), head, font=Y.F(Y.BIG, 80), fill=col, anchor='lm')
    if sub: d.text((200, y + 42), sub, font=Y.F(Y.COND, 46), fill=Y.WHITE, anchor='lm')
def s3(t):
    img = Y.term_bg(); img = Y.light_sweep(img, t, 3.4, 200, 25); img = Y.dust(img, t, 20, 13, Y.ICE, 25)
    img = Y.timeline_nodes(img, DAYS5, 380, 2 if t > T(30) else None, t, T(28), 140, 890)
    if t > T(30): img = SP(img, lambda b: big(b, 'MERCOLEDÌ 14:30', (CX, 620), 92, Y.GOLD), t, T(30), enter='stamp', idle='breathe', seed=11, dur=0.3)
    if t > T(34): img = SP(img, lambda b: card(b, 800, 'PCE', "l'inflazione che guarda la FED" if t > T(35) else '', Y.GOLD) or b, t, T(34), enter='left', idle='float', seed=12)
    if t > T(42): img = SP(img, lambda b: card(b, 1000, 'PIL', 'americano' if t > T(43) else '', Y.ICE) or b, t, T(42), enter='right', idle='float', seed=13)
    if t > T(45): img = SP(img, lambda b: Y.stamp(b, "L'UNICO DATO FORTE", (CX, 1250), 96, Y.GOLD, -4), t, T(45), enter='stamp', idle='wobble', seed=14, dur=0.3, amp=0.4)
    img = Y.camera(img, t, CUTS[2], punches=[T(30), T(34), T(39), T(42), T(47)], shakes=[T(47)], push=0.03)
    return Y.color_flash(img, t, [T(30)], Y.GOLD, 0.1, 0.2), True
ev(T(28), 'swipe', 0.6); [ev(T(28) + k * 0.12, 'tick', 0.3) for k in range(5)]; ev(T(30), 'stamp', 0.6); ev(T(34), 'pop', 0.6); ev(T(35), 'click', 0.4); ev(T(39), 'ding', 0.5); ev(T(42), 'pop', 0.6)
ev(T(43), 'click', 0.4); ev(T(45), 'stamp', 0.8); ev(T(47), 'boom', 0.35)

# 4 LOOP nero-rosso
def s4(t):
    img = Y.red_silhouette_bg(t)
    img = SP(img, lambda b: title(b, [('ma il', 'serif', 80, Y.WHITE), ('PERICOLO', 'big', 130, Y.WHITE)], 700), t, T(50), enter='drop', idle='float', seed=15)
    if t > T(53): img = SP(img, lambda b: big(b, 'VERO', (CX, 860), 130, Y.RED), t, T(53), enter='stamp', idle='wobble', seed=16, dur=0.3, amp=0.4)
    if t > T(55): img = SP(img, lambda b: title(b, [('è', 'serif', 70, Y.WHITE), ('UN ALTRO', 'big', 110, Y.GOLD)], 1060), t, T(55), enter='rise', idle='float', seed=17)
    img = Y.camera(img, t, CUTS[3], punches=[T(52), T(55)], shakes=[T(53)])
    return Y.color_flash(img, t, [T(53)], Y.RED, 0.15, 0.28), True
ev(T(50), 'riser', 0.3); ev(T(52), 'pop', 0.5); ev(T(53), 'stamp', 0.8); ev(T(55), 'whoosh', 0.5)

# 5 QUADERNO: vigilia, Natale, spread, rotture finte
def s5(t):
    img = Y.grid_paper(); d = ImageDraw.Draw(img)
    def day(b, x, g, n, col):
        dd = ImageDraw.Draw(b); dd.rounded_rectangle((x - 170, 230, x + 170, 470), radius=26, fill=(255, 255, 255), outline=INK, width=5)
        dd.text((x, 290), g, font=Y.F(Y.MONO, 40), fill=col, anchor='mm'); dd.text((x, 390), n, font=Y.F(Y.BIG, 120), fill=INK, anchor='mm')
    img = SP(img, lambda b: day(b, 320, 'GIOVEDÌ', '24', Y.GOLDK) or b, t, T(57), enter='left', idle='float', seed=18)
    d = ImageDraw.Draw(img)
    if t > T(60): img = SP(img, lambda b: big(b, 'VIGILIA', (320, 540), 70, Y.GOLDK), t, T(60), enter='pop', idle='float', seed=19)
    if t > T(62): Y.hand(ImageDraw.Draw(img), 'di solito chiudono prima', (320, 615), 40, INK, Y.ease((t - T(62)) / 0.8))
    if t > T(67): img = SP(img, lambda b: day(b, 710, 'VENERDÌ', '25', Y.RED) or b, t, T(67), enter='right', idle='float', seed=20)
    if t > T(69): img = SP(img, lambda b: big(b, 'NATALE', (710, 540), 70, Y.RED), t, T(69), enter='pop', idle='float', seed=21)
    if t > T(70): img = SP(img, lambda b: Y.stamp(b, 'CHIUSI', (710, 350), 90, Y.RED, -10), t, T(70), enter='stamp', idle='wobble', seed=22, dur=0.3, amp=0.4)
    if t > T(73): img = SP(img, lambda b: title(b, [('pochi', 'serif', 60, INK), ('ORDINI', 'big', 90, INK)], 780), t, T(73), enter='rise', idle='float', seed=23)
    d = ImageDraw.Draw(img)
    if t > T(76):
        a = Y.ease((t - T(76)) / 0.6); w = 120 + 200 * a
        Y.arrow(d, CX - 40, 880, CX - 40 - w, 880, 1, Y.RED, 6, 31); Y.arrow(d, CX + 40, 880, CX + 40 + w, 880, 1, Y.RED, 6, 32)
        img = SP(img, lambda b: big(b, 'SPREAD SI ALLARGA', (CX, 960), 74, Y.RED), t, T(76), enter='pop', idle='float', seed=24)
    d = ImageDraw.Draw(img); yL = 1130
    if t > T(80):
        Y.stroke(d, [(170, yL), (170 + 690 * Y.ease((t - T(80)) / 0.4), yL)], 1, Y.GOLDK, 5, seed=6)
        pts = [(180, 1250), (300, 1190), (400, 1230), (520, 1160), (600, 1060), (680, 1180), (780, 1240)]
        Y.stroke(d, pts[:max(2, int(len(pts) * Y.ease((t - T(80)) / 1.0)))], 1, INK, 7, seed=7)
        if t > T(82): Y.circle(d, 600, 1060, 50, 40, Y.ease((t - T(82)) / 0.4), Y.RED, 5, 8)
    if t > T(83): img = SP(img, lambda b: Y.stamp(b, 'FINTE', (780, 1340), 100, Y.RED, -6), t, T(84), enter='stamp', idle='wobble', seed=25, dur=0.3, amp=0.4)
    img = Y.camera(img, t, CUTS[4], punches=[T(60), T(67), T(70), T(76), T(84)], shakes=[T(70), T(84)], push=0.03)
    return Y.color_flash(img, t, [T(84)], Y.RED, 0.12, 0.22), False
ev(T(57), 'swipe', 0.6); ev(T(60), 'pop', 0.6); ev(T(62), 'click', 0.4); ev(T(67), 'swipe', 0.6); ev(T(69), 'pop', 0.6); ev(T(70), 'stamp', 0.8); ev(T(73), 'swoosh_up', 0.4)
ev(T(76), 'whoosh', 0.5); ev(T(76) + 0.05, 'alert', 0.4); ev(T(80), 'click', 0.4); ev(T(82), 'pop_hi', 0.5); ev(T(84), 'stamp', 0.8)

# 6 LOOP raggi oro
def s6(t):
    img = Y.sunburst_bg(t); img = Y.dust(img, t, 40, 5, Y.GOLD, 40)
    img = SP(img, lambda b: title(b, [('e allora', 'serif', 80, Y.WHITE)], 700), t, T(85), enter='drop', idle='float', seed=26)
    if t > T(87): img = Y.letter_rise(img, 'QUALI LIVELLI', (CX, 880), 140, Y.GOLD, t, T(87))
    if t > T(89): img = SP(img, lambda b: big(b, 'GUARDO?', (CX, 1050), 120, Y.WHITE), t, T(89), enter='stamp', idle='wobble', seed=27, dur=0.3, amp=0.4)
    img = Y.camera(img, t, CUTS[5], punches=[T(87), T(89)], shakes=[T(89)])
    return Y.color_flash(img, t, [T(87)], Y.GOLD, 0.14, 0.26), True
ev(T(85), 'riser', 0.35); ev(T(87), 'boom', 0.45); ev(T(89), 'stamp', 0.7)

# 7 TERMINALE: i livelli e la regola
P7 = [(3700, 3712, 3692, 3708), (3708, 3722, 3700, 3718), (3718, 3726, 3704, 3709), (3709, 3716, 3688, 3694), (3694, 3709, 3684, 3703), (3703, 3728, 3699, 3724),
      (3724, 3763, 3720, 3741), (3741, 3768, 3738, 3761)]
def s7(t):
    img = Y.term_bg(); img = Y.dust(img, t, 20, 17, Y.ICE, 25)
    img = SP(img, lambda b: (Y.key_box(ImageDraw.Draw(b), 'H1', (220, 290), 64, 1), ImageDraw.Draw(b).text((290, 290), 'XAUUSD', font=Y.F(Y.COND, 56), fill=Y.MUTE, anchor='lm'))[0] or b, t, T(90), enter='left', idle='float', seed=28)
    box = (170, 470, 880, 1100); n = 8; step = 520 / n
    d = ImageDraw.Draw(img); d.rounded_rectangle((box[0] - 20, box[1] - 40, box[2] + 20, box[3] + 40), radius=22, fill=(20, 19, 24), outline=(50, 46, 40), width=2)
    k = 6 if t < T(95) else 8
    cb = (box[0], box[1], box[0] + step * k, box[3])
    py = Y.candles_chart(img, cs_from(P7[:k]), cb, 3640, 3778, Y.ease((t - T(90)) / 0.8) if t < T(95) else 1.0, panel=False)
    d = ImageDraw.Draw(img)
    if t > T(108): img = Y.hatched_zone(img, (box[0], py(3750), box[2], py(3650)), (t - T(108)) / 0.6, (120, 130, 150), None, glow=False)
    if t > T(113): img = SP(img, lambda b: Y.pill(ImageDraw.Draw(b), 'LATERALE', (420, py(3664)), (170, 180, 200), 34) or b, t, T(113), enter='pop', idle='float', seed=30)
    d = ImageDraw.Draw(img)
    for p, lab, col, t0 in ((3750, 'SOPRA 3.750', Y.GREEN, T(90)), (3650, 'SOTTO 3.650', Y.RED, T(92))):
        if t < t0: continue
        y = py(p); a = Y.ease((t - t0) / 0.4)
        for xx in range(box[0], int(box[0] + (box[2] - box[0]) * a), 26): d.line([(xx, y), (xx + 14, y)], fill=col, width=4)
        tw = d.textlength(lab, font=Y.F(Y.COND, 38)); d.rounded_rectangle((box[2] - tw - 30, y - 26, box[2], y + 26), radius=10, fill=col)
        d.text((box[2] - 15, y), lab, font=Y.F(Y.COND, 38), fill=Y.DARK, anchor='rm')
    if t > T(97): Y.tag_pointer(ImageDraw.Draw(img), 'CHIUSURA H1 FUORI', (box[0] + 12 + 7 * step, py(3761)), (330, py(3772)), Y.ease((t - T(97)) / 0.4), Y.GREEN)
    if t > T(104):
        x6 = box[0] + 12 + 6 * step
        Y.tag_pointer(ImageDraw.Draw(img), 'PRIMA SPINTA', (x6, py(3763)), (330, py(3741)), Y.ease((t - T(104)) / 0.4), Y.RED)
        Y.stroke(ImageDraw.Draw(img), [(x6 - 30, py(3770)), (x6 + 30, py(3755))], Y.ease((t - T(106)) / 0.3), Y.RED, 7, seed=12)
    if t > T(115): img = SP(img, lambda b: Y.stamp(b, 'NON OPERO', (CX, 1260), 110, Y.RED, -4), t, T(115), enter='stamp', idle='wobble', seed=29, dur=0.3, amp=0.4)
    ImageDraw.Draw(img).text((CX, 1400), 'esempio didattico', font=Y.F(Y.SANS, 30), fill=(150, 150, 150), anchor='mm')
    img = Y.camera(img, t, CUTS[6], punches=[T(91), T(94), T(97), T(100), T(104), T(113), T(116)], shakes=[T(116)], push=0.03)
    img = Y.color_flash(img, t, [T(97)], Y.GREEN, 0.1, 0.2)
    return Y.color_flash(img, t, [T(116)], Y.RED, 0.12, 0.22), True
ev(T(90), 'swipe', 0.6); [ev(T(90) + k * 0.12, 'tick', 0.25) for k in range(6)]; ev(T(91), 'pop_hi', 0.5); ev(T(93), 'pop_hi', 0.5); ev(T(95), 'click', 0.5); ev(T(97), 'ding', 0.6)
ev(T(100), 'pop', 0.4); ev(T(104), 'alert', 0.5); ev(T(106), 'glitch', 0.3); ev(T(108), 'whoosh', 0.4); ev(T(113), 'pop', 0.5); ev(T(115), 'stamp', 0.8)

# 8 CTA NOTTE (+ SALVALO)
CTA_T = [T(123), T(124), T(129), T(145)]
def s8(t):
    img = Y.night_bg(t); img = Y.dust(img, t, 50, 17, Y.GOLD, 55)
    img = SP(img, lambda b: title(b, [('se ti è stata', 'serif', 80, Y.WHITE), ('UTILE', 'big', 110, Y.GOLD)], 230), t, T(117), enter='drop', idle='float', seed=46)
    if t > T(122): img = SP(img, lambda b: Y.pill(ImageDraw.Draw(b), 'SALVALO', (CX, 345), Y.GOLD, 46, filled=True) or b, t, T(122), enter='stamp', idle='breathe', seed=47, dur=0.3)
    img = Y.cta_four(img, t, CTA_T, 'SOPRA/SOTTO', y0=560)
    if t > T(135): img = SP(img, lambda b: title(b, [('a fine settimana sopra o sotto', 'serif', 50, Y.WHITE), ('3.700?', 'big', 80, Y.GOLD)], 1480), t, T(135), enter='rise', idle='float', seed=48)
    return Y.camera(img, t, CUTS[7], punches=[T(122)] + CTA_T + [T(143)], push=0.03), True
ev(T(117), 'pop'); ev(T(121), 'pop_hi', 0.5); ev(T(122), 'stamp', 0.6); ev(CTA_T[0], 'pop'); ev(CTA_T[1], 'pop_hi'); ev(CTA_T[1] + 0.05, 'bubble', 0.6); ev(CTA_T[2], 'bubble'); ev(T(135), 'swoosh_up', 0.4); ev(T(143), 'ding', 0.5); ev(CTA_T[3], 'swoosh_up'); ev(CTA_T[3] + 0.1, 'coin')

# 9 INVITO IN PRIVATO
def bubble_icon(d, cx, cy, s, col):
    d.rounded_rectangle((cx - s, cy - s * 0.7, cx + s, cy + s * 0.55), radius=int(s * 0.35), outline=col, width=10)
    d.polygon([(cx - s * 0.45, cy + s * 0.5), (cx - s * 0.75, cy + s * 0.95), (cx - s * 0.1, cy + s * 0.5)], fill=col)
    for k in (-1, 0, 1): d.ellipse((cx + k * s * 0.45 - 12, cy - 12 - s * 0.08, cx + k * s * 0.45 + 12, cy + 12 - s * 0.08), fill=col)
def link_icon(d, cx, cy, s, col):
    for dx in (-0.35, 0.35): d.rounded_rectangle((cx + dx * s - s * 0.45, cy - s * 0.22, cx + dx * s + s * 0.45, cy + s * 0.22), radius=int(s * 0.22), outline=col, width=10)
def s9(t):
    img = Y.night_bg(t); img = Y.light_beams(img, t); img = Y.dust(img, t, 40, 23, Y.GOLD, 45)
    img = SP(img, lambda b: title(b, [('se vuoi più', 'serif', 76, Y.WHITE), ('INFORMAZIONI', 'big', 104, Y.GOLD)], 330), t, T(153), enter='drop', idle='float', seed=34)
    if t > T(157):
        img = SP(img, lambda b: bubble_icon(ImageDraw.Draw(b), CX, 620, 130, Y.WHITE) or b, t, T(157), enter='pop', idle='float', seed=35)
        img = SP(img, lambda b: big(b, 'SCRIVIMI IN PRIVATO', (CX, 860), 92, Y.WHITE), t, T(157) + 0.1, enter='stamp', idle='breathe', seed=36, dur=0.3)
    if not TIKTOK and t > T(160):
        img = SP(img, lambda b: title(b, [('o', 'serif', 70, Y.WHITE)], 1010), t, T(160), enter='pop', idle='float', seed=37)
        img = SP(img, lambda b: link_icon(ImageDraw.Draw(b), CX, 1160, 120, Y.GOLD) or b, t, T(163), enter='pop', idle='float', seed=38)
        img = SP(img, lambda b: big(b, 'CLICCA IL LINK IN BIO', (CX, 1330), 88, Y.GOLD), t, T(161), enter='stamp', idle='breathe', seed=39, dur=0.3)
    img = Y.camera(img, t, CUTS[8], punches=[T(156), T(157), T(163)], push=0.03)
    return Y.color_flash(img, t, [T(157)], Y.GOLD, 0.1, 0.2), True
ev(T(153), 'pop'); ev(T(156), 'pop_hi', 0.5); ev(T(157), 'bubble'); ev(T(157) + 0.1, 'stamp', 0.6)
if not TIKTOK: ev(T(160), 'pop', 0.5); ev(T(163), 'click', 0.7); ev(T(161), 'stamp', 0.6)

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
NAME = 'yardfx_anteprima_21-25dic'
if __name__ == '__main__':
    m = sys.argv[1]; tag = 'tt' if TIKTOK else 'ig'
    if m == 'preview':
        Y.contact_sheet(frame, [float(x) for x in sys.argv[2:]], os.path.join(D, 'preview.png'), w=int(os.environ.get('PW','180')))
    elif m == 'main':
        enc(os.path.join(D, 'main.mp4'), 0, int(CUTS[8] * Y.FPS))
    elif m == 'tail':
        enc(os.path.join(D, f'tail_{tag}.mp4'), int(CUTS[8] * Y.FPS), int(DUR * Y.FPS))
    elif m == 'mix':
        S.music_cinematic(os.path.join(D, f'base_{tag}.wav'), DUR)
        v = os.path.join(D, 'voce.mp3')
        if TIKTOK:
            v = os.path.join(D, 'voce_tt.wav'); Y.cut_voice(os.path.join(D, 'voce.mp3'), WORDS, LAST_TT, v)
        a = S.mix(os.path.join(D, f'audio_{tag}.m4a'), DUR, voce=v, musica=os.path.join(D, f'base_{tag}.wav'), eventi=EV, music_db=-17)
        lst = os.path.join(D, f'list_{tag}.txt'); open(lst, 'w').write(f"file 'main.mp4'\nfile 'tail_{tag}.mp4'\n")
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-i', a, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'copy', '-shortest', '-movflags', '+faststart',
                        os.path.join(D, f'{NAME}_{"tiktok" if TIKTOK else "instagram"}.mp4')], check=True)
        print('ok', DUR, len(EV))
