"""Sostitutivo del recap, sab 26/12/2026 ore 10:00: «Settimana negativa: le 4 cose che faccio subito dopo». Mindset, senza numeri del conto.
Velocità voce «giusta» (TEMPO 1.04), ~58 s, struttura in 8 pezzi.
VARIATO (elementi mai usati prima): grafico del calo dal massimo (Y.drawdown_chart) con la fila dei giorni che si colora di rosso,
titolo che si costruisce in alto a sinistra (Y.headline_build), riepilogo finale a schede (Y.summary_arrows), bivio SÌ/NO sul fondo a raggi.
MUSICA: S.music_guitar (chitarra acustica), music_db -20 (25/12 piano, 27/12 swing).
1 HOOK   TERMINALE  T0   calo dal massimo + LUN..VEN rossi · RECUPERARE SUBITO? · FERMATI
2 INTRO  POSTER     T8   le 4 cose · 1 2 3 4 · la 3 la saltano quasi tutti
3 UNO    CREMA      T27  non recupero subito: +OPERAZIONI e +LOTTO barrati · SETTIMANA STORTA -> MESE STORTO
4 DUE    QUADERNO   T51  riapro il diario: tabella ENTRATA / STOP / MOTIVO · a mente fredda
5 LOOP   NERO-ROSSO T68  il passo che CAMBIA TUTTO
6 TRE    RAGGI      T79  HO SEGUITO LE REGOLE? · SÌ -> PERDITA NORMALE · NO -> IL PROBLEMA SONO IO
7 QUATTRO TERMINALE T115 rischio a METÀ (barra che si dimezza) finché seguo le regole con calma
8 FRASE  NOTTE      T134 non decide il tuo anno · come reagisci sì + riepilogo 1-4
9 CTA    NOTTE      T145 SALVALA + 4 paletti, commenta REGOLE
10 INVITO NOTTE     T164"""
import sys, os, math, json, subprocess
sys.path.insert(0, '/home/user/bot-telegram/contenuti/yardfx_video'); import yardfx as Y; import suoni as S
from PIL import Image, ImageDraw
D = os.path.dirname(os.path.abspath(__file__))
WORDS = json.load(open(os.path.join(D, 'words.json')))
TIKTOK = os.environ.get('TIKTOK') == '1'
G = Y.make_groups(WORDS)
T = lambda i: WORDS[i][1]
LAST_TT = 170
TT_CUT = (WORDS[LAST_TT][2] + WORDS[LAST_TT + 1][1]) / 2
VEND = (TT_CUT - 0.25) if TIKTOK else WORDS[-1][2]
KEYS = {1, 5, 7, 10, 20, 26, 31, 38, 47, 50, 54, 59, 60, 62, 65, 72, 78, 84, 89, 91, 95, 101, 109, 114, 121, 122, 133, 138, 141, 143}
CUTS = [0, T(8), T(27), T(51), T(68), T(79), T(115), T(134), T(145), T(164), VEND + 0.3]
OUT_LEN = 3.8 if TIKTOK else 2.6; DUR = CUTS[-1] + OUT_LEN
TRANS = ['whip', 'tear', 'wipe', 'zoom', 'blur', 'whip_v', 'tear', 'wipe', 'zoom']
TD = 0.4
EV = []
def ev(t, n, g=1.0): EV.append((round(t, 3), n, g))
SP = Y.sprite; CX = Y.SAFE_CX; INK = Y.INK; E = Y.ease
def big(b, s, xy, size, col, font=Y.BIG): ImageDraw.Draw(b).text(xy, s, font=Y.F(font, size), fill=col, anchor='mm')
def title(b, parts, y, cx=CX): Y.mixed_title(ImageDraw.Draw(b), parts, y, cx=cx)
def card(b, box, fill, line, txt, size, col):
    d = ImageDraw.Draw(b); d.rounded_rectangle(box, radius=22, fill=fill, outline=line, width=5); big(b, txt, ((box[0] + box[2]) / 2, (box[1] + box[3]) / 2), size, col)
