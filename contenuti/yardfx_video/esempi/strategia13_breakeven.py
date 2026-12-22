"""Strategia base #13 dom 27/12/2026: break-even e chiusure parziali. Struttura in 8 pezzi + invito in privato. ~60 s, velocità voce «giusta» (TEMPO 1.04), trade = «treid» (regola nei primi 10 s).
Esempio didattico: entrata 3.600, 1R = 10 dollari. ACQUISTO: stop 3.590, a +1R (3.610) chiudo metà e stop all'entrata, resto al TP 2R (3.620).
VENDITA: stop 3.610, a +1R (3.590) chiudo metà e stop all'entrata (sopra il prezzo), resto al TP 3.580.
Trappola: stop a pareggio a +0,4R, il ritracciamento lo prende e poi il prezzo va al target. Come evitarla: solo dopo +1R e oltre un livello.
VARIATO: base nuova S.music_swing (jazz), volume musica -20 dB; barra del trade dal vivo (Y.trade_hud) nel gancio, righello dell'R su carta crema,
stop che si sposta animato sul grafico, barra METÀ CHIUSA / METÀ A PAREGGIO sul poster, transizioni tear, wipe, whip_v, zoom, blur, whip, tear, wipe, zoom, blur.
1 HOOK   TERMINALE  T0   barra TRADE IN CORSO che sale a +1R · CHIUDO METÀ · STOP A PAREGGIO
2 INTRO  BLUEPRINT  T20  come lo faccio · ACQUISTO / VENDITA · LA TRAPPOLA
3 CORPO  CREMA      T38  righello: ENTRATA - STOP LOSS = 1R = quanto rischio
4 CORPO  TERMINALE  T49  ACQUISTO: sale di 1R · CHIUDO 50% · SL sale all'entrata · resto al TP
5 CORPO  TERMINALE  T71  VENDITA: scende di 1R · CHIUDO 50% · SL scende all'entrata, sopra il prezzo
6 CORPO  POSTER     T93  torna indietro: ESCO A PAREGGIO · barra METÀ CHIUSA / METÀ A PAREGGIO
7 LOOP   NERO-ROSSO T106 ma c'è una TRAPPOLA
8 CORPO  TERMINALE  T110 stop a pareggio TROPPO PRESTO · ritracciamento · STOP PRESO · poi va al target SENZA DI TE
9 CORPO  QUADERNO   T133 COME EVITARLA: spunte SOLO DOPO +1R · OLTRE UN LIVELLO · timbro EVITALA
10 CTA   NOTTE      T151 SALVALA + 4 paletti, commenta CHECKLIST
11 INVITO NOTTE     T170"""
import sys, os, math, json, subprocess
sys.path.insert(0, '/home/user/bot-telegram/contenuti/yardfx_video'); import yardfx as Y; import suoni as S
from PIL import Image, ImageDraw, ImageFilter
D = os.path.dirname(os.path.abspath(__file__))
WORDS = json.load(open(os.path.join(D, 'words.json')))   # «un erre» unito in «1R» (stessi tempi)
TIKTOK = os.environ.get('TIKTOK') == '1'
G = Y.make_groups(WORDS)
T = lambda i: WORDS[i][1]
LAST_TT = 176
TT_CUT = (WORDS[LAST_TT][2] + WORDS[LAST_TT + 1][1]) / 2
VEND = (TT_CUT - 0.25) if TIKTOK else WORDS[-1][2]
KEYS = {1, 4, 10, 12, 19, 26, 29, 32, 38, 41, 45, 48, 50, 53, 55, 57, 64, 70, 72, 79, 81, 83, 90, 98, 101, 105, 109, 115, 116, 122, 124, 129, 132, 134, 141, 148, 150}
CUTS = [0, T(20), T(38), T(49), T(71), T(93), T(106), T(110), T(133), T(151), T(170), VEND + 0.3]
OUT_LEN = 3.8 if TIKTOK else 2.6; DUR = CUTS[-1] + OUT_LEN
TRANS = ['tear', 'wipe', 'whip_v', 'zoom', 'blur', 'whip', 'tear', 'wipe', 'zoom', 'blur']
TD = 0.4
EV = []
def ev(t, n, g=1.0): EV.append((round(t, 3), n, g))
SP = Y.sprite; CX = Y.SAFE_CX; INK = Y.INK; E = Y.ease
def big(b, s, xy, size, col, font=Y.BIG): ImageDraw.Draw(b).text(xy, s, font=Y.F(font, size), fill=col, anchor='mm')
def title(b, parts, y, cx=CX): Y.mixed_title(ImageDraw.Draw(b), parts, y, cx=cx)
def ohlc(closes, seed=3):
    out = []; prev = closes[0] - 3
    for i, c in enumerate(closes):
        o = prev; h = max(o, c) + 1.5 + (i % 3) * 0.8; l = min(o, c) - 1.5 - ((i + 1) % 3) * 0.8
        out.append({'o': o, 'h': h, 'l': l, 'c': c, 'g': c >= o}); prev = c
    return out
