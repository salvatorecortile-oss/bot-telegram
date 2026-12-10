"""Reazione gio 10/12/2026: FED di ieri sera + CPI delle 14:30. Struttura in 8 pezzi.
Dati (fonti Kitco 9/12, FXStreet, Mitrade 10/12): FED +0,25 (4,00-4,25%), oro sopra 3.760 prima, minimo 3.717 subito dopo,
massimo 3.835 durante la conferenza (+115 $ dal minimo), stamattina vicino a 3.800. CPI novembre atteso 3,7% a/a (come ottobre).
Grafico H1 RICOSTRUITO dai livelli riportati dalle fonti (nessuno screenshot di Salvatore disponibile).
VARIATO: base S.music_deep, transizioni blur/zoom/tear/whip_v/wipe/whip, mondo blueprint per il CPI.
1 HOOK   NOTTE      T0   3.800 luminoso · dopo la FED · 14:30 CPI · RIMBALZA / CROLLA?
2 INTRO  POSTER     T15  cosa è successo IERI SERA · cosa GUARDO OGGI (linea del tempo a nodi)
3 CORPO  TERMINALE  T25  notifica FED tassi alzati · candele H1: minimo 3.717, massimo 3.835 · banner +115 DOLLARI
4 LOOP   NERO-ROSSO T51  la parte che CONTA arriva OGGI
5 CORPO  PROGETTO   T58  14:30 · CPI = inflazione americana · ATTESA 3,7%
6 LOOP   RAGGI ORO  T70  un LIVELLO che DECIDE
7 CORPO  QUADERNO   T76  sopra le attese -> oro scende / sotto -> può risalire · DI SOLITO, NON SEMPRE · livello 3.800
8 CTA    NOTTE      T94  sondaggio SOPRA o SOTTO + 4 paletti"""
import sys, os, math, json, random
sys.path.insert(0, '/home/user/bot-telegram/contenuti/yardfx_video'); import yardfx as Y; import suoni as S
from PIL import Image, ImageDraw, ImageFilter
D = os.path.dirname(os.path.abspath(__file__))
WORDS = json.load(open(os.path.join(D, 'words.json')))
for i, s in [(4, '3.800'), (38, '3.717,'), (43, '3.835:'), (93, '3.800.')]: WORDS[i][0] = s
G = Y.make_groups(WORDS)
T = lambda i: WORDS[i][1]
VEND = WORDS[-1][2]
KEYS = {4, 7, 9, 11, 12, 14, 19, 20, 23, 24, 27, 29, 33, 38, 43, 46, 47, 55, 57, 59, 62, 63, 67, 73, 75, 76, 82, 83, 85, 89, 93}
CUTS = [0, T(15), T(25), T(51), T(58), T(70), T(76), T(94), VEND + 0.3]
OUT_LEN = 4.2; DUR = CUTS[-1] + OUT_LEN
TRANS = ['blur', 'zoom', 'tear', 'whip_v', 'wipe', 'whip', 'blur']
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
PRICE = (3800.0, 0.4)
def poll_safe(d, y):
    for i, (s, c) in enumerate([('SOPRA', Y.GREEN), ('SOTTO', Y.RED)]):
        x0 = 120 + i * 410; d.rounded_rectangle((x0, y, x0 + 370, y + 190), radius=30, fill=tuple(int(v * 0.25) for v in c), outline=c, width=5)
        d.text((x0 + 185, y + 95), s, font=Y.F(Y.BIG, 84), fill=c, anchor='mm')
    d.text((CX, y + 95), 'o', font=Y.F(Y.SERIF, 64), fill=Y.WHITE, anchor='mm')

