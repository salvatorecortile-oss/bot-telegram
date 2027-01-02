"""Anteprima settimana 4-8 gennaio 2027 (lun 4/1 ore 10:00): prima settimana dell'anno, venerdì 8 il NFP. Struttura in 8 pezzi + invito in privato.
Fonti (2/1): oro intorno a 3.580 (TradingView 3.577,6 il 2/1; Trading Economics 3.578,5 l'1/1). BLS: Employment Situation di dicembre
venerdì 8/1 alle 8:30 ET = 14:30 ora italiana. Livelli tondi 3.650 / 3.500, sondaggio SOPRA o SOTTO 3.600. Niente previsioni date per certe.
1 HOOK   NOTTE      T0   l'oro apre l'anno a 3.580 (glow) · VENERDÌ · IL PRIMO DATO FORTE · timbro DEL 2027
2 INTRO  POSTER     T15  il GIORNO da segnare · i LIVELLI che guardo IO · COSA NON FACCIO MAI (loop aperto, chiuso nella scena 7)
3 CORPO  TERMINALE  T35  linea del tempo LUN 4-VEN 8, VEN 14:30 acceso · scheda NFP posti di lavoro di dicembre · scheda DISOCCUPAZIONE · IL DATO PIÙ ATTESO
4 LOOP   NERO-ROSSO T66  ma cosa può FARE L'ORO?
5 CORPO  TERMINALE  T71  3 percorsi: molti più → dollaro più forte, oro può scendere · molti meno → può salire · in linea → su, giù e niente · DI SOLITO, NON SEMPRE
6 LOOP   RAGGI ORO  T113 QUALI LIVELLI GUARDO?
7 CORPO  TERMINALE  T118 grafico H1 tra 3.500 e 3.650 · CHIUSURA H1 FUORI · NON ENTRO nei primi minuti · costo per entrare più alto · analisi, non previsione
8 CTA    NOTTE      T160 SALVALA + 4 paletti, commenta SOPRA o SOTTO 3.600?
9 INVITO NOTTE      T190 scrivimi in privato (TikTok) / + link in bio (Instagram) · outro
Base: S.music_guitar (3/1 clock, 2/1 cinematic)."""
import sys, os, math, json, subprocess
sys.path.insert(0, '/home/user/bot-telegram/contenuti/yardfx_video'); import yardfx as Y; import suoni as S
from PIL import Image, ImageDraw, ImageFilter
D = os.path.dirname(os.path.abspath(__file__))
WORDS = json.load(open(os.path.join(D, 'words.json')))
TIKTOK = os.environ.get('TIKTOK') == '1'
G = Y.make_groups(WORDS)
T = lambda i: WORDS[i][1]
LAST_TT = 196
TT_CUT = (WORDS[LAST_TT][2] + WORDS[LAST_TT + 1][1]) / 2
VEND = (TT_CUT - 0.3 + 0.05) if TIKTOK else WORDS[-1][2]
KEYS = {5, 7, 12, 14, 19, 21, 24, 31, 34, 39, 41, 44, 48, 53, 58, 63, 65, 70, 78, 80, 82, 86, 90, 94, 97, 101, 105, 108, 112, 117, 119, 121, 125, 129, 135, 140, 146, 149, 153, 155, 159}
CUTS = [0, T(15), T(35), T(66), T(71), T(113), T(118), T(160), T(190), VEND + 0.3]
OUT_LEN = 3.8 if TIKTOK else 2.6; DUR = CUTS[-1] + OUT_LEN
TRANS = ['zoom', 'tear', 'whip', 'blur', 'wipe', 'whip_v', 'tear', 'zoom']
TD = 0.4
EV = []
def ev(t, n, g=1.0): EV.append((round(t, 3), n, g))
SP = Y.sprite; CX = Y.SAFE_CX; INK = Y.INK
def big(b, s, xy, size, col, font=Y.BIG): ImageDraw.Draw(b).text(xy, s, font=Y.F(font, size), fill=col, anchor='mm')
def title(b, parts, y, cx=CX): Y.mixed_title(ImageDraw.Draw(b), parts, y, cx=cx)
def cs_from(path): return [{'o': o, 'h': h, 'l': l, 'c': c, 'g': c >= o} for o, h, l, c in path]

