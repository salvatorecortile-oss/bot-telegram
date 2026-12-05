"""Strategia base #9: rottura e retest — voce Speechify «salvatore» (pause accorciate + accelerata 14%), esce mar 8/12/2026 ore 10.
VARIATO: mondo principale QUADERNO (carta a quadretti) alternato al TERMINALE, base S.music 'positivo' (non usata negli ultimi 6 video),
transizioni tendina / sfocatura / strisciata verticale / zoom / carta strappata. Metafora: il pallino d'oro che rompe il livello e TORNA a toccarlo.
S1 QUADERNO  T0    la ROTTURA non si compra (linea a mano che sfonda il livello, timbro) · si compra il RITORNO (pallino che torna sul livello)
S2 NOTTE     T9    strategia base #9 + 9 candeline · ROTTURA e RETEST · QUANDO COMPRARE / QUANDO VENDERE · passo per passo 1-2-3
S3 TERMINALE T24   grafico H1: TIME FRAME H1 · DIREZIONE · massimi e minimi crescenti (badge) · TREND RIALZISTA · decrescenti TREND RIBASSISTA · RESISTENZA / SUPPORTO toccati più volte
S4 NERO-ROSSO T57  il momento GIUSTO per ENTRARE · NON È QUELLO CHE PENSI
S5 TERMINALE T68   PER COMPRARE (blocco verde): M15 chiude sopra la resistenza · ROTTURA · NON ENTRO · RETEST · CANDELA VERDE · BUY A MERCATO · SL sotto · TP 2 volte il rischio
S6 QUADERNO  T118  PER VENDERE (blocco rosso) disegnato a mano: rompe il supporto · RETEST dal basso · CANDELA ROSSA · SELL A MERCATO · SL sopra · TP 2 volte
S7 RAGGI ROSSI T162 c'è una TRAPPOLA · QUASI TUTTI
S8 TERMINALE -> QUADERNO T171  ENTRO QUI? falsa rottura · STOP · come EVITARLA: ✓ retest ✓ candela di conferma ✗ H1 laterale = non operare
S9 NOTTE     T205  SALVALO · se ti è stata UTILE + 4 paletti (commenta CHECKLIST) · outro"""
import sys, os, math, json, random
sys.path.insert(0, '/home/user/bot-telegram/contenuti/yardfx_video'); import yardfx as Y; import suoni as S
from PIL import Image, ImageDraw, ImageFilter
D = os.path.dirname(os.path.abspath(__file__))
WORDS = json.load(open(os.path.join(D, 'words.json')))
WORDS[12][0] = '#9,'
G = Y.make_groups(WORDS)
T = lambda i: WORDS[i][1]
VEND = WORDS[-1][2]
KEYS = {1, 4, 8, 12, 15, 17, 20, 27, 30, 34, 36, 39, 43, 46, 56, 60, 62, 67, 69, 75, 77, 82, 85, 88, 93, 100, 103, 108, 114, 119, 125, 127, 132, 144, 147, 152, 158,
        165, 170, 173, 179, 187, 189, 192, 197, 200, 202, 204, 205, 212, 215, 218, 220}
CUTS = [0, T(9), T(24), T(57), T(68), T(118), T(162), T(171), T(205), VEND + 0.3]
OUT_LEN = 4.2; DUR = CUTS[-1] + OUT_LEN
TRANS = ['wipe', 'blur', 'whip_v', 'zoom', 'tear', 'whip', 'blur', 'wipe']
TD = 0.4; TIKTOK = os.environ.get('TIKTOK') == '1'
EV = []
def ev(t, n, g=1.0): EV.append((round(t, 3), n, g))
SP = Y.sprite; CX = Y.SAFE_CX; INK = Y.INK
def big(b, s, xy, size, col, font=Y.BIG): ImageDraw.Draw(b).text(xy, s, font=Y.F(font, size), fill=col, anchor='mm')
def title(b, parts, y, cx=CX): Y.mixed_title(ImageDraw.Draw(b), parts, y, cx=cx)
def dline(d, x0, x1, y, col, a, w=4):
    xe = x0 + (x1 - x0) * a
    for xx in range(int(x0), int(xe), 24): d.line([(xx, y), (min(xx + 14, xe), y)], fill=col, width=w)
def lab(d, s, x, y, col, fg=Y.DARK, size=34, anchor='r'):
    f = Y.F(Y.COND, size); tw = d.textlength(s, font=f)
    x0 = x - tw - 28 if anchor == 'r' else x
    d.rounded_rectangle((x0, y - size * .72, x0 + tw + 28, y + size * .72), radius=9, fill=col); d.text((x0 + 14, y), s, font=f, fill=fg, anchor='lm')
def candle(d, x, o, c, h, l, w=26, col=None):
    col = col or ((47, 179, 106) if c <= o else (224, 72, 62))
    d.line([(x, h), (x, l)], fill=col, width=4); d.rectangle((x - w / 2, min(o, c), x + w / 2, max(o, c) + 2), fill=col)