# ---------- S1 NOTTE: 3.800 dopo la FED ----------
def s1(t):
    img = Y.night_bg(t); img = Y.dust(img, t, 45, 3, Y.GOLD, 45); img = Y.spotlight(img, CX, 60, 900, 600, 60)
    img = SP(img, lambda b: title(b, [("l'oro è vicino ai", 'serif', 80, Y.WHITE)], 300), t, -0.4, enter='drop', idle='float', seed=1)
    img = SP(img, lambda b: Y.glow_text(b, '3.800', (CX, 500), 200, Y.GOLD), t, -0.3, enter='stamp', idle='breathe', seed=2, dur=0.3)
    img = SP(img, lambda b: title(b, [('dopo la', 'serif', 76, Y.MUTE), ('FED', 'big', 120, Y.GOLD)], 700), t, T(5), enter='left', idle='float', seed=3)
    if t > T(8): img = SP(img, lambda b: title(b, [('alle', 'serif', 70, Y.WHITE), ('14:30', 'big', 110, Y.WHITE), ('il', 'serif', 70, Y.WHITE), ('CPI', 'big', 110, Y.GOLD)], 880), t, T(8), enter='rise', idle='float', seed=4)
    if t > T(12): img = SP(img, lambda b: big(b, 'RIMBALZA', (CX, 1090), 140, Y.GREEN), t, T(12), enter='pop', idle='float', seed=5)
    if t > T(13): img = SP(img, lambda b: title(b, [('o', 'serif', 70, Y.WHITE)], 1210), t, T(13), enter='pop', idle='float', seed=6)
    if t > T(14): img = Y.letter_rise(img, 'CROLLA?', (CX, 1340), 140, Y.RED, t, T(14))
    img = Y.camera(img, t, 0, punches=[T(4), T(7), T(9), T(12), T(14)], shakes=[T(14)])
    img = Y.color_flash(img, t, [T(12)], Y.GREEN, 0.12, 0.25)
    return Y.color_flash(img, t, [T(14)], Y.RED, 0.16, 0.3), True
ev(0, 'boom', 0.6); ev(0.05, 'stamp', 0.5); ev(T(5), 'swipe', 0.6); ev(T(7), 'pop'); ev(T(8), 'swoosh_up', 0.4); ev(T(9), 'click', 0.5); ev(T(11), 'ding', 0.5); ev(T(12), 'pop_hi'); ev(T(13), 'pop', 0.5); ev(T(14), 'riser', 0.3); ev(T(14) + 0.1, 'glitch', 0.6); ev(T(14) + 0.15, 'boom', 0.5)

# ---------- S2 POSTER: ieri sera / oggi ----------
def s2(t):
    img = Y.poster_bg(t)
    img = SP(img, lambda b: title(b, [('ecco cosa è', 'serif', 84, INK), ('SUCCESSO', 'big', 120, INK)], 400), t, T(15), enter='drop', idle='float', seed=7)
    img = SP(img, lambda b: big(b, 'IERI SERA', (CX, 570), 140, Y.GOLDK), t, T(19), enter='stamp', idle='float', seed=8, dur=0.3)
    if t > T(21): img = SP(img, lambda b: title(b, [('e cosa', 'serif', 80, INK), ('GUARDO OGGI', 'big', 120, Y.RED)], 780), t, T(21), enter='rise', idle='float', seed=9)
    if t > T(19):
        d = ImageDraw.Draw(img); d.rounded_rectangle((120, 1020, 890, 1330), radius=30, fill=(24, 22, 30))
        img = Y.timeline_nodes(img, [('IERI', '20:00', 'FED'), ('OGGI', '14:30', 'CPI')], 1150, 1 if t > T(23) else 0, t, T(19), x0=250, x1=760)
    img = Y.camera(img, t, CUTS[1], punches=[T(19), T(23), T(24)], shakes=[T(19)])
    return Y.color_flash(img, t, [T(23)], Y.GOLD, 0.12, 0.25), False
ev(CUTS[1], 'whoosh', 0.7); ev(T(15), 'pop', 0.6); ev(T(18), 'click', 0.5); ev(T(19), 'stamp', 0.7); ev(T(19) + 0.2, 'swoosh_up', 0.5); ev(T(21), 'pop'); ev(T(23), 'ding', 0.6); ev(T(24), 'pop_hi', 0.5)

# ---------- S3 TERMINALE: grafico H1 ricostruito ----------
def _mk():
    path = [(3756, 3763, 3751, 3760), (3760, 3768, 3755, 3766), (3766, 3771, 3759, 3762), (3762, 3770, 3758, 3768), (3768, 3774, 3763, 3765),
            (3765, 3770, 3760, 3767), (3767, 3769, 3717, 3728), (3728, 3796, 3725, 3790), (3790, 3835, 3786, 3822), (3822, 3826, 3806, 3812),
            (3812, 3818, 3802, 3806), (3806, 3814, 3800, 3810), (3810, 3813, 3797, 3801), (3801, 3808, 3794, 3805), (3805, 3809, 3795, 3798),
            (3798, 3806, 3793, 3803), (3803, 3810, 3797, 3800)]
    return [{'o': o, 'h': h, 'l': l, 'c': c, 'g': c >= o} for o, h, l, c in path]
