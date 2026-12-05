"""Fuffa vs realtà #2: raddoppiare il conto in un mese — esce ven 11/12/2026 ore 10. Struttura in 8 pezzi.
ESEMPIO DIDATTICO (dichiarato a voce e a schermo): 20 operazioni, 10 in take profit e 10 in stop, take profit = 2 volte lo stop.
Risultato = 10 x 2r - 10 x r = 10r -> per +100% serve r = 10% a operazione (conto semplice).
Con 10%: 3 stop di fila = 0,9^3 = -27,1%; 7 stop = 0,9^7 = -52,2%. Con 1%: 3 stop = 0,99^3 = -3,0%.
TIKTOK SAFE: niente promesse di guadagno, niente cifre in euro, niente accuse a persone, CTA «commenta CHECKLIST».
VARIATO: base nuova S.music_keys (tastiera calda), griglia 20 operazioni, barre del conto che scendono, confronto a mano 10% vs 1%.
1 HOOK   POSTER      T0   RADDOPPIARE IL CONTO in UN MESE? barrato in rosso · facciamo i CONTI VERI
2 INTRO  NOTTE       T10  quanto RISCHIO serve DAVVERO
3 CORPO  TERMINALE   T17  ESEMPIO DIDATTICO: 20 operazioni (10 TP verdi, 10 SL rosse) · TP = 2 × STOP · RISCHIO PER OPERAZIONE 10%
4 LOOP   NERO-ROSSO  T57  sembra FATTIBILE · TRE STOP DI FILA (tre X)
5 CORPO  TERMINALE   T68  barre del conto 100 -> 90 -> 81 -> 73 = -27% · 7 stop -> 48 = PIÙ DELLA METÀ
6 LOOP   RAGGI BLU   T95  capitano a TUTTI · cosa si FA?
7 CORPO  QUADERNO    T107 RISCHIA 1-2% · confronto a mano 10% -27% / 1% -3% · RESTA IN PIEDI
8 FIRMA+CTA NOTTE    T138 io ti mostro TUTTO, anche gli STOP · SALVALO + 4 paletti (CHECKLIST)"""
import sys, os, math, json, random
sys.path.insert(0, '/home/user/bot-telegram/contenuti/yardfx_video'); import yardfx as Y; import suoni as S
from PIL import Image, ImageDraw, ImageFilter
D = os.path.dirname(os.path.abspath(__file__))
WORDS = json.load(open(os.path.join(D, 'words.json')))
G = Y.make_groups(WORDS)
T = lambda i: WORDS[i][1]
VEND = WORDS[-1][2]
KEYS = {0, 2, 5, 8, 9, 14, 16, 18, 19, 23, 28, 33, 40, 43, 45, 52, 54, 58, 64, 67, 70, 76, 82, 84, 89, 94, 100, 102, 106, 108, 109, 112, 118, 125, 127, 133, 137,
        141, 144, 145, 152, 155, 158, 160}
CUTS = [0, T(10), T(17), T(57), T(68), T(95), T(107), T(138), VEND + 0.3]
OUT_LEN = 4.2; DUR = CUTS[-1] + OUT_LEN
TRANS = ['tear', 'whip', 'blur', 'zoom', 'wipe', 'whip_v', 'blur']
TD = 0.4; TIKTOK = os.environ.get('TIKTOK') == '1'
EV = []
def ev(t, n, g=1.0): EV.append((round(t, 3), n, g))
SP = Y.sprite; CX = Y.SAFE_CX; INK = Y.INK
def big(b, s, xy, size, col, font=Y.BIG): ImageDraw.Draw(b).text(xy, s, font=Y.F(font, size), fill=col, anchor='mm')
def title(b, parts, y, cx=CX): Y.mixed_title(ImageDraw.Draw(b), parts, y, cx=cx)
def solid_pill(img, s, y, col, t, t0, size=62, cx=CX, fg=Y.DARK):
    a = min(1, (t - t0) / 0.35); sc = (0.3 + 0.7 * Y.back(a)) * (1 + 0.025 * math.sin((t - t0) * 3.2))
    sz = max(8, int(size * sc)); d = ImageDraw.Draw(img); f = Y.F(Y.COND, sz); tw = d.textlength(s, font=f); h = sz * 0.8
    d.rounded_rectangle((cx - tw / 2 - 26 * sc, y - h, cx + tw / 2 + 26 * sc, y + h), radius=int(h), fill=col)
    d.text((cx, y), s, font=f, fill=fg, anchor='mm')

