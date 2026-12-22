"""Fuffa vs realtà #3: copiare i segnali senza sapere la regola (gio 17/12/2026). Struttura in 8 pezzi + invito in privato.
ESEMPIO DIDATTICO (detto a voce e scritto a schermo): segnale SELL 3.710, SL 3.720, TP 3.690 (rischio 10, obiettivo 20 = 1:2).
Copiato 2 minuti dopo: prezzo già sceso di 3 + spread più largo di 1 -> entrata 3.706, stessi SL e TP -> rischio 14, obiettivo 16 (quasi 1:1).
10 operazioni, 4 TP e 6 SL: in tempo 4x20 - 6x10 = +20; in ritardo 4x16 - 6x14 = -20.
TIKTOK SAFE: nessuna persona, gruppo o servizio nominato, nessuna promessa di guadagno, nessuna cifra del conto, «non è una garanzia», CTA CHECKLIST.
1  HOOK   POSTER     T0   COPIARE UN SEGNALE SENZA SAPERE LA REGOLA? barrato · CONTI VERI · STESSE 10 OPERAZIONI · +20 / -20
2  INTRO  NOTTE      T29  ti mostro PERCHÉ · cosa fare INVECE
3  CORPO  TERMINALE  T36  il segnale: SELL 3.710 · STOP LOSS 3.720 · TAKE PROFIT 3.690 · RISCHI 10 · 20 · 1 : 2
4  LOOP   NERO-ROSSO T60  orologio · DUE MINUTI DOPO
5  CORPO  TERMINALE  T67  -3 DOLLARI · SPREAD +1 · ENTRI 3.706 · RISCHI 14 · 16 · 1:2 barrato -> QUASI 1:1
6  CORPO  NOTTE      T107 10 caselle (4 verdi, 6 rosse) · IN TEMPO +80 -60 = +20 · IN RITARDO +64 -84 = -20
7  LOOP   RAGGI BLU  T136 COSA SI FA?
8  CORPO  QUADERNO   T141 PRIMA DI ENTRARE ✓ LA REGOLA ✓ PERCHÉ SI VENDE ✓ DOVE VA LO STOP · NON LO INSEGUI · SALTI / SELL LIMIT · SPREAD
9  FIRMA  POSTER     T181 io ti mostro TUTTO, anche gli STOP · ESEMPIO DIDATTICO · NON UNA GARANZIA
10 CTA    NOTTE      T195 SALVALO + 4 paletti, commenta CHECKLIST
11 INVITO NOTTE      T215 scrivimi in privato (TikTok) / + link in bio (Instagram) · outro
Base: S.music_clock (il tempo che passa). Transizioni: tear, zoom, wipe, whip_v, blur, whip, zoom, tear, wipe, blur."""
import sys, os, math, json, subprocess
sys.path.insert(0, '/home/user/bot-telegram/contenuti/yardfx_video'); import yardfx as Y; import suoni as S
from PIL import Image, ImageDraw, ImageFilter
D = os.path.dirname(os.path.abspath(__file__))
WORDS = json.load(open(os.path.join(D, 'words.json')))
TIKTOK = os.environ.get('TIKTOK') == '1'
G = Y.make_groups(WORDS)
T = lambda i: WORDS[i][1]
LAST_TT = 221
TT_CUT = (WORDS[LAST_TT][2] + WORDS[LAST_TT + 1][1]) / 2
VEND = (TT_CUT - 0.3 + 0.05) if TIKTOK else WORDS[-1][2]
KEYS = {2, 6, 10, 12, 20, 25, 28, 31, 35, 38, 40, 44, 48, 50, 53, 59, 65, 73, 77, 88, 91, 97, 99, 102, 106, 110, 115, 119, 126, 128, 135, 140,
        147, 150, 155, 165, 166, 172, 176, 180}
