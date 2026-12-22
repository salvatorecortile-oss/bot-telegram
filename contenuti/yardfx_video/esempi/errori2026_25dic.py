"""Natale ven 25/12/2026 ore 17:30: «3 errori che ho fatto nel 2026 (e cosa cambio nel 2027)». Errori e regole di Salvatore.
Velocità voce «giusta» (TEMPO 1.04), durata libera (~74 s), struttura in 8 pezzi.
Metafora: il DIARIO 2026 (quaderno a righe con margine rosso, spirale, neve leggera) con le caselle 1-2-3 che si accendono.
1 HOOK   NOTTE+NEVE  T0   quest'anno HO SBAGLIATO · 3 ERRORI (tessere) · 2027
2 INTRO  DIARIO      T12  COSA È SUCCESSO -> LA REGOLA
3 ERR 1  TERMINALE   T25  entravo appena toccava la zona · candela chiude oltre · ZONA ROTTA · inverte
4 REGOLA TERMINALE   T62  spike di rifiuto · engulfing · change of character · 50% · ENTRO (anche in sell al contrario)
5 LOOP   NERO-ROSSO  T106 succede NELLA TESTA
6 ERR 2  DIARIO      T119 non entrare per paura: checklist tutta verde ma resto fermo · PAURA DI ENTRARE / FRETTA DI USCIRE · STESSO ERRORE
7 ERR 3  BLUEPRINT   T157 contro trend: H1 RIBASSISTA giù, BUY M15 barrato · PRIMA H1 -> SOLO A FAVORE
8 CTA    NOTTE+NEVE  T184 quale errore? tessere 1 2 3 + 4 paletti
9 INVITO NOTTE       T211
MUSICA: S.music_piano (piano ballad, prima volta), music_db -20. Transizioni: tear, wipe, zoom, blur, whip_v, tear, wipe, zoom."""
import sys, os, math, json, subprocess, random
sys.path.insert(0, '/home/user/bot-telegram/contenuti/yardfx_video'); import yardfx as Y; import suoni as S
from PIL import Image, ImageDraw
D = os.path.dirname(os.path.abspath(__file__))
WORDS = json.load(open(os.path.join(D, 'words.json')))
TIKTOK = os.environ.get('TIKTOK') == '1'
G = Y.make_groups(WORDS)
T = lambda i: WORDS[i][1]
LAST_TT = 217
TT_CUT = (WORDS[LAST_TT][2] + WORDS[LAST_TT + 1][1]) / 2
VEND = (TT_CUT - 0.25) if TIKTOK else WORDS[-1][2]
KEYS = {2, 6, 11, 21, 34, 38, 46, 53, 61, 67, 69, 73, 78, 82, 85, 94, 97, 100, 105, 118, 122, 125, 132, 136, 139, 142, 146, 156, 161, 168, 172, 174, 183}
CUTS = [0, T(12), T(25), T(62), T(106), T(119), T(157), T(184), T(211), VEND + 0.3]
OUT_LEN = 3.8 if TIKTOK else 2.6; DUR = CUTS[-1] + OUT_LEN
TRANS = ['tear', 'wipe', 'zoom', 'blur', 'whip_v', 'tear', 'wipe', 'zoom']
TD = 0.4
EV = []
def ev(t, n, g=1.0): EV.append((round(t, 3), n, g))
SP = Y.sprite; CX = Y.SAFE_CX; INK = Y.INK; E = Y.ease
def big(b, s, xy, size, col, font=Y.BIG): ImageDraw.Draw(b).text(xy, s, font=Y.F(font, size), fill=col, anchor='mm')
def title(b, parts, y, cx=CX): Y.mixed_title(ImageDraw.Draw(b), parts, y, cx=cx)
rnd = random.Random(25); FLAKES = [(rnd.uniform(0, 1080), rnd.uniform(0, 1960), rnd.uniform(2, 6), rnd.uniform(40, 110)) for _ in range(70)]
def snow(img, t, col=(255, 255, 255)):
    d = ImageDraw.Draw(img)
    for x0, y0, r, sp in FLAKES:
        y = (y0 + t * sp) % 1960 - 20; x = x0 + 18 * math.sin(t * 0.8 + y0); d.ellipse((x - r, y - r, x + r, y + r), fill=col)
    return img
