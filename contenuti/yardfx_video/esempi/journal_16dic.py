"""Journal: un mio trade dal vivo, dall'entrata all'uscita (mer 16/12/2026). Struttura in 8 pezzi + invito in privato.
Trade vero di Salvatore (screenshot MT5 + TradingView): SELL XAUUSD lun 14/12, entrata 3.710,72 alle 15:00 (ora server MT5), S/L 3.732,43,
T/P 3.667,29 preso in pieno alle 17:53:53, rapporto rischio/rendimento 1:2. Setup: bias ribassista sul time frame più alto, FVG su M15, rifiuto.
Lo stop NON è stato spostato a pareggio. Lezione scelta da Claude: il piano si decide prima di entrare. Nessuna cifra in soldi (solo prezzi e R).
Candele M15 ricostruite a mano dalla forma dello screenshot (illustrative).
1  HOOK   NOTTE      T0   telefono inclinato con il grafico · un MIO TRADE · DALL'INIZIO ALLA FINE · nuvoletta HO PENSATO
2  INTRO  POSTER     T14  giorni LUN attivo · POMERIGGIO · ORO · VENDITA 3.710 · la LEZIONE
3  CORPO  TERMINALE  T32  TIME FRAME PIÙ ALTO ↓ RIBASSISTA · M15 · zona FVG · un BUCO · RIFIUTATO · A FAVORE DEL TREND
4  CORPO  QUADERNO   T71  il piano a mano: STOP 3.732 · ENTRATA 3.710 · TARGET 3.667 · 1 RISCHIO / 2 VOLTE IL RISCHIO
5  LOOP   NERO-ROSSO T83  il momento PIÙ DIFFICILE · DOPO
6  CORPO  TERMINALE  T91  barra TRADE IN CORSO SELL con le R che salgono · STOP A PAREGGIO? barrato · NON L'HO FATTO · CONFERME ✓
7  CORPO  RAGGI ORO  T121 orologio QUASI 3 ORE · notifica TARGET PRESO · IN PIENO · 2 VOLTE IL RISCHIO · coriandoli
8  LOOP   CREMA      T133 la LEZIONE · vale più del TRADE
9  CORPO  QUADERNO   T142 IL PIANO SI DECIDE PRIMA DI ENTRARE · STOP ✓ TARGET ✓ SCELTI ALL'INIZIO · NON LI HO PIÙ TOCCATI · NON È UNA GARANZIA
10 CTA    NOTTE      T173 4 paletti, commenta DIARIO
11 INVITO NOTTE      T196 scrivimi in privato (TikTok) / + link in bio (Instagram) · outro
Base: S.music_lofi. Transizioni: blur, zoom, whip, tear, wipe, whip_v, zoom, blur, wipe, tear."""
import sys, os, math, json, subprocess
sys.path.insert(0, '/home/user/bot-telegram/contenuti/yardfx_video'); import yardfx as Y; import suoni as S
from PIL import Image, ImageDraw, ImageFilter
D = os.path.dirname(os.path.abspath(__file__))
WORDS = json.load(open(os.path.join(D, 'words.json')))
TIKTOK = os.environ.get('TIKTOK') == '1'
G = Y.make_groups(WORDS)
T = lambda i: WORDS[i][1]
LAST_TT = 202
TT_CUT = (WORDS[LAST_TT][2] + WORDS[LAST_TT + 1][1]) / 2
VEND = (TT_CUT - 0.3 + 0.05) if TIKTOK else WORDS[-1][2]
KEYS = {5, 8, 13, 14, 16, 17, 19, 26, 34, 39, 43, 45, 52, 54, 59, 64, 70, 71, 74, 75, 78, 82, 87, 90, 95, 102, 103, 108, 110, 120, 124, 126, 128, 132,
        136, 141, 143, 146, 148, 155, 162, 168, 172}
