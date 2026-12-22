"""News day mer 23/12/2026: PCE (novembre) e PIL (terzo trimestre, terza stima) alle 14:30 ora italiana. Struttura in 8 pezzi + invito in privato.
Dati (22/12): oro intorno a 3.600 dopo due giorni in calo (FX Leaders 3.598, FXStreet poco sopra 3.600; supporto 3.575);
attese: inflazione PCE ancora sopra il 3% (core 3,2-3,3% annuo), PIL invariato al 4,3% (Admiral Markets, heygotrade, Investing.com);
primo dato sull'inflazione dopo il rialzo FED del 9/12. Livelli: sotto 3.575, sopra 3.650 (rotto in questi giorni).
1 HOOK   NERO-ORO   T0   orologio + OGGI 14:30 · L'ULTIMO DATO FORTE DELL'ANNO · l'oro è già SCESO · 3.600 rosso
2 INTRO  POSTER     T15  ecco cosa ESCE · i DUE LIVELLI che guardo (due assi disegnati)
3 CORPO  TERMINALE  T24  schede PCE (l'inflazione che guarda la FED) e PIL (americano) con le ATTESE: SOPRA IL 3% · 4,3% · PRIMO DATO DOPO IL RIALZO DEL 9 DICEMBRE
4 LOOP   NERO-ROSSO T64  ma conta COME ESCE · RISPETTO ALLE ATTESE
5 CORPO  QUADERNO   T71  due rami: SOPRA LE ATTESE -> DOLLARO SI RAFFORZA -> ORO SOTTO PRESSIONE · SOTTO -> ORO PUÒ RIMBALZARE · timbro DI SOLITO, NON SEMPRE
6 LOOP   VERDE NATALE T96 e OCCHIO · SETTIMANA DI NATALE
7 CORPO  TERMINALE  T103 POCHI ORDINI · MOVIMENTI ESAGERATI · grafico H1: SOTTO 3.575 · SOPRA 3.650 LIVELLO ROTTO · CHIUSURA H1 · PRIMA SPINTA barrata
8 CTA    NOTTE      T133 4 paletti, scrivi SOPRA o SOTTO
9 INVITO NOTTE      T155 scrivimi in privato (TikTok) / + link in bio (Instagram) · outro
Base: S.music mood tensione (non usata nelle ultime settimane). Transizioni: whip_v, blur, tear, zoom, whip, wipe, blur, whip_v."""
import sys, os, math, json, subprocess
sys.path.insert(0, '/home/user/bot-telegram/contenuti/yardfx_video'); import yardfx as Y; import suoni as S
from PIL import Image, ImageDraw, ImageFilter
D = os.path.dirname(os.path.abspath(__file__))
WORDS = json.load(open(os.path.join(D, 'words.json')))
TIKTOK = os.environ.get('TIKTOK') == '1'
G = Y.make_groups(WORDS)
T = lambda i: WORDS[i][1]
LAST_TT = 161
TT_CUT = (WORDS[LAST_TT][2] + WORDS[LAST_TT + 1][1]) / 2
VEND = (TT_CUT - 0.25) if TIKTOK else WORDS[-1][2]
KEYS = {2, 5, 6, 11, 14, 17, 21, 27, 28, 32, 35, 41, 43, 45, 50, 55, 58, 60, 62, 63, 65, 67, 70, 72, 74, 78, 80, 85, 88, 91, 93, 95, 97, 102, 104, 105, 110,
        113, 116, 119, 122, 125, 128, 132}
CUTS = [0, T(15), T(24), T(64), T(71), T(96), T(103), T(133), T(155), VEND + 0.3]
OUT_LEN = 3.8 if TIKTOK else 2.6; DUR = CUTS[-1] + OUT_LEN
TRANS = ['whip_v', 'blur', 'tear', 'zoom', 'whip', 'wipe', 'blur', 'whip_v']
TD = 0.4
EV = []
def ev(t, n, g=1.0): EV.append((round(t, 3), n, g))
SP = Y.sprite; CX = Y.SAFE_CX; INK = Y.INK
def big(b, s, xy, size, col, font=Y.BIG): ImageDraw.Draw(b).text(xy, s, font=Y.F(font, size), fill=col, anchor='mm')
def title(b, parts, y, cx=CX): Y.mixed_title(ImageDraw.Draw(b), parts, y, cx=cx)
def cs_from(path): return [{'o': o, 'h': h, 'l': l, 'c': c, 'g': c >= o} for o, h, l, c in path]

