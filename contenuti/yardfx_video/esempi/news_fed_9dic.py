"""News day mer 9/12/2026: decisione FED alle 20:00. Struttura in 8 pezzi.
Dati (5/12): rialzo atteso di 0,25 punti (probabilità 91-99% secondo i future), nuove proiezioni (dot plot) per il 2027;
oro venerdì 4/12 a 3.782 (Kitco), livello chiave 3.800, sotto 3.700.
VARIATO: base nuova S.music_clock (tic-tac e battito), elementi della libreria non usati di recente: orologio luminoso,
testata «Dossier FED» (masthead), barre probabilità, dot plot disegnato a mano, catena causa-effetto, moneta sull'asse (level_plank), sondaggio.
1 HOOK   NOTTE        T0   orologio + 20:00 · la FED DECIDE · già SICURO · E SE SBAGLIA?
2 INTRO  POSTER       T14  testata Dossier FED · cosa GUARDARE stasera sull'ORO
3 CORPO  TERMINALE    T20  scheda calendario in prospettiva con lente FED 20:00 · +0,25 · barra probabilità sopra il 90%
4 LOOP   NERO-ROSSO   T39  il rialzo conta MENO di quello che pensi
5 CORPO  QUADERNO     T48  DOT PLOT a puntini (2026/2027) · catena tassi -> dollaro -> oro · timbro DI SOLITO, NON SEMPRE
6 LOOP   RAGGI ORO    T91  il LIVELLO da guardare
7 CORPO  TERMINALE    T98  moneta ORO sull'asse 3.800 + grafico: SOPRA allunga / SOTTO verso 3.700
8 CTA    NOTTE        T113 sondaggio SOPRA o SOTTO + 4 paletti"""
import sys, os, math, json, random
sys.path.insert(0, '/home/user/bot-telegram/contenuti/yardfx_video'); import yardfx as Y; import suoni as S
from PIL import Image, ImageDraw, ImageFilter
D = os.path.dirname(os.path.abspath(__file__))
WORDS = json.load(open(os.path.join(D, 'words.json')))
for i, s in [(36, '90'), (102, '3.800.'), (112, '3.700.')]: WORDS[i][0] = s
G = Y.make_groups(WORDS)
T = lambda i: WORDS[i][1]
VEND = WORDS[-1][2]
KEYS = {2, 5, 10, 13, 17, 19, 25, 27, 29, 36, 38, 41, 43, 47, 50, 51, 55, 60, 63, 68, 70, 75, 77, 80, 82, 86, 88, 90, 95, 97, 100, 102, 103, 106, 107, 112, 117, 119, 120, 123, 126, 128, 130}
CUTS = [0, T(14), T(20), T(39), T(48), T(91), T(98), T(113), VEND + 0.3]
OUT_LEN = 4.2; DUR = CUTS[-1] + OUT_LEN
TRANS = ['zoom', 'tear', 'blur', 'whip', 'wipe', 'whip_v', 'zoom']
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
PRICE = (3782.0, 3.5)
def poll_safe(d, y):
    for i, (s, c) in enumerate([('SOPRA', Y.GREEN), ('SOTTO', Y.RED)]):
        x0 = 120 + i * 410; d.rounded_rectangle((x0, y, x0 + 370, y + 190), radius=30, fill=tuple(int(v * 0.25) for v in c), outline=c, width=5)
        d.text((x0 + 185, y + 95), s, font=Y.F(Y.BIG, 84), fill=c, anchor='mm')
    d.text((CX, y + 95), 'o', font=Y.F(Y.SERIF, 64), fill=Y.WHITE, anchor='mm')