CUTS = [0, T(29), T(36), T(60), T(67), T(107), T(136), T(141), T(181), T(195), T(215), VEND + 0.3]
OUT_LEN = 3.8 if TIKTOK else 2.6; DUR = CUTS[-1] + OUT_LEN
TRANS = ['tear', 'zoom', 'wipe', 'whip_v', 'blur', 'whip', 'zoom', 'tear', 'wipe', 'blur']
TD = 0.4
EV = []
def ev(t, n, g=1.0): EV.append((round(t, 3), n, g))
SP = Y.sprite; CX = Y.SAFE_CX; INK = Y.INK
def big(b, s, xy, size, col, font=Y.BIG): ImageDraw.Draw(b).text(xy, s, font=Y.F(font, size), fill=col, anchor='mm')
def title(b, parts, y, cx=CX): Y.mixed_title(ImageDraw.Draw(b), parts, y, cx=cx)
def cs_from(path): return [{'o': o, 'h': h, 'l': l, 'c': c, 'g': c >= o} for o, h, l, c in path]
def didattico(d, dark=True, y=1500): d.text((CX, y), 'esempio didattico', font=Y.F(Y.SANS, 30), fill=(150, 150, 150) if dark else (120, 112, 100), anchor='mm')

for _i, _s in [(40, '3.710,'), (44, '3.720,'), (48, '3.690.'), (91, '3.706.')]: WORDS[_i][0] = _s

# 1 HOOK POSTER
def card(b, x0, y0, head, sub, val, col, prog_val):
    d = ImageDraw.Draw(b); d.rounded_rectangle((x0, y0, x0 + 360, y0 + 330), radius=30, fill=(250, 246, 236), outline=col, width=6)
    d.text((x0 + 180, y0 + 55), head, font=Y.F(Y.COND, 44), fill=INK, anchor='mm')
    d.text((x0 + 180, y0 + 110), sub, font=Y.F(Y.SERIF, 38), fill=INK, anchor='mm')
    if prog_val: d.text((x0 + 180, y0 + 225), val, font=Y.F(Y.BIG, 150), fill=col, anchor='mm')
def s1(t):
    img = Y.poster_bg(t)
    img = SP(img, lambda b: title(b, [('copiare un', 'serif', 72, INK), ('SEGNALE', 'big', 120, INK)], 300), t, -0.4, enter='drop', idle='float', seed=1)
    img = SP(img, lambda b: big(b, 'SENZA SAPERE LA REGOLA?', (CX, 440), 84, Y.RED), t, -0.3, enter='stamp', idle='breathe', seed=2, dur=0.3)
    d = ImageDraw.Draw(img)
    if t > T(7): Y.stroke(d, [(150, 450), (870, 420)], Y.ease((t - T(7)) / 0.4), Y.RED, 10, seed=4)
    if t > T(9): img = SP(img, lambda b: Y.key_box(ImageDraw.Draw(b), 'CONTI VERI', (330, 590), 84, Y.ease((t - T(9)) / 0.3)) or b, t, T(9), enter='pop', idle='float', seed=3)
    if t > T(11): img = SP(img, lambda b: title(b, [('stesse', 'serif', 60, INK), ('10 OPERAZIONI', 'big', 92, INK)], 760), t, T(11), enter='rise', idle='float', seed=5)
    if t > T(14): img = SP(img, lambda b: card(b, 140, 880, "CHI L'HA PENSATO", 'chiude a', '+20', Y.GREEN_K, t > T(19)) or b, t, T(14), enter='left', idle='float', seed=6)
    if t > T(21): img = SP(img, lambda b: card(b, 540, 880, 'IN RITARDO', 'chiude a', '-20', Y.RED, t > T(27)) or b, t, T(21), enter='right', idle='float', seed=7)
    img = Y.camera(img, t, 0, punches=[T(2), T(9), T(19), T(27)], shakes=[T(7), T(27)])
    img = Y.color_flash(img, t, [T(19)], Y.GREEN, 0.1, 0.2)
    return Y.color_flash(img, t, [T(27)], Y.RED, 0.14, 0.25), False
ev(0, 'boom', 0.6); ev(0.05, 'stamp', 0.5); ev(T(7), 'swipe', 0.6); ev(T(9), 'pop_hi'); ev(T(11), 'swoosh_up', 0.5); ev(T(14), 'pop', 0.6); ev(T(19), 'coin', 0.6); ev(T(21), 'pop', 0.6); ev(T(27), 'stamp', 0.8); ev(T(27) + 0.05, 'glitch', 0.4)