# 1 HOOK nero-oro: orologio, 14:30, oro sceso
def s1(t):
    img = Y.dark_bg(t, 23); img = Y.light_sweep(img, t + 0.3, 3.0, 200, 26)
    img = SP(img, lambda b: title(b, [('oggi alle', 'serif', 80, Y.WHITE)], 300), t, -0.4, enter='drop', idle='float', seed=1)
    img = Y.clock_hands(img, 250, 500, 95, t, Y.GOLD, 0.8)
    img = Y.glow_text(img, '14:30', (620, 500), 200, Y.GOLD)
    if t > T(3):
        def ult(b):
            d = ImageDraw.Draw(b); d.rounded_rectangle((150, 650, 880, 830), radius=30, fill=(28, 24, 18), outline=Y.GOLD, width=4)
            d.text((CX, 700), "L'ULTIMO DATO FORTE", font=Y.F(Y.BIG, 74), fill=Y.WHITE, anchor='mm')
            if t > T(6): d.text((CX, 785), "DELL'ANNO", font=Y.F(Y.BIG, 74), fill=Y.GOLD, anchor='mm')
        img = SP(img, ult, t, T(3), enter='stamp', idle='breathe', seed=2, dur=0.3)
    if t > T(8): img = SP(img, lambda b: title(b, [("e l'oro è già", 'serif', 66, Y.WHITE), ('SCESO', 'big', 100, Y.RED)], 980), t, T(8), enter='rise', idle='float', seed=3)
    if t > T(12):
        img = SP(img, lambda b: title(b, [('intorno a', 'serif', 56, Y.WHITE)], 1110), t, T(12), enter='pop', idle='float', seed=4)
    if t > T(14):
        img = Y.glow_text(img, '3.600', (CX - 40, 1270), 190, Y.RED, halo=(90, 20, 20))
        a = Y.ease((t - T(14)) / 0.4); Y.arrow(ImageDraw.Draw(img), 830, 1180, 830, 1180 + 150 * a, a, Y.RED, 10, 3)
    img = Y.camera(img, t, 0, punches=[0.5, T(3), T(6), T(11), T(14)], shakes=[T(14)])
    img = Y.color_flash(img, t, [0.5], Y.GOLD, 0.1, 0.2)
    return Y.color_flash(img, t, [T(14)], Y.RED, 0.14, 0.26), True
ev(0, 'boom', 0.6); ev(0.05, 'whoosh', 0.5); [ev(0.3 + k * 0.5, 'tick', 0.35) for k in range(4)]; ev(0.5, 'ding', 0.5); ev(T(3), 'stamp', 0.6); ev(T(6), 'pop_hi', 0.5)
ev(T(8), 'swoosh_up', 0.4); ev(T(11), 'alert', 0.4); ev(T(12), 'pop', 0.4); ev(T(14), 'boom', 0.45); ev(T(14) + 0.05, 'swipe', 0.6)

# 2 POSTER: cosa esce e i due livelli
def s2(t):
    img = Y.poster_bg(t)
    img = SP(img, lambda b: title(b, [('ecco cosa', 'serif', 84, INK), ('ESCE', 'big', 150, Y.GOLDK)], 420), t, T(15), enter='drop', idle='float', seed=5)
    if t > T(18): img = SP(img, lambda b: title(b, [('e i', 'serif', 76, INK), ('DUE LIVELLI', 'big', 120, INK)], 760), t, T(18), enter='rise', idle='float', seed=6)
    d = ImageDraw.Draw(img)
    if t > T(20):
        for k, (y, col) in enumerate(((930, Y.GREEN_K), (1090, Y.RED))):
            a = Y.ease((t - T(20) - k * 0.15) / 0.5); Y.stroke(d, [(190, y), (190 + 650 * a, y)], 1, col, 9, seed=k + 1)
    if t > T(22): img = SP(img, lambda b: title(b, [('che guardo', 'serif', 70, INK)], 1010), t, T(22), enter='pop', idle='float', seed=7)
    img = Y.camera(img, t, CUTS[1], punches=[T(17), T(20), T(23)], shakes=[T(17)])
    return Y.color_flash(img, t, [T(17)], Y.GOLD, 0.1, 0.2), False
