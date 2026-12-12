"""Anteprima settimana 14-18 dicembre 2026 (lun 14/12). Struttura in 8 pezzi + invito in privato.
Dati (cercati il 12/12): oro chiuso venerdì 11/12 a circa 3.725 (Investing.com 3.731, FX Leaders/MQL5 3.720-3.730), minimo di venerdì 3.641,
massimo della settimana 3.854 con rifiuto sotto 3.800. Calendario USA: lun niente dati; mar 15 PPI 14:30; mer 16 vendite al dettaglio e PMI;
gio 17 richieste di sussidi di disoccupazione (Schaeffer's, eOption, Helious).
1 HOOK   NOTTE      T0   3.725 luminoso · dopo FED e CPI · SOPRA o SOTTO 3.800?
2 INTRO  POSTER     T17  3 DATI · 2 LIVELLI che DECIDONO (contatori)
3 CORPO  TERMINALE  T29  linea del tempo LUN-GIO a nodi: OGGI niente dati · MAR 14:30 PPI · MER VENDITE + PMI · GIO DISOCCUPAZIONE
4 LOOP   NERO-ROSSO T56  i dati DA SOLI · NON BASTANO
5 CORPO  TERMINALE* T63  (progetto) grafico H4 della settimana scorsa: 3.800 RESPINTO · 3.641 MINIMO DI VENERDÌ
6 LOOP   RAGGI ORO  T81  il PUNTO che CONTA
7 CORPO  QUADERNO   T88  scatola tra i due livelli con zig-zag LATERALIZZARE · frecce CHIUSURA H1 sopra/sotto -> LA DIREZIONE
8 CTA    NOTTE      T111 4 paletti + sondaggio SOPRA o SOTTO 3.800
9 INVITO NOTTE      T131 scrivimi in privato (TikTok) / + link in bio (Instagram) · outro
Base: S.music (tensione). Transizioni: wipe, zoom, tear, blur, whip_v, whip, wipe, blur."""
import sys, os, math, json, subprocess
sys.path.insert(0, '/home/user/bot-telegram/contenuti/yardfx_video'); import yardfx as Y; import suoni as S
from PIL import Image, ImageDraw, ImageFilter
D = os.path.dirname(os.path.abspath(__file__))
WORDS = json.load(open(os.path.join(D, 'words.json')))
TIKTOK = os.environ.get('TIKTOK') == '1'
G = Y.make_groups(WORDS)
T = lambda i: WORDS[i][1]
TT_CUT = (WORDS[137][2] + WORDS[138][1]) / 2
VEND = (TT_CUT - 0.3 + 0.05) if TIKTOK else WORDS[-1][2]
KEYS = {6, 8, 10, 14, 19, 25, 28, 30, 35, 37, 40, 43, 48, 55, 60, 62, 65, 73, 76, 78, 85, 87, 93, 96, 98, 101, 103, 106, 110}
CUTS = [0, T(17), T(29), T(56), T(63), T(81), T(88), T(111), T(131), VEND + 0.3]
OUT_LEN = 3.8 if TIKTOK else 2.6; DUR = CUTS[-1] + OUT_LEN
TRANS = ['wipe', 'zoom', 'tear', 'blur', 'whip_v', 'whip', 'wipe', 'blur']
TD = 0.4
EV = []
def ev(t, n, g=1.0): EV.append((round(t, 3), n, g))
SP = Y.sprite; CX = Y.SAFE_CX; INK = Y.INK
def big(b, s, xy, size, col, font=Y.BIG): ImageDraw.Draw(b).text(xy, s, font=Y.F(font, size), fill=col, anchor='mm')
def title(b, parts, y, cx=CX): Y.mixed_title(ImageDraw.Draw(b), parts, y, cx=cx)

for _i, _s in [(6, '3.725,'), (14, '3.800,'), (65, '3.800:'), (76, '3.641,'), (103, '3.800'), (106, '3.641')]: WORDS[_i][0] = _s