def hline(d, box, y, lab, col, a=1.0, right=True):
    for xx in range(box[0], int(box[0] + (box[2] - box[0]) * a), 26): d.line([(xx, y), (xx + 14, y)], fill=col, width=4)
    if a >= 0.99:
        f = Y.F(Y.COND, 36); tw = d.textlength(lab, font=f)
        d.rounded_rectangle((box[2] - tw - 28, y - 24, box[2], y + 24), radius=10, fill=col); d.text((box[2] - 14, y), lab, font=f, fill=Y.DARK, anchor='rm')

# 1 HOOK terminale + barra del trade
def s1(t):
    img = Y.term_bg(); img = Y.dust(img, t, 20, 3, Y.ICE, 25)
    r = 1.0 * E((t - 0.2) / max(0.5, T(10) - 0.2))
    img = Y.trade_hud(img, 'BUY', r, t, -0.4, y=300, r_stop=-1.0, r_tp=2.0)
    img = SP(img, lambda b: title(b, [('il trade va', 'serif', 76, Y.WHITE), ('A FAVORE', 'big', 120, Y.GREEN)], 560), t, -0.3, enter='drop', idle='float', seed=1)
    if t > T(5): img = SP(img, lambda b: big(b, 'E ADESSO?', (CX, 720), 110, Y.WHITE), t, T(5), enter='pop', idle='wobble', seed=2, amp=0.5)
    if t > T(10): img = Y.glow_text(img, '+1R', (CX, 930), 200, Y.GOLD)
    if t > T(11): img = SP(img, lambda b: Y.pill(ImageDraw.Draw(b), 'CHIUDO METÀ', (CX, 1120), Y.GREEN, 60, filled=True) or b, t, T(11), enter='pop', idle='breathe', seed=3)
    if t > T(14): img = SP(img, lambda b: Y.stamp(b, 'STOP LOSS A PAREGGIO', (CX, 1290), 80, Y.GOLD, -4), t, T(14), enter='stamp', idle='wobble', seed=4, dur=0.3, amp=0.4)
    img = Y.camera(img, t, 0, punches=[0.3, T(5), T(10), T(12), T(19)], shakes=[T(10), T(19)])
    img = Y.color_flash(img, t, [T(10)], Y.GOLD, 0.12, 0.22)
    return Y.color_flash(img, t, [T(19)], Y.GOLD, 0.1, 0.2), True
ev(0, 'boom', 0.5); ev(0.05, 'whoosh', 0.5); [ev(0.4 + k * 0.4, 'tick', 0.25) for k in range(6)]; ev(T(5), 'pop', 0.6); ev(T(10), 'coin', 0.7); ev(T(10) + 0.05, 'boom', 0.35)
ev(T(11), 'pop_hi', 0.6); ev(T(14), 'swipe', 0.4); ev(T(19), 'stamp', 0.8)