def block(d, s, col, y=300):
    f = Y.F(Y.BIG, 74); tw = d.textlength(s, font=f)
    d.rounded_rectangle((CX - tw / 2 - 34, y - 56, CX + tw / 2 + 34, y + 56), radius=18, fill=col); d.text((CX, y), s, font=f, fill=Y.DARK, anchor='mm')

def solid_pill(img, s, y, col, t, t0, size=62):
    """pillola piena e opaca (niente buchi trasparenti nelle lettere): entra crescendo con rimbalzo e poi pulsa"""
    a = min(1, (t - t0) / 0.35); sc = (0.3 + 0.7 * Y.back(a)) * (1 + 0.025 * math.sin((t - t0) * 3.2))
    sz = max(8, int(size * sc)); d = ImageDraw.Draw(img); f = Y.F(Y.COND, sz); tw = d.textlength(s, font=f); h = sz * 0.8
    d.rounded_rectangle((CX - tw / 2 - 26 * sc, y - h, CX + tw / 2 + 26 * sc, y + h), radius=int(h), fill=col)
    d.text((CX, y), s, font=f, fill=Y.DARK, anchor='mm')

# ---------- S1 QUADERNO: la rottura non si compra, si compra il ritorno ----------
LV1 = 900
P1 = [(140, 1300), (250, 1120), (320, 1180), (430, 960), (500, 1020), (600, 760), (700, 640)]
def s1(t):
    img = Y.grid_paper(); d = ImageDraw.Draw(img)
    img = SP(img, lambda b: title(b, [('la', 'serif', 90, INK), ('ROTTURA', 'big', 130, INK)], 330), t, -0.4, enter='drop', idle='float', seed=1)
    img = SP(img, lambda b: Y.stamp(b, 'NON SI COMPRA', (CX, 480), 96, Y.RED, -5), t, -0.3, enter='stamp', idle='wobble', seed=2, dur=0.3, amp=0.4)
    d = ImageDraw.Draw(img)
    dline(d, 130, 890, LV1, INK, Y.ease((t + 0.4) / 0.5), 5)
    Y.stroke(d, P1, Y.ease((t + 0.3) / 1.4), INK, 8, seed=3, amp=1.5)
    if t > -0.1: Y.stroke(d, [(560, 920), (650, 820)], Y.ease((t + 0.1) / 0.25), Y.RED, 10, seed=4); Y.stroke(d, [(650, 920), (560, 820)], Y.ease(t / 0.25), Y.RED, 10, seed=5)
    if t > T(5):
        img = SP(img, lambda b: title(b, [('si compra il', 'serif', 80, INK), ('RITORNO', 'big', 120, Y.GREEN_K)], 1450), t, T(5), enter='rise', idle='float', seed=6)
        p = (t - T(7)) / 0.7
        if p < 0: pos = (700, 640)
        elif p < 1: pos = Y.hop((700, 640), (790, LV1 - 30), p, 120)
        else: pos = Y.hop((790, LV1 - 30), (860, 560), min(1, (t - T(7) - 0.9) / 0.8), 60) if t > T(7) + 0.9 else (790, LV1 - 30)
        img = Y.hero_dot(img, pos, t, r=24)
        if p >= 1: img = Y.pulse_rings(img, 790, LV1 - 4, t - T(7) - 0.7, Y.GREEN_K, 1.0, 2, 110, 3)
    img = Y.camera(img, t, 0, punches=[T(2), T(5), T(8)], shakes=[T(2)], push=0.04)
    return Y.color_flash(img, t, [T(2)], Y.RED, 0.12, 0.25), False
ev(0, 'boom', 0.6); ev(0.05, 'whoosh', 0.5); ev(0.2, 'riser', 0.25); ev(T(2), 'stamp'); ev(T(2) + 0.05, 'glitch', 0.4); ev(T(5), 'swoosh_up', 0.5); ev(T(7), 'pop'); ev(T(7) + 0.7, 'ding', 0.7); ev(T(8), 'pop_hi', 0.5)