# 1 HOOK NOTTE
def s1(t):
    img = Y.night_bg(t); img = Y.dust(img, t, 45, 3, Y.GOLD, 45); img = Y.spotlight(img, CX, 60, 900, 600, 60)
    img = SP(img, lambda b: title(b, [("l'oro ha chiuso a", 'serif', 70, Y.WHITE)], 300), t, -0.4, enter='drop', idle='float', seed=1)
    img = SP(img, lambda b: Y.glow_text(b, '3.725', (CX, 500), 210, Y.GOLD), t, -0.3, enter='stamp', idle='breathe', seed=2, dur=0.3)
    img = SP(img, lambda b: title(b, [('dopo', 'serif', 70, Y.MUTE), ('FED', 'big', 110, Y.WHITE), ('e', 'serif', 70, Y.MUTE), ('CPI', 'big', 110, Y.WHITE)], 720), t, -0.2, enter='rise', idle='float', seed=3)
    img = SP(img, lambda b: big(b, 'SOPRA', (CX - 190, 950), 120, Y.GREEN), t, -0.1, enter='pop', idle='float', seed=4)
    img = SP(img, lambda b: title(b, [('o', 'serif', 70, Y.WHITE)], 950), t, -0.1, enter='pop', idle='float', seed=5)
    img = SP(img, lambda b: big(b, 'SOTTO', (CX + 190, 950), 120, Y.RED), t, -0.1, enter='pop', idle='float', seed=6)
    img = SP(img, lambda b: Y.glow_text(b, '3.800?', (CX, 1150), 170, Y.WHITE), t, -0.1, enter='stamp', idle='breathe', seed=7, dur=0.3)
    if t > T(15): img = SP(img, lambda b: title(b, [('questa', 'serif', 66, Y.WHITE), ('SETTIMANA', 'big', 96, Y.GOLD)], 1330), t, T(15), enter='rise', idle='float', seed=8)
    img = Y.camera(img, t, 0, punches=[T(6), T(8), T(11), T(14), T(16)], shakes=[T(14)])
    img = Y.color_flash(img, t, [T(11)], Y.GREEN, 0.1, 0.2)
    return Y.color_flash(img, t, [T(13)], Y.RED, 0.1, 0.2), True
ev(0, 'boom', 0.6); ev(0.05, 'stamp', 0.5); ev(T(6), 'coin', 0.6); ev(T(8), 'pop'); ev(T(10), 'pop'); ev(T(11), 'pop_hi'); ev(T(13), 'pop_hi'); ev(T(14), 'stamp', 0.6); ev(T(15), 'swoosh_up', 0.5); ev(T(16), 'ding', 0.5)

# 2 POSTER: 3 dati, 2 livelli
def s2(t):
    img = Y.poster_bg(t)
    img = SP(img, lambda b: title(b, [('ecco', 'serif', 80, INK)], 360), t, T(17), enter='drop', idle='float', seed=9)
    if t > T(19):
        img = SP(img, lambda b: big(b, '3', (CX - 200, 620), 260, Y.GOLDK), t, T(19), enter='stamp', idle='breathe', seed=10, dur=0.3)
        img = SP(img, lambda b: big(b, 'DATI', (CX + 120, 640), 150, INK), t, T(20), enter='left', idle='float', seed=11)
    if t > T(25):
        img = SP(img, lambda b: big(b, '2', (CX - 200, 960), 260, Y.RED), t, T(25), enter='stamp', idle='breathe', seed=12, dur=0.3)
        img = SP(img, lambda b: big(b, 'LIVELLI', (CX + 150, 980), 140, INK), t, T(26), enter='left', idle='float', seed=13)
    if t > T(28): img = SP(img, lambda b: Y.stamp(b, 'CHE DECIDONO', (CX, 1230), 100, Y.RED, -4), t, T(28), enter='stamp', idle='wobble', seed=14, dur=0.3, amp=0.4)
    img = Y.camera(img, t, CUTS[1], punches=[T(19), T(25), T(28)], shakes=[T(28)])
    return Y.color_flash(img, t, [T(28)], Y.RED, 0.1, 0.2), False