# ---------- S1 POSTER: il mito barrato ----------
def s1(t):
    img = Y.poster_bg(t)
    img = SP(img, lambda b: big(b, 'RADDOPPIARE', (CX, 470), 140, INK), t, -0.4, enter='drop', idle='float', seed=1)
    img = SP(img, lambda b: big(b, 'IL CONTO', (CX, 650), 140, INK), t, -0.3, enter='drop', idle='float', seed=2)
    img = SP(img, lambda b: title(b, [('in', 'serif', 92, INK), ('UN MESE?', 'big', 140, Y.GOLDK)], 840), t, -0.2, enter='rise', idle='float', seed=3)
    d = ImageDraw.Draw(img)
    if t > T(8): Y.stroke(d, [(130, 600), (890, 520)], Y.ease((t - T(8)) / 0.3), Y.RED, 16, seed=4); Y.stroke(d, [(140, 810), (880, 740)], Y.ease((t - T(8) - 0.15) / 0.3), Y.RED, 16, seed=5)
    if t > T(6): img = SP(img, lambda b: title(b, [('facciamo i', 'serif', 80, INK), ('CONTI VERI', 'big', 120, Y.RED)], 1120), t, T(6), enter='stamp', idle='wobble', seed=6, dur=0.3, amp=0.4)
    img = Y.camera(img, t, 0, punches=[T(2), T(5), T(8), T(9)], shakes=[T(8)])
    return Y.color_flash(img, t, [T(8)], Y.RED, 0.14, 0.28), False
ev(0, 'boom', 0.6); ev(0.05, 'whoosh', 0.5); ev(0.2, 'pop'); ev(0.3, 'pop_hi', 0.5); ev(T(5), 'pop', 0.5); ev(T(6), 'stamp', 0.7); ev(T(8), 'swipe', 0.7); ev(T(8) + 0.15, 'glitch', 0.4); ev(T(9), 'pop_hi', 0.5)

# ---------- S2 NOTTE: quanto rischio ----------
def s2(t):
    img = Y.night_bg(t); img = Y.light_beams(img, t); img = Y.dust(img, t, 45, 7, Y.GOLD, 50); img = Y.spotlight(img, CX, 60, 1000, 600, 55)
    img = SP(img, lambda b: title(b, [('ti faccio vedere', 'serif', 80, Y.WHITE)], 520), t, T(10), enter='drop', idle='float', seed=7)
    img = SP(img, lambda b: title(b, [('quanto', 'serif', 90, Y.WHITE)], 700), t, T(13), enter='rise', idle='float', seed=8)
    if t > T(14): img = Y.letter_rise(img, 'RISCHIO', (CX, 880), 200, Y.GOLD, t, T(14))
    if t > T(15): img = SP(img, lambda b: title(b, [('serve', 'serif', 80, Y.WHITE), ('DAVVERO', 'big', 120, Y.WHITE)], 1080), t, T(15), enter='pop', idle='float', seed=9)
    img = Y.camera(img, t, CUTS[1], punches=[T(14), T(16)], shakes=[T(14)])
    return Y.color_flash(img, t, [T(14)], Y.GOLD, 0.14, 0.28), True
ev(CUTS[1], 'swipe', 0.7); ev(T(10), 'pop', 0.5); ev(T(13), 'pop'); ev(T(14), 'swoosh_up', 0.6); ev(T(14) + 0.3, 'boom', 0.4); ev(T(16), 'pop_hi')

