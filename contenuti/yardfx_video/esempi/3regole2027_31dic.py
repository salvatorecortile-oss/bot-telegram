"""Le 3 regole che porto nel 2027 (gio 31/12/2026 ore 10:00). Nate dai 3 errori del video del 25/12 (confermate da Salvatore):
1 aspetto la conferma della candela (rifiuto dello spike, engulfing, cambio di carattere + ritracciamento 50%), buy e sell;
2 entro senza paura, esco senza fretta; 3 niente contro trend (H1 sale -> solo buy, scende -> solo sell). La prima entro i primi 10 s.
Pronuncia: «change of character» evitato -> «cambio di carattere». CTA: commenta con una parola il tuo obiettivo per il 2027.
1 HOOK   NOTTE      T0   2027 · 3 REGOLE · PAGATE CON UNO STOP · 1 ASPETTO LA CONFERMA
2 UNO    TERMINALE  T21  ENTRATO PRIMA DELLA CHIUSURA (barrato) · 3 conferme disegnate (spike, engulfing, cambio di carattere 50%) · BUY E SELL
3 LOOP   NERO-ROSSO T61  LA SECONDA · MI È COSTATA DI PIÙ
4 DUE    CREMA      T72  SENZA PAURA · SENZA FRETTA · IL PIANO DICE ENTRA -> ENTRO / TIENI -> TENGO · USCITA ANTICIPATA barrata
5 TRE    BLUEPRINT  T101 CONTRO TREND barrato · H1 SALE -> SOLO BUY · H1 SCENDE -> SOLO SELL · inversione = più stop
6 FRASE  NOTTE      T133 riepilogo 3 schede · IL DIFFICILE È RISPETTARLE · BUON 2027
7 CTA    NOTTE      T144 (commenta OBIETTIVO) · 8 INVITO T171
MUSICA: S.music_synth, music_db -20 (30/12 lofi, 29/12 dembow)."""
import sys, os, math, json, subprocess
sys.path.insert(0, '/home/user/bot-telegram/contenuti/yardfx_video'); import yardfx as Y; import suoni as S
from PIL import Image, ImageDraw
D = os.path.dirname(os.path.abspath(__file__))
WORDS = json.load(open(os.path.join(D, 'words.json')))
TIKTOK = os.environ.get('TIKTOK') == '1'
G = Y.make_groups(WORDS)
T = lambda i: WORDS[i][1]
LAST_TT = 177
TT_CUT = (WORDS[LAST_TT][2] + WORDS[LAST_TT + 1][1]) / 2
VEND = (TT_CUT - 0.25) if TIKTOK else WORDS[-1][2]
KEYS = {1, 5, 8, 12, 15, 18, 20, 24, 28, 32, 37, 40, 45, 50, 56, 60, 63, 69, 75, 79, 85, 89, 92, 98, 104, 105, 113, 117, 123, 128, 135, 139, 143}
CUTS = [0, T(21), T(61), T(72), T(101), T(133), T(144), T(171), VEND + 0.3]
OUT_LEN = 3.8 if TIKTOK else 2.6; DUR = CUTS[-1] + OUT_LEN
TRANS = ['tear', 'whip_v', 'zoom', 'wipe', 'blur', 'zoom', 'wipe']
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
def crossed(d, box, a, col=Y.RED): Y.stroke(d, [(box[0], box[1]), (box[0] + (box[2] - box[0]) * a, box[1] + (box[3] - box[1]) * a)], 1, col, 10, seed=4)
def head(b, n, s, dark=True, size=72):
    d = ImageDraw.Draw(b); Y.number_badge(d, n, (175, 290), 1.0, Y.GOLD if dark else Y.GOLDK)
    d.text((245, 290), s, font=Y.F(Y.BIG, size), fill=Y.WHITE if dark else INK, anchor='lm'); return b