ev(T(17), 'pop', 0.5); ev(T(19), 'stamp', 0.7); ev(T(20), 'swipe', 0.5); ev(T(25), 'stamp', 0.7); ev(T(26), 'swipe', 0.5); ev(T(28), 'boom', 0.4); ev(T(28) + 0.05, 'stamp', 0.6)

# 3 TERMINALE: calendario
def s3(t):
    img = Y.term_bg(); img = Y.light_sweep(img, t + 0.8, 3.4, 200, 30); img = Y.dust(img, t, 20, 11, Y.ICE, 25)
    act = 0 if t < T(33) else (1 if t < T(41) else (2 if t < T(49) else 3))
    items = [('LUN', 'OGGI', ''), ('MAR', '15', ' '), ('MER', '16', ' '), ('GIO', '17', ' ')]
    img = Y.timeline_nodes(img, items, 330, act, t, T(29), x0=200, x1=880)
    d = ImageDraw.Draw(img)
    if t < T(33):
        img = SP(img, lambda b: title(b, [('oggi', 'serif', 80, Y.WHITE), ('NIENTE DATI', 'big', 110, Y.MUTE)], 700), t, T(29), enter='drop', idle='float', seed=15)
        if t > T(32): img = SP(img, lambda b: big(b, 'IMPORTANTI', (CX, 860), 90, Y.MUTE), t, T(32), enter='pop', idle='float', seed=16)
    else:
        rows = [(T(33), 'MARTEDÌ', [('14:30', T(35), Y.WHITE), ('PPI', T(37), Y.GOLD)], "l'inflazione dei produttori", T(38)),
                (T(41), 'MERCOLEDÌ', [('VENDITE', T(43), Y.WHITE), ('+ PMI', T(48), Y.GOLD)], 'al dettaglio', T(44)),
                (T(49), 'GIOVEDÌ', [('SUSSIDI', T(53), Y.GOLD)], 'di disoccupazione', T(54))]
        for k, (t0, day, parts, sub, ts) in enumerate(rows):
            if t < t0: continue
            y = 560 + k * 300
            def card(b, y=y, day=day):
                dd = ImageDraw.Draw(b); dd.rounded_rectangle((130, y - 110, 890, y + 120), radius=28, fill=Y.CARD, outline=Y.GOLD if k == act - 1 else Y.CARD_LINE, width=3)
                dd.text((170, y - 60), day, font=Y.F(Y.COND, 50), fill=Y.ICE, anchor='lm')
            img = SP(img, card, t, t0, enter='left', idle='float', seed=20 + k)
            d = ImageDraw.Draw(img); x = 170
            for s, tt, col in parts:
                if t > tt: d.text((x, y + 15), s, font=Y.F(Y.BIG, 86), fill=col, anchor='lm'); x += d.textlength(s, font=Y.F(Y.BIG, 86)) + 30
            if t > ts: Y.hand(d, sub, (510, y + 85), 44, Y.WHITE, Y.ease((t - ts) / 0.5))
    img = Y.camera(img, t, CUTS[2], punches=[T(30), T(35), T(37), T(43), T(48), T(53)], push=0.035)
    return Y.color_flash(img, t, [T(37), T(48), T(53)], Y.GOLD, 0.1, 0.2), True
ev(T(29), 'click', 0.6); ev(T(30), 'glitch', 0.3); ev(T(33), 'swipe', 0.6); ev(T(35), 'tick', 0.6); ev(T(37), 'stamp', 0.6); ev(T(38), 'click', 0.4)
ev(T(41), 'swipe', 0.6); ev(T(43), 'pop', 0.6); ev(T(44), 'click', 0.4); ev(T(48), 'pop_hi', 0.6); ev(T(49), 'swipe', 0.6); ev(T(53), 'stamp', 0.6); ev(T(54), 'click', 0.4)