# 2 BLUEPRINT
def s2(t):
    img = Y.blueprint_bg(t)
    img = SP(img, lambda b: title(b, [('ti spiego', 'serif', 64, Y.WHITE), ('COME LO FACCIO', 'big', 92, Y.GOLD)], 420), t, T(20), enter='drop', idle='float', seed=5)
    if t > T(26): img = SP(img, lambda b: Y.pill(ImageDraw.Draw(b), 'IN ACQUISTO', (CX, 650), Y.GREEN, 64, filled=True) or b, t, T(26), enter='left', idle='float', seed=6)
    if t > T(29): img = SP(img, lambda b: Y.pill(ImageDraw.Draw(b), 'IN VENDITA', (CX, 790), Y.RED, 64, filled=True) or b, t, T(29), enter='right', idle='float', seed=7)
    if t > T(30): img = SP(img, lambda b: title(b, [('e la', 'serif', 70, Y.WHITE), ('TRAPPOLA', 'big', 120, Y.RED)], 1010), t, T(30), enter='rise', idle='float', seed=8)
    if t > T(35): img = SP(img, lambda b: big(b, 'IN CUI CADONO QUASI TUTTI', (CX, 1170), 64, Y.WHITE, Y.COND), t, T(35), enter='pop', idle='float', seed=9)
    img = Y.camera(img, t, CUTS[1], punches=[T(22), T(26), T(29), T(32)], shakes=[T(32)])
    return Y.color_flash(img, t, [T(32)], Y.RED, 0.1, 0.2), True
ev(T(20), 'click', 0.6); ev(T(22), 'pop', 0.5); ev(T(26), 'swipe', 0.6); ev(T(29), 'swipe', 0.6); ev(T(30), 'swoosh_up', 0.4); ev(T(32), 'alert', 0.5); ev(T(35), 'pop', 0.4)

# 3 CREMA: il righello dell'R
def s3(t):
    img = Y.cream_bg(); d = ImageDraw.Draw(img)
    img = SP(img, lambda b: Y.glow_text(b, '1R', (CX, 330), 190, Y.GOLDK, halo=(240, 220, 170)), t, T(38), enter='stamp', idle='breathe', seed=10, dur=0.3)
    if t > T(39): img = SP(img, lambda b: title(b, [('è quanto', 'serif', 70, INK), ('RISCHIO', 'big', 110, Y.RED)], 520), t, T(39), enter='rise', idle='float', seed=11)
    d = ImageDraw.Draw(img); yE, yS = 760, 1180
    if t > T(43):
        a = E((t - T(43)) / 0.5)
        Y.stroke(d, [(220, yE), (220 + 600 * a, yE)], 1, Y.GOLDK, 8, seed=1)
        if t > T(45): d.text((240, yE - 40), 'ENTRATA', font=Y.F(Y.BIG, 56), fill=Y.GOLDK, anchor='lm')
    if t > T(47):
        a = E((t - T(47)) / 0.5)
        Y.stroke(d, [(220, yS), (220 + 600 * a, yS)], 1, Y.RED, 8, seed=2)
        d.text((240, yS + 45), 'STOP LOSS', font=Y.F(Y.BIG, 56), fill=Y.RED, anchor='lm')
    if t > T(43):
        a = E((t - T(43)) / 0.8); x = 760
        Y.arrow(d, x, yE + 15, x, yE + 15 + (yS - yE - 30) * a, a, INK, 6, 3)
        if a >= 1:
            Y.arrow(d, x, yS - 15, x, yE + 15, 1, INK, 6, 4)
            d.rounded_rectangle((x - 210, (yE + yS) / 2 - 50, x - 30, (yE + yS) / 2 + 50), radius=18, fill=Y.GOLD)
            d.text((x - 120, (yE + yS) / 2), '= 1R', font=Y.F(Y.BIG, 70), fill=INK, anchor='mm')
            Y.hand(d, 'la distanza', (360, (yE + yS) / 2), 58, INK, E((t - T(43) - 0.8) / 0.6))
    img = Y.camera(img, t, CUTS[2], punches=[T(38), T(41), T(45), T(48)], shakes=[T(41)], push=0.03)
    return img, False
ev(T(38), 'stamp', 0.7); ev(T(39), 'swoosh_up', 0.4); ev(T(41), 'alert', 0.4); ev(T(43), 'whoosh', 0.5); ev(T(45), 'pop', 0.5); ev(T(47), 'whoosh', 0.5); ev(T(48), 'pop', 0.5); ev(T(43) + 0.8, 'ding', 0.5)

