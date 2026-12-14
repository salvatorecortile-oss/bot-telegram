"""Strategia base #10: lo stop con l'ATR (mar 15/12/2026, giorno del PPI alle 14:30). Struttura in 8 pezzi + invito in privato.
Esempio didattico: ATR M15 a 14 periodi = 6 dollari; stop = 1,5 x ATR = 9 dollari oltre l'ultimo minimo (3.700 -> 3.691) o l'ultimo massimo (3.750 -> 3.759);
obiettivo 2 volte il rischio. Prima copertina con la cornice oro (Y.cover_frame, regola del 13/12).
1 HOOK   TERMINALE  T0   IL TUO STOP È TROPPO STRETTO · OGGI 14:30 PPI · candela con l'ombra lunga che buca lo stop stretto · SALTA
2 INTRO  POSTER     T26  strategia BASE #10 + 10 candeline · COME CALCOLO IO LO STOP · con l'ATR · PER COMPRARE / PER VENDERE
3 CORPO  QUADERNO   T44  candele disegnate a mano con le misure · ATR = quanto si muove IN MEDIA una candela · M15 · 14 PERIODI · 6 -> 6 DOLLARI
4 LOOP   NERO-ROSSO T71  il NUMERO da solo NON BASTA · conta DOVE LO METTI
5 CORPO  TERMINALE  T82  PER COMPRARE (verde): ULTIMO MINIMO 3.700 · 1,5 x ATR = 9 DOLLARI · STOP 3.691 · OBIETTIVO 2 VOLTE IL RISCHIO
6 CORPO  PROGETTO   T108 PER VENDERE (rosso) a gesso: ULTIMO MASSIMO 3.750 · STOP 3.759 · OBIETTIVO 2 VOLTE IL RISCHIO verso il BASSO
7 LOOP   RAGGI ROSSI T132 c'è una TRAPPOLA · QUASI TUTTI
8 CORPO  QUADERNO   T142 STOP A POCHI DOLLARI «così perdo poco» · ombra delle news · SEI FUORI · COME EVITARLA: ✓ stop dove l'idea è sbagliata ✓ riduci i lotti, non lo stop
9 CTA    NOTTE      T180 4 paletti, commenta ATR
10 INVITO NOTTE     T200 scrivimi in privato (TikTok) / + link in bio (Instagram) · outro
Base: S.music_keys (mai usata nelle ultime settimane). Transizioni: zoom, wipe, tear, whip, blur, whip_v, zoom, wipe, blur."""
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
KEYS = {2, 5, 8, 11, 14, 18, 25, 29, 33, 38, 40, 43, 44, 51, 55, 57, 61, 69, 75, 77, 81, 85, 88, 92, 95, 100, 102, 105, 107, 111, 114, 118, 120, 123, 126, 131,
        136, 141, 145, 150, 153, 155, 158, 165, 167, 174, 176, 179}
CUTS = [0, T(26), T(44), T(71), T(82), T(108), T(132), T(142), T(180), T(200), VEND + 0.3]
OUT_LEN = 3.8 if TIKTOK else 2.6; DUR = CUTS[-1] + OUT_LEN
TRANS = ['zoom', 'wipe', 'tear', 'whip', 'blur', 'whip_v', 'zoom', 'wipe', 'blur']
TD = 0.4
EV = []
def ev(t, n, g=1.0): EV.append((round(t, 3), n, g))
SP = Y.sprite; CX = Y.SAFE_CX; INK = Y.INK
def big(b, s, xy, size, col, font=Y.BIG): ImageDraw.Draw(b).text(xy, s, font=Y.F(font, size), fill=col, anchor='mm')
def title(b, parts, y, cx=CX): Y.mixed_title(ImageDraw.Draw(b), parts, y, cx=cx)
def didattico(d, dark=True): d.text((CX, 1500), 'esempio didattico', font=Y.F(Y.SANS, 30), fill=(150, 150, 150) if dark else (120, 112, 100), anchor='mm')
def cs_from(path): return [{'o': o, 'h': h, 'l': l, 'c': c, 'g': c >= o} for o, h, l, c in path]

