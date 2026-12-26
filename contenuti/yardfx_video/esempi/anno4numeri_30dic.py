"""Il tuo anno di trading in 4 numeri: quali guardare davvero (mer 30/12/2026 ore 10:00). Sostituisce «Il mio 2026 in numeri»
(Salvatore non ha gli screenshot annuali: i suoi numeri veri a gennaio). Struttura in 8 pezzi + invito.
ESEMPIO DIDATTICO (nomi inventati): Luca vince 7/10, +0,5R / -1,5R -> 100 operazioni: +35 -45 = -10R. Marco vince 4/10, +2R / -1R -> +80 -60 = +20R.
Pronuncia: niente «drawdown» / «win rate» (inglesi) -> «calo massimo dal punto più alto», «percentuale di operazioni vinte»; niente «trader A/B» (la A letta
come preposizione) -> Luca e Marco.
1 HOOK   NOTTE      T0   GUADAGNO? PERDITA? · NON BASTA · 4 caselle «?»
2 INTRO  POSTER     T15  ESEMPIO DIDATTICO · il primo INGANNA
3 UNO    TERMINALE  T36  % OPERAZIONI VINTE · LUCA 7/10 (70%) vs MARCO 4/10 (40%) · CHI È ANDATO MEGLIO?
4 LOOP   NERO-ROSSO T55  SEMBRA FACILE · serve il NUMERO 2
5 DUE    BLUEPRINT  T64  GUADAGNO MEDIO vs PERDITA MEDIA in R · LUCA -10R · MARCO +20R · VINCE MENO, GUADAGNA DI PIÙ
6 TRE    TERMINALE  T126 Y.drawdown_chart · CALO MASSIMO · rischio troppo alto
7 QUATTRO QUADERNO  T158 10 operazioni ✓/✗ · le perdite grandi sono FUORI REGOLA · NON È LA STRATEGIA
8 FRASE  NOTTE      T185 riepilogo 4 schede (Y.summary_arrows) · A GENNAIO I MIEI · ESEMPIO DIDATTICO
9 CTA    NOTTE      T204 · 10 INVITO T223
MUSICA: S.music_lofi, music_db -20 (29/12 dembow, 28/12 pizzicato)."""
import sys, os, math, json, subprocess
sys.path.insert(0, '/home/user/bot-telegram/contenuti/yardfx_video'); import yardfx as Y; import suoni as S
from PIL import Image, ImageDraw
D = os.path.dirname(os.path.abspath(__file__))
WORDS = json.load(open(os.path.join(D, 'words.json')))
TIKTOK = os.environ.get('TIKTOK') == '1'
G = Y.make_groups(WORDS)
T = lambda i: WORDS[i][1]
LAST_TT = 229
TT_CUT = (WORDS[LAST_TT][2] + WORDS[LAST_TT + 1][1]) / 2
VEND = (TT_CUT - 0.25) if TIKTOK else WORDS[-1][2]
KEYS = {4, 7, 9, 13, 21, 33, 38, 41, 44, 50, 54, 56, 62, 66, 71, 77, 85, 92, 101, 103, 117, 119, 120, 123, 128, 129, 150, 156, 160, 161, 177, 184, 186, 191, 196, 203}
CUTS = [0, T(15), T(36), T(55), T(64), T(126), T(158), T(185), T(204), T(223), VEND + 0.3]
OUT_LEN = 3.8 if TIKTOK else 2.6; DUR = CUTS[-1] + OUT_LEN
TRANS = ['zoom', 'whip', 'tear', 'whip_v', 'wipe', 'blur', 'whip', 'zoom', 'wipe']
TD = 0.4
EV = []
def ev(t, n, g=1.0): EV.append((round(t, 3), n, g))
SP = Y.sprite; CX = Y.SAFE_CX; INK = Y.INK; E = Y.ease
def big(b, s, xy, size, col, font=Y.BIG): ImageDraw.Draw(b).text(xy, s, font=Y.F(font, size), fill=col, anchor='mm')
def title(b, parts, y, cx=CX): Y.mixed_title(ImageDraw.Draw(b), parts, y, cx=cx)
def card(b, box, fill, line, txt=None, size=60, col=None):
    d = ImageDraw.Draw(b); d.rounded_rectangle(box, radius=22, fill=fill, outline=line, width=5)
    if txt: big(b, txt, ((box[0] + box[2]) / 2, (box[1] + box[3]) / 2), size, col or line)
    return b