# ---------- S3 TERMINALE: 20 operazioni ----------
def s3(t):
    img = Y.term_bg(); img = Y.light_sweep(img, t + 0.6, 3.4, 200, 30); img = Y.dust(img, t, 20, 11, Y.ICE, 25)
    solid_pill(img, 'ESEMPIO DIDATTICO', 330, Y.GOLD, t, T(17), 54)
    d = ImageDraw.Draw(img)
    if t > T(19): d.text((CX, 450), '20 OPERAZIONI IN UN MESE', font=Y.F(Y.BIG, 62), fill=Y.WHITE, anchor='mm')
    cs = 140; gx0 = CX - 2.5 * cs; gy0 = 530
    for i in range(20):
        r, c = divmod(i, 5); x, y = gx0 + c * cs, gy0 + r * cs
        green = i < 10; tt = T(24) + i * 0.07 if green else T(30) + (i - 10) * 0.07
        if t < T(19) + i * 0.03: continue
        on = t >= tt; col = (Y.GREEN if green else Y.RED) if on else (50, 52, 60)
        sc = 1 if not on else min(1, 0.6 + 0.4 * Y.back(min(1, (t - tt) / 0.25)))
        h = (cs - 18) / 2 * sc; cx, cy = x + cs / 2, y + cs / 2
        d.rounded_rectangle((cx - h, cy - h, cx + h, cy + h), radius=14, fill=col)
        if on: d.text((cx, cy), 'TP' if green else 'SL', font=Y.F(Y.BIG, 44), fill=Y.DARK, anchor='mm')
    if T(36) <= t < T(44): solid_pill(img, 'TAKE PROFIT = 2 × STOP LOSS', 1180, Y.GOLD, t, T(36), 52)
    if t >= T(44):
        d.text((CX, 1150), 'PER RADDOPPIARE: RISCHIO PER OPERAZIONE', font=Y.F(Y.COND, 46), fill=Y.MUTE, anchor='mm')
        if t > T(52): img = Y.big_counter(img, 10, (CX, 1320), 170, Y.RED, t, T(52), 0.7, '{:.0f}%', (90, 20, 20))
    img = Y.camera(img, t, CUTS[2], punches=[T(17), T(19), T(28), T(33), T(40), T(52), T(56)], shakes=[T(56)], push=0.035)
    img = Y.color_flash(img, t, [T(28)], Y.GREEN, 0.1, 0.2)
    return Y.color_flash(img, t, [T(33), T(56)], Y.RED, 0.12, 0.25), True
ev(CUTS[2], 'swipe'); ev(T(17), 'pop'); ev(T(19), 'click', 0.6); [ev(T(19) + i * 0.03, 'tick', 0.2) for i in range(0, 20, 2)]; [ev(T(24) + i * 0.07, 'pop_hi', 0.3) for i in range(10)]; [ev(T(30) + i * 0.07, 'pop', 0.3) for i in range(10)]
ev(T(36), 'ding', 0.6); ev(T(40), 'pop_hi', 0.5); ev(T(44), 'swipe', 0.5); ev(T(52), 'riser', 0.3); [ev(T(52) + k * 0.07, 'tick', 0.35) for k in range(10)]; ev(T(56), 'stamp', 0.6)

# ---------- S4 NERO-ROSSO: loop tre stop ----------
def s4(t):
    img = Y.red_silhouette_bg(t)
    img = SP(img, lambda b: title(b, [('sembra', 'serif', 90, Y.WHITE), ('FATTIBILE', 'big', 120, Y.WHITE)], 460), t, T(57), enter='drop', idle='float', seed=10)
    img = SP(img, lambda b: title(b, [('ma guarda cosa succede con', 'serif', 64, Y.WHITE)], 640), t, T(59), enter='rise', idle='float', seed=11)
    d = ImageDraw.Draw(img)
    for k in range(3):
        tt = T(64) + k * 0.25
        if t > tt:
            x = CX - 230 + k * 230; a = Y.ease((t - tt) / 0.25)
            Y.stroke(d, [(x - 70, 800), (x + 70, 940)], a, Y.RED, 18, seed=12 + k); Y.stroke(d, [(x + 70, 800), (x - 70, 940)], Y.ease((t - tt - 0.1) / 0.25), Y.RED, 18, seed=20 + k)
    img = SP(img, lambda b: Y.stamp(b, 'TRE STOP DI FILA', (CX, 1100), 104, Y.RED, -4), t, T(65), enter='stamp', idle='wobble', seed=13, dur=0.3, amp=0.4)
    img = Y.camera(img, t, CUTS[3], punches=[T(58), T(64), T(65), T(67)], shakes=[T(65), T(67)])
    return Y.color_flash(img, t, [T(65)], Y.RED, 0.18, 0.3), True
ev(CUTS[3], 'boom', 0.6); ev(T(57), 'pop'); ev(T(58), 'pop_hi', 0.5); ev(T(59), 'riser', 0.3); [ev(T(64) + k * 0.25, 'stamp', 0.5) for k in range(3)]; ev(T(65) + 0.1, 'glitch', 0.5); ev(T(67), 'boom', 0.4)