for _i, _s in [(88, '3.700.'), (102, '3.691.'), (114, '3.750.'), (123, '3.759.')]: WORDS[_i][0] = _s

# 1 HOOK TERMINALE: lo stop stretto che salta
P1 = [(3722, 3726, 3719, 3724), (3724, 3729, 3722, 3727), (3727, 3729, 3723, 3725), (3725, 3730, 3724, 3729), (3729, 3732, 3726, 3728), (3728, 3731, 3725, 3730)]
SPIKE = (3730, 3733, 3711, 3727)
def s1(t):
    img = Y.term_bg(); img = Y.light_sweep(img, t + 0.5, 3.2, 200, 30); img = Y.dust(img, t, 20, 3, Y.ICE, 25)
    cs = cs_from(P1 + ([SPIKE] if t > T(16) else []))
    lv = [(3721, 'STOP', Y.RED)]
    Y.candles_chart(img, cs, (170, 700, 880, 1230), 3705, 3740, 1.0, levels=lv)
    img = SP(img, lambda b: title(b, [('il tuo', 'serif', 72, Y.WHITE), ('STOP', 'big', 130, Y.GOLD)], 260), t, -0.4, enter='drop', idle='float', seed=1)
    img = SP(img, lambda b: big(b, 'È TROPPO STRETTO', (CX, 410), 104, Y.RED), t, -0.3, enter='stamp', idle='breathe', seed=2, dur=0.3)
    if t > T(6):
        def pp(b):
            d = ImageDraw.Draw(b); d.rounded_rectangle((210, 495, 810, 600), radius=50, fill=(40, 30, 14), outline=Y.GOLD, width=4)
            d.text((300, 548), 'OGGI', font=Y.F(Y.COND, 54), fill=Y.ICE, anchor='mm')
            if t > T(8): d.text((470, 548), '14:30', font=Y.F(Y.BIG, 72), fill=Y.WHITE, anchor='mm')
            if t > T(11): d.text((690, 548), 'PPI', font=Y.F(Y.BIG, 72), fill=Y.GOLD, anchor='mm')
        img = SP(img, pp, t, T(6), enter='pop', idle='float', seed=3)
    if t > T(14): img = SP(img, lambda b: Y.pill(ImageDraw.Draw(b), 'NEWS', (760, 1300), Y.GOLD, 40) or b, t, T(14), enter='pop', idle='float', seed=4)
    if t > T(25): img = SP(img, lambda b: Y.stamp(b, 'SALTA', (CX, 1340), 120, Y.RED, -6), t, T(25), enter='stamp', idle='wobble', seed=5, dur=0.3, amp=0.4)
    img = Y.camera(img, t, 0, punches=[T(5), T(8), T(11), T(16), T(25)], shakes=[T(16), T(25)])
    img = Y.color_flash(img, t, [T(11)], Y.GOLD, 0.1, 0.2)
    return Y.color_flash(img, t, [T(25)], Y.RED, 0.14, 0.25), True
ev(0, 'boom', 0.6); ev(0.05, 'stamp', 0.5); ev(T(6), 'pop'); ev(T(8), 'tick', 0.6); ev(T(11), 'ding', 0.6); ev(T(14), 'pop_hi', 0.5); ev(T(16), 'whoosh', 0.6); ev(T(16) + 0.1, 'glitch', 0.4)
ev(T(21), 'alert', 0.5); ev(T(25), 'boom', 0.5); ev(T(25) + 0.05, 'stamp', 0.8)