# ---------- S2 NOTTE: titolo ----------
def s2(t):
    img = Y.night_bg(t); img = Y.dust(img, t, 40, 7, Y.GOLD, 45); img = Y.spotlight(img, CX, 60, 900, 560, 50)
    img = SP(img, lambda b: title(b, [('strategia', 'serif', 92, Y.WHITE), ('BASE', 'big', 110, Y.WHITE)], 330), t, CUTS[1], enter='drop', idle='float', seed=7)
    for k in range(9):
        if t > T(11) + k * 0.05: img = SP(img, lambda b, k=k: Y.gold_candle(b, 200 + k * 46, 380, 470, 395 + k * 3, 445, 26, 1), t, T(11) + k * 0.05, enter='drop', idle='float', seed=40 + k)
    img = SP(img, lambda b: Y.glow_text(b, '#9', (760, 420), 120, Y.GOLD), t, T(12), enter='spin', idle='breathe', seed=8)
    img = SP(img, lambda b: title(b, [('ROTTURA', 'big', 120, Y.WHITE), ('e', 'serif', 90, Y.MUTE), ('RETEST', 'big', 120, Y.GOLD)], 640), t, T(13), enter='pop', idle='float', seed=9)
    img = SP(img, lambda b: Y.pill(ImageDraw.Draw(b), 'QUANDO COMPRARE', (CX, 840), Y.GREEN, 52), t, T(16), enter='left', idle='float', seed=10)
    img = SP(img, lambda b: Y.pill(ImageDraw.Draw(b), 'QUANDO VENDERE', (CX, 970), Y.RED, 52), t, T(19), enter='right', idle='float', seed=11)
    d = ImageDraw.Draw(img)
    for k in range(3): Y.number_badge(d, k + 1, (CX - 140 + k * 140, 1170), Y.ease((t - T(21) - k * 0.15) / 0.3), Y.GOLD)
    if t > T(21): img = SP(img, lambda b: title(b, [('passo per passo', 'serif', 70, Y.WHITE)], 1290), t, T(21), enter='rise', idle='float', seed=12)
    img = Y.camera(img, t, CUTS[1], punches=[T(12), T(15), T(17), T(20)], shakes=[T(12)])
    return Y.color_flash(img, t, [T(12)], Y.GOLD, 0.14, 0.28), True
ev(CUTS[1], 'swipe', 0.7); ev(T(9), 'pop'); [ev(T(11) + k * 0.05, 'tick', 0.35) for k in range(9)]; ev(T(12), 'boom', 0.5); ev(T(13), 'pop'); ev(T(15), 'ding', 0.6)
ev(T(16), 'swipe', 0.5); ev(T(17), 'pop_hi', 0.5); ev(T(19), 'swipe', 0.5); ev(T(20), 'pop_hi', 0.5); [ev(T(21) + k * 0.15, 'pop', 0.4) for k in range(3)]

# ---------- S3 TERMINALE: H1, trend, livello ----------
def _zig(closes, seed):
    r = random.Random(seed); cs = []; p = closes[0]
    for c in closes[1:]:
        o = p; h = max(o, c) + r.uniform(0.6, 2.2); l = min(o, c) - r.uniform(0.6, 2.2); cs.append({'o': o, 'h': h, 'l': l, 'c': c, 'g': c > o}); p = c
    return cs
CL3 = [10, 15, 19, 16, 13, 18, 24, 28, 25, 22, 27, 33, 37, 34, 31, 36, 42, 47, 51, 48, 45, 50, 56, 59, 55, 52, 56, 59, 57]
CS3 = _zig(CL3, 3); CS3[22]['h'] = 60.3; CS3[26]['h'] = 60.2
B3 = (150, 540, 880, 1240)
def s3(t):
    img = Y.term_bg(); img = Y.light_sweep(img, t + 0.4, 3.2, 200, 30); img = Y.dust(img, t, 25, 11, Y.ICE, 30)
    lv = [(60, 'RESISTENZA', Y.RED)] if t > T(43) else []
    if t > T(46): lv.append((31, 'SUPPORTO', Y.GREEN))
    py = Y.candles_chart(img, CS3, B3, 5, 66, Y.ease((t - CUTS[2]) / 1.2), levels=lv)
    d = ImageDraw.Draw(img); step = (B3[2] - B3[0]) / len(CS3); xx = lambda i: B3[0] + 12 + i * step
    lab(d, 'TIME FRAME H1', 870, 470, Y.GOLD, size=40) if t > T(27) else None
    img = SP(img, lambda b: Y.key_box(ImageDraw.Draw(b), 'DIREZIONE', (CX, 330), 76, Y.ease((t - T(30)) / 0.35)), t, T(30), enter='pop', idle='breathe', seed=13) if t < T(36) else img
    d = ImageDraw.Draw(img)
    if T(31) < t < T(40):
        for k, (i, hi) in enumerate([(2, 1), (7, 1), (12, 1), (4, 0), (9, 0), (14, 0)]):
            c = CS3[i - 1] if hi else CS3[i - 1]; y = py(CS3[i - 1]['h']) - 40 if hi else py(CS3[i - 1]['l']) + 40
            tt = T(31) + 0.15 * k if hi else T(33) + 0.15 * (k - 3)
            Y.number_badge(d, (k % 3) + 1, (xx(i - 1), y), Y.ease((t - tt) / 0.3), Y.GREEN if hi else Y.ICE)
    if T(36) <= t < T(37): solid_pill(img, 'TREND RIALZISTA', 330, Y.GREEN, t, T(36))
    if T(37) <= t < T(40):
        def mini(b):
            dd = ImageDraw.Draw(b); dd.rounded_rectangle((560, 560, 870, 820), radius=20, fill=Y.CARD, outline=Y.RED, width=3)
            Y.stroke(dd, [(590, 600), (650, 700), (690, 660), (750, 760), (790, 720), (850, 800)], Y.ease((t - T(37)) / 0.5), Y.RED, 6, seed=15); return b
        img = SP(img, mini, t, T(37), enter='pop', idle='float', seed=16)
        if t >= T(39): solid_pill(img, 'TREND RIBASSISTA', 330, Y.RED, t, T(39))
    if t >= T(40):
        img = SP(img, lambda b: title(b, [('il', 'serif', 64, Y.MUTE), ('LIVELLO', 'big', 84, Y.WHITE)], 330), t, T(40), enter='drop', idle='float', seed=18)
        d = ImageDraw.Draw(img)
        if t > T(54):
            for j, i in enumerate([22, 26]): img = Y.pulse_rings(img, xx(i), py(60), t - T(54) - j * 0.2, Y.GOLD, 1.0, 2, 60, 3)
            d = ImageDraw.Draw(img); Y.tag_pointer(d, 'FERMATO PIÙ VOLTE', (xx(26), py(60)), (CX, 1380), Y.ease((t - T(54)) / 0.4))
    img = Y.camera(img, t, CUTS[2], punches=[T(27), T(30), T(34), T(36), T(39), T(43), T(46), T(56)], shakes=[T(36), T(39)], push=0.04)
    img = Y.color_flash(img, t, [T(36)], Y.GREEN, 0.1, 0.22)
    return Y.color_flash(img, t, [T(39)], Y.RED, 0.1, 0.22), True
