"""Fuffa vs realtà #1: il 90% di operazioni vinte non esiste — voce Speechify «salvatore» (accelerata 8%), esce mer 2/12/2026 ore 10.
Numeri veri di novembre (dal recap del 28/11, MT5): 45 operazioni, 32 vinte, 13 perse = 71%.
Ricetta FUFFA VS REALTÀ: Poster -> Terminale -> Notte -> Quaderno -> Terminale -> Notte.
S1 POSTER     T0   «vince il» / 90% (gigante, barrato in rosso sulla voce) · timbro TI STA MENTENDO · i miei NUMERI VERI
S2 TERMINALE  T17  NOVEMBRE · 45 operazioni · griglia 10x10 che si riempie: 71 caselle verdi · 32 VINTE / 13 PERSE · STOP DENTRO · 90% -> 71%
S3 NOTTE      T36  la PERCENTUALE da sola NON BASTA · bilancia: QUANTO GUADAGNI (piatto verde) / QUANTO PERDI (piatto rosso)
S4 QUADERNO   T53  esempio didattico a mano: 10 caselle, 5 verdi +200 e 5 rosse −100 · TOTALE +500 cerchiato
S5 TERMINALE  T74  LA REGOLA: barre STOP LOSS 1 / TAKE PROFIT 2 · IL DOPPIO · UNA VOLTA SU DUE · timbro MATEMATICA, NON UNA PROMESSA
S6 NOTTE      T98  frase-firma: io ti mostro TUTTO, anche gli STOP · scrivimi CHECKLIST in privato (notifica)
S7 NOTTE      T115 se ti è stata UTILE + 4 paletti (VERITÀ) · outro
Novità: mondo POSTER con il mito barrato, bilancia guadagno/perdita disegnata in luce."""
import sys, os, math, json, random
sys.path.insert(0, '/home/user/bot-telegram/contenuti/yardfx_video'); import yardfx as Y; import suoni as S
from PIL import Image, ImageDraw
D = os.path.dirname(os.path.abspath(__file__))
WORDS = json.load(open(os.path.join(D, 'words.json'))); G = Y.make_groups(WORDS)
T = lambda i: WORDS[i][1]
VEND = WORDS[-1][2]
KEYS = {6, 11, 16, 17, 18, 21, 24, 28, 32, 35, 38, 42, 45, 50, 54, 55, 60, 65, 70, 73, 75, 77, 80, 83, 86, 92, 94, 97, 101, 104, 106, 108, 114, 119, 120, 124, 126, 128}
CUTS = [0, T(17), T(36), T(53), T(74), T(98), T(115), VEND + 0.3]
OUT_LEN = 4.2; DUR = CUTS[-1] + OUT_LEN
TRANS = ['wipe', 'zoom', 'whip', 'blur', 'whip_v', 'zoom']
TD = 0.4; TIKTOK = os.environ.get('TIKTOK') == '1'
EV = []
def ev(t, n, g=1.0): EV.append((round(t, 3), n, g))
SP = Y.sprite
def big(b, s, xy, size, col, font=Y.BIG): ImageDraw.Draw(b).text(xy, s, font=Y.F(font, size), fill=col, anchor='mm')

