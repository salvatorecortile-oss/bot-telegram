"""Fuffa vs realtà #4: la foto (screenshot) della vincita (lun 28/12/2026 ore 10:00). Struttura in 8 pezzi + invito in privato.
ESEMPIO DIDATTICO (detto a voce e scritto a schermo): 10 operazioni, 9 chiuse a +10 = +90, la decima senza stop vero -150 -> totale -60.
Nella voce si dice «foto» (non «screenshot», parola inglese a rischio di pronuncia); a schermo resta SCREENSHOT.
TIKTOK SAFE: nessuna persona o servizio nominato, niente lusso/soldi in primo piano, nessuna promessa, «non una garanzia», CTA CHECKLIST.
1  HOOK   NERO       T0   telefono con +10 verde · NON DIMOSTRA NIENTE · CONTI VERI
2  INTRO  POSTER     T12  cosa NASCONDE · cosa GUARDARE
3  CORPO  TERMINALE  T24  ESEMPIO DIDATTICO · 10 caselle, 9 verdi +10 · TOTALE +90 (curva che sale piano)
4  LOOP   NERO-ROSSO T40  NE MANCA UNA · quella che NON VEDI
5  CORPO  TERMINALE  T50  la decima: -150 (la curva crolla) · TOTALE -60 · 9 SU 10 VINTE -> CONTO IN PERDITA
6  LOOP   RAGGI BLU  T74  COSA GUARDARE?
7  CORPO  BLUEPRINT  T78  1 STORICO COMPLETO (anche gli stop) · 2 RISCHIO vs OBIETTIVO (barre) · un solo stop cancella tutto
8  FIRMA  POSTER     T115 io ti mostro TUTTO, anche gli STOP · ESEMPIO DIDATTICO · NON UNA GARANZIA
9  CTA    NOTTE      T129 SALVALA + 4 paletti, commenta CHECKLIST
10 INVITO NOTTE      T148
MUSICA: S.music_pizzicato (mai usata), music_db -20 (26/12 chitarra, 27/12 swing)."""
import sys, os, math, json, subprocess
sys.path.insert(0, '/home/user/bot-telegram/contenuti/yardfx_video'); import yardfx as Y; import suoni as S
from PIL import Image, ImageDraw
D = os.path.dirname(os.path.abspath(__file__))
WORDS = json.load(open(os.path.join(D, 'words.json')))
TIKTOK = os.environ.get('TIKTOK') == '1'
G = Y.make_groups(WORDS)
T = lambda i: WORDS[i][1]
LAST_TT = 154
TT_CUT = (WORDS[LAST_TT][2] + WORDS[LAST_TT + 1][1]) / 2
VEND = (TT_CUT - 0.25) if TIKTOK else WORDS[-1][2]
KEYS = {4, 7, 11, 16, 22, 25, 26, 28, 33, 35, 39, 42, 49, 53, 55, 58, 63, 65, 73, 77, 81, 90, 93, 101, 104, 107, 110, 114, 118, 121, 128}
CUTS = [0, T(12), T(24), T(40), T(50), T(74), T(78), T(115), T(129), T(148), VEND + 0.3]
OUT_LEN = 3.8 if TIKTOK else 2.6; DUR = CUTS[-1] + OUT_LEN
TRANS = ['tear', 'zoom', 'whip_v', 'wipe', 'blur', 'whip', 'tear', 'zoom', 'wipe']
TD = 0.4
EV = []
def ev(t, n, g=1.0): EV.append((round(t, 3), n, g))
SP = Y.sprite; CX = Y.SAFE_CX; INK = Y.INK; E = Y.ease
def big(b, s, xy, size, col, font=Y.BIG): ImageDraw.Draw(b).text(xy, s, font=Y.F(font, size), fill=col, anchor='mm')
def title(b, parts, y, cx=CX): Y.mixed_title(ImageDraw.Draw(b), parts, y, cx=cx)
def card(b, box, fill, line, txt, size, col):
    d = ImageDraw.Draw(b); d.rounded_rectangle(box, radius=22, fill=fill, outline=line, width=5)
    if txt: big(b, txt, ((box[0] + box[2]) / 2, (box[1] + box[3]) / 2), size, col)
    return b