ev(CUTS[2], 'swipe'); [ev(CUTS[2] + k * 0.05, 'tick', 0.3) for k in range(14)]; ev(T(27), 'click', 0.7); ev(T(30), 'pop'); [ev(T(31) + 0.15 * k, 'pop_hi', 0.4) for k in range(3)]; [ev(T(33) + 0.15 * k, 'pop', 0.4) for k in range(3)]
ev(T(36), 'ding', 0.6); ev(T(37), 'swipe', 0.5); ev(T(39), 'alert', 0.5); ev(T(40), 'pop'); ev(T(43), 'click', 0.7); ev(T(46), 'click', 0.7); ev(T(54), 'ding', 0.5); ev(T(54) + 0.2, 'ding', 0.4)

# ---------- S4 NERO-ROSSO: loop ----------
def s4(t):
    img = Y.red_silhouette_bg(t)
    img = SP(img, lambda b: title(b, [('il momento', 'serif', 86, Y.WHITE), ('GIUSTO', 'big', 120, Y.GOLD)], 480), t, T(57), enter='drop', idle='float', seed=19)
    img = Y.letter_rise(img, 'PER ENTRARE', (CX, 660), 110, Y.WHITE, t, T(61))
    img = SP(img, lambda b: Y.stamp(b, 'NON È QUELLO', (CX, 900), 100, Y.RED, -5), t, T(63), enter='stamp', idle='wobble', seed=20, dur=0.3, amp=0.4)
    img = SP(img, lambda b: title(b, [('che', 'serif', 80, Y.WHITE), ('PENSI', 'big', 130, Y.RED)], 1100), t, T(66), enter='pop', idle='wobble', seed=21, amp=0.5)
    img = Y.camera(img, t, CUTS[3], punches=[T(60), T(63), T(67)], shakes=[T(63), T(67)])
    return Y.color_flash(img, t, [T(63)], Y.RED, 0.16, 0.3), True
ev(CUTS[3], 'boom', 0.6); ev(T(57), 'riser', 0.35); ev(T(60), 'pop'); ev(T(61), 'swoosh_up', 0.5); ev(T(63), 'stamp'); ev(T(63) + 0.05, 'glitch', 0.4); ev(T(66), 'pop_hi'); ev(T(67), 'boom', 0.4)

# ---------- S5 TERMINALE: per comprare ----------
B5 = (150, 560, 880, 1300); LO5, HI5 = 0, 106
C5 = [(20, 30, 32, 18), (30, 27, 33, 25), (27, 38, 40, 26), (38, 34, 39, 31), (34, 46, 48, 33), (46, 42, 47, 40), (42, 55, 59, 41), (55, 50, 56, 48), (50, 58, 60.3, 49), (58, 54, 59, 52),
      (54, 57, 58, 53), (57, 68, 70, 56), (68, 72, 75, 66), (72, 66, 73, 64), (66, 62, 67, 59.6), (61.5, 70, 71, 59.8), (70, 78, 80, 69), (78, 86, 88, 76), (86, 95, 97, 84), (95, 100, 102, 93)]
def s5_n(t):
    n = min(11, int(11 * Y.ease((t - CUTS[4]) / (T(75) - CUTS[4]))) + 1) if t < T(76) else 11
    if t >= T(76): n = 12
    if t >= T(82): n = 13
    if t >= T(91): n = 14
    if t >= T(93): n = 15
    if t >= T(97): n = 16
    if t >= T(111): n = 16 + min(4, int((t - T(111)) / 0.7) + 1)
    return n
