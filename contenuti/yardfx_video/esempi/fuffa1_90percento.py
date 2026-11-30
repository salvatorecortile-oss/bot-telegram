"""Fuffa vs realtà #1: il 90% di operazioni vinte non esiste — voce Speechify «salvatore» (accelerata 8%), esce mer 2/12/2026 ore 10.
Numeri veri di novembre (report mensile ufficiale YardFX Elite, 1-30 nov): 44 operazioni, 27 vinte, 13 perse, 4 a break-even, win rate 67,5%, +5.778 pips.
Ricetta FUFFA VS REALTÀ: Poster -> Terminale -> Notte -> Quaderno -> Terminale -> Notte.
S1 POSTER     T0   «vince il» / 90% (gigante, barrato in rosso sulla voce) · timbro TI STA MENTENDO · i miei NUMERI VERI
S2 TERMINALE  T17  NOVEMBRE · 44 operazioni · griglia di 44 caselle: 27 verdi VINTE, 13 rosse PERSE, 4 grigie IN PARI · STOP DENTRO · 67,5% · non il 90%
S3 NOTTE      T40  la PERCENTUALE da sola NON BASTA · bilancia: QUANTO GUADAGNI (piatto verde) / QUANTO PERDI (piatto rosso)
S4 QUADERNO   T57  esempio didattico a mano: 10 caselle, 5 verdi +200 e 5 rosse −100 · TOTALE +500 cerchiato
S5 TERMINALE  T78  LA REGOLA: barre STOP LOSS 1 / TAKE PROFIT 2 · IL DOPPIO · UNA VOLTA SU DUE · timbro MATEMATICA, NON UNA PROMESSA
S6 NOTTE      T102  frase-firma: io ti mostro TUTTO, anche gli STOP · scrivimi CHECKLIST in privato (notifica)
S7 NOTTE      T119 se ti è stata UTILE + 4 paletti (VERITÀ) · outro
Novità: mondo POSTER con il mito barrato, bilancia guadagno/perdita disegnata in luce."""
import sys, os, math, json, random
sys.path.insert(0, '/home/user/bot-telegram/contenuti/yardfx_video'); import yardfx as Y; import suoni as S
from PIL import Image, ImageDraw
D = os.path.dirname(os.path.abspath(__file__))
WORDS = json.load(open(os.path.join(D, 'words.json'))); G = Y.make_groups(WORDS)
T = lambda i: WORDS[i][1]
VEND = WORDS[-1][2]
KEYS = {6, 11, 16, 17, 18, 21, 23, 27, 30, 33, 36, 39, 42, 46, 49, 54, 58, 59, 64, 69, 74, 77, 79, 81, 84, 87, 90, 96, 98, 101, 105, 108, 110, 112, 118, 123, 124, 128, 130, 132}
CUTS = [0, T(17), T(40), T(57), T(78), T(102), T(119), VEND + 0.3]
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

# ---------- S2 TERMINALE: novembre 44 operazioni, 67,5% ----------
def grid44(b, t):
    d = ImageDraw.Draw(b); cols, cs, g = 11, 76, 8; x0 = Y.W / 2 - (cols * cs + (cols - 1) * g) / 2; y0 = 520
    d.rounded_rectangle((x0 - 30, y0 - 30, x0 + cols * (cs + g) - g + 30, y0 + 4 * (cs + g) - g + 30), radius=24, fill=Y.CARD, outline=Y.CARD_LINE, width=3)
    for i in range(44):
        r, c = divmod(i, cols); x = x0 + c * (cs + g); y = y0 + r * (cs + g); on = Y.ease((t - T(18) - i * 0.012) / 0.25)
        col = (52, 54, 62)
        if i < 27 and t > T(20) + i * 0.02: col = Y.GREEN
        if 27 <= i < 40 and t > T(22) + (i - 27) * 0.04: col = Y.RED
        if i >= 40 and t > T(30) + (i - 40) * 0.08: col = (150, 152, 160)
        if on > 0:
            s = cs * (0.6 + 0.4 * on); cx, cy = x + cs / 2, y + cs / 2
            d.rounded_rectangle((cx - s / 2, cy - s / 2, cx + s / 2, cy + s / 2), radius=12, fill=col)
    return b
