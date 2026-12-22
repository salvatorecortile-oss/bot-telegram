"""Rispondo ai vostri DM #3 (dom 20/12/2026): tre domande in un video (richiesta di Salvatore del 17/12). Struttura in 8 pezzi + invito in privato.
1) «Con quanto si inizia?» -> una cifra che puoi permetterti di perdere (esempio conto 500 dollari); 2) «Quanto rischio per operazione?» -> 1% = 5 dollari,
0,01 lotti = di solito 1 dollaro per dollaro di movimento -> stop al massimo 5 dollari; 3) «Meglio demo o soldi veri?» -> prima demo, poi conto piccolo:
10 stop di fila all'1% = circa -10%, ancora in gioco. Esempio didattico, nessuna promessa.
1 HOOK   NOTTE      T0   3 notifiche impilate · TRE DOMANDE · i NUMERI VERI
2 INTRO  POSTER     T13  se stai INIZIANDO · 3 COSE DA SAPERE (badge) · prima del PRIMO TRADE
3 CORPO  TERMINALE  T26  DOMANDA 1 notifica · cifra magica barrata · UNA CIFRA CHE PUOI PERMETTERTI DI PERDERE · scheda CONTO 500 $
4 LOOP   NERO-ROSSO T54  la cifra CONTA MENO della SECONDA RISPOSTA
5 CORPO  QUADERNO   T62  DOMANDA 2 · 1% = 5 $ · 0,01 LOTTI · 1 $ ogni 1 $ di movimento · entrata / stop loss disegnati · MAX 5 $
6 LOOP   RAGGI ORO  T104 la TERZA · QUASI TUTTI la SALTANO
7 CORPO  PROGETTO   T113 DOMANDA 3 · DEMO -> CONTO PICCOLO (frecce) · serbatoio 1% con 10 STOP DI FILA -> CIRCA -10% · ANCORA IN GIOCO
8 CTA    NOTTE      T159 SALVALO + 4 paletti, commenta DOMANDA
9 INVITO NOTTE      T187 scrivimi in privato (TikTok) / + link in bio (Instagram) · outro
Base: S.music_deep. Transizioni: whip, zoom, blur, tear, whip_v, wipe, zoom, whip."""
import sys, os, math, json, subprocess
sys.path.insert(0, '/home/user/bot-telegram/contenuti/yardfx_video'); import yardfx as Y; import suoni as S
from PIL import Image, ImageDraw, ImageFilter
D = os.path.dirname(os.path.abspath(__file__))
WORDS = json.load(open(os.path.join(D, 'words.json')))
TIKTOK = os.environ.get('TIKTOK') == '1'
G = Y.make_groups(WORDS)
T = lambda i: WORDS[i][1]
LAST_TT = 193
TT_CUT = (WORDS[LAST_TT][2] + WORDS[LAST_TT + 1][1]) / 2
VEND = (TT_CUT - 0.3 + 0.05) if TIKTOK else WORDS[-1][2]
KEYS = {1, 6, 12, 15, 18, 21, 25, 27, 31, 36, 44, 46, 52, 53, 57, 58, 60, 61, 63, 65, 67, 70, 72, 75, 82, 85, 87, 92, 96, 99, 101, 103, 106, 110, 112,
        114, 118, 122, 125, 129, 132, 136, 140, 144, 149, 151, 153, 155, 158}
CUTS = [0, T(13), T(26), T(54), T(62), T(104), T(113), T(159), T(187), VEND + 0.3]
OUT_LEN = 3.8 if TIKTOK else 2.6; DUR = CUTS[-1] + OUT_LEN
TRANS = ['whip', 'zoom', 'blur', 'tear', 'whip_v', 'wipe', 'zoom', 'whip']
TD = 0.4
EV = []
def ev(t, n, g=1.0): EV.append((round(t, 3), n, g))
SP = Y.sprite; CX = Y.SAFE_CX; INK = Y.INK
def big(b, s, xy, size, col, font=Y.BIG): ImageDraw.Draw(b).text(xy, s, font=Y.F(font, size), fill=col, anchor='mm')
def title(b, parts, y, cx=CX): Y.mixed_title(ImageDraw.Draw(b), parts, y, cx=cx)
def didattico(d, dark=True, y=1500): d.text((CX, y), 'esempio didattico', font=Y.F(Y.SANS, 30), fill=(150, 150, 150) if dark else (120, 112, 100), anchor='mm')
def step_head(img, n, s, t, t0, t1, col, ink, seed):
    d = ImageDraw.Draw(img); Y.number_badge(d, n, (250, 300), Y.ease((t - t0) / 0.4), col)
    if t > t1: img = SP(img, lambda b: ImageDraw.Draw(b).text((305, 300), s, font=Y.F(Y.BIG, 84), fill=ink, anchor='lm') or b, t, t1, enter='right', idle='float', seed=seed)
    return img