# 2 NOTTE intro
def s2(t):
    img = Y.night_bg(t); img = Y.dust(img, t, 45, 3, Y.GOLD, 45); img = Y.spotlight(img, CX, 60, 900, 600, 60)
    img = SP(img, lambda b: title(b, [('ti mostro', 'serif', 80, Y.WHITE)], 560), t, T(29), enter='drop', idle='float', seed=8)
    if t > T(31): img = SP(img, lambda b: Y.glow_text(b, 'PERCHÉ', (CX, 740), 190, Y.GOLD) or b, t, T(31), enter='stamp', idle='breathe', seed=9, dur=0.3)
    if t > T(33): img = SP(img, lambda b: title(b, [('e cosa fare', 'serif', 72, Y.WHITE), ('INVECE', 'big', 120, Y.GREEN)], 980), t, T(33), enter='rise', idle='float', seed=10)
    img = Y.camera(img, t, CUTS[1], punches=[T(31), T(35)], shakes=[T(31)])
    return Y.color_flash(img, t, [T(31)], Y.GOLD, 0.12, 0.22), True
ev(T(29), 'pop', 0.6); ev(T(31), 'boom', 0.4); ev(T(31) + 0.05, 'stamp', 0.6); ev(T(33), 'swoosh_up', 0.5); ev(T(35), 'ding', 0.6)

# 3 TERMINALE: il segnale
P = [(3718, 3721, 3712, 3714), (3714, 3717, 3709, 3716), (3716, 3719, 3711, 3713), (3713, 3715, 3708, 3710), (3710, 3713, 3706, 3711), (3711, 3714, 3708, 3710)]
CS = cs_from(P)
def bracket(d, x, y0, y1, col, prog):
    yy = y0 + (y1 - y0) * prog
    d.line([(x, y0), (x, yy)], fill=col, width=6)
    for y in (y0, yy): d.line([(x - 16, y), (x + 16, y)], fill=col, width=6)
def s3(t):
    img = Y.term_bg(); img = Y.light_sweep(img, t + 0.8, 3.4, 200, 30); img = Y.dust(img, t, 20, 11, Y.ICE, 25)
    img = SP(img, lambda b: title(b, [('il', 'serif', 70, Y.WHITE), ('SEGNALE', 'big', 110, Y.GOLD)], 300), t, T(36), enter='drop', idle='float', seed=11)
    lv = []
    if t > T(38): lv.append((3710, 'SELL 3.710', Y.GOLD))
    if t > T(41): lv.append((3720, 'STOP LOSS 3.720', Y.RED))
    if t > T(45): lv.append((3690, 'TAKE PROFIT 3.690', Y.GREEN))
    py = Y.candles_chart(img, CS, (170, 480, 860, 1150), 3684, 3726, Y.ease((t - T(36)) / 0.8), levels=lv)
    d = ImageDraw.Draw(img)
    if t > T(49):
        bracket(d, 800, py(3710), py(3720), Y.RED, Y.ease((t - T(49)) / 0.3)); d.text((770, (py(3710) + py(3720)) / 2), 'RISCHI 10', font=Y.F(Y.COND, 40), fill=Y.RED, anchor='rm')
    if t > T(52):
        bracket(d, 800, py(3710), py(3690), Y.GREEN, Y.ease((t - T(52)) / 0.4)); d.text((770, (py(3710) + py(3690)) / 2), 'PRENDERNE 20', font=Y.F(Y.COND, 40), fill=Y.GREEN, anchor='rm')
    if t > T(54): img = SP(img, lambda b: big(b, 'RAPPORTO RISCHIO/RENDIMENTO', (CX, 1260), 52, Y.WHITE, Y.COND), t, T(54), enter='rise', idle='float', seed=12)
    if t > T(57): img = SP(img, lambda b: big(b, '1 : 2', (CX, 1380), 130, Y.GOLD), t, T(57), enter='stamp', idle='breathe', seed=13, dur=0.3)
    didattico(ImageDraw.Draw(img))
    img = Y.camera(img, t, CUTS[2], punches=[T(38), T(41), T(45), T(50), T(53), T(58)], shakes=[T(58)], push=0.03)
    return Y.color_flash(img, t, [T(58)], Y.GOLD, 0.1, 0.2), True