# 2 POSTER: strategia base #10
def s2(t):
    img = Y.poster_bg(t); d = ImageDraw.Draw(img)
    Y.chapter_candles(d, 10, 10, False, '', Y.ease((t - T(26)) / 0.8))
    img = SP(img, lambda b: title(b, [('strategia', 'serif', 76, INK), ('BASE', 'big', 110, INK), ('#10', 'big', 110, Y.GOLDK)], 330), t, T(26), enter='drop', idle='float', seed=6)
    img = Y.word_stack(img, [('come calcolo io', 'small', T(32)), ('LO STOP', 'big', T(35))], CX, 560, t)
    if t > T(38): img = SP(img, lambda b: title(b, [('con', 'serif', 80, INK), ("l'ATR", 'big', 170, Y.GOLDK)], 960), t, T(38), enter='stamp', idle='breathe', seed=7, dur=0.3)
    if t > T(40): img = SP(img, lambda b: Y.chip(ImageDraw.Draw(b), 'PER COMPRARE', (150, 1200), True) or b, t, T(40), enter='left', idle='float', seed=8)
    if t > T(43): img = SP(img, lambda b: Y.chip(ImageDraw.Draw(b), 'PER VENDERE', (520, 1200), False) or b, t, T(43), enter='right', idle='float', seed=9)
    img = Y.camera(img, t, CUTS[1], punches=[T(29), T(35), T(38), T(43)], shakes=[T(38)])
    return Y.color_flash(img, t, [T(38)], Y.GOLD, 0.12, 0.22), False
ev(T(26), 'pop', 0.6); [ev(T(26) + k * 0.07, 'tick', 0.25) for k in range(10)]; ev(T(29), 'stamp', 0.6); ev(T(32), 'swoosh_up', 0.4); ev(T(35), 'pop_hi'); ev(T(38), 'boom', 0.4); ev(T(38) + 0.05, 'stamp', 0.7)
ev(T(40), 'pop', 0.6); ev(T(43), 'pop', 0.6)

# 3 QUADERNO: cos'è l'ATR
HC = [(250, 820, 980, True), (370, 760, 1000, False), (490, 850, 950, True), (610, 700, 1010, False), (730, 810, 990, True)]
def s3(t):
    img = Y.grid_paper(); d = ImageDraw.Draw(img)
    img = SP(img, lambda b: big(b, "L'ATR", (CX, 300), 170, Y.GOLDK), t, T(44), enter='stamp', idle='breathe', seed=10, dur=0.3)
    if t > T(47): img = SP(img, lambda b: title(b, [('quanto si muove', 'serif', 58, INK), ('IN MEDIA', 'big', 84, INK)], 450), t, T(47), enter='rise', idle='float', seed=11)
    d = ImageDraw.Draw(img)
    for k, (x, top, bot, g) in enumerate(HC):
        t0 = T(49) + k * 0.25
        if t < t0: continue
        p = Y.ease((t - t0) / 0.4); col = Y.GREEN_K if g else Y.RED
        Y.stroke(d, [(x, top), (x, top + (bot - top) * p)], 1, INK, 4, seed=20 + k)
        d.rectangle((x - 28, top + 40, x + 28, top + 40 + (bot - top - 80) * p), outline=col, width=6)
        if t > T(51) + k * 0.15:
            Y.stroke(d, [(x + 52, top), (x + 52, bot)], Y.ease((t - T(51) - k * 0.15) / 0.3), Y.GOLDK, 4, seed=30 + k)
    if t > T(53): Y.dashed_arrow(d, 210, 900, 830, 900, Y.ease((t - T(53)) / 0.5), Y.GOLDK, 5)
    if t > T(53): img = SP(img, lambda b: big(b, 'UNA CANDELA', (CX, 600), 74, INK), t, T(53), enter='pop', idle='float', seed=12)
    if t > T(55): img = SP(img, lambda b: Y.key_box(ImageDraw.Draw(b), 'M15', (200, 1130), 80, Y.ease((t - T(55)) / 0.3)) or b, t, T(55), enter='pop', idle='float', seed=13)
    if t > T(57): img = SP(img, lambda b: title(b, [('14', 'big', 96, Y.GOLDK), ('PERIODI', 'big', 70, INK)], 1120, cx=640), t, T(57), enter='left', idle='float', seed=14)
    if t > T(61): img = Y.number_roll(img, '6', (300, 1340), 190, Y.GOLDK, t, T(61))
    d = ImageDraw.Draw(img)
    if t > T(69): Y.hand(d, '= 6 dollari', (620, 1345), 84, INK, Y.ease((t - T(69)) / 0.6))
    if t > T(70): Y.underline(d, 450, 800, 1410, Y.ease((t - T(70)) / 0.4), Y.GOLDK)
    img = Y.camera(img, t, CUTS[2], punches=[T(44), T(51), T(55), T(61), T(69)], shakes=[T(61)], push=0.03)
    return Y.color_flash(img, t, [T(61)], Y.GOLD, 0.12, 0.22), False