def diary(t, tab=0):
    img = Y.cream_bg(); d = ImageDraw.Draw(img)
    for y in range(330, 1700, 62): d.line([(60, y), (1020, y)], fill=(200, 212, 228), width=2)
    d.line([(150, 200), (150, 1760)], fill=(225, 120, 110), width=3)
    for y in range(240, 1720, 110): d.ellipse((70, y - 14, 98, y + 14), fill=(225, 218, 200), outline=(170, 160, 140), width=2)
    Y.hand(d, 'Diario 2026', (185, 250), 64, Y.GOLDK, 1.0, anchor='lm')
    Y.chapter_tabs(d, 3, tab, xy=(890, 250))
    return snow(img, t, (205, 218, 236))
def zone(img, box, py, a, b, col, lab):
    lay = Image.new('RGBA', img.size, (0, 0, 0, 0)); ImageDraw.Draw(lay).rectangle((box[0], py(b), box[2], py(a)), fill=col + (55,), outline=col + (200,), width=3)
    img.paste(lay, (0, 0), lay); d = ImageDraw.Draw(img); f = Y.F(Y.COND, 34); tw = d.textlength(lab, font=f)
    d.rounded_rectangle((box[0] + 4, py(a) + 8, box[0] + tw + 30, py(a) + 52), radius=10, fill=col); d.text((box[0] + 17, py(a) + 30), lab, font=f, fill=Y.DARK, anchor='lm')
def draw_candles(img, cs, box, lo, hi):
    d = ImageDraw.Draw(img); x0, y0, x1, y1 = box; py = lambda p: y1 - (p - lo) / (hi - lo) * (y1 - y0); step = (x1 - x0) / 12
    xs = []
    for i, c in enumerate(cs):
        x = x0 + step * (i + 0.5); col = Y.GREEN if c['c'] >= c['o'] else Y.RED; xs.append(x)
        d.line([(x, py(c['h'])), (x, py(c['l']))], fill=col, width=4)
        d.rectangle((x - step * 0.3, py(max(c['o'], c['c'])), x + step * 0.3, py(min(c['o'], c['c'])) + 2), fill=col)
    return xs
def panel(img, box):
    ImageDraw.Draw(img).rounded_rectangle((box[0] - 20, box[1] - 40, box[2] + 20, box[3] + 40), radius=22, fill=(20, 19, 24), outline=(50, 46, 40), width=2)
def C(o, h, l, c): return {'o': o, 'h': h, 'l': l, 'c': c}

# 1 HOOK
def s1(t):
    img = Y.night_bg(t); img = snow(img, t); img = Y.dust(img, t, 30, 3, Y.GOLD, 35)
    img = SP(img, lambda b: title(b, [("quest'anno", 'serif', 90, Y.WHITE)], 420), t, -0.6, enter='none', idle='float', seed=1)
    img = SP(img, lambda b: big(b, 'HO SBAGLIATO', (CX, 560), 140, Y.RED), t, -0.6, enter='none', idle='wobble', seed=2, amp=0.4)
    if t > T(4): img = Y.letter_tiles(img, '3 ERRORI', t, T(4), y=820, size=96, col=Y.GOLD, ink=INK, dt=0.08)
    if t > T(7): img = SP(img, lambda b: big(b, 'CHE NON RIFARÒ NEL', (CX, 1000), 64, Y.WHITE, Y.COND), t, T(7), enter='rise', idle='float', seed=3)
    if t > T(11): img = Y.glow_text(img, '2027', (CX, 1170), 190, Y.GOLD)
    img = Y.camera(img, t, 0, punches=[0.2, T(4), T(11)], shakes=[T(11)])
    return Y.color_flash(img, t, [T(11)], Y.GOLD, 0.12, 0.22), True
ev(0, 'boom', 0.5); ev(0.05, 'whoosh', 0.4); ev(T(2), 'stamp', 0.5); [ev(T(4) + k * 0.08, 'tick', 0.25) for k in range(8)]; ev(T(7), 'swoosh_up', 0.4); ev(T(11), 'boom', 0.4); ev(T(11) + 0.05, 'trin', 0.6)

