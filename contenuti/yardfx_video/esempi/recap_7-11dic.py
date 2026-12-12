"""Recap 7-11 dicembre 2026 (sab 12/12): FED e CPI. Struttura in 8 pezzi + invito in privato (regola dell'11/12).
Numeri SOLO dagli screenshot di Salvatore: report YardFX Elite (8 chiuse, 4 vinte, 3 perse, 1 BE, +261 pips) e cronologia MT5
(buy 3797.44->3756.52 e 3777.90->3738.62 in stop giovedì 10; miglior trade sell 3738.88->3682.60 chiuso 10/12 23:50).
Lunedì e martedì zero operazioni: mercato non chiaro (detto da Salvatore).
1 HOOK   NOTTE      T0   +261 PIPS · settimana di FED e CPI · LEZIONE · tutti i TRADE · ANCHE GLI STOP
2 CORPO  POSTER     T19  giorni LUN MAR · NON CHIARO · restare FUORI · ZERO OPERAZIONI
3 LOOP   NERO-ROSSO T33  la lezione VERA · GIOVEDÌ
4 CORPO  TERMINALE  T40  candele H1 di giovedì: 2 BUY IN STOP LOSS · rottura 3.757 · direzione cambiata
5 LOOP   RAGGI ORO  T59  la SCELTA che ha SALVATO la settimana
6 CORPO  PROGETTO   T69  BUY barrato -> SELL · barra del trade dal vivo 3.738 -> 3.682 · CHIUSO GIOVEDÌ NOTTE
7 CORPO  QUADERNO   T93  8 caselle (4 vinte, 3 perse, 1 pareggio) · curva · TOTALE +261 PIPS · le due regole
8 CTA    NOTTE      T119 4 paletti + VERDE o ROSSO
9 INVITO NOTTE      T143 scrivimi in privato (TikTok) / + link in bio (Instagram) · outro
Base: music_cinematic. Transizioni: zoom, whip, tear, wipe, whip_v, blur, zoom, wipe."""
import sys, os, math, json, subprocess
sys.path.insert(0, '/home/user/bot-telegram/contenuti/yardfx_video'); import yardfx as Y; import suoni as S
from PIL import Image, ImageDraw
D = os.path.dirname(os.path.abspath(__file__))
WORDS = json.load(open(os.path.join(D, 'words.json')))
for i, s in [(6, '+261'), (53, '3.757'), (87, '3.738'), (89, '3.682,'), (107, '+261')]: WORDS[i][0] = s
TIKTOK = os.environ.get('TIKTOK') == '1'
G = Y.make_groups(WORDS)
T = lambda i: WORDS[i][1]
VEND = (WORDS[149][2] + 0.2) if TIKTOK else WORDS[-1][2]
KEYS = {2, 4, 6, 10, 15, 18, 19, 21, 26, 30, 32, 36, 39, 40, 43, 45, 48, 53, 56, 63, 66, 72, 77, 82, 84, 87, 89, 92, 95, 97, 100, 104, 107, 111, 113, 115, 118}
CUTS = [0, T(19), T(33), T(40), T(59), T(69), T(93), T(119), T(143), VEND + 0.3]
OUT_LEN = 3.8; DUR = CUTS[-1] + OUT_LEN
TRANS = ['zoom', 'whip', 'tear', 'wipe', 'whip_v', 'blur', 'zoom', 'wipe']
TD = 0.4
EV = []
def ev(t, n, g=1.0): EV.append((round(t, 3), n, g))
SP = Y.sprite; CX = Y.SAFE_CX; INK = Y.INK
def big(b, s, xy, size, col, font=Y.BIG): ImageDraw.Draw(b).text(xy, s, font=Y.F(font, size), fill=col, anchor='mm')
def title(b, parts, y, cx=CX): Y.mixed_title(ImageDraw.Draw(b), parts, y, cx=cx)