def screen_win():
    s = Image.new('RGB', (600, 1100), (18, 20, 26)); d = ImageDraw.Draw(s)
    d.text((300, 120), 'XAUUSD · BUY', font=Y.F(Y.COND, 54), fill=(200, 200, 205), anchor='mm')
    d.rounded_rectangle((60, 260, 540, 620), radius=30, fill=(16, 60, 36))
    d.text((300, 380), 'CHIUSA', font=Y.F(Y.COND, 50), fill=(140, 230, 170), anchor='mm')
    d.text((300, 500), '+10', font=Y.F(Y.BIG, 170), fill=Y.GREEN, anchor='mm')
    for k in range(5): d.rounded_rectangle((80, 700 + k * 70, 520 - (k % 3) * 70, 730 + k * 70), radius=12, fill=(40, 42, 50))
    return s
SCREEN = screen_win()

# 1 HOOK
def s1(t):
    img = Y.dark_bg(t)
    img = SP(img, lambda b: big(b, 'SCREENSHOT DELLA VINCITA', (CX, 270), 70, Y.WHITE), t, -0.6, enter='none', idle='float', seed=1)
    img = Y.phone(img, SCREEN, CX, 700, h=720, tilt=0.06 * math.sin(t * 1.3))
    if t > T(5): img = SP(img, lambda b: Y.stamp(b, 'NON DIMOSTRA NIENTE', (CX, 1215), 92, Y.RED, -5), t, T(5), enter='stamp', idle='wobble', seed=2, dur=0.3, amp=0.4)
    if t > T(8): img = SP(img, lambda b: Y.pill(ImageDraw.Draw(b), 'FACCIAMO I CONTI VERI', (CX, 1390), Y.GOLD, 54, filled=True) or b, t, T(8), enter='pop', idle='breathe', seed=3)
    img = Y.camera(img, t, 0, punches=[0.2, T(5), T(10)], shakes=[T(7)])
    return Y.color_flash(img, t, [T(7)], Y.RED, 0.12, 0.22), True
ev(0, 'boom', 0.5); ev(0.05, 'whoosh', 0.4); ev(0.4, 'coin', 0.5); ev(T(5), 'stamp', 0.9); ev(T(8), 'pop', 0.6); ev(T(10), 'click', 0.5)

# 2 INTRO
def s2(t):
    img = Y.poster_bg(t)
    img = SP(img, lambda b: title(b, [('cosa', 'serif', 90, INK), ('NASCONDE', 'big', 150, Y.RED)], 560), t, T(15), enter='drop', idle='float', seed=4)
    img = SP(img, lambda b: big(b, 'QUELLA FOTO', (CX, 720), 70, INK), t, T(17), enter='pop', idle='float', seed=5) if t > T(17) else img
    if t > T(19): img = SP(img, lambda b: title(b, [('e cosa', 'serif', 80, INK), ('GUARDARE', 'big', 130, Y.GREEN_K)], 960), t, T(20), enter='rise', idle='float', seed=6)
    img = Y.camera(img, t, CUTS[1], punches=[T(16), T(22)], push=0.03)
    return img, False
ev(T(12), 'swipe', 0.5); ev(T(16), 'pop', 0.6); ev(T(17), 'pop_hi', 0.4); ev(T(20), 'swoosh_up', 0.5); ev(T(22), 'ding', 0.4)

# curva del conto (esempio didattico)
EQ = [0] + [10 * (k + 1) for k in range(9)] + [-60]
def equity(d, box, k, a=1.0):
    x0, y0, x1, y1 = box; lo, hi = -80, 100
    X = lambda i: x0 + (x1 - x0) * i / 10; Yv = lambda v: y1 - (v - lo) / (hi - lo) * (y1 - y0)
    d.line([(x0, Yv(0)), (x1, Yv(0))], fill=(90, 90, 100), width=2); d.text((x0 - 12, Yv(0)), '0', font=Y.F(Y.COND, 34), fill=Y.MUTE, anchor='rm')
    kf = int(k); pts = [(X(i), Yv(EQ[i])) for i in range(kf + 1)]
    if kf < 10 and k > kf: pts.append((X(kf) + (X(kf + 1) - X(kf)) * (k - kf), Yv(EQ[kf] + (EQ[kf + 1] - EQ[kf]) * (k - kf))))
    if len(pts) > 1:
        d.line(pts[:10] if len(pts) > 10 else pts, fill=Y.GREEN, width=7, joint='curve')
        if k > 9: d.line(pts[9:], fill=Y.RED, width=8)