def s5(t):
    img = Y.term_bg(); img = Y.light_sweep(img, t + 1.1, 3.4, 200, 30)
    d = ImageDraw.Draw(img); x0, y0, x1, y1 = B5; d.rounded_rectangle((x0 - 20, y0 - 40, x1 + 20, y1 + 40), radius=22, fill=(20, 19, 24), outline=(50, 46, 40), width=2)
    py = lambda p: y1 - (p - LO5) / (HI5 - LO5) * (y1 - y0); step = (x1 - x0) / len(C5); xx = lambda i: x0 + 16 + i * step
    dline(d, x0, x1, py(60), Y.RED, 1, 4); lab(d, 'RESISTENZA', x0 + 190, py(60) - 34, Y.RED, size=30)
    if t > T(103):
        a = Y.ease((t - T(103)) / 0.4); ye = py(70)
        dline(d, xx(15), xx(15) + (x1 - xx(15)) * a, ye, Y.WHITE, 1, 3)
    if t > T(106): dline(d, xx(14), x1, py(55), Y.RED, Y.ease((t - T(106)) / 0.4), 5)
    if t > T(108) + 0.2: lab(d, 'STOP LOSS', x1, py(55) + 34, Y.RED, size=32)
    if t > T(111): dline(d, xx(14), x1, py(100), Y.GREEN, Y.ease((t - T(111)) / 0.4), 5)
    if t > T(114): lab(d, 'TAKE PROFIT · 2 VOLTE IL RISCHIO', x1, py(100) - 34, Y.GREEN, size=32)
    n = s5_n(t)
    for i, (o, c, h, l) in enumerate(C5[:n]):
        g = 1.0
        if i == 15: g = Y.ease((t - T(97)) / 0.5)
        cc = o + (c - o) * g; hh = max(o, cc) + (h - max(o, c)) * g; candle(d, xx(i), py(o), py(cc), py(hh), py(l), step * 0.62)
    if T(82) <= t < T(86): img = Y.pulse_rings(img, xx(11), py(68), t - T(82), Y.GOLD, 1.0, 2, 70, 3); d = ImageDraw.Draw(img); Y.tag_pointer(d, 'ROTTURA', (xx(11), py(69)), (xx(11) - 60, py(90)), Y.ease((t - T(82)) / 0.3))
    if T(84) <= t < T(88):
        Y.stroke(d, [(xx(12) - 40, py(78)), (xx(12) + 40, py(64))], Y.ease((t - T(84)) / 0.2), Y.RED, 9, seed=22); Y.stroke(d, [(xx(12) + 40, py(78)), (xx(12) - 40, py(64))], Y.ease((t - T(84) - 0.1) / 0.2), Y.RED, 9, seed=23)
    if t > T(93): img = Y.pulse_rings(img, xx(14), py(60), t - T(93), Y.GOLD, 1.2, 2, 60, 3); d = ImageDraw.Draw(img); Y.tag_pointer(d, 'RETEST', (xx(14), py(59.6)), (xx(14) - 120, py(40)), Y.ease((t - T(88)) / 0.3))
    if t > T(100): Y.tag_pointer(d, 'CANDELA VERDE', (xx(15), py(70)), (xx(15) - 110, py(84)), Y.ease((t - T(100)) / 0.3), Y.GREEN)
    if t > T(103): lab(d, 'BUY A MERCATO', x1, py(70) + 34, Y.WHITE, size=32)
    d.text((x0 + 4, y1 + 22), 'esempio didattico · XAUUSD M15', font=Y.F(Y.MONO, 22), fill=Y.MUTE, anchor='lm')
    img = SP(img, lambda b: block(ImageDraw.Draw(b), 'PER COMPRARE', Y.GREEN, 300), t, T(68), enter='drop', idle='float', seed=24)
    if t > T(70): img = SP(img, lambda b: title(b, [('trend', 'serif', 54, Y.MUTE), ('RIALZISTA', 'big', 60, Y.GREEN), ('+', 'serif', 54, Y.MUTE), ('M15', 'big', 60, Y.GOLD)], 420), t, T(70), enter='rise', idle='float', seed=25) if t < T(86) else img
    if t >= T(86): img = SP(img, lambda b: title(b, [('aspetto il', 'serif', 56, Y.MUTE), ('RETEST', 'big', 66, Y.GOLD)], 420), t, T(86), enter='rise', idle='float', seed=26)
    if T(84) <= t < T(86): img = SP(img, lambda b: Y.stamp(b, 'NON ENTRO', (CX, 1440), 90, Y.RED, -4), t, T(84), enter='stamp', idle='wobble', seed=27, dur=0.3, amp=0.4)
    img = Y.camera(img, t, CUTS[4], punches=[T(75), T(77), T(82), T(85), T(88), T(100), T(103), T(108), T(114)], shakes=[T(85), T(103)], push=0.035)
    img = Y.color_flash(img, t, [T(85)], Y.RED, 0.1, 0.2)
    return Y.color_flash(img, t, [T(103), T(114)], Y.GREEN, 0.1, 0.22), True