# 2 DIARIO: cosa è successo -> la regola
def s2(t):
    img = diary(t, 0)
    img = SP(img, lambda b: title(b, [('per ognuno', 'serif', 76, INK)], 460), t, T(12), enter='drop', idle='float', seed=4)
    if t > T(16):
        img = SP(img, lambda b: (ImageDraw.Draw(b).rounded_rectangle((180, 620, 900, 800), radius=22, fill=(250, 228, 224), outline=Y.RED, width=5),
                                 big(b, 'COSA È SUCCESSO', (540, 710), 80, Y.RED))[0] or b, t, T(16), enter='left', idle='float', seed=5)
    if t > T(19): Y.arrow(ImageDraw.Draw(img), 540, 830, 540, 960, E((t - T(19)) / 0.4), INK, 7, 4)
    if t > T(21):
        img = SP(img, lambda b: (ImageDraw.Draw(b).rounded_rectangle((180, 1000, 900, 1180), radius=22, fill=(222, 244, 228), outline=Y.GREEN_K, width=5),
                                 big(b, 'LA REGOLA DI ADESSO', (540, 1090), 76, Y.GREEN_K))[0] or b, t, T(21), enter='stamp', idle='breathe', seed=6, dur=0.3)
    img = Y.camera(img, t, CUTS[1], punches=[T(16), T(21)], push=0.03)
    return img, False
ev(T(12), 'click', 0.6); ev(T(16), 'swipe', 0.6); ev(T(19), 'whoosh', 0.4); ev(T(21), 'stamp', 0.7); ev(T(24), 'ding', 0.4)

# 3 ERRORE 1: entrare senza conferma
BOX = (190, 560, 890, 1180); LO, HI = 3578, 3640
E1 = [C(3636, 3638, 3628, 3630), C(3630, 3633, 3622, 3624), C(3624, 3627, 3617, 3619), C(3619, 3622, 3611, 3613), C(3613, 3616, 3606, 3608),
      C(3608, 3610, 3601, 3604), C(3604, 3606, 3589, 3591), C(3591, 3594, 3584, 3586), C(3586, 3589, 3580, 3582)]
def s3(t):
    img = Y.term_bg(); img = Y.dust(img, t, 20, 7, Y.ICE, 20); d = ImageDraw.Draw(img)
    Y.chapter_tabs(d, 3, 1, xy=(890, 250), dark=True)
    img = SP(img, lambda b: title(b, [('errore', 'serif', 64, Y.WHITE), ('1', 'big', 96, Y.RED)], 260, cx=300), t, T(25), enter='drop', idle='float', seed=7)
    img = SP(img, lambda b: big(b, 'ENTRARE SENZA CONFERMA', (CX, 400), 72, Y.WHITE), t, T(27), enter='pop', idle='float', seed=8)
    panel(img, BOX); py = lambda p: BOX[3] - (p - LO) / (HI - LO) * (BOX[3] - BOX[1])
    zone(img, BOX, py, 3600, 3607, Y.GREEN, 'ZONA BUY')
    k = 6 if t < T(42) else (7 if t < T(57) else 9)
    if t < T(42): k = 4 + int(2 * E((t - T(25)) / max(0.5, T(31) - T(25))))
    xs = draw_candles(img, E1[:k], BOX, LO, HI); d = ImageDraw.Draw(img)
    if t > T(31): Y.tag_pointer(d, 'ENTRAVO QUI', (xs[4] + 20, py(3607)), (330, py(3622)), E((t - T(31)) / 0.4), Y.GOLD)
    if t > T(46): Y.circle(d, xs[6], py(3596), 60, 90, E((t - T(46)) / 0.5), Y.RED, 7, 9)
    if t > T(46): img = SP(img, lambda b: Y.pill(ImageDraw.Draw(b), 'CORPO OLTRE LA ZONA', (600, py(3584) + 20), Y.RED, 40, filled=True) or b, t, T(46), enter='pop', idle='float', seed=9)
    if t > T(53): img = SP(img, lambda b: Y.stamp(b, 'ZONA ROTTA', (CX, 1320), 100, Y.RED, -5), t, T(53), enter='stamp', idle='wobble', seed=10, dur=0.3, amp=0.4)
    if t > T(57): img = SP(img, lambda b: big(b, 'NON È UN RITRACCIAMENTO', (CX, 1460), 58, Y.WHITE, Y.COND), t, T(57), enter='rise', idle='float', seed=11)
    if t > T(61): Y.arrow(ImageDraw.Draw(img), 840, py(3600), 840, py(3581), E((t - T(61)) / 0.4), Y.RED, 9, 5)
    ImageDraw.Draw(img).text((CX, 1195), 'esempio didattico', font=Y.F(Y.SANS, 26), fill=(150, 150, 150), anchor='mm')
    img = Y.camera(img, t, CUTS[2], punches=[T(27), T(34), T(42), T(53), T(61)], shakes=[T(42), T(53)], push=0.03)
    return Y.color_flash(img, t, [T(53)], Y.RED, 0.12, 0.22), True