def head(b, n, s, dark=True, size=72):
    d = ImageDraw.Draw(b); Y.number_badge(d, n, (175, 290), 1.0, Y.GOLD if dark else Y.GOLDK)
    d.text((245, 290), s, font=Y.F(Y.BIG, size), fill=Y.WHITE if dark else INK, anchor='lm'); return b

# 1 HOOK
def s1(t):
    img = Y.night_bg(t); img = Y.dust(img, t, 40, 3, Y.GOLD, 45)
    img = SP(img, lambda b: Y.pill(ImageDraw.Draw(b), 'GUADAGNO?', (CX - 190, 300), Y.GREEN, 62, filled=True) or b, t, T(3) - 0.2, enter='pop', idle='float', seed=1) if t > T(3) - 0.2 else img
    img = SP(img, lambda b: Y.pill(ImageDraw.Draw(b), 'PERDITA?', (CX + 200, 300), Y.RED, 62, filled=True) or b, t, T(6) - 0.2, enter='pop', idle='float', seed=2) if t > T(6) - 0.2 else img
    if t > T(8): img = SP(img, lambda b: Y.stamp(b, 'NON BASTA', (CX, 470), 110, Y.RED, -5), t, T(8), enter='stamp', idle='wobble', seed=3, dur=0.3, amp=0.4)
    if t > T(11):
        d = ImageDraw.Draw(img)
        for i in range(4):
            tt = T(12) + 0.12 * i
            if t < tt: continue
            a = E((t - tt) / 0.3); x = 205 + i * 223; y = 850; s = 90 * a
            d.rounded_rectangle((x - s, y - s, x + s, y + s), radius=22, fill=(40, 32, 14), outline=Y.GOLD, width=5)
            if a > 0.6: d.text((x, y - 15), str(i + 1), font=Y.F(Y.BIG, 90), fill=Y.WHITE, anchor='mm'); d.text((x, y + 55), '?', font=Y.F(Y.BIG, 44), fill=Y.GOLD, anchor='mm')
        if t > T(13): img = SP(img, lambda b: big(b, '4 NUMERI', (CX, 1110), 130, Y.GOLD), t, T(13), enter='stamp', idle='breathe', seed=4, dur=0.3)
    img = Y.camera(img, t, 0, punches=[T(4), T(7), T(9), T(14)], shakes=[T(8)])
    return Y.color_flash(img, t, [T(8)], Y.RED, 0.12, 0.22), True
ev(0, 'boom', 0.5); ev(0.05, 'whoosh', 0.4); ev(T(3) - 0.2, 'pop', 0.5); ev(T(6) - 0.2, 'pop', 0.5); ev(T(8), 'stamp', 0.9); [ev(T(12) + 0.12 * i, 'pop_hi', 0.35) for i in range(4)]; ev(T(13), 'stamp', 0.6)