ev(CUTS[4], 'swipe'); ev(T(68), 'pop'); [ev(CUTS[4] + 0.2 + k * 0.25, 'tick', 0.3) for k in range(10)]; ev(T(71), 'pop_hi', 0.5); ev(T(75), 'click', 0.6); ev(T(76), 'boom', 0.45); ev(T(82), 'ding', 0.5)
ev(T(84), 'stamp', 0.7); ev(T(86), 'swoosh_up', 0.5); ev(T(91), 'tick', 0.5); ev(T(93), 'click', 0.7); ev(T(97), 'riser', 0.3); ev(T(100), 'ding', 0.6); ev(T(103), 'pop'); ev(T(103) + 0.1, 'coin', 0.6)
ev(T(106), 'alert', 0.5); ev(T(111), 'swoosh_up', 0.5); ev(T(114), 'trin', 0.6); [ev(T(111) + k * 0.7, 'tick', 0.35) for k in range(4)]

# ---------- S6 QUADERNO: per vendere, a mano ----------
LV6 = 900
P6 = [(140, 470), (210, 640), (270, 580), (340, 780), (400, 720), (470, 890), (520, 830), (580, 895), (630, 860)]
def s6(t):
    img = Y.grid_paper(); d = ImageDraw.Draw(img)
    img = SP(img, lambda b: block(ImageDraw.Draw(b), 'PER VENDERE', Y.RED, 300), t, T(118), enter='drop', idle='float', seed=28)
    d = ImageDraw.Draw(img)
    dline(d, 130, 890, LV6, INK, Y.ease((t - T(118)) / 0.4), 5)
    if t > T(129): Y.hand(d, 'SUPPORTO', (140, LV6 + 45), 58, INK, Y.ease((t - T(129)) / 0.4), anchor='lm')
    Y.stroke(d, P6, Y.ease((t - T(118)) / (T(125) - T(118))), INK, 10, seed=29, amp=1.4)
    if t > T(120): Y.hand(d, 'trend ribassista', (600, 560), 66, Y.RED, Y.ease((t - T(120)) / 0.5))
    if t > T(125): Y.hand(d, 'M15', (300, 1010), 70, Y.GOLDK, Y.ease((t - T(125)) / 0.4))
    if t > T(126): candle(d, 670, 860, 860 + 140 * Y.ease((t - T(126)) / 0.5), 845, 870 + 140 * Y.ease((t - T(126)) / 0.5), 30, Y.RED)
    if t > T(127) + 0.3: Y.hand(d, 'chiude sotto', (640, 1100), 58, Y.RED, Y.ease((t - T(127) - 0.3) / 0.4))
    if t > T(132):
        Y.stroke(d, [(700, 1010), (750, 960), (790, 905)], Y.ease((t - T(133)) / 0.6), INK, 8, seed=30)
        if t > T(137): img = Y.pulse_rings(img, 790, LV6, t - T(137), Y.GOLDK, 1.1, 2, 70, 3); d = ImageDraw.Draw(img)
        Y.hand(d, 'RETEST', (790, 680), 70, Y.GOLDK, Y.ease((t - T(132)) / 0.4))
    if t > T(144): candle(d, 830, 905, 905 + 85 * Y.ease((t - T(144)) / 0.5), 895, 915 + 85 * Y.ease((t - T(144)) / 0.5), 30, Y.RED)
    if t > T(144) + 0.3: Y.hand(d, 'candela rossa', (660, 1200), 58, Y.RED, Y.ease((t - T(144) - 0.3) / 0.4))
    if t > T(147): solid_pill(img, 'SELL A MERCATO', 430, Y.RED, t, T(147), 50); d = ImageDraw.Draw(img)
    if t > T(150):
        Y.stroke(d, [(560, 820), (890, 820)], Y.ease((t - T(150)) / 0.4), Y.RED, 6, seed=32)
        if t > T(152): Y.hand(d, 'STOP LOSS sopra', (885, 780), 54, Y.RED, Y.ease((t - T(152)) / 0.4), anchor='rm')
    if t > T(155):
        Y.stroke(d, [(560, 1330), (890, 1330)], Y.ease((t - T(155)) / 0.4), Y.GREEN_K, 6, seed=33)
        Y.arrow(d, 860, 1010, 860, 1310, Y.ease((t - T(155)) / 0.6), Y.GREEN_K, 6, 34)
        if t > T(158): Y.hand(d, 'TAKE PROFIT: 2 volte il rischio', (CX, 1400), 58, Y.GREEN_K, Y.ease((t - T(158)) / 0.5))
    d.text((140, 1500), 'esempio didattico', font=Y.F(Y.MONO, 24), fill=(140, 140, 140), anchor='lm')
    img = Y.camera(img, t, CUTS[5], punches=[T(121), T(126), T(132), T(144), T(147), T(150), T(158)], shakes=[T(126), T(147)], push=0.035)
    img = Y.color_flash(img, t, [T(126), T(147)], Y.RED, 0.1, 0.2)
    return Y.color_flash(img, t, [T(158)], Y.GREEN, 0.1, 0.2), False