CUTS = [0, T(14), T(32), T(71), T(83), T(91), T(121), T(133), T(142), T(173), T(196), VEND + 0.3]
OUT_LEN = 3.8 if TIKTOK else 2.6; DUR = CUTS[-1] + OUT_LEN
TRANS = ['blur', 'zoom', 'whip', 'tear', 'wipe', 'whip_v', 'zoom', 'blur', 'wipe', 'tear']
TD = 0.4
EV = []
def ev(t, n, g=1.0): EV.append((round(t, 3), n, g))
SP = Y.sprite; CX = Y.SAFE_CX; INK = Y.INK
def big(b, s, xy, size, col, font=Y.BIG): ImageDraw.Draw(b).text(xy, s, font=Y.F(font, size), fill=col, anchor='mm')
def title(b, parts, y, cx=CX): Y.mixed_title(ImageDraw.Draw(b), parts, y, cx=cx)
def cs_from(path): return [{'o': o, 'h': h, 'l': l, 'c': c, 'g': c >= o} for o, h, l, c in path]

for _i, _s in [(19, '3.710.'), (74, '3.732.'), (78, '3.667:')]: WORDS[_i][0] = _s

# candele M15 ricostruite: discesa veloce (FVG 3.706-3.716), ritorno nel buco, rifiuto, discesa fino al target
PATH = [(3727, 3729, 3716, 3718), (3718, 3719, 3700, 3702), (3702, 3706, 3695, 3697), (3697, 3701, 3692, 3699), (3699, 3705, 3697, 3704),
        (3704, 3709, 3702, 3708), (3708, 3714, 3706, 3711), (3711, 3713, 3703, 3705), (3705, 3707, 3694, 3696), (3696, 3698, 3684, 3686),
        (3686, 3690, 3676, 3678), (3678, 3683, 3674, 3681), (3681, 3684, 3670, 3672), (3672, 3675, 3666, 3668)]
CS = cs_from(PATH)

# 1 HOOK NOTTE: telefono con il grafico
def mini_chart():
    scr = Image.new('RGB', (520, 1080), (16, 16, 20))
    Y.candles_chart(scr, CS, (40, 160, 480, 900), 3655, 3740, 1.0, panel=False)
    return scr
MINI = None
def s1(t):
    global MINI
    if MINI is None: MINI = mini_chart()
    img = Y.night_bg(t); img = Y.dust(img, t, 45, 3, Y.GOLD, 45); img = Y.spotlight(img, CX, 60, 900, 600, 60)
    img = SP(img, lambda b: Y.phone(b, MINI, 700, 980, 760, 0.1) or b, t, -0.3, enter='right', idle='float', seed=1)
    img = SP(img, lambda b: title(b, [('un', 'serif', 80, Y.WHITE), ('MIO TRADE', 'big', 140, Y.GOLD)], 300), t, -0.4, enter='drop', idle='float', seed=2)
    if t > T(6) or t < 0.05: img = SP(img, lambda b: big(b, "DALL'INIZIO", (360, 520), 92, Y.WHITE), t, T(6), enter='left', idle='float', seed=3)
    if t > T(7) or t < 0.05: img = SP(img, lambda b: big(b, 'ALLA FINE', (360, 630), 92, Y.WHITE), t, T(7), enter='left', idle='float', seed=4)
    if t > T(9):
        def thought(b):
            d = ImageDraw.Draw(b); d.rounded_rectangle((130, 1060, 520, 1230), radius=70, fill=(245, 240, 228), outline=Y.GOLD, width=4)
            for k, r in enumerate((26, 18)): d.ellipse((200 - k * 40 - r, 1270 + k * 50 - r, 200 - k * 40 + r, 1270 + k * 50 + r), fill=(245, 240, 228))
            d.text((325, 1120), 'anche quello che', font=Y.F(Y.SERIF, 40), fill=INK, anchor='mm')
            d.text((325, 1180), 'HO PENSATO', font=Y.F(Y.BIG, 64), fill=Y.GOLDK, anchor='mm')
        img = SP(img, thought, t, T(9), enter='pop', idle='float', seed=5)
    img = Y.camera(img, t, 0, punches=[T(4), T(8), T(13)], shakes=[T(13)])
    return Y.color_flash(img, t, [T(13)], Y.GOLD, 0.1, 0.2), True