# 1 HOOK NOTTE
def s1(t):
    img = Y.night_bg(t); img = Y.dust(img, t, 50, 3, Y.GOLD, 50)
    img = SP(img, lambda b: title(b, [("l'oro apre l'anno intorno a", 'serif', 66, Y.WHITE)], 380), t, -0.4, enter='drop', idle='float', seed=1)
    img = Y.glow_text(img, '3.580', (CX, 560), 240, Y.GOLD)
    if t > T(7): img = SP(img, lambda b: big(b, 'VENERDÌ', (CX, 820), 120, Y.ICE), t, T(7), enter='pop', idle='float', seed=3)
    if t > T(9): img = SP(img, lambda b: big(b, 'IL PRIMO DATO FORTE', (CX, 960), 96, Y.WHITE), t, T(9), enter='rise', idle='float', seed=4)
    if t > T(13): img = SP(img, lambda b: Y.stamp(b, 'DEL 2027', (CX, 1140), 130, Y.GOLD, -5), t, T(13), enter='stamp', idle='wobble', seed=6, dur=0.3, amp=0.4)
    img = Y.camera(img, t, 0, punches=[0.6, T(7), T(12), T(14)], shakes=[T(14)])
    img = Y.color_flash(img, t, [0.6], Y.GOLD, 0.1, 0.2)
    return Y.color_flash(img, t, [T(13)], Y.GOLD, 0.14, 0.25), True
ev(0, 'boom', 0.6); ev(0.05, 'whoosh', 0.5); ev(0.6, 'coin', 0.6); ev(T(7), 'pop', 0.6); ev(T(9), 'swoosh_up', 0.4); ev(T(13), 'boom', 0.4); ev(T(13) + 0.05, 'stamp', 0.8)

# 2 POSTER: il giorno, i livelli, cosa non faccio
def s2(t):
    img = Y.poster_bg(t)
    img = SP(img, lambda b: title(b, [('ecco il', 'serif', 76, INK), ('GIORNO', 'big', 130, Y.GOLDK)], 400), t, T(15), enter='drop', idle='float', seed=7)
    if t > T(18): img = SP(img, lambda b: title(b, [('da segnare', 'serif', 70, INK)], 510), t, T(18), enter='rise', idle='float', seed=8)
    if t > T(20): img = SP(img, lambda b: title(b, [('i', 'serif', 76, INK), ('LIVELLI', 'big', 130, INK)], 720), t, T(20), enter='rise', idle='float', seed=9)
    if t > T(22): img = SP(img, lambda b: title(b, [('che guardo', 'serif', 70, INK), ('IO', 'big', 110, Y.GOLDK)], 860), t, T(22), enter='stamp', idle='breathe', seed=10, dur=0.3)
    if t > T(25): img = SP(img, lambda b: title(b, [('e la cosa che', 'serif', 66, INK)], 1060), t, T(25), enter='rise', idle='float', seed=11)
    if t > T(29): img = SP(img, lambda b: Y.stamp(b, 'NON FACCIO MAI', (CX, 1200), 110, Y.RED, -4), t, T(29), enter='stamp', idle='wobble', seed=12, dur=0.3, amp=0.4)
    img = Y.camera(img, t, CUTS[1], punches=[T(17), T(21), T(24), T(31)], shakes=[T(31)])
    return Y.color_flash(img, t, [T(29)], Y.RED, 0.1, 0.2), False
ev(T(15), 'click', 0.6); ev(T(18), 'swoosh_up', 0.4); ev(T(20), 'pop', 0.6); ev(T(22), 'stamp', 0.6); ev(T(25), 'whoosh', 0.4); ev(T(29), 'stamp', 0.8)

# 3 TERMINALE: venerdì il NFP
DAYS5 = [('LUN', '4', ''), ('MAR', '5', ''), ('MER', '6', ''), ('GIO', '7', ''), ('VEN', '8', '14:30')]
def card(b, y, head, sub, col):
    d = ImageDraw.Draw(b); d.rounded_rectangle((150, y - 80, 880, y + 80), radius=28, fill=(26, 28, 36), outline=col, width=4)
    d.text((200, y - 25), head, font=Y.F(Y.BIG, 76), fill=col, anchor='lm')
    if sub: d.text((200, y + 42), sub, font=Y.F(Y.COND, 44), fill=Y.WHITE, anchor='lm')