# 1 HOOK NOTTE
def s1(t):
    img = Y.night_bg(t); img = Y.dust(img, t, 45, 3, Y.GOLD, 45); img = Y.spotlight(img, CX, 60, 900, 600, 60)
    img = SP(img, lambda b: title(b, [('settimana di', 'serif', 74, Y.WHITE), ('FED', 'big', 110, Y.GOLD), ('e', 'serif', 74, Y.WHITE), ('CPI', 'big', 110, Y.GOLD)], 330), t, -0.4, enter='drop', idle='float', seed=1)
    img = SP(img, lambda b: Y.glow_text(b, '+261', (CX, 590), 260, Y.GREEN, (20, 90, 50)), t, -0.3, enter='stamp', idle='breathe', seed=2, dur=0.3)
    img = SP(img, lambda b: big(b, 'PIPS', (CX, 790), 120, Y.WHITE), t, -0.2, enter='pop', idle='float', seed=3)
    if t > T(8): img = SP(img, lambda b: title(b, [('ecco la', 'serif', 72, Y.WHITE), ('LEZIONE', 'big', 120, Y.GOLD)], 990), t, T(8), enter='left', idle='float', seed=4)
    if t > T(12): img = SP(img, lambda b: title(b, [('poi tutti i', 'serif', 66, Y.WHITE), ('TRADE', 'big', 110, Y.WHITE)], 1160), t, T(12), enter='rise', idle='float', seed=5)
    if t > T(16): img = SP(img, lambda b: Y.stamp(b, 'ANCHE GLI STOP', (CX, 1350), 96, Y.RED, -5), t, T(16), enter='stamp', idle='wobble', seed=6, dur=0.3, amp=0.4)
    img = Y.camera(img, t, 0, punches=[T(2), T(6), T(10), T(15), T(18)], shakes=[T(18)])
    img = Y.color_flash(img, t, [T(6)], Y.GREEN, 0.12, 0.25)
    return Y.color_flash(img, t, [T(18)], Y.RED, 0.14, 0.25), True
ev(0, 'boom', 0.6); ev(0.05, 'stamp', 0.5); ev(T(2), 'pop'); ev(T(4), 'pop_hi', 0.5); ev(T(6), 'coin', 0.7); ev(T(8), 'swipe', 0.6); ev(T(10), 'ding', 0.5); ev(T(12), 'swoosh_up', 0.5); ev(T(15), 'pop'); ev(T(16), 'stamp', 0.8); ev(T(18), 'glitch', 0.4)

# 2 POSTER: lunedì e martedì fuori
def zig(d, t, t0, y, col):
    a = Y.ease((t - t0) / 0.8)
    if a <= 0: return
    pts = [(170 + i * 70, y + (50 if i % 2 else -50) * math.sin(i * 1.7 + 0.5)) for i in range(11)]
    k = max(2, int(len(pts) * a)); d.line(pts[:k], fill=col, width=8, joint='curve')
def s2(t):
    img = Y.poster_bg(t); d = ImageDraw.Draw(img)
    act = 0 if t < T(21) else 1
    Y.day_pills(d, ['LUN', 'MAR', 'MER', 'GIO', 'VEN'], 330, active=act, marked=(0,) if act else (), t=t, t0=T(19))
    if t > T(22): img = SP(img, lambda b: title(b, [('il mercato', 'serif', 80, INK)], 520), t, T(22), enter='drop', idle='float', seed=7)
    if t > T(24): img = SP(img, lambda b: big(b, 'NON ERA CHIARO', (CX, 670), 120, Y.RED), t, T(24), enter='stamp', idle='wobble', seed=8, dur=0.3, amp=0.4)
    d = ImageDraw.Draw(img); zig(d, t, T(24), 830, Y.GOLDK)
    if t > T(27): img = SP(img, lambda b: title(b, [('ho preferito restare', 'serif', 70, INK), ('FUORI', 'big', 120, Y.GOLDK)], 1020), t, T(27), enter='rise', idle='float', seed=9)
    if t > T(31): img = SP(img, lambda b: Y.stamp(b, 'ZERO OPERAZIONI', (CX, 1240), 100, INK, -4), t, T(31), enter='stamp', idle='wobble', seed=10, dur=0.3, amp=0.4)
    img = Y.camera(img, t, CUTS[1], punches=[T(21), T(26), T(30), T(31)], shakes=[T(31)])
    return Y.color_flash(img, t, [T(26)], Y.RED, 0.1, 0.2), False
ev(T(19), 'click'); ev(T(21), 'click'); ev(T(22), 'pop', 0.5); ev(T(24), 'stamp', 0.6); ev(T(24) + 0.1, 'glitch', 0.4); ev(T(27), 'swoosh_up', 0.5); ev(T(30), 'pop_hi'); ev(T(31), 'stamp', 0.8)