# grafico del trade (acquisto o vendita)
BUYC = [3597, 3600, 3603, 3601, 3606, 3611, 3608, 3613, 3617, 3621]
def trade_scene(t, sell, base, tk):
    # tk: tempi (inizio, raggiunge 1R, chiudo, sposto SL, resto TP)
    img = Y.term_bg(); img = Y.dust(img, t, 20, 17, Y.ICE, 25)
    sgn = -1 if sell else 1; col = Y.RED if sell else Y.GREEN
    m = lambda p: 3600 + sgn * (p - 3600)
    img = SP(img, lambda b: (Y.pill(ImageDraw.Draw(b), 'VENDITA' if sell else 'ACQUISTO', (300, 280), col, 58, filled=True), ImageDraw.Draw(b).text((520, 280), '· XAUUSD H1', font=Y.F(Y.COND, 46), fill=Y.MUTE, anchor='lm'))[0] or b, t, base, enter='left', idle='float', seed=12 + int(sell))
    bx = (170, 470, 880, 1150); d = ImageDraw.Draw(img); d.rounded_rectangle((bx[0] - 20, bx[1] - 40, bx[2] + 20, bx[3] + 40), radius=22, fill=(20, 19, 24), outline=(50, 46, 40), width=2)
    closes = [m(c) for c in BUYC]; n = len(closes); step = (bx[2] - bx[0] - 200) / n
    k = 2 if t < tk[0] + 0.3 else (6 if t < tk[4] else n)
    if tk[0] + 0.3 <= t < tk[1]: k = 2 + int(4 * E((t - tk[0] - 0.3) / max(0.3, tk[1] - tk[0] - 0.3)))
    if t >= tk[4]: k = 6 + int(4 * E((t - tk[4]) / 1.0))
    lo, hi = 3578, 3628
    py = Y.candles_chart(img, ohlc(closes[:max(1, k)]), (bx[0], bx[1], bx[0] + step * max(1, k), bx[3]), lo, hi, 1.0, panel=False)
    d = ImageDraw.Draw(img)
    if t < tk[3] + 0.8: hline(d, bx, py(3600), 'ENTRATA', Y.GOLD)
    slp = m(3590)
    if t > tk[3]: slp = m(3590) + (3600 - m(3590)) * E((t - tk[3]) / 0.8)
    hline(d, bx, py(slp), 'STOP LOSS' if t < tk[3] + 0.8 else 'SL = ENTRATA', Y.RED if t < tk[3] + 0.8 else Y.GOLD)
    if t > tk[3] + 0.8: hline(d, bx, py(3600) + (40 if sell else -40), '', Y.GOLD, 0)
    hline(d, bx, py(m(3610)), '+1R', Y.ICE)
    hline(d, bx, py(m(3620)), 'TP 2R', col)
    if t > tk[1]: Y.circle(d, bx[0] + 12 + 5 * step, py(m(3611)), 50, 40, E((t - tk[1]) / 0.4), Y.ICE, 5, 7)
    if t > tk[2]: img = SP(img, lambda b: Y.stamp(b, 'CHIUDO 50%', (380, py(3625)), 70, Y.GOLD, -5), t, tk[2], enter='stamp', idle='wobble', seed=14 + int(sell), dur=0.3, amp=0.4)
    if t > tk[3]: Y.arrow(ImageDraw.Draw(img), 230, py(m(3590)), 230, py(m(3590)) + (py(3600) - py(m(3590))) * E((t - tk[3]) / 0.8), 1, Y.GOLD, 7, 9)
    hud_r = 0 if t < tk[0] + 0.3 else min(2.0, (closes[max(0, k - 1)] - 3600) * sgn / 10)
    img = Y.trade_hud(img, 'SELL' if sell else 'BUY', hud_r, t, base + 0.2, y=1300, r_stop=-1.0, r_tp=2.0, closed=t > tk[4] + 1.0)
    ImageDraw.Draw(img).text((CX, 1430), 'esempio didattico', font=Y.F(Y.SANS, 28), fill=(150, 150, 150), anchor='mm')
    return img, py