ev(T(15), 'click', 0.6); ev(T(17), 'stamp', 0.6); ev(T(18), 'swoosh_up', 0.4); ev(T(20), 'whoosh', 0.5); ev(T(21), 'pop', 0.5); ev(T(22), 'pop_hi', 0.4)

# 3 TERMINALE: PCE e PIL con le attese
def card(b, y, head, sub, val, col):
    d = ImageDraw.Draw(b); d.rounded_rectangle((150, y - 85, 880, y + 85), radius=28, fill=(26, 28, 36), outline=col, width=4)
    d.text((190, y - 25), head, font=Y.F(Y.BIG, 84), fill=col, anchor='lm')
    if sub: d.text((190, y + 45), sub, font=Y.F(Y.COND, 42), fill=Y.WHITE, anchor='lm')
    if val:
        d.rounded_rectangle((600, y - 75, 870, y + 10), radius=18, fill=(46, 38, 20))
        d.text((735, y - 55), 'ATTESE', font=Y.F(Y.MONO, 24), fill=Y.MUTE, anchor='mm')
        d.text((735, y - 18), val, font=Y.F(Y.BIG, 50), fill=Y.GOLD, anchor='mm')
def s3(t):
    img = Y.term_bg(); img = Y.dust(img, t, 20, 13, Y.ICE, 25)
    img = SP(img, lambda b: (big(b, 'MERCOLEDÌ 23 · 14:30', (CX, 290), 70, Y.ICE, Y.COND)), t, T(24), enter='drop', idle='float', seed=8)
    if t > T(25): img = SP(img, lambda b: big(b, 'ESCONO INSIEME', (CX, 380), 76, Y.WHITE), t, T(25), enter='pop', idle='float', seed=9)
    if t > T(27): img = SP(img, lambda b: card(b, 560, 'PCE', "l'inflazione che guarda la FED" if t > T(28) else '', 'SOPRA 3%' if t > T(43) else '', Y.GOLD) or b, t, T(27), enter='left', idle='float', seed=10)
    if t > T(35): img = SP(img, lambda b: card(b, 780, 'PIL', 'americano' if t > T(36) else '', '4,3%' if t > T(50) else '', Y.ICE) or b, t, T(35), enter='right', idle='float', seed=11)
    if t > T(51):
        def primo(b):
            d = ImageDraw.Draw(b); d.rounded_rectangle((150, 950, 880, 1250), radius=28, fill=(40, 20, 20), outline=Y.RED, width=4)
            d.text((CX, 1010), 'IL PRIMO DATO', font=Y.F(Y.BIG, 70), fill=Y.WHITE, anchor='mm')
            if t > T(55): d.text((CX, 1085), "SULL'INFLAZIONE", font=Y.F(Y.BIG, 70), fill=Y.GOLD, anchor='mm')
            if t > T(56): d.text((CX, 1170), 'DOPO IL RIALZO DEI TASSI', font=Y.F(Y.COND, 56), fill=Y.WHITE, anchor='mm')
        img = SP(img, primo, t, T(51), enter='rise', idle='float', seed=12)
    if t > T(62): img = SP(img, lambda b: Y.stamp(b, 'DEL 9 DICEMBRE', (CX, 1340), 90, Y.RED, -4), t, T(62), enter='stamp', idle='wobble', seed=13, dur=0.3, amp=0.4)
    img = Y.camera(img, t, CUTS[2], punches=[T(25), T(27), T(32), T(35), T(43), T(50), T(55), T(60), T(62)], shakes=[T(62)], push=0.03)
    return Y.color_flash(img, t, [T(62)], Y.RED, 0.1, 0.2), True