# 3 LOOP rosso
def s3(t):
    img = Y.red_silhouette_bg(t)
    img = SP(img, lambda b: title(b, [('ma la lezione', 'serif', 84, Y.WHITE)], 620), t, T(33), enter='drop', idle='float', seed=11)
    if t > T(36): img = SP(img, lambda b: big(b, 'VERA', (CX, 800), 170, Y.RED), t, T(36), enter='stamp', idle='wobble', seed=12, dur=0.3, amp=0.4)
    if t > T(38): img = SP(img, lambda b: title(b, [('è arrivata', 'serif', 70, Y.WHITE), ('GIOVEDÌ', 'big', 120, Y.GOLD)], 1020), t, T(38), enter='rise', idle='float', seed=13)
    img = Y.camera(img, t, CUTS[2], punches=[T(36), T(39)], shakes=[T(36)])
    return Y.color_flash(img, t, [T(36)], Y.RED, 0.16, 0.3), True
ev(T(33), 'riser', 0.3); ev(T(36), 'boom', 0.6); ev(T(36) + 0.05, 'stamp'); ev(T(38), 'swoosh_up', 0.5); ev(T(39), 'pop_hi')

# 4 TERMINALE: giovedì H1
PATH = [(3800, 3805, 3790, 3797), (3797, 3799, 3780, 3784), (3784, 3788, 3762, 3766), (3766, 3770, 3755, 3760), (3760, 3778, 3758, 3775),
        (3775, 3790, 3772, 3786), (3786, 3792, 3776, 3779), (3779, 3782, 3760, 3764), (3764, 3768, 3748, 3752), (3752, 3756, 3736, 3740),
        (3740, 3748, 3732, 3745), (3745, 3750, 3728, 3731), (3731, 3736, 3712, 3716), (3716, 3722, 3700, 3704), (3704, 3712, 3690, 3694), (3694, 3700, 3680, 3685)]
CS = [{'o': o, 'h': h, 'l': l, 'c': c, 'g': c >= o} for o, h, l, c in PATH]
BOX = (140, 580, 880, 1190); LO, HI = 3670, 3815
def s4(t):
    img = Y.term_bg(); img = Y.light_sweep(img, t + 0.8, 3.4, 200, 30); img = Y.dust(img, t, 20, 11, Y.ICE, 25)
    img = SP(img, lambda b: title(b, [('giovedì, giorno del', 'serif', 60, Y.WHITE), ('CPI', 'big', 96, Y.GOLD)], 300), t, T(40), enter='drop', idle='float', seed=14)
    d = ImageDraw.Draw(img); d.text((150, 520), 'XAUUSD · H1', font=Y.F(Y.MONO, 34), fill=Y.MUTE, anchor='lm')
    n = 4 + min(4, 4 * max(0, t - T(40)) / 1.6)
    if t > T(52): n = 8 + min(2, 2 * (t - T(52)) / 0.8)
    if t > T(56): n = 10 + min(6, 6 * (t - T(56)) / 1.5)
    target = int(n) / len(CS); lo_, hi_ = 0.0, 1.0
    for _ in range(30):
        mid = (lo_ + hi_) / 2
        if Y.ease(mid) < target: lo_ = mid
        else: hi_ = mid
    lv = [(3757, '3.757', Y.GOLD)] if t > T(53) else []
    Y.candles_chart(img, CS, BOX, LO, HI, hi_ + 1e-6, levels=lv)
    if t > T(44):
        d = ImageDraw.Draw(img); Y.banner(d, '2 BUY IN STOP LOSS', 1290, Y.RED, (t - T(44)) / 0.4)
    if t > T(52): img = SP(img, lambda b: title(b, [("l'oro ha", 'serif', 56, Y.WHITE), ('ROTTO', 'big', 86, Y.GOLD)], 1430), t, T(52), enter='rise', idle='float', seed=15) if t < T(56) else img
    if t > T(56): img = SP(img, lambda b: title(b, [('la direzione è', 'serif', 56, Y.WHITE), ('CAMBIATA', 'big', 86, Y.RED)], 1430), t, T(56), enter='rise', idle='float', seed=16)
    img = Y.camera(img, t, CUTS[3], punches=[T(43), T(45), T(48), T(53), T(58)], shakes=[T(48), T(53)], push=0.04)
    return Y.color_flash(img, t, [T(48), T(58)], Y.RED, 0.14, 0.25), True