def candle(d, x, o, c, h, l, w=34, col=None):
    col = col or (Y.GREEN if c >= o else Y.RED)
    d.line([(x, h), (x, l)], fill=col, width=5); d.rectangle((x - w / 2, min(o, c), x + w / 2, max(o, c) if abs(o - c) > 4 else min(o, c) + 4), fill=col)

# 1 HOOK
def s1(t):
    img = Y.night_bg(t); img = Y.dust(img, t, 60, 3, Y.GOLD, 70)
    img = Y.letter_rise(img, '2027', (CX, 330), 220, Y.GOLD, t, -0.3)
    img = SP(img, lambda b: big(b, '3 REGOLE', (CX, 520), 110, Y.WHITE), t, T(0), enter='pop', idle='float', seed=1)
    if t > T(8): img = SP(img, lambda b: Y.stamp(b, 'PAGATE CON UNO STOP', (CX, 700), 80, Y.RED, -5), t, T(8), enter='stamp', idle='wobble', seed=2, dur=0.3, amp=0.4)
    if t > T(13):
        img = SP(img, lambda b: (Y.number_badge(ImageDraw.Draw(b), 1, (CX, 920), 1.6, Y.GOLD), None)[0] or b, t, T(13), enter='pop', idle='float', seed=3)
        if t > T(15): img = SP(img, lambda b: (big(b, 'ASPETTO LA CONFERMA', (CX, 1080), 80, Y.WHITE), big(b, 'DELLA CANDELA', (CX, 1170), 90, Y.GOLD))[0] or b, t, T(15), enter='rise', idle='float', seed=4)
    img = Y.camera(img, t, 0, punches=[0.3, T(1), T(12), T(14), T(18)], shakes=[T(12)])
    return Y.color_flash(img, t, [T(12)], Y.RED, 0.12, 0.22), True
ev(0, 'boom', 0.6); ev(0.05, 'riser', 0.3); ev(T(0), 'pop', 0.5); ev(T(8), 'stamp', 0.9); ev(T(13), 'ding', 0.6); ev(T(15), 'swoosh_up', 0.4); ev(T(18), 'pop', 0.5)

# 2 UNO: le conferme
def s2(t):
    img = Y.term_bg(); img = Y.dust(img, t, 20, 5, Y.GOLD, 20)
    img = SP(img, lambda b: head(b, 1, 'LA CONFERMA', size=78), t, T(21), enter='left', idle='float', seed=5)
    if t > T(23):
        img = SP(img, lambda b: card(b, (150, 380, 930, 480), (60, 14, 14), Y.RED, 'ENTRATO PRIMA DELLA CHIUSURA', 50, Y.RED), t, T(23), enter='pop', idle='float', seed=6)
        if t > T(28): crossed(ImageDraw.Draw(img), (170, 395, 910, 465), E((t - T(28)) / 0.3))
    d = ImageDraw.Draw(img)
    items = [(T(35), 'RIFIUTO DELLO SPIKE', 0), (T(38), 'ENGULFING', 1), (T(42), 'CAMBIO DI CARATTERE + 50%', 2)]
    for tt, lab, k in items:
        if t < tt - 0.2: continue
        y0 = 540 + k * 230; a = E((t - tt + 0.2) / 0.3)
        d.rounded_rectangle((150, y0, 930, y0 + 200), radius=22, fill=(22, 24, 30), outline=Y.GOLD if a > 0.9 else (80, 80, 90), width=4)
        d.text((380, y0 + 100), lab, font=Y.F(Y.BIG, 50 if k < 2 else 42), fill=Y.WHITE, anchor='lm')
        cx = 260
        if k == 0: candle(d, cx - 30, y0 + 120, y0 + 100, y0 + 90, y0 + 185, 30, Y.GREEN); candle(d, cx + 30, y0 + 110, y0 + 60, y0 + 50, y0 + 125, 30)
        if k == 1: candle(d, cx - 30, y0 + 90, y0 + 120, y0 + 80, y0 + 130, 28); candle(d, cx + 30, y0 + 130, y0 + 60, y0 + 50, y0 + 140, 44)
        if k == 2:
            pts = [(cx - 80, y0 + 40), (cx - 40, y0 + 120), (cx - 10, y0 + 80), (cx + 25, y0 + 170), (cx + 80, y0 + 60)]
            d.line(pts, fill=Y.GOLD, width=5)
            for xx in range(cx - 80, cx + 90, 16): d.line([(xx, y0 + 125), (xx + 8, y0 + 125)], fill=Y.ICE, width=3)
    if t > T(53): img = SP(img, lambda b: Y.pill(ImageDraw.Draw(b), 'BUY E SELL', (CX, 1300), Y.GOLD, 58, filled=True) or b, t, T(53), enter='stamp', idle='breathe', seed=7, dur=0.3)
    img = Y.camera(img, t, CUTS[1], punches=[T(24), T(28), T(37), T(40), T(45), T(56), T(60)], push=0.03)
    return img, True