def s4(t):
    tk = [T(51), T(55), T(56), T(60), T(65)]
    img, py = trade_scene(t, False, T(49), tk)
    img = Y.camera(img, t, CUTS[3], punches=[T(55), T(56), T(62), T(69)], shakes=[T(56)], push=0.03)
    return Y.color_flash(img, t, [T(69)], Y.GREEN, 0.1, 0.2), True
ev(T(49), 'swipe', 0.6); [ev(T(51) + k * 0.25, 'tick', 0.25) for k in range(5)]; ev(T(55), 'ding', 0.6); ev(T(56), 'stamp', 0.8); ev(T(56) + 0.05, 'coin', 0.5)
ev(T(60), 'swoosh_up', 0.6); ev(T(64), 'pop_hi', 0.5); ev(T(65), 'whoosh', 0.5); ev(T(69), 'coin', 0.6)
def s5(t):
    tk = [T(77), T(81), T(82), T(85), T(90)]
    img, py = trade_scene(t, True, T(71), tk)
    if t > T(90): img = SP(img, lambda b: big(b, 'SOPRA IL PREZZO', (620, py(3606) - 70), 52, Y.GOLD, Y.COND), t, T(90), enter='pop', idle='float', seed=16)
    img = Y.camera(img, t, CUTS[4], punches=[T(74), T(81), T(82), T(87), T(90)], shakes=[T(82)], push=0.03)
    return img, True
ev(T(71), 'swipe', 0.6); ev(T(74), 'pop', 0.4); [ev(T(77) + k * 0.25, 'tick', 0.25) for k in range(5)]; ev(T(81), 'ding', 0.6); ev(T(82), 'stamp', 0.8); ev(T(82) + 0.05, 'coin', 0.5)
ev(T(85), 'swoosh_up', 0.6); ev(T(90), 'pop_hi', 0.5)

# 6 POSTER: esco a pareggio, metà già chiusa
def s6(t):
    img = Y.poster_bg(t)
    img = SP(img, lambda b: title(b, [('se il prezzo', 'serif', 62, INK), ('TORNA INDIETRO', 'big', 92, INK)], 420), t, T(93), enter='drop', idle='float', seed=17)
    if t > T(99): img = SP(img, lambda b: title(b, [('esco a', 'serif', 74, INK), ('PAREGGIO', 'big', 130, Y.GOLDK)], 640), t, T(99), enter='stamp', idle='breathe', seed=18, dur=0.3)
    if t > T(102):
        def bar(b):
            d = ImageDraw.Draw(b); a = E((t - T(102)) / 0.6); x0, x1, y = 160, 920, 900
            d.rounded_rectangle((x0, y - 70, x1, y + 70), radius=22, fill=(235, 230, 220), outline=INK, width=4)
            xm = x0 + (x1 - x0) / 2 * a; d.rounded_rectangle((x0, y - 70, xm, y + 70), radius=22, fill=Y.GREEN_K)
            if a > 0.9:
                d.text(((x0 + xm) / 2, y), 'METÀ CHIUSA', font=Y.F(Y.BIG, 50), fill=Y.WHITE, anchor='mm')
                d.text((xm + (x1 - xm) / 2, y), 'METÀ A 0', font=Y.F(Y.BIG, 50), fill=INK, anchor='mm')
        img = SP(img, bar, t, T(102), enter='rise', idle='float', seed=19)
    if t > T(104): Y.hand(ImageDraw.Draw(img), 'già chiusa prima', (CX, 1060), 64, Y.GREEN_K, E((t - T(104)) / 0.7))
    img = Y.camera(img, t, CUTS[5], punches=[T(97), T(101), T(103), T(105)], shakes=[T(101)])
    return img, False
ev(T(93), 'click', 0.6); ev(T(97), 'whoosh', 0.5); ev(T(99), 'stamp', 0.7); ev(T(102), 'swoosh_up', 0.5); ev(T(103), 'pop', 0.5); ev(T(104), 'click', 0.4); ev(T(105), 'ding', 0.5)

# 7 LOOP nero-rosso
def s7(t):
    img = Y.red_silhouette_bg(t)
    img = SP(img, lambda b: title(b, [("ma c'è una", 'serif', 84, Y.WHITE)], 700), t, T(106), enter='drop', idle='float', seed=20)
    if t > T(108): img = Y.letter_rise(img, 'TRAPPOLA', (CX, 880), 160, Y.RED, t, T(108))
    img = Y.camera(img, t, CUTS[6], punches=[T(109)], shakes=[T(109)])
    return Y.color_flash(img, t, [T(109)], Y.RED, 0.15, 0.28), True