# 4 LOOP rosso
def s4(t):
    img = Y.red_silhouette_bg(t)
    img = SP(img, lambda b: title(b, [('ma i dati', 'serif', 84, Y.WHITE)], 620), t, T(56), enter='drop', idle='float', seed=30)
    if t > T(59): img = SP(img, lambda b: big(b, 'DA SOLI', (CX, 800), 150, Y.WHITE), t, T(59), enter='pop', idle='float', seed=31)
    if t > T(61): img = SP(img, lambda b: big(b, 'NON BASTANO', (CX, 1000), 150, Y.RED), t, T(61), enter='stamp', idle='wobble', seed=32, dur=0.3, amp=0.4)
    img = Y.camera(img, t, CUTS[3], punches=[T(60), T(62)], shakes=[T(62)])
    return Y.color_flash(img, t, [T(62)], Y.RED, 0.16, 0.3), True
ev(T(56), 'riser', 0.3); ev(T(59), 'pop'); ev(T(61), 'stamp'); ev(T(62), 'glitch', 0.5); ev(T(62) + 0.05, 'boom', 0.5)

# 5 PROGETTO: grafico H4 della settimana scorsa con i due livelli
PATH = [(3780, 3795, 3770, 3788), (3788, 3800, 3778, 3784), (3784, 3797, 3772, 3792), (3792, 3799, 3780, 3786), (3786, 3794, 3760, 3766),
        (3766, 3780, 3717, 3770), (3770, 3854, 3768, 3812), (3812, 3820, 3790, 3796), (3796, 3802, 3756, 3760), (3760, 3765, 3735, 3740),
        (3740, 3748, 3700, 3705), (3705, 3712, 3682, 3690), (3690, 3698, 3641, 3668), (3668, 3712, 3662, 3706), (3706, 3732, 3700, 3725)]
CS = [{'o': o, 'h': h, 'l': l, 'c': c, 'g': c >= o} for o, h, l, c in PATH]
def s5(t):
    img = Y.blueprint_bg(t); img = Y.dust(img, t, 25, 21, Y.WHITE, 30)
    target = 1.0; lo_, hi_ = 0.0, 1.0
    n = len(CS) * min(1, max(0.05, (t - T(63)) / 1.6))
    target = int(n) / len(CS)
    for _ in range(30):
        mid = (lo_ + hi_) / 2
        if Y.ease(mid) < target: lo_ = mid
        else: hi_ = mid
    lv = []
    if t > T(65): lv.append((3800, '3.800', Y.RED))
    if t > T(76): lv.append((3641, '3.641', Y.GREEN))
    Y.candles_chart(img, CS, (150, 500, 880, 1180), 3620, 3870, hi_ + 1e-6, levels=lv)
    img = SP(img, lambda b: title(b, [('sopra', 'serif', 64, Y.WHITE), ('3.800', 'big', 100, Y.RED)], 330), t, T(63), enter='drop', idle='float', seed=33)
    if t > T(73): img = SP(img, lambda b: Y.stamp(b, 'RESPINTO', (640, 470), 70, Y.RED, -4), t, T(73), enter='stamp', idle='wobble', seed=34, dur=0.3, amp=0.4)
    if t > T(74): img = SP(img, lambda b: title(b, [('sotto', 'serif', 60, Y.WHITE), ('3.641', 'big', 96, Y.GREEN)], 1320), t, T(74), enter='rise', idle='float', seed=35)
    if t > T(78): img = SP(img, lambda b: title(b, [('il minimo di', 'serif', 52, Y.WHITE), ('VENERDÌ', 'big', 70, Y.GOLD)], 1430), t, T(78), enter='pop', idle='float', seed=36)
    img = Y.camera(img, t, CUTS[4], punches=[T(65), T(73), T(76), T(80)], shakes=[T(73)], push=0.035)
    img = Y.color_flash(img, t, [T(73)], Y.RED, 0.12, 0.22)
    return Y.color_flash(img, t, [T(76)], Y.GREEN, 0.12, 0.22), True