ev(T(21), 'swipe', 0.6); ev(T(23), 'alert', 0.4); ev(T(28), 'glitch', 0.4); ev(T(35) - 0.2, 'pop', 0.5); ev(T(38) - 0.2, 'pop', 0.5); ev(T(42) - 0.2, 'pop', 0.5); ev(T(53), 'stamp', 0.6)

# 3 LOOP
def s3(t):
    img = Y.red_silhouette_bg(t)
    img = SP(img, lambda b: title(b, [('ma la', 'serif', 90, Y.WHITE), ('SECONDA', 'big', 130, Y.WHITE)], 640), t, T(61), enter='drop', idle='float', seed=8)
    if t > T(65): img = Y.letter_rise(img, 'MI È COSTATA DI PIÙ', (CX, 850), 100, Y.RED, t, T(65))
    img = Y.camera(img, t, CUTS[2], punches=[T(63), T(69)], shakes=[T(71)])
    return Y.color_flash(img, t, [T(71)], Y.RED, 0.12, 0.22), True
ev(T(61), 'riser', 0.3); ev(T(63), 'pop', 0.5); ev(T(65), 'boom', 0.4); ev(T(71), 'glitch', 0.4)

# 4 DUE
def s4(t):
    img = Y.cream_bg()
    img = SP(img, lambda b: head(b, 2, 'SENZA PAURA', dark=False, size=80), t, T(72), enter='left', idle='float', seed=9)
    if t > T(77): img = SP(img, lambda b: ImageDraw.Draw(b).text((245, 380), 'E SENZA FRETTA', font=Y.F(Y.BIG, 64), fill=Y.GOLDK, anchor='lm') or b, t, T(77), enter='left', idle='float', seed=10)
    if t > T(80):
        img = SP(img, lambda b: (card(b, (130, 500, 950, 640), (255, 255, 255), INK), ImageDraw.Draw(b).text((170, 570), 'IL PIANO DICE ENTRA', font=Y.F(Y.BIG, 52), fill=INK, anchor='lm'), ImageDraw.Draw(b).text((910, 570), '→ ENTRO' if t > T(85) else '', font=Y.F(Y.BIG, 56), fill=Y.GREEN_K, anchor='rm'))[0], t, T(80), enter='rise', idle='float', seed=11)
    if t > T(86):
        img = SP(img, lambda b: (card(b, (130, 680, 950, 820), (255, 255, 255), INK), ImageDraw.Draw(b).text((170, 750), 'DICE TIENI', font=Y.F(Y.BIG, 52), fill=INK, anchor='lm'), ImageDraw.Draw(b).text((910, 750), '→ TENGO' if t > T(89) else '', font=Y.F(Y.BIG, 56), fill=Y.GREEN_K, anchor='rm'))[0], t, T(86), enter='rise', idle='float', seed=12)
    if t > T(90):
        img = SP(img, lambda b: card(b, (150, 900, 930, 1040), (255, 228, 226), Y.RED, 'USCITA ANTICIPATA', 66, Y.RED), t, T(90), enter='pop', idle='float', seed=13)
        if t > T(91): crossed(ImageDraw.Draw(img), (170, 915, 910, 1025), E((t - T(91)) / 0.3))
    if t > T(96): img = SP(img, lambda b: Y.hand(ImageDraw.Draw(b), 'per paura di restituire', (CX, 1160), 64, (40, 90, 170), E((t - T(96)) / 0.6)) or b, t, T(96), enter='none', idle='float', seed=14)
    img = Y.camera(img, t, CUTS[3], punches=[T(75), T(79), T(85), T(89), T(92)], shakes=[T(92)], push=0.03)
    return img, False