ev(T(24), 'swipe', 0.6); ev(T(25), 'pop', 0.5); ev(T(27), 'pop', 0.6); ev(T(28), 'click', 0.4); ev(T(32), 'ding', 0.4); ev(T(35), 'pop', 0.6); ev(T(36), 'click', 0.4)
ev(T(43), 'pop_hi', 0.6); ev(T(50), 'pop_hi', 0.6); ev(T(51), 'swoosh_up', 0.5); ev(T(55), 'pop', 0.4); ev(T(56), 'click', 0.4); ev(T(62), 'stamp', 0.8)

# 4 LOOP nero-rosso
def s4(t):
    img = Y.red_silhouette_bg(t)
    img = SP(img, lambda b: title(b, [('ma conta', 'serif', 84, Y.WHITE), ('COME ESCE', 'big', 130, Y.WHITE)], 680), t, T(64), enter='drop', idle='float', seed=14)
    if t > T(68): img = SP(img, lambda b: big(b, 'RISPETTO ALLE ATTESE', (CX, 880), 96, Y.GOLD), t, T(68), enter='stamp', idle='wobble', seed=15, dur=0.3, amp=0.4)
    img = Y.camera(img, t, CUTS[3], punches=[T(67), T(70)], shakes=[T(70)])
    return Y.color_flash(img, t, [T(70)], Y.RED, 0.15, 0.28), True
ev(T(64), 'riser', 0.3); ev(T(67), 'pop', 0.5); ev(T(68), 'stamp', 0.8); ev(T(70), 'glitch', 0.4)

# 5 QUADERNO: i due rami
def box(b, xy, s, col, size=58):
    d = ImageDraw.Draw(b); f = Y.F(Y.BIG, size); tw = d.textlength(s, font=f); x, y = xy
    d.rounded_rectangle((x - tw / 2 - 26, y - 48, x + tw / 2 + 26, y + 48), radius=20, fill=(255, 255, 255), outline=col, width=5)
    d.text((x, y), s, font=f, fill=col, anchor='mm')
def s5(t):
    img = Y.grid_paper()
    img = SP(img, lambda b: box(b, (CX, 300), 'INFLAZIONE SOPRA LE ATTESE', Y.RED, 60) or b, t, T(71), enter='drop', idle='float', seed=16)
    d = ImageDraw.Draw(img)
    if t > T(75): Y.arrow(d, CX, 360, CX, 440, Y.ease((t - T(75)) / 0.3), INK, 6, 1)
    if t > T(77): img = SP(img, lambda b: box(b, (CX, 500), 'IL DOLLARO SI RAFFORZA', INK, 58) or b, t, T(77), enter='pop', idle='float', seed=17)
    d = ImageDraw.Draw(img)
    if t > T(81): Y.arrow(d, CX, 560, CX, 640, Y.ease((t - T(81)) / 0.3), INK, 6, 2)
    if t > T(82): img = SP(img, lambda b: box(b, (CX, 700), "L'ORO VA SOTTO PRESSIONE", Y.RED, 58) or b, t, T(82), enter='pop', idle='float', seed=18)
    d = ImageDraw.Draw(img)
    if t > T(86): Y.stroke(d, [(170, 820), (860, 820)], Y.ease((t - T(86)) / 0.4), (160, 152, 138), 3, seed=4)
    if t > T(86): img = SP(img, lambda b: box(b, (CX, 920), 'SOTTO LE ATTESE', Y.GREEN_K, 60) or b, t, T(86), enter='drop', idle='float', seed=19)
    d = ImageDraw.Draw(img)
    if t > T(89): Y.arrow(d, CX, 980, CX, 1060, Y.ease((t - T(89)) / 0.3), INK, 6, 3)
    if t > T(89): img = SP(img, lambda b: box(b, (CX, 1120), "L'ORO PUÒ RIMBALZARE", Y.GREEN_K, 58) or b, t, T(89), enter='pop', idle='float', seed=20)
    if t > T(92): img = SP(img, lambda b: Y.stamp(b, 'DI SOLITO, NON SEMPRE', (CX, 1320), 84, Y.GOLDK, -5), t, T(92), enter='stamp', idle='wobble', seed=21, dur=0.3, amp=0.4)
    img = Y.camera(img, t, CUTS[4], punches=[T(72), T(78), T(82), T(86), T(90), T(93)], shakes=[T(84), T(93)], push=0.03)
    img = Y.color_flash(img, t, [T(84)], Y.RED, 0.1, 0.2)
    return Y.color_flash(img, t, [T(90)], Y.GREEN, 0.1, 0.2), False