ev(CUTS[5], 'tear' if False else 'swipe', 0.7); ev(CUTS[5] + 0.05, 'glitch', 0.3); ev(T(118), 'pop'); ev(T(120), 'swoosh_up', 0.4); ev(T(121), 'pop_hi', 0.5); ev(T(125), 'click', 0.5); ev(T(126), 'boom', 0.45)
ev(T(129), 'click', 0.6); ev(T(132), 'pop'); ev(T(137), 'ding', 0.6); ev(T(144), 'riser', 0.25); ev(T(144) + 0.3, 'pop_hi', 0.5); ev(T(147), 'pop'); ev(T(147) + 0.1, 'coin', 0.5)
ev(T(150), 'alert', 0.5); ev(T(152), 'click', 0.4); ev(T(155), 'swoosh_up', 0.5); ev(T(158), 'trin', 0.6)

# ---------- S7 RAGGI ROSSI: trappola ----------
def s7(t):
    img = Y.sunburst_bg(t, col=(110, 22, 18), col2=(22, 6, 6)); img = Y.dust(img, t, 30, 9, Y.RED, 35)
    img = SP(img, lambda b: title(b, [("c'è una", 'serif', 90, Y.WHITE)], 560), t, T(162), enter='drop', idle='float', seed=35)
    img = SP(img, lambda b: Y.stamp(b, 'TRAPPOLA', (CX, 760), 150, Y.RED, -5), t, T(165), enter='stamp', idle='wobble', seed=36, dur=0.3, amp=0.4)
    img = SP(img, lambda b: title(b, [('ci cadono', 'serif', 80, Y.WHITE), ('QUASI TUTTI', 'big', 110, Y.GOLD)], 1000), t, T(167), enter='rise', idle='float', seed=37)
    img = Y.camera(img, t, CUTS[6], punches=[T(165), T(170)], shakes=[T(165)])
    return Y.color_flash(img, t, [T(165)], Y.RED, 0.18, 0.3), True
ev(CUTS[6], 'boom', 0.6); ev(T(162), 'riser', 0.3); ev(T(165), 'stamp'); ev(T(165) + 0.05, 'glitch', 0.5); ev(T(167), 'swoosh_up', 0.5); ev(T(170), 'pop_hi')

# ---------- S8 falsa rottura -> come evitarla ----------
C8 = [(30, 38, 40, 28), (38, 35, 39, 33), (35, 45, 47, 34), (45, 42, 46, 40), (42, 52, 55, 41), (52, 49, 53, 47), (49, 57, 59.5, 48), (57, 54, 58, 52), (54, 68, 70, 53), (68, 61, 69, 59), (61, 52, 62, 50), (52, 44, 53, 42)]
B8 = (150, 560, 880, 1260)
def s8(t):
    if t < T(188):
        img = Y.term_bg(); d = ImageDraw.Draw(img); x0, y0, x1, y1 = B8
        d.rounded_rectangle((x0 - 20, y0 - 40, x1 + 20, y1 + 40), radius=22, fill=(20, 19, 24), outline=(50, 46, 40), width=2)
        py = lambda p: y1 - (p - 20) / 60 * (y1 - y0); step = (x1 - x0) / len(C8); xx = lambda i: x0 + 20 + i * step
        dline(d, x0, x1, py(60), Y.RED, 1, 4); lab(d, 'RESISTENZA', x0 + 190, py(60) - 34, Y.RED, size=30)
        n = min(8, int(8 * Y.ease((t - CUTS[7]) / (T(173) - CUTS[7]))) + 1)
        if t >= T(173): n = 9
        if t >= T(181): n = 10 + min(2, int((t - T(181)) / 0.6) + 1) - 1
        for i, (o, c, h, l) in enumerate(C8[:n]): candle(d, xx(i), py(o), py(c), py(h), py(l), step * 0.6)
        if t > T(173):
            img = Y.pulse_rings(img, xx(8), py(68), t - T(173), Y.GOLD, 1.0, 2, 70, 3); d = ImageDraw.Draw(img)
            Y.tag_pointer(d, 'ENTRO QUI?', (xx(8), py(69)), (xx(8) - 90, py(77)), Y.ease((t - T(173)) / 0.3))
        if t > T(179): solid_pill(img, 'FALSA ROTTURA', 420, Y.RED, t, T(179), 56); d = ImageDraw.Draw(img)
        if t > T(181): dline(d, xx(8), x1, py(55), Y.RED, 1, 5); lab(d, 'STOP', x1, py(55) + 32, Y.RED, size=30)
        if t > T(186):
            Y.stroke(d, [(xx(11) - 40, py(62)), (xx(11) + 40, py(48))], Y.ease((t - T(186)) / 0.2), Y.RED, 9, seed=39); Y.stroke(d, [(xx(11) + 40, py(62)), (xx(11) - 40, py(48))], Y.ease((t - T(186) - 0.1) / 0.2), Y.RED, 9, seed=40)
        img = SP(img, lambda b: title(b, [('la candela della', 'serif', 60, Y.MUTE), ('ROTTURA', 'big', 76, Y.WHITE)], 300), t, T(171), enter='drop', idle='float', seed=41)
        img = Y.camera(img, t, CUTS[7], punches=[T(173), T(179), T(183), T(187)], shakes=[T(183), T(187)])
        return Y.color_flash(img, t, [T(187)], Y.RED, 0.15, 0.28), True
    img = Y.grid_paper()
    img = SP(img, lambda b: title(b, [('come', 'serif', 96, INK), ('EVITARLA', 'big', 124, Y.GREEN_K)], 330), t, T(188), enter='drop', idle='float', seed=42)
    rows = [('aspetta il RETEST', T(190), True), ('la CANDELA DI CONFERMA', T(194), True), ('H1 laterale = NON OPERARE', T(198), False)]
    for k, (s, tt, ok) in enumerate(rows):
        if t < tt: continue
        def row(b, s=s, tt=tt, ok=ok, k=k):
            d = ImageDraw.Draw(b); y = 620 + k * 230; col = Y.GREEN_K if ok else Y.RED
            d.rounded_rectangle((120, y - 85, 900, y + 85), radius=26, fill=(255, 255, 255), outline=col, width=5)
            Y.icon(d, 'spunta' if ok else 'croce', 200, y, 80, Y.ease((t - tt - 0.2) / 0.35), col, 10, 3 + k)
            d.text((270, y), s, font=Y.F(Y.COND, 58), fill=INK, anchor='lm'); return b
        img = SP(img, row, t, tt, enter='left', idle='float', seed=43 + k, amp=0.5)
    img = Y.camera(img, t, T(188), punches=[T(189), T(192), T(197), T(200), T(204)], shakes=[T(204)], push=0.04)
    img = Y.flash(img, t, [T(188)], 0.18)
    img = Y.color_flash(img, t, [T(192), T(197)], Y.GREEN, 0.1, 0.2)
    return Y.color_flash(img, t, [T(204)], Y.RED, 0.1, 0.2), False
