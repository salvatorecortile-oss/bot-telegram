"""Rispondo ai vostri DM #2 (dom 13/12/2026): «Da dove inizio?» -> percorso in 3 strategie base. Struttura in 8 pezzi + invito in privato.
Domande inventate su richiesta di Salvatore (12/12): «Da dove inizio?», «Quante operazioni al giorno devo fare?», «Devo guardare le news prima di entrare?»;
scelta la prima. Voce con pronuncia italiana (Y.PRONUNCE), volume/velocità uniformi, finale TikTok tagliato con Y.cut_voice.
1 HOOK   NOTTE      T0   bolla «Da dove inizio?» con puntini · la domanda che mi fate DI PIÙ · badge 1 PRIMO PASSO · STRATEGIA BASE #5 · IL TREND
2 INTRO  POSTER     T20  il PERCORSO · sentiero con 3 tappe 1-2-3 · NELL'ORDINE GIUSTO · DA ZERO
3 CORPO  TERMINALE  T34  TIME FRAME H1 · zig-zag che sale MASSIMI E MINIMI CRESCENTI -> TREND RIALZISTA -> SOLO BUY · zig-zag che scende -> SOLO SELL
4 LOOP   NERO-ROSSO T62  la direzione DA SOLA · NON BASTA
5 CORPO  QUADERNO   T69  badge 2 · #9 ROTTURA E RETEST · livello disegnato, linea che rompe, torna a toccarlo (cerchio), SOLO LÌ ENTRI
6 LOOP   RAGGI ORO  T92  il pezzo che quasi tutti SALTANO
7 CORPO  PROGETTO   T101 badge 3 · #2 LA PIN BAR · candela gigante sul livello · CANDELA DI CONFERMA · RIFIUTO CON LO SPIKE · DIREZIONE/LIVELLO/CONFERMA · UNA ALLA VOLTA · CONTO DEMO
8 CTA    NOTTE      T132 4 paletti, commenta CHECKLIST
9 INVITO NOTTE      T150 scrivimi in privato (TikTok) / + link in bio (Instagram) · outro
Base: music_synth. Transizioni: blur, tear, whip, zoom, wipe, whip_v, blur, zoom."""
import sys, os, math, json, subprocess
sys.path.insert(0, '/home/user/bot-telegram/contenuti/yardfx_video'); import yardfx as Y; import suoni as S
from PIL import Image, ImageDraw, ImageFilter
D = os.path.dirname(os.path.abspath(__file__))
WORDS = json.load(open(os.path.join(D, 'words.json')))
TIKTOK = os.environ.get('TIKTOK') == '1'
G = Y.make_groups(WORDS)
T = lambda i: WORDS[i][1]
TT_CUT = (WORDS[156][2] + WORDS[157][1]) / 2
VEND = (TT_CUT - 0.3 + 0.05) if TIKTOK else WORDS[-1][2]
KEYS = {2, 10, 12, 17, 19, 23, 26, 33, 42, 46, 50, 52, 55, 56, 58, 61, 66, 68, 70, 73, 74, 76, 79, 82, 87, 91, 96, 100, 102, 105, 108, 115, 120, 122, 123, 124, 125, 128, 131}
CUTS = [0, T(20), T(34), T(62), T(69), T(92), T(101), T(132), T(150), VEND + 0.3]
OUT_LEN = 3.8 if TIKTOK else 2.6; DUR = CUTS[-1] + OUT_LEN
TRANS = ['blur', 'tear', 'whip', 'zoom', 'wipe', 'whip_v', 'blur', 'zoom']
TD = 0.4
EV = []
def ev(t, n, g=1.0): EV.append((round(t, 3), n, g))
SP = Y.sprite; CX = Y.SAFE_CX; INK = Y.INK
def big(b, s, xy, size, col, font=Y.BIG): ImageDraw.Draw(b).text(xy, s, font=Y.F(font, size), fill=col, anchor='mm')
def title(b, parts, y, cx=CX): Y.mixed_title(ImageDraw.Draw(b), parts, y, cx=cx)