ev(T(36), 'swipe', 0.6); [ev(T(36) + k * 0.13, 'tick', 0.25) for k in range(6)]; ev(T(38), 'pop_hi'); ev(T(41), 'alert', 0.5); ev(T(45), 'ding', 0.6); ev(T(49), 'click', 0.5); ev(T(52), 'click', 0.5)
ev(T(54), 'swoosh_up', 0.4); ev(T(57), 'stamp', 0.7); ev(T(58), 'coin', 0.5)

# 4 LOOP nero-rosso con orologio
def s4(t):
    img = Y.red_silhouette_bg(t)
    img = Y.clock_hands(img, CX, 520, 150, t, Y.WHITE, 3.0)
    img = SP(img, lambda b: title(b, [('ma tu lo', 'serif', 76, Y.WHITE), ('VEDI', 'big', 110, Y.WHITE)], 820), t, T(60), enter='drop', idle='float', seed=14)
    if t > T(64): img = SP(img, lambda b: big(b, 'DUE MINUTI DOPO', (CX, 1000), 130, Y.RED), t, T(64), enter='stamp', idle='wobble', seed=15, dur=0.3, amp=0.4)
    img = Y.camera(img, t, CUTS[3], punches=[T(63), T(65)], shakes=[T(65)])
    return Y.color_flash(img, t, [T(65)], Y.RED, 0.15, 0.28), True
ev(T(60), 'riser', 0.35); [ev(T(60) + k * 0.25, 'tick', 0.35) for k in range(5)]; ev(T(64), 'stamp'); ev(T(65), 'glitch', 0.5)

# 5 TERMINALE: copiato in ritardo
P5 = P + [(3710, 3711, 3705, 3707), (3707, 3709, 3705, 3707)]
CS5 = cs_from(P5)
def s5(t):
    img = Y.term_bg(); img = Y.dust(img, t, 20, 13, Y.ICE, 25)
    k = 6 + min(2, int(max(0, t - T(67)) / 0.4))
    lv = [(3720, 'STOP LOSS 3.720', Y.RED), (3690, 'TAKE PROFIT 3.690', Y.GREEN), (3710, 'SEGNALE 3.710', Y.MUTE)]
    if t > T(89): lv.append((3706, 'ENTRI 3.706', Y.GOLD))
    py = Y.candles_chart(img, CS5[:k], (170, 400, 860, 1060), 3684, 3726, 1.0, levels=lv)
    d = ImageDraw.Draw(img)
    if t > T(71):
        Y.arrow(d, 640, py(3710) - 5, 640, py(3707) + 5, Y.ease((t - T(71)) / 0.3), Y.WHITE, 6, 3)
    if t > T(73): img = SP(img, lambda b: Y.pill(ImageDraw.Draw(b), '-3 DOLLARI', (CX - 170, 1130), Y.WHITE, 40) or b, t, T(73), enter='pop', idle='float', seed=16)
    if t > T(77): img = SP(img, lambda b: Y.pill(ImageDraw.Draw(b), 'SPREAD +1', (CX + 170, 1130), Y.GOLD, 40) or b, t, T(77), enter='pop', idle='float', seed=17)
    d = ImageDraw.Draw(img)
    if t > T(79): Y.hand(d, 'il costo tra acquisto e vendita', (CX, 1205), 44, Y.WHITE, Y.ease((t - T(79)) / 0.8))
    if t > T(98):
        bracket(d, 820, py(3706), py(3720), Y.RED, Y.ease((t - T(98)) / 0.3)); d.text((790, (py(3706) + py(3720)) / 2), 'RISCHI 14', font=Y.F(Y.COND, 40), fill=Y.RED, anchor='rm')
    if t > T(101):
        bracket(d, 820, py(3706), py(3690), Y.GREEN, Y.ease((t - T(101)) / 0.4)); d.text((790, (py(3706) + py(3690)) / 2), '16', font=Y.F(Y.COND, 48), fill=Y.GREEN, anchor='rm')
    if t > T(103):
        img = SP(img, lambda b: (Y.strike_swap(ImageDraw.Draw(b), '1:2', '1:1', 1420, Y.ease((t - T(103)) / 0.6), size=110), big(b, 'QUASI', (720, 1320), 50, Y.WHITE, Y.COND))[0], t, T(103), enter='pop', idle='float', seed=18)
    img = Y.camera(img, t, CUTS[4], punches=[T(73), T(77), T(91), T(99), T(102), T(106)], shakes=[T(106)], push=0.03)
    img = Y.color_flash(img, t, [T(91)], Y.GOLD, 0.1, 0.2)
    return Y.color_flash(img, t, [T(106)], Y.RED, 0.12, 0.22), True