ev(T(72), 'click', 0.6); ev(T(77), 'pop', 0.4); ev(T(80), 'swoosh_up', 0.4); ev(T(85), 'ding', 0.4); ev(T(86), 'swoosh_up', 0.4); ev(T(89), 'ding', 0.4); ev(T(90), 'alert', 0.4); ev(T(91), 'glitch', 0.4); ev(T(96), 'whoosh', 0.3)

# 5 TRE
def s5(t):
    img = Y.blueprint_bg(t)
    img = SP(img, lambda b: head(b, 3, 'CON IL TREND', size=78), t, T(101), enter='left', idle='float', seed=15)
    if t > T(103):
        img = SP(img, lambda b: card(b, (150, 380, 930, 480), (60, 14, 14), Y.RED, 'CONTRO TREND', 60, Y.RED), t, T(103), enter='pop', idle='float', seed=16)
        if t > T(105): crossed(ImageDraw.Draw(img), (170, 395, 910, 465), E((t - T(105)) / 0.3))
    d = ImageDraw.Draw(img)
    if t > T(106):
        a = E((t - T(106)) / 0.6); pts = [(180, 820), (290, 740), (360, 780), (480, 660), (550, 700), (680, 570)]
        n = max(2, int(len(pts) * a)); d.line(pts[:n], fill=Y.GREEN, width=7)
        d.text((720, 600), 'H1 SALE', font=Y.F(Y.BIG, 50), fill=Y.GREEN, anchor='lm')
        if t > T(113): d.rounded_rectangle((700, 650, 930, 720), radius=35, fill=Y.GREEN); d.text((815, 685), 'SOLO BUY', font=Y.F(Y.BIG, 44), fill=(255, 255, 255), anchor='mm')
    if t > T(115):
        a = E((t - T(115)) / 0.6); pts = [(180, 900), (290, 980), (360, 940), (480, 1060), (550, 1020), (680, 1150)]
        n = max(2, int(len(pts) * a)); d.line(pts[:n], fill=Y.RED, width=7)
        d.text((720, 1080), 'H1 SCENDE', font=Y.F(Y.BIG, 50), fill=Y.RED, anchor='lm')
        if t > T(117): d.rounded_rectangle((700, 1130, 930, 1200), radius=35, fill=Y.RED); d.text((815, 1165), 'SOLO SELL', font=Y.F(Y.BIG, 44), fill=(255, 255, 255), anchor='mm')
    if t > T(123): img = SP(img, lambda b: Y.stamp(b, 'INVERSIONE = PIÙ STOP', (CX, 1330), 70, Y.RED, -4), t, T(123), enter='stamp', idle='wobble', seed=17, dur=0.3, amp=0.4)
    img = Y.camera(img, t, CUTS[4], punches=[T(104), T(108), T(113), T(117), T(128)], shakes=[T(128)], push=0.03)
    return Y.color_flash(img, t, [T(128)], Y.RED, 0.1, 0.2), True