def crossed(d, box, a, col=Y.RED):
    Y.stroke(d, [(box[0], box[1]), (box[0] + (box[2] - box[0]) * a, box[1] + (box[3] - box[1]) * a)], 1, col, 10, seed=4)

# 1 HOOK: calo dal massimo + settimana rossa
PR = [3600, 3612, 3625, 3640, 3652, 3648, 3630, 3615, 3604, 3596, 3580, 3570, 3574, 3566]
def s1(t):
    img = Y.term_bg(); img = Y.dust(img, t, 20, 3, Y.RED, 20); d = ImageDraw.Draw(img)
    days = ['LUN', 'MAR', 'MER', 'GIO', 'VEN']; nm = min(5, int(max(0, t + 0.2) / 0.3))
    Y.day_pills(d, days, 250, active=None, marked=tuple(range(nm)), t=t, t0=-0.6, dark=True)
    img = SP(img, lambda b: title(b, [('settimana', 'serif', 80, Y.WHITE), ('NEGATIVA', 'big', 130, Y.RED)], 420), t, -0.6, enter='none', idle='float', seed=1)
    img = Y.drawdown_chart(img, PR, (170, 620, 880, 1000), E((t + 0.6) / 1.6), dd_label=None)
    if t > T(2): img = SP(img, lambda b: big(b, 'RECUPERARE SUBITO?', (CX, 1120), 80, Y.WHITE), t, T(2), enter='pop', idle='wobble', seed=2, amp=0.4)
    if t > T(7): img = SP(img, lambda b: Y.stamp(b, 'FERMATI', (CX, 1300), 150, Y.RED, -6), t, T(7), enter='stamp', idle='wobble', seed=3, dur=0.3, amp=0.4)
    img = Y.camera(img, t, 0, punches=[0.3, T(2), T(5), T(7)], shakes=[T(7)])
    return Y.color_flash(img, t, [T(7)], Y.RED, 0.15, 0.25), True
ev(0, 'boom', 0.5); ev(0.05, 'whoosh', 0.4); [ev(k * 0.3, 'tick', 0.3) for k in range(5)]; ev(T(2), 'pop', 0.6); ev(T(5), 'alert', 0.4); ev(T(7), 'stamp', 0.9); ev(T(7) + 0.05, 'boom', 0.4)

# 2 POSTER: le 4 cose
def s2(t):
    img = Y.poster_bg(t)
    img = Y.word_stack(img, [('le', 'small', T(8)), ('4 COSE', 'big', T(10)), ('che faccio io', 'small', T(12))], CX, 420, t)
    for k in range(4):
        tt = T(10) + 0.15 * k
        if t > tt:
            on3 = k == 2 and t > T(19)
            img = SP(img, lambda b, k=k, on3=on3: (ImageDraw.Draw(b).ellipse((200 + k * 180 - 70, 830, 200 + k * 180 + 70, 970), fill=Y.RED if on3 else INK), big(b, str(k + 1), (200 + k * 180, 900), 96, Y.WHITE))[0] or b, t, tt, enter='pop', idle='float', seed=4 + k)
    if t > T(19): Y.arrow(ImageDraw.Draw(img), 560, 1150, 560, 990, E((t - T(19)) / 0.4), Y.RED, 7, 3)
    if t > T(24): img = SP(img, lambda b: big(b, 'QUASI TUTTI LA SALTANO', (CX, 1210), 70, Y.RED), t, T(24), enter='rise', idle='float', seed=9)
    img = Y.camera(img, t, CUTS[1], punches=[T(10), T(19), T(26)], shakes=[T(26)], push=0.03)
    return img, False
ev(T(8), 'click', 0.6); ev(T(10), 'pop', 0.5); [ev(T(10) + 0.15 * k, 'pop_hi', 0.4) for k in range(4)]; ev(T(19), 'whoosh', 0.5); ev(T(24), 'alert', 0.5)