# ---------- S1 NOTTE: stasera alle 20 ----------
def s1(t):
    img = Y.night_bg(t); img = Y.dust(img, t, 45, 3, Y.GOLD, 45); img = Y.spotlight(img, CX, 60, 900, 600, 60)
    img = Y.clock_hands(img, CX, 500, 120, t, Y.GOLD, 1.4)
    img = SP(img, lambda b: title(b, [('stasera alle', 'serif', 84, Y.WHITE)], 290), t, -0.4, enter='drop', idle='float', seed=1)
    img = SP(img, lambda b: Y.glow_text(b, '20:00', (CX, 780), 190, Y.GOLD), t, -0.3, enter='stamp', idle='breathe', seed=2, dur=0.3)
    img = SP(img, lambda b: title(b, [('la', 'serif', 76, Y.MUTE), ('FED', 'big', 110, Y.GOLD), ('DECIDE', 'big', 110, Y.WHITE)], 990), t, T(3), enter='left', idle='float', seed=3)
    if T(6) <= t: img = SP(img, lambda b: title(b, [('il mercato è già', 'serif', 64, Y.WHITE), ('SICURO', 'big', 84, Y.GREEN)], 1150), t, T(6), enter='rise', idle='float', seed=4)
    if t > T(11): img = Y.letter_rise(img, 'E SE SBAGLIA?', (CX, 1320), 120, Y.RED, t, T(11))
    img = Y.camera(img, t, 0, punches=[T(2), T(4), T(10), T(13)], shakes=[T(13)])
    img = Y.color_flash(img, t, [T(4)], Y.GOLD, 0.12, 0.25)
    return Y.color_flash(img, t, [T(13)], Y.RED, 0.16, 0.3), True
ev(0, 'boom', 0.6); ev(0.05, 'stamp', 0.5); [ev(0.3 + k * 0.68, 'tick', 0.35) for k in range(5)]; ev(T(3), 'swipe', 0.6); ev(T(4), 'pop'); ev(T(6), 'swoosh_up', 0.4); ev(T(10), 'ding', 0.5); ev(T(11), 'riser', 0.3); ev(T(13), 'glitch', 0.6); ev(T(13) + 0.05, 'boom', 0.5)

# ---------- S2 POSTER: dossier FED ----------
def s2(t):
    img = Y.poster_bg(t, dark=True); d = ImageDraw.Draw(img)
    Y.masthead(d, 'Dossier FED', 'MER 9 · 20:00', True, 170)
    img = SP(img, lambda b: title(b, [('ti spiego', 'serif', 90, Y.WHITE)], 480), t, T(14), enter='drop', idle='float', seed=5)
    img = SP(img, lambda b: big(b, 'COSA GUARDARE', (CX, 660), 120, Y.GOLD), t, T(16), enter='pop', idle='float', seed=6)
    img = SP(img, lambda b: title(b, [('stasera', 'serif', 80, Y.WHITE), ("SULL'ORO", 'big', 110, Y.GOLD)], 860), t, T(18), enter='rise', idle='float', seed=7)
    if t > T(19): img = SP(img, lambda b: Y.gold_coin(ImageDraw.Draw(b), CX, 1130, 110) or b, t, T(19), enter='spin', idle='breathe', seed=8)
    img = Y.camera(img, t, CUTS[1], punches=[T(16), T(19)], shakes=[T(19)])
    return Y.color_flash(img, t, [T(19)], Y.GOLD, 0.12, 0.25), True
ev(CUTS[1], 'whoosh', 0.7); ev(T(14), 'click', 0.5); ev(T(16), 'pop'); ev(T(18), 'swoosh_up', 0.5); ev(T(19), 'coin', 0.7); ev(T(19) + 0.05, 'ding', 0.5)