def boxes(d, n_green, red, y, t, t0):
    for i in range(10):
        tt = t0 + 0.12 * i
        if t < tt: continue
        x = 140 + i * 82; is_red = i == 9
        if is_red and not red: d.rounded_rectangle((x, y, x + 70, y + 70), radius=12, outline=(110, 110, 120), width=3); d.text((x + 35, y + 35), '?', font=Y.F(Y.BIG, 44), fill=(130, 130, 140), anchor='mm'); continue
        d.rounded_rectangle((x, y, x + 70, y + 70), radius=12, fill=Y.RED if is_red else Y.GREEN)

# 3 CORPO: nove vincite
def s3(t):
    img = Y.term_bg(); img = Y.dust(img, t, 20, 5, Y.GREEN, 20); d = ImageDraw.Draw(img)
    img = SP(img, lambda b: Y.pill(ImageDraw.Draw(b), 'ESEMPIO DIDATTICO', (CX, 260), Y.GOLD, 46) or b, t, T(24), enter='pop', idle='breathe', seed=7)
    d = ImageDraw.Draw(img)
    if t > T(26): d.text((CX, 380), '10 OPERAZIONI', font=Y.F(Y.BIG, 80), fill=Y.WHITE, anchor='mm'); boxes(d, 9, False, 450, t, T(26))
    if t > T(28):
        n = min(9, max(0, int((t - T(28)) / ((T(38) - T(28)) / 9)) + 1))
        equity(d, (200, 640, 900, 1060), min(9, (t - T(28)) / (T(38) - T(28)) * 9))
        if t > T(34): d.text((CX, 590), '+10 CIASCUNA', font=Y.F(Y.BIG, 60), fill=Y.GREEN, anchor='mm')
    if t > T(37): img = SP(img, lambda b: card(b, (220, 1150, 860, 1300), (14, 50, 30), Y.GREEN, 'TOTALE ' + Y.count_text(0, 90, t, T(38), 0.6, '{:+.0f}'), 80, Y.GREEN), t, T(37), enter='stamp', idle='breathe', seed=8, dur=0.3)
    img = Y.camera(img, t, CUTS[2], punches=[T(26), T(28), T(35), T(39)], push=0.03)
    return img, True
ev(T(24), 'pop', 0.5); ev(T(26), 'click', 0.5); [ev(T(26) + 0.12 * i, 'tick', 0.25) for i in range(10)]; ev(T(28), 'swoosh_up', 0.4); ev(T(35), 'pop_hi', 0.4); ev(T(37), 'stamp', 0.6); ev(T(39), 'coin', 0.6)

# 4 LOOP
def s4(t):
    img = Y.red_silhouette_bg(t)
    img = SP(img, lambda b: title(b, [('ma', 'serif', 90, Y.WHITE)], 620), t, T(40), enter='drop', idle='float', seed=9)
    if t > T(41): img = Y.letter_rise(img, 'NE MANCA UNA', (CX, 790), 140, Y.RED, t, T(41))
    if t > T(44): img = SP(img, lambda b: big(b, 'QUELLA CHE NON VEDI', (CX, 980), 76, Y.WHITE, Y.COND), t, T(44), enter='pop', idle='float', seed=10)
    img = Y.camera(img, t, CUTS[3], punches=[T(42), T(48)], shakes=[T(48)])
    return Y.color_flash(img, t, [T(48)], Y.RED, 0.15, 0.25), True
ev(T(40), 'riser', 0.3); ev(T(42), 'boom', 0.45); ev(T(44), 'pop', 0.5); ev(T(48), 'glitch', 0.4)