ev(T(25), 'swipe', 0.6); ev(T(27), 'pop', 0.5); [ev(T(25) + 0.4 + k * 0.35, 'tick', 0.25) for k in range(4)]; ev(T(31), 'click', 0.5); ev(T(42), 'boom', 0.4); ev(T(46), 'whoosh', 0.5)
ev(T(46) + 0.1, 'pop', 0.5); ev(T(53), 'stamp', 0.8); ev(T(57), 'swoosh_up', 0.4); ev(T(61), 'alert', 0.5)

# 4 LA REGOLA: 3 conferme
E2 = [C(3630, 3632, 3622, 3624), C(3624, 3626, 3615, 3617), C(3617, 3619, 3609, 3611), C(3611, 3614, 3606, 3608),
      C(3608, 3609, 3594, 3605),                        # spike di rifiuto sotto la zona
      C(3604, 3614, 3603, 3613),                        # engulfing verde
      C(3613, 3617, 3609, 3611), C(3611, 3622, 3610, 3621),  # rompe il massimo (change of character a 3616)
      C(3621, 3622, 3611, 3613),                        # ritraccia al 50%
      C(3613, 3628, 3612, 3627), C(3627, 3635, 3625, 3633)]
def s4(t):
    img = Y.term_bg(); img = Y.dust(img, t, 20, 9, Y.GREEN, 20); d = ImageDraw.Draw(img)
    Y.chapter_tabs(d, 3, 1, xy=(890, 250), dark=True)
    img = SP(img, lambda b: title(b, [('adesso aspetto', 'serif', 62, Y.WHITE), ('3 CONFERME', 'big', 92, Y.GREEN)], 420), t, T(62), enter='drop', idle='float', seed=12)
    panel(img, BOX); py = lambda p: BOX[3] - (p - LO) / (HI - LO) * (BOX[3] - BOX[1])
    zone(img, BOX, py, 3600, 3607, Y.GREEN, 'ZONA BUY')
    k = 4
    for i, tt in enumerate([T(67), T(82), T(97), T(98), T(102)]):
        if t > tt: k = [5, 6, 8, 9, 11][i]
    xs = draw_candles(img, E2[:k], BOX, LO, HI); d = ImageDraw.Draw(img)
    if t > T(69): Y.number_badge(d, 1, (xs[4] - 50, py(3594)), E((t - T(69)) / 0.3), Y.GOLD); Y.tag_pointer(d, 'SPIKE DI RIFIUTO', (xs[4], py(3595)), (560, py(3585)), E((t - T(69)) / 0.4), Y.GOLD)
    if t > T(82): Y.number_badge(d, 2, (xs[5], py(3620)), E((t - T(82)) / 0.3), Y.GOLD); Y.tag_pointer(d, 'ENGULFING', (xs[5] + 12, py(3610)), (600, py(3600) + 0), E((t - T(82)) / 0.4), Y.GREEN)
    if t > T(92):
        a = E((t - T(92)) / 0.5)
        for xx in range(int(xs[0]), int(xs[0] + (BOX[2] - xs[0]) * a), 24): d.line([(xx, py(3617)), (xx + 12, py(3617))], fill=Y.ICE, width=4)
        if t > T(94): Y.tag_pointer(d, 'CHANGE OF CHARACTER', (BOX[0] + (BOX[2] - BOX[0]) / 12 * 7.5, py(3617)), (520, py(3637)), E((t - T(94)) / 0.4), Y.ICE); Y.number_badge(d, 3, (300, py(3637)), E((t - T(94)) / 0.3), Y.GOLD)
    if t > T(100): img = SP(img, lambda b: Y.pill(ImageDraw.Draw(b), '50%', (xs[8] + 60, py(3612)), Y.GOLD, 40, filled=True) or b, t, T(100), enter='pop', idle='float', seed=13)
    if t > T(105): img = SP(img, lambda b: Y.stamp(b, 'SOLO LÌ ENTRO', (CX, 1330), 90, Y.GREEN, -4), t, T(105), enter='stamp', idle='wobble', seed=14, dur=0.3, amp=0.4)
    if T(73) < t < T(82): img = SP(img, lambda b: Y.pill(ImageDraw.Draw(b), 'IN SELL: SPIKE SOPRA LA ZONA SELL', (CX, 1320), Y.RED, 40, filled=True) or b, t, T(76), enter='pop', idle='float', seed=15)
    ImageDraw.Draw(img).text((CX, 1195), 'esempio didattico', font=Y.F(Y.SANS, 26), fill=(150, 150, 150), anchor='mm')
    img = Y.camera(img, t, CUTS[3], punches=[T(64), T(69), T(82), T(85), T(94), T(97), T(100), T(105)], shakes=[T(69), T(97)], push=0.03)
    return Y.color_flash(img, t, [T(105)], Y.GREEN, 0.12, 0.22), True