ev(T(71), 'swipe', 0.6); ev(T(72), 'alert', 0.4); ev(T(75), 'whoosh', 0.3); ev(T(77), 'pop', 0.6); ev(T(81), 'whoosh', 0.3); ev(T(82), 'pop', 0.6); ev(T(84), 'boom', 0.35)
ev(T(86), 'swipe', 0.6); ev(T(89), 'pop', 0.6); ev(T(90), 'coin', 0.5); ev(T(92), 'stamp', 0.8)

# 6 LOOP verde Natale
def s6(t):
    img = Y.sunburst_bg(t, (24, 70, 40), (8, 24, 14)); img = Y.dust(img, t, 60, 7, Y.WHITE, 70)
    img = SP(img, lambda b: title(b, [('e', 'serif', 80, Y.WHITE), ('OCCHIO', 'big', 140, Y.GOLD)], 680), t, T(96), enter='drop', idle='float', seed=22)
    if t > T(98): img = SP(img, lambda b: title(b, [('è la settimana di', 'serif', 66, Y.WHITE)], 860), t, T(98), enter='rise', idle='float', seed=23)
    if t > T(102): img = Y.letter_rise(img, 'NATALE', (CX, 1010), 170, Y.RED, t, T(102))
    img = Y.camera(img, t, CUTS[5], punches=[T(97), T(102)], shakes=[T(102)])
    return Y.color_flash(img, t, [T(102)], Y.GOLD, 0.14, 0.26), True
ev(T(96), 'riser', 0.35); ev(T(97), 'pop', 0.6); ev(T(98), 'swoosh_up', 0.4); ev(T(102), 'boom', 0.45); ev(T(102) + 0.05, 'trin', 0.6)

# 7 TERMINALE: i livelli
P7 = [(3712, 3720, 3700, 3704), (3704, 3716, 3694, 3710), (3710, 3713, 3678, 3684), (3684, 3690, 3655, 3662), (3662, 3672, 3640, 3646),
      (3646, 3660, 3618, 3624), (3624, 3638, 3596, 3604), (3604, 3618, 3590, 3600)]