ev(T(44), 'stamp', 0.7); ev(T(47), 'swoosh_up', 0.4); [ev(T(49) + k * 0.25, 'click', 0.4) for k in range(5)]; [ev(T(51) + k * 0.15, 'tick', 0.3) for k in range(5)]
ev(T(53), 'whoosh', 0.5); ev(T(55), 'pop_hi'); ev(T(57), 'swipe', 0.5); ev(T(61), 'boom', 0.4); [ev(T(61) + k * 0.06, 'tick', 0.25) for k in range(8)]; ev(T(69), 'click', 0.5); ev(T(70), 'coin', 0.6)

# 4 LOOP nero-rosso
def s4(t):
    img = Y.red_silhouette_bg(t)
    img = SP(img, lambda b: title(b, [('ma il', 'serif', 80, Y.WHITE), ('NUMERO', 'big', 130, Y.WHITE)], 520), t, T(71), enter='drop', idle='float', seed=15)
    if t > T(74): img = SP(img, lambda b: big(b, 'DA SOLO', (CX, 700), 130, Y.WHITE), t, T(74), enter='pop', idle='float', seed=16)
    if t > T(76): img = SP(img, lambda b: big(b, 'NON BASTA', (CX, 880), 150, Y.RED), t, T(76), enter='stamp', idle='wobble', seed=17, dur=0.3, amp=0.4)
    if t > T(78): img = SP(img, lambda b: title(b, [('conta', 'serif', 76, Y.WHITE), ('DOVE LO METTI', 'big', 100, Y.GOLD)], 1110), t, T(78), enter='rise', idle='float', seed=18)
    img = Y.camera(img, t, CUTS[3], punches=[T(73), T(77), T(81)], shakes=[T(77)])
    return Y.color_flash(img, t, [T(77)], Y.RED, 0.15, 0.28), True
ev(T(71), 'riser', 0.3); ev(T(74), 'pop'); ev(T(76), 'stamp'); ev(T(77), 'glitch', 0.5); ev(T(78), 'swoosh_up', 0.5); ev(T(81), 'ding', 0.5)

# 5 TERMINALE: per comprare
P5 = [(3712, 3716, 3706, 3708), (3708, 3711, 3702, 3704), (3704, 3707, 3700, 3705), (3705, 3712, 3703, 3711), (3711, 3716, 3709, 3714), (3714, 3719, 3711, 3717)]
def block(d, s, col, y=300):
    d.rounded_rectangle((150, y - 60, 880, y + 60), radius=26, fill=tuple(int(v * 0.25) for v in col), outline=col, width=5)
    d.text((CX, y), s, font=Y.F(Y.BIG, 86), fill=col, anchor='mm')