ev(T(40), 'swipe'); ev(T(43), 'pop'); [ev(T(40) + k * 0.4, 'tick', 0.3) for k in range(4)]; ev(T(44), 'alert', 0.5); ev(T(48), 'boom', 0.5)
ev(T(52), 'swoosh_up', 0.5); ev(T(53), 'glitch', 0.6); ev(T(53) + 0.1, 'stamp', 0.5); [ev(T(56) + k * 0.25, 'tick', 0.3) for k in range(6)]; ev(T(58), 'boom', 0.5)

# 5 RAGGI: loop
def s5(t):
    img = Y.sunburst_bg(t); img = Y.dust(img, t, 40, 5, Y.GOLD, 40)
    img = SP(img, lambda b: title(b, [('e qui c\'è la', 'serif', 80, Y.WHITE)], 600), t, T(59), enter='drop', idle='float', seed=17)
    img = Y.letter_rise(img, 'SCELTA', (CX, 790), 180, Y.GOLD, t, T(63))
    if t > T(65): img = SP(img, lambda b: title(b, [('che ha', 'serif', 70, Y.WHITE), ('SALVATO', 'big', 120, Y.WHITE)], 1010), t, T(65), enter='stamp', idle='wobble', seed=18, dur=0.3, amp=0.4)
    if t > T(67): img = SP(img, lambda b: title(b, [('la settimana', 'serif', 70, Y.WHITE)], 1160), t, T(67), enter='rise', idle='float', seed=19)
    img = Y.camera(img, t, CUTS[4], punches=[T(63), T(66)], shakes=[T(66)])
    return Y.color_flash(img, t, [T(66)], Y.GOLD, 0.15, 0.3), True
ev(T(59), 'pop', 0.5); ev(T(63), 'riser', 0.3); ev(T(63) + 0.3, 'boom', 0.5); ev(T(66), 'stamp', 0.6); ev(T(67), 'pop_hi', 0.5)

# 6 PROGETTO: buy barrato -> sell, barra del trade dal vivo
def live_bar(img, t, t0, t_go, t_end):
    a = Y.ease((t - t0) / 0.4)
    if a <= 0: return img
    d = ImageDraw.Draw(img); x0, x1, y = 120, 900, 1080 + 60 * (1 - a)
    d.rounded_rectangle((x0, y - 150, x1, y + 150), radius=28, fill=(14, 30, 58), outline=Y.WHITE, width=3)
    d.rounded_rectangle((x0 + 30, y - 120, x0 + 170, y - 60), radius=12, fill=Y.RED); d.text((x0 + 100, y - 90), 'SELL', font=Y.F(Y.COND, 44), fill=Y.WHITE, anchor='mm')
    d.text((x0 + 200, y - 90), 'XAUUSD', font=Y.F(Y.MONO, 34), fill=Y.WHITE, anchor='lm')
    p = Y.ease((t - t_go) / (t_end - t_go)) if t > t_go else 0
    price = 3738.88 - (3738.88 - 3682.60) * p
    d.text((x1 - 30, y - 90), f'{price:,.2f}'.replace(',', '#').replace('.', ',').replace('#', '.'), font=Y.F(Y.BIG, 64), fill=Y.GOLD, anchor='rm')
    bx0, bx1, by = x0 + 40, x1 - 40, y + 40
    d.rounded_rectangle((bx0, by - 10, bx1, by + 10), radius=10, fill=(40, 60, 95)); d.rounded_rectangle((bx0, by - 10, bx0 + (bx1 - bx0) * max(p, 0.01), by + 10), radius=10, fill=Y.GREEN)
    m = bx0 + (bx1 - bx0) * p; d.ellipse((m - 16, by - 16, m + 16, by + 16), fill=Y.WHITE)
    d.text((bx0, by + 60), '3.738', font=Y.F(Y.MONO, 32), fill=Y.WHITE, anchor='lm'); d.text((bx1, by + 60), '3.682', font=Y.F(Y.MONO, 32), fill=Y.GREEN, anchor='rm')
    return img