def badge(img, n, xy, t, t0, col=Y.GOLD):
    if t <= t0: return img
    d = ImageDraw.Draw(img); x, y = xy; a = Y.back(min(1, (t - t0) / 0.35)); r = 46 * a * (1 + 0.04 * math.sin((t - t0) * 4))
    d.ellipse((x - r, y - r, x + r, y + r), fill=col); d.text((x, y), str(n), font=Y.F(Y.BIG, int(60 * a) + 1), fill=Y.DARK, anchor='mm')
    return img
def chat_bubble(img, t, t0, t_txt, y, text):
    a = Y.ease((t - t0) / 0.4)
    if a <= 0: return img
    d = ImageDraw.Draw(img); x0, x1 = 150, 870; yy = y + 60 * (1 - a)
    d.rounded_rectangle((x0, yy, x1, yy + 190), radius=50, fill=(38, 44, 66), outline=(90, 100, 140), width=3)
    d.polygon([(x0 + 40, yy + 170), (x0 + 10, yy + 230), (x0 + 110, yy + 185)], fill=(38, 44, 66))
    if t < t_txt:
        for k in range(3):
            o = 0.5 + 0.5 * math.sin(t * 9 - k * 0.9); c = tuple(int(120 + 110 * o) for _ in range(3))
            d.ellipse((CX - 70 + k * 70 - 16, yy + 95 - 16 - 8 * o, CX - 70 + k * 70 + 16, yy + 95 + 16 - 8 * o), fill=c)
    else:
        f = Y.F(Y.SERIF, 84); d.text((CX, yy + 95), text, font=f, fill=Y.WHITE, anchor='mm')
    return img

# 1 HOOK NOTTE
def s1(t):
    img = Y.night_bg(t); img = Y.dust(img, t, 45, 3, Y.GOLD, 45); img = Y.spotlight(img, CX, 60, 900, 600, 60)
    img = chat_bubble(img, t, -0.6, -0.4, 260, '«Da dove inizio?»')
    img = SP(img, lambda b: title(b, [('la domanda che', 'serif', 66, Y.WHITE), ('MI FATE DI PIÙ', 'big', 96, Y.GOLD)], 610), t, -0.3, enter='rise', idle='float', seed=1)
    if t > T(11):
        img = badge(img, 1, (CX, 820), t, T(11))
        img = SP(img, lambda b: big(b, 'PRIMO PASSO', (CX, 940), 96, Y.WHITE), t, T(11), enter='pop', idle='float', seed=2)
    if t > T(14): img = SP(img, lambda b: title(b, [('strategia base', 'serif', 66, Y.WHITE), ('#5', 'big', 120, Y.GOLD)], 1100), t, T(14), enter='left', idle='float', seed=3)
    if t > T(19): img = SP(img, lambda b: Y.glow_text(b, 'IL TREND', (CX, 1290), 150, Y.GREEN), t, T(19), enter='stamp', idle='breathe', seed=4, dur=0.3)
    img = Y.camera(img, t, 0, punches=[T(2), T(10), T(11), T(17), T(19)], shakes=[T(19)])
    return Y.color_flash(img, t, [T(19)], Y.GREEN, 0.12, 0.25), True
ev(0, 'bubble', 0.8); ev(0.05, 'pop', 0.5); [ev(-0.1 + 0 * k, 'tick', 0.2) for k in range(1)]; ev(T(3), 'swoosh_up', 0.5); ev(T(10), 'pop_hi', 0.5)
ev(T(11), 'pop'); ev(T(11) + 0.1, 'ding', 0.5); ev(T(14), 'swipe', 0.6); ev(T(17), 'click', 0.6); ev(T(19), 'stamp', 0.8); ev(T(19) + 0.05, 'boom', 0.4)