ev(T(62), 'swipe', 0.6); ev(T(64), 'pop', 0.5); ev(T(67), 'whoosh', 0.5); ev(T(69), 'pop_hi', 0.6); ev(T(76), 'pop', 0.4); ev(T(82), 'boom', 0.35); ev(T(82) + 0.05, 'pop_hi', 0.5)
ev(T(85), 'click', 0.4); ev(T(92), 'whoosh', 0.5); ev(T(94), 'pop_hi', 0.5); ev(T(97), 'swoosh_up', 0.5); ev(T(100), 'ding', 0.5); ev(T(102), 'swoosh_up', 0.5); ev(T(105), 'stamp', 0.8); ev(T(105) + 0.05, 'coin', 0.5)

# 5 LOOP: nella testa
def s5(t):
    img = Y.red_silhouette_bg(t)
    img = SP(img, lambda b: title(b, [('il secondo errore', 'serif', 76, Y.WHITE)], 640), t, T(106), enter='drop', idle='float', seed=16)
    if t > T(112): img = SP(img, lambda b: big(b, 'È PIÙ DIFFICILE DA VEDERE', (CX, 780), 62, Y.WHITE, Y.COND), t, T(112), enter='pop', idle='float', seed=17)
    if t > T(116): img = Y.letter_rise(img, 'NELLA TESTA', (CX, 960), 140, Y.RED, t, T(116))
    img = Y.camera(img, t, CUTS[4], punches=[T(112), T(118)], shakes=[T(118)])
    return Y.color_flash(img, t, [T(118)], Y.RED, 0.15, 0.28), True
ev(T(106), 'riser', 0.3); ev(T(112), 'pop', 0.4); ev(T(116), 'boom', 0.45); ev(T(118), 'glitch', 0.4)