# ---------- S5 TERMINALE: il conto che scende ----------
BARS = [100, 90, 81, 72.9, 65.6, 59.0, 53.1, 47.8]
def s5(t):
    img = Y.term_bg(); img = Y.light_sweep(img, t + 1.6, 3.4, 200, 30)
    solid_pill(img, 'RISCHIO 10% A OPERAZIONE', 320, Y.RED, t, T(68), 50)
    d = ImageDraw.Draw(img); x0, x1, yb, yt = 150, 880, 1250, 560
    d.line([(x0, yb), (x1, yb)], fill=Y.MUTE, width=3)
    times = [T(68), T(76), T(77) + 0.2, T(78) + 0.3] + [T(89) + k * 0.25 for k in range(4)]
    bw = (x1 - x0) / len(BARS)
    for i, v in enumerate(BARS):
        if t < times[i]: continue
        a = Y.ease((t - times[i]) / 0.35); h = (yb - yt) * v / 100 * a; xc = x0 + bw * (i + 0.5)
        col = Y.GOLD if i == 0 else (Y.RED if i <= 3 else (150, 40, 36))
        d.rounded_rectangle((xc - bw * 0.36, yb - h, xc + bw * 0.36, yb), radius=8, fill=col)
        if a >= 1: d.text((xc, yb - h - 26), f'{v:.0f}', font=Y.F(Y.COND, 36), fill=Y.WHITE, anchor='mm')
        d.text((xc, yb + 34), 'conto' if i == 0 else f'stop {i}', font=Y.F(Y.COND, 28), fill=Y.MUTE, anchor='mm')
    if t > T(84): img = SP(img, lambda b: Y.glow_text(b, '-27%', (CX + 150, 520), 130, Y.RED, (90, 20, 20)), t, T(84), enter='stamp', idle='breathe', seed=14, dur=0.3) if t < T(89) else img
    if t > T(91): img = SP(img, lambda b: Y.stamp(b, 'PIÙ DELLA METÀ', (CX, 1380), 96, Y.RED, -4), t, T(92), enter='stamp', idle='wobble', seed=15, dur=0.3, amp=0.4)
    img = Y.camera(img, t, CUTS[4], punches=[T(70), T(76), T(78), T(84), T(89), T(94)], shakes=[T(84), T(94)], push=0.035)
    return Y.color_flash(img, t, [T(84), T(94)], Y.RED, 0.14, 0.28), True
ev(CUTS[4], 'whoosh', 0.6); ev(T(68), 'pop'); ev(T(68) + 0.2, 'click', 0.5); ev(T(76), 'alert', 0.4); ev(T(77) + 0.2, 'alert', 0.4); ev(T(78) + 0.3, 'alert', 0.5); ev(T(84), 'stamp', 0.7); ev(T(84) + 0.05, 'boom', 0.4)
[ev(T(89) + k * 0.25, 'alert', 0.35) for k in range(4)]; ev(T(92), 'stamp', 0.7); ev(T(94), 'glitch', 0.5)

# ---------- S6 RAGGI BLU: loop ----------
def s6(t):
    img = Y.sunburst_bg(t, col=(20, 50, 120), col2=(8, 14, 34)); img = Y.dust(img, t, 40, 5, Y.ICE, 40)
    img = SP(img, lambda b: title(b, [('tre stop di fila', 'serif', 80, Y.WHITE)], 520), t, T(95), enter='drop', idle='float', seed=16)
    img = SP(img, lambda b: title(b, [('capitano a', 'serif', 80, Y.WHITE), ('TUTTI', 'big', 150, Y.GOLD)], 720), t, T(100), enter='pop', idle='float', seed=17)
    if t > T(103): img = Y.letter_rise(img, 'COSA SI FA?', (CX, 1000), 140, Y.WHITE, t, T(103))
    img = Y.camera(img, t, CUTS[5], punches=[T(102), T(106)], shakes=[T(102)])
    return Y.color_flash(img, t, [T(102)], Y.GOLD, 0.14, 0.28), True
ev(CUTS[5], 'swoosh_up', 0.6); ev(T(95), 'pop', 0.5); ev(T(100), 'pop'); ev(T(102), 'boom', 0.5); ev(T(103), 'swoosh_up', 0.5); ev(T(106), 'pop_hi')