def s5(t):
    img = Y.term_bg(); img = Y.dust(img, t, 20, 13, Y.ICE, 25)
    img = SP(img, lambda b: block(ImageDraw.Draw(b), 'PER COMPRARE', Y.GREEN) or b, t, T(82), enter='drop', idle='float', seed=19)
    lv = []
    if t > T(97): lv.append((3691, 'STOP 3.691', Y.RED))
    if t > T(103): lv.append((3743, 'OBIETTIVO', Y.GREEN))
    py = Y.candles_chart(img, cs_from(P5), (170, 520, 880, 1180), 3685, 3748, Y.ease((t - T(82)) / 0.8), levels=lv)
    d = ImageDraw.Draw(img); x_min = 170 + 12 + 2 * (710 / 6)
    if t > T(84): Y.tag_pointer(d, 'ULTIMO MINIMO 3.700', (x_min, py(3700)), (560, py(3700) + 70), Y.ease((t - T(84)) / 0.4))
    if t > T(89):
        a = Y.ease((t - T(89)) / 0.5); xb = 780
        d.line([(xb, py(3700)), (xb, py(3700) + (py(3691) - py(3700)) * a)], fill=Y.GOLD, width=6)
        for yy in (py(3700), py(3700) + (py(3691) - py(3700)) * a): d.line([(xb - 18, yy), (xb + 18, yy)], fill=Y.GOLD, width=6)
    if t > T(89): img = SP(img, lambda b: title(b, [('1,5 ×', 'big', 70, Y.WHITE), ('ATR', 'big', 70, Y.GOLD), ('=', 'big', 70, Y.WHITE), ('9 DOLLARI', 'big', 70, Y.GOLD)], 1290), t, T(89), enter='rise', idle='float', seed=20)
    if t > T(104): img = SP(img, lambda b: big(b, '2 VOLTE IL RISCHIO', (CX, 1410), 74, Y.GREEN), t, T(104), enter='stamp', idle='breathe', seed=21, dur=0.3)
    didattico(ImageDraw.Draw(img))
    img = Y.camera(img, t, CUTS[4], punches=[T(84), T(95), T(98), T(102), T(105)], shakes=[T(102)], push=0.03)
    img = Y.color_flash(img, t, [T(102)], Y.RED, 0.1, 0.2)
    return Y.color_flash(img, t, [T(105)], Y.GREEN, 0.1, 0.2), True
ev(T(82), 'swipe', 0.6); [ev(T(82) + k * 0.13, 'tick', 0.25) for k in range(6)]; ev(T(84), 'click', 0.6); ev(T(88), 'ding', 0.5); ev(T(89), 'swoosh_up', 0.5); ev(T(95), 'pop_hi', 0.6)
ev(T(97), 'stamp', 0.6); ev(T(102), 'alert', 0.5); ev(T(103), 'pop', 0.6); ev(T(104), 'stamp', 0.6); ev(T(105), 'coin', 0.5)