# 2 POSTER: il percorso
def s2(t):
    img = Y.poster_bg(t)
    img = SP(img, lambda b: title(b, [('il', 'serif', 80, INK), ('PERCORSO', 'big', 130, INK)], 340), t, T(20), enter='drop', idle='float', seed=5)
    d = ImageDraw.Draw(img)
    pts = [(250, 900), (520, 700), (790, 560)]
    if t > T(25):
        a = Y.ease((t - T(25)) / 0.9)
        seg = [(250, 1000)] + pts; k = a * (len(seg) - 1); i = int(k)
        line = seg[:i + 1] + ([(seg[i][0] + (seg[i + 1][0] - seg[i][0]) * (k - i), seg[i][1] + (seg[i + 1][1] - seg[i][1]) * (k - i))] if i < len(seg) - 1 else [])
        for j in range(len(line) - 1):
            x0, y0 = line[j]; x1, y1 = line[j + 1]; L = math.hypot(x1 - x0, y1 - y0); n = int(L / 30)
            for m in range(n):
                if m % 2 == 0: d.line([(x0 + (x1 - x0) * m / n, y0 + (y1 - y0) * m / n), (x0 + (x1 - x0) * (m + 1) / n, y0 + (y1 - y0) * (m + 1) / n)], fill=Y.GOLDK, width=8)
        for j, p in enumerate(pts): img = badge(img, j + 1, p, t, T(25) + 0.3 * (j + 1))
    if t > T(27): img = SP(img, lambda b: title(b, [("nell'ordine", 'serif', 70, INK), ('GIUSTO', 'big', 110, Y.GOLDK)], 1150), t, T(27), enter='rise', idle='float', seed=6)
    if t > T(31): img = SP(img, lambda b: Y.stamp(b, 'DA ZERO', (CX, 1340), 110, Y.RED, -5), t, T(32), enter='stamp', idle='wobble', seed=7, dur=0.3, amp=0.4)
    img = Y.camera(img, t, CUTS[1], punches=[T(23), T(26), T(28), T(33)], shakes=[T(33)])
    return Y.color_flash(img, t, [T(28)], Y.GOLD, 0.1, 0.2), False
ev(T(20), 'pop', 0.5); ev(T(23), 'pop_hi', 0.6); [ev(T(25) + 0.3 * (k + 1), 'pop', 0.6) for k in range(3)]; ev(T(27), 'swoosh_up', 0.5); ev(T(28), 'ding', 0.5); ev(T(32), 'stamp', 0.8)