def s3(t):
    img = Y.term_bg(); img = Y.light_sweep(img, t, 3.4, 200, 25); img = Y.dust(img, t, 20, 13, Y.ICE, 25)
    img = Y.timeline_nodes(img, DAYS5, 380, 4 if t > T(36) else None, t, T(35), 140, 890)
    if t > T(38): img = SP(img, lambda b: big(b, 'VENERDÌ 8 · 14:30', (CX, 620), 88, Y.GOLD), t, T(38), enter='stamp', idle='breathe', seed=11, dur=0.3)
    if t > T(42): img = SP(img, lambda b: card(b, 800, 'NFP', 'posti di lavoro creati a dicembre' if t > T(45) else '', Y.GOLD) or b, t, T(42), enter='left', idle='float', seed=12)
    if t > T(54): img = SP(img, lambda b: card(b, 1000, 'DISOCCUPAZIONE', 'esce insieme' if t > T(55) else '', Y.ICE) or b, t, T(54), enter='right', idle='float', seed=13)
    if t > T(59): img = SP(img, lambda b: Y.stamp(b, 'IL DATO PIÙ ATTESO', (CX, 1250), 92, Y.GOLD, -4), t, T(59), enter='stamp', idle='wobble', seed=14, dur=0.3, amp=0.4)
    img = Y.camera(img, t, CUTS[2], punches=[T(38), T(44), T(48), T(54), T(63)], shakes=[T(63)], push=0.03)
    return Y.color_flash(img, t, [T(38)], Y.GOLD, 0.1, 0.2), True
ev(T(35), 'swipe', 0.6); [ev(T(35) + k * 0.12, 'tick', 0.3) for k in range(5)]; ev(T(38), 'stamp', 0.6); ev(T(42), 'pop', 0.6); ev(T(45), 'click', 0.4); ev(T(54), 'pop', 0.6)
ev(T(55), 'click', 0.4); ev(T(59), 'stamp', 0.8); ev(T(63), 'boom', 0.35)

# 4 LOOP nero-rosso
def s4(t):
    img = Y.red_silhouette_bg(t)
    img = SP(img, lambda b: title(b, [('ma cosa può', 'serif', 80, Y.WHITE)], 700), t, T(66), enter='drop', idle='float', seed=15)
    if t > T(69): img = SP(img, lambda b: big(b, 'FARE', (CX, 860), 130, Y.WHITE), t, T(69), enter='pop', idle='float', seed=16)
    if t > T(70): img = SP(img, lambda b: big(b, "L'ORO?", (CX, 1030), 150, Y.GOLD), t, T(70), enter='stamp', idle='wobble', seed=17, dur=0.3, amp=0.4)
    img = Y.camera(img, t, CUTS[3], punches=[T(69), T(70)], shakes=[T(70)])
    return Y.color_flash(img, t, [T(70)], Y.RED, 0.15, 0.28), True
ev(T(66), 'riser', 0.3); ev(T(69), 'pop', 0.5); ev(T(70), 'stamp', 0.8)

# 5 TERMINALE: i tre percorsi
def s5(t):
    img = Y.term_bg(); img = Y.dust(img, t, 20, 7, Y.ICE, 20)
    img = SP(img, lambda b: big(b, 'DOPO IL NFP', (CX, 290), 96, Y.WHITE), t, T(71), enter='drop', idle='float', seed=18)
    d = ImageDraw.Draw(img); st = (190, 800)
    d.ellipse((st[0] - 16, st[1] - 16, st[0] + 16, st[1] + 16), fill=Y.GOLD)
    d.text((st[0], st[1] + 50), '14:30', font=Y.F(Y.COND, 40), fill=Y.GOLD, anchor='mm')
    if t > T(77): Y.scenario_paths(d, st, [((880, 1130), 'MOLTI PIÙ: ORO PUÒ SCENDERE', Y.RED)], t, T(77))
    if t > T(82): img = SP(img, lambda b: Y.pill(ImageDraw.Draw(b), 'DOLLARO PIÙ FORTE', (560, 1230), Y.ICE, 44, filled=True) or b, t, T(82), enter='pop', idle='breathe', seed=19)
    d = ImageDraw.Draw(img)
    if t > T(93): Y.scenario_paths(d, st, [((880, 500), 'MOLTI MENO: ORO PUÒ SALIRE', Y.GREEN)], t, T(93))
    if t > T(100): Y.scenario_paths(d, st, [((880, 800), 'IN LINEA: SU, GIÙ E NIENTE', Y.MUTE)], t, T(100))
    if t > T(109): img = SP(img, lambda b: Y.stamp(b, 'DI SOLITO, NON SEMPRE', (CX, 1380), 86, Y.GOLD, -4), t, T(109), enter='stamp', idle='wobble', seed=20, dur=0.3, amp=0.4)
    img = Y.camera(img, t, CUTS[4], punches=[T(78), T(86), T(90), T(94), T(97), T(101), T(108), T(112)], shakes=[T(112)], push=0.03)
    return Y.color_flash(img, t, [T(109)], Y.GOLD, 0.1, 0.2), True