def s6(t):
    img = Y.blueprint_bg(t); img = Y.dust(img, t, 25, 21, Y.WHITE, 30)
    img = SP(img, lambda b: title(b, [('ho smesso di', 'serif', 70, Y.WHITE), ('COMPRARE', 'big', 100, Y.WHITE)], 300), t, T(69), enter='drop', idle='float', seed=20)
    d = ImageDraw.Draw(img)
    if t > T(71):
        img = SP(img, lambda b: big(b, 'BUY', (320, 520), 130, Y.GREEN), t, T(71), enter='pop', idle='float', seed=21); d = ImageDraw.Draw(img)
        Y.stroke(d, [(200, 540), (440, 500)], Y.ease((t - T(72)) / 0.3), Y.RED, 12, seed=40)
    if t > T(75): Y.arrow(d, 460, 520, 600, 520, Y.ease((t - T(75)) / 0.3), Y.WHITE, 7, 41)
    if t > T(77): img = SP(img, lambda b: big(b, 'SELL', (750, 520), 130, Y.RED), t, T(77), enter='stamp', idle='wobble', seed=22, dur=0.3, amp=0.4)
    if T(79) < t: img = SP(img, lambda b: title(b, [('a favore della', 'serif', 56, Y.WHITE), ('NUOVA DIREZIONE', 'big', 76, Y.GOLD)], 720), t, T(79), enter='rise', idle='float', seed=23)
    if t > T(84): img = SP(img, lambda b: big(b, 'IL MIGLIORE', (CX, 860), 80, Y.WHITE), t, T(84), enter='pop', idle='float', seed=24)
    img = live_bar(img, t, T(85), T(87) + 0.3, T(89) + 0.6)
    if t > T(90): img = SP(img, lambda b: Y.stamp(b, 'CHIUSO GIOVEDÌ NOTTE', (CX, 1400), 76, Y.GOLD, -4), t, T(90), enter='stamp', idle='wobble', seed=25, dur=0.3, amp=0.4)
    img = Y.camera(img, t, CUTS[5], punches=[T(72), T(77), T(84), T(89), T(90)], shakes=[T(72), T(90)], push=0.035)
    img = Y.color_flash(img, t, [T(77)], Y.RED, 0.12, 0.22)
    return Y.color_flash(img, t, [T(89) + 0.6], Y.GREEN, 0.14, 0.26), True
ev(T(69), 'swipe', 0.6); ev(T(71), 'pop'); ev(T(72), 'glitch', 0.5); ev(T(75), 'whoosh', 0.5); ev(T(77), 'stamp', 0.7); ev(T(79), 'swoosh_up', 0.5); ev(T(84), 'pop_hi')
ev(T(85), 'whoosh', 0.6); [ev(T(87) + 0.3 + k * 0.2, 'tick', 0.3) for k in range(12)]; ev(T(89) + 0.6, 'ding', 0.8); ev(T(89) + 0.65, 'coin', 0.7); ev(T(90), 'stamp', 0.7)

# 7 QUADERNO: tutti i numeri + regole
EQ = [0, 142, -267, -660, -487, 76, 76, -38, 263]
def s7(t):
    img = Y.grid_paper()
    img = SP(img, lambda b: title(b, [('in tutto', 'serif', 66, INK), ('8 OPERAZIONI', 'big', 96, INK)], 290), t, T(93), enter='drop', idle='float', seed=26)
    d = ImageDraw.Draw(img); cols = [Y.GREEN_K] * 4 + [Y.RED] * 3 + [Y.MUTE]; when = [T(97)] * 4 + [T(99)] * 3 + [T(102)]
    for i, (c, w0) in enumerate(zip(cols, when)):
        a = Y.back(min(1, max(0, (t - w0 - (i % 4) * 0.07) / 0.3)))
        if a <= 0: continue
        x = 175 + i * 90; s = 34 * a; d.rounded_rectangle((x - s, 450 - s, x + s, 450 + s), radius=10, fill=c)
    if t > T(97): Y.hand(d, '4 vinte', (260, 545), 46, Y.GREEN_K, Y.ease((t - T(97)) / 0.4))
    if t > T(99): Y.hand(d, '3 perse', (580, 545), 46, Y.RED, Y.ease((t - T(99)) / 0.4))
    if t > T(102): Y.hand(d, '1 pareggio', (820, 545), 40, INK, Y.ease((t - T(102)) / 0.4))
    if t > T(105):
        img = Y.equity_curve(img, EQ, (170, 640, 860, 900), (t - T(105)) / 1.0, col=Y.GOLDK)
        img = SP(img, lambda b: title(b, [('totale', 'serif', 60, INK), ('+261 PIPS', 'big', 110, Y.GREEN_K)], 1000), t, T(106), enter='stamp', idle='breathe', seed=27, dur=0.3)
    if t > T(109): img = SP(img, lambda b: title(b, [('mercato non chiaro?', 'serif', 54, INK)], 1140), t, T(109), enter='left', idle='float', seed=28)
    if t > T(112): img = SP(img, lambda b: big(b, 'RESTO FUORI', (CX, 1225), 80, Y.GOLDK), t, T(112), enter='pop', idle='float', seed=29)
    if t > T(114): img = SP(img, lambda b: title(b, [('direzione cambiata?', 'serif', 54, INK)], 1330), t, T(114), enter='left', idle='float', seed=30)
    if t > T(116): img = SP(img, lambda b: big(b, 'SMETTO DI INSISTERE', (CX, 1415), 76, Y.RED), t, T(116), enter='stamp', idle='wobble', seed=31, dur=0.3, amp=0.4)
    img = Y.camera(img, t, CUTS[6], punches=[T(97), T(99), T(107), T(112), T(116)], shakes=[T(107)], push=0.03)
    return Y.color_flash(img, t, [T(107)], Y.GREEN, 0.12, 0.24), False