ev(0, 'boom', 0.6); ev(0.05, 'whoosh', 0.6); ev(T(4), 'coin', 0.5); ev(T(6), 'swipe', 0.5); ev(T(7), 'swipe', 0.5); ev(T(9), 'bubble'); ev(T(13), 'pop_hi', 0.6)

# 2 POSTER: lunedì, vendita a 3.710
def s2(t):
    img = Y.poster_bg(t); d = ImageDraw.Draw(img)
    Y.day_pills(d, ['LUN', 'MAR', 'MER', 'GIO', 'VEN'], 300, 0, (), t, T(14))
    img = SP(img, lambda b: title(b, [('lunedì', 'serif', 80, INK), ('POMERIGGIO', 'big', 100, INK)], 480), t, T(14), enter='drop', idle='float', seed=6)
    if t > T(16): img = SP(img, lambda b: Y.glow_text(b, 'ORO', (CX, 660), 130, Y.GOLDK, halo=(240, 220, 170)) or b, t, T(16), enter='pop', idle='float', seed=7)
    if t > T(17): img = SP(img, lambda b: big(b, 'VENDITA', (CX, 840), 150, Y.RED), t, T(17), enter='stamp', idle='breathe', seed=8, dur=0.3)
    if t > T(19): img = Y.number_roll(img, '3.710', (CX, 1020), 170, INK, t, T(19))
    if t > T(25): img = SP(img, lambda b: Y.stamp(b, 'LA LEZIONE', (CX, 1260), 100, Y.GOLDK, -4), t, T(25), enter='stamp', idle='wobble', seed=9, dur=0.3, amp=0.4)
    img = Y.camera(img, t, CUTS[1], punches=[T(16), T(17), T(19), T(26)], shakes=[T(17)])
    return Y.color_flash(img, t, [T(17)], Y.RED, 0.1, 0.2), False
ev(T(14), 'tick', 0.6); ev(T(15), 'pop', 0.5); ev(T(16), 'ding', 0.5); ev(T(17), 'stamp', 0.7); ev(T(19), 'boom', 0.4); [ev(T(19) + k * 0.06, 'tick', 0.25) for k in range(8)]; ev(T(25), 'stamp', 0.7)