# 6 PROGETTO: per vendere, a gesso
def s6(t):
    img = Y.blueprint_bg(t); img = Y.dust(img, t, 25, 21, Y.WHITE, 30)
    img = SP(img, lambda b: block(ImageDraw.Draw(b), 'PER VENDERE', Y.RED) or b, t, T(108), enter='drop', idle='float', seed=22)
    d = ImageDraw.Draw(img); W_ = Y.WHITE
    yP, yS, yT = 640, 540, 1060
    pts = [(170, 1000), (300, 820), (380, 880), (480, yP), (580, 800), (660, 760), (760, 900)]
    k = len(pts) * Y.ease((t - T(108)) / 1.0)
    if k >= 2: Y.stroke(d, pts[:max(2, int(k))], 1, W_, 7, seed=4)
    if t > T(110):
        Y.circle(d, 480, yP, 46, 36, Y.ease((t - T(110)) / 0.5), Y.GOLD, 6, 7)
        img = SP(img, lambda b: (big(b, 'ULTIMO MASSIMO', (720, 610), 44, Y.GOLD, Y.COND), big(b, '3.750', (720, 665), 62, Y.GOLD))[0], t, T(110), enter='pop', idle='float', seed=23)
    d = ImageDraw.Draw(img)
    if t > T(116):
        Y.stroke(d, [(170, yS), (170 + 690 * Y.ease((t - T(116)) / 0.4), yS)], 1, Y.RED, 7, seed=8)
        if t > T(117): img = SP(img, lambda b: big(b, 'STOP 3.759', (560, yS - 50), 64, Y.RED), t, T(117), enter='stamp', idle='breathe', seed=24, dur=0.3)
    d = ImageDraw.Draw(img)
    if t > T(118): Y.arrow(d, 400, yP - 10, 400, yS + 12, Y.ease((t - T(118)) / 0.3), Y.WHITE, 6, 9)
    if t > T(120): img = SP(img, lambda b: big(b, '+ 9 DOLLARI', (270, (yP + yS) / 2), 46, Y.WHITE, Y.COND), t, T(120), enter='pop', idle='float', seed=25)
    d = ImageDraw.Draw(img)
    if t > T(124):
        Y.stroke(d, [(170, yT), (170 + 690 * Y.ease((t - T(124)) / 0.4), yT)], 1, Y.GREEN, 7, seed=10)
        img = SP(img, lambda b: big(b, 'OBIETTIVO', (690, yT + 50), 60, Y.GREEN), t, T(124), enter='pop', idle='float', seed=26)
    d = ImageDraw.Draw(img)
    if t > T(129): Y.arrow(d, 820, 920, 820, yT - 15, Y.ease((t - T(129)) / 0.4), Y.GREEN, 8, 12)
    if t > T(125): img = SP(img, lambda b: big(b, '2 VOLTE IL RISCHIO', (CX, 1220), 74, Y.WHITE), t, T(125), enter='stamp', idle='breathe', seed=27, dur=0.3)
    if t > T(129): img = SP(img, lambda b: title(b, [('verso il', 'serif', 56, Y.WHITE), ('BASSO', 'big', 84, Y.GREEN)], 1350), t, T(129), enter='rise', idle='float', seed=28)
    didattico(ImageDraw.Draw(img))
    img = Y.camera(img, t, CUTS[5], punches=[T(110), T(114), T(117), T(123), T(126), T(131)], shakes=[T(123)], push=0.03)
    img = Y.color_flash(img, t, [T(123)], Y.RED, 0.1, 0.2)
    return Y.color_flash(img, t, [T(131)], Y.GREEN, 0.1, 0.2), True
ev(T(108), 'swipe', 0.6); [ev(T(108) + k * 0.15, 'click', 0.25) for k in range(6)]; ev(T(110), 'pop', 0.6); ev(T(114), 'ding', 0.5); ev(T(116), 'whoosh', 0.4); ev(T(117), 'stamp', 0.6)
ev(T(118), 'swoosh_up', 0.4); ev(T(120), 'pop_hi', 0.5); ev(T(123), 'alert', 0.5); ev(T(124), 'pop', 0.6); ev(T(125), 'stamp', 0.6); ev(T(129), 'whoosh', 0.5); ev(T(131), 'coin', 0.5)

# 7 LOOP raggi rossi
def s7(t):
    img = Y.sunburst_bg(t, (110, 22, 18), (36, 8, 8)); img = Y.dust(img, t, 40, 5, Y.GOLD, 40)
    img = SP(img, lambda b: title(b, [("e qui c'è la", 'serif', 80, Y.WHITE)], 620), t, T(132), enter='drop', idle='float', seed=29)
    if t > T(136): img = Y.letter_rise(img, 'TRAPPOLA', (CX, 820), 170, Y.GOLD, t, T(136))
    if t > T(139): img = SP(img, lambda b: title(b, [('in cui cadono', 'serif', 66, Y.WHITE), ('QUASI TUTTI', 'big', 110, Y.WHITE)], 1050), t, T(139), enter='stamp', idle='wobble', seed=30, dur=0.3, amp=0.4)
    img = Y.camera(img, t, CUTS[6], punches=[T(136), T(140)], shakes=[T(140)])
    return Y.color_flash(img, t, [T(136)], Y.RED, 0.15, 0.3), True