ev(T(101), 'swipe', 0.6); ev(T(103), 'alert', 0.4); ev(T(105), 'glitch', 0.4); ev(T(106), 'swoosh_up', 0.4); ev(T(113), 'ding', 0.5); ev(T(115), 'whoosh', 0.4); ev(T(117), 'ding', 0.5); ev(T(123), 'stamp', 0.8)

# 6 FRASE
def s6(t):
    img = Y.night_bg(t); img = Y.dust(img, t, 60, 13, Y.GOLD, 70)
    rows = [('1', 'CONFERMA', T(133) + 0.2, Y.GOLD), ('2', 'NIENTE PAURA', T(133) + 0.6, Y.GREEN), ('3', 'CON IL TREND', T(133) + 1.0, Y.ICE)]
    img = Y.summary_arrows(img, rows, t, y0=330, gap=140)
    if t > T(136): img = SP(img, lambda b: (big(b, 'IL DIFFICILE', (CX, 820), 80, Y.WHITE), big(b, 'È RISPETTARLE OGNI GIORNO', (CX, 910), 64, Y.WHITE))[0] or b, t, T(136), enter='rise', idle='float', seed=18)
    if t > T(142): img = Y.letter_rise(img, 'BUON 2027', (CX, 1120), 140, Y.GOLD, t, T(142))
    img = Y.camera(img, t, CUTS[5], punches=[T(137), T(139), T(143)], push=0.03)
    return Y.color_flash(img, t, [T(143)], Y.GOLD, 0.12, 0.25), True
[ev(T(133) + 0.2 + 0.4 * k, 'swipe', 0.35) for k in range(3)]; ev(T(136), 'pop', 0.5); ev(T(142), 'boom', 0.5); ev(T(143), 'trin', 0.7)

# 7 CTA
CTA_T = [T(150), T(151), T(155), T(166)]
def s7(t):
    img = Y.night_bg(t); img = Y.dust(img, t, 50, 17, Y.GOLD, 55)
    img = SP(img, lambda b: title(b, [('se ti è stato', 'serif', 80, Y.WHITE), ('UTILE', 'big', 110, Y.GOLD)], 230), t, T(144), enter='drop', idle='float', seed=46)
    if t > T(149): img = SP(img, lambda b: Y.pill(ImageDraw.Draw(b), 'SALVALO', (CX, 345), Y.GOLD, 46, filled=True) or b, t, T(149), enter='stamp', idle='breathe', seed=47, dur=0.3)
    img = Y.cta_four(img, t, CTA_T, 'OBIETTIVO', y0=560)
    return Y.camera(img, t, CUTS[6], punches=[T(149)] + CTA_T, push=0.03), True
ev(T(144), 'pop'); ev(T(148), 'pop_hi', 0.5); ev(T(149), 'stamp', 0.6); ev(CTA_T[0], 'pop'); ev(CTA_T[1], 'pop_hi'); ev(CTA_T[1] + 0.05, 'bubble', 0.6); ev(CTA_T[2], 'bubble'); ev(CTA_T[3], 'swoosh_up'); ev(CTA_T[3] + 0.1, 'coin')

# 9 INVITO IN PRIVATO
def bubble_icon(d, cx, cy, s, col):
    d.rounded_rectangle((cx - s, cy - s * 0.7, cx + s, cy + s * 0.55), radius=int(s * 0.35), outline=col, width=10)
    d.polygon([(cx - s * 0.45, cy + s * 0.5), (cx - s * 0.75, cy + s * 0.95), (cx - s * 0.1, cy + s * 0.5)], fill=col)
    for k in (-1, 0, 1): d.ellipse((cx + k * s * 0.45 - 12, cy - 12 - s * 0.08, cx + k * s * 0.45 + 12, cy + 12 - s * 0.08), fill=col)
def link_icon(d, cx, cy, s, col):
    for dx in (-0.35, 0.35): d.rounded_rectangle((cx + dx * s - s * 0.45, cy - s * 0.22, cx + dx * s + s * 0.45, cy + s * 0.22), radius=int(s * 0.22), outline=col, width=10)