# 3 TERMINALE: perché sono entrato
def s3(t):
    img = Y.term_bg(); img = Y.light_sweep(img, t + 0.8, 3.4, 200, 30); img = Y.dust(img, t, 20, 11, Y.ICE, 25)
    if t < T(44):
        img = SP(img, lambda b: title(b, [('time frame', 'serif', 72, Y.WHITE), ('PIÙ ALTO', 'big', 120, Y.GOLD)], 460), t, T(35), enter='drop', idle='float', seed=10)
        d = ImageDraw.Draw(img)
        if t > T(41):
            Y.stroke(d, [(250, 700), (420, 860), (520, 800), (700, 1020), (790, 980)], Y.ease((t - T(41)) / 0.6), Y.RED, 10, seed=3)
            Y.arrow(d, 800, 960, 840, 1120, Y.ease((t - T(42)) / 0.3), Y.RED, 10, 5)
        if t > T(43): img = SP(img, lambda b: big(b, 'RIBASSISTA', (CX, 1300), 130, Y.RED), t, T(43), enter='stamp', idle='breathe', seed=11, dur=0.3)
        img = Y.camera(img, t, CUTS[2], punches=[T(38), T(43)], shakes=[T(43)])
        return Y.color_flash(img, t, [T(43)], Y.RED, 0.1, 0.2), True
    n = 6 if t < T(60) else 8
    k = min(n, 1 + int((t - T(44)) / 0.12))
    py = Y.candles_chart(img, CS[:k], (170, 560, 880, 1180), 3685, 3735, 1.0)
    img = SP(img, lambda b: Y.key_box(ImageDraw.Draw(b), 'M15', (150, 360), 84, Y.ease((t - T(45)) / 0.3)) or b, t, T(45), enter='pop', idle='float', seed=12)
    step = 710 / len(CS[:k]) if k else 1
    if t > T(52):
        x0 = 170 + 12 + 1 * step; img = Y.hatched_zone(img, (int(x0), int(py(3716)), 880, int(py(3706))), (t - T(52)) / 0.5, Y.GOLD, 'FVG')
    d = ImageDraw.Draw(img)
    if t > T(54): Y.hand(d, 'un buco lasciato da una discesa veloce', (CX, 480), 46, Y.WHITE, Y.ease((t - T(54)) / 1.0))
    if t > T(64): img = SP(img, lambda b: Y.stamp(b, 'RIFIUTATO', (CX, 1290), 92, Y.RED, -5), t, T(64), enter='stamp', idle='wobble', seed=13, dur=0.3, amp=0.4)
    if t > T(67): img = SP(img, lambda b: title(b, [('a favore del', 'serif', 56, Y.WHITE), ('TREND', 'big', 84, Y.GOLD)], 1450), t, T(67), enter='rise', idle='float', seed=14)
    img = Y.camera(img, t, T(44), punches=[T(45), T(52), T(64), T(70)], shakes=[T(64)], push=0.035)
    return Y.color_flash(img, t, [T(64)], Y.RED, 0.12, 0.22), True
ev(T(35), 'pop', 0.6); ev(T(38), 'pop_hi', 0.5); ev(T(41), 'whoosh', 0.5); ev(T(43), 'stamp', 0.7); ev(T(44), 'swipe', 0.6); [ev(T(44) + k * 0.12, 'tick', 0.25) for k in range(6)]
ev(T(45), 'pop_hi'); ev(T(52), 'swoosh_up', 0.6); ev(T(54), 'click', 0.5); ev(T(60), 'tick', 0.4); ev(T(64), 'boom', 0.4); ev(T(64) + 0.05, 'stamp', 0.8); ev(T(67), 'ding', 0.5)

# 4 QUADERNO: il piano
def s4(t):
    img = Y.grid_paper(); d = ImageDraw.Draw(img)
    Y.serif_heading(d, 'il', 'PIANO', 300, prog=Y.ease((t - T(71)) / 0.5))
    yS, yE, yT = 560, 760, 1160
    def line(y, col, t0, lab, seed):
        if t < t0: return
        Y.stroke(d, [(160, y), (160 + 560 * Y.ease((t - t0) / 0.4), y)], 1, col, 7, seed=seed)
        Y.hand(d, lab, (720, y - 42), 52, col, Y.ease((t - t0 - 0.2) / 0.5), anchor='rm')
    line(yE, INK, T(71), 'ENTRATA 3.710', 2)
    line(yS, Y.RED, T(71) + 0.2, 'STOP 3.732', 3)
    line(yT, Y.GREEN_K, T(75), 'TARGET 3.667', 4)
    if t > T(72): Y.arrow(d, 300, yE - 10, 300, yS + 14, Y.ease((t - T(72)) / 0.3), Y.RED, 7, 6)
    if t > T(76): Y.arrow(d, 300, yE + 10, 300, yT - 14, Y.ease((t - T(76)) / 0.4), Y.GREEN_K, 7, 7)
    if t > T(79): img = SP(img, lambda b: big(b, '2 VOLTE IL RISCHIO', (CX, 1330), 92, Y.GREEN_K), t, T(79), enter='stamp', idle='breathe', seed=15, dur=0.3)
    d = ImageDraw.Draw(img)
    if t > T(79): Y.hand(d, '1', (240, (yE + yS) / 2), 70, Y.RED, 1); Y.hand(d, '2', (240, (yE + yT) / 2), 70, Y.GREEN_K, 1)
    img = Y.camera(img, t, CUTS[3], punches=[T(72), T(74), T(76), T(78), T(80)], shakes=[T(80)], push=0.03)
    return Y.color_flash(img, t, [T(80)], Y.GREEN, 0.1, 0.2), False