# 3 UNO: non recupero subito
def s3(t):
    img = Y.cream_bg()
    img = SP(img, lambda b: (Y.number_badge(ImageDraw.Draw(b), 1, (190, 300), 1.0, Y.GOLDK), ImageDraw.Draw(b).text((260, 300), 'NON RECUPERO SUBITO', font=Y.F(Y.BIG, 74), fill=INK, anchor='lm'))[0] or b, t, T(27), enter='left', idle='float', seed=10)
    for k, (s, tt, tx) in enumerate([('+ OPERAZIONI', T(33), T(36)), ('+ LOTTO', T(37), T(40))]):
        if t > tt:
            box = (230, 480 + k * 200, 850, 620 + k * 200)
            img = SP(img, lambda b, box=box, s=s: card(b, box, (255, 255, 255), INK, s, 80, INK) or b, t, tt, enter='pop', idle='float', seed=11 + k)
            if t > tx: crossed(ImageDraw.Draw(img), (box[0] - 20, box[1] + 10, box[2] + 20, box[3] - 10), E((t - tx) / 0.3))
    if t > T(44):
        img = SP(img, lambda b: card(b, (150, 960, 930, 1080), (255, 236, 200), Y.GOLDK, 'SETTIMANA STORTA', 66, INK) or b, t, T(44), enter='rise', idle='float', seed=13)
        if t > T(47): Y.arrow(ImageDraw.Draw(img), 540, 1095, 540, 1180, E((t - T(47)) / 0.3), Y.RED, 7, 3)
    if t > T(48): img = SP(img, lambda b: card(b, (150, 1195, 930, 1325), Y.RED, Y.RED, 'MESE STORTO', 84, Y.WHITE) or b, t, T(48), enter='stamp', idle='wobble', seed=14, dur=0.3, amp=0.4)
    img = Y.camera(img, t, CUTS[2], punches=[T(31), T(33), T(37), T(48)], shakes=[T(49)], push=0.03)
    return Y.color_flash(img, t, [T(49)], Y.RED, 0.1, 0.2), False
ev(T(27), 'swipe', 0.6); ev(T(31), 'pop', 0.4); ev(T(33), 'pop', 0.5); ev(T(36), 'glitch', 0.4); ev(T(37), 'pop', 0.5); ev(T(40), 'glitch', 0.4); ev(T(44), 'swoosh_up', 0.4); ev(T(47), 'whoosh', 0.4); ev(T(48), 'stamp', 0.8)

# 4 DUE: il diario
def s4(t):
    img = Y.grid_paper()
    img = SP(img, lambda b: (Y.number_badge(ImageDraw.Draw(b), 2, (190, 300), 1.0, Y.GOLDK), ImageDraw.Draw(b).text((260, 300), 'RIAPRO IL DIARIO', font=Y.F(Y.BIG, 80), fill=INK, anchor='lm'))[0] or b, t, T(51), enter='left', idle='float', seed=15)
    if t > T(55):
        def tab(b):
            d = ImageDraw.Draw(b); x0, x1, y0 = 140, 940, 460
            d.rounded_rectangle((x0, y0, x1, y0 + 520), radius=20, fill=(255, 255, 255), outline=(190, 190, 195), width=3)
            cols = [('ENTRATA', T(59)), ('STOP', T(60)), ('MOTIVO', T(62))]; cw = (x1 - x0) / 3
            for i, (h, th) in enumerate(cols):
                cx = x0 + cw * (i + 0.5)
                d.text((cx, y0 + 60), h, font=Y.F(Y.BIG, 52), fill=Y.GOLDK if t > th else (170, 170, 170), anchor='mm')
                if i: d.line([(x0 + cw * i, y0 + 20), (x0 + cw * i, y0 + 500)], fill=(220, 220, 225), width=2)
                for r in range(3):
                    if t > th + 0.15 * r: Y.stroke(d, [(cx - 90, y0 + 170 + r * 120), (cx + 90 * E((t - th - 0.15 * r) / 0.3), y0 + 170 + r * 120)], 1, INK, 5, seed=i * 3 + r)
            d.line([(x0 + 20, y0 + 110), (x1 - 20, y0 + 110)], fill=(220, 220, 225), width=2)
        img = SP(img, tab, t, T(55), enter='rise', idle='float', seed=16)
    if t > T(63): Y.hand(ImageDraw.Draw(img), 'a mente fredda', (CX, 1080), 76, Y.ICE_K if hasattr(Y, 'ICE_K') else (40, 90, 170), E((t - T(63)) / 0.6))
    if t > T(66): img = SP(img, lambda b: Y.pill(ImageDraw.Draw(b), 'SENZA GIUDICARMI', (CX, 1220), Y.GREEN_K, 56, filled=True) or b, t, T(66), enter='stamp', idle='breathe', seed=17, dur=0.3)
    img = Y.camera(img, t, CUTS[3], punches=[T(54), T(59), T(60), T(62), T(66)], push=0.03)
    return img, False