ev(T(71), 'swipe', 0.6); ev(T(77), 'whoosh', 0.5); ev(T(90), 'glitch', 0.3); ev(T(82), 'pop', 0.5); ev(T(93), 'swoosh_up', 0.5); ev(T(97), 'ding', 0.4); ev(T(100), 'whoosh', 0.4); ev(T(109), 'stamp', 0.8)

# 6 LOOP raggi oro
def s6(t):
    img = Y.sunburst_bg(t); img = Y.dust(img, t, 40, 5, Y.GOLD, 40)
    img = SP(img, lambda b: title(b, [('e allora', 'serif', 80, Y.WHITE)], 700), t, T(113), enter='drop', idle='float', seed=26)
    if t > T(115): img = Y.letter_rise(img, 'QUALI LIVELLI', (CX, 880), 140, Y.GOLD, t, T(115))
    if t > T(117): img = SP(img, lambda b: big(b, 'GUARDO?', (CX, 1050), 120, Y.WHITE), t, T(117), enter='stamp', idle='wobble', seed=27, dur=0.3, amp=0.4)
    img = Y.camera(img, t, CUTS[5], punches=[T(115), T(117)], shakes=[T(117)])
    return Y.color_flash(img, t, [T(115)], Y.GOLD, 0.14, 0.26), True
ev(T(113), 'riser', 0.35); ev(T(115), 'boom', 0.45); ev(T(117), 'stamp', 0.7)

# 7 TERMINALE: i livelli e la regola dei primi minuti
_P = [(3700, 3712, 3692, 3708), (3708, 3722, 3700, 3718), (3718, 3726, 3704, 3709), (3709, 3716, 3688, 3694), (3694, 3709, 3684, 3703), (3703, 3728, 3699, 3724),
      (3724, 3763, 3720, 3741), (3741, 3768, 3738, 3761)]
P7 = [tuple(3575 + (p - 3700) * 1.5 for p in c) for c in _P]
def s7(t):
    img = Y.term_bg(); img = Y.dust(img, t, 20, 17, Y.ICE, 25)
    img = SP(img, lambda b: (Y.key_box(ImageDraw.Draw(b), 'H1', (220, 290), 64, 1), ImageDraw.Draw(b).text((290, 290), 'XAUUSD', font=Y.F(Y.COND, 56), fill=Y.MUTE, anchor='lm'))[0] or b, t, T(118), enter='left', idle='float', seed=28)
    box = (170, 450, 880, 1060); n = 8; step = 520 / n
    d = ImageDraw.Draw(img); d.rounded_rectangle((box[0] - 20, box[1] - 40, box[2] + 20, box[3] + 40), radius=22, fill=(20, 19, 24), outline=(50, 46, 40), width=2)
    d.text((box[0], box[1] - 18), 'esempio didattico', font=Y.F(Y.SANS, 26), fill=(150, 150, 150), anchor='lm')
    k = 6 if t < T(124) else 8
    cb = (box[0], box[1], box[0] + step * k, box[3])
    py = Y.candles_chart(img, cs_from(P7[:k]), cb, 3485, 3692, Y.ease((t - T(118)) / 0.8) if t < T(124) else 1.0, panel=False)
    d = ImageDraw.Draw(img)
    for p, lab, col, t0 in ((3650, 'SOPRA 3.650', Y.GREEN, T(118)), (3500, 'SOTTO 3.500', Y.RED, T(120))):
        if t < t0: continue
        y = py(p); a = Y.ease((t - t0) / 0.4)
        for xx in range(box[0], int(box[0] + (box[2] - box[0]) * a), 26): d.line([(xx, y), (xx + 14, y)], fill=col, width=4)
        tw = d.textlength(lab, font=Y.F(Y.COND, 38)); d.rounded_rectangle((box[2] - tw - 30, y - 26, box[2], y + 26), radius=10, fill=col)
        d.text((box[2] - 15, y), lab, font=Y.F(Y.COND, 38), fill=Y.DARK, anchor='rm')
    if t > T(127): Y.tag_pointer(ImageDraw.Draw(img), 'CHIUSURA H1 FUORI', (box[0] + 12 + 7 * step, py(3666)), (330, py(3680)), Y.ease((t - T(127)) / 0.4), Y.GREEN)
    if t > T(133): img = SP(img, lambda b: big(b, 'PRIMI MINUTI DOPO IL DATO', (CX, 1170), 60, Y.WHITE), t, T(133), enter='rise', idle='float', seed=30)
    if t > T(139): img = SP(img, lambda b: Y.stamp(b, 'NON ENTRO', (CX, 1280), 100, Y.RED, -4), t, T(139), enter='stamp', idle='wobble', seed=29, dur=0.3, amp=0.4)
    if t > T(148): img = SP(img, lambda b: Y.pill(ImageDraw.Draw(b), 'IL COSTO PER ENTRARE SI ALLARGA', (CX, 1390), Y.RED, 40) or b, t, T(148), enter='pop', idle='float', seed=31)
    if t > T(154): img = SP(img, lambda b: Y.pill(ImageDraw.Draw(b), 'ANALISI, NON UNA PREVISIONE SICURA', (CX, 1480), Y.GOLD, 38, filled=True) or b, t, T(154), enter='pop', idle='breathe', seed=32)
    img = Y.camera(img, t, CUTS[6], punches=[T(119), T(121), T(125), T(129), T(135), T(140), T(146), T(153)], shakes=[T(140)], push=0.03)
    img = Y.color_flash(img, t, [T(127)], Y.GREEN, 0.1, 0.2)
    return Y.color_flash(img, t, [T(139)], Y.RED, 0.12, 0.22), True