ev(T(71), 'click', 0.6); ev(T(71) + 0.2, 'click', 0.5); ev(T(72), 'swoosh_up', 0.4); ev(T(74), 'pop', 0.6); ev(T(75), 'click', 0.5); ev(T(76), 'whoosh', 0.4); ev(T(78), 'pop', 0.6); ev(T(79), 'stamp', 0.7); ev(T(80), 'coin', 0.5)

# 5 LOOP nero-rosso
def s5(t):
    img = Y.red_silhouette_bg(t)
    img = SP(img, lambda b: title(b, [('ma il', 'serif', 80, Y.WHITE), ('MOMENTO', 'big', 130, Y.WHITE)], 560), t, T(83), enter='drop', idle='float', seed=16)
    if t > T(86): img = SP(img, lambda b: big(b, 'PIÙ DIFFICILE', (CX, 760), 140, Y.RED), t, T(86), enter='stamp', idle='wobble', seed=17, dur=0.3, amp=0.4)
    if t > T(89): img = SP(img, lambda b: title(b, [('è arrivato', 'serif', 72, Y.WHITE), ('DOPO', 'big', 120, Y.GOLD)], 980), t, T(89), enter='rise', idle='float', seed=18)
    img = Y.camera(img, t, CUTS[4], punches=[T(87), T(90)], shakes=[T(87)])
    return Y.color_flash(img, t, [T(87)], Y.RED, 0.15, 0.28), True
ev(T(83), 'riser', 0.35); ev(T(86), 'stamp'); ev(T(87), 'glitch', 0.5); ev(T(89), 'swoosh_up', 0.5); ev(T(90), 'pop_hi', 0.5)

# 6 TERMINALE: durante il trade
def s6(t):
    img = Y.term_bg(); img = Y.dust(img, t, 20, 13, Y.ICE, 25)
    k = 8 + min(len(CS) - 8, int(max(0, t - T(91)) / 0.5))
    lv = [(3732, 'STOP 3.732', Y.RED), (3710, 'ENTRATA', Y.MUTE), (3667, 'TARGET 3.667', Y.GREEN)]
    Y.candles_chart(img, CS[:k], (170, 430, 880, 1080), 3660, 3740, 1.0, levels=lv)
    r_now = 2.0 if k == len(CS) else min(1.9, max(0, (3710.72 - PATH[k - 1][3]) / 21.71))
    img = Y.trade_hud(img, 'SELL', r_now, t, T(91), y=150)
    if t > T(97):
        def be(b):
            d = ImageDraw.Draw(b); d.text((CX, 1190), 'STOP A PAREGGIO?', font=Y.F(Y.BIG, 86), fill=Y.WHITE, anchor='mm')
            if t > T(103): Y.stroke(d, [(180, 1200), (860, 1180)], Y.ease((t - T(103)) / 0.3), Y.RED, 10, seed=40)
        img = SP(img, be, t, T(97), enter='pop', idle='float', seed=19)
    if t > T(103): img = SP(img, lambda b: Y.stamp(b, "NON L'HO FATTO", (CX, 1320), 90, Y.RED, -4), t, T(103), enter='stamp', idle='wobble', seed=20, dur=0.3, amp=0.4)
    if T(108) < t <= T(116): img = SP(img, lambda b: Y.chip(ImageDraw.Draw(b), 'CONFERME', (180, 1440), True) or b, t, T(108), enter='left', idle='float', seed=21)
    if t > T(116): img = SP(img, lambda b: Y.chip(ImageDraw.Draw(b), "STOP DOVE L'IDEA È SBAGLIATA", (180, 1440), True) or b, t, T(116), enter='left', idle='float', seed=22)
    img = Y.camera(img, t, CUTS[5], punches=[T(94), T(102), T(103), T(108), T(120)], shakes=[T(103)], push=0.03)
    return Y.color_flash(img, t, [T(103)], Y.RED, 0.1, 0.2), True