ev(T(51), 'click', 0.6); ev(T(54), 'pop', 0.5); ev(T(55), 'swoosh_up', 0.4); ev(T(59), 'click', 0.4); ev(T(60), 'click', 0.4); ev(T(62), 'click', 0.4); ev(T(63), 'whoosh', 0.3); ev(T(66), 'stamp', 0.6)

# 5 LOOP
def s5(t):
    img = Y.red_silhouette_bg(t)
    img = SP(img, lambda b: title(b, [('ma il passo che', 'serif', 76, Y.WHITE)], 700), t, T(68), enter='drop', idle='float', seed=18)
    if t > T(72): img = Y.letter_rise(img, 'CAMBIA TUTTO', (CX, 880), 140, Y.RED, t, T(72))
    if t > T(77): img = SP(img, lambda b: big(b, 'È IL PROSSIMO', (CX, 1060), 70, Y.WHITE, Y.COND), t, T(77), enter='pop', idle='float', seed=19)
    img = Y.camera(img, t, CUTS[4], punches=[T(72), T(78)], shakes=[T(78)])
    return Y.color_flash(img, t, [T(78)], Y.RED, 0.15, 0.28), True
ev(T(68), 'riser', 0.3); ev(T(72), 'boom', 0.45); ev(T(77), 'pop', 0.5); ev(T(78), 'glitch', 0.4)

# 6 TRE: il bivio
def s6(t):
    img = Y.sunburst_bg(t, col=(14, 34, 84), col2=(6, 10, 24))
    img = SP(img, lambda b: (Y.number_badge(ImageDraw.Draw(b), 3, (190, 280), 1.0, Y.GOLD), ImageDraw.Draw(b).text((260, 280), 'UNA SOLA DOMANDA', font=Y.F(Y.BIG, 74), fill=Y.WHITE, anchor='lm'))[0] or b, t, T(79), enter='left', idle='float', seed=20)
    if t > T(85): img = SP(img, lambda b: card(b, (130, 410, 950, 570), Y.GOLD, Y.GOLD, 'HO SEGUITO LE REGOLE?', 76, INK) or b, t, T(85), enter='stamp', idle='breathe', seed=21, dur=0.3)
    d = ImageDraw.Draw(img)
    if t > T(90):
        Y.arrow(d, 400, 590, 300, 720, E((t - T(90)) / 0.4), Y.GREEN, 8, 3)
        img = SP(img, lambda b: big(b, 'SÌ', (300, 790), 110, Y.GREEN), t, T(91), enter='pop', idle='float', seed=22)
        if t > T(94): img = SP(img, lambda b: card(b, (130, 880, 500, 1080), (14, 50, 30), Y.GREEN, '', 10, Y.GREEN) or (big(b, 'PERDITA', (315, 945), 64, Y.GREEN), big(b, 'NORMALE', (315, 1020), 64, Y.GREEN)) and b, t, T(94), enter='rise', idle='float', seed=23)
    if t > T(100):
        Y.arrow(ImageDraw.Draw(img), 680, 590, 780, 720, E((t - T(100)) / 0.4), Y.RED, 8, 4)
        img = SP(img, lambda b: big(b, 'NO', (780, 790), 110, Y.RED), t, T(101), enter='pop', idle='float', seed=24)
        if t > T(107): img = SP(img, lambda b: card(b, (580, 880, 950, 1080), (60, 14, 14), Y.RED, '', 10, Y.RED) or (big(b, 'IL PROBLEMA', (765, 945), 58, Y.RED), big(b, 'SONO IO', (765, 1020), 64, Y.RED)) and b, t, T(107), enter='rise', idle='float', seed=25)
    if t > T(110): img = SP(img, lambda b: Y.pill(ImageDraw.Draw(b), 'SO COSA CORREGGERE', (CX, 1240), Y.GOLD, 56, filled=True) or b, t, T(111), enter='stamp', idle='breathe', seed=26, dur=0.3)
    img = Y.camera(img, t, CUTS[5], punches=[T(84), T(89), T(91), T(95), T(101), T(109), T(114)], shakes=[T(109)], push=0.03)
    return Y.color_flash(img, t, [T(114)], Y.GOLD, 0.1, 0.2), True