ev(T(106), 'riser', 0.3); ev(T(108), 'boom', 0.45); ev(T(109), 'glitch', 0.4)

# 8 TERMINALE: la trappola
TRAPC = [3597, 3600, 3604, 3602, 3598, 3606, 3611, 3616, 3621]
def s8(t):
    img = Y.term_bg(); img = Y.dust(img, t, 20, 19, Y.RED, 20)
    img = SP(img, lambda b: title(b, [('stop a pareggio', 'serif', 54, Y.WHITE), ('TROPPO PRESTO', 'big', 84, Y.RED)], 280), t, T(110), enter='drop', idle='float', seed=21)
    bx = (170, 470, 880, 1150); d = ImageDraw.Draw(img); d.rounded_rectangle((bx[0] - 20, bx[1] - 40, bx[2] + 20, bx[3] + 40), radius=22, fill=(20, 19, 24), outline=(50, 46, 40), width=2)
    n = len(TRAPC); step = (bx[2] - bx[0] - 200) / n
    k = 3 if t < T(117) else (5 if t < T(126) else 5 + int(4 * E((t - T(126)) / 1.2)))
    lo, hi = 3578, 3628
    py = Y.candles_chart(img, ohlc(TRAPC[:k]), (bx[0], bx[1], bx[0] + step * k, bx[3]), lo, hi, 1.0, panel=False)
    d = ImageDraw.Draw(img)
    hline(d, bx, py(3600), 'SL = ENTRATA' if t > T(114) else 'ENTRATA', Y.GOLD)
    if t < T(114): hline(d, bx, py(3590), 'STOP LOSS', Y.RED)
    hline(d, bx, py(3620), 'TARGET', Y.GREEN)
    if t > T(114): img = SP(img, lambda b: Y.pill(ImageDraw.Draw(b), 'SOLO +0,4R', (400, py(3612)), Y.ICE, 40) or b, t, T(114), enter='pop', idle='float', seed=22)
    if t > T(122): Y.tag_pointer(ImageDraw.Draw(img), 'PICCOLO RITRACCIAMENTO', (bx[0] + 12 + 4 * step, py(3596)), (400, py(3581)), E((t - T(122)) / 0.4), Y.ICE)
    if t > T(124): img = SP(img, lambda b: Y.stamp(b, 'STOP PRESO', (720, py(3590)), 60, Y.RED, -6), t, T(124), enter='stamp', idle='wobble', seed=23, dur=0.3, amp=0.4)
    if t > T(129): img = SP(img, lambda b: big(b, 'SENZA DI TE', (CX, 1290), 110, Y.RED), t, T(129), enter='stamp', idle='wobble', seed=24, dur=0.3, amp=0.4)
    ImageDraw.Draw(img).text((CX, 1420), 'esempio didattico', font=Y.F(Y.SANS, 28), fill=(150, 150, 150), anchor='mm')
    img = Y.camera(img, t, CUTS[7], punches=[T(115), T(122), T(124), T(129), T(132)], shakes=[T(124), T(130)], push=0.03)
    img = Y.color_flash(img, t, [T(124)], Y.RED, 0.12, 0.22)
    return img, True
ev(T(110), 'swipe', 0.6); ev(T(114), 'pop', 0.5); ev(T(115), 'alert', 0.5); ev(T(117), 'tick', 0.3); ev(T(122), 'whoosh', 0.4); ev(T(124), 'stamp', 0.8); ev(T(126), 'riser', 0.3)
[ev(T(126) + k * 0.3, 'tick', 0.25) for k in range(4)]; ev(T(129), 'boom', 0.4); ev(T(129) + 0.05, 'stamp', 0.6)