ev(T(91), 'swipe', 0.6); [ev(T(91) + k * 0.5, 'tick', 0.3) for k in range(6)]; ev(T(94), 'whoosh', 0.4); ev(T(97), 'pop', 0.6); ev(T(102), 'pop_hi', 0.5); ev(T(103), 'stamp', 0.8)
ev(T(108), 'ding', 0.5); ev(T(116), 'ding', 0.5)

# 7 RAGGI ORO: target preso
def s7(t):
    img = Y.sunburst_bg(t); img = Y.dust(img, t, 40, 5, Y.GOLD, 40)
    img = Y.clock_hands(img, CX, 430, 120, t) if hasattr(Y, 'clock_hands') else img
    img = SP(img, lambda b: title(b, [('quasi', 'serif', 70, Y.WHITE), ('3 ORE', 'big', 110, Y.WHITE)], 640), t, T(121), enter='drop', idle='float', seed=23)
    if t > T(125): img = Y.notification(img, 'MT5', 'TARGET PRESO', 'XAUUSD · SELL', 800, (t - T(125)) / 0.4, Y.GREEN)
    if t > T(127): img = SP(img, lambda b: big(b, 'IN PIENO', (CX, 1120), 150, Y.GREEN), t, T(127), enter='stamp', idle='breathe', seed=24, dur=0.3)
    if t > T(129): img = SP(img, lambda b: big(b, '2 VOLTE IL RISCHIO', (CX, 1310), 92, Y.GOLD), t, T(129), enter='rise', idle='float', seed=25)
    img = Y.confetti(img, t, T(127), CX, 1000)
    img = Y.camera(img, t, CUTS[6], punches=[T(124), T(126), T(128), T(130)], shakes=[T(128)])
    return Y.color_flash(img, t, [T(128)], Y.GREEN, 0.14, 0.26), True
ev(T(121), 'tick', 0.5); ev(T(122), 'tick', 0.5); ev(T(124), 'pop', 0.6); ev(T(125), 'alert', 0.6); ev(T(127), 'boom', 0.5); ev(T(127) + 0.05, 'coin', 0.8); ev(T(129), 'swoosh_up', 0.5); ev(T(130), 'ding', 0.6)

# 8 LOOP crema
def s8(t):
    img = Y.cream_bg()
    img = SP(img, lambda b: title(b, [('e adesso la', 'serif', 80, INK)], 600), t, T(133), enter='drop', idle='float', seed=26)
    if t > T(136): img = Y.letter_rise(img, 'LEZIONE', (CX, 790), 170, Y.GOLDK, t, T(136))
    if t > T(137): img = SP(img, lambda b: title(b, [('che vale più del', 'serif', 66, INK), ('TRADE', 'big', 110, INK)], 1010), t, T(137), enter='rise', idle='float', seed=27)
    img = Y.camera(img, t, CUTS[7], punches=[T(136), T(141)], shakes=[T(141)])
    return Y.color_flash(img, t, [T(136)], Y.GOLD, 0.12, 0.22), False
ev(T(133), 'pop', 0.5); ev(T(136), 'boom', 0.4); ev(T(137), 'swoosh_up', 0.4); ev(T(141), 'stamp', 0.5)