# 6 ERRORE 2: paura
def s6(t):
    img = diary(t, 2); d = ImageDraw.Draw(img)
    img = SP(img, lambda b: title(b, [('errore', 'serif', 64, INK), ('2', 'big', 96, Y.RED)], 380, cx=320), t, T(119), enter='drop', idle='float', seed=18)
    img = SP(img, lambda b: big(b, 'NON ENTRARE PER PAURA', (CX, 500), 76, INK), t, T(120), enter='pop', idle='float', seed=19)
    if t < T(137):
        if t > T(125): img = SP(img, lambda b: Y.pill(ImageDraw.Draw(b), 'STOP PRESO', (CX, 640), Y.RED, 46, filled=True) or b, t, T(125), enter='pop', idle='float', seed=20)
        if t > T(129):
            def ck(b):
                dd = ImageDraw.Draw(b); items = ['H1 a favore', 'Zona toccata', 'Spike di rifiuto', 'Engulfing', 'Change of character']
                dd.rounded_rectangle((200, 730, 880, 1150), radius=22, fill=(255, 255, 255), outline=(200, 200, 205), width=3)
                for i, s in enumerate(items):
                    y = 790 + i * 76; a = E((t - T(129) - i * 0.3) / 0.3)
                    dd.rounded_rectangle((235, y - 22, 279, y + 22), radius=8, outline=Y.GREEN_K, width=5)
                    if a > 0: Y.stroke(dd, [(242, y), (254, y + 14), (254 + 26 * a, y + 14 - 34 * a)], 1, Y.GREEN_K, 7, seed=i)
                    dd.text((300, y), s, font=Y.F(Y.SANS, 40), fill=INK, anchor='lm')
            img = SP(img, ck, t, T(129), enter='rise', idle='float', seed=21)
        if t > T(135):
            def btn(b):
                dd = ImageDraw.Draw(b); dd.rounded_rectangle((340, 1210, 740, 1330), radius=30, fill=(190, 190, 190)); dd.text((540, 1270), 'ENTRA', font=Y.F(Y.BIG, 70), fill=(240, 240, 240), anchor='mm')
                Y.hand(dd, 'e io resto fermo', (CX, 1400), 60, Y.RED, E((t - T(135)) / 0.6))
            img = SP(img, btn, t, T(135), enter='pop', idle='wobble', seed=22, amp=0.3)
    else:
        img = SP(img, lambda b: (ImageDraw.Draw(b).rounded_rectangle((170, 640, 910, 800), radius=22, fill=(250, 228, 224), outline=Y.RED, width=5), big(b, 'PAURA DI ENTRARE', (540, 720), 80, Y.RED))[0] or b, t, T(137), enter='left', idle='float', seed=23)
        if t > T(140): img = SP(img, lambda b: (ImageDraw.Draw(b).rounded_rectangle((170, 840, 910, 1000), radius=22, fill=(250, 228, 224), outline=Y.RED, width=5), big(b, 'FRETTA DI USCIRE', (540, 920), 80, Y.RED))[0] or b, t, T(140), enter='right', idle='float', seed=24)
        if t > T(145): img = SP(img, lambda b: Y.stamp(b, 'STESSO ERRORE', (CX, 1110), 90, Y.RED, -5), t, T(145), enter='stamp', idle='wobble', seed=25, dur=0.3, amp=0.4)
        if t > T(149): img = SP(img, lambda b: big(b, 'LE REGOLE CI SONO?', (CX, 1290), 66, INK), t, T(149), enter='rise', idle='float', seed=26)
        if t > T(154): img = SP(img, lambda b: Y.pill(ImageDraw.Draw(b), 'IL TRADE SI PRENDE', (CX, 1400), Y.GREEN_K, 56, filled=True) or b, t, T(154), enter='stamp', idle='breathe', seed=27, dur=0.3)
    img = Y.camera(img, t, CUTS[5], punches=[T(122), T(125), T(135), T(137), T(140), T(145), T(154)], shakes=[T(145)], push=0.03)
    return Y.color_flash(img, t, [T(154)], Y.GREEN, 0.1, 0.2), False
ev(T(119), 'click', 0.6); ev(T(120), 'pop', 0.5); ev(T(125), 'alert', 0.5); [ev(T(129) + i * 0.3, 'ding', 0.3) for i in range(5)]; ev(T(135), 'pop', 0.5); ev(T(136), 'alert', 0.4)
ev(T(137), 'swipe', 0.6); ev(T(140), 'swipe', 0.6); ev(T(145), 'stamp', 0.8); ev(T(149), 'pop', 0.4); ev(T(154), 'stamp', 0.6); ev(T(154) + 0.05, 'coin', 0.5)