ev(T(67), 'swipe', 0.6); ev(T(71), 'whoosh', 0.5); ev(T(73), 'pop', 0.6); ev(T(77), 'pop_hi', 0.6); ev(T(79), 'click', 0.5); ev(T(89), 'stamp', 0.6); ev(T(92), 'tick', 0.4)
ev(T(98), 'alert', 0.5); ev(T(101), 'click', 0.5); ev(T(103), 'swipe', 0.6); ev(T(106), 'boom', 0.4)

# 6 NOTTE: i conti su 10 operazioni
def s6(t):
    img = Y.night_bg(t); img = Y.dust(img, t, 40, 9, Y.GOLD, 40)
    d = ImageDraw.Draw(img)
    img = SP(img, lambda b: title(b, [('su', 'serif', 64, Y.WHITE), ('10 OPERAZIONI', 'big', 100, Y.WHITE)], 280), t, T(107), enter='drop', idle='float', seed=19)
    d = ImageDraw.Draw(img)
    for i in range(10):
        if t < T(108) + i * 0.08: continue
        x = 155 + i * 76; g = i < 4
        col = (Y.GREEN if g else Y.RED) if (t > T(110) if g else t > T(115)) else (90, 90, 100)
        d.rounded_rectangle((x, 400, x + 62, 462), radius=12, fill=col)
    if t > T(112): d.text((CX - 190, 510), '4 TAKE PROFIT', font=Y.F(Y.COND, 44), fill=Y.GREEN, anchor='mm')
    if t > T(116): d.text((CX + 190, 510), '6 STOP', font=Y.F(Y.COND, 44), fill=Y.RED, anchor='mm')
    cols = [(150, T(118), 'IN TEMPO', [('+80', T(120), Y.GREEN), ('-60', T(122), Y.RED)], '+20', T(124), Y.GREEN),
            (540, T(127), 'IN RITARDO', [('+64', T(129), Y.GREEN), ('-84', T(131), Y.RED)], '-20', T(133), Y.RED)]
    for x0, t0, head, rows, tot, tt, col in cols:
        if t < t0: continue
        def colbox(b, x0=x0, head=head, col=col):
            dd = ImageDraw.Draw(b); dd.rounded_rectangle((x0, 600, x0 + 360, 1360), radius=30, fill=(18, 22, 40), outline=col, width=4)
            dd.text((x0 + 180, 660), head, font=Y.F(Y.BIG, 64), fill=Y.WHITE, anchor='mm')
        img = SP(img, colbox, t, t0, enter='rise', idle='float', seed=20 + x0)
        d = ImageDraw.Draw(img)
        for k, (s, ts, c) in enumerate(rows):
            if t > ts: d.text((x0 + 180, 790 + k * 140), s, font=Y.F(Y.BIG, 110), fill=c, anchor='mm')
        if t > tt:
            d.line([(x0 + 50, 1060), (x0 + 310, 1060)], fill=Y.WHITE, width=4)
            img = Y.glow_text(img, tot, (x0 + 180, 1190), 160, col) or img; d = ImageDraw.Draw(img)
    img = Y.camera(img, t, CUTS[5], punches=[T(110), T(115), T(124), T(133)], shakes=[T(133)], push=0.03)
    img = Y.color_flash(img, t, [T(124)], Y.GREEN, 0.1, 0.2)
    return Y.color_flash(img, t, [T(133)], Y.RED, 0.15, 0.28), True