# 3 TERMINALE: direzione su H1
def zz(img, pts, t, t0, col, dur=1.0):
    a = Y.ease((t - t0) / dur)
    if a <= 0: return img
    k = a * (len(pts) - 1); i = int(k)
    line = pts[:i + 1] + ([(pts[i][0] + (pts[i + 1][0] - pts[i][0]) * (k - i), pts[i][1] + (pts[i + 1][1] - pts[i][1]) * (k - i))] if i < len(pts) - 1 else [])
    g = Image.new('L', (Y.W, Y.H), 0); ImageDraw.Draw(g).line(line, fill=255, width=16, joint='curve')
    img = Image.composite(Image.new('RGB', (Y.W, Y.H), col), img, g.filter(ImageFilter.GaussianBlur(9)).point(lambda v: v // 2))
    d = ImageDraw.Draw(img); d.line(line, fill=col, width=8, joint='curve')
    for j in range(1, i + 1): x, y = pts[j]; d.ellipse((x - 11, y - 11, x + 11, y + 11), fill=Y.WHITE, outline=col, width=4)
    return img
UP = [(170, 760), (300, 640), (380, 700), (510, 560), (590, 620), (720, 470), (840, 420)]
DN = [(170, 1060), (300, 1180), (380, 1120), (510, 1260), (590, 1200), (720, 1350), (840, 1400)]
def s3(t):
    img = Y.term_bg(); img = Y.light_sweep(img, t + 0.8, 3.4, 200, 30); img = Y.dust(img, t, 20, 11, Y.ICE, 25)
    img = SP(img, lambda b: title(b, [('leggi la', 'serif', 60, Y.WHITE), ('DIREZIONE', 'big', 96, Y.GOLD)], 270), t, T(40), enter='drop', idle='float', seed=8)
    if t > T(44): img = Y.chip(img, 'TIME FRAME H1', (CX, 380), t, T(44)) if False else SP(img, lambda b: big(b, 'TIME FRAME H1', (CX, 380), 60, Y.ICE, Y.COND), t, T(44), enter='pop', idle='float', seed=9)
    img = zz(img, UP, t, T(47), Y.GREEN, 1.4)
    d = ImageDraw.Draw(img)
    if t > T(47): img = SP(img, lambda b: big(b, 'MASSIMI E MINIMI CRESCENTI', (CX, 840), 54, Y.WHITE, Y.COND), t, T(47), enter='rise', idle='float', seed=10)
    if t > T(51): img = SP(img, lambda b: title(b, [('TREND RIALZISTA', 'big', 66, Y.GREEN), ('→ SOLO BUY', 'big', 66, Y.WHITE)], 920), t, T(51), enter='left', idle='float', seed=11)
    img = zz(img, DN, t, T(56), Y.RED, 1.4)
    if t > T(56): img = SP(img, lambda b: big(b, 'DECRESCENTI', (CX, 1000), 54, Y.WHITE, Y.COND), t, T(56), enter='rise', idle='float', seed=12)
    if t > T(57): img = SP(img, lambda b: title(b, [('TREND RIBASSISTA', 'big', 66, Y.RED), ('→ SOLO SELL', 'big', 66, Y.WHITE)], 1480), t, T(57), enter='left', idle='float', seed=13)
    img = Y.camera(img, t, CUTS[2], punches=[T(46), T(52), T(55), T(58), T(61)], shakes=[T(55), T(61)], push=0.04)
    img = Y.color_flash(img, t, [T(55)], Y.GREEN, 0.12, 0.22)
    return Y.color_flash(img, t, [T(61)], Y.RED, 0.12, 0.22), True
ev(T(40), 'swipe', 0.5); ev(T(42), 'pop', 0.5); ev(T(44), 'click', 0.7); [ev(T(47) + k * 0.23, 'tick', 0.3) for k in range(6)]; ev(T(51), 'swoosh_up', 0.6); ev(T(55), 'ding', 0.7)
[ev(T(56) + k * 0.23, 'tick', 0.3) for k in range(6)]; ev(T(57), 'whoosh', 0.5); ev(T(61), 'boom', 0.5); ev(T(61) + 0.05, 'stamp', 0.6)

# 4 LOOP rosso
def s4(t):
    img = Y.red_silhouette_bg(t)
    img = SP(img, lambda b: title(b, [('ma la direzione', 'serif', 80, Y.WHITE)], 620), t, T(62), enter='drop', idle='float', seed=14)
    if t > T(65): img = SP(img, lambda b: big(b, 'DA SOLA', (CX, 800), 150, Y.WHITE), t, T(65), enter='pop', idle='float', seed=15)
    if t > T(67): img = SP(img, lambda b: big(b, 'NON BASTA', (CX, 1000), 170, Y.RED), t, T(67), enter='stamp', idle='wobble', seed=16, dur=0.3, amp=0.4)
    img = Y.camera(img, t, CUTS[3], punches=[T(65), T(68)], shakes=[T(68)])
    return Y.color_flash(img, t, [T(68)], Y.RED, 0.16, 0.3), True
ev(T(62), 'riser', 0.3); ev(T(65), 'pop'); ev(T(67), 'stamp'); ev(T(68), 'glitch', 0.5); ev(T(68) + 0.05, 'boom', 0.5)

# 5 QUADERNO: rottura e retest
LVL = 960
RR = [(170, 1250), (300, 1120), (390, 1180), (520, 1010), (600, 800), (680, 700), (760, LVL - 8), (830, 760), (880, 640)]
def s5(t):
    img = Y.grid_paper(); img = badge(img, 2, (CX - 260, 300), t, T(69))
    img = SP(img, lambda b: big(b, 'SECONDO PASSO', (CX + 70, 300), 76, INK), t, T(69), enter='pop', idle='float', seed=17)
    if t > T(72): img = SP(img, lambda b: title(b, [('#9', 'big', 100, Y.GOLDK), ('rottura e retest', 'serif', 72, INK)], 450), t, T(72), enter='left', idle='float', seed=18)
    d = ImageDraw.Draw(img)
    if t > T(79):
        Y.stroke(d, [(150, LVL), (880, LVL)], Y.ease((t - T(79)) / 0.5), Y.GOLDK, 7, seed=7)
        d.text((150, LVL + 40), 'LIVELLO', font=Y.F(Y.COND, 40), fill=Y.GOLDK, anchor='lm')
    seg = RR[:4]
    if t > T(80): seg = RR[:4 + int(min(2, 2 * (t - T(82)) / 0.4)) if t > T(82) else 4]
    if t > T(85): seg = RR[:6 + int(min(1, (t - T(85)) / 0.4)) + 1] if t < T(88) else RR
    if t > T(77): Y.stroke(d, seg, 1, INK, 8, seed=9)
    if t > T(82): img = SP(img, lambda b: big(b, 'ROMPE', (700, 620), 70, Y.GREEN_K), t, T(82), enter='pop', idle='float', seed=19)
    d = ImageDraw.Draw(img)
    if t > T(87): Y.circle(d, 760, LVL - 8, 70, 60, Y.ease((t - T(87)) / 0.4), Y.RED, 7, seed=3)
    if t > T(85): img = SP(img, lambda b: title(b, [('torna a', 'serif', 56, INK), ('TOCCARLO', 'big', 70, Y.RED)], 1110, cx=720), t, T(85), enter='rise', idle='float', seed=20)
    if t > T(89): img = SP(img, lambda b: Y.stamp(b, 'SOLO LÌ ENTRI', (CX, 1380), 100, Y.GREEN_K, -4), t, T(89), enter='stamp', idle='wobble', seed=21, dur=0.3, amp=0.4)
    img = Y.camera(img, t, CUTS[4], punches=[T(73), T(79), T(82), T(87), T(91)], shakes=[T(91)], push=0.03)
    return Y.color_flash(img, t, [T(91)], Y.GREEN, 0.12, 0.24), False
ev(T(69), 'pop'); ev(T(72), 'swipe', 0.6); ev(T(76), 'pop_hi', 0.5); ev(T(77), 'click', 0.5); ev(T(79), 'swoosh_up', 0.5); ev(T(82), 'boom', 0.4); ev(T(82) + 0.05, 'pop')
ev(T(85), 'whoosh', 0.5); ev(T(87), 'click', 0.7); ev(T(89), 'stamp', 0.8); ev(T(91), 'ding', 0.6)

# 6 RAGGI: loop
def s6(t):
    img = Y.sunburst_bg(t); img = Y.dust(img, t, 40, 5, Y.GOLD, 40)
    img = SP(img, lambda b: title(b, [("e poi c'è il", 'serif', 78, Y.WHITE), ('PEZZO', 'big', 140, Y.GOLD)], 640), t, T(92), enter='drop', idle='float', seed=22)
    if t > T(97): img = SP(img, lambda b: title(b, [('che quasi tutti', 'serif', 74, Y.WHITE)], 880), t, T(97), enter='rise', idle='float', seed=23)
    if t > T(100): img = Y.letter_rise(img, 'SALTANO', (CX, 1060), 170, Y.RED, t, T(100))
    img = Y.camera(img, t, CUTS[5], punches=[T(96), T(100)], shakes=[T(100)])
    return Y.color_flash(img, t, [T(100)], Y.RED, 0.14, 0.28), True
ev(T(92), 'pop', 0.5); ev(T(96), 'boom', 0.4); ev(T(97), 'swoosh_up', 0.4); ev(T(100), 'riser', 0.3); ev(T(100) + 0.2, 'glitch', 0.5)

# 7 PROGETTO: la pin bar
def gold_pill(b, w, x, y):
    d = ImageDraw.Draw(b); d.rounded_rectangle((x - 125, y - 40, x + 125, y + 40), radius=40, fill=Y.GOLD); d.text((x, y), w, font=Y.F(Y.COND, 44), fill=Y.DARK, anchor='mm')
def pinbar(img, t, t0):
    a = Y.ease((t - t0) / 0.6)
    if a <= 0: return img
    d = ImageDraw.Draw(img); x = CX; lvl = 900
    d.line([(200, lvl), (820, lvl)], fill=Y.GOLD, width=5)
    top = 600; body_b = 690; wick_l = lvl + 10
    yb = body_b + (wick_l - body_b) * a
    d.line([(x, top - 20), (x, yb)], fill=Y.WHITE, width=10)
    d.rectangle((x - 60, top, x + 60, body_b), fill=Y.GREEN)
    return img
def s7(t):
    img = Y.blueprint_bg(t); img = Y.dust(img, t, 25, 21, Y.WHITE, 30); img = badge(img, 3, (CX - 250, 280), t, T(101))
    img = SP(img, lambda b: big(b, 'TERZO PASSO', (CX + 70, 280), 80, Y.WHITE), t, T(101), enter='pop', idle='float', seed=24)
    if t > T(104): img = SP(img, lambda b: title(b, [('#2', 'big', 100, Y.GOLD), ('la pin bar', 'serif', 76, Y.WHITE)], 430), t, T(104), enter='left', idle='float', seed=25)
    if t > T(107): img = pinbar(img, t, T(107))
    if t > T(113): img = SP(img, lambda b: big(b, 'CANDELA DI CONFERMA', (CX, 985), 66, Y.WHITE, Y.COND), t, T(113), enter='rise', idle='float', seed=26)
    d = ImageDraw.Draw(img)
    if t > T(119): Y.circle(d, CX, 870, 80, 70, Y.ease((t - T(119)) / 0.4), Y.RED, 7, seed=4)
    if t > T(117): img = SP(img, lambda b: title(b, [('rifiuto con lo', 'serif', 56, Y.WHITE), ('SPIKE', 'big', 80, Y.RED)], 1115), t, T(117), enter='pop', idle='float', seed=27)
    for k, (w, i) in enumerate([('DIREZIONE', 123), ('LIVELLO', 124), ('CONFERMA', 125)]):
        if t > T(i):
            x = 230 + k * 280
            img = SP(img, lambda b, w=w, x=x: gold_pill(b, w, x, 1250), t, T(i), enter='pop', idle='float', seed=28 + k)
    if t > T(126): img = SP(img, lambda b: big(b, 'UNA ALLA VOLTA', (CX, 1350), 74, Y.WHITE), t, T(126), enter='rise', idle='float', seed=31)
    if t > T(129): img = SP(img, lambda b: Y.stamp(b, 'CONTO DEMO', (CX, 1455), 66, Y.GOLD, -4), t, T(129), enter='stamp', idle='wobble', seed=32, dur=0.3, amp=0.4)
    img = Y.camera(img, t, CUTS[6], punches=[T(105), T(108), T(115), T(120), T(125), T(131)], shakes=[T(120)], push=0.035)
    return Y.color_flash(img, t, [T(120)], Y.RED, 0.12, 0.22), True
ev(T(101), 'pop'); ev(T(104), 'swipe', 0.6); ev(T(107), 'swoosh_up', 0.5); ev(T(108), 'pop_hi', 0.6); ev(T(113), 'whoosh', 0.4); ev(T(115), 'ding', 0.5); ev(T(117), 'pop', 0.6); ev(T(119), 'click', 0.7); ev(T(120), 'boom', 0.4)
[ev(T(i), 'pop', 0.7) for i in (123, 124, 125)]; ev(T(126), 'swoosh_up', 0.5); ev(T(129), 'stamp', 0.7)

# 8 CTA NOTTE
CTA_T = [T(137), T(140), T(142), T(145)]
def s8(t):
    img = Y.night_bg(t); img = Y.dust(img, t, 50, 17, Y.GOLD, 55)
    img = SP(img, lambda b: title(b, [('se ti è stata', 'serif', 80, Y.WHITE), ('UTILE', 'big', 110, Y.GOLD)], 300), t, T(132), enter='drop', idle='float', seed=33)
    img = Y.cta_four(img, t, CTA_T, 'CHECKLIST', y0=480)
    return Y.camera(img, t, CUTS[7], punches=CTA_T, push=0.03), True
ev(T(132), 'pop'); ev(T(136), 'pop_hi', 0.5); ev(CTA_T[0], 'pop'); ev(CTA_T[1], 'pop_hi'); ev(CTA_T[1] + 0.05, 'bubble', 0.6); ev(CTA_T[2], 'bubble'); ev(T(143), 'pop', 0.6); ev(CTA_T[3], 'swoosh_up'); ev(CTA_T[3] + 0.1, 'coin')

# 9 INVITO IN PRIVATO
def bubble_icon(d, cx, cy, s, col):
    d.rounded_rectangle((cx - s, cy - s * 0.7, cx + s, cy + s * 0.55), radius=int(s * 0.35), outline=col, width=10)
    d.polygon([(cx - s * 0.45, cy + s * 0.5), (cx - s * 0.75, cy + s * 0.95), (cx - s * 0.1, cy + s * 0.5)], fill=col)
    for k in (-1, 0, 1): d.ellipse((cx + k * s * 0.45 - 12, cy - 12 - s * 0.08, cx + k * s * 0.45 + 12, cy + 12 - s * 0.08), fill=col)
def link_icon(d, cx, cy, s, col):
    for dx in (-0.35, 0.35): d.rounded_rectangle((cx + dx * s - s * 0.45, cy - s * 0.22, cx + dx * s + s * 0.45, cy + s * 0.22), radius=int(s * 0.22), outline=col, width=10)
def s9(t):
    img = Y.night_bg(t); img = Y.light_beams(img, t); img = Y.dust(img, t, 40, 23, Y.GOLD, 45)
    img = SP(img, lambda b: title(b, [('se vuoi più', 'serif', 76, Y.WHITE), ('INFORMAZIONI', 'big', 104, Y.GOLD)], 330), t, T(150), enter='drop', idle='float', seed=34)
    if t > T(154):
        img = SP(img, lambda b: bubble_icon(ImageDraw.Draw(b), CX, 620, 130, Y.WHITE) or b, t, T(154), enter='pop', idle='float', seed=35)
        img = SP(img, lambda b: big(b, 'SCRIVIMI IN PRIVATO', (CX, 860), 92, Y.WHITE), t, T(154) + 0.1, enter='stamp', idle='breathe', seed=36, dur=0.3)
    if not TIKTOK and t > T(157):
        img = SP(img, lambda b: title(b, [('o', 'serif', 70, Y.WHITE)], 1010), t, T(157), enter='pop', idle='float', seed=37)
        img = SP(img, lambda b: link_icon(ImageDraw.Draw(b), CX, 1160, 120, Y.GOLD) or b, t, T(160), enter='pop', idle='float', seed=38)
        img = SP(img, lambda b: big(b, 'CLICCA IL LINK IN BIO', (CX, 1330), 88, Y.GOLD), t, T(158), enter='stamp', idle='breathe', seed=39, dur=0.3)
    img = Y.camera(img, t, CUTS[8], punches=[T(153), T(154), T(160)], push=0.03)
    return Y.color_flash(img, t, [T(154)], Y.GOLD, 0.1, 0.2), True
ev(T(150), 'pop'); ev(T(153), 'pop_hi', 0.5); ev(T(154), 'bubble'); ev(T(154) + 0.1, 'stamp', 0.6)
if not TIKTOK: ev(T(157), 'pop', 0.5); ev(T(160), 'click', 0.7); ev(T(158), 'stamp', 0.6)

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
NAME = 'yardfx_dm2_da_dove_inizio'
if __name__ == '__main__':
    m = sys.argv[1]; tag = 'tt' if TIKTOK else 'ig'
    if m == 'preview':
        Y.contact_sheet(frame, [float(x) for x in sys.argv[2:]], os.path.join(D, 'preview.png'), w=int(os.environ.get('PW','180')))
    elif m == 'main':
        enc(os.path.join(D, 'main.mp4'), 0, int(CUTS[8] * Y.FPS))
    elif m == 'tail':
        enc(os.path.join(D, f'tail_{tag}.mp4'), int(CUTS[8] * Y.FPS), int(DUR * Y.FPS))
    elif m == 'mix':
        S.music_synth(os.path.join(D, f'base_{tag}.wav'), DUR, 100)
        v = os.path.join(D, 'voce.mp3')
        if TIKTOK:
            v = os.path.join(D, 'voce_tt.wav'); Y.cut_voice(os.path.join(D, 'voce.mp3'), WORDS, 156, v)
        a = S.mix(os.path.join(D, f'audio_{tag}.m4a'), DUR, voce=v, musica=os.path.join(D, f'base_{tag}.wav'), eventi=EV, music_db=-17)
        lst = os.path.join(D, f'list_{tag}.txt'); open(lst, 'w').write(f"file 'main.mp4'\nfile 'tail_{tag}.mp4'\n")
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-i', a, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'copy', '-shortest', '-movflags', '+faststart',
                        os.path.join(D, f'{NAME}_{"tiktok" if TIKTOK else "instagram"}.mp4')], check=True)
        print('ok', DUR, len(EV))
