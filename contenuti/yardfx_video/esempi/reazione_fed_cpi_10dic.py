"""Reazione gio 10/12/2026: FED di ieri sera + CPI delle 14:30. Struttura in 8 pezzi.
Dati (fonti Kitco 9/12, FXStreet, Mitrade 10/12): FED +0,25 (4,00-4,25%), oro sopra 3.760 prima, minimo 3.717 subito dopo,
massimo 3.854 durante la conferenza (+115 $ dal minimo), stamattina vicino a 3.800. CPI novembre atteso 3,7% a/a (come ottobre).
Grafico H1 ricostruito dallo screenshot TradingView di Salvatore (8:39): minimo 3.717, massimo 3.854, ora 3.775, livelli PH4 3.803 e 3.757.
VARIATO: base S.music_deep, transizioni blur/zoom/tear/whip_v/wipe/whip, mondo blueprint per il CPI.
1 HOOK   NOTTE      T0   3.775 luminoso · dopo la FED · 14:30 CPI · RIMBALZA / CROLLA?
2 INTRO  POSTER     T15  cosa è successo IERI SERA · cosa GUARDO OGGI (linea del tempo a nodi)
3 CORPO  TERMINALE  T25  notifica FED tassi alzati · candele H1: minimo 3.717, massimo 3.854 · banner +115 DOLLARI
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
for i, s in [(3, '3.775'), (37, '3.717,'), (42, '3.854:'), (96, '3.803,'), (98, '3.757.')]: WORDS[i][0] = s
G = Y.make_groups(WORDS)
T = lambda i: WORDS[i][1]
VEND = WORDS[-1][2]
KEYS = {3, 6, 8, 10, 11, 13, 18, 19, 22, 23, 26, 28, 32, 37, 42, 45, 46, 50, 53, 58, 60, 62, 65, 66, 70, 77, 79, 80, 86, 87, 89, 93, 96, 98}
CUTS = [0, T(14), T(24), T(54), T(61), T(73), T(80), T(99), VEND + 0.3]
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
    img = SP(img, lambda b: title(b, [("l'oro è a", 'serif', 80, Y.WHITE)], 300), t, -0.4, enter='drop', idle='float', seed=1)
    img = SP(img, lambda b: Y.glow_text(b, '3.775', (CX, 500), 200, Y.GOLD), t, -0.3, enter='stamp', idle='breathe', seed=2, dur=0.3)
    img = SP(img, lambda b: title(b, [('dopo la', 'serif', 76, Y.MUTE), ('FED', 'big', 120, Y.GOLD)], 700), t, T(4), enter='left', idle='float', seed=3)
    if t > T(7): img = SP(img, lambda b: title(b, [('alle', 'serif', 70, Y.WHITE), ('14:30', 'big', 110, Y.WHITE), ('il', 'serif', 70, Y.WHITE), ('CPI', 'big', 110, Y.GOLD)], 880), t, T(7), enter='rise', idle='float', seed=4)
    if t > T(11): img = SP(img, lambda b: big(b, 'RIMBALZA', (CX, 1090), 140, Y.GREEN), t, T(11), enter='pop', idle='float', seed=5)
    if t > T(12): img = SP(img, lambda b: title(b, [('o', 'serif', 70, Y.WHITE)], 1210), t, T(12), enter='pop', idle='float', seed=6)
    if t > T(13): img = Y.letter_rise(img, 'CROLLA?', (CX, 1340), 140, Y.RED, t, T(13))
    img = Y.camera(img, t, 0, punches=[T(3), T(6), T(8), T(11), T(13)], shakes=[T(13)])
    img = Y.color_flash(img, t, [T(11)], Y.GREEN, 0.12, 0.25)
    return Y.color_flash(img, t, [T(13)], Y.RED, 0.16, 0.3), True
ev(0, 'boom', 0.6); ev(0.05, 'stamp', 0.5); ev(T(4), 'swipe', 0.6); ev(T(6), 'pop'); ev(T(7), 'swoosh_up', 0.4); ev(T(8), 'click', 0.5); ev(T(10), 'ding', 0.5); ev(T(11), 'pop_hi'); ev(T(12), 'pop', 0.5); ev(T(13), 'riser', 0.3); ev(T(13) + 0.1, 'glitch', 0.6); ev(T(13) + 0.15, 'boom', 0.5)

# ---------- S2 POSTER: ieri sera / oggi ----------
def s2(t):
    img = Y.poster_bg(t)
    img = SP(img, lambda b: title(b, [('ecco cosa è', 'serif', 84, INK), ('SUCCESSO', 'big', 120, INK)], 400), t, T(14), enter='drop', idle='float', seed=7)
    img = SP(img, lambda b: big(b, 'IERI SERA', (CX, 570), 140, Y.GOLDK), t, T(18), enter='stamp', idle='float', seed=8, dur=0.3)
    if t > T(20): img = SP(img, lambda b: title(b, [('e cosa', 'serif', 80, INK), ('GUARDO OGGI', 'big', 120, Y.RED)], 780), t, T(20), enter='rise', idle='float', seed=9)
    if t > T(18):
        d = ImageDraw.Draw(img); d.rounded_rectangle((120, 1020, 890, 1330), radius=30, fill=(24, 22, 30))
        img = Y.timeline_nodes(img, [('IERI', '20:00', 'FED'), ('OGGI', '14:30', 'CPI')], 1150, 1 if t > T(22) else 0, t, T(18), x0=250, x1=760)
    img = Y.camera(img, t, CUTS[1], punches=[T(18), T(22), T(23)], shakes=[T(18)])
    return Y.color_flash(img, t, [T(22)], Y.GOLD, 0.12, 0.25), False
ev(CUTS[1], 'whoosh', 0.7); ev(T(14), 'pop', 0.6); ev(T(17), 'click', 0.5); ev(T(18), 'stamp', 0.7); ev(T(18) + 0.2, 'swoosh_up', 0.5); ev(T(20), 'pop'); ev(T(22), 'ding', 0.6); ev(T(23), 'pop_hi', 0.5)

# ---------- S3 TERMINALE: grafico H1 ricostruito ----------
def _mk():
    path = [(3752, 3758, 3744, 3748), (3748, 3755, 3742, 3753), (3753, 3757, 3745, 3747), (3747, 3760, 3746, 3758), (3758, 3766, 3755, 3764),
            (3764, 3778, 3762, 3776), (3776, 3784, 3770, 3772), (3772, 3790, 3771, 3788), (3788, 3797, 3782, 3794), (3794, 3796, 3780, 3782),
            (3782, 3790, 3718, 3770), (3770, 3851, 3768, 3843), (3843, 3854, 3820, 3825), (3825, 3833, 3800, 3815), (3815, 3820, 3795, 3800),
            (3800, 3803, 3755, 3762), (3762, 3790, 3757, 3785), (3785, 3795, 3772, 3790), (3790, 3805, 3780, 3798), (3798, 3803, 3775, 3780),
            (3780, 3788, 3770, 3784), (3784, 3787, 3772, 3775)]
    return [{'o': o, 'h': h, 'l': l, 'c': c, 'g': c >= o} for o, h, l, c in path]
CS = _mk()
BOX = (140, 560, 880, 1260); LO, HI = 3700, 3870
def s3(t):
    img = Y.term_bg(); img = Y.light_sweep(img, t + 0.8, 3.4, 200, 30); img = Y.dust(img, t, 20, 11, Y.ICE, 25)
    d = ImageDraw.Draw(img); d.text((150, 470), 'XAUUSD · H1', font=Y.F(Y.MONO, 34), fill=Y.MUTE, anchor='lm')
    # candele: fino alla FED, poi crollo, poi risalita
    n = 10
    if t > T(33): n = 10 + min(1, (t - T(33)) / 0.6)
    if t > T(38): n = 11 + min(1, (t - T(38)) / 0.6)
    if t > T(43): n = 12 + min(3, 3 * (t - T(43)) / 1.2)
    if t > T(50): n = 15 + min(7, 7 * (t - T(50)) / 1.4)
    lv = []
    if t > T(37): lv.append((3717, 'MINIMO 3.717', Y.RED))
    if t > T(42): lv.append((3854, 'MASSIMO 3.854', Y.GREEN))
    target = int(n) / len(CS); lo_, hi_ = 0.0, 1.0
    for _ in range(30):
        mid = (lo_ + hi_) / 2
        if Y.ease(mid) < target: lo_ = mid
        else: hi_ = mid
    Y.candles_chart(img, CS, BOX, LO, HI, hi_ + 1e-6, levels=lv)
    if t > T(28): img = Y.notification(img, 'FED', 'La FED ha alzato i tassi', 'Ieri alle 20:00', 190, (t - T(28)) / 0.4 if t < T(33) else max(0, 1 - (t - T(33)) / 0.3))
    if t > T(43):
        d = ImageDraw.Draw(img); Y.banner(d, '+130 DOLLARI', 1330, Y.GOLD, (t - T(43)) / 0.4)
    if T(47) < t < T(50): img = SP(img, lambda b: title(b, [('in', 'serif', 60, Y.WHITE), ('POCHE ORE', 'big', 76, Y.WHITE)], 1440), t, T(47), enter='rise', idle='float', seed=10)
    if t > T(50): img = SP(img, lambda b: title(b, [('stanotte è tornato', 'serif', 56, Y.WHITE), ('GIÙ', 'big', 76, Y.RED)], 1440), t, T(50), enter='rise', idle='float', seed=26)
    img = Y.camera(img, t, CUTS[2], punches=[T(28), T(32), T(37), T(42), T(45)], shakes=[T(37), T(42)], push=0.04)
    img = Y.color_flash(img, t, [T(37)], Y.RED, 0.14, 0.25)
    return Y.color_flash(img, t, [T(42), T(45)], Y.GREEN, 0.12, 0.22), True
ev(CUTS[2], 'swipe'); ev(CUTS[2] + 0.05, 'whoosh', 0.5); ev(T(24) + 0.2, 'click', 0.5); ev(T(28), 'bubble'); ev(T(32), 'pop_hi', 0.6)
ev(T(33), 'glitch', 0.5); ev(T(35), 'boom', 0.5); ev(T(37), 'stamp', 0.6); ev(T(38), 'swoosh_up', 0.6); ev(T(40), 'riser', 0.3); ev(T(42), 'ding', 0.7)
[ev(T(43) + k * 0.2, 'tick', 0.3) for k in range(8)]; ev(T(45), 'coin', 0.7); ev(T(47), 'pop', 0.5)

# ---------- S4 NERO-ROSSO: loop ----------
def s4(t):
    img = Y.red_silhouette_bg(t)
    img = SP(img, lambda b: title(b, [('ma la parte', 'serif', 86, Y.WHITE)], 560), t, T(54), enter='drop', idle='float', seed=11)
    img = SP(img, lambda b: title(b, [('che', 'serif', 80, Y.WHITE), ('CONTA', 'big', 170, Y.RED)], 780), t, T(57), enter='stamp', idle='wobble', seed=12, dur=0.3, amp=0.4)
    if t > T(59): img = SP(img, lambda b: title(b, [('arriva', 'serif', 80, Y.WHITE), ('OGGI', 'big', 140, Y.GOLD)], 1010), t, T(59), enter='rise', idle='float', seed=13)
    img = Y.camera(img, t, CUTS[3], punches=[T(58), T(60)], shakes=[T(58)])
    return Y.color_flash(img, t, [T(58)], Y.RED, 0.16, 0.3), True
ev(CUTS[3], 'boom', 0.6); ev(T(54), 'riser', 0.3); ev(T(57), 'stamp'); ev(T(58), 'glitch', 0.5); ev(T(59), 'swoosh_up', 0.5); ev(T(60), 'pop_hi')

# ---------- S5 PROGETTO: CPI ----------
def s5(t):
    img = Y.blueprint_bg(t); img = Y.dust(img, t, 25, 21, Y.WHITE, 30)
    img = Y.clock_hands(img, CX, 420, 110, t, Y.WHITE, 1.2)
    img = SP(img, lambda b: Y.glow_text(b, '14:30', (CX, 640), 150, Y.GOLD), t, T(61), enter='stamp', idle='breathe', seed=14, dur=0.3)
    if t > T(63): img = SP(img, lambda b: title(b, [('esce il', 'serif', 76, Y.WHITE), ('CPI', 'big', 140, Y.WHITE)], 830), t, T(63), enter='drop', idle='float', seed=15)
    d = ImageDraw.Draw(img)
    if t > T(66): Y.hand(d, "l'inflazione americana", (CX, 980), 66, Y.WHITE, Y.ease((t - T(66)) / 0.6))
    if t > T(68): img = SP(img, lambda b: title(b, [('ATTESA', 'big', 90, Y.WHITE)], 1170), t, T(68), enter='rise', idle='float', seed=16)
    if t > T(70): img = SP(img, lambda b: Y.glow_text(b, '3,7%', (CX, 1360), 170, Y.GOLD), t, T(70), enter='stamp', idle='breathe', seed=17, dur=0.3)
    img = Y.camera(img, t, CUTS[4], punches=[T(62), T(65), T(68), T(70)], shakes=[T(70)], push=0.035)
    return Y.color_flash(img, t, [T(70)], Y.GOLD, 0.14, 0.26), True
ev(CUTS[4], 'whoosh', 0.6); [ev(CUTS[4] + 0.1 + k * 0.4, 'tick', 0.3) for k in range(4)]; ev(T(61), 'stamp', 0.6); ev(T(63), 'pop'); ev(T(65), 'pop_hi', 0.5); ev(T(66), 'click', 0.5); ev(T(68), 'swoosh_up', 0.5); ev(T(70), 'boom', 0.5); ev(T(70) + 0.05, 'ding', 0.6)

# ---------- S6 RAGGI ORO: loop ----------
def s6(t):
    img = Y.sunburst_bg(t); img = Y.dust(img, t, 40, 5, Y.GOLD, 40)
    img = SP(img, lambda b: title(b, [('e ci sono', 'serif', 86, Y.WHITE), ('DUE', 'big', 110, Y.WHITE)], 620), t, T(73), enter='drop', idle='float', seed=18)
    img = Y.letter_rise(img, 'LIVELLI', (CX, 820), 190, Y.GOLD, t, T(77))
    if t > T(78): img = SP(img, lambda b: title(b, [('che', 'serif', 80, Y.WHITE), ('DECIDONO', 'big', 130, Y.WHITE)], 1040), t, T(78), enter='stamp', idle='wobble', seed=19, dur=0.3, amp=0.4)
    img = Y.camera(img, t, CUTS[5], punches=[T(77), T(79)], shakes=[T(79)])
    return Y.color_flash(img, t, [T(79)], Y.GOLD, 0.15, 0.3), True
ev(CUTS[5], 'swoosh_up', 0.6); ev(T(73), 'pop', 0.5); ev(T(77), 'boom', 0.5); ev(T(78), 'stamp', 0.6); ev(T(79), 'pop_hi', 0.5)

# ---------- S7 QUADERNO: scenari + livello ----------
def s7(t):
    img = Y.grid_paper()
    d = ImageDraw.Draw(img)
    # ramo sinistro: sopra le attese -> oro scende
    if t > T(80): Y.hand(d, 'sopra le attese', (300, 450), 56, Y.RED, Y.ease((t - T(80)) / 0.5)); Y.arrow(d, 300, 510, 300, 780, Y.ease((t - T(85)) / 0.4) if t > T(85) else 0, Y.RED, 8, 31)
    if t > T(86): img = SP(img, lambda b: title(b, [("l'oro", 'serif', 60, INK), ('SCENDE', 'big', 90, Y.RED)], 860, cx=300), t, T(86), enter='pop', idle='float', seed=21)
    d = ImageDraw.Draw(img)
    if t > T(87): Y.hand(d, 'sotto', (720, 450), 56, Y.GREEN_K, Y.ease((t - T(87)) / 0.4)); Y.arrow(d, 720, 780, 720, 510, Y.ease((t - T(88)) / 0.4) if t > T(88) else 0, Y.GREEN_K, 8, 32)
    if t > T(89): img = SP(img, lambda b: title(b, [('può', 'serif', 60, INK), ('RISALIRE', 'big', 90, Y.GREEN_K)], 860, cx=720), t, T(89), enter='pop', idle='float', seed=22)
    if t > T(90): img = SP(img, lambda b: Y.stamp(b, 'DI SOLITO, NON SEMPRE', (CX, 1060), 70, Y.RED, -4), t, T(90), enter='stamp', idle='wobble', seed=23, dur=0.3, amp=0.4)
    if t > T(94): solid_pill(img, 'SOPRA GUARDO 3.803', 1270, Y.GREEN_K, t, T(94), 70, fg=Y.WHITE)
    if t > T(97): solid_pill(img, 'SOTTO 3.757', 1420, Y.RED, t, T(97), 70, fg=Y.WHITE)
    img = Y.camera(img, t, CUTS[6], punches=[T(82), T(86), T(89), T(91), T(96)], shakes=[T(96)], push=0.035)
    img = Y.color_flash(img, t, [T(86)], Y.RED, 0.1, 0.2); img = Y.color_flash(img, t, [T(89)], Y.GREEN, 0.1, 0.2)
    return Y.color_flash(img, t, [T(96)], Y.GOLD, 0.14, 0.26), False
ev(CUTS[6], 'swipe', 0.6); ev(T(80), 'click', 0.5); ev(T(82), 'pop', 0.6); ev(T(85), 'swoosh_down' if False else 'whoosh', 0.5); ev(T(86), 'boom', 0.4); ev(T(87), 'click', 0.5); ev(T(88), 'swoosh_up', 0.5); ev(T(89), 'ding', 0.6); ev(T(90), 'stamp', 0.6); ev(T(95), 'pop'); ev(T(96), 'coin', 0.7)

# ---------- S8 NOTTE: sondaggio + CTA ----------
CTA_T = [T(104), T(107), T(109), T(114)]
def s8(t):
    img = Y.night_bg(t); img = Y.dust(img, t, 50, 17, Y.GOLD, 55)
    img = SP(img, lambda b: title(b, [('se ti è stata', 'serif', 80, Y.WHITE), ('UTILE', 'big', 110, Y.GOLD)], 300), t, T(99), enter='drop', idle='float', seed=24)
    if t > T(109): img = SP(img, lambda b: poll_safe(ImageDraw.Draw(b), 1290) or b, t, T(110), enter='pop', idle='float', seed=25)
    img = Y.cta_four(img, t, CTA_T, 'SOPRA/SOTTO', y0=480)
    return Y.camera(img, t, CUTS[7], punches=CTA_T, push=0.03), True
ev(CUTS[7], 'swoosh_up'); ev(T(99), 'pop'); ev(T(103), 'pop_hi', 0.5)
ev(CTA_T[0], 'pop'); ev(CTA_T[1], 'pop_hi'); ev(CTA_T[1] + 0.05, 'bubble', 0.6); ev(CTA_T[2], 'bubble'); ev(T(110), 'pop', 0.6); ev(T(112), 'pop', 0.6); ev(CTA_T[3], 'swoosh_up'); ev(CTA_T[3] + 0.1, 'coin')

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