ev(T(107), 'pop', 0.5); [ev(T(108) + i * 0.08, 'tick', 0.25) for i in range(10)]; ev(T(110), 'ding', 0.5); ev(T(115), 'alert', 0.5); ev(T(118), 'swoosh_up', 0.5); ev(T(120), 'pop', 0.6); ev(T(122), 'pop', 0.6)
ev(T(124), 'coin', 0.6); ev(T(127), 'swoosh_up', 0.5); ev(T(129), 'pop', 0.6); ev(T(131), 'pop', 0.6); ev(T(133), 'boom', 0.5); ev(T(133) + 0.05, 'glitch', 0.4)

# 7 RAGGI BLU loop
def s7(t):
    img = Y.sunburst_bg(t, (20, 50, 120), (8, 18, 50)); img = Y.dust(img, t, 40, 5, Y.WHITE, 40)
    img = SP(img, lambda b: title(b, [('e allora', 'serif', 84, Y.WHITE)], 640), t, T(136), enter='drop', idle='float', seed=30)
    if t > T(138): img = Y.letter_rise(img, 'COSA SI FA?', (CX, 830), 150, Y.GOLD, t, T(138))
    img = Y.camera(img, t, CUTS[6], punches=[T(138), T(140)], shakes=[T(140)])
    return Y.color_flash(img, t, [T(140)], Y.GOLD, 0.12, 0.22), True
ev(T(136), 'riser', 0.3); ev(T(138), 'boom', 0.4); ev(T(140), 'pop_hi', 0.5)

# 8 QUADERNO: cosa fare invece
def tick_row(d, s, y, t0, t, col=None):
    if t < t0: return
    Y.stroke(d, [(150, y + 5), (175, y + 32), (215, y - 30)], Y.ease((t - t0) / 0.3), Y.GREEN_K, 9, seed=int(y))
    d.text((245, y), s, font=Y.F(Y.BIG, 70), fill=col or INK, anchor='lm')
def s8(t):
    img = Y.grid_paper(); d = ImageDraw.Draw(img)
    img = SP(img, lambda b: title(b, [('prima di', 'serif', 70, INK), ('ENTRARE', 'big', 110, Y.GREEN_K)], 300), t, T(141), enter='drop', idle='float', seed=31)
    d = ImageDraw.Draw(img)
    if t < T(156):
        tick_row(d, 'SAPERE LA REGOLA', 540, T(145), t)
        tick_row(d, 'PERCHÉ SI VENDE', 700, T(148), t)
        tick_row(d, 'DOVE VA LO STOP', 860, T(152), t)
        img = Y.camera(img, t, CUTS[7], punches=[T(147), T(150), T(155)], push=0.03)
        return img, False
    if t > T(156): Y.hand(d, 'se il prezzo è già andato via', (CX, 480), 54, INK, Y.ease((t - T(156)) / 0.8))
    if t > T(163): img = SP(img, lambda b: Y.stamp(b, 'NON LO INSEGUI', (CX, 640), 110, Y.RED, -4), t, T(163), enter='stamp', idle='wobble', seed=32, dur=0.3, amp=0.4)
    d = ImageDraw.Draw(img)
    tick_row(d, "SALTI L'OPERAZIONE", 850, T(166), t)
    if t > T(168): d.text((CX, 960), 'oppure', font=Y.F(Y.SERIF, 52), fill=INK, anchor='mm')
    tick_row(d, 'SELL LIMIT', 1070, T(171), t, Y.GOLDK)
    if t > T(173): Y.hand(d, 'al prezzo del segnale', (560, 1160), 50, Y.GOLDK, Y.ease((t - T(173)) / 0.6))
    tick_row(d, 'CONTROLLI LO SPREAD', 1300, T(178), t)
    img = Y.camera(img, t, T(156), punches=[T(163), T(166), T(172), T(180)], shakes=[T(164)], push=0.03)
    return Y.color_flash(img, t, [T(164)], Y.RED, 0.12, 0.22), False