# 2 INTRO
def s2(t):
    img = Y.poster_bg(t)
    img = SP(img, lambda b: Y.pill(ImageDraw.Draw(b), 'ESEMPIO DIDATTICO', (CX, 320), Y.GOLDK, 54) or b, t, T(19), enter='pop', idle='breathe', seed=5) if t > T(19) else img
    if t > T(22): img = SP(img, lambda b: title(b, [('il primo lo guardano', 'serif', 76, INK)], 560), t, T(22), enter='drop', idle='float', seed=6)
    if t > T(27): img = SP(img, lambda b: big(b, 'TUTTI', (CX, 690), 120, INK), t, T(27), enter='pop', idle='float', seed=7)
    if t > T(33): img = SP(img, lambda b: Y.stamp(b, 'E INGANNA', (CX, 960), 130, Y.RED, -6), t, T(33), enter='stamp', idle='wobble', seed=8, dur=0.3, amp=0.4)
    img = Y.camera(img, t, CUTS[1], punches=[T(20), T(28), T(33)], shakes=[T(33)], push=0.03)
    return Y.color_flash(img, t, [T(33)], Y.RED, 0.1, 0.2), False
ev(T(15), 'click', 0.6); ev(T(19), 'pop', 0.5); ev(T(22), 'whoosh', 0.3); ev(T(27), 'pop', 0.5); ev(T(33), 'stamp', 0.8)

# 3 UNO: percentuale vinte
def dots(d, cx, y, n_green, t, t0, dt=0.08):
    for i in range(10):
        tt = t0 + dt * i
        if t < tt: continue
        r, c = divmod(i, 5); x = cx - 2 * 62 + c * 62; yy = y + r * 62; a = E((t - tt) / 0.2); s = 24 * a
        d.ellipse((x - s, yy - s, x + s, yy + s), fill=Y.GREEN if i < n_green else Y.RED)
def s3(t):
    img = Y.term_bg(); img = Y.dust(img, t, 20, 5, Y.GOLD, 20)
    img = SP(img, lambda b: head(b, 1, '% OPERAZIONI VINTE', size=70), t, T(36), enter='left', idle='float', seed=9)
    d = ImageDraw.Draw(img)
    for k, (nm, ng, t0, cx) in enumerate([('LUCA', 7, T(42), 300), ('MARCO', 4, T(48), 780)]):
        if t < t0: continue
        d.rounded_rectangle((cx - 210, 450, cx + 210, 980), radius=26, fill=(26, 26, 32), outline=(80, 80, 90), width=3)
        d.text((cx, 520), nm, font=Y.F(Y.BIG, 70), fill=Y.WHITE, anchor='mm')
        dots(d, cx, 620, ng, t, t0 + 0.2)
        if t > t0 + 1.0: d.text((cx, 870), f'{ng * 10}%', font=Y.F(Y.BIG, 130), fill=Y.GREEN if ng > 5 else Y.GOLD, anchor='mm')
    if t > T(51): img = SP(img, lambda b: big(b, 'CHI È ANDATO MEGLIO?', (CX, 1150), 82, Y.GOLD), t, T(51), enter='pop', idle='wobble', seed=10, amp=0.4)
    img = Y.camera(img, t, CUTS[2], punches=[T(38), T(44), T(50), T(54)], push=0.03)
    return img, True
ev(T(36), 'swipe', 0.6); ev(T(42), 'pop', 0.5); [ev(T(42) + 0.2 + 0.08 * i, 'tick', 0.2) for i in range(10)]; ev(T(48), 'pop', 0.5); [ev(T(48) + 0.2 + 0.08 * i, 'tick', 0.2) for i in range(10)]; ev(T(51), 'alert', 0.5)

# 4 LOOP
def s4(t):
    img = Y.red_silhouette_bg(t)
    img = SP(img, lambda b: title(b, [('sembra', 'serif', 90, Y.WHITE), ('FACILE', 'big', 130, Y.WHITE)], 640), t, T(55), enter='drop', idle='float', seed=11)
    if t > T(59): img = Y.letter_rise(img, 'SERVE IL NUMERO 2', (CX, 860), 110, Y.RED, t, T(59))
    img = Y.camera(img, t, CUTS[3], punches=[T(56), T(62)], shakes=[T(63)])
    return Y.color_flash(img, t, [T(63)], Y.RED, 0.12, 0.22), True