# 9 QUADERNO: come evitarla
def s9(t):
    img = Y.grid_paper()
    img = SP(img, lambda b: title(b, [('come', 'serif', 76, INK), ('EVITARLA', 'big', 130, Y.GREEN_K)], 330), t, T(133), enter='drop', idle='float', seed=25)
    d = ImageDraw.Draw(img)
    for k, (t0, head, sub, tick) in enumerate([(T(135), 'SPOSTO LO STOP', 'solo dopo +1R', T(141)), (T(143), 'E SOLO QUANDO', 'il prezzo ha superato un livello', T(150))]):
        if t < t0: continue
        y = 600 + k * 300
        img = SP(img, lambda b, k=k, head=head, sub=sub, y=y: (Y.number_badge(ImageDraw.Draw(b), k + 1, (210, y), 1.0, Y.GOLDK),
                 ImageDraw.Draw(b).text((290, y - 30), head, font=Y.F(Y.BIG, 72), fill=INK, anchor='lm'),
                 ImageDraw.Draw(b).text((292, y + 50), sub, font=Y.F(Y.SANS, 40), fill=(110, 104, 92), anchor='lm'))[0] or b, t, t0, enter='left', idle='float', seed=26 + k)
        if t > tick:
            a = E((t - tick) / 0.4); d = ImageDraw.Draw(img)
            Y.stroke(d, [(820, y - 20), (845, y + 10), (845 + 45 * a, y + 10 - 70 * a)], 1, Y.GREEN_K, 9, seed=k + 5)
    if t > T(150): img = SP(img, lambda b: Y.stamp(b, 'EVITALA COSÌ', (CX, 1250), 96, Y.GREEN_K, -5), t, T(150) + 0.3, enter='stamp', idle='wobble', seed=28, dur=0.3, amp=0.4)
    img = Y.camera(img, t, CUTS[8], punches=[T(134), T(141), T(148), T(150)], shakes=[T(150) + 0.3], push=0.03)
    return Y.color_flash(img, t, [T(150) + 0.3], Y.GREEN, 0.12, 0.22), False
ev(T(133), 'click', 0.6); ev(T(134), 'pop', 0.5); ev(T(135), 'swipe', 0.6); ev(T(141), 'ding', 0.5); ev(T(143), 'swipe', 0.6); ev(T(148), 'pop_hi', 0.4); ev(T(150), 'ding', 0.5); ev(T(150) + 0.3, 'stamp', 0.8)

# 10 CTA NOTTE (+ SALVALA)
CTA_T = [T(157), T(158), T(162), T(165)]
def s10(t):
    img = Y.night_bg(t); img = Y.dust(img, t, 50, 17, Y.GOLD, 55)
    img = SP(img, lambda b: title(b, [('se ti è stata', 'serif', 80, Y.WHITE), ('UTILE', 'big', 110, Y.GOLD)], 230), t, T(151), enter='drop', idle='float', seed=46)
    if t > T(156): img = SP(img, lambda b: Y.pill(ImageDraw.Draw(b), 'SALVALA', (CX, 345), Y.GOLD, 46, filled=True) or b, t, T(156), enter='stamp', idle='breathe', seed=47, dur=0.3)
    img = Y.cta_four(img, t, CTA_T, 'CHECKLIST', y0=560)
    return Y.camera(img, t, CUTS[9], punches=[T(156)] + CTA_T, push=0.03), True
ev(T(151), 'pop'); ev(T(155), 'pop_hi', 0.5); ev(T(156), 'stamp', 0.6); ev(CTA_T[0], 'pop'); ev(CTA_T[1], 'pop_hi'); ev(CTA_T[1] + 0.05, 'bubble', 0.6); ev(CTA_T[2], 'bubble'); ev(CTA_T[3], 'swoosh_up'); ev(CTA_T[3] + 0.1, 'coin')

# 9 INVITO IN PRIVATO
def bubble_icon(d, cx, cy, s, col):
    d.rounded_rectangle((cx - s, cy - s * 0.7, cx + s, cy + s * 0.55), radius=int(s * 0.35), outline=col, width=10)
    d.polygon([(cx - s * 0.45, cy + s * 0.5), (cx - s * 0.75, cy + s * 0.95), (cx - s * 0.1, cy + s * 0.5)], fill=col)
    for k in (-1, 0, 1): d.ellipse((cx + k * s * 0.45 - 12, cy - 12 - s * 0.08, cx + k * s * 0.45 + 12, cy + 12 - s * 0.08), fill=col)