# 5 CORPO: la decima
def s5(t):
    img = Y.term_bg(); img = Y.dust(img, t, 20, 6, Y.RED, 20); d = ImageDraw.Draw(img)
    d.text((CX, 270), 'LA DECIMA', font=Y.F(Y.BIG, 90), fill=Y.WHITE, anchor='mm')
    if t > T(52): d.text((CX, 365), 'STOP LONTANISSIMO · O NESSUNO STOP', font=Y.F(Y.COND, 44), fill=Y.MUTE, anchor='mm')
    boxes(d, 9, t > T(57), 430, t, -10)
    kk = 9 if t < T(57) else 9 + E((t - T(57)) / 0.7)
    equity(d, (200, 580, 900, 1000), kk)
    if t > T(57): d.text((870, 990), '-150', font=Y.F(Y.BIG, 80), fill=Y.RED, anchor='rm')
    if t > T(61): img = SP(img, lambda b: card(b, (220, 1060, 860, 1200), (60, 14, 14), Y.RED, 'TOTALE ' + Y.count_text(90, -60, t, T(62), 0.6, '{:+.0f}'), 80, Y.RED), t, T(61), enter='stamp', idle='wobble', seed=11, dur=0.3, amp=0.4)
    if t > T(64): img = SP(img, lambda b: big(b, '9 SU 10 VINTE', (CX, 1280), 66, Y.GREEN), t, T(64), enter='pop', idle='float', seed=12)
    if t > T(69): img = SP(img, lambda b: big(b, 'CONTO IN PERDITA', (CX, 1380), 80, Y.RED), t, T(69), enter='stamp', idle='wobble', seed=13, dur=0.3, amp=0.4)
    img = Y.camera(img, t, CUTS[4], punches=[T(52), T(63), T(65), T(73)], shakes=[T(58)])
    return Y.color_flash(img, t, [T(58), T(73)], Y.RED, 0.15, 0.25), True
ev(T(50), 'swipe', 0.5); ev(T(52), 'alert', 0.4); ev(T(57), 'whoosh', 0.5); ev(T(58), 'boom', 0.6); ev(T(61), 'stamp', 0.7); ev(T(64), 'pop', 0.4); ev(T(69), 'stamp', 0.8); ev(T(73), 'glitch', 0.4)

# 6 LOOP
def s6(t):
    img = Y.sunburst_bg(t, col=(14, 34, 84), col2=(6, 10, 24))
    img = SP(img, lambda b: title(b, [('allora cosa', 'serif', 90, Y.WHITE)], 640), t, T(74), enter='drop', idle='float', seed=14)
    if t > T(76): img = SP(img, lambda b: big(b, 'DEVI GUARDARE?', (CX, 820), 130, Y.GOLD), t, T(76), enter='stamp', idle='breathe', seed=15, dur=0.3)
    img = Y.camera(img, t, CUTS[5], punches=[T(77)])
    return img, True
ev(T(74), 'whoosh', 0.4); ev(T(77), 'ding', 0.6)

# 7 CORPO: cosa guardare
def s7(t):
    img = Y.blueprint_bg(t); d = ImageDraw.Draw(img)
    img = SP(img, lambda b: (Y.number_badge(ImageDraw.Draw(b), 1, (190, 280), 1.0, Y.GOLD), ImageDraw.Draw(b).text((260, 280), 'STORICO COMPLETO', font=Y.F(Y.BIG, 74), fill=Y.WHITE, anchor='lm'))[0] or b, t, T(78), enter='left', idle='float', seed=16)
    if t > T(82):
        d = ImageDraw.Draw(img)
        for i in range(10):
            tt = T(82) + 0.1 * i
            if t > tt: x = 140 + i * 82; d.rounded_rectangle((x, 380, x + 70, 450), radius=12, fill=Y.RED if i in (3, 7) else Y.GREEN)
        if t > T(86): img = SP(img, lambda b: Y.pill(ImageDraw.Draw(b), 'ANCHE GLI STOP', (CX, 520), Y.RED, 48, filled=True) or b, t, T(86), enter='stamp', idle='breathe', seed=17, dur=0.3)
    if t > T(91):
        img = SP(img, lambda b: (Y.number_badge(ImageDraw.Draw(b), 2, (190, 680), 1.0, Y.GOLD), ImageDraw.Draw(b).text((260, 680), 'RISCHIO vs OBIETTIVO', font=Y.F(Y.BIG, 70), fill=Y.WHITE, anchor='lm'))[0] or b, t, T(91), enter='left', idle='float', seed=18)
        d = ImageDraw.Draw(img); x0 = 330
        if t > T(93):
            w = 560 * E((t - T(93)) / 0.5); d.text((x0 - 20, 810), 'RISCHIA', font=Y.F(Y.COND, 46), fill=Y.RED, anchor='rm'); d.rounded_rectangle((x0, 780, x0 + w, 840), radius=20, fill=Y.RED)
        if t > T(99):
            w = 60 * E((t - T(99)) / 0.4); d.text((x0 - 20, 900), 'PUNTA A', font=Y.F(Y.COND, 46), fill=Y.GREEN, anchor='rm'); d.rounded_rectangle((x0, 870, x0 + max(24, w), 930), radius=20, fill=Y.GREEN)
        if t > T(103): img = SP(img, lambda b: (big(b, 'TANTO RISCHIO', (CX, 1040), 70, Y.RED), big(b, 'POCO GUADAGNO', (CX, 1120), 70, Y.GREEN))[0] or b, t, T(103), enter='rise', idle='float', seed=19)
        if t > T(108): img = SP(img, lambda b: Y.stamp(b, '1 STOP CANCELLA TUTTO', (CX, 1300), 78, Y.RED, -4), t, T(108), enter='stamp', idle='wobble', seed=20, dur=0.3, amp=0.4)
    img = Y.camera(img, t, CUTS[6], punches=[T(81), T(86), T(91), T(101), T(104), T(110)], shakes=[T(113)], push=0.03)
    return Y.color_flash(img, t, [T(113)], Y.RED, 0.1, 0.2), True