ev(T(55), 'riser', 0.3); ev(T(56), 'pop', 0.4); ev(T(59), 'boom', 0.4); ev(T(63), 'glitch', 0.4)

# 5 DUE: media in R
def row(b, y, nm, g, p, res, col, t, tg, tp, tr, plus):
    d = ImageDraw.Draw(b); x0 = 140
    d.rounded_rectangle((x0, y, 940, y + 380), radius=26, fill=(14, 22, 44), outline=col if t > tr else (70, 90, 130), width=5)
    d.text((x0 + 40, y + 55), nm, font=Y.F(Y.BIG, 64), fill=Y.WHITE, anchor='lm')
    sc = 150
    if t > tg: w = g * sc * E((t - tg) / 0.4); d.text((x0 + 40, y + 140), 'GUADAGNA', font=Y.F(Y.COND, 40), fill=Y.GREEN, anchor='lm'); d.rounded_rectangle((x0 + 250, y + 115, x0 + 250 + max(20, w), y + 165), radius=16, fill=Y.GREEN); d.text((x0 + 270 + w, y + 140), f'+{g:g}R'.replace('.', ','), font=Y.F(Y.BIG, 48), fill=Y.GREEN, anchor='lm')
    if t > tp: w = p * sc * E((t - tp) / 0.4); d.text((x0 + 40, y + 215), 'PERDE', font=Y.F(Y.COND, 40), fill=Y.RED, anchor='lm'); d.rounded_rectangle((x0 + 250, y + 190, x0 + 250 + max(20, w), y + 240), radius=16, fill=Y.RED); d.text((x0 + 270 + w, y + 215), f'-{p:g}R'.replace('.', ','), font=Y.F(Y.BIG, 48), fill=Y.RED, anchor='lm')
    if t > plus: d.text((x0 + 40, y + 315), f'+{abs(res[0])}  −{abs(res[1])}', font=Y.F(Y.BIG, 56), fill=(200, 200, 210), anchor='lm')
    if t > tr: d.text((900, y + 315), f'{res[2]:+d}R', font=Y.F(Y.BIG, 90), fill=col, anchor='rm')
    return b
def s5(t):
    img = Y.blueprint_bg(t)
    img = SP(img, lambda b: (head(b, 2, 'MEDIA IN R', size=74), ImageDraw.Draw(b).text((245, 360), 'R = QUANTO RISCHI SU OGNI OPERAZIONE', font=Y.F(Y.COND, 38), fill=Y.MUTE, anchor='lm') if t > T(74) else None)[0], t, T(64), enter='left', idle='float', seed=12)
    if t > T(83): img = SP(img, lambda b: row(b, 440, 'LUCA · VINCE 70%', 0.5, 1.5, (35, 45, -10), Y.RED, t, T(85), T(88), T(101), T(96)), t, T(83), enter='rise', idle='float', seed=13)
    if t > T(104): img = SP(img, lambda b: row(b, 860, 'MARCO · VINCE 40%', 2, 1, (80, 60, 20), Y.GREEN, t, T(106), T(109), T(117), T(112)), t, T(104), enter='rise', idle='float', seed=14)
    if t > T(120): img = SP(img, lambda b: Y.stamp(b, 'VINCE MENO, GUADAGNA DI PIÙ', (CX, 1330), 64, Y.GREEN, -4), t, T(120), enter='stamp', idle='wobble', seed=15, dur=0.3, amp=0.4)
    img = Y.camera(img, t, CUTS[4], punches=[T(66), T(71), T(77), T(101), T(117), T(123)], shakes=[T(102)], push=0.03)
    return Y.color_flash(img, t, [T(101)], Y.RED, 0.1, 0.2), True