# 7 ERRORE 3: contro trend
def s7(t):
    img = Y.blueprint_bg(t); d = ImageDraw.Draw(img)
    Y.chapter_tabs(d, 3, 3, xy=(890, 250), dark=True)
    img = SP(img, lambda b: title(b, [('errore', 'serif', 64, Y.WHITE), ('3', 'big', 96, Y.RED)], 260, cx=300), t, T(157), enter='drop', idle='float', seed=28)
    img = SP(img, lambda b: big(b, 'ENTRARE CONTRO TREND', (CX, 400), 76, Y.WHITE), t, T(159), enter='pop', idle='float', seed=29)
    if t > T(164):
        def down(b):
            dd = ImageDraw.Draw(b); a = E((t - T(164)) / 0.6); Y.arrow(dd, 330, 560, 330, 560 + 440 * a, a, Y.RED, 22, 3)
            dd.text((330, 1070), 'H1', font=Y.F(Y.BIG, 90), fill=Y.WHITE, anchor='mm'); dd.text((330, 1150), 'RIBASSISTA', font=Y.F(Y.BIG, 60), fill=Y.RED, anchor='mm')
        img = SP(img, down, t, T(164), enter='none', idle='float', seed=30)
    if t > T(170):
        def up(b):
            dd = ImageDraw.Draw(b); a = E((t - T(170)) / 0.5); Y.arrow(dd, 740, 960, 740, 960 - 240 * a, a, Y.GREEN, 12, 4)
            dd.text((740, 1020), 'BUY M15', font=Y.F(Y.BIG, 64), fill=Y.GREEN, anchor='mm')
        img = SP(img, up, t, T(170), enter='pop', idle='float', seed=31)
    if t > T(174):
        a = E((t - T(174)) / 0.35); d = ImageDraw.Draw(img)
        Y.stroke(d, [(640, 690), (640 + 200 * a, 690 + 250 * a)], 1, Y.RED, 14, seed=2); Y.stroke(d, [(840, 690), (840 - 200 * a, 690 + 250 * a)], 1, Y.RED, 14, seed=3)
        img = SP(img, lambda b: big(b, 'CONTROCORRENTE', (740, 1110), 54, Y.RED, Y.COND), t, T(174), enter='pop', idle='wobble', seed=32, amp=0.4)
    if t > T(176): img = SP(img, lambda b: (ImageDraw.Draw(b).rounded_rectangle((150, 1260, 930, 1400), radius=26, fill=Y.GOLD), big(b, 'PRIMA H1 → SOLO A FAVORE', (540, 1330), 64, INK))[0] or b, t, T(177), enter='rise', idle='breathe', seed=33)
    img = Y.camera(img, t, CUTS[6], punches=[T(161), T(164), T(170), T(174), T(177), T(183)], shakes=[T(174)], push=0.03)
    return Y.color_flash(img, t, [T(183)], Y.GOLD, 0.1, 0.2), True
ev(T(157), 'click', 0.6); ev(T(159), 'pop', 0.5); ev(T(164), 'whoosh', 0.6); ev(T(166), 'boom', 0.3); ev(T(170), 'swoosh_up', 0.5); ev(T(174), 'glitch', 0.5); ev(T(174) + 0.1, 'stamp', 0.5)
ev(T(177), 'swipe', 0.5); ev(T(183), 'ding', 0.6)

# 8 CTA
CTA_T = [T(200), T(204), T(204) + 0.45, T(206)]
def s8(t):
    img = Y.night_bg(t); img = snow(img, t); img = Y.dust(img, t, 40, 17, Y.GOLD, 45)
    img = SP(img, lambda b: title(b, [('e tu, quale errore', 'serif', 66, Y.WHITE)], 250), t, T(184), enter='drop', idle='float', seed=46)
    if t > T(188): img = SP(img, lambda b: big(b, 'NON VUOI RIFARE?', (CX, 370), 96, Y.GOLD), t, T(188), enter='stamp', idle='breathe', seed=47, dur=0.3)
    if t < T(200):
        for k, (n, tt) in enumerate([('1', T(194)), ('2', T(195)), ('3', T(197))]):
            if t > tt:
                img = SP(img, lambda b, n=n, k=k: (ImageDraw.Draw(b).rounded_rectangle((210 + k * 240, 620, 390 + k * 240, 800), radius=24, fill=Y.GOLD), big(b, n, (300 + k * 240, 712), 130, INK))[0] or b, t, tt, enter='stamp', idle='float', seed=48 + k, dur=0.3)
        if t > T(199): img = SP(img, lambda b: big(b, 'NEI COMMENTI', (CX, 900), 80, Y.WHITE), t, T(199), enter='rise', idle='float', seed=52)
    else:
        img = Y.cta_four(img, t, CTA_T, '1 · 2 · 3', y0=560)
    return Y.camera(img, t, CUTS[7], punches=[T(188), T(194), T(195), T(197)] + CTA_T, push=0.03), True
ev(T(184), 'pop'); ev(T(188), 'stamp', 0.6); ev(T(194), 'pop_hi', 0.6); ev(T(195), 'pop_hi', 0.6); ev(T(197), 'pop_hi', 0.6); ev(T(199), 'bubble', 0.6)
ev(CTA_T[0], 'pop'); ev(CTA_T[1], 'pop_hi'); ev(CTA_T[1] + 0.05, 'bubble', 0.5); ev(CTA_T[2], 'bubble'); ev(CTA_T[3], 'swoosh_up'); ev(CTA_T[3] + 0.1, 'coin')