ev(T(78), 'swipe', 0.6); ev(T(82), 'click', 0.4); ev(T(86), 'stamp', 0.6); ev(T(91), 'swipe', 0.6); ev(T(93), 'swoosh_up', 0.4); ev(T(99), 'pop_hi', 0.4); ev(T(103), 'pop', 0.5); ev(T(108), 'stamp', 0.9); ev(T(113), 'boom', 0.4)

# 8 FIRMA
def s8(t):
    img = Y.poster_bg(t)
    img = SP(img, lambda b: title(b, [('io ti mostro', 'serif', 90, INK), ('TUTTO', 'big', 170, Y.GOLDK)], 560), t, T(115), enter='drop', idle='float', seed=21)
    if t > T(119): img = SP(img, lambda b: big(b, 'ANCHE GLI STOP', (CX, 760), 90, Y.RED), t, T(119), enter='stamp', idle='wobble', seed=22, dur=0.3, amp=0.4)
    if t > T(122): img = SP(img, lambda b: Y.pill(ImageDraw.Draw(b), 'ESEMPIO DIDATTICO', (CX, 960), Y.GOLDK, 50) or b, t, T(123), enter='pop', idle='breathe', seed=23)
    if t > T(126): img = SP(img, lambda b: big(b, 'NON UNA GARANZIA', (CX, 1080), 70, INK), t, T(126), enter='rise', idle='float', seed=24)
    img = Y.camera(img, t, CUTS[7], punches=[T(118), T(121), T(128)], push=0.03)
    return img, False
ev(T(115), 'click', 0.6); ev(T(118), 'pop', 0.6); ev(T(119), 'stamp', 0.7); ev(T(123), 'pop_hi', 0.4); ev(T(126), 'pop', 0.4)

# 9 CTA
CTA_T = [T(135), T(136), T(140), T(143)]
def s9(t):
    img = Y.night_bg(t); img = Y.dust(img, t, 50, 17, Y.GOLD, 55)
    img = SP(img, lambda b: title(b, [('se ti è stata', 'serif', 80, Y.WHITE), ('UTILE', 'big', 110, Y.GOLD)], 230), t, T(129), enter='drop', idle='float', seed=46)
    if t > T(134): img = SP(img, lambda b: Y.pill(ImageDraw.Draw(b), 'SALVALA', (CX, 345), Y.GOLD, 46, filled=True) or b, t, T(134), enter='stamp', idle='breathe', seed=47, dur=0.3)
    img = Y.cta_four(img, t, CTA_T, 'CHECKLIST', y0=560)
    return Y.camera(img, t, CUTS[8], punches=[T(134)] + CTA_T, push=0.03), True
ev(T(129), 'pop'); ev(T(133), 'pop_hi', 0.5); ev(T(134), 'stamp', 0.6); ev(CTA_T[0], 'pop'); ev(CTA_T[1], 'pop_hi'); ev(CTA_T[1] + 0.05, 'bubble', 0.6); ev(CTA_T[2], 'bubble'); ev(CTA_T[3], 'swoosh_up'); ev(CTA_T[3] + 0.1, 'coin')