# 9 QUADERNO: la lezione
def s9(t):
    img = Y.grid_paper(); d = ImageDraw.Draw(img)
    img = SP(img, lambda b: title(b, [('il', 'serif', 70, INK), ('PIANO', 'big', 120, Y.GOLDK)], 300), t, T(142), enter='drop', idle='float', seed=28)
    if t > T(144): img = SP(img, lambda b: title(b, [('si decide', 'serif', 64, INK), ('PRIMA DI ENTRARE', 'big', 88, INK)], 440), t, T(144), enter='rise', idle='float', seed=29)
    d = ImageDraw.Draw(img)
    for k, (t0, s) in enumerate([(T(149), 'STOP'), (T(151), 'TARGET')]):
        if t < t0: continue
        y = 640 + k * 120
        Y.stroke(d, [(200, y), (225, y + 27), (265, y - 35)], Y.ease((t - t0) / 0.3), Y.GREEN_K, 9, seed=50 + k)
        d.text((300, y), s, font=Y.F(Y.BIG, 80), fill=INK, anchor='lm')
    if t > T(154): Y.hand(d, "scelti all'inizio", (CX, 900), 64, Y.GOLDK, Y.ease((t - T(154)) / 0.6))
    if t > T(158): img = SP(img, lambda b: big(b, 'NON LI HO PIÙ TOCCATI', (CX, 1050), 80, INK), t, T(158), enter='pop', idle='float', seed=30)
    if t > T(163): img = SP(img, lambda b: Y.stamp(b, 'NON È UNA GARANZIA', (CX, 1250), 84, Y.RED, -4), t, T(163), enter='stamp', idle='wobble', seed=31, dur=0.3, amp=0.4)
    img = Y.camera(img, t, CUTS[8], punches=[T(143), T(146), T(149), T(151), T(162), T(172)], shakes=[T(172)], push=0.03)
    return Y.color_flash(img, t, [T(163)], Y.RED, 0.1, 0.2), False
ev(T(142), 'pop', 0.6); ev(T(144), 'swoosh_up', 0.5); ev(T(149), 'ding', 0.5); ev(T(151), 'ding', 0.5); ev(T(154), 'click', 0.5); ev(T(158), 'pop', 0.6); ev(T(163), 'stamp', 0.8); ev(T(172), 'pop_hi', 0.5)

# 10 CTA NOTTE
CTA_T = [T(178), T(181), T(183), T(189)]
def s10(t):
    img = Y.night_bg(t); img = Y.dust(img, t, 50, 17, Y.GOLD, 55)
    img = SP(img, lambda b: title(b, [('se ti è stata', 'serif', 80, Y.WHITE), ('UTILE', 'big', 110, Y.GOLD)], 300), t, T(173), enter='drop', idle='float', seed=46)
    img = Y.cta_four(img, t, CTA_T, 'DIARIO', y0=480)
    return Y.camera(img, t, CUTS[9], punches=CTA_T, push=0.03), True
ev(T(173), 'pop'); ev(T(177), 'pop_hi', 0.5); ev(CTA_T[0], 'pop'); ev(CTA_T[1], 'pop_hi'); ev(CTA_T[1] + 0.05, 'bubble', 0.6); ev(CTA_T[2], 'bubble'); ev(T(184), 'pop', 0.6); ev(CTA_T[3], 'swoosh_up'); ev(CTA_T[3] + 0.1, 'coin')

# 10 INVITO IN PRIVATO
def bubble_icon(d, cx, cy, s, col):
    d.rounded_rectangle((cx - s, cy - s * 0.7, cx + s, cy + s * 0.55), radius=int(s * 0.35), outline=col, width=10)
    d.polygon([(cx - s * 0.45, cy + s * 0.5), (cx - s * 0.75, cy + s * 0.95), (cx - s * 0.1, cy + s * 0.5)], fill=col)
    for k in (-1, 0, 1): d.ellipse((cx + k * s * 0.45 - 12, cy - 12 - s * 0.08, cx + k * s * 0.45 + 12, cy + 12 - s * 0.08), fill=col)