# notifica con la domanda (stessa forma in tutte e tre le risposte)
def msg_card(img, head, q, y, prog):
    a = Y.ease(prog)
    if a <= 0: return img
    yy = y - 200 * (1 - a); x0, x1 = 120, 900
    lay = Image.new('RGBA', (Y.W, Y.H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.rounded_rectangle((x0, yy, x1, yy + 160), radius=32, fill=(36, 37, 44, int(245 * a)), outline=(90, 92, 104, 255), width=3)
    d.rounded_rectangle((x0 + 24, yy + 30, x0 + 124, yy + 130), radius=24, fill=Y.GOLD)
    d.rounded_rectangle((x0 + 46, yy + 56, x0 + 102, yy + 96), radius=12, outline=Y.DARK, width=6); d.polygon([(x0 + 56, yy + 94), (x0 + 50, yy + 112), (x0 + 72, yy + 96)], fill=Y.DARK)
    d.text((x0 + 150, yy + 48), head, font=Y.F(Y.MONO, 28), fill=Y.MUTE, anchor='lm')
    f = 46
    while d.textlength(q, font=Y.F(Y.SANS, f)) > x1 - x0 - 180: f -= 2
    d.text((x0 + 150, yy + 105), q, font=Y.F(Y.SANS, f), fill=Y.WHITE, anchor='lm')
    img.paste(lay, (0, 0), lay); return img
def qcard(img, n, q, t, t0, y=300):
    return msg_card(img, f'DOMANDA {n} · messaggio privato', q, y, (t - t0) / 0.5)

# 1 HOOK NOTTE: tre domande impilate
QS = ['«Con quanto si inizia?»', '«Quanto rischio per operazione?»', '«Meglio il demo o i soldi veri?»']
def s1(t):
    img = Y.night_bg(t); img = Y.dust(img, t, 40, 3, Y.GOLD, 40)
    for k in range(3): img = msg_card(img, 'NUOVA DOMANDA', QS[k], 250 + k * 190, (t + 0.45 - k * 0.18) / 0.5)
    img = SP(img, lambda b: big(b, 'TRE DOMANDE', (CX, 960), 130, Y.WHITE), t, -0.1, enter='stamp', idle='breathe', seed=1, dur=0.3)
    if t > T(4): img = SP(img, lambda b: title(b, [('che mi fate', 'serif', 64, Y.WHITE), ('IN PRIVATO', 'big', 84, Y.GOLD)], 1110), t, T(4), enter='rise', idle='float', seed=2)
    if t > T(8): img = SP(img, lambda b: title(b, [('ti rispondo con i', 'serif', 60, Y.WHITE)], 1240), t, T(8), enter='rise', idle='float', seed=3)
    if t > T(11): img = Y.glow_text(img, 'NUMERI VERI', (CX, 1370), 120, Y.GOLD)
    img = Y.camera(img, t, 0, punches=[0.3, T(6), T(11)], shakes=[T(11)])
    return Y.color_flash(img, t, [T(11)], Y.GOLD, 0.12, 0.22), True
ev(0, 'boom', 0.5); [ev(0.02 + k * 0.18, 'ding', 0.5) for k in range(3)]; ev(0.1, 'stamp', 0.5); ev(T(4), 'swoosh_up', 0.4); ev(T(6), 'pop_hi', 0.5); ev(T(8), 'whoosh', 0.4); ev(T(11), 'boom', 0.4); ev(T(11) + 0.05, 'coin', 0.6)

# 2 POSTER: le tre cose da sapere
def s2(t):
    img = Y.poster_bg(t)
    img = SP(img, lambda b: title(b, [('se stai', 'serif', 72, INK), ('INIZIANDO', 'big', 120, Y.GOLDK)], 360), t, T(13), enter='drop', idle='float', seed=5)
    d = ImageDraw.Draw(img)
    if t > T(16):
        for k in range(3): Y.number_badge(d, k + 1, (CX - 180 + k * 180, 600), Y.ease((t - T(18) - k * 0.12) / 0.4), Y.GOLDK)
        img = SP(img, lambda b: title(b, [('le', 'serif', 64, INK), ('TRE COSE', 'big', 100, INK), ('da sapere', 'serif', 64, INK)], 790), t, T(16), enter='rise', idle='float', seed=6)
    if t > T(22): img = SP(img, lambda b: title(b, [('prima del', 'serif', 64, INK)], 960), t, T(22), enter='rise', idle='float', seed=7)
    if t > T(24): img = SP(img, lambda b: Y.stamp(b, 'PRIMO TRADE', (CX, 1120), 120, Y.RED, -4), t, T(24), enter='stamp', idle='wobble', seed=8, dur=0.3, amp=0.4)
    img = Y.camera(img, t, CUTS[1], punches=[T(15), T(18), T(24)], shakes=[T(24)])
    return Y.color_flash(img, t, [T(24)], Y.RED, 0.1, 0.2), False
ev(T(13), 'click', 0.6); ev(T(15), 'stamp', 0.5); ev(T(16), 'swoosh_up', 0.4); [ev(T(18) + k * 0.12, 'pop', 0.5) for k in range(3)]; ev(T(22), 'whoosh', 0.4); ev(T(24), 'stamp', 0.8)

# 3 TERMINALE: domanda 1, con quanto si inizia
def s3(t):
    img = Y.term_bg(); img = Y.light_sweep(img, t, 3.4, 200, 25); img = Y.dust(img, t, 20, 13, Y.ICE, 25)
    img = qcard(img, 1, QS[0], t, T(26))
    if t > T(32):
        img = SP(img, lambda b: big(b, 'CIFRA MAGICA', (CX, 600), 96, (150, 156, 175)), t, T(32), enter='pop', idle='float', seed=9)
        Y.stroke(ImageDraw.Draw(img), [(200, 610), (880, 590)], Y.ease((t - T(33)) / 0.3), Y.RED, 9, seed=10)
    if t > T(37): img = SP(img, lambda b: title(b, [('una cifra che', 'serif', 62, Y.WHITE)], 790), t, T(37), enter='rise', idle='float', seed=11)
    if t > T(43): img = SP(img, lambda b: big(b, 'PUOI PERMETTERTI', (CX, 900), 92, Y.GOLD), t, T(43), enter='stamp', idle='breathe', seed=12, dur=0.3)
    if t > T(45): img = SP(img, lambda b: big(b, 'DI PERDERE', (CX, 1010), 92, Y.GOLD), t, T(45), enter='rise', idle='float', seed=13)
    if t > T(48):
        def card(b):
            d = ImageDraw.Draw(b); d.rounded_rectangle((170, 1110, 880, 1300), radius=30, fill=(26, 28, 36), outline=(70, 74, 90), width=3)
            d.text((220, 1160), 'ESEMPIO · CONTO', font=Y.F(Y.MONO, 32), fill=Y.MUTE, anchor='lm')
        img = SP(img, card, t, T(48), enter='rise', idle='float', seed=14)
        if t > T(52): img = Y.number_roll(img, '500 $', (CX, 1240), 100, Y.WHITE, t, T(52))
    didattico(ImageDraw.Draw(img), True, 1400)
    img = Y.camera(img, t, CUTS[2], punches=[T(28), T(33), T(43), T(46), T(52)], shakes=[T(33)], push=0.03)
    return Y.color_flash(img, t, [T(43)], Y.GOLD, 0.1, 0.2), True
ev(T(26), 'ding', 0.6); ev(T(26) + 0.05, 'whoosh', 0.4); ev(T(32), 'pop', 0.5); ev(T(33), 'glitch', 0.4); ev(T(37), 'swoosh_up', 0.4); ev(T(43), 'stamp', 0.6); ev(T(45), 'pop', 0.5)
ev(T(48), 'swoosh_up', 0.4); ev(T(52), 'pop_hi', 0.5); [ev(T(52) + k * 0.06, 'tick', 0.25) for k in range(8)]

# 4 LOOP nero-rosso
def s4(t):
    img = Y.red_silhouette_bg(t)
    img = SP(img, lambda b: title(b, [('ma la cifra', 'serif', 80, Y.WHITE)], 640), t, T(54), enter='drop', idle='float', seed=15)
    if t > T(57): img = SP(img, lambda b: big(b, 'CONTA MENO', (CX, 810), 130, Y.WHITE), t, T(57), enter='stamp', idle='wobble', seed=16, dur=0.3, amp=0.4)
    if t > T(59): img = SP(img, lambda b: title(b, [('della', 'serif', 64, Y.WHITE), ('SECONDA RISPOSTA', 'big', 90, Y.GOLD)], 990), t, T(59), enter='rise', idle='float', seed=17)
    img = Y.camera(img, t, CUTS[3], punches=[T(57), T(60)], shakes=[T(57)])
    return Y.color_flash(img, t, [T(57)], Y.RED, 0.15, 0.28), True
ev(T(54), 'riser', 0.3); ev(T(57), 'stamp', 0.8); ev(T(59), 'whoosh', 0.5); ev(T(61), 'ding', 0.4)

# 5 QUADERNO: domanda 2, quanto rischio
def s5(t):
    img = Y.grid_paper()
    img = qcard(img, 2, QS[1], t, T(62), 240)
    if t > T(68): img = SP(img, lambda b: (Y.key_box(ImageDraw.Draw(b), '1%', (330, 520), 100, 1), ImageDraw.Draw(b).text((440, 520), '= 5 $', font=Y.F(Y.BIG, 110), fill=Y.GOLDK, anchor='lm'))[0] or b, t, T(68), enter='stamp', idle='breathe', seed=18, dur=0.3)
    if t > T(71): ImageDraw.Draw(img).text((CX, 615), 'su 500 $', font=Y.F(Y.SERIF, 52), fill=INK, anchor='mm')
    if t > T(78): img = SP(img, lambda b: (Y.key_box(ImageDraw.Draw(b), '0,01', (380, 740), 84, 1), ImageDraw.Draw(b).text((500, 740), 'LOTTI', font=Y.F(Y.BIG, 80), fill=INK, anchor='lm'))[0] or b, t, T(78), enter='left', idle='float', seed=19)
    d = ImageDraw.Draw(img)
    if t > T(84): Y.hand(d, 'di solito', (760, 690), 46, (120, 112, 100), Y.ease((t - T(84)) / 0.4))
    if t > T(86): img = SP(img, lambda b: title(b, [('1 $', 'big', 76, Y.GOLDK), ('ogni', 'serif', 54, INK), ('1 $', 'big', 76, Y.GOLDK), ('di movimento', 'serif', 54, INK)], 870), t, T(86), enter='rise', idle='float', seed=20)
    d = ImageDraw.Draw(img); yE, yS = 1010, 1300
    if t > T(93): Y.stroke(d, [(170, yE), (170 + 690 * Y.ease((t - T(93)) / 0.4), yE)], 1, INK, 6, seed=3)
    if t > T(95):
        Y.stroke(d, [(170, yS), (170 + 690 * Y.ease((t - T(95)) / 0.4), yS)], 1, Y.RED, 7, seed=5)
        img = SP(img, lambda b: big(b, 'STOP LOSS', (720, yS + 50), 58, Y.RED), t, T(95), enter='pop', idle='float', seed=21)
    d = ImageDraw.Draw(img)
    if t > T(99):
        Y.arrow(d, 330, yE + 15, 330, yS - 15, Y.ease((t - T(99)) / 0.4), Y.GOLDK, 7, 9)
        img = SP(img, lambda b: big(b, 'MAX 5 $', (580, (yE + yS) / 2), 96, Y.GOLDK), t, T(99), enter='stamp', idle='breathe', seed=22, dur=0.3)
    if t > T(103): img = SP(img, lambda b: big(b, 'ENTRATA', (720, yE - 45), 54, INK), t, T(103), enter='pop', idle='float', seed=23)
    didattico(ImageDraw.Draw(img), False, 1440)
    img = Y.camera(img, t, CUTS[4], punches=[T(64), T(68), T(75), T(78), T(86), T(95), T(101)], shakes=[T(75), T(101)], push=0.03)
    return Y.color_flash(img, t, [T(101)], Y.GOLD, 0.12, 0.22), False
ev(T(62), 'ding', 0.6); ev(T(62) + 0.05, 'whoosh', 0.4); ev(T(68), 'stamp', 0.7); ev(T(71), 'click', 0.4); ev(T(75), 'coin', 0.6); ev(T(78), 'swipe', 0.5); ev(T(84), 'click', 0.4); ev(T(86), 'pop_hi', 0.5)
ev(T(93), 'whoosh', 0.4); ev(T(95), 'alert', 0.5); ev(T(99), 'stamp', 0.6); ev(T(101), 'coin', 0.5); ev(T(103), 'pop', 0.5)

# 6 LOOP raggi oro
def s6(t):
    img = Y.sunburst_bg(t); img = Y.dust(img, t, 40, 5, Y.GOLD, 40)
    img = SP(img, lambda b: title(b, [('e la', 'serif', 80, Y.WHITE)], 640), t, T(104), enter='drop', idle='float', seed=24)
    if t > T(106): img = Y.letter_rise(img, 'TERZA', (CX, 820), 180, Y.GOLD, t, T(106))
    if t > T(110): img = SP(img, lambda b: title(b, [('quasi tutti la', 'serif', 64, Y.WHITE), ('SALTANO', 'big', 110, Y.WHITE)], 1050), t, T(110), enter='stamp', idle='wobble', seed=25, dur=0.3, amp=0.4)
    img = Y.camera(img, t, CUTS[5], punches=[T(106), T(112)], shakes=[T(112)])
    return Y.color_flash(img, t, [T(106)], Y.GOLD, 0.14, 0.26), True
ev(T(104), 'riser', 0.35); ev(T(106), 'boom', 0.5); ev(T(110), 'stamp', 0.6); ev(T(112), 'glitch', 0.4)

# 7 PROGETTO: domanda 3, demo o soldi veri
def s7(t):
    img = Y.blueprint_bg(t); img = Y.dust(img, t, 25, 21, Y.WHITE, 30)
    img = qcard(img, 3, QS[2], t, T(113), 240)
    def step(b, x, s, col):
        d = ImageDraw.Draw(b); d.rounded_rectangle((x - 170, 450, x + 170, 560), radius=26, fill=(14, 30, 60), outline=col, width=5)
        d.text((x, 505), s, font=Y.F(Y.BIG, 64), fill=col, anchor='mm')
    if t > T(123): img = SP(img, lambda b: step(b, 310, 'PRIMA DEMO', Y.GOLD) or b, t, T(123), enter='left', idle='float', seed=26)
    if t > T(126): img = SP(img, lambda b: title(b, [('finché segui le', 'serif', 50, Y.WHITE), ('REGOLE', 'big', 70, Y.GOLD)], 640), t, T(126), enter='rise', idle='float', seed=27)
    if t > T(133):
        Y.arrow(ImageDraw.Draw(img), 490, 505, 560, 505, Y.ease((t - T(133)) / 0.3), Y.WHITE, 6, 11)
        img = SP(img, lambda b: step(b, 740, 'POI PICCOLO', Y.GREEN) or b, t, T(133), enter='right', idle='float', seed=28)
    top, bot = 790, 1220
    if t > T(137):
        p = min(1, max(0, (t - T(141)) / (T(151) - T(141))))
        d = ImageDraw.Draw(img); x, w = 330, 220
        d.rounded_rectangle((x - w / 2, top, x + w / 2, bot), radius=24, outline=Y.WHITE, width=5)
        y = bot - (bot - top) * (1 - 0.1 * p); d.rounded_rectangle((x - w / 2 + 10, y, x + w / 2 - 10, bot - 10), radius=16, fill=Y.GREEN)
        d.text((x, (top + bot) / 2), '1%', font=Y.F(Y.BIG, 90), fill=Y.DARK, anchor='mm')
        for k in range(10):
            if t > T(141) + k * (T(151) - T(141)) / 10: d.rectangle((520 + (k % 5) * 70, 850 + (k // 5) * 80, 570 + (k % 5) * 70, 900 + (k // 5) * 80), fill=Y.RED)
        if t > T(141): ImageDraw.Draw(img).text((690, 1050), '10 STOP DI FILA', font=Y.F(Y.COND, 50), fill=Y.WHITE, anchor='mm')
        if t > T(147): img = SP(img, lambda b: big(b, 'CIRCA -10%', (690, 1140), 70, Y.RED), t, T(147), enter='pop', idle='float', seed=29)
        if t > T(152): img = SP(img, lambda b: Y.stamp(b, 'ANCORA IN GIOCO', (CX, 1360), 92, Y.GREEN, -4), t, T(152), enter='stamp', idle='wobble', seed=30, dur=0.3, amp=0.4)
    didattico(ImageDraw.Draw(img), True, 1490)
    img = Y.camera(img, t, CUTS[6], punches=[T(115), T(123), T(129), T(133), T(147), T(153), T(158)], shakes=[T(153)], push=0.03)
    img = Y.color_flash(img, t, [T(147)], Y.RED, 0.1, 0.2)
    return Y.color_flash(img, t, [T(153)], Y.GREEN, 0.12, 0.22), True
ev(T(113), 'ding', 0.6); ev(T(113) + 0.05, 'whoosh', 0.4); ev(T(123), 'pop', 0.6); ev(T(126), 'swoosh_up', 0.4); ev(T(133), 'swipe', 0.5); ev(T(133) + 0.1, 'pop', 0.6); ev(T(137), 'pop_hi', 0.5)
[ev(T(141) + k * (T(151) - T(141)) / 10, 'tick', 0.4) for k in range(10)]; ev(T(147), 'alert', 0.5); ev(T(152), 'stamp', 0.8); ev(T(158), 'coin', 0.5)

# 8 CTA NOTTE (+ SALVALO)
CTA_T = [T(165), T(166), T(170), T(182)]
def s8(t):
    img = Y.night_bg(t); img = Y.dust(img, t, 50, 17, Y.GOLD, 55)
    img = SP(img, lambda b: title(b, [('se ti è stata', 'serif', 80, Y.WHITE), ('UTILE', 'big', 110, Y.GOLD)], 230), t, T(159), enter='drop', idle='float', seed=46)
    if t > T(164): img = SP(img, lambda b: Y.pill(ImageDraw.Draw(b), 'SALVALO', (CX, 345), Y.GOLD, 46, filled=True) or b, t, T(164), enter='stamp', idle='breathe', seed=47, dur=0.3)
    img = Y.cta_four(img, t, CTA_T, 'DOMANDA', y0=560)
    return Y.camera(img, t, CUTS[7], punches=[T(164)] + CTA_T, push=0.03), True
ev(T(159), 'pop'); ev(T(163), 'pop_hi', 0.5); ev(T(164), 'stamp', 0.6); ev(CTA_T[0], 'pop'); ev(CTA_T[1], 'pop_hi'); ev(CTA_T[1] + 0.05, 'bubble', 0.6); ev(CTA_T[2], 'bubble'); ev(T(173), 'pop', 0.6); ev(CTA_T[3], 'swoosh_up'); ev(CTA_T[3] + 0.1, 'coin')

# 9 INVITO IN PRIVATO
def bubble_icon(d, cx, cy, s, col):
    d.rounded_rectangle((cx - s, cy - s * 0.7, cx + s, cy + s * 0.55), radius=int(s * 0.35), outline=col, width=10)
    d.polygon([(cx - s * 0.45, cy + s * 0.5), (cx - s * 0.75, cy + s * 0.95), (cx - s * 0.1, cy + s * 0.5)], fill=col)
    for k in (-1, 0, 1): d.ellipse((cx + k * s * 0.45 - 12, cy - 12 - s * 0.08, cx + k * s * 0.45 + 12, cy + 12 - s * 0.08), fill=col)
def link_icon(d, cx, cy, s, col):
    for dx in (-0.35, 0.35): d.rounded_rectangle((cx + dx * s - s * 0.45, cy - s * 0.22, cx + dx * s + s * 0.45, cy + s * 0.22), radius=int(s * 0.22), outline=col, width=10)
def s9(t):
    img = Y.night_bg(t); img = Y.light_beams(img, t); img = Y.dust(img, t, 40, 23, Y.GOLD, 45)
    img = SP(img, lambda b: title(b, [('se vuoi più', 'serif', 76, Y.WHITE), ('INFORMAZIONI', 'big', 104, Y.GOLD)], 330), t, T(187), enter='drop', idle='float', seed=34)
    if t > T(191):
        img = SP(img, lambda b: bubble_icon(ImageDraw.Draw(b), CX, 620, 130, Y.WHITE) or b, t, T(191), enter='pop', idle='float', seed=35)
        img = SP(img, lambda b: big(b, 'SCRIVIMI IN PRIVATO', (CX, 860), 92, Y.WHITE), t, T(191) + 0.1, enter='stamp', idle='breathe', seed=36, dur=0.3)
    if not TIKTOK and t > T(194):
        img = SP(img, lambda b: title(b, [('o', 'serif', 70, Y.WHITE)], 1010), t, T(194), enter='pop', idle='float', seed=37)
        img = SP(img, lambda b: link_icon(ImageDraw.Draw(b), CX, 1160, 120, Y.GOLD) or b, t, T(197), enter='pop', idle='float', seed=38)
        img = SP(img, lambda b: big(b, 'CLICCA IL LINK IN BIO', (CX, 1330), 88, Y.GOLD), t, T(195), enter='stamp', idle='breathe', seed=39, dur=0.3)
    img = Y.camera(img, t, CUTS[8], punches=[T(190), T(191), T(197)], push=0.03)
    return Y.color_flash(img, t, [T(191)], Y.GOLD, 0.1, 0.2), True
ev(T(187), 'pop'); ev(T(190), 'pop_hi', 0.5); ev(T(191), 'bubble'); ev(T(191) + 0.1, 'stamp', 0.6)
if not TIKTOK: ev(T(194), 'pop', 0.5); ev(T(197), 'click', 0.7); ev(T(195), 'stamp', 0.6)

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
NAME = 'yardfx_dm3_tre_domande'
if __name__ == '__main__':
    m = sys.argv[1]; tag = 'tt' if TIKTOK else 'ig'
    if m == 'preview':
        Y.contact_sheet(frame, [float(x) for x in sys.argv[2:]], os.path.join(D, 'preview.png'), w=int(os.environ.get('PW','180')))
    elif m == 'main':
        enc(os.path.join(D, 'main.mp4'), 0, int(CUTS[8] * Y.FPS))
    elif m == 'tail':
        enc(os.path.join(D, f'tail_{tag}.mp4'), int(CUTS[8] * Y.FPS), int(DUR * Y.FPS))
    elif m == 'mix':
        S.music_deep(os.path.join(D, f'base_{tag}.wav'), DUR)
        v = os.path.join(D, 'voce.mp3')
        if TIKTOK:
            v = os.path.join(D, 'voce_tt.wav'); Y.cut_voice(os.path.join(D, 'voce.mp3'), WORDS, LAST_TT, v)
        a = S.mix(os.path.join(D, f'audio_{tag}.m4a'), DUR, voce=v, musica=os.path.join(D, f'base_{tag}.wav'), eventi=EV, music_db=-20)
        lst = os.path.join(D, f'list_{tag}.txt'); open(lst, 'w').write(f"file 'main.mp4'\nfile 'tail_{tag}.mp4'\n")
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-i', a, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'copy', '-shortest', '-movflags', '+faststart',
                        os.path.join(D, f'{NAME}_{"tiktok" if TIKTOK else "instagram"}.mp4')], check=True)
        print('ok', DUR, len(EV))