def s7(t):
    img = Y.term_bg(); img = Y.dust(img, t, 20, 17, Y.ICE, 25)
    img = SP(img, lambda b: title(b, [('pochi', 'serif', 64, Y.WHITE), ('ORDINI', 'big', 96, Y.WHITE)], 280), t, T(103), enter='drop', idle='float', seed=24)
    if t > T(107): img = SP(img, lambda b: big(b, 'MOVIMENTI ESAGERATI', (CX, 390), 76, Y.GOLD), t, T(107), enter='stamp', idle='breathe', seed=25, dur=0.3)
    bx = (170, 520, 880, 1140); n = len(P7); step = 520 / n
    d = ImageDraw.Draw(img); d.rounded_rectangle((bx[0] - 20, bx[1] - 40, bx[2] + 20, bx[3] + 40), radius=22, fill=(20, 19, 24), outline=(50, 46, 40), width=2)
    d.text((bx[0], bx[1] - 12), 'XAUUSD · H1', font=Y.F(Y.COND, 34), fill=Y.MUTE, anchor='lm')
    py = Y.candles_chart(img, cs_from(P7), (bx[0], bx[1] + 20, bx[0] + step * n, bx[3]), 3560, 3730, Y.ease((t - T(103)) / 1.2), panel=False)
    d = ImageDraw.Draw(img)
    for p, lab, col, t0 in ((3575, 'SOTTO 3.575', Y.RED, T(111)), (3650, 'SOPRA 3.650', Y.GREEN, T(114))):
        if t < t0: continue
        y = py(p); a = Y.ease((t - t0) / 0.4)
        for xx in range(bx[0], int(bx[0] + (bx[2] - bx[0]) * a), 26): d.line([(xx, y), (xx + 14, y)], fill=col, width=4)
        tw = d.textlength(lab, font=Y.F(Y.COND, 38)); d.rounded_rectangle((bx[2] - tw - 30, y - 26, bx[2], y + 26), radius=10, fill=col)
        d.text((bx[2] - 15, y), lab, font=Y.F(Y.COND, 38), fill=Y.DARK, anchor='rm')
    if t > T(118): Y.tag_pointer(ImageDraw.Draw(img), 'LIVELLO ROTTO', (bx[0] + 12 + 4 * step, py(3650)), (600, py(3722)), Y.ease((t - T(118)) / 0.4), Y.GOLD)
    if t > T(123):
        def rule(b):
            d = ImageDraw.Draw(b); d.rounded_rectangle((150, 1210, 880, 1300), radius=24, fill=(12, 45, 28), outline=Y.GREEN, width=4)
            d.text((CX, 1255), 'ASPETTO LA CHIUSURA H1', font=Y.F(Y.BIG, 58), fill=Y.GREEN, anchor='mm')
        img = SP(img, rule, t, T(123), enter='rise', idle='float', seed=26)
    if t > T(129):
        img = SP(img, lambda b: big(b, 'NON LA PRIMA SPINTA', (CX, 1380), 62, Y.RED), t, T(129), enter='pop', idle='float', seed=27)
        Y.stroke(ImageDraw.Draw(img), [(560, 1392), (765, 1372)], Y.ease((t - T(131)) / 0.3), Y.RED, 7, seed=12)
    ImageDraw.Draw(img).text((CX, 1160), 'esempio didattico', font=Y.F(Y.SANS, 28), fill=(150, 150, 150), anchor='mm')
    img = Y.camera(img, t, CUTS[6], punches=[T(105), T(108), T(113), T(116), T(119), T(125), T(132)], shakes=[T(110)], push=0.03)
    img = Y.color_flash(img, t, [T(110)], Y.GOLD, 0.1, 0.2)
    return Y.color_flash(img, t, [T(132)], Y.RED, 0.1, 0.2), True
ev(T(103), 'swipe', 0.6); [ev(T(103) + k * 0.15, 'tick', 0.25) for k in range(8)]; ev(T(107), 'stamp', 0.6); ev(T(110), 'boom', 0.35); ev(T(111), 'pop_hi', 0.5); ev(T(114), 'pop_hi', 0.5)
ev(T(118), 'ding', 0.5); ev(T(123), 'swoosh_up', 0.5); ev(T(129), 'alert', 0.4); ev(T(131), 'glitch', 0.3)

# 8 CTA NOTTE
CTA_T = [T(138), T(139), T(143), T(150)]
def s8(t):
    img = Y.night_bg(t); img = Y.dust(img, t, 50, 17, Y.GOLD, 55)
    img = SP(img, lambda b: title(b, [('se ti è stata', 'serif', 80, Y.WHITE), ('UTILE', 'big', 110, Y.GOLD)], 260), t, T(133), enter='drop', idle='float', seed=28)
    img = Y.cta_four(img, t, CTA_T, 'SOPRA/SOTTO', y0=560)
    return Y.camera(img, t, CUTS[7], punches=CTA_T, push=0.03), True
ev(T(133), 'pop'); ev(T(137), 'pop_hi', 0.5); ev(CTA_T[0], 'pop'); ev(CTA_T[1], 'pop_hi'); ev(CTA_T[1] + 0.05, 'bubble', 0.6); ev(CTA_T[2], 'bubble'); ev(T(146), 'pop', 0.6); ev(CTA_T[3], 'swoosh_up'); ev(CTA_T[3] + 0.1, 'coin')

# 9 INVITO IN PRIVATO
def bubble_icon(d, cx, cy, s, col):
    d.rounded_rectangle((cx - s, cy - s * 0.7, cx + s, cy + s * 0.55), radius=int(s * 0.35), outline=col, width=10)
    d.polygon([(cx - s * 0.45, cy + s * 0.5), (cx - s * 0.75, cy + s * 0.95), (cx - s * 0.1, cy + s * 0.5)], fill=col)
    for k in (-1, 0, 1): d.ellipse((cx + k * s * 0.45 - 12, cy - 12 - s * 0.08, cx + k * s * 0.45 + 12, cy + 12 - s * 0.08), fill=col)