CS = _mk()
BOX = (140, 560, 880, 1260); LO, HI = 3700, 3850
def s3(t):
    img = Y.term_bg(); img = Y.light_sweep(img, t + 0.8, 3.4, 200, 30); img = Y.dust(img, t, 20, 11, Y.ICE, 25)
    d = ImageDraw.Draw(img); d.text((150, 470), 'XAUUSD · H1', font=Y.F(Y.MONO, 34), fill=Y.MUTE, anchor='lm')
    # candele: fino alla FED, poi crollo, poi risalita
    n = 6 if t < T(25) + 0.6 else (6 + min(1, (t - T(34)) / 0.6) if t > T(34) else 6)
    if t > T(39): n = 7 + min(2, 2 * (t - T(39)) / 1.0)
    if t > T(44): n = 9 + min(8, 8 * (t - T(44)) / 1.6)
    lv = []
    if t > T(38): lv.append((3717, 'MINIMO 3.717', Y.RED))
    if t > T(43): lv.append((3835, 'MASSIMO 3.835', Y.GREEN))
    target = int(n) / len(CS); lo_, hi_ = 0.0, 1.0
    for _ in range(30):
        mid = (lo_ + hi_) / 2
        if Y.ease(mid) < target: lo_ = mid
        else: hi_ = mid
    Y.candles_chart(img, CS, BOX, LO, HI, hi_ + 1e-6, levels=lv)
    if t > T(29): img = Y.notification(img, 'FED', 'La FED ha alzato i tassi', 'Ieri alle 20:00', 190, (t - T(29)) / 0.4 if t < T(34) else max(0, 1 - (t - T(34)) / 0.3))
    if t > T(44):
        d = ImageDraw.Draw(img); Y.banner(d, '+115 DOLLARI', 1330, Y.GOLD, (t - T(44)) / 0.4)
    if t > T(48): img = SP(img, lambda b: title(b, [('in', 'serif', 60, Y.WHITE), ('POCHE ORE', 'big', 76, Y.WHITE)], 1440), t, T(48), enter='rise', idle='float', seed=10)
    img = Y.camera(img, t, CUTS[2], punches=[T(29), T(33), T(38), T(43), T(46)], shakes=[T(38), T(43)], push=0.04)
    img = Y.color_flash(img, t, [T(38)], Y.RED, 0.14, 0.25)
    return Y.color_flash(img, t, [T(43), T(46)], Y.GREEN, 0.12, 0.22), True
ev(CUTS[2], 'swipe'); ev(CUTS[2] + 0.05, 'whoosh', 0.5); ev(T(25) + 0.2, 'click', 0.5); ev(T(29), 'bubble'); ev(T(33), 'pop_hi', 0.6)
ev(T(34), 'glitch', 0.5); ev(T(36), 'boom', 0.5); ev(T(38), 'stamp', 0.6); ev(T(39), 'swoosh_up', 0.6); ev(T(41), 'riser', 0.3); ev(T(43), 'ding', 0.7)
[ev(T(44) + k * 0.2, 'tick', 0.3) for k in range(8)]; ev(T(46), 'coin', 0.7); ev(T(48), 'pop', 0.5)

# ---------- S4 NERO-ROSSO: loop ----------
def s4(t):
    img = Y.red_silhouette_bg(t)
    img = SP(img, lambda b: title(b, [('ma la parte', 'serif', 86, Y.WHITE)], 560), t, T(51), enter='drop', idle='float', seed=11)
    img = SP(img, lambda b: title(b, [('che', 'serif', 80, Y.WHITE), ('CONTA', 'big', 170, Y.RED)], 780), t, T(54), enter='stamp', idle='wobble', seed=12, dur=0.3, amp=0.4)
    if t > T(56): img = SP(img, lambda b: title(b, [('arriva', 'serif', 80, Y.WHITE), ('OGGI', 'big', 140, Y.GOLD)], 1010), t, T(56), enter='rise', idle='float', seed=13)
    img = Y.camera(img, t, CUTS[3], punches=[T(55), T(57)], shakes=[T(55)])
    return Y.color_flash(img, t, [T(55)], Y.RED, 0.16, 0.3), True