ev(T(141), 'pop', 0.6); ev(T(145), 'ding', 0.5); ev(T(148), 'ding', 0.5); ev(T(152), 'ding', 0.5); ev(T(156), 'swipe', 0.5); ev(T(156) + 0.1, 'click', 0.4); ev(T(163), 'stamp', 0.8)
ev(T(166), 'ding', 0.5); ev(T(168), 'pop', 0.4); ev(T(171), 'pop_hi', 0.6); ev(T(173), 'click', 0.4); ev(T(178), 'ding', 0.6)

# 9 POSTER: frase-firma
def s9(t):
    img = Y.poster_bg(t)
    img = SP(img, lambda b: title(b, [('io ti mostro', 'serif', 80, INK), ('TUTTO', 'big', 140, INK)], 500), t, T(181), enter='drop', idle='float', seed=33)
    if t > T(185): img = SP(img, lambda b: title(b, [('anche gli', 'serif', 80, INK), ('STOP', 'big', 150, Y.RED)], 720), t, T(185), enter='stamp', idle='breathe', seed=34, dur=0.3)
    if t > T(189): img = SP(img, lambda b: big(b, 'ESEMPIO DIDATTICO', (CX, 980), 80, Y.GOLDK), t, T(189), enter='rise', idle='float', seed=35)
    if t > T(192): img = SP(img, lambda b: Y.stamp(b, 'NON UNA GARANZIA', (CX, 1150), 96, Y.RED, -4), t, T(192), enter='stamp', idle='wobble', seed=36, dur=0.3, amp=0.4)
    img = Y.camera(img, t, CUTS[8], punches=[T(184), T(187), T(194)], shakes=[T(194)])
    return Y.color_flash(img, t, [T(187)], Y.RED, 0.1, 0.2), False
ev(T(181), 'pop', 0.6); ev(T(184), 'pop_hi', 0.5); ev(T(185), 'stamp', 0.7); ev(T(189), 'swoosh_up', 0.5); ev(T(192), 'stamp', 0.8)

# 10 CTA NOTTE (+ SALVALO)
CTA_T = [T(201), T(204), T(206), T(209)]
def s10(t):
    img = Y.night_bg(t); img = Y.dust(img, t, 50, 17, Y.GOLD, 55)
    img = SP(img, lambda b: title(b, [('se ti è stata', 'serif', 80, Y.WHITE), ('UTILE', 'big', 110, Y.GOLD)], 230), t, T(195), enter='drop', idle='float', seed=46)
    if t > T(200): img = SP(img, lambda b: Y.pill(ImageDraw.Draw(b), 'SALVALO', (CX, 345), Y.GOLD, 46, filled=True) or b, t, T(200), enter='stamp', idle='breathe', seed=47, dur=0.3)
    img = Y.cta_four(img, t, CTA_T, 'CHECKLIST', y0=560)
    return Y.camera(img, t, CUTS[9], punches=[T(200)] + CTA_T, push=0.03), True
ev(T(195), 'pop'); ev(T(199), 'pop_hi', 0.5); ev(T(200), 'stamp', 0.6); ev(CTA_T[0], 'pop'); ev(CTA_T[1], 'pop_hi'); ev(CTA_T[1] + 0.05, 'bubble', 0.6); ev(CTA_T[2], 'bubble'); ev(T(207), 'pop', 0.6); ev(CTA_T[3], 'swoosh_up'); ev(CTA_T[3] + 0.1, 'coin')

# 10 INVITO IN PRIVATO
def bubble_icon(d, cx, cy, s, col):
    d.rounded_rectangle((cx - s, cy - s * 0.7, cx + s, cy + s * 0.55), radius=int(s * 0.35), outline=col, width=10)
    d.polygon([(cx - s * 0.45, cy + s * 0.5), (cx - s * 0.75, cy + s * 0.95), (cx - s * 0.1, cy + s * 0.5)], fill=col)
    for k in (-1, 0, 1): d.ellipse((cx + k * s * 0.45 - 12, cy - 12 - s * 0.08, cx + k * s * 0.45 + 12, cy + 12 - s * 0.08), fill=col)