def link_icon(d, cx, cy, s, col):
    for dx in (-0.35, 0.35): d.rounded_rectangle((cx + dx * s - s * 0.45, cy - s * 0.22, cx + dx * s + s * 0.45, cy + s * 0.22), radius=int(s * 0.22), outline=col, width=10)
def s9(t):
    img = Y.night_bg(t); img = Y.light_beams(img, t); img = Y.dust(img, t, 40, 23, Y.GOLD, 45)
    img = SP(img, lambda b: title(b, [('se vuoi più', 'serif', 76, Y.WHITE), ('INFORMAZIONI', 'big', 104, Y.GOLD)], 330), t, T(155), enter='drop', idle='float', seed=34)
    if t > T(159):
        img = SP(img, lambda b: bubble_icon(ImageDraw.Draw(b), CX, 620, 130, Y.WHITE) or b, t, T(159), enter='pop', idle='float', seed=35)
        img = SP(img, lambda b: big(b, 'SCRIVIMI IN PRIVATO', (CX, 860), 92, Y.WHITE), t, T(159) + 0.1, enter='stamp', idle='breathe', seed=36, dur=0.3)
    if not TIKTOK and t > T(162):
        img = SP(img, lambda b: title(b, [('o', 'serif', 70, Y.WHITE)], 1010), t, T(162), enter='pop', idle='float', seed=37)
        img = SP(img, lambda b: link_icon(ImageDraw.Draw(b), CX, 1160, 120, Y.GOLD) or b, t, T(165), enter='pop', idle='float', seed=38)
        img = SP(img, lambda b: big(b, 'CLICCA IL LINK IN BIO', (CX, 1330), 88, Y.GOLD), t, T(163), enter='stamp', idle='breathe', seed=39, dur=0.3)
    img = Y.camera(img, t, CUTS[8], punches=[T(158), T(159), T(165)], push=0.03)
    return Y.color_flash(img, t, [T(159)], Y.GOLD, 0.1, 0.2), True
ev(T(155), 'pop'); ev(T(158), 'pop_hi', 0.5); ev(T(159), 'bubble'); ev(T(159) + 0.1, 'stamp', 0.6)
if not TIKTOK: ev(T(162), 'pop', 0.5); ev(T(165), 'click', 0.7); ev(T(163), 'stamp', 0.6)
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
NAME = 'yardfx_news_pce_pil_23dic'
if __name__ == '__main__':
    m = sys.argv[1]; tag = 'tt' if TIKTOK else 'ig'
    if m == 'preview':
        Y.contact_sheet(frame, [float(x) for x in sys.argv[2:]], os.path.join(D, 'preview.png'), w=int(os.environ.get('PW','180')))
    elif m == 'main':
        enc(os.path.join(D, 'main.mp4'), 0, int(CUTS[8] * Y.FPS))
    elif m == 'tail':
        enc(os.path.join(D, f'tail_{tag}.mp4'), int(CUTS[8] * Y.FPS), int(DUR * Y.FPS))
    elif m == 'mix':
        S.music(os.path.join(D, f'base_{tag}.wav'), DUR, mood='tensione', seed=23)
        v = os.path.join(D, 'voce.mp3')
        if TIKTOK:
            v = os.path.join(D, 'voce_tt.wav'); Y.cut_voice(os.path.join(D, 'voce.mp3'), WORDS, LAST_TT, v)
        a = S.mix(os.path.join(D, f'audio_{tag}.m4a'), DUR, voce=v, musica=os.path.join(D, f'base_{tag}.wav'), eventi=EV, music_db=-20)
        lst = os.path.join(D, f'list_{tag}.txt'); open(lst, 'w').write(f"file 'main.mp4'\nfile 'tail_{tag}.mp4'\n")
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-i', a, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'copy', '-shortest', '-movflags', '+faststart',
                        os.path.join(D, f'{NAME}_{"tiktok" if TIKTOK else "instagram"}.mp4')], check=True)
        print('ok', DUR, len(EV))