ev(CUTS[3], 'boom', 0.6); ev(T(51), 'riser', 0.3); ev(T(54), 'stamp'); ev(T(55), 'glitch', 0.5); ev(T(56), 'swoosh_up', 0.5); ev(T(57), 'pop_hi')

# ---------- S5 PROGETTO: CPI ----------
def s5(t):
    img = Y.blueprint_bg(t); img = Y.dust(img, t, 25, 21, Y.WHITE, 30)
    img = Y.clock_hands(img, CX, 420, 110, t, Y.WHITE, 1.2)
    img = SP(img, lambda b: Y.glow_text(b, '14:30', (CX, 640), 150, Y.GOLD), t, T(58), enter='stamp', idle='breathe', seed=14, dur=0.3)
    if t > T(60): img = SP(img, lambda b: title(b, [('esce il', 'serif', 76, Y.WHITE), ('CPI', 'big', 140, Y.WHITE)], 830), t, T(60), enter='drop', idle='float', seed=15)
    d = ImageDraw.Draw(img)
    if t > T(63): Y.hand(d, "l'inflazione americana", (CX, 980), 66, Y.WHITE, Y.ease((t - T(63)) / 0.6))
    if t > T(65): img = SP(img, lambda b: title(b, [('ATTESA', 'big', 90, Y.WHITE)], 1170), t, T(65), enter='rise', idle='float', seed=16)
    if t > T(67): img = SP(img, lambda b: Y.glow_text(b, '3,7%', (CX, 1360), 170, Y.GOLD), t, T(67), enter='stamp', idle='breathe', seed=17, dur=0.3)
    img = Y.camera(img, t, CUTS[4], punches=[T(59), T(62), T(65), T(67)], shakes=[T(67)], push=0.035)
    return Y.color_flash(img, t, [T(67)], Y.GOLD, 0.14, 0.26), True
ev(CUTS[4], 'whoosh', 0.6); [ev(CUTS[4] + 0.1 + k * 0.4, 'tick', 0.3) for k in range(4)]; ev(T(58), 'stamp', 0.6); ev(T(60), 'pop'); ev(T(62), 'pop_hi', 0.5); ev(T(63), 'click', 0.5); ev(T(65), 'swoosh_up', 0.5); ev(T(67), 'boom', 0.5); ev(T(67) + 0.05, 'ding', 0.6)

# ---------- S6 RAGGI ORO: loop ----------
def s6(t):
    img = Y.sunburst_bg(t); img = Y.dust(img, t, 40, 5, Y.GOLD, 40)
    img = SP(img, lambda b: title(b, [("e c'è un", 'serif', 86, Y.WHITE)], 620), t, T(70), enter='drop', idle='float', seed=18)
    img = Y.letter_rise(img, 'LIVELLO', (CX, 820), 190, Y.GOLD, t, T(73))
    if t > T(74): img = SP(img, lambda b: title(b, [('che', 'serif', 80, Y.WHITE), ('DECIDE', 'big', 130, Y.WHITE)], 1040), t, T(74), enter='stamp', idle='wobble', seed=19, dur=0.3, amp=0.4)
    img = Y.camera(img, t, CUTS[5], punches=[T(73), T(75)], shakes=[T(75)])
    return Y.color_flash(img, t, [T(75)], Y.GOLD, 0.15, 0.3), True
ev(CUTS[5], 'swoosh_up', 0.6); ev(T(70), 'pop', 0.5); ev(T(73), 'boom', 0.5); ev(T(74), 'stamp', 0.6); ev(T(75), 'pop_hi', 0.5)