ev(T(63), 'whoosh', 0.6); [ev(T(63) + k * 0.12, 'tick', 0.25) for k in range(12)]; ev(T(65), 'stamp', 0.6); ev(T(73), 'boom', 0.4); ev(T(73) + 0.05, 'stamp', 0.7); ev(T(74), 'swoosh_up', 0.4); ev(T(76), 'ding', 0.6); ev(T(78), 'pop', 0.6)

# 6 RAGGI: loop
def s6(t):
    img = Y.sunburst_bg(t); img = Y.dust(img, t, 40, 5, Y.GOLD, 40)
    img = SP(img, lambda b: title(b, [("e qui c'è il", 'serif', 80, Y.WHITE)], 640), t, T(81), enter='drop', idle='float', seed=37)
    if t > T(85): img = Y.letter_rise(img, 'PUNTO', (CX, 840), 190, Y.GOLD, t, T(85))
    if t > T(86): img = SP(img, lambda b: title(b, [('che', 'serif', 76, Y.WHITE), ('CONTA', 'big', 130, Y.WHITE)], 1060), t, T(86), enter='stamp', idle='wobble', seed=38, dur=0.3, amp=0.4)
    img = Y.camera(img, t, CUTS[5], punches=[T(85), T(87)], shakes=[T(87)])
    return Y.color_flash(img, t, [T(87)], Y.GOLD, 0.15, 0.3), True
ev(T(81), 'pop', 0.5); ev(T(85), 'boom', 0.5); ev(T(86), 'stamp', 0.6); ev(T(87), 'pop_hi', 0.5)

# 7 QUADERNO: la scatola tra i due livelli
def s7(t):
    img = Y.grid_paper(); d = ImageDraw.Draw(img)
    yT, yB = 560, 1000
    if t > T(88):
        a = Y.ease((t - T(88)) / 0.5)
        Y.stroke(d, [(170, yT), (170 + 680 * a, yT)], 1, Y.RED, 7, seed=2); Y.stroke(d, [(170, yB), (170 + 680 * a, yB)], 1, Y.GREEN_K, 7, seed=3)
        d.text((170, yT - 34), '3.800', font=Y.F(Y.COND, 40), fill=Y.RED, anchor='lm'); d.text((170, yB + 34), '3.641', font=Y.F(Y.COND, 40), fill=Y.GREEN_K, anchor='lm')
    if t > T(94):
        pts = [(200 + i * 60, (yT + yB) / 2 + (150 if i % 2 else -150) * (0.6 + 0.3 * math.sin(i))) for i in range(11)]
        k = max(2, int(len(pts) * Y.ease((t - T(94)) / 1.2))); Y.stroke(d, pts[:k], 1, INK, 7, seed=5)
    if t > T(96): img = SP(img, lambda b: big(b, 'LATERALIZZARE', (CX, 330), 100, Y.GOLDK), t, T(96), enter='stamp', idle='wobble', seed=39, dur=0.3, amp=0.4)
    d = ImageDraw.Draw(img)
    if t > T(98): img = SP(img, lambda b: title(b, [('chiusura della candela', 'serif', 56, INK), ('H1', 'big', 90, INK)], 1120), t, T(98), enter='rise', idle='float', seed=40)
    d = ImageDraw.Draw(img)
    if t > T(102): Y.arrow(d, 860, yT + 40, 860, yT - 120, Y.ease((t - T(102)) / 0.35), Y.GREEN_K, 9, 11)
    if t > T(104): Y.arrow(d, 860, yB - 40, 860, yB + 130, Y.ease((t - T(105)) / 0.35), Y.RED, 9, 12)
    if t > T(102): img = SP(img, lambda b: title(b, [('sopra', 'serif', 56, INK), ('3.800', 'big', 80, Y.GREEN_K), ('o sotto', 'serif', 56, INK), ('3.641', 'big', 80, Y.RED)], 1240), t, T(102), enter='pop', idle='float', seed=41)
    if t > T(108): img = SP(img, lambda b: Y.stamp(b, 'LA DIREZIONE', (CX, 1400), 100, INK, -4), t, T(108), enter='stamp', idle='wobble', seed=42, dur=0.3, amp=0.4)
    img = Y.camera(img, t, CUTS[6], punches=[T(93), T(96), T(101), T(103), T(106), T(110)], shakes=[T(110)], push=0.03)
    return Y.color_flash(img, t, [T(110)], Y.GOLD, 0.12, 0.22), False