ev(CUTS[7], 'whoosh', 0.7); [ev(CUTS[7] + k * 0.12, 'tick', 0.3) for k in range(8)]; ev(T(173), 'boom', 0.45); ev(T(173) + 0.1, 'pop'); ev(T(179), 'alert', 0.6); ev(T(181), 'swipe', 0.4); ev(T(183), 'boom', 0.4); ev(T(186), 'stamp', 0.6)
ev(T(188), 'whoosh', 0.7); ev(T(189), 'pop'); ev(T(190), 'swipe', 0.5); ev(T(190) + 0.2, 'ding', 0.6); ev(T(194), 'swipe', 0.5); ev(T(194) + 0.2, 'ding', 0.6); ev(T(198), 'swipe', 0.5); ev(T(198) + 0.2, 'glitch', 0.4); ev(T(204), 'stamp', 0.5)

# ---------- S9 NOTTE: CTA ----------
CTA_T = [T(212), T(215), T(217), T(220)]
def s9(t):
    img = Y.night_bg(t); img = Y.dust(img, t, 50, 17, Y.GOLD, 55)
    img = SP(img, lambda b: Y.key_box(ImageDraw.Draw(b), 'SALVALO', (CX, 300), 70, Y.ease((t - T(205)) / 0.35)), t, T(205), enter='pop', idle='breathe', seed=50)
    img = SP(img, lambda b: title(b, [('se ti è stata', 'serif', 86, Y.WHITE), ('UTILE', 'big', 106, Y.GOLD)], 460), t, T(207), enter='drop', idle='float', seed=51)
    img = Y.cta_four(img, t, CTA_T, 'CHECKLIST', y0=660)
    return Y.camera(img, t, CUTS[8], punches=CTA_T, push=0.03), True
ev(CUTS[8], 'swoosh_up'); ev(T(205), 'pop_hi'); ev(T(207), 'pop'); ev(CTA_T[0], 'pop'); ev(CTA_T[1], 'pop_hi'); ev(CTA_T[1] + 0.05, 'bubble', 0.6); ev(CTA_T[2], 'bubble'); ev(T(218), 'pop', 0.5); ev(CTA_T[3], 'swoosh_up'); ev(CTA_T[3] + 0.1, 'coin')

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
NAME = 'yardfx_strategia9_rottura_retest'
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
        S.music(os.path.join(D, 'base.wav'), DUR, 96, 'positivo', 9)
        a = S.mix(os.path.join(D, 'audio.m4a'), DUR, voce=os.path.join(D, 'voce.mp3'), musica=os.path.join(D, 'base.wav'), eventi=EV, music_db=-17)
        for tag in ['ig', 'tt']:
            lst = os.path.join(D, f'list_{tag}.txt'); open(lst, 'w').write(f"file 'main.mp4'\nfile 'outro_{tag}.mp4'\n")
            subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-i', a, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'copy', '-shortest', '-movflags', '+faststart',
                            os.path.join(D, f'{NAME}_{"instagram" if tag == "ig" else "tiktok"}.mp4')], check=True)
        print('ok', DUR, len(EV))