# ---------- S7 QUADERNO: scenari + livello ----------
def s7(t):
    img = Y.grid_paper()
    d = ImageDraw.Draw(img)
    # ramo sinistro: sopra le attese -> oro scende
    if t > T(76): Y.hand(d, 'sopra le attese', (300, 450), 56, Y.RED, Y.ease((t - T(76)) / 0.5)); Y.arrow(d, 300, 510, 300, 780, Y.ease((t - T(81)) / 0.4) if t > T(81) else 0, Y.RED, 8, 31)
    if t > T(82): img = SP(img, lambda b: title(b, [("l'oro", 'serif', 60, INK), ('SCENDE', 'big', 90, Y.RED)], 860, cx=300), t, T(82), enter='pop', idle='float', seed=21)
    d = ImageDraw.Draw(img)
    if t > T(83): Y.hand(d, 'sotto', (720, 450), 56, Y.GREEN_K, Y.ease((t - T(83)) / 0.4)); Y.arrow(d, 720, 780, 720, 510, Y.ease((t - T(84)) / 0.4) if t > T(84) else 0, Y.GREEN_K, 8, 32)
    if t > T(85): img = SP(img, lambda b: title(b, [('può', 'serif', 60, INK), ('RISALIRE', 'big', 90, Y.GREEN_K)], 860, cx=720), t, T(85), enter='pop', idle='float', seed=22)
    if t > T(86): img = SP(img, lambda b: Y.stamp(b, 'DI SOLITO, NON SEMPRE', (CX, 1060), 70, Y.RED, -4), t, T(86), enter='stamp', idle='wobble', seed=23, dur=0.3, amp=0.4)
    if t > T(91): solid_pill(img, 'IL LIVELLO È 3.800', 1300, Y.GOLDK, t, T(91), 80, fg=Y.WHITE)
    img = Y.camera(img, t, CUTS[6], punches=[T(78), T(82), T(85), T(87), T(93)], shakes=[T(93)], push=0.035)
    img = Y.color_flash(img, t, [T(82)], Y.RED, 0.1, 0.2); img = Y.color_flash(img, t, [T(85)], Y.GREEN, 0.1, 0.2)
    return Y.color_flash(img, t, [T(93)], Y.GOLD, 0.14, 0.26), False
ev(CUTS[6], 'swipe', 0.6); ev(T(76), 'click', 0.5); ev(T(78), 'pop', 0.6); ev(T(81), 'swoosh_down' if False else 'whoosh', 0.5); ev(T(82), 'boom', 0.4); ev(T(83), 'click', 0.5); ev(T(84), 'swoosh_up', 0.5); ev(T(85), 'ding', 0.6); ev(T(86), 'stamp', 0.6); ev(T(91), 'pop'); ev(T(93), 'coin', 0.7)

# ---------- S8 NOTTE: sondaggio + CTA ----------
CTA_T = [T(99), T(102), T(104), T(109)]
def s8(t):
    img = Y.night_bg(t); img = Y.dust(img, t, 50, 17, Y.GOLD, 55)
    img = SP(img, lambda b: title(b, [('se ti è stata', 'serif', 80, Y.WHITE), ('UTILE', 'big', 110, Y.GOLD)], 300), t, T(94), enter='drop', idle='float', seed=24)
    if t > T(104): img = SP(img, lambda b: poll_safe(ImageDraw.Draw(b), 1290) or b, t, T(105), enter='pop', idle='float', seed=25)
    img = Y.cta_four(img, t, CTA_T, 'SOPRA/SOTTO', y0=480)
    return Y.camera(img, t, CUTS[7], punches=CTA_T, push=0.03), True
ev(CUTS[7], 'swoosh_up'); ev(T(94), 'pop'); ev(T(98), 'pop_hi', 0.5)
ev(CTA_T[0], 'pop'); ev(CTA_T[1], 'pop_hi'); ev(CTA_T[1] + 0.05, 'bubble', 0.6); ev(CTA_T[2], 'bubble'); ev(T(105), 'pop', 0.6); ev(T(107), 'pop', 0.6); ev(CTA_T[3], 'swoosh_up'); ev(CTA_T[3] + 0.1, 'coin')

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
    img = Y.captions_pop(img, t, WORDS, G, KEYS, dark, end=CUTS[-2] - 0.05)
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
NAME = 'yardfx_reazione_fed_cpi_10dic'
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
        S.music_deep(os.path.join(D, 'base.wav'), DUR, 112)
        a = S.mix(os.path.join(D, 'audio.m4a'), DUR, voce=os.path.join(D, 'voce.mp3'), musica=os.path.join(D, 'base.wav'), eventi=EV, music_db=-17)
        for tag in ['ig', 'tt']:
            lst = os.path.join(D, f'list_{tag}.txt'); open(lst, 'w').write(f"file 'main.mp4'\nfile 'outro_{tag}.mp4'\n")
            subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-i', a, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'copy', '-shortest', '-movflags', '+faststart',
                            os.path.join(D, f'{NAME}_{"instagram" if tag == "ig" else "tiktok"}.mp4')], check=True)
        print('ok', DUR, len(EV))