ev(T(118), 'swipe', 0.6); [ev(T(118) + k * 0.12, 'tick', 0.25) for k in range(6)]; ev(T(119), 'pop_hi', 0.5); ev(T(121), 'pop_hi', 0.5); ev(T(124), 'click', 0.5); ev(T(127), 'ding', 0.6)
ev(T(133), 'whoosh', 0.4); ev(T(139), 'stamp', 0.8); ev(T(143), 'glitch', 0.3); ev(T(148), 'alert', 0.5); ev(T(154), 'pop', 0.5)

# 8 CTA NOTTE (+ SALVALA)
CTA_T = [T(166), T(167), T(171), T(185)]
def s8(t):
    img = Y.night_bg(t); img = Y.dust(img, t, 50, 17, Y.GOLD, 55)
    img = SP(img, lambda b: title(b, [('se ti è stata', 'serif', 80, Y.WHITE), ('UTILE', 'big', 110, Y.GOLD)], 230), t, T(160), enter='drop', idle='float', seed=46)
    if t > T(165): img = SP(img, lambda b: Y.pill(ImageDraw.Draw(b), 'SALVALA', (CX, 345), Y.GOLD, 46, filled=True) or b, t, T(165), enter='stamp', idle='breathe', seed=47, dur=0.3)
    img = Y.cta_four(img, t, CTA_T, 'SOPRA/SOTTO', y0=560)
    if t > T(175): img = SP(img, lambda b: title(b, [('a fine settimana sopra o sotto', 'serif', 50, Y.WHITE), ('3.600?', 'big', 80, Y.GOLD)], 1480), t, T(175), enter='rise', idle='float', seed=48)
    return Y.camera(img, t, CUTS[7], punches=[T(165)] + CTA_T + [T(183)], push=0.03), True
ev(T(160), 'pop'); ev(T(164), 'pop_hi', 0.5); ev(T(165), 'stamp', 0.6); ev(CTA_T[0], 'pop'); ev(CTA_T[1], 'pop_hi'); ev(CTA_T[1] + 0.05, 'bubble', 0.6); ev(CTA_T[2], 'bubble'); ev(T(175), 'swoosh_up', 0.4); ev(T(183), 'ding', 0.5); ev(CTA_T[3], 'swoosh_up'); ev(CTA_T[3] + 0.1, 'coin')