# ---------- S1 POSTER: il mito barrato ----------
def s1(t):
    img = Y.poster_bg(t)
    img = Y.blur_in(img, lambda b: Y.mixed_title(ImageDraw.Draw(b), [('chi ti dice che', 'serif', 80, Y.INK)], 330), t, -0.4, 0.3, 'float', 1)
    img = Y.blur_in(img, lambda b: Y.mixed_title(ImageDraw.Draw(b), [('vince il', 'serif', 90, Y.INK)], 450), t, -0.3, 0.3, 'float', 2)
    img = SP(img, lambda b: big(b, '90%', (Y.W // 2, 640), 330, Y.INK), t, -0.3, enter='stamp', idle='breathe', seed=3, dur=0.3)
    d = ImageDraw.Draw(img)
    if t > T(9): Y.stroke(d, [(230, 720), (860, 560)], Y.ease((t - T(9)) / 0.35), Y.RED, 22, seed=4, amp=2)
    img = SP(img, lambda b: Y.mixed_title(ImageDraw.Draw(b), [('delle volte', 'serif', 80, Y.MUTE)], 860), t, T(7), enter='rise', idle='float', seed=5)
    img = SP(img, lambda b: Y.stamp(b, 'TI STA MENTENDO', (Y.W // 2, 1030), 110, Y.RED, -5), t, T(10), enter='stamp', idle='wobble', seed=6, dur=0.3, amp=0.4)
    img = SP(img, lambda b: Y.mixed_title(ImageDraw.Draw(b), [('i miei', 'serif', 80, Y.INK), ('NUMERI VERI', 'big', 110, Y.GOLDK)], 1260), t, T(14), enter='left', idle='float', seed=7)
    img = Y.camera(img, t, 0, punches=[T(9), T(11), T(16)], shakes=[T(11)])
    return Y.color_flash(img, t, [T(11)], Y.RED, 0.16, 0.3), False
ev(0, 'stamp', 0.7); ev(0.05, 'boom', 0.6); ev(T(7), 'swoosh_up', 0.4); ev(T(9), 'swipe', 0.7); ev(T(10), 'stamp'); ev(T(10) + 0.05, 'glitch', 0.5); ev(T(14), 'swipe', 0.5); ev(T(16), 'ding', 0.6)

# ---------- S2 TERMINALE: novembre 45 operazioni, 71% ----------
def s2(t):
    img = Y.term_bg(); img = Y.light_sweep(img, t, 3.2, 200, 35); img = Y.dust(img, t, 30, 7, Y.ICE, 30)
    img = SP(img, lambda b: Y.mixed_title(ImageDraw.Draw(b), [('NOVEMBRE', 'big', 120, Y.WHITE)], 300), t, T(17), enter='drop', idle='float', seed=8)
    img = SP(img, lambda b: Y.mixed_title(ImageDraw.Draw(b), [('45', 'big', 110, Y.GOLD), ('operazioni', 'serif', 80, Y.MUTE)], 420), t, T(18), enter='pop', idle='float', seed=9)
    def wf(b):
        d = ImageDraw.Draw(b); Y.waffle(d, 71, (190, 480, 890, 1180), t, T(20), 2.4, Y.GREEN, (110, 40, 38), label=None); return b
    if t > T(20): img = SP(img, wf, t, T(20), enter='rise', idle='float', seed=10, amp=0.3)
    d = ImageDraw.Draw(img)
    if t > T(21): d.text((300, 1250), '32 VINTE', font=Y.F(Y.BIG, 70), fill=Y.GREEN, anchor='mm')
    if t > T(24): d.text((780, 1250), '13 PERSE', font=Y.F(Y.BIG, 70), fill=Y.RED, anchor='mm')
    if t > T(28) and t < T(30): img = SP(img, lambda b: Y.key_box(ImageDraw.Draw(b), 'TUTTI GLI STOP DENTRO', (Y.W // 2, 1360), 56, Y.ease((t - T(28)) / 0.3)), t, T(28), enter='pop', idle='breathe', seed=11)
    if t > T(30):
        img = Y.pulse_rings(img, Y.W // 2, 830, t - T(32), Y.GREEN, 1.2, 2, 380)
        img = SP(img, lambda b: Y.glow_text(b, '71%', (Y.W // 2, 830), 260, Y.WHITE, (30, 90, 50)), t, T(32), enter='stamp', idle='breathe', seed=12, dur=0.3)
    if t > T(33): img = SP(img, lambda b: Y.mixed_title(ImageDraw.Draw(b), [('non il', 'serif', 70, Y.MUTE), ('90%', 'big', 90, Y.RED)], 1380), t, T(33), enter='pop', idle='wobble', seed=13, amp=0.4)
    d = ImageDraw.Draw(img)
    if t > T(35): Y.stroke(d, [(560, 1360), (720, 1320)], Y.ease((t - T(35)) / 0.3), Y.RED, 9, seed=14)
    img = Y.camera(img, t, CUTS[1], punches=[T(18), T(21), T(24), T(28), T(32), T(35)], shakes=[T(32)])
    img = Y.color_flash(img, t, [T(21), T(32)], Y.GREEN, 0.13, 0.3)
    return Y.color_flash(img, t, [T(24), T(35)], Y.RED, 0.12, 0.25), True
ev(CUTS[1], 'swipe'); ev(T(17), 'pop'); ev(T(18), 'pop_hi'); [ev(T(20) + k * 0.1, 'tick', 0.3) for k in range(20)]; ev(T(21), 'ding', 0.6); ev(T(24), 'alert', 0.5)
ev(T(28), 'pop'); ev(T(32), 'boom', 0.7); ev(T(32) + 0.05, 'trin', 0.5); ev(T(33), 'pop_hi'); ev(T(35), 'swipe', 0.6)

# ---------- S3 NOTTE: la percentuale non basta (bilancia) ----------
def s3(t):
    img = Y.night_bg(t); img = Y.light_beams(img, t); img = Y.dust(img, t, 45, 13, Y.GOLD, 40)
    img = SP(img, lambda b: Y.mixed_title(ImageDraw.Draw(b), [('la', 'serif', 80, Y.MUTE), ('PERCENTUALE', 'big', 110, Y.WHITE)], 340), t, T(36), enter='drop', idle='float', seed=15)
    img = SP(img, lambda b: Y.stamp(b, 'NON BASTA', (Y.W // 2, 480), 100, Y.RED, -4), t, T(41), enter='stamp', idle='wobble', seed=16, dur=0.3, amp=0.4)
    d = ImageDraw.Draw(img)
    if t > T(43):
        a = Y.ease((t - T(43)) / 0.5); tilt = 60 * Y.ease((t - T(49)) / 0.8) * math.cos(t * 0) if t > T(49) else 25 * math.sin(t * 2)
        cx, cy = Y.W // 2, 760; d.line([(cx, cy), (cx, 1160)], fill=Y.GOLD, width=8); d.polygon([(cx - 70, 1180), (cx + 70, 1180), (cx, 1120)], fill=Y.GOLD)
        lx, ly = cx - 300 * a, cy + tilt * a; rx, ry = cx + 300 * a, cy - tilt * a
        img = Y.pulse_rings(img, cx, cy, t, Y.GOLD, 1.4, 2, 120, 3); d = ImageDraw.Draw(img)
        d.line([(lx, ly), (rx, ry)], fill=Y.GOLD, width=10); d.ellipse((cx - 18, cy - 18, cx + 18, cy + 18), fill=Y.WHITE)
        for (px, py, col, t0) in [(lx, ly, Y.GREEN, T(45)), (rx, ry, Y.RED, T(50))]:
            if t > t0:
                d.line([(px - 90, py + 150), (px, py), (px + 90, py + 150)], fill=col, width=4)
                d.chord((px - 130, py + 100, px + 130, py + 220), 0, 180, fill=col)
    if t > T(45): img = SP(img, lambda b: Y.mixed_title(ImageDraw.Draw(b), [('quanto', 'serif', 64, Y.MUTE), ('GUADAGNI', 'big', 80, Y.GREEN)], 1290, cx=290), t, T(45), enter='left', idle='float', seed=17)
    if t > T(50): img = SP(img, lambda b: Y.mixed_title(ImageDraw.Draw(b), [('quanto', 'serif', 64, Y.MUTE), ('PERDI', 'big', 80, Y.RED)], 1290, cx=800), t, T(50), enter='right', idle='float', seed=18)
    img = Y.camera(img, t, CUTS[2], punches=[T(38), T(41), T(45), T(50)], shakes=[T(41)])
    img = Y.color_flash(img, t, [T(45)], Y.GREEN, 0.12, 0.25)
    return Y.color_flash(img, t, [T(41), T(50)], Y.RED, 0.12, 0.25), True
ev(CUTS[2], 'whoosh', 0.7); ev(T(36), 'pop'); ev(T(41), 'stamp'); ev(T(43), 'swoosh_up', 0.6); ev(T(43) + 0.1, 'click', 0.5); ev(T(45), 'coin', 0.7); ev(T(47), 'pop', 0.5); ev(T(50), 'boom', 0.5); ev(T(52), 'pop', 0.5)

# ---------- S4 QUADERNO: l'esempio didattico ----------
def s4(t):
    img = Y.grid_paper()
    img = SP(img, lambda b: Y.hand(ImageDraw.Draw(b), 'esempio didattico', (Y.W // 2, 300), 80, Y.GOLDK, Y.ease((t - T(53)) / 0.6)), t, T(53), enter='none', idle='float', seed=19)
    img = SP(img, lambda b: Y.mixed_title(ImageDraw.Draw(b), [('10', 'big', 120, Y.INK), ('operazioni', 'serif', 80, Y.INK)], 470), t, T(55), enter='drop', idle='float', seed=20)
    d = ImageDraw.Draw(img)
    for i in range(10):
        if t < T(55) + i * 0.08: continue
        r, c = divmod(i, 5); x = 150 + c * 180; y = 560 + r * 230
        col = None
        if i < 5 and t > T(58) + i * 0.1: col = Y.GREEN_K
        if i >= 5 and t > T(67) + (i - 5) * 0.1: col = Y.RED
        Y.stroke(d, [(x, y), (x + 150, y), (x + 150, y + 150), (x, y + 150), (x, y)], 1, Y.INK, 5, seed=60 + i, amp=1.2)
        if col: d.rectangle((x + 12, y + 12, x + 138, y + 138), fill=col)
        if i < 5 and t > T(64): d.text((x + 75, y + 75), '+200', font=Y.F(Y.BIG, 50), fill=Y.WHITE, anchor='mm')
        if i >= 5 and t > T(69): d.text((x + 75, y + 75), '−100', font=Y.F(Y.BIG, 50), fill=Y.WHITE, anchor='mm')
    if t > T(58): Y.hand(d, 'ne vinci solo 5', (Y.W // 2, 1000), 62, Y.GREEN_K, Y.ease((t - T(58)) / 0.6))
    if t > T(71):
        img = SP(img, lambda b: Y.mixed_title(ImageDraw.Draw(b), [('totale', 'serif', 90, Y.INK), ('+500', 'big', 170, Y.GREEN_K)], 1260), t, T(71), enter='stamp', idle='breathe', seed=21, dur=0.3)
        d = ImageDraw.Draw(img); Y.circle(d, Y.W // 2 + 110, 1200, 190, 110, Y.ease((t - T(73)) / 0.5), Y.GREEN_K, 7, 22)
    img = Y.camera(img, t, CUTS[3], punches=[T(55), T(60), T(65), T(70), T(73)], shakes=[T(73)], push=0.04)
    return Y.color_flash(img, t, [T(73)], Y.GREEN, 0.14, 0.25), False
ev(CUTS[3], 'whoosh', 0.7); ev(T(53), 'click', 0.6); ev(T(55), 'pop'); [ev(T(55) + i * 0.08, 'tick', 0.35) for i in range(10)]; [ev(T(58) + i * 0.1, 'pop_hi', 0.4) for i in range(5)]
ev(T(64), 'coin', 0.6); [ev(T(67) + i * 0.1, 'pop', 0.4) for i in range(5)]; ev(T(69), 'alert', 0.4); ev(T(71), 'stamp', 0.7); ev(T(73), 'trin', 0.7)

# ---------- S5 TERMINALE: la regola ----------
def s5(t):
    img = Y.term_bg(); img = Y.light_sweep(img, t + 0.7, 3.2, 200, 30); img = Y.dust(img, t, 25, 17, Y.ICE, 30)
    img = SP(img, lambda b: Y.mixed_title(ImageDraw.Draw(b), [('la', 'serif', 90, Y.MUTE), ('REGOLA', 'big', 130, Y.GOLD)], 340), t, T(74), enter='drop', idle='float', seed=23)
    def bars(b):
        d = ImageDraw.Draw(b)
        for i, (lab, v, col, t0, txt) in enumerate([('TAKE PROFIT', 2, Y.GREEN, T(76), '2'), ('STOP LOSS', 1, Y.RED, T(82), '1')]):
            a = Y.ease((t - t0) / 0.5)
            if a <= 0: continue
            y = 560 + i * 190; d.rounded_rectangle((70, y - 75, 1010, y + 75), radius=22, fill=Y.CARD, outline=Y.CARD_LINE, width=2)
            d.text((110, y), lab, font=Y.F(Y.COND, 54), fill=Y.WHITE, anchor='lm')
            d.rounded_rectangle((470, y - 36, 470 + 220 * v * a, y + 36), radius=14, fill=col)
            if a >= 1: d.text((470 + 220 * v + 30, y), txt, font=Y.F(Y.BIG, 84), fill=col, anchor='lm')
        return b
    img = SP(img, bars, t, T(76), enter='none', idle='float', seed=24, amp=0.3)
    img = SP(img, lambda b: Y.key_box(ImageDraw.Draw(b), 'ALMENO IL DOPPIO', (Y.W // 2, 920), 66, Y.ease((t - T(78)) / 0.35)), t, T(78), enter='pop', idle='breathe', seed=25)
    img = SP(img, lambda b: Y.mixed_title(ImageDraw.Draw(b), [('guadagni anche vincendo', 'serif', 66, Y.MUTE)], 1080), t, T(86), enter='rise', idle='float', seed=26)
    img = SP(img, lambda b: big(b, 'UNA VOLTA SU DUE', (Y.W // 2, 1180), 100, Y.WHITE), t, T(89), enter='pop', idle='breathe', seed=27)
    img = SP(img, lambda b: Y.stamp(b, 'MATEMATICA, NON UNA PROMESSA', (Y.W // 2, 1360), 62, Y.GOLD, -4), t, T(94), enter='stamp', idle='wobble', seed=28, dur=0.3, amp=0.4)
    img = Y.camera(img, t, CUTS[4], punches=[T(75), T(77), T(80), T(83), T(89), T(94)], shakes=[T(94)])
    img = Y.color_flash(img, t, [T(77), T(92)], Y.GREEN, 0.12, 0.25)
    return Y.color_flash(img, t, [T(94)], Y.GOLD, 0.15, 0.3), True
ev(CUTS[4], 'swipe'); ev(T(74), 'pop'); ev(T(76), 'swoosh_up', 0.6); ev(T(77), 'coin', 0.6); ev(T(78), 'pop_hi'); ev(T(80), 'ding', 0.6); ev(T(82), 'swoosh_up', 0.5); ev(T(83), 'alert', 0.5)
ev(T(86), 'whoosh', 0.5); ev(T(89), 'pop'); ev(T(92), 'ding', 0.6); ev(T(94), 'stamp'); ev(T(97), 'boom', 0.4)

# ---------- S6 NOTTE: frase-firma e CHECKLIST ----------
def s6(t):
    img = Y.night_bg(t); img = Y.light_beams(img, t); img = Y.dust(img, t, 50, 19, Y.GOLD, 50)
    img = Y.spotlight(img, Y.W // 2, 60, 1100, 560, 50)
    img = Y.blur_in(img, lambda b: Y.mixed_title(ImageDraw.Draw(b), [('io ti mostro', 'serif', 96, Y.WHITE)], 360), t, T(98), 0.35, 'float', 29)
    img = SP(img, lambda b: Y.glow_text(b, 'TUTTO', (Y.W // 2, 520), 200, Y.GOLD, (130, 90, 20)), t, T(101), enter='stamp', idle='breathe', seed=30, dur=0.3)
    img = SP(img, lambda b: Y.mixed_title(ImageDraw.Draw(b), [('anche gli', 'serif', 80, Y.MUTE), ('STOP', 'big', 120, Y.RED)], 740), t, T(102), enter='rise', idle='float', seed=31)
    img = SP(img, lambda b: Y.mixed_title(ImageDraw.Draw(b), [('scrivimi', 'serif', 80, Y.WHITE), ('CHECKLIST', 'big', 110, Y.GOLD)], 960), t, T(105), enter='left', idle='float', seed=32)
    img = Y.notification(img, 'Messaggi', '@yard.fx', 'CHECKLIST', 1060, (t - T(107)) / 0.4, Y.GOLD)
    img = SP(img, lambda b: Y.mixed_title(ImageDraw.Draw(b), [('le mie', 'serif', 70, Y.MUTE), ('REGOLE', 'big', 100, Y.WHITE)], 1380), t, T(112), enter='pop', idle='float', seed=33)
    img = Y.camera(img, t, CUTS[5], punches=[T(101), T(104), T(106), T(114)], shakes=[T(101)])
    img = Y.color_flash(img, t, [T(101), T(106)], Y.GOLD, 0.15, 0.3)
    return Y.color_flash(img, t, [T(104)], Y.RED, 0.12, 0.25), True
ev(CUTS[5], 'swoosh_up', 0.6); ev(T(98), 'whoosh', 0.4); ev(T(101), 'boom', 0.7); ev(T(101), 'ding', 0.5); ev(T(102), 'swoosh_up', 0.4); ev(T(104), 'stamp', 0.6); ev(T(105), 'swipe', 0.5); ev(T(107), 'bubble'); ev(T(112), 'pop'); ev(T(114), 'pop_hi', 0.5)

# ---------- S7 CTA ----------
CTA_T = [T(120), T(123), T(125), T(128)]
def s7(t):
    img = Y.night_bg(t); img = Y.dust(img, t, 50, 17, Y.GOLD, 55)
    img = SP(img, lambda b: Y.mixed_title(ImageDraw.Draw(b), [('se ti è stata', 'serif', 90, Y.WHITE), ('UTILE', 'big', 110, Y.GOLD)], 420), t, CUTS[6], enter='drop', idle='float', seed=34)
    img = Y.cta_four(img, t, CTA_T, 'VERITÀ', y0=640)
    return Y.camera(img, t, CUTS[6], punches=CTA_T, push=0.03), True
ev(CUTS[6], 'swoosh_up'); ev(T(119), 'pop'); ev(CTA_T[0], 'pop'); ev(CTA_T[1], 'pop_hi'); ev(CTA_T[1] + 0.05, 'bubble', 0.6); ev(CTA_T[2], 'bubble'); ev(T(126), 'pop', 0.5); ev(CTA_T[3], 'swoosh_up'); ev(CTA_T[3] + 0.1, 'coin')

def outro(t):
    s = t - CUTS[7]; img = Y.night_bg(t); img = Y.light_beams(img, t); img = Y.dust(img, t, 50, 19, Y.GOLD, 60)
    img = Y.pulse_rings(img, Y.W // 2, 700, s, Y.GOLD, 1.4, 3, 420)
    img = Y.logo_reveal(img, t, CUTS[7] + 0.05, Y.W // 2, 700, 400)
    img = Y.telegram_cta(img, t, CUTS[7] + 1.2, 1150, line='' if TIKTOK else 'CERCAMI SU TELEGRAM')
    img = Y.camera(img, t, CUTS[7], punches=[CUTS[7] + 0.6, CUTS[7] + 1.75], shakes=[CUTS[7] + 1.75], push=0.05)
    return Y.flash(img, t, [CUTS[7]], 0.18), True
ev(CUTS[7], 'boom', 0.8); ev(CUTS[7] + 0.05, 'whoosh', 0.8); ev(CUTS[7] + 0.6, 'trin', 0.8); ev(CUTS[7] + 0.75, 'swoosh_up', 0.5)
ev(CUTS[7] + 1.2, 'whoosh', 0.9); ev(CUTS[7] + 1.45, 'pop'); ev(CUTS[7] + 1.75, 'stamp', 0.7); ev(CUTS[7] + 1.8, 'coin')
for c in CUTS[1:-1]: ev(c - 0.15, 'whoosh', 0.9)

SC = [s1, s2, s3, s4, s5, s6, s7]
def scene(t):
    for i in range(len(SC)):
        if CUTS[i] <= t < CUTS[i + 1]: return SC[i](t)
    return outro(t)
def frame(t):
    img, dark = scene(t)
    for i, c in enumerate(CUTS[1:-1]):
        if c <= t < c + TD and i < len(TRANS):
            prev, _ = scene(c - 0.01); p = (t - c) / TD
            img = {'whip': lambda: Y.whip(prev, img, p, 1), 'whip_v': lambda: Y.whip_v(prev, img, p, 1), 'blur': lambda: Y.blur_cross(prev, img, p), 'zoom': lambda: Y.zoom_through(prev, img, p), 'wipe': lambda: Y.circle_wipe(prev, img, p)}[TRANS[i]]()
    img = Y.captions_pop(img, t, WORDS, G, KEYS, dark, end=CUTS[6] - 0.05)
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
NAME = 'yardfx_fuffa1_90percento'
if __name__ == '__main__':
    import subprocess
    m = sys.argv[1]
    if m == 'preview':
        Y.contact_sheet(frame, [float(x) for x in sys.argv[2:]], os.path.join(D, 'preview.png'), w=180)
    elif m == 'main':
        enc(os.path.join(D, 'main.mp4'), 0, int(CUTS[7] * Y.FPS))
    elif m == 'outro':
        enc(os.path.join(D, 'outro_tt.mp4' if TIKTOK else 'outro_ig.mp4'), int(CUTS[7] * Y.FPS), int(DUR * Y.FPS))
    elif m == 'mix':
        S.music(os.path.join(D, 'base.wav'), DUR, 96, 'positivo')
        a = S.mix(os.path.join(D, 'audio.m4a'), DUR, voce=os.path.join(D, 'voce.mp3'), musica=os.path.join(D, 'base.wav'), eventi=EV, music_db=-17)
        for tag in ['ig', 'tt']:
            lst = os.path.join(D, f'list_{tag}.txt'); open(lst, 'w').write(f"file 'main.mp4'\nfile 'outro_{tag}.mp4'\n")
            subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-i', a, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'copy', '-shortest', '-movflags', '+faststart',
                            os.path.join(D, f'{NAME}_{"instagram" if tag == "ig" else "tiktok"}.mp4')], check=True)
        print('ok', DUR, len(EV))