# ---------- S3 TERMINALE: calendario + probabilità ----------
ROWS = [('MER 9', '20:00', 'FED: decisione tassi'), ('GIO 10', '14:30', 'Inflazione CPI')]
QUAD = [(100, 470), (980, 520), (990, 900), (90, 870)]
def s3(t):
    img = Y.term_bg(); img = Y.light_sweep(img, t + 0.8, 3.4, 200, 30); img = Y.dust(img, t, 20, 11, Y.ICE, 25)
    Y.price_widget(ImageDraw.Draw(img), *PRICE)
    rows = [[(g, Y.GOLD), (h, Y.WHITE), n] for g, h, n in ROWS]
    card = Y.ui_card(rows, ['', '', ''], '', 900, highlight=0 if t > T(25) else None, col_w=[190, 160, 550])
    q = Y.card_flip_quad(QUAD, t, CUTS[2]); img = Y.perspective(img, card, q)
    if t > T(25):
        ry = card.info['row_y'][0]; rh = card.info['rh']
        pts = [Y.map_point(card, q, x, y) for x, y in [(40, ry + 8), (860, ry + 8), (860, ry + rh - 8), (40, ry + rh - 8)]]
        xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
        img = Y.zoom_callout(img, (min(xs), min(ys), max(xs), max(ys)), (CX, 1020), 1.0, (t - T(25)) / 0.4)
    if t > T(29): solid_pill(img, 'RIALZO +0,25', 1200, Y.GOLD, t, T(29), 70)
    if t > T(31):
        d = ImageDraw.Draw(img); x0, x1, y = 160, 860, 1380; a = Y.ease((t - T(31)) / 0.5); pv = min(91, 91 * Y.ease((t - T(32)) / 1.0)) if t > T(32) else 0
        d.rounded_rectangle((x0, y - 40, x1, y + 40), radius=40, fill=Y.CARD, outline=Y.CARD_LINE, width=3)
        if pv > 0: d.rounded_rectangle((x0 + 6, y - 34, x0 + 6 + (x1 - x0 - 12) * pv / 100, y + 34), radius=34, fill=Y.GREEN)
        d.text((x0, y - 80), 'PROBABILITÀ', font=Y.F(Y.COND, 44), fill=Y.MUTE, anchor='lm')
        if t > T(34): d.text((x1, y - 80), 'SOPRA IL 90%', font=Y.F(Y.BIG, 56), fill=Y.GREEN, anchor='rm')
    img = Y.camera(img, t, CUTS[2], punches=[T(25), T(27), T(29), T(36)], shakes=[T(29)], push=0.04)
    return Y.color_flash(img, t, [T(29), T(36)], Y.GOLD, 0.12, 0.25), True
ev(CUTS[2], 'swipe'); ev(CUTS[2] + 0.05, 'whoosh', 0.5); ev(T(25), 'click', 0.8); ev(T(25) + 0.05, 'pop_hi', 0.6); ev(T(29), 'stamp', 0.6); ev(T(31), 'swipe', 0.5); [ev(T(32) + k * 0.1, 'tick', 0.35) for k in range(10)]; ev(T(36), 'ding', 0.7)

# ---------- S4 NERO-ROSSO: loop ----------
def s4(t):
    img = Y.red_silhouette_bg(t)
    img = SP(img, lambda b: title(b, [('ma il', 'serif', 86, Y.WHITE), ('RIALZO', 'big', 130, Y.WHITE)], 560), t, T(39), enter='drop', idle='float', seed=9)
    img = SP(img, lambda b: title(b, [('conta', 'serif', 86, Y.WHITE), ('MENO', 'big', 170, Y.RED)], 790), t, T(42), enter='stamp', idle='wobble', seed=10, dur=0.3, amp=0.4)
    img = SP(img, lambda b: title(b, [('di quello che', 'serif', 76, Y.WHITE), ('PENSI', 'big', 110, Y.GOLD)], 1010), t, T(44), enter='rise', idle='float', seed=11)
    img = Y.camera(img, t, CUTS[3], punches=[T(41), T(43), T(47)], shakes=[T(43)])
    return Y.color_flash(img, t, [T(43)], Y.RED, 0.16, 0.3), True
ev(CUTS[3], 'boom', 0.6); ev(T(39), 'riser', 0.3); ev(T(41), 'pop'); ev(T(42), 'stamp'); ev(T(43), 'glitch', 0.5); ev(T(44), 'swoosh_up', 0.5); ev(T(47), 'pop_hi')