ev(T(88), 'click', 0.6); ev(T(93), 'pop', 0.5); [ev(T(94) + k * 0.12, 'tick', 0.25) for k in range(10)]; ev(T(96), 'stamp', 0.7); ev(T(98), 'swoosh_up', 0.5); ev(T(101), 'pop', 0.5)
ev(T(102), 'whoosh', 0.5); ev(T(103), 'pop_hi', 0.6); ev(T(105), 'whoosh', 0.5); ev(T(106), 'pop_hi', 0.6); ev(T(108), 'stamp', 0.8); ev(T(110), 'ding', 0.6)

# 8 CTA NOTTE
CTA_T = [T(116), T(119), T(121), T(126)]
def poll38(d, y):
    for i, (s, c) in enumerate([('SOPRA', Y.GREEN), ('SOTTO', Y.RED)]):
        x0 = 120 + i * 410; d.rounded_rectangle((x0, y, x0 + 370, y + 190), radius=30, fill=tuple(int(v * 0.25) for v in c), outline=c, width=5)
        d.text((x0 + 185, y + 95), s, font=Y.F(Y.BIG, 84), fill=c, anchor='mm')
    d.text((CX, y + 95), 'o', font=Y.F(Y.SERIF, 64), fill=Y.WHITE, anchor='mm')
def s8(t):
    img = Y.night_bg(t); img = Y.dust(img, t, 50, 17, Y.GOLD, 55)
    img = SP(img, lambda b: title(b, [('se ti è stata', 'serif', 80, Y.WHITE), ('UTILE', 'big', 110, Y.GOLD)], 300), t, T(111), enter='drop', idle='float', seed=43)
    if t > T(122): img = SP(img, lambda b: poll38(ImageDraw.Draw(b), 1290) or b, t, T(122), enter='pop', idle='float', seed=44)
    img = Y.cta_four(img, t, CTA_T, 'SOPRA/SOTTO', y0=480)
    return Y.camera(img, t, CUTS[7], punches=CTA_T, push=0.03), True
ev(T(111), 'pop'); ev(T(115), 'pop_hi', 0.5); ev(CTA_T[0], 'pop'); ev(CTA_T[1], 'pop_hi'); ev(CTA_T[1] + 0.05, 'bubble', 0.6); ev(CTA_T[2], 'bubble'); ev(T(122), 'pop', 0.6); ev(T(124), 'pop', 0.6); ev(CTA_T[3], 'swoosh_up'); ev(CTA_T[3] + 0.1, 'coin')

# 9 INVITO IN PRIVATO
def bubble_icon(d, cx, cy, s, col):
    d.rounded_rectangle((cx - s, cy - s * 0.7, cx + s, cy + s * 0.55), radius=int(s * 0.35), outline=col, width=10)
    d.polygon([(cx - s * 0.45, cy + s * 0.5), (cx - s * 0.75, cy + s * 0.95), (cx - s * 0.1, cy + s * 0.5)], fill=col)
    for k in (-1, 0, 1): d.ellipse((cx + k * s * 0.45 - 12, cy - 12 - s * 0.08, cx + k * s * 0.45 + 12, cy + 12 - s * 0.08), fill=col)