ev(T(64), 'swipe', 0.6); ev(T(74), 'click', 0.4); ev(T(83), 'swoosh_up', 0.4); ev(T(85), 'pop', 0.4); ev(T(88), 'pop', 0.4); ev(T(96), 'click', 0.4); ev(T(101), 'glitch', 0.5)
ev(T(104), 'swoosh_up', 0.4); ev(T(106), 'pop', 0.4); ev(T(109), 'pop', 0.4); ev(T(112), 'click', 0.4); ev(T(117), 'coin', 0.6); ev(T(120), 'stamp', 0.8)

# 6 TRE: calo massimo
PR = [100, 104, 109, 113, 118, 122, 117, 110, 104, 99, 97, 101, 108, 115, 121, 126, 130]
def s6(t):
    img = Y.term_bg(); img = Y.dust(img, t, 20, 7, Y.RED, 20)
    img = SP(img, lambda b: head(b, 3, 'CALO MASSIMO', size=78), t, T(126), enter='left', idle='float', seed=16)
    if t > T(127): img = SP(img, lambda b: ImageDraw.Draw(b).text((245, 360), 'DAL PUNTO PIÙ ALTO DEL CONTO', font=Y.F(Y.COND, 40), fill=Y.MUTE, anchor='lm') or b, t, T(130), enter='none', idle='float', seed=17)
    img = Y.drawdown_chart(img, PR, (170, 520, 900, 960), E((t - T(127)) / ((T(141) - T(127)) or 1)), dd_label='CALO' if t > T(136) else None, rec_label='RISALITA' if t > T(141) else None)
    if t > T(147): img = SP(img, lambda b: (big(b, 'TI HA FATTO PERDERE', (CX, 1080), 64, Y.WHITE), big(b, 'LA TESTA?', (CX, 1160), 80, Y.RED))[0] or b, t, T(147), enter='rise', idle='float', seed=18)
    if t > T(152): img = SP(img, lambda b: Y.pill(ImageDraw.Draw(b), 'RISCHIO TROPPO ALTO', (CX, 1310), Y.RED, 56, filled=True) or b, t, T(152), enter='stamp', idle='breathe', seed=19, dur=0.3)
    img = Y.camera(img, t, CUTS[5], punches=[T(129), T(136), T(150), T(156)], push=0.03)
    return img, True
ev(T(126), 'swipe', 0.6); ev(T(127), 'swoosh_up', 0.3); ev(T(136), 'whoosh', 0.5); ev(T(141), 'ding', 0.4); ev(T(147), 'pop', 0.5); ev(T(152), 'stamp', 0.7)

# 7 QUATTRO: regole rispettate
OPS = [(True, 1), (True, -1), (True, 2), (False, -3), (True, 1), (True, -1), (True, 2), (False, -2), (True, 1), (True, 2)]
def s7(t):
    img = Y.grid_paper()
    img = SP(img, lambda b: head(b, 4, 'REGOLE RISPETTATE', dark=False, size=74), t, T(158), enter='left', idle='float', seed=20)
    d = ImageDraw.Draw(img)
    for i, (ok, r) in enumerate(OPS):
        tt = T(162) + 0.12 * i
        if t < tt: continue
        c, rr = i % 5, i // 5; x = 140 + c * 162; y = 440 + rr * 230; a = E((t - tt) / 0.25)
        hl = (not ok) and t > T(170)
        d.rounded_rectangle((x, y, x + 140, y + 190), radius=18, fill=(255, 230, 228) if hl else (255, 255, 255), outline=Y.RED if hl else (190, 190, 195), width=5 if hl else 3)
        Y.icon(d, 'spunta' if ok else 'croce', x + 70, y + 65, 60, a, Y.GREEN_K if ok else Y.RED, 9, 60 + i) if hasattr(Y, 'icon') else None
        d.text((x + 70, y + 150), f'{r:+d}R', font=Y.F(Y.BIG, 50), fill=Y.GREEN_K if r > 0 else Y.RED, anchor='mm')
    if t > T(172): img = SP(img, lambda b: (big(b, 'LE PERDITE GRANDI', (CX, 1010), 66, INK), big(b, 'SONO FUORI REGOLA', (CX, 1090), 74, Y.RED))[0] or b, t, T(172), enter='rise', idle='float', seed=21)
    if t > T(179): img = SP(img, lambda b: Y.stamp(b, 'NON È LA STRATEGIA', (CX, 1270), 84, Y.RED, -4), t, T(179), enter='stamp', idle='wobble', seed=22, dur=0.3, amp=0.4)
    img = Y.camera(img, t, CUTS[6], punches=[T(160), T(162), T(174), T(181)], shakes=[T(181)], push=0.03)
    return img, False