def link_icon(d, cx, cy, s, col):
    for dx in (-0.35, 0.35): d.rounded_rectangle((cx + dx * s - s * 0.45, cy - s * 0.22, cx + dx * s + s * 0.45, cy + s * 0.22), radius=int(s * 0.22), outline=col, width=10)
def s11(t):
    img = Y.night_bg(t); img = Y.light_beams(img, t); img = Y.dust(img, t, 40, 23, Y.GOLD, 45)
    img = SP(img, lambda b: title(b, [('se vuoi più', 'serif', 76, Y.WHITE), ('INFORMAZIONI', 'big', 104, Y.GOLD)], 330), t, T(170), enter='drop', idle='float', seed=34)
    if t > T(174):
        img = SP(img, lambda b: bubble_icon(ImageDraw.Draw(b), CX, 620, 130, Y.WHITE) or b, t, T(174), enter='pop', idle='float', seed=35)
        img = SP(img, lambda b: big(b, 'SCRIVIMI IN PRIVATO', (CX, 860), 76, Y.WHITE), t, T(174) + 0.1, enter='stamp', idle='breathe', seed=36, dur=0.3)
    if not TIKTOK and t > T(177):
        img = SP(img, lambda b: title(b, [('o', 'serif', 70, Y.WHITE)], 1010), t, T(177), enter='pop', idle='float', seed=37)
        img = SP(img, lambda b: link_icon(ImageDraw.Draw(b), CX, 1160, 120, Y.GOLD) or b, t, T(180), enter='pop', idle='float', seed=38)
        img = SP(img, lambda b: big(b, 'CLICCA IL LINK IN BIO', (CX, 1330), 76, Y.GOLD), t, T(178), enter='stamp', idle='breathe', seed=39, dur=0.3)
    img = Y.camera(img, t, CUTS[10], punches=[T(173), T(174), T(180)], push=0.03)
    return Y.color_flash(img, t, [T(174)], Y.GOLD, 0.1, 0.2), True
ev(T(170), 'pop'); ev(T(173), 'pop_hi', 0.5); ev(T(174), 'bubble'); ev(T(174) + 0.1, 'stamp', 0.6)
if not TIKTOK: ev(T(177), 'pop', 0.5); ev(T(180), 'click', 0.7); ev(T(178), 'stamp', 0.6)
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

SC = [s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11]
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
    img = Y.captions_pop(img, t, WORDS, G, KEYS, dark, end=CUTS[9] - 0.05)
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
NAME = 'yardfx_strategia13_breakeven'
if __name__ == '__main__':
    m = sys.argv[1]; tag = 'tt' if TIKTOK else 'ig'
    if m == 'preview':
        Y.contact_sheet(frame, [float(x) for x in sys.argv[2:]], os.path.join(D, 'preview.png'), w=int(os.environ.get('PW','180')))
    elif m == 'main':
        enc(os.path.join(D, 'main.mp4'), 0, int(CUTS[10] * Y.FPS))
    elif m == 'tail':
        enc(os.path.join(D, f'tail_{tag}.mp4'), int(CUTS[10] * Y.FPS), int(DUR * Y.FPS))
    elif m == 'mix':
        S.music_swing(os.path.join(D, f'base_{tag}.wav'), DUR, seed=27)
        v = os.path.join(D, 'voce.mp3')
        if TIKTOK:
            v = os.path.join(D, 'voce_tt.wav'); Y.cut_voice(os.path.join(D, 'voce.mp3'), WORDS, LAST_TT, v)
        a = S.mix(os.path.join(D, f'audio_{tag}.m4a'), DUR, voce=v, musica=os.path.join(D, f'base_{tag}.wav'), eventi=EV, music_db=-20)
        lst = os.path.join(D, f'list_{tag}.txt'); open(lst, 'w').write(f"file 'main.mp4'\nfile 'tail_{tag}.mp4'\n")
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-i', a, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'copy', '-shortest', '-movflags', '+faststart',
                        os.path.join(D, f'{NAME}_{"tiktok" if TIKTOK else "instagram"}.mp4')], check=True)
        print('ok', DUR, len(EV))