# 9 INVITO IN PRIVATO
def bubble_icon(d, cx, cy, s, col):
    d.rounded_rectangle((cx - s, cy - s * 0.7, cx + s, cy + s * 0.55), radius=int(s * 0.35), outline=col, width=10)
    d.polygon([(cx - s * 0.45, cy + s * 0.5), (cx - s * 0.75, cy + s * 0.95), (cx - s * 0.1, cy + s * 0.5)], fill=col)
    for k in (-1, 0, 1): d.ellipse((cx + k * s * 0.45 - 12, cy - 12 - s * 0.08, cx + k * s * 0.45 + 12, cy + 12 - s * 0.08), fill=col)
def link_icon(d, cx, cy, s, col):
    for dx in (-0.35, 0.35): d.rounded_rectangle((cx + dx * s - s * 0.45, cy - s * 0.22, cx + dx * s + s * 0.45, cy + s * 0.22), radius=int(s * 0.22), outline=col, width=10)
def s9(t):
    img = Y.night_bg(t); img = Y.light_beams(img, t); img = Y.dust(img, t, 40, 23, Y.GOLD, 45)
    img = SP(img, lambda b: title(b, [('se vuoi più', 'serif', 76, Y.WHITE), ('INFORMAZIONI', 'big', 104, Y.GOLD)], 330), t, T(211), enter='drop', idle='float', seed=34)
    if t > T(215):
        img = SP(img, lambda b: bubble_icon(ImageDraw.Draw(b), CX, 620, 130, Y.WHITE) or b, t, T(215), enter='pop', idle='float', seed=35)
        img = SP(img, lambda b: big(b, 'SCRIVIMI IN PRIVATO', (CX, 860), 76, Y.WHITE), t, T(215) + 0.1, enter='stamp', idle='breathe', seed=36, dur=0.3)
    if not TIKTOK and t > T(218):
        img = SP(img, lambda b: title(b, [('o', 'serif', 70, Y.WHITE)], 1010), t, T(218), enter='pop', idle='float', seed=37)
        img = SP(img, lambda b: link_icon(ImageDraw.Draw(b), CX, 1160, 120, Y.GOLD) or b, t, T(221), enter='pop', idle='float', seed=38)
        img = SP(img, lambda b: big(b, 'CLICCA IL LINK IN BIO', (CX, 1330), 76, Y.GOLD), t, T(219), enter='stamp', idle='breathe', seed=39, dur=0.3)
    img = Y.camera(img, t, CUTS[8], punches=[T(214), T(215), T(221)], push=0.03)
    return Y.color_flash(img, t, [T(215)], Y.GOLD, 0.1, 0.2), True
ev(T(211), 'pop'); ev(T(214), 'pop_hi', 0.5); ev(T(215), 'bubble'); ev(T(215) + 0.1, 'stamp', 0.6)
if not TIKTOK: ev(T(218), 'pop', 0.5); ev(T(221), 'click', 0.7); ev(T(219), 'stamp', 0.6)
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
NAME = 'yardfx_errori2026_25dic'
if __name__ == '__main__':
    m = sys.argv[1]; tag = 'tt' if TIKTOK else 'ig'
    if m == 'preview':
        Y.contact_sheet(frame, [float(x) for x in sys.argv[2:]], os.path.join(D, 'preview.png'), w=int(os.environ.get('PW','180')))
    elif m == 'main':
        enc(os.path.join(D, 'main.mp4'), 0, int(CUTS[8] * Y.FPS))
    elif m == 'tail':
        enc(os.path.join(D, f'tail_{tag}.mp4'), int(CUTS[8] * Y.FPS), int(DUR * Y.FPS))
    elif m == 'mix':
        S.music_piano(os.path.join(D, f'base_{tag}.wav'), DUR, seed=25)
        v = os.path.join(D, 'voce.mp3')
        if TIKTOK:
            v = os.path.join(D, 'voce_tt.wav'); Y.cut_voice(os.path.join(D, 'voce.mp3'), WORDS, LAST_TT, v)
        a = S.mix(os.path.join(D, f'audio_{tag}.m4a'), DUR, voce=v, musica=os.path.join(D, f'base_{tag}.wav'), eventi=EV, music_db=-20)
        lst = os.path.join(D, f'list_{tag}.txt'); open(lst, 'w').write(f"file 'main.mp4'\nfile 'tail_{tag}.mp4'\n")
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-i', a, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'copy', '-shortest', '-movflags', '+faststart',
                        os.path.join(D, f'{NAME}_{"tiktok" if TIKTOK else "instagram"}.mp4')], check=True)
        print('ok', DUR, len(EV))