ev(T(158), 'click', 0.6); [ev(T(162) + 0.12 * i, 'tick', 0.25) for i in range(10)]; ev(T(170), 'alert', 0.5); ev(T(172), 'pop', 0.5); ev(T(179), 'stamp', 0.8)

# 8 FRASE + riepilogo
def s8(t):
    img = Y.night_bg(t); img = Y.dust(img, t, 40, 13, Y.GOLD, 45)
    rows = [('1 % VINTE', 'INGANNA', T(185) + 0.2, Y.RED), ('2 MEDIA IN R', 'DECIDE', T(185) + 0.6, Y.GREEN), ('3 CALO', 'RISCHIO', T(185) + 1.0, Y.GOLD), ('4 REGOLE', 'TU', T(185) + 1.4, Y.ICE)]
    img = Y.summary_arrows(img, rows, t, y0=330, gap=135)
    if t > T(186): img = SP(img, lambda b: (big(b, 'A GENNAIO', (CX, 920), 76, Y.WHITE), big(b, 'I MIEI 4 NUMERI', (CX, 1020), 96, Y.GOLD))[0] or b, t, T(186), enter='pop', idle='float', seed=23)
    if t > T(194): img = SP(img, lambda b: big(b, 'ANCHE QUELLI BRUTTI', (CX, 1130), 64, Y.RED), t, T(194), enter='rise', idle='float', seed=24)
    if t > T(197): img = SP(img, lambda b: Y.pill(ImageDraw.Draw(b), 'ESEMPIO DIDATTICO · NON UNA GARANZIA', (CX, 1290), Y.GOLD, 42) or b, t, T(197), enter='pop', idle='breathe', seed=25)
    img = Y.camera(img, t, CUTS[7], punches=[T(186), T(191), T(196)], push=0.03)
    return img, True
[ev(T(185) + 0.2 + 0.4 * k, 'swipe', 0.35) for k in range(4)]; ev(T(186), 'pop', 0.6); ev(T(191), 'ding', 0.5); ev(T(194), 'pop', 0.4); ev(T(197), 'pop_hi', 0.4)

# 9 CTA
CTA_T = [T(210), T(211), T(215), T(218)]
def s9(t):
    img = Y.night_bg(t); img = Y.dust(img, t, 50, 17, Y.GOLD, 55)
    img = SP(img, lambda b: title(b, [('se ti è stato', 'serif', 80, Y.WHITE), ('UTILE', 'big', 110, Y.GOLD)], 230), t, T(204), enter='drop', idle='float', seed=46)
    if t > T(209): img = SP(img, lambda b: Y.pill(ImageDraw.Draw(b), 'SALVALO', (CX, 345), Y.GOLD, 46, filled=True) or b, t, T(209), enter='stamp', idle='breathe', seed=47, dur=0.3)
    img = Y.cta_four(img, t, CTA_T, 'CHECKLIST', y0=560)
    return Y.camera(img, t, CUTS[8], punches=[T(209)] + CTA_T, push=0.03), True
ev(T(204), 'pop'); ev(T(208), 'pop_hi', 0.5); ev(T(209), 'stamp', 0.6); ev(CTA_T[0], 'pop'); ev(CTA_T[1], 'pop_hi'); ev(CTA_T[1] + 0.05, 'bubble', 0.6); ev(CTA_T[2], 'bubble'); ev(CTA_T[3], 'swoosh_up'); ev(CTA_T[3] + 0.1, 'coin')