ev(T(93), 'tear' if False else 'swipe', 0.6); ev(T(95), 'pop', 0.6); [ev(T(97) + k * 0.07, 'pop', 0.4) for k in range(4)]; [ev(T(99) + k * 0.07, 'pop', 0.4) for k in range(3)]; ev(T(102), 'click', 0.6)
ev(T(105), 'riser', 0.3); ev(T(106), 'stamp', 0.6); ev(T(107), 'coin', 0.8); ev(T(109), 'swipe', 0.5); ev(T(112), 'pop_hi'); ev(T(114), 'swipe', 0.5); ev(T(116), 'stamp', 0.7)

# 8 CTA NOTTE
CTA_T = [T(124), T(127), T(129), T(138)]
def poll_vr(d, y):
    for i, (s, c) in enumerate([('VERDE', Y.GREEN), ('ROSSO', Y.RED)]):
        x0 = 120 + i * 410; d.rounded_rectangle((x0, y, x0 + 370, y + 190), radius=30, fill=tuple(int(v * 0.25) for v in c), outline=c, width=5)
        d.text((x0 + 185, y + 95), s, font=Y.F(Y.BIG, 84), fill=c, anchor='mm')
    d.text((CX, y + 95), 'o', font=Y.F(Y.SERIF, 64), fill=Y.WHITE, anchor='mm')
def s8(t):
    img = Y.night_bg(t); img = Y.dust(img, t, 50, 17, Y.GOLD, 55)
    img = SP(img, lambda b: title(b, [('se ti è stata', 'serif', 80, Y.WHITE), ('UTILE', 'big', 110, Y.GOLD)], 300), t, T(119), enter='drop', idle='float', seed=32)
    if t > T(130): img = SP(img, lambda b: poll_vr(ImageDraw.Draw(b), 1290) or b, t, T(130), enter='pop', idle='float', seed=33)
    img = Y.cta_four(img, t, CTA_T, 'VERDE/ROSSO', y0=480)
    return Y.camera(img, t, CUTS[7], punches=CTA_T, push=0.03), True
ev(T(119), 'pop'); ev(T(123), 'pop_hi', 0.5); ev(CTA_T[0], 'pop'); ev(CTA_T[1], 'pop_hi'); ev(CTA_T[1] + 0.05, 'bubble', 0.6); ev(CTA_T[2], 'bubble'); ev(T(130), 'pop', 0.6); ev(T(132), 'pop', 0.6); ev(CTA_T[3], 'swoosh_up'); ev(CTA_T[3] + 0.1, 'coin')

# 9 INVITO IN PRIVATO
def bubble_icon(d, cx, cy, s, col):
    d.rounded_rectangle((cx - s, cy - s * 0.7, cx + s, cy + s * 0.55), radius=int(s * 0.35), outline=col, width=10)
    d.polygon([(cx - s * 0.45, cy + s * 0.5), (cx - s * 0.75, cy + s * 0.95), (cx - s * 0.1, cy + s * 0.5)], fill=col)
    for k in (-1, 0, 1): d.ellipse((cx + k * s * 0.45 - 12, cy - 12 - s * 0.08, cx + k * s * 0.45 + 12, cy + 12 - s * 0.08), fill=col)