def link_icon(d, cx, cy, s, col):
    for dx in (-0.35, 0.35): d.rounded_rectangle((cx + dx * s - s * 0.45, cy - s * 0.22, cx + dx * s + s * 0.45, cy + s * 0.22), radius=int(s * 0.22), outline=col, width=10)
def s9(t):
    img = Y.night_bg(t); img = Y.light_beams(img, t); img = Y.dust(img, t, 40, 23, Y.GOLD, 45)
    img = SP(img, lambda b: title(b, [('se vuoi più', 'serif', 76, Y.WHITE), ('INFORMAZIONI', 'big', 104, Y.GOLD)], 330), t, T(131), enter='drop', idle='float', seed=34)
    if t > T(135):
        img = SP(img, lambda b: bubble_icon(ImageDraw.Draw(b), CX, 620, 130, Y.WHITE) or b, t, T(135), enter='pop', idle='float', seed=35)
        img = SP(img, lambda b: big(b, 'SCRIVIMI IN PRIVATO', (CX, 860), 92, Y.WHITE), t, T(135) + 0.1, enter='stamp', idle='breathe', seed=36, dur=0.3)
    if not TIKTOK and t > T(138):
        img = SP(img, lambda b: title(b, [('o', 'serif', 70, Y.WHITE)], 1010), t, T(138), enter='pop', idle='float', seed=37)
        img = SP(img, lambda b: link_icon(ImageDraw.Draw(b), CX, 1160, 120, Y.GOLD) or b, t, T(141), enter='pop', idle='float', seed=38)
        img = SP(img, lambda b: big(b, 'CLICCA IL LINK IN BIO', (CX, 1330), 88, Y.GOLD), t, T(139), enter='stamp', idle='breathe', seed=39, dur=0.3)
    img = Y.camera(img, t, CUTS[8], punches=[T(134), T(135), T(141)], push=0.03)
    return Y.color_flash(img, t, [T(135)], Y.GOLD, 0.1, 0.2), True
ev(T(131), 'pop'); ev(T(134), 'pop_hi', 0.5); ev(T(135), 'bubble'); ev(T(135) + 0.1, 'stamp', 0.6)
if not TIKTOK: ev(T(138), 'pop', 0.5); ev(T(141), 'click', 0.7); ev(T(139), 'stamp', 0.6)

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
NAME = 'yardfx_anteprima_14-18dic'
if __name__ == '__main__':
    m = sys.argv[1]; tag = 'tt' if TIKTOK else 'ig'
    if m == 'preview':
        Y.contact_sheet(frame, [float(x) for x in sys.argv[2:]], os.path.join(D, 'preview.png'), w=int(os.environ.get('PW','180')))
    elif m == 'main':
        enc(os.path.join(D, 'main.mp4'), 0, int(CUTS[8] * Y.FPS))
    elif m == 'tail':
        enc(os.path.join(D, f'tail_{tag}.mp4'), int(CUTS[8] * Y.FPS), int(DUR * Y.FPS))
    elif m == 'mix':
        S.music(os.path.join(D, f'base_{tag}.wav'), DUR, 96, 'tensione', 7)
        v = os.path.join(D, 'voce.mp3')
        if TIKTOK:
            v = os.path.join(D, 'voce_tt.wav'); Y.cut_voice(os.path.join(D, 'voce.mp3'), WORDS, 137, v)
        a = S.mix(os.path.join(D, f'audio_{tag}.m4a'), DUR, voce=v, musica=os.path.join(D, f'base_{tag}.wav'), eventi=EV, music_db=-17)
        lst = os.path.join(D, f'list_{tag}.txt'); open(lst, 'w').write(f"file 'main.mp4'\nfile 'tail_{tag}.mp4'\n")
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-i', a, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'copy', '-shortest', '-movflags', '+faststart',
                        os.path.join(D, f'{NAME}_{"tiktok" if TIKTOK else "instagram"}.mp4')], check=True)
        print('ok', DUR, len(EV))