# 9 INVITO IN PRIVATO
def bubble_icon(d, cx, cy, s, col):
    d.rounded_rectangle((cx - s, cy - s * 0.7, cx + s, cy + s * 0.55), radius=int(s * 0.35), outline=col, width=10)
    d.polygon([(cx - s * 0.45, cy + s * 0.5), (cx - s * 0.75, cy + s * 0.95), (cx - s * 0.1, cy + s * 0.5)], fill=col)
    for k in (-1, 0, 1): d.ellipse((cx + k * s * 0.45 - 12, cy - 12 - s * 0.08, cx + k * s * 0.45 + 12, cy + 12 - s * 0.08), fill=col)
def link_icon(d, cx, cy, s, col):
    for dx in (-0.35, 0.35): d.rounded_rectangle((cx + dx * s - s * 0.45, cy - s * 0.22, cx + dx * s + s * 0.45, cy + s * 0.22), radius=int(s * 0.22), outline=col, width=10)
def s10(t):
    img = Y.night_bg(t); img = Y.light_beams(img, t); img = Y.dust(img, t, 40, 23, Y.GOLD, 45)
    img = SP(img, lambda b: title(b, [('se vuoi più', 'serif', 76, Y.WHITE), ('INFORMAZIONI', 'big', 104, Y.GOLD)], 330), t, T(148), enter='drop', idle='float', seed=34)
    if t > T(152):
        img = SP(img, lambda b: bubble_icon(ImageDraw.Draw(b), CX, 620, 130, Y.WHITE) or b, t, T(152), enter='pop', idle='float', seed=35)
        img = SP(img, lambda b: big(b, 'SCRIVIMI IN PRIVATO', (CX, 860), 76, Y.WHITE), t, T(152) + 0.1, enter='stamp', idle='breathe', seed=36, dur=0.3)
    if not TIKTOK and t > T(155):
        img = SP(img, lambda b: title(b, [('o', 'serif', 70, Y.WHITE)], 1010), t, T(155), enter='pop', idle='float', seed=37)
        img = SP(img, lambda b: link_icon(ImageDraw.Draw(b), CX, 1160, 120, Y.GOLD) or b, t, T(158), enter='pop', idle='float', seed=38)
        img = SP(img, lambda b: big(b, 'CLICCA IL LINK IN BIO', (CX, 1330), 76, Y.GOLD), t, T(156), enter='stamp', idle='breathe', seed=39, dur=0.3)
    img = Y.camera(img, t, CUTS[9], punches=[T(151), T(152), T(158)], push=0.03)
    return Y.color_flash(img, t, [T(152)], Y.GOLD, 0.1, 0.2), True
ev(T(148), 'pop'); ev(T(151), 'pop_hi', 0.5); ev(T(152), 'bubble'); ev(T(152) + 0.1, 'stamp', 0.6)
if not TIKTOK: ev(T(155), 'pop', 0.5); ev(T(158), 'click', 0.7); ev(T(156), 'stamp', 0.6)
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
NAME = 'yardfx_fuffa4_screenshot_28dic'
if __name__ == '__main__':
    m = sys.argv[1]; tag = 'tt' if TIKTOK else 'ig'
    if m == 'preview':
        Y.contact_sheet(frame, [float(x) for x in sys.argv[2:]], os.path.join(D, 'preview.png'), w=int(os.environ.get('PW','180')))
    elif m == 'main':
        enc(os.path.join(D, 'main.mp4'), 0, int(CUTS[9] * Y.FPS))
    elif m == 'tail':
        enc(os.path.join(D, f'tail_{tag}.mp4'), int(CUTS[9] * Y.FPS), int(DUR * Y.FPS))
    elif m == 'mix':
        S.music_pizzicato(os.path.join(D, f'base_{tag}.wav'), DUR, seed=28)
        v = os.path.join(D, 'voce.mp3')
        if TIKTOK:
            v = os.path.join(D, 'voce_tt.wav'); Y.cut_voice(os.path.join(D, 'voce.mp3'), WORDS, LAST_TT, v)
        a = S.mix(os.path.join(D, f'audio_{tag}.m4a'), DUR, voce=v, musica=os.path.join(D, f'base_{tag}.wav'), eventi=EV, music_db=-20)
        lst = os.path.join(D, f'list_{tag}.txt'); open(lst, 'w').write(f"file 'main.mp4'\nfile 'tail_{tag}.mp4'\n")
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-i', a, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'copy', '-shortest', '-movflags', '+faststart',
                        os.path.join(D, f'{NAME}_{"tiktok" if TIKTOK else "instagram"}.mp4')], check=True)
        print('ok', DUR, len(EV))