def link_icon(d, cx, cy, s, col):
    for dx in (-0.35, 0.35): d.rounded_rectangle((cx + dx * s - s * 0.45, cy - s * 0.22, cx + dx * s + s * 0.45, cy + s * 0.22), radius=int(s * 0.22), outline=col, width=10)
def s11(t):
    img = Y.night_bg(t); img = Y.light_beams(img, t); img = Y.dust(img, t, 40, 23, Y.GOLD, 45)
    img = SP(img, lambda b: title(b, [('se vuoi più', 'serif', 76, Y.WHITE), ('INFORMAZIONI', 'big', 104, Y.GOLD)], 330), t, T(196), enter='drop', idle='float', seed=47)
    if t > T(200):
        img = SP(img, lambda b: bubble_icon(ImageDraw.Draw(b), CX, 620, 130, Y.WHITE) or b, t, T(200), enter='pop', idle='float', seed=48)
        img = SP(img, lambda b: big(b, 'SCRIVIMI IN PRIVATO', (CX, 860), 92, Y.WHITE), t, T(200) + 0.1, enter='stamp', idle='breathe', seed=49, dur=0.3)
    if not TIKTOK and t > T(203):
        img = SP(img, lambda b: title(b, [('o', 'serif', 70, Y.WHITE)], 1010), t, T(203), enter='pop', idle='float', seed=50)
        img = SP(img, lambda b: link_icon(ImageDraw.Draw(b), CX, 1160, 120, Y.GOLD) or b, t, T(206), enter='pop', idle='float', seed=51)
        img = SP(img, lambda b: big(b, 'CLICCA IL LINK IN BIO', (CX, 1330), 88, Y.GOLD), t, T(204), enter='stamp', idle='breathe', seed=52, dur=0.3)
    img = Y.camera(img, t, CUTS[10], punches=[T(199), T(200), T(206)], push=0.03)
    return Y.color_flash(img, t, [T(200)], Y.GOLD, 0.1, 0.2), True
ev(T(196), 'pop'); ev(T(199), 'pop_hi', 0.5); ev(T(200), 'bubble'); ev(T(200) + 0.1, 'stamp', 0.6)
if not TIKTOK: ev(T(203), 'pop', 0.5); ev(T(206), 'click', 0.7); ev(T(204), 'stamp', 0.6)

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
NAME = 'yardfx_journal_16dic'
if __name__ == '__main__':
    m = sys.argv[1]; tag = 'tt' if TIKTOK else 'ig'
    if m == 'preview':
        Y.contact_sheet(frame, [float(x) for x in sys.argv[2:]], os.path.join(D, 'preview.png'), w=int(os.environ.get('PW', '180')))
    elif m == 'main':
        enc(os.path.join(D, 'main.mp4'), 0, int(CUTS[10] * Y.FPS))
    elif m == 'tail':
        enc(os.path.join(D, f'tail_{tag}.mp4'), int(CUTS[10] * Y.FPS), int(DUR * Y.FPS))
    elif m == 'mix':
        S.music_lofi(os.path.join(D, f'base_{tag}.wav'), DUR)
        v = os.path.join(D, 'voce.mp3')
        if TIKTOK:
            v = os.path.join(D, 'voce_tt.wav'); Y.cut_voice(os.path.join(D, 'voce.mp3'), WORDS, LAST_TT, v)
        a = S.mix(os.path.join(D, f'audio_{tag}.m4a'), DUR, voce=v, musica=os.path.join(D, f'base_{tag}.wav'), eventi=EV, music_db=-20)
        lst = os.path.join(D, f'list_{tag}.txt'); open(lst, 'w').write(f"file 'main.mp4'\nfile 'tail_{tag}.mp4'\n")
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-i', a, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'copy', '-shortest', '-movflags', '+faststart',
                        os.path.join(D, f'{NAME}_{"tiktok" if TIKTOK else "instagram"}.mp4')], check=True)
        print('ok', DUR, len(EV))