# ---------- S5 QUADERNO: dot plot + catena ----------
DOTS = [(0, [3.75, 3.75, 4.0, 4.0, 4.0, 4.0, 4.25, 4.25, 4.25, 4.25, 4.25, 4.5]), (1, [3.5, 3.75, 4.0, 4.0, 4.25, 4.25, 4.25, 4.5, 4.5, 4.5, 4.75, 5.0])]
def s5(t):
    img = Y.grid_paper(); d = ImageDraw.Draw(img)
    if t < T(69):
        img = SP(img, lambda b: title(b, [('conta il', 'serif', 90, INK), ('DOT PLOT', 'big', 130, Y.GOLDK)], 320), t, T(48), enter='drop', idle='float', seed=12)
        d = ImageDraw.Draw(img)
        if t > T(52):
            a = Y.ease((t - T(52)) / 0.5); x0, x1, y0, y1 = 200, 860, 560, 1240
            Y.stroke(d, [(x0, y0), (x0, y1), (x1, y1)], a, INK, 5, seed=13)
            for k, v in enumerate([3.5, 4.0, 4.5, 5.0]):
                yy = y1 - (v - 3.25) / 2.0 * (y1 - y0); d.text((x0 - 16, yy), f'{v:.2f}'.replace('.', ',') + '%', font=Y.F(Y.COND, 40), fill=(110, 110, 110), anchor='rm')
            for col_i, vals in DOTS:
                cx = 420 + col_i * 260
                if t > T(66): d.text((cx, y1 + 40), '2026' if col_i == 0 else '2027', font=Y.F(Y.BIG, 50), fill=Y.GOLDK if col_i else INK, anchor='mm')
                cnt = {}
                for j, v in enumerate(vals):
                    tt = T(55) + col_i * 1.4 + j * 0.09
                    if t < tt: continue
                    k = cnt.get(v, 0); cnt[v] = k + 1; yy = y1 - (v - 3.25) / 2.0 * (y1 - y0); xx = cx - 70 + k * 40
                    r = 16 * min(1, (t - tt) / 0.15); d.ellipse((xx - r, yy - r, xx + r, yy + r), fill=Y.GOLDK if col_i else INK)
        if t > T(57): Y.hand(d, 'ogni puntino = un membro della FED', (CX, 1390), 54, INK, Y.ease((t - T(57)) / 0.6))
    else:
        img = SP(img, lambda b: title(b, [('più', 'serif', 90, INK), ('RIALZI', 'big', 120, Y.RED), ('in vista', 'serif', 80, INK)], 330), t, T(69), enter='drop', idle='float', seed=14) if t < T(81) else \
              SP(img, lambda b: title(b, [('meno', 'serif', 90, INK), ('RIALZI', 'big', 120, Y.GREEN_K)], 330), t, T(81), enter='drop', idle='float', seed=15)
        d = ImageDraw.Draw(img)
        items = [('banca', 'tassi'), ('dollaro', 'dollaro'), ('lingotto', 'oro')]
        Y.chain(d, items, 700, t, T(69), (T(77) - T(69)) / 2, INK, False)
        if t < T(81):
            for k, (x, up, tt) in enumerate([(CX - 250, True, T(70)), (CX, True, T(75)), (CX + 250, False, T(79))]):
                if t > tt: Y.arrow(d, x + 100, 820 if up else 600, x + 100, 600 if up else 820, Y.ease((t - tt) / 0.4), Y.RED if not up else Y.GREEN_K, 7, 20 + k)
            if t > T(79): Y.hand(d, "pesano sull'oro", (CX, 1000), 58, Y.RED, Y.ease((t - T(79)) / 0.5))
        else:
            for k, (x, up, tt) in enumerate([(CX - 250, False, T(81)), (CX, False, T(82)), (CX + 250, True, T(84))]):
                if t > tt: Y.arrow(d, x + 100, 820 if up else 600, x + 100, 600 if up else 820, Y.ease((t - tt) / 0.4), Y.GREEN_K if up else Y.RED, 7, 30 + k)
            if t > T(85): Y.hand(d, "l'oro può respirare", (CX, 1000), 58, Y.GREEN_K, Y.ease((t - T(85)) / 0.5))
        img = SP(img, lambda b: Y.stamp(b, 'DI SOLITO, NON SEMPRE', (CX, 1260), 76, Y.RED, -4), t, T(73) if t < T(87) else T(87), enter='stamp', idle='wobble', seed=16, dur=0.3, amp=0.4) if T(73) <= t < T(81) or t >= T(87) else img
    img = Y.camera(img, t, CUTS[4], punches=[T(50), T(55), T(60), T(68), T(70), T(77), T(80), T(82), T(86), T(88), T(90)], shakes=[T(80), T(90)], push=0.035)
    img = Y.color_flash(img, t, [T(80)], Y.RED, 0.1, 0.2); img = Y.color_flash(img, t, [T(86)], Y.GREEN, 0.1, 0.2)
    return Y.flash(img, t, [T(69)], 0.15), False