# ---------- S7 QUADERNO: la regola ----------
def s7(t):
    img = Y.grid_paper()
    img = SP(img, lambda b: title(b, [('si rischia', 'serif', 86, INK), ("L'1-2%", 'big', 140, Y.GREEN_K)], 360), t, T(107), enter='drop', idle='float', seed=18)
    img = SP(img, lambda b: title(b, [('per', 'serif', 60, INK), ('OPERAZIONE', 'big', 76, INK)], 500), t, T(115), enter='rise', idle='float', seed=19)
    d = ImageDraw.Draw(img)
    if t > T(117):
        Y.hand(d, 'tre stop di fila', (CX, 620), 56, INK, Y.ease((t - T(117)) / 0.4))
        y1, y2 = 760, 960
        Y.hand(d, 'rischio 10%', (330, y1), 56, Y.RED, 1, anchor='mm'); Y.hand(d, 'rischio 1%', (330, y2), 56, Y.GREEN_K, Y.ease((t - T(117)) / 0.4), anchor='mm')
        Y.stroke(d, [(480, y1), (480 + 300, y1)], 1, Y.RED, 30, seed=22); d.text((800, y1), '-27%', font=Y.F(Y.BIG, 70), fill=Y.RED, anchor='lm')
        if t > T(125):
            Y.stroke(d, [(480, y2), (480 + 300 * 0.11 * Y.ease((t - T(125)) / 0.4) + 2, y2)], 1, Y.GREEN_K, 30, seed=23)
            if t > T(127): d.text((540, y2), '-3%', font=Y.F(Y.BIG, 70), fill=Y.GREEN_K, anchor='lm')
    if t > T(130): img = SP(img, lambda b: title(b, [('il conto', 'serif', 70, INK), ('NON VOLA', 'big', 90, INK)], 1180), t, T(130), enter='rise', idle='float', seed=24)
    if t > T(134):
        img = SP(img, lambda b: Y.stamp(b, 'MA RESTA IN PIEDI', (CX, 1380), 90, Y.GREEN_K, -4), t, T(134), enter='stamp', idle='wobble', seed=25, dur=0.3, amp=0.4)
        d = ImageDraw.Draw(img); Y.icon(d, 'spunta', 170, 1380, 80, Y.ease((t - T(137)) / 0.35), Y.GREEN_K, 10, 3)
    img = Y.camera(img, t, CUTS[6], punches=[T(109), T(112), T(118), T(125), T(127), T(133), T(137)], shakes=[T(137)], push=0.04)
    return Y.color_flash(img, t, [T(112), T(137)], Y.GREEN, 0.1, 0.22), False
ev(CUTS[6], 'swipe', 0.6); ev(T(107), 'pop'); ev(T(109), 'ding', 0.6); ev(T(112), 'pop_hi', 0.5); ev(T(115), 'pop', 0.5); ev(T(117), 'click', 0.5); ev(T(120), 'alert', 0.4); ev(T(125), 'swoosh_up', 0.4); ev(T(127), 'ding', 0.6)
ev(T(130), 'pop'); ev(T(133), 'pop_hi', 0.5); ev(T(134), 'stamp', 0.7); ev(T(137), 'trin', 0.6)

# ---------- S8 NOTTE: firma + CTA ----------
CTA_T = [T(152), T(155), T(157), T(160)]
def s8(t):
    img = Y.night_bg(t); img = Y.dust(img, t, 50, 17, Y.GOLD, 55)
    if t < T(145):
        img = SP(img, lambda b: title(b, [('io ti mostro', 'serif', 90, Y.WHITE), ('TUTTO', 'big', 140, Y.GOLD)], 700), t, T(138), enter='drop', idle='float', seed=26)
        img = SP(img, lambda b: title(b, [('anche gli', 'serif', 90, Y.WHITE), ('STOP', 'big', 150, Y.RED)], 920), t, T(142), enter='stamp', idle='breathe', seed=27, dur=0.3)
        return Y.camera(img, t, CUTS[7], punches=[T(141), T(144)], shakes=[T(144)]), True
    img = SP(img, lambda b: Y.key_box(ImageDraw.Draw(b), 'SALVALO', (CX, 300), 70, Y.ease((t - T(145)) / 0.35)), t, T(145), enter='pop', idle='breathe', seed=28)
    img = SP(img, lambda b: title(b, [('se ti è stata', 'serif', 86, Y.WHITE), ('UTILE', 'big', 106, Y.GOLD)], 460), t, T(147), enter='drop', idle='float', seed=29)
    img = Y.cta_four(img, t, CTA_T, 'CHECKLIST', y0=660)
    return Y.camera(img, t, CUTS[7], punches=CTA_T, push=0.03), True