ev(T(132), 'riser', 0.35); ev(T(136), 'boom', 0.5); ev(T(139), 'stamp', 0.6); ev(T(140), 'glitch', 0.4)

# 8 QUADERNO: la trappola e come evitarla
def s8(t):
    img = Y.grid_paper(); d = ImageDraw.Draw(img)
    if t < T(159):
        img = SP(img, lambda b: title(b, [('lo stop a', 'serif', 64, INK), ('POCHI DOLLARI', 'big', 96, Y.RED)], 300), t, T(142), enter='drop', idle='float', seed=31)
        d = ImageDraw.Draw(img)
        if t > T(147): Y.hand(d, '«così perdo poco»', (CX, 430), 66, INK, Y.ease((t - T(147)) / 0.7))
        yS = 980
        pts = [(170, 820), (280, 760), (380, 800), (480, 720), (580, 760), (680, 700)]
        Y.stroke(d, pts, Y.ease((t - T(142)) / 0.8), INK, 7, seed=3)
        if t > T(143): Y.stroke(d, [(170, 860), (170 + 690 * Y.ease((t - T(143)) / 0.4), 860)], 1, Y.RED, 6, seed=5); d.text((860, 830), 'STOP', font=Y.F(Y.COND, 40), fill=Y.RED, anchor='rm')
        if t > T(151):
            p = Y.ease((t - T(152)) / 0.4); x = 760
            d.line([(x, 700), (x, 700 + (yS - 700) * p)], fill=Y.RED, width=6); d.rectangle((x - 26, 690, x + 26, 730), fill=Y.RED)
            img = SP(img, lambda b: Y.pill(ImageDraw.Draw(b), 'NEWS', (x, 620), Y.GOLDK, 40) or b, t, T(153), enter='pop', idle='float', seed=32)
            if t > T(155): Y.tag_pointer(ImageDraw.Draw(img), "UN'OMBRA", (x, yS - 10), (430, 1080), Y.ease((t - T(155)) / 0.4), Y.GOLD)
        if t > T(157): img = SP(img, lambda b: Y.stamp(b, 'SEI FUORI', (CX, 1300), 130, Y.RED, -5), t, T(157), enter='stamp', idle='wobble', seed=33, dur=0.3, amp=0.4)
        img = Y.camera(img, t, CUTS[7], punches=[T(145), T(149), T(155), T(158)], shakes=[T(158)], push=0.03)
        return Y.color_flash(img, t, [T(158)], Y.RED, 0.14, 0.25), False
    img = SP(img, lambda b: title(b, [('come', 'serif', 76, INK), ('EVITARLA', 'big', 120, Y.GREEN_K)], 330), t, T(159), enter='drop', idle='float', seed=34)
    rows = [(T(161), 'LO STOP VA DOVE', "l'idea è sbagliata", T(165)), (T(168), 'SE IL RISCHIO È TROPPO', 'riduci i lotti', T(174))]
    d = ImageDraw.Draw(img)
    for k, (t0, s, sub, ts) in enumerate(rows):
        if t < t0: continue
        y = 600 + k * 330
        img = SP(img, lambda b, y=y, s=s: (ImageDraw.Draw(b).text((230, y), s, font=Y.F(Y.BIG, 70), fill=INK, anchor='lm')) or b, t, t0, enter='left', idle='float', seed=40 + k)
        d = ImageDraw.Draw(img)
        Y.stroke(d, [(140, y + 5), (165, y + 32), (205, y - 30)], Y.ease((t - t0) / 0.3), Y.GREEN_K, 9, seed=50 + k)
        if t > ts: Y.hand(d, sub, (560, y + 100), 72, Y.GREEN_K, Y.ease((t - ts) / 0.6))
    if t > T(177): img = SP(img, lambda b: Y.stamp(b, 'NON LO STOP', (CX, 1300), 120, Y.RED, -4), t, T(177), enter='stamp', idle='wobble', seed=45, dur=0.3, amp=0.4)
    img = Y.camera(img, t, T(159), punches=[T(160), T(167), T(174), T(179)], shakes=[T(179)], push=0.03)
    return Y.color_flash(img, t, [T(160)], Y.GREEN, 0.12, 0.22), False