ev(T(79), 'swipe', 0.6); ev(T(84), 'pop', 0.4); ev(T(85), 'stamp', 0.6); ev(T(90), 'whoosh', 0.4); ev(T(91), 'ding', 0.6); ev(T(94), 'pop', 0.4); ev(T(100), 'whoosh', 0.4); ev(T(101), 'alert', 0.5)
ev(T(107), 'pop', 0.4); ev(T(109), 'boom', 0.3); ev(T(111), 'stamp', 0.6); ev(T(114), 'ding', 0.5)

# 7 QUATTRO: rischio a metà
def s7(t):
    img = Y.term_bg(); img = Y.dust(img, t, 20, 11, Y.GREEN, 20)
    img = Y.headline_build(img, [('4 · LA SETTIMANA DOPO', T(115), None), ('ABBASSO IL RISCHIO', T(119), Y.GOLD)], t, y0=280, size=66)
    if t > T(120):
        def bar(b):
            d = ImageDraw.Draw(b); x0, x1, y = 160, 920, 720; full = x1 - x0
            w = full if t < T(122) else full * (1 - 0.5 * E((t - T(122)) / 0.6))
            d.text((x0, y - 110), 'RISCHIO PER OPERAZIONE', font=Y.F(Y.COND, 44), fill=Y.MUTE, anchor='lm')
            d.rounded_rectangle((x0, y - 50, x1, y + 50), radius=25, outline=(70, 70, 80), width=3)
            d.rounded_rectangle((x0, y - 50, x0 + w, y + 50), radius=25, fill=Y.RED if t < T(122) else Y.GREEN)
            d.text((x0 + w / 2, y), 'SOLITO' if t < T(122) else 'METÀ', font=Y.F(Y.BIG, 60), fill=Y.WHITE, anchor='mm')
        img = SP(img, bar, t, T(120), enter='rise', idle='float', seed=27)
    if t > T(122): img = SP(img, lambda b: Y.stamp(b, 'METÀ DEL SOLITO', (CX, 960), 90, Y.GREEN, -4), t, T(122) + 0.4, enter='stamp', idle='wobble', seed=28, dur=0.3, amp=0.4)
    if t > T(125): img = SP(img, lambda b: (big(b, 'FINCHÉ NON TORNO', (CX, 1150), 64, Y.WHITE), big(b, 'A SEGUIRE LE REGOLE', (CX, 1230), 64, Y.GOLD))[0] or b, t, T(125), enter='rise', idle='float', seed=29)
    if t > T(132): img = SP(img, lambda b: Y.pill(ImageDraw.Draw(b), 'CON CALMA', (CX, 1360), Y.ICE, 50) or b, t, T(132), enter='pop', idle='breathe', seed=30)
    img = Y.camera(img, t, CUTS[6], punches=[T(119), T(122), T(125), T(131)], push=0.03)
    return img, True