ev(CUTS[7], 'swoosh_up'); ev(T(138), 'pop'); ev(T(141), 'ding', 0.6); ev(T(142), 'stamp', 0.6); ev(T(144), 'boom', 0.4); ev(T(145), 'pop_hi'); ev(T(147), 'pop')
ev(CTA_T[0], 'pop'); ev(CTA_T[1], 'pop_hi'); ev(CTA_T[1] + 0.05, 'bubble', 0.6); ev(CTA_T[2], 'bubble'); ev(T(158), 'pop', 0.5); ev(CTA_T[3], 'swoosh_up'); ev(CTA_T[3] + 0.1, 'coin')

def outro(t):
    s = t - CUTS[-2]; img = Y.night_bg(t); img = Y.light_beams(img, t); img = Y.dust(img, t, 50, 19, Y.GOLD, 60)
    img = Y.pulse_rings(img, Y.W // 2, 700, s, Y.GOLD, 1.4, 3, 420)
    img = Y.logo_reveal(img, t, CUTS[-2] + 0.05, Y.W // 2, 700, 400)
    img = Y.telegram_cta(img, t, CUTS[-2] + 1.2, 1150, line='' if TIKTOK else 'CERCAMI SU TELEGRAM')
    img = Y.camera(img, t, CUTS[-2], punches=[CUTS[-2] + 0.6, CUTS[-2] + 1.75], shakes=[CUTS[-2] + 1.75], push=0.05)
    return Y.flash(img, t, [CUTS[-2]], 0.18), True
ev(CUTS[-2], 'boom', 0.8); ev(CUTS[-2] + 0.05, 'whoosh', 0.8); ev(CUTS[-2] + 0.6, 'trin', 0.8); ev(CUTS[-2] + 0.75, 'swoosh_up', 0.5)
ev(CUTS[-2] + 1.2, 'whoosh', 0.9); ev(CUTS[-2] + 1.45, 'pop'); ev(CUTS[-2] + 1.75, 'stamp', 0.7); ev(CUTS[-2] + 1.8, 'coin')
for c in CUTS[1:-1]: ev(c - 0.15, 'whoosh', 0.9)

SC = [s1, s2, s3, s4, s5, s6, s7, s8]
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
    img = Y.captions_pop(img, t, WORDS, G, KEYS, dark, end=CUTS[-3] - 0.05)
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
NAME = 'yardfx_fuffa2_raddoppiare'
if __name__ == '__main__':
    import subprocess
    m = sys.argv[1]
    if m == 'preview':
        Y.contact_sheet(frame, [float(x) for x in sys.argv[2:]], os.path.join(D, 'preview.png'), w=180)
    elif m == 'main':
        enc(os.path.join(D, 'main.mp4'), 0, int(CUTS[-2] * Y.FPS))
    elif m == 'outro':
        enc(os.path.join(D, 'outro_tt.mp4' if TIKTOK else 'outro_ig.mp4'), int(CUTS[-2] * Y.FPS), int(DUR * Y.FPS))
    elif m == 'mix':
        S.music_keys(os.path.join(D, 'base.wav'), DUR, 82)
        a = S.mix(os.path.join(D, 'audio.m4a'), DUR, voce=os.path.join(D, 'voce.mp3'), musica=os.path.join(D, 'base.wav'), eventi=EV, music_db=-17)
        for tag in ['ig', 'tt']:
            lst = os.path.join(D, f'list_{tag}.txt'); open(lst, 'w').write(f"file 'main.mp4'\nfile 'outro_{tag}.mp4'\n")
            subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-i', a, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'copy', '-shortest', '-movflags', '+faststart',
                            os.path.join(D, f'{NAME}_{"instagram" if tag == "ig" else "tiktok"}.mp4')], check=True)
        print('ok', DUR, len(EV))