ev(T(142), 'click', 0.6); ev(T(143), 'whoosh', 0.4); ev(T(145), 'pop', 0.6); ev(T(147), 'click', 0.5); ev(T(152), 'whoosh', 0.6); ev(T(153), 'alert', 0.5); ev(T(155), 'click', 0.5); ev(T(157), 'boom', 0.4); ev(T(157) + 0.05, 'stamp', 0.8)
ev(T(159), 'swipe', 0.6); ev(T(160), 'ding', 0.6); ev(T(161), 'pop', 0.6); ev(T(165), 'click', 0.5); ev(T(168), 'pop', 0.6); ev(T(174), 'click', 0.5); ev(T(176), 'ding', 0.5); ev(T(177), 'stamp', 0.7)

# 9 CTA NOTTE
CTA_T = [T(185), T(188), T(190), T(193)]
def s9(t):
    img = Y.night_bg(t); img = Y.dust(img, t, 50, 17, Y.GOLD, 55)
    img = SP(img, lambda b: title(b, [('se ti è stata', 'serif', 80, Y.WHITE), ('UTILE', 'big', 110, Y.GOLD)], 300), t, T(180), enter='drop', idle='float', seed=46)
    img = Y.cta_four(img, t, CTA_T, 'ATR', y0=480)
    return Y.camera(img, t, CUTS[8], punches=CTA_T, push=0.03), True
ev(T(180), 'pop'); ev(T(184), 'pop_hi', 0.5); ev(CTA_T[0], 'pop'); ev(CTA_T[1], 'pop_hi'); ev(CTA_T[1] + 0.05, 'bubble', 0.6); ev(CTA_T[2], 'bubble'); ev(T(191), 'pop', 0.6); ev(CTA_T[3], 'swoosh_up'); ev(CTA_T[3] + 0.1, 'coin')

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
NAME = 'yardfx_strategia10_atr'
if __name__ == '__main__':
    m = sys.argv[1]; tag = 'tt' if TIKTOK else 'ig'
    if m == 'preview':
        Y.contact_sheet(frame, [float(x) for x in sys.argv[2:]], os.path.join(D, 'preview.png'), w=int(os.environ.get('PW', '180')))
    elif m == 'main':
        enc(os.path.join(D, 'main.mp4'), 0, int(CUTS[9] * Y.FPS))
    elif m == 'tail':
        enc(os.path.join(D, f'tail_{tag}.mp4'), int(CUTS[9] * Y.FPS), int(DUR * Y.FPS))
    elif m == 'mix':
        S.music_keys(os.path.join(D, f'base_{tag}.wav'), DUR)
        v = os.path.join(D, 'voce.mp3')
        if TIKTOK:
            v = os.path.join(D, 'voce_tt.wav'); Y.cut_voice(os.path.join(D, 'voce.mp3'), WORDS, LAST_TT, v)
        a = S.mix(os.path.join(D, f'audio_{tag}.m4a'), DUR, voce=v, musica=os.path.join(D, f'base_{tag}.wav'), eventi=EV, music_db=-17)
        lst = os.path.join(D, f'list_{tag}.txt'); open(lst, 'w').write(f"file 'main.mp4'\nfile 'tail_{tag}.mp4'\n")
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-i', a, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'copy', '-shortest', '-movflags', '+faststart',
                        os.path.join(D, f'{NAME}_{"tiktok" if TIKTOK else "instagram"}.mp4')], check=True)
        print('ok', DUR, len(EV))