def link_icon(d, cx, cy, s, col):
    for dx in (-0.35, 0.35): d.rounded_rectangle((cx + dx * s - s * 0.45, cy - s * 0.22, cx + dx * s + s * 0.45, cy + s * 0.22), radius=int(s * 0.22), outline=col, width=10)
def s9(t):
    img = Y.night_bg(t); img = Y.light_beams(img, t); img = Y.dust(img, t, 40, 23, Y.GOLD, 45)
    img = SP(img, lambda b: title(b, [('se vuoi più', 'serif', 76, Y.WHITE), ('INFORMAZIONI', 'big', 104, Y.GOLD)], 330), t, T(143), enter='drop', idle='float', seed=34)
    if t > T(147):
        img = SP(img, lambda b: bubble_icon(ImageDraw.Draw(b), CX, 620, 130, Y.WHITE) or b, t, T(147), enter='pop', idle='float', seed=35)
        img = SP(img, lambda b: big(b, 'SCRIVIMI IN PRIVATO', (CX, 860), 92, Y.WHITE), t, T(147) + 0.1, enter='stamp', idle='breathe', seed=36, dur=0.3)
    if not TIKTOK and t > T(150):
        img = SP(img, lambda b: title(b, [('o', 'serif', 70, Y.WHITE)], 1010), t, T(150), enter='pop', idle='float', seed=37)
        img = SP(img, lambda b: link_icon(ImageDraw.Draw(b), CX, 1160, 120, Y.GOLD) or b, t, T(151), enter='pop', idle='float', seed=38)
        img = SP(img, lambda b: big(b, 'CLICCA IL LINK IN BIO', (CX, 1330), 88, Y.GOLD), t, T(152), enter='stamp', idle='breathe', seed=39, dur=0.3)
    img = Y.camera(img, t, CUTS[8], punches=[T(146), T(147), T(151)], push=0.03)
    return Y.color_flash(img, t, [T(147)], Y.GOLD, 0.1, 0.2), True
ev(T(143), 'pop'); ev(T(146), 'pop_hi', 0.5); ev(T(147), 'bubble'); ev(T(147) + 0.1, 'stamp', 0.6)
if not TIKTOK: ev(T(150), 'pop', 0.5); ev(T(151), 'click', 0.7); ev(T(152), 'stamp', 0.6)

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
NAME = 'yardfx_recap_7-11dic'
if __name__ == '__main__':
    m = sys.argv[1]; tag = 'tt' if TIKTOK else 'ig'
    if m == 'preview':
        Y.contact_sheet(frame, [float(x) for x in sys.argv[2:]], os.path.join(D, 'preview.png'), w=int(os.environ.get('PW','180')))
    elif m == 'main':
        enc(os.path.join(D, 'main.mp4'), 0, int(CUTS[8] * Y.FPS))
    elif m == 'tail':
        enc(os.path.join(D, f'tail_{tag}.mp4'), int(CUTS[8] * Y.FPS), int(DUR * Y.FPS))
    elif m == 'mix':
        S.music_cinematic(os.path.join(D, f'base_{tag}.wav'), DUR, 76)
        v = os.path.join(D, 'voce.mp3')
        if TIKTOK:
            v = os.path.join(D, 'voce_tt.wav'); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', os.path.join(D, 'voce.mp3'), '-af', f'atrim=0:{VEND:.3f},afade=t=out:st={VEND - 0.08:.3f}:d=0.08', v], check=True)
        a = S.mix(os.path.join(D, f'audio_{tag}.m4a'), DUR, voce=v, musica=os.path.join(D, f'base_{tag}.wav'), eventi=EV, music_db=-17)
        lst = os.path.join(D, f'list_{tag}.txt'); open(lst, 'w').write(f"file 'main.mp4'\nfile 'tail_{tag}.mp4'\n")
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-i', a, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'copy', '-shortest', '-movflags', '+faststart',
                        os.path.join(D, f'{NAME}_{"tiktok" if TIKTOK else "instagram"}.mp4')], check=True)
        print('ok', DUR, len(EV))