ev(CUTS[4], 'swipe', 0.6); ev(T(48), 'pop'); ev(T(50), 'ding', 0.5); ev(T(52), 'swoosh_up', 0.4); [ev(T(55) + j * 0.09, 'tick', 0.3) for j in range(12)]; [ev(T(55) + 1.4 + j * 0.09, 'tick', 0.3) for j in range(12)]
ev(T(57), 'click', 0.4); ev(T(66), 'pop_hi', 0.5); ev(T(69), 'whoosh', 0.6); ev(T(70), 'pop'); ev(T(73), 'stamp', 0.6); ev(T(75), 'pop'); ev(T(77), 'pop_hi', 0.5); ev(T(79), 'swoosh_up', 0.4); ev(T(80), 'boom', 0.4)
ev(T(81), 'whoosh', 0.5); ev(T(82), 'pop'); ev(T(84), 'pop_hi'); ev(T(86), 'ding', 0.6); ev(T(87), 'stamp', 0.6)

# ---------- S6 RAGGI ORO: loop ----------
def s6(t):
    img = Y.sunburst_bg(t); img = Y.dust(img, t, 40, 5, Y.GOLD, 40)
    img = SP(img, lambda b: title(b, [("e poi c'è il", 'serif', 86, Y.WHITE)], 620), t, T(91), enter='drop', idle='float', seed=17)
    img = Y.letter_rise(img, 'LIVELLO', (CX, 820), 190, Y.GOLD, t, T(95))
    img = SP(img, lambda b: title(b, [('da', 'serif', 80, Y.WHITE), ('GUARDARE', 'big', 110, Y.WHITE)], 1030), t, T(96), enter='rise', idle='float', seed=18)
    img = Y.camera(img, t, CUTS[5], punches=[T(95), T(97)], shakes=[T(95)])
    return Y.color_flash(img, t, [T(95)], Y.GOLD, 0.15, 0.3), True
ev(CUTS[5], 'swoosh_up', 0.6); ev(T(91), 'pop', 0.5); ev(T(95), 'boom', 0.5); ev(T(96), 'pop'); ev(T(97), 'pop_hi', 0.5)

# ---------- S7 TERMINALE: moneta sull'asse 3.800 ----------
def s7(t):
    img = Y.term_bg(); img = Y.light_sweep(img, t + 0.2, 3.2, 200, 30)
    Y.price_widget(ImageDraw.Draw(img), *PRICE)
    img = SP(img, lambda b: title(b, [('il livello', 'serif', 70, Y.MUTE), ('CHIAVE', 'big', 90, Y.WHITE)], 340), t, T(98), enter='drop', idle='float', seed=19)
    tb = T(107) + 0.3 if t > T(107) else None
    img = Y.level_plank(img, t, tb, '3.800', CX, 820, 600, Y.WHITE)
    if t > T(102): img = SP(img, lambda b: Y.glow_text(b, '3.800', (CX, 560), 130, Y.GOLD), t, T(102), enter='stamp', idle='breathe', seed=20, dur=0.3)
    d = ImageDraw.Draw(img)
    if T(103) <= t < T(107):
        Y.arrow(d, CX + 280, 760, CX + 280, 520, Y.ease((t - T(103)) / 0.4), Y.GREEN, 8, 40)
        solid_pill(img, 'SOPRA: PUÒ ALLUNGARE', 1180, Y.GREEN, t, T(103), 58)
    if t >= T(107):
        Y.arrow(d, CX + 280, 880, CX + 280, 1240, Y.ease((t - T(107)) / 0.4), Y.RED, 8, 41)
        solid_pill(img, 'SOTTO: VERSO 3.700', 1360, Y.RED, t, T(107), 58)
    img = Y.camera(img, t, CUTS[6], punches=[T(100), T(102), T(103), T(107), T(112)], shakes=[T(107) + 0.3], push=0.04)
    img = Y.color_flash(img, t, [T(103)], Y.GREEN, 0.12, 0.22)
    return Y.color_flash(img, t, [T(107) + 0.3], Y.RED, 0.14, 0.25), True