ev(T(115), 'swipe', 0.6); ev(T(119), 'pop', 0.5); ev(T(120), 'swoosh_up', 0.4); ev(T(122), 'whoosh', 0.5); ev(T(122) + 0.4, 'stamp', 0.7); ev(T(125), 'pop', 0.4); ev(T(132), 'ding', 0.5)

# 8 FRASE + riepilogo
def s8(t):
    img = Y.night_bg(t); img = Y.dust(img, t, 40, 13, Y.GOLD, 45)
    img = SP(img, lambda b: title(b, [('una settimana negativa', 'serif', 66, Y.WHITE)], 260), t, T(134), enter='drop', idle='float', seed=31)
    if t > T(137): img = SP(img, lambda b: big(b, 'NON DECIDE IL TUO ANNO', (CX, 370), 76, Y.WHITE), t, T(137), enter='pop', idle='float', seed=32)
    if t > T(142): img = SP(img, lambda b: big(b, 'COME REAGISCI, SÌ', (CX, 480), 96, Y.GOLD), t, T(142), enter='stamp', idle='breathe', seed=33, dur=0.3)
    rows = [('1', 'NON RECUPERARE', T(134) + 0.3, Y.RED), ('2', 'RIAPRI IL DIARIO', T(134) + 0.9, Y.ICE), ('3', 'REGOLE SEGUITE?', T(134) + 1.5, Y.GOLD), ('4', 'RISCHIO A METÀ', T(134) + 2.1, Y.GREEN)]
    img = Y.summary_arrows(img, rows, t, y0=680, gap=140)
    img = Y.camera(img, t, CUTS[7], punches=[T(137), T(142)], push=0.03)
    return Y.color_flash(img, t, [T(142)], Y.GOLD, 0.1, 0.2), True
ev(T(134), 'pop', 0.5); [ev(T(134) + 0.3 + 0.6 * k, 'swipe', 0.4) for k in range(4)]; ev(T(137), 'pop', 0.5); ev(T(142), 'stamp', 0.7); ev(T(142) + 0.05, 'trin', 0.5)

# 9 CTA
CTA_T = [T(151), T(152), T(156), T(159)]
def s9(t):
    img = Y.night_bg(t); img = Y.dust(img, t, 50, 17, Y.GOLD, 55)
    img = SP(img, lambda b: title(b, [('se ti è stata', 'serif', 80, Y.WHITE), ('UTILE', 'big', 110, Y.GOLD)], 230), t, T(145), enter='drop', idle='float', seed=46)
    if t > T(150): img = SP(img, lambda b: Y.pill(ImageDraw.Draw(b), 'SALVALA', (CX, 345), Y.GOLD, 46, filled=True) or b, t, T(150), enter='stamp', idle='breathe', seed=47, dur=0.3)
    img = Y.cta_four(img, t, CTA_T, 'REGOLE', y0=560)
    return Y.camera(img, t, CUTS[8], punches=[T(150)] + CTA_T, push=0.03), True
ev(T(145), 'pop'); ev(T(149), 'pop_hi', 0.5); ev(T(150), 'stamp', 0.6); ev(CTA_T[0], 'pop'); ev(CTA_T[1], 'pop_hi'); ev(CTA_T[1] + 0.05, 'bubble', 0.6); ev(CTA_T[2], 'bubble'); ev(CTA_T[3], 'swoosh_up'); ev(CTA_T[3] + 0.1, 'coin')

# 9 INVITO IN PRIVATO
def bubble_icon(d, cx, cy, s, col):
    d.rounded_rectangle((cx - s, cy - s * 0.7, cx + s, cy + s * 0.55), radius=int(s * 0.35), outline=col, width=10)
    d.polygon([(cx - s * 0.45, cy + s * 0.5), (cx - s * 0.75, cy + s * 0.95), (cx - s * 0.1, cy + s * 0.5)], fill=col)
    for k in (-1, 0, 1): d.ellipse((cx + k * s * 0.45 - 12, cy - 12 - s * 0.08, cx + k * s * 0.45 + 12, cy + 12 - s * 0.08), fill=col)