def s2(t):
    img = Y.term_bg(); img = Y.light_sweep(img, t, 3.2, 200, 35); img = Y.dust(img, t, 30, 7, Y.ICE, 30)
    img = SP(img, lambda b: Y.mixed_title(ImageDraw.Draw(b), [('NOVEMBRE', 'big', 120, Y.WHITE)], 300), t, T(17), enter='drop', idle='float', seed=8)
    img = SP(img, lambda b: Y.mixed_title(ImageDraw.Draw(b), [('44', 'big', 110, Y.GOLD), ('operazioni', 'serif', 80, Y.MUTE)], 420), t, T(18), enter='pop', idle='float', seed=9)
    img = SP(img, lambda b: grid44(b, t), t, T(18), enter='rise', idle='float', seed=10, amp=0.3)
    d = ImageDraw.Draw(img)
    if t > T(20): d.text((200, 950), '27 VINTE', font=Y.F(Y.BIG, 64), fill=Y.GREEN, anchor='mm')
    if t > T(22): d.text((540, 950), '13 PERSE', font=Y.F(Y.BIG, 64), fill=Y.RED, anchor='mm')
    if t > T(30): d.text((880, 950), '4 IN PARI', font=Y.F(Y.BIG, 64), fill=(190, 192, 200), anchor='mm')
    if t > T(27) and t < T(34): img = SP(img, lambda b: Y.key_box(ImageDraw.Draw(b), 'TUTTI GLI STOP DENTRO', (Y.W // 2, 1080), 56, Y.ease((t - T(27)) / 0.3)), t, T(27), enter='pop', idle='breathe', seed=11)
    if t > T(34):
        img = SP(img, lambda b: Y.mixed_title(ImageDraw.Draw(b), [('vincenti', 'serif', 80, Y.MUTE)], 1070), t, T(34), enter='rise', idle='float', seed=15)
        if t > T(36): img = Y.pulse_rings(img, Y.W // 2, 1230, t - T(36), Y.GREEN, 1.2, 2, 330)
        img = SP(img, lambda b: Y.glow_text(b, '67,5%', (Y.W // 2, 1230), 190, Y.WHITE, (30, 90, 50)), t, T(36), enter='stamp', idle='breathe', seed=12, dur=0.3)
    if t > T(37): img = SP(img, lambda b: Y.mixed_title(ImageDraw.Draw(b), [('non il', 'serif', 70, Y.MUTE), ('90%', 'big', 90, Y.RED)], 1400), t, T(37), enter='pop', idle='wobble', seed=13, amp=0.4)
    d = ImageDraw.Draw(img)
    if t > T(39): Y.stroke(d, [(560, 1400), (720, 1360)], Y.ease((t - T(39)) / 0.3), Y.RED, 9, seed=14)
    img = Y.camera(img, t, CUTS[1], punches=[T(18), T(21), T(23), T(27), T(30), T(36), T(39)], shakes=[T(36)])
    img = Y.color_flash(img, t, [T(21), T(36)], Y.GREEN, 0.13, 0.3)
    return Y.color_flash(img, t, [T(23), T(39)], Y.RED, 0.12, 0.25), True
ev(CUTS[1], 'swipe'); ev(T(17), 'pop'); ev(T(18), 'pop_hi'); [ev(T(18) + k * 0.06, 'tick', 0.3) for k in range(12)]; ev(T(21), 'ding', 0.6); ev(T(23), 'alert', 0.5)
ev(T(27), 'pop'); ev(T(30), 'click', 0.6); ev(T(34), 'swoosh_up', 0.4); ev(T(36), 'boom', 0.7); ev(T(36) + 0.05, 'trin', 0.5); ev(T(37), 'pop_hi'); ev(T(39), 'swipe', 0.6)

# ---------- S3 NOTTE: la percentuale non basta (bilancia) ----------
def s3(t):
    img = Y.night_bg(t); img = Y.light_beams(img, t); img = Y.dust(img, t, 45, 13, Y.GOLD, 40)
    img = SP(img, lambda b: Y.mixed_title(ImageDraw.Draw(b), [('la', 'serif', 80, Y.MUTE), ('PERCENTUALE', 'big', 110, Y.WHITE)], 340), t, T(40), enter='drop', idle='float', seed=15)
    img = SP(img, lambda b: Y.stamp(b, 'NON BASTA', (Y.W // 2, 480), 100, Y.RED, -4), t, T(45), enter='stamp', idle='wobble', seed=16, dur=0.3, amp=0.4)
    d = ImageDraw.Draw(img)
    if t > T(47):
        a = Y.ease((t - T(47)) / 0.5); tilt = 60 * Y.ease((t - T(53)) / 0.8) * math.cos(t * 0) if t > T(53) else 25 * math.sin(t * 2)
        cx, cy = Y.W // 2, 760; d.line([(cx, cy), (cx, 1160)], fill=Y.GOLD, width=8); d.polygon([(cx - 70, 1180), (cx + 70, 1180), (cx, 1120)], fill=Y.GOLD)
        lx, ly = cx - 300 * a, cy + tilt * a; rx, ry = cx + 300 * a, cy - tilt * a
        img = Y.pulse_rings(img, cx, cy, t, Y.GOLD, 1.4, 2, 120, 3); d = ImageDraw.Draw(img)
        d.line([(lx, ly), (rx, ry)], fill=Y.GOLD, width=10); d.ellipse((cx - 18, cy - 18, cx + 18, cy + 18), fill=Y.WHITE)
        for (px, py, col, t0) in [(lx, ly, Y.GREEN, T(49)), (rx, ry, Y.RED, T(54))]:
            if t > t0:
                d.line([(px - 90, py + 150), (px, py), (px + 90, py + 150)], fill=col, width=4)
                d.chord((px - 130, py + 100, px + 130, py + 220), 0, 180, fill=col)
    if t > T(49): img = SP(img, lambda b: Y.mixed_title(ImageDraw.Draw(b), [('quanto', 'serif', 64, Y.MUTE), ('GUADAGNI', 'big', 80, Y.GREEN)], 1290, cx=290), t, T(49), enter='left', idle='float', seed=17)
    if t > T(54): img = SP(img, lambda b: Y.mixed_title(ImageDraw.Draw(b), [('quanto', 'serif', 64, Y.MUTE), ('PERDI', 'big', 80, Y.RED)], 1290, cx=800), t, T(54), enter='right', idle='float', seed=18)
    img = Y.camera(img, t, CUTS[2], punches=[T(42), T(45), T(49), T(54)], shakes=[T(45)])
    img = Y.color_flash(img, t, [T(49)], Y.GREEN, 0.12, 0.25)
    return Y.color_flash(img, t, [T(45), T(54)], Y.RED, 0.12, 0.25), True
ev(CUTS[2], 'whoosh', 0.7); ev(T(40), 'pop'); ev(T(45), 'stamp'); ev(T(47), 'swoosh_up', 0.6); ev(T(47) + 0.1, 'click', 0.5); ev(T(49), 'coin', 0.7); ev(T(51), 'pop', 0.5); ev(T(54), 'boom', 0.5); ev(T(56), 'pop', 0.5)

# ---------- S4 QUADERNO: l'esempio didattico ----------
def s4(t):
    img = Y.grid_paper()
    img = SP(img, lambda b: Y.hand(ImageDraw.Draw(b), 'esempio didattico', (Y.W // 2, 300), 80, Y.GOLDK, Y.ease((t - T(57)) / 0.6)), t, T(57), enter='none', idle='float', seed=19)
    img = SP(img, lambda b: Y.mixed_title(ImageDraw.Draw(b), [('10', 'big', 120, Y.INK), ('operazioni', 'serif', 80, Y.INK)], 470), t, T(59), enter='drop', idle='float', seed=20)
    d = ImageDraw.Draw(img)
    for i in range(10):
        if t < T(59) + i * 0.08: continue
        r, c = divmod(i, 5); x = 150 + c * 180; y = 560 + r * 230
        col = None
        if i < 5 and t > T(62) + i * 0.1: col = Y.GREEN_K
        if i >= 5 and t > T(71) + (i - 5) * 0.1: col = Y.RED
        Y.stroke(d, [(x, y), (x + 150, y), (x + 150, y + 150), (x, y + 150), (x, y)], 1, Y.INK, 5, seed=60 + i, amp=1.2)
        if col: d.rectangle((x + 12, y + 12, x + 138, y + 138), fill=col)
        if i < 5 and t > T(68): d.text((x + 75, y + 75), '+200', font=Y.F(Y.BIG, 50), fill=Y.WHITE, anchor='mm')
        if i >= 5 and t > T(73): d.text((x + 75, y + 75), '−100', font=Y.F(Y.BIG, 50), fill=Y.WHITE, anchor='mm')
    if t > T(62): Y.hand(d, 'ne vinci solo 5', (Y.W // 2, 1000), 62, Y.GREEN_K, Y.ease((t - T(62)) / 0.6))
    if t > T(75):
        img = SP(img, lambda b: Y.mixed_title(ImageDraw.Draw(b), [('totale', 'serif', 90, Y.INK), ('+500', 'big', 170, Y.GREEN_K)], 1260), t, T(75), enter='stamp', idle='breathe', seed=21, dur=0.3)
        d = ImageDraw.Draw(img); Y.circle(d, Y.W // 2 + 110, 1200, 190, 110, Y.ease((t - T(77)) / 0.5), Y.GREEN_K, 7, 22)
    img = Y.camera(img, t, CUTS[3], punches=[T(59), T(64), T(69), T(74), T(77)], shakes=[T(77)], push=0.04)
    return Y.color_flash(img, t, [T(77)], Y.GREEN, 0.14, 0.25), False
ev(CUTS[3], 'whoosh', 0.7); ev(T(57), 'click', 0.6); ev(T(59), 'pop'); [ev(T(59) + i * 0.08, 'tick', 0.35) for i in range(10)]; [ev(T(62) + i * 0.1, 'pop_hi', 0.4) for i in range(5)]
ev(T(68), 'coin', 0.6); [ev(T(71) + i * 0.1, 'pop', 0.4) for i in range(5)]; ev(T(73), 'alert', 0.4); ev(T(75), 'stamp', 0.7); ev(T(77), 'trin', 0.7)

# ---------- S5 TERMINALE: la regola ----------
def s5(t):
    img = Y.term_bg(); img = Y.light_sweep(img, t + 0.7, 3.2, 200, 30); img = Y.dust(img, t, 25, 17, Y.ICE, 30)
    img = SP(img, lambda b: Y.mixed_title(ImageDraw.Draw(b), [('la', 'serif', 90, Y.MUTE), ('REGOLA', 'big', 130, Y.GOLD)], 340), t, T(78), enter='drop', idle='float', seed=23)
    def bars(b):
        d = ImageDraw.Draw(b)
        for i, (lab, v, col, t0, txt) in enumerate([('TAKE PROFIT', 2, Y.GREEN, T(80), '2'), ('STOP LOSS', 1, Y.RED, T(86), '1')]):
            a = Y.ease((t - t0) / 0.5)
            if a <= 0: continue
            y = 560 + i * 190; d.rounded_rectangle((70, y - 75, 1010, y + 75), radius=22, fill=Y.CARD, outline=Y.CARD_LINE, width=2)
            d.text((110, y), lab, font=Y.F(Y.COND, 54), fill=Y.WHITE, anchor='lm')
            d.rounded_rectangle((470, y - 36, 470 + 220 * v * a, y + 36), radius=14, fill=col)
            if a >= 1: d.text((470 + 220 * v + 30, y), txt, font=Y.F(Y.BIG, 84), fill=col, anchor='lm')
        return b
    img = SP(img, bars, t, T(80), enter='none', idle='float', seed=24, amp=0.3)
    img = SP(img, lambda b: Y.key_box(ImageDraw.Draw(b), 'ALMENO IL DOPPIO', (Y.W // 2, 920), 66, Y.ease((t - T(82)) / 0.35)), t, T(82), enter='pop', idle='breathe', seed=25)
    img = SP(img, lambda b: Y.mixed_title(ImageDraw.Draw(b), [('guadagni anche vincendo', 'serif', 66, Y.MUTE)], 1080), t, T(90), enter='rise', idle='float', seed=26)
    img = SP(img, lambda b: big(b, 'UNA VOLTA SU DUE', (Y.W // 2, 1180), 100, Y.WHITE), t, T(93), enter='pop', idle='breathe', seed=27)
    img = SP(img, lambda b: Y.stamp(b, 'MATEMATICA, NON UNA PROMESSA', (Y.W // 2, 1360), 62, Y.GOLD, -4), t, T(98), enter='stamp', idle='wobble', seed=28, dur=0.3, amp=0.4)
    img = Y.camera(img, t, CUTS[4], punches=[T(79), T(81), T(84), T(87), T(93), T(98)], shakes=[T(98)])
    img = Y.color_flash(img, t, [T(81), T(96)], Y.GREEN, 0.12, 0.25)
    return Y.color_flash(img, t, [T(98)], Y.GOLD, 0.15, 0.3), True
ev(CUTS[4], 'swipe'); ev(T(78), 'pop'); ev(T(80), 'swoosh_up', 0.6); ev(T(81), 'coin', 0.6); ev(T(82), 'pop_hi'); ev(T(84), 'ding', 0.6); ev(T(86), 'swoosh_up', 0.5); ev(T(87), 'alert', 0.5)
ev(T(90), 'whoosh', 0.5); ev(T(93), 'pop'); ev(T(96), 'ding', 0.6); ev(T(98), 'stamp'); ev(T(101), 'boom', 0.4)

# ---------- S6 NOTTE: frase-firma e CHECKLIST ----------
def s6(t):
    img = Y.night_bg(t); img = Y.light_beams(img, t); img = Y.dust(img, t, 50, 19, Y.GOLD, 50)
    img = Y.spotlight(img, Y.W // 2, 60, 1100, 560, 50)
    img = Y.blur_in(img, lambda b: Y.mixed_title(ImageDraw.Draw(b), [('io ti mostro', 'serif', 96, Y.WHITE)], 360), t, T(102), 0.35, 'float', 29)
    img = SP(img, lambda b: Y.glow_text(b, 'TUTTO', (Y.W // 2, 520), 200, Y.GOLD, (130, 90, 20)), t, T(105), enter='stamp', idle='breathe', seed=30, dur=0.3)
    img = SP(img, lambda b: Y.mixed_title(ImageDraw.Draw(b), [('anche gli', 'serif', 80, Y.MUTE), ('STOP', 'big', 120, Y.RED)], 740), t, T(106), enter='rise', idle='float', seed=31)
    img = SP(img, lambda b: Y.mixed_title(ImageDraw.Draw(b), [('scrivimi', 'serif', 80, Y.WHITE), ('CHECKLIST', 'big', 110, Y.GOLD)], 960), t, T(109), enter='left', idle='float', seed=32)
    img = Y.notification(img, 'Messaggi', '@yard.fx', 'CHECKLIST', 1060, (t - T(111)) / 0.4, Y.GOLD)
    img = SP(img, lambda b: Y.mixed_title(ImageDraw.Draw(b), [('le mie', 'serif', 70, Y.MUTE), ('REGOLE', 'big', 100, Y.WHITE)], 1380), t, T(116), enter='pop', idle='float', seed=33)
    img = Y.camera(img, t, CUTS[5], punches=[T(105), T(108), T(110), T(118)], shakes=[T(105)])
    img = Y.color_flash(img, t, [T(105), T(110)], Y.GOLD, 0.15, 0.3)
    return Y.color_flash(img, t, [T(108)], Y.RED, 0.12, 0.25), True
ev(CUTS[5], 'swoosh_up', 0.6); ev(T(102), 'whoosh', 0.4); ev(T(105), 'boom', 0.7); ev(T(105), 'ding', 0.5); ev(T(106), 'swoosh_up', 0.4); ev(T(108), 'stamp', 0.6); ev(T(109), 'swipe', 0.5); ev(T(111), 'bubble'); ev(T(116), 'pop'); ev(T(118), 'pop_hi', 0.5)

# ---------- S7 CTA ----------
CTA_T = [T(124), T(127), T(129), T(132)]
def s7(t):
    img = Y.night_bg(t); img = Y.dust(img, t, 50, 17, Y.GOLD, 55)
    img = SP(img, lambda b: Y.mixed_title(ImageDraw.Draw(b), [('se ti è stata', 'serif', 90, Y.WHITE), ('UTILE', 'big', 110, Y.GOLD)], 420), t, CUTS[6], enter='drop', idle='float', seed=34)
    img = Y.cta_four(img, t, CTA_T, 'VERITÀ', y0=640)
    return Y.camera(img, t, CUTS[6], punches=CTA_T, push=0.03), True
ev(CUTS[6], 'swoosh_up'); ev(T(123), 'pop'); ev(CTA_T[0], 'pop'); ev(CTA_T[1], 'pop_hi'); ev(CTA_T[1] + 0.05, 'bubble', 0.6); ev(CTA_T[2], 'bubble'); ev(T(130), 'pop', 0.5); ev(CTA_T[3], 'swoosh_up'); ev(CTA_T[3] + 0.1, 'coin')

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