ev(CUTS[6], 'swipe'); ev(T(98), 'pop', 0.5); ev(T(99) + 0.2, 'click', 0.7); ev(T(102), 'stamp', 0.6); ev(T(103), 'swoosh_up', 0.6); ev(T(106), 'ding', 0.5); ev(T(107), 'swipe', 0.5); ev(T(107) + 0.3, 'glitch', 0.5); ev(T(107) + 0.35, 'boom', 0.5); ev(T(112), 'pop_hi', 0.5)

# ---------- S8 NOTTE: sondaggio + CTA ----------
CTA_T = [T(120), T(123), T(125), T(130)]
def s8(t):
    img = Y.night_bg(t); img = Y.dust(img, t, 50, 17, Y.GOLD, 55)
    if t < T(120):
        img = SP(img, lambda b: title(b, [('secondo te', 'serif', 86, Y.WHITE), ('STASERA', 'big', 110, Y.GOLD)], 460), t, T(113), enter='drop', idle='float', seed=21)
        img = SP(img, lambda b: poll_safe(ImageDraw.Draw(b), 820) or b, t, T(117), enter='pop', idle='float', seed=22)
        return Y.camera(img, t, CUTS[7], punches=[T(115), T(117), T(119)], push=0.03), True
    img = SP(img, lambda b: title(b, [('scrivi', 'serif', 80, Y.WHITE), ('SOPRA o SOTTO', 'big', 96, Y.GOLD)], 420), t, T(120), enter='drop', idle='float', seed=23)
    img = Y.cta_four(img, t, CTA_T, 'SOPRA/SOTTO', y0=640)
    return Y.camera(img, t, CUTS[7], punches=CTA_T, push=0.03), True
ev(CUTS[7], 'swoosh_up'); ev(T(113), 'pop'); ev(T(115), 'pop_hi', 0.5); ev(T(117), 'bubble'); ev(T(119), 'bubble', 0.6); ev(T(120) - 0.05, 'whoosh', 0.5)
ev(CTA_T[0], 'pop'); ev(CTA_T[1], 'pop_hi'); ev(CTA_T[1] + 0.05, 'bubble', 0.6); ev(CTA_T[2], 'bubble'); ev(T(126), 'pop', 0.5); ev(T(128), 'pop', 0.5); ev(CTA_T[3], 'swoosh_up'); ev(CTA_T[3] + 0.1, 'coin')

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
NAME = 'yardfx_news_fed_9dic'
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
        S.music_clock(os.path.join(D, 'base.wav'), DUR, 88)
        a = S.mix(os.path.join(D, 'audio.m4a'), DUR, voce=os.path.join(D, 'voce.mp3'), musica=os.path.join(D, 'base.wav'), eventi=EV, music_db=-17)
        for tag in ['ig', 'tt']:
            lst = os.path.join(D, f'list_{tag}.txt'); open(lst, 'w').write(f"file 'main.mp4'\nfile 'outro_{tag}.mp4'\n")
            subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-i', a, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'copy', '-shortest', '-movflags', '+faststart',
                            os.path.join(D, f'{NAME}_{"instagram" if tag == "ig" else "tiktok"}.mp4')], check=True)
        print('ok', DUR, len(EV))