# 9 INVITO IN PRIVATO
def bubble_icon(d, cx, cy, s, col):
    d.rounded_rectangle((cx - s, cy - s * 0.7, cx + s, cy + s * 0.55), radius=int(s * 0.35), outline=col, width=10)
    d.polygon([(cx - s * 0.45, cy + s * 0.5), (cx - s * 0.75, cy + s * 0.95), (cx - s * 0.1, cy + s * 0.5)], fill=col)
    for k in (-1, 0, 1): d.ellipse((cx + k * s * 0.45 - 12, cy - 12 - s * 0.08, cx + k * s * 0.45 + 12, cy + 12 - s * 0.08), fill=col)
def link_icon(d, cx, cy, s, col):
    for dx in (-0.35, 0.35): d.rounded_rectangle((cx + dx * s - s * 0.45, cy - s * 0.22, cx + dx * s + s * 0.45, cy + s * 0.22), radius=int(s * 0.22), outline=col, width=10)
def s9(t):
    img = Y.night_bg(t); img = Y.light_beams(img, t); img = Y.dust(img, t, 40, 23, Y.GOLD, 45)
    img = SP(img, lambda b: title(b, [('se vuoi più', 'serif', 76, Y.WHITE), ('INFORMAZIONI', 'big', 104, Y.GOLD)], 330), t, T(190), enter='drop', idle='float', seed=34)
    if t > T(194):
        img = SP(img, lambda b: bubble_icon(ImageDraw.Draw(b), CX, 620, 130, Y.WHITE) or b, t, T(194), enter='pop', idle='float', seed=35)
        img = SP(img, lambda b: big(b, 'SCRIVIMI IN PRIVATO', (CX, 860), 92, Y.WHITE), t, T(194) + 0.1, enter='stamp', idle='breathe', seed=36, dur=0.3)
    if not TIKTOK and t > T(197):
        img = SP(img, lambda b: title(b, [('o', 'serif', 70, Y.WHITE)], 1010), t, T(197), enter='pop', idle='float', seed=37)
        img = SP(img, lambda b: link_icon(ImageDraw.Draw(b), CX, 1160, 120, Y.GOLD) or b, t, T(200), enter='pop', idle='float', seed=38)
        img = SP(img, lambda b: big(b, 'CLICCA IL LINK IN BIO', (CX, 1330), 88, Y.GOLD), t, T(198), enter='stamp', idle='breathe', seed=39, dur=0.3)
    img = Y.camera(img, t, CUTS[8], punches=[T(193), T(194), T(200)], push=0.03)
    return Y.color_flash(img, t, [T(194)], Y.GOLD, 0.1, 0.2), True
ev(T(190), 'pop'); ev(T(193), 'pop_hi', 0.5); ev(T(194), 'bubble'); ev(T(194) + 0.1, 'stamp', 0.6)
if not TIKTOK: ev(T(197), 'pop', 0.5); ev(T(200), 'click', 0.7); ev(T(198), 'stamp', 0.6)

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
NAME = 'yardfx_anteprima_4-8gen_nfp'
if __name__ == '__main__':
    m = sys.argv[1]; tag = 'tt' if TIKTOK else 'ig'
    if m == 'preview':
        Y.contact_sheet(frame, [float(x) for x in sys.argv[2:]], os.path.join(D, 'preview.png'), w=int(os.environ.get('PW','180')))
    elif m == 'main':
        enc(os.path.join(D, 'main.mp4'), 0, int(CUTS[8] * Y.FPS))
    elif m == 'tail':
        enc(os.path.join(D, f'tail_{tag}.mp4'), int(CUTS[8] * Y.FPS), int(DUR * Y.FPS))
    elif m == 'mix':
        S.music_guitar(os.path.join(D, f'base_{tag}.wav'), DUR)
        v = os.path.join(D, 'voce.mp3')
        if TIKTOK:
            v = os.path.join(D, 'voce_tt.wav'); Y.cut_voice(os.path.join(D, 'voce.mp3'), WORDS, LAST_TT, v)
        a = S.mix(os.path.join(D, f'audio_{tag}.m4a'), DUR, voce=v, musica=os.path.join(D, f'base_{tag}.wav'), eventi=EV, music_db=-20)
        lst = os.path.join(D, f'list_{tag}.txt'); open(lst, 'w').write(f"file 'main.mp4'\nfile 'tail_{tag}.mp4'\n")
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-i', a, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'copy', '-shortest', '-movflags', '+faststart',
                        os.path.join(D, f'{NAME}_{"tiktok" if TIKTOK else "instagram"}.mp4')], check=True)
        print('ok', DUR, len(EV))