def link_icon(d, cx, cy, s, col):
    for dx in (-0.35, 0.35): d.rounded_rectangle((cx + dx * s - s * 0.45, cy - s * 0.22, cx + dx * s + s * 0.45, cy + s * 0.22), radius=int(s * 0.22), outline=col, width=10)
def s11(t):
    img = Y.night_bg(t); img = Y.light_beams(img, t); img = Y.dust(img, t, 40, 23, Y.GOLD, 45)
    img = SP(img, lambda b: title(b, [('se vuoi più', 'serif', 76, Y.WHITE), ('INFORMAZIONI', 'big', 104, Y.GOLD)], 330), t, T(215), enter='drop', idle='float', seed=47)
    if t > T(219):
        img = SP(img, lambda b: bubble_icon(ImageDraw.Draw(b), CX, 620, 130, Y.WHITE) or b, t, T(219), enter='pop', idle='float', seed=48)
        img = SP(img, lambda b: big(b, 'SCRIVIMI IN PRIVATO', (CX, 860), 92, Y.WHITE), t, T(219) + 0.1, enter='stamp', idle='breathe', seed=49, dur=0.3)
    if not TIKTOK and t > T(222):
        img = SP(img, lambda b: title(b, [('o', 'serif', 70, Y.WHITE)], 1010), t, T(222), enter='pop', idle='float', seed=50)
        img = SP(img, lambda b: link_icon(ImageDraw.Draw(b), CX, 1160, 120, Y.GOLD) or b, t, T(225), enter='pop', idle='float', seed=51)
        img = SP(img, lambda b: big(b, 'CLICCA IL LINK IN BIO', (CX, 1330), 88, Y.GOLD), t, T(223), enter='stamp', idle='breathe', seed=52, dur=0.3)
    img = Y.camera(img, t, CUTS[10], punches=[T(218), T(219), T(225)], push=0.03)
    return Y.color_flash(img, t, [T(219)], Y.GOLD, 0.1, 0.2), True
ev(T(215), 'pop'); ev(T(218), 'pop_hi', 0.5); ev(T(219), 'bubble'); ev(T(219) + 0.1, 'stamp', 0.6)
if not TIKTOK: ev(T(222), 'pop', 0.5); ev(T(225), 'click', 0.7); ev(T(223), 'stamp', 0.6)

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

SC = [s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11]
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
    img = Y.captions_pop(img, t, WORDS, G, KEYS, dark, end=CUTS[9] - 0.05)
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
NAME = 'yardfx_fuffa3_segnali'
if __name__ == '__main__':
    m = sys.argv[1]; tag = 'tt' if TIKTOK else 'ig'
    if m == 'preview':
        Y.contact_sheet(frame, [float(x) for x in sys.argv[2:]], os.path.join(D, 'preview.png'), w=int(os.environ.get('PW', '180')))
    elif m == 'main':
        enc(os.path.join(D, 'main.mp4'), 0, int(CUTS[10] * Y.FPS))
    elif m == 'tail':
        enc(os.path.join(D, f'tail_{tag}.mp4'), int(CUTS[10] * Y.FPS), int(DUR * Y.FPS))
    elif m == 'mix':
        S.music_clock(os.path.join(D, f'base_{tag}.wav'), DUR)
        v = os.path.join(D, 'voce.mp3')
        if TIKTOK:
            v = os.path.join(D, 'voce_tt.wav'); Y.cut_voice(os.path.join(D, 'voce.mp3'), WORDS, LAST_TT, v)
        a = S.mix(os.path.join(D, f'audio_{tag}.m4a'), DUR, voce=v, musica=os.path.join(D, f'base_{tag}.wav'), eventi=EV, music_db=-20)
        lst = os.path.join(D, f'list_{tag}.txt'); open(lst, 'w').write(f"file 'main.mp4'\nfile 'tail_{tag}.mp4'\n")
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-i', a, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'copy', '-shortest', '-movflags', '+faststart',
                        os.path.join(D, f'{NAME}_{"tiktok" if TIKTOK else "instagram"}.mp4')], check=True)
        print('ok', DUR, len(EV))