# 9 INVITO IN PRIVATO
def bubble_icon(d, cx, cy, s, col):
    d.rounded_rectangle((cx - s, cy - s * 0.7, cx + s, cy + s * 0.55), radius=int(s * 0.35), outline=col, width=10)
    d.polygon([(cx - s * 0.45, cy + s * 0.5), (cx - s * 0.75, cy + s * 0.95), (cx - s * 0.1, cy + s * 0.5)], fill=col)
    for k in (-1, 0, 1): d.ellipse((cx + k * s * 0.45 - 12, cy - 12 - s * 0.08, cx + k * s * 0.45 + 12, cy + 12 - s * 0.08), fill=col)
def link_icon(d, cx, cy, s, col):
    for dx in (-0.35, 0.35): d.rounded_rectangle((cx + dx * s - s * 0.45, cy - s * 0.22, cx + dx * s + s * 0.45, cy + s * 0.22), radius=int(s * 0.22), outline=col, width=10)
def s10(t):
    img = Y.night_bg(t); img = Y.light_beams(img, t); img = Y.dust(img, t, 40, 23, Y.GOLD, 45)
    img = SP(img, lambda b: title(b, [('se vuoi più', 'serif', 76, Y.WHITE), ('INFORMAZIONI', 'big', 104, Y.GOLD)], 330), t, T(223), enter='drop', idle='float', seed=34)
    if t > T(227):
        img = SP(img, lambda b: bubble_icon(ImageDraw.Draw(b), CX, 620, 130, Y.WHITE) or b, t, T(227), enter='pop', idle='float', seed=35)
        img = SP(img, lambda b: big(b, 'SCRIVIMI IN PRIVATO', (CX, 860), 76, Y.WHITE), t, T(227) + 0.1, enter='stamp', idle='breathe', seed=36, dur=0.3)
    if not TIKTOK and t > T(230):
        img = SP(img, lambda b: title(b, [('o', 'serif', 70, Y.WHITE)], 1010), t, T(230), enter='pop', idle='float', seed=37)
        img = SP(img, lambda b: link_icon(ImageDraw.Draw(b), CX, 1160, 120, Y.GOLD) or b, t, T(233), enter='pop', idle='float', seed=38)
        img = SP(img, lambda b: big(b, 'CLICCA IL LINK IN BIO', (CX, 1330), 76, Y.GOLD), t, T(231), enter='stamp', idle='breathe', seed=39, dur=0.3)
    img = Y.camera(img, t, CUTS[9], punches=[T(226), T(227), T(233)], push=0.03)
    return Y.color_flash(img, t, [T(227)], Y.GOLD, 0.1, 0.2), True
ev(T(223), 'pop'); ev(T(226), 'pop_hi', 0.5); ev(T(227), 'bubble'); ev(T(227) + 0.1, 'stamp', 0.6)
if not TIKTOK: ev(T(230), 'pop', 0.5); ev(T(233), 'click', 0.7); ev(T(231), 'stamp', 0.6)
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
NAME = 'yardfx_anno4numeri_30dic'
if __name__ == '__main__':
    m = sys.argv[1]; tag = 'tt' if TIKTOK else 'ig'
    if m == 'preview':
        Y.contact_sheet(frame, [float(x) for x in sys.argv[2:]], os.path.join(D, 'preview.png'), w=int(os.environ.get('PW','180')))
    elif m == 'main':
        enc(os.path.join(D, 'main.mp4'), 0, int(CUTS[9] * Y.FPS))
    elif m == 'tail':
        enc(os.path.join(D, f'tail_{tag}.mp4'), int(CUTS[9] * Y.FPS), int(DUR * Y.FPS))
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