def link_icon(d, cx, cy, s, col):
    for dx in (-0.35, 0.35): d.rounded_rectangle((cx + dx * s - s * 0.45, cy - s * 0.22, cx + dx * s + s * 0.45, cy + s * 0.22), radius=int(s * 0.22), outline=col, width=10)
def s10(t):
    img = Y.night_bg(t); img = Y.light_beams(img, t); img = Y.dust(img, t, 40, 23, Y.GOLD, 45)
    img = SP(img, lambda b: title(b, [('se vuoi più', 'serif', 76, Y.WHITE), ('INFORMAZIONI', 'big', 104, Y.GOLD)], 330), t, T(164), enter='drop', idle='float', seed=34)
    if t > T(168):
        img = SP(img, lambda b: bubble_icon(ImageDraw.Draw(b), CX, 620, 130, Y.WHITE) or b, t, T(168), enter='pop', idle='float', seed=35)
        img = SP(img, lambda b: big(b, 'SCRIVIMI IN PRIVATO', (CX, 860), 76, Y.WHITE), t, T(168) + 0.1, enter='stamp', idle='breathe', seed=36, dur=0.3)
    if not TIKTOK and t > T(171):
        img = SP(img, lambda b: title(b, [('o', 'serif', 70, Y.WHITE)], 1010), t, T(171), enter='pop', idle='float', seed=37)
        img = SP(img, lambda b: link_icon(ImageDraw.Draw(b), CX, 1160, 120, Y.GOLD) or b, t, T(174), enter='pop', idle='float', seed=38)
        img = SP(img, lambda b: big(b, 'CLICCA IL LINK IN BIO', (CX, 1330), 76, Y.GOLD), t, T(172), enter='stamp', idle='breathe', seed=39, dur=0.3)
    img = Y.camera(img, t, CUTS[9], punches=[T(167), T(168), T(174)], push=0.03)
    return Y.color_flash(img, t, [T(168)], Y.GOLD, 0.1, 0.2), True
ev(T(164), 'pop'); ev(T(167), 'pop_hi', 0.5); ev(T(168), 'bubble'); ev(T(168) + 0.1, 'stamp', 0.6)
if not TIKTOK: ev(T(171), 'pop', 0.5); ev(T(174), 'click', 0.7); ev(T(172), 'stamp', 0.6)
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
NAME = 'yardfx_settimana_negativa_26dic'
if __name__ == '__main__':
    m = sys.argv[1]; tag = 'tt' if TIKTOK else 'ig'
    if m == 'preview':
        Y.contact_sheet(frame, [float(x) for x in sys.argv[2:]], os.path.join(D, 'preview.png'), w=int(os.environ.get('PW','180')))
    elif m == 'main':
        enc(os.path.join(D, 'main.mp4'), 0, int(CUTS[9] * Y.FPS))
    elif m == 'tail':
        enc(os.path.join(D, f'tail_{tag}.mp4'), int(CUTS[9] * Y.FPS), int(DUR * Y.FPS))
    elif m == 'mix':
        S.music_guitar(os.path.join(D, f'base_{tag}.wav'), DUR, seed=26)
        v = os.path.join(D, 'voce.mp3')
        if TIKTOK:
            v = os.path.join(D, 'voce_tt.wav'); Y.cut_voice(os.path.join(D, 'voce.mp3'), WORDS, LAST_TT, v)
        a = S.mix(os.path.join(D, f'audio_{tag}.m4a'), DUR, voce=v, musica=os.path.join(D, f'base_{tag}.wav'), eventi=EV, music_db=-20)
        lst = os.path.join(D, f'list_{tag}.txt'); open(lst, 'w').write(f"file 'main.mp4'\nfile 'tail_{tag}.mp4'\n")
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-i', a, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'copy', '-shortest', '-movflags', '+faststart',
                        os.path.join(D, f'{NAME}_{"tiktok" if TIKTOK else "instagram"}.mp4')], check=True)
        print('ok', DUR, len(EV))