def s10(t):
    img = Y.night_bg(t); img = Y.light_beams(img, t); img = Y.dust(img, t, 40, 23, Y.GOLD, 45)
    img = SP(img, lambda b: title(b, [('se vuoi più', 'serif', 76, Y.WHITE), ('INFORMAZIONI', 'big', 104, Y.GOLD)], 330), t, T(171), enter='drop', idle='float', seed=34)
    if t > T(175):
        img = SP(img, lambda b: bubble_icon(ImageDraw.Draw(b), CX, 620, 130, Y.WHITE) or b, t, T(175), enter='pop', idle='float', seed=35)
        img = SP(img, lambda b: big(b, 'SCRIVIMI IN PRIVATO', (CX, 860), 76, Y.WHITE), t, T(175) + 0.1, enter='stamp', idle='breathe', seed=36, dur=0.3)
    if not TIKTOK and t > T(178):
        img = SP(img, lambda b: title(b, [('o', 'serif', 70, Y.WHITE)], 1010), t, T(178), enter='pop', idle='float', seed=37)
        img = SP(img, lambda b: link_icon(ImageDraw.Draw(b), CX, 1160, 120, Y.GOLD) or b, t, T(181), enter='pop', idle='float', seed=38)
        img = SP(img, lambda b: big(b, 'CLICCA IL LINK IN BIO', (CX, 1330), 76, Y.GOLD), t, T(179), enter='stamp', idle='breathe', seed=39, dur=0.3)
    img = Y.camera(img, t, CUTS[7], punches=[T(174), T(175), T(181)], push=0.03)
    return Y.color_flash(img, t, [T(175)], Y.GOLD, 0.1, 0.2), True
ev(T(171), 'pop'); ev(T(174), 'pop_hi', 0.5); ev(T(175), 'bubble'); ev(T(175) + 0.1, 'stamp', 0.6)
if not TIKTOK: ev(T(178), 'pop', 0.5); ev(T(181), 'click', 0.7); ev(T(179), 'stamp', 0.6)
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

SC = [s1, s2, s3, s4, s5, s6, s7, s10]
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
    img = Y.captions_pop(img, t, WORDS, G, KEYS, dark, end=CUTS[6] - 0.05)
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
NAME = 'yardfx_3regole2027_31dic'
if __name__ == '__main__':
    m = sys.argv[1]; tag = 'tt' if TIKTOK else 'ig'
    if m == 'preview':
        Y.contact_sheet(frame, [float(x) for x in sys.argv[2:]], os.path.join(D, 'preview.png'), w=int(os.environ.get('PW','180')))
    elif m == 'main':
        enc(os.path.join(D, 'main.mp4'), 0, int(CUTS[7] * Y.FPS))
    elif m == 'tail':
        enc(os.path.join(D, f'tail_{tag}.mp4'), int(CUTS[7] * Y.FPS), int(DUR * Y.FPS))
    elif m == 'mix':
        S.music_synth(os.path.join(D, f'base_{tag}.wav'), DUR)
        v = os.path.join(D, 'voce.mp3')
        if TIKTOK:
            v = os.path.join(D, 'voce_tt.wav'); Y.cut_voice(os.path.join(D, 'voce.mp3'), WORDS, LAST_TT, v)
        a = S.mix(os.path.join(D, f'audio_{tag}.m4a'), DUR, voce=v, musica=os.path.join(D, f'base_{tag}.wav'), eventi=EV, music_db=-20)
        lst = os.path.join(D, f'list_{tag}.txt'); open(lst, 'w').write(f"file 'main.mp4'\nfile 'tail_{tag}.mp4'\n")
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-i', a, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'copy', '-shortest', '-movflags', '+faststart',
                        os.path.join(D, f'{NAME}_{"tiktok" if TIKTOK else "instagram"}.mp4')], check=True)
        print('ok', DUR, len(EV))
