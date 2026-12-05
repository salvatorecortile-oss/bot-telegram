"""Rispondo ai vostri DM #1 — le 3 domande (dom 6/12/2026). Struttura in 8 pezzi. Voce Speechify «salvatore» (accelerata 8%).
Metafora unica: la CHAT. Ogni domanda arriva come un messaggio (bolla) e le risposte si costruiscono sotto. Base nuova S.music_lofi.
Voce: nello script «acca uno», «emme quindici»… (letti chiari), poi uniti in H1/M15 nei sottotitoli. Sfondi rifatti il 5/12 su richiesta: poster scuro, progetto, raggi oro, nero-rosso, notte.
1 HOOK     CHAT       T0    3 bolle che arrivano con i puntini «sta scrivendo» · le 3 DOMANDE · IN PRIVATO
2 INTRO    POSTER SCURO   T13   se stai INIZIANDO · le 3 cose da sapere · PRIMA di aprire un'operazione
3 CORPO    PROGETTO   T26   bolla «Da dove inizio?» · 1 UNA SOLA STRATEGIA · 2 CONTO DEMO (soldi finti) · 3 DIARIO
4 LOOP     RAGGI ORO    T56   la seconda · scudo · PROTEGGE IL CONTO
5 CORPO    TERMINALE  T66   bolla «Quanto rischiare?» · REGOLA DELL'1% · 1.000 € -> max 10 € · lo STOP LOSS decide i LOTTI
6 LOOP     NERO-ROSSO T107  la terza · CONFONDE · quasi tutti
7 CORPO    NOTTE   T113  bolla «Quale time frame?» · DIREZIONE = grande, ENTRATA = piccolo · H4 -> H1 · H1 -> M15 · M15 -> M5
8 CTA      CHAT       T151  se ti è stata UTILE + 4 paletti (commenta DOMANDA)"""
import sys, os, math, json, random
sys.path.insert(0, '/home/user/bot-telegram/contenuti/yardfx_video'); import yardfx as Y; import suoni as S
from PIL import Image, ImageDraw, ImageFilter
D = os.path.dirname(os.path.abspath(__file__))
WORDS = json.load(open(os.path.join(D, 'words.json')))
WORDS[82][0] = '1.000'
G = Y.make_groups(WORDS)
T = lambda i: WORDS[i][1]
VEND = WORDS[-1][2]
KEYS = {2, 9, 12, 15, 19, 25, 30, 35, 40, 44, 48, 55, 58, 63, 65, 67, 70, 74, 77, 82, 86, 89, 94, 100, 102, 106, 109, 110, 116, 118, 125, 126, 132, 135, 138, 141, 144, 147, 150, 155, 156, 160, 165, 167}
CUTS = [0, T(13), T(26), T(56), T(66), T(107), T(113), T(151), VEND + 0.3]
OUT_LEN = 4.2; DUR = CUTS[-1] + OUT_LEN
TRANS = ['zoom', 'whip', 'wipe', 'blur', 'tear', 'whip_v', 'zoom']
TD = 0.4; TIKTOK = os.environ.get('TIKTOK') == '1'
EV = []
def ev(t, n, g=1.0): EV.append((round(t, 3), n, g))
SP = Y.sprite; CX = Y.SAFE_CX; CH = Y.CHALK
def big(b, s, xy, size, col, font=Y.BIG): ImageDraw.Draw(b).text(xy, s, font=Y.F(font, size), fill=col, anchor='mm')
def title(b, parts, y): Y.mixed_title(ImageDraw.Draw(b), parts, y, cx=CX)
def chat_bg(t):
    img = Image.new('RGB', (Y.W, Y.H), (14, 16, 22)); d = ImageDraw.Draw(img)
    for y in range(0, Y.H, 6): d.line([(0, y), (Y.W, y)], fill=(16 + int(4 * math.sin(y * 0.01 + t)), 18, 26))
    d.rectangle((0, 0, Y.W, 190), fill=(22, 24, 32)); d.ellipse((130, 95, 200, 165), fill=Y.GOLD); d.text((165, 130), 'Y', font=Y.F(Y.BIG, 44), fill=Y.INK, anchor='mm')
    d.text((225, 118), 'Messaggi', font=Y.F(Y.SANS, 40), fill=Y.WHITE, anchor='lm'); d.text((225, 158), 'richieste', font=Y.F(Y.SANS, 26), fill=Y.MUTE, anchor='lm')
    return img
def bubble(d, txt, y, a=1.0, typing=False, x0=Y.SAFE_X0, maxw=640, dark=True, t=0):
    if a <= 0: return
    f = Y.F(Y.SANS, 44); w = 170 if typing else min(maxw, d.textlength(txt, font=f) + 70); x = x0 - 40 * (1 - a)
    d.rounded_rectangle((x, y - 46, x + w, y + 46), radius=40, fill=(48, 50, 60) if dark else (232, 232, 236))
    if typing:
        for k in range(3): r = 9 + 4 * max(0, math.sin(t * 8 - k)); d.ellipse((x + 50 + k * 34 - r, y - r, x + 50 + k * 34 + r, y + r), fill=(170, 172, 180))
    else: d.text((x + 35, y), txt, font=f, fill=Y.WHITE if dark else Y.INK, anchor='lm')

# 1 HOOK
def s1(t):
    img = chat_bg(t); d = ImageDraw.Draw(img)
    for k in range(3): bubble(d, '', 330 + k * 120, Y.ease((t + 0.6 - k * 0.25) / 0.3), True, t=t)
    img = Y.pulse_rings(img, 840, 330, t, Y.RED, 1.2, 2, 80, 3); d = ImageDraw.Draw(img); d.ellipse((805, 295, 875, 365), fill=Y.RED); d.text((840, 330), '3', font=Y.F(Y.BIG, 50), fill=Y.WHITE, anchor='mm')
    img = SP(img, lambda b: title(b, [('le', 'serif', 100, Y.WHITE), ('3 DOMANDE', 'big', 140, Y.GOLD)], 860), t, -0.4, enter='stamp', idle='breathe', seed=1, dur=0.3)
    img = Y.blur_in(img, lambda b: title(b, [('che mi fate di più', 'serif', 80, Y.WHITE)], 990), t, T(3), 0.3, 'float', 2)
    img = SP(img, lambda b: Y.key_box(ImageDraw.Draw(b), 'IN PRIVATO', (CX, 1110), 80, Y.ease((t - T(8)) / 0.35)), t, T(8), enter='pop', idle='breathe', seed=3)
    img = SP(img, lambda b: title(b, [('ti rispondo', 'serif', 80, Y.WHITE), ('QUI', 'big', 110, Y.GOLD)], 1300), t, T(10), enter='rise', idle='float', seed=4)
    img = Y.camera(img, t, 0, punches=[T(2), T(9), T(12)], shakes=[T(12)])
    return Y.color_flash(img, t, [T(2), T(12)], Y.GOLD, 0.14, 0.3), True
ev(0, 'bubble', 0.8); ev(0.25, 'bubble', 0.7); ev(0.5, 'bubble', 0.7); ev(0.1, 'pop_hi', 0.5); ev(T(2), 'boom', 0.5); ev(T(3), 'swoosh_up', 0.4); ev(T(8), 'pop'); ev(T(10), 'swipe', 0.5); ev(T(12), 'ding', 0.6)

# 2 INTRO
def s2(t):
    img = Y.poster_bg(t, dark=True)
    img = SP(img, lambda b: title(b, [('se stai', 'serif', 100, Y.WHITE), ('INIZIANDO', 'big', 130, Y.GOLD)], 480), t, T(13), enter='drop', idle='float', seed=5)
    img = Y.word_stack(img, [('le tre cose da', 'small', T(16)), ('SAPERE', 'big', T(21))], CX, 640, t, Y.WHITE, Y.GOLD)
    img = SP(img, lambda b: Y.stamp(b, "PRIMA DI APRIRE UN'OPERAZIONE", (CX, 1060), 54, Y.RED, -4), t, T(22), enter='stamp', idle='wobble', seed=6, dur=0.3, amp=0.4)
    img = Y.camera(img, t, CUTS[1], punches=[T(15), T(21), T(22)], shakes=[T(22)], push=0.04)
    return Y.color_flash(img, t, [T(22)], Y.RED, 0.12, 0.25), True
ev(CUTS[1], 'whoosh', 0.6); ev(T(13), 'pop'); ev(T(15), 'pop_hi', 0.5); ev(T(16), 'swoosh_up', 0.4); ev(T(21), 'boom', 0.5); ev(T(22), 'stamp')

# 3 CORPO domanda 1
def s3(t):
    img = Y.blueprint_bg(t); d = ImageDraw.Draw(img)
    bubble(d, 'Da dove inizio?', 300, Y.ease((t - T(26)) / 0.3))
    Y.number_badge(d, 1, (Y.SAFE_X1 - 40, 300), Y.ease((t - T(26)) / 0.3), Y.GOLD)
    steps = [(T(31), 'UNA SOLA', 'strategia base', T(34)), (T(36), 'CONTO DEMO', 'cioè con soldi finti', T(41)), (T(49), 'UN DIARIO', 'per ogni operazione', T(52))]
    for k, (t0, a_, b_, t1) in enumerate(steps):
        if t < t0: continue
        y = 520 + k * 290; a = Y.ease((t - t0) / 0.4)
        Y.circle(d, Y.SAFE_X0 + 60, y, 46, 46, a, Y.GOLD, 6, 10 + k); d.text((Y.SAFE_X0 + 60, y), str(k + 1), font=Y.F(Y.BIG, 60), fill=Y.GOLD, anchor='mm')
        d.text((Y.SAFE_X0 + 140, y - 20), a_, font=Y.F(Y.BIG, 86), fill=CH, anchor='lm')
        if t > t1: Y.hand(d, b_, (Y.SAFE_X0 + 140, y + 60), 56, (160, 195, 235), Y.ease((t - t1) / 0.6), anchor='lm')
    if t > T(46): d.text((Y.SAFE_X0 + 140 + 520, 810 - 20), 'ALMENO 1 MESE', font=Y.F(Y.COND, 40), fill=Y.RED, anchor='mm') if False else None
    if t > T(46): Y.stamp(img, 'ALMENO UN MESE', (CX, 1330), 64, Y.RED, -5)
    img = Y.camera(img, t, CUTS[2], punches=[T(30), T(33), T(40), T(48), T(55)], shakes=[T(55)], push=0.04)
    return Y.color_flash(img, t, [T(33), T(55)], Y.GOLD, 0.1, 0.22), True
ev(CUTS[2], 'swipe'); ev(T(26), 'bubble'); ev(T(30), 'pop_hi', 0.5); ev(T(31), 'click', 0.6); ev(T(33), 'pop'); ev(T(36), 'click', 0.6); ev(T(40), 'pop'); ev(T(41), 'swoosh_up', 0.4); ev(T(46), 'stamp', 0.6)
ev(T(49), 'click', 0.6); ev(T(52), 'pop'); ev(T(55), 'ding', 0.6)

# 4 LOOP
def s4(t):
    img = Y.sunburst_bg(t); img = Y.dust(img, t, 45, 3, Y.GOLD, 45)
    img = SP(img, lambda b: title(b, [('ma la', 'serif', 90, Y.WHITE), ('SECONDA', 'big', 130, Y.GOLD)], 420), t, T(56), enter='drop', idle='float', seed=7)
    if t > T(63):
        img = Y.pulse_rings(img, CX, 760, t - T(63), Y.GREEN, 1.3, 3, 300)
        img = SP(img, lambda b: Y.icon(ImageDraw.Draw(b), 'scudo', CX, 760, 260, Y.ease((t - T(63)) / 0.5), Y.GREEN, 10, 5) or b, t, T(63), enter='pop', idle='breathe', seed=8, anchor=(CX, 760))
    img = SP(img, lambda b: title(b, [('protegge il', 'serif', 80, Y.WHITE), ('CONTO', 'big', 120, Y.GREEN)], 1080), t, T(63), enter='rise', idle='float', seed=9)
    img = Y.camera(img, t, CUTS[3], punches=[T(58), T(63), T(65)], shakes=[T(65)])
    return Y.color_flash(img, t, [T(65)], Y.GREEN, 0.14, 0.3), True
ev(CUTS[3], 'whoosh', 0.7); ev(T(56), 'riser', 0.4); ev(T(58), 'pop'); ev(T(63), 'boom', 0.5); ev(T(65), 'ding', 0.7)

# 5 CORPO domanda 2
def s5(t):
    img = Y.term_bg(); img = Y.light_sweep(img, t, 3.2, 200, 35); d = ImageDraw.Draw(img)
    bubble(d, 'Quanto rischiare?', 300, Y.ease((t - T(66)) / 0.3))
    Y.number_badge(d, 2, (Y.SAFE_X1 - 40, 300), Y.ease((t - T(66)) / 0.3), Y.GOLD)
    img = SP(img, lambda b: title(b, [('la regola', 'serif', 80, Y.WHITE), ("DELL'1%", 'big', 140, Y.GOLD)], 520), t, T(74), enter='stamp', idle='breathe', seed=10)
    def card(b):
        d = ImageDraw.Draw(b); d.rounded_rectangle((Y.SAFE_X0, 620, Y.SAFE_X1, 920), radius=24, fill=Y.CARD, outline=Y.CARD_LINE, width=3)
        if t > T(80): d.text((Y.SAFE_X0 + 40, 700), 'CONTO', font=Y.F(Y.COND, 50), fill=Y.MUTE, anchor='lm'); b = Y.number_roll(b, '1.000 €', (Y.SAFE_X1 - 200, 700), 80, Y.WHITE, t, T(82), 0.5)
        if t > T(85): d = ImageDraw.Draw(b); d.text((Y.SAFE_X0 + 40, 840), 'PERDITA MAX', font=Y.F(Y.COND, 50), fill=Y.MUTE, anchor='lm'); b = Y.number_roll(b, '10 €', (Y.SAFE_X1 - 200, 840), 90, Y.RED, t, T(86), 0.5)
        return b
    if t > T(78): img = SP(img, card, t, T(78), enter='rise', idle='float', seed=11, amp=0.3)
    if t > T(91): img = SP(img, lambda b: Y.key_box(ImageDraw.Draw(b), 'SE SCATTA LO STOP LOSS', (CX, 990), 54, Y.ease((t - T(91)) / 0.35)), t, T(91), enter='pop', idle='breathe', seed=12)
    if t > T(95):
        img = SP(img, lambda b: title(b, [('lo', 'serif', 66, Y.WHITE), ('STOP LOSS', 'big', 90, Y.RED)], 1170), t, T(95), enter='left', idle='float', seed=13)
        d = ImageDraw.Draw(img)
        if t > T(100): Y.arrow(d, CX, 1200, CX, 1260, Y.ease((t - T(100)) / 0.3), Y.WHITE, 6, 4)
        if t > T(101): img = SP(img, lambda b: title(b, [('decide i', 'serif', 66, Y.WHITE), ('LOTTI', 'big', 90, Y.GOLD)], 1340), t, T(101), enter='right', idle='float', seed=14)
    img = Y.camera(img, t, CUTS[4], punches=[T(70), T(77), T(83), T(87), T(94), T(102)], shakes=[T(87)])
    img = Y.color_flash(img, t, [T(77)], Y.GOLD, 0.13, 0.28)
    return Y.color_flash(img, t, [T(87)], Y.RED, 0.12, 0.25), True
ev(CUTS[4], 'swipe'); ev(T(66), 'bubble'); ev(T(70), 'pop_hi', 0.5); ev(T(74), 'stamp', 0.6); ev(T(77), 'ding', 0.6); ev(T(78), 'swoosh_up', 0.4); [ev(T(82) + k * 0.07, 'tick', 0.5) for k in range(7)]
[ev(T(86) + k * 0.07, 'tick', 0.5) for k in range(6)]; ev(T(87), 'alert', 0.5); ev(T(91), 'pop'); ev(T(95), 'swipe', 0.5); ev(T(100), 'click', 0.5); ev(T(101), 'swipe', 0.5); ev(T(102), 'ding', 0.6)

# 6 LOOP
def s6(t):
    img = Y.red_silhouette_bg(t)
    img = SP(img, lambda b: title(b, [('e la', 'serif', 90, Y.WHITE), ('TERZA', 'big', 140, Y.GOLD)], 500), t, T(107), enter='drop', idle='float', seed=15)
    img = Y.letter_rise(img, 'CONFONDE', (CX, 720), 150, Y.WHITE, t, T(110))
    img = SP(img, lambda b: title(b, [('quasi', 'serif', 80, Y.WHITE), ('TUTTI', 'big', 110, Y.RED)], 920), t, T(111), enter='pop', idle='wobble', seed=16, amp=0.5)
    img = Y.camera(img, t, CUTS[5], punches=[T(109), T(110), T(112)], shakes=[T(112)])
    return Y.color_flash(img, t, [T(112)], Y.RED, 0.12, 0.25), True
ev(CUTS[5], 'boom', 0.5); ev(T(107), 'swoosh_up', 0.4); ev(T(109), 'pop'); ev(T(110), 'riser', 0.3); ev(T(112), 'glitch', 0.4); ev(T(112) + 0.05, 'pop_hi', 0.5)

# 7 CORPO domanda 3
PAIRS = [('H4', 'H1', T(134), T(136)), ('H1', 'M15', T(140), T(142)), ('M15', 'M5', T(146), T(148))]
def s7(t):
    img = Y.night_bg(t); img = Y.light_beams(img, t + 2, n=2, strength=16); img = Y.dust(img, t, 40, 13, Y.GOLD, 40); d = ImageDraw.Draw(img)
    bubble(d, 'Quale time frame?', 300, Y.ease((t - T(113)) / 0.3))
    Y.number_badge(d, 3, (Y.SAFE_X1 - 40, 300), Y.ease((t - T(113)) / 0.3), Y.GOLD)
    if t > T(117): d.text((Y.SAFE_X0 + 120, 450), 'DIREZIONE', font=Y.F(Y.COND, 46), fill=Y.GOLD, anchor='mm')
    if t > T(122): d.text((Y.SAFE_X0 + 120, 495), 'time frame grande', font=Y.F(Y.SERIF, 36), fill=CH, anchor='mm')
    if t > T(126): d.text((Y.SAFE_X1 - 160, 450), 'ENTRATA', font=Y.F(Y.COND, 46), fill=Y.GREEN, anchor='mm'); d.text((Y.SAFE_X1 - 160, 495), 'time frame piccolo', font=Y.F(Y.SERIF, 36), fill=CH, anchor='mm')
    for k, (a_, b_, t0, t1) in enumerate(PAIRS):
        if t < t0: continue
        y = 640 + k * 210; a = Y.ease((t - t0) / 0.4)
        d.rounded_rectangle((Y.SAFE_X0 + 20, y - 70, Y.SAFE_X0 + 230, y + 70), radius=20, fill=(20, 50, 96), outline=Y.GOLD, width=4)
        d.text((Y.SAFE_X0 + 125, y), a_, font=Y.F(Y.BIG, 90), fill=Y.GOLD, anchor='mm')
        Y.arrow(d, Y.SAFE_X0 + 260, y, Y.SAFE_X1 - 290, y, Y.ease((t - t0 - 0.2) / 0.4), CH, 6, 7 + k)
        if t > t1:
            d.rounded_rectangle((Y.SAFE_X1 - 270, y - 70, Y.SAFE_X1 - 50, y + 70), radius=20, fill=(14, 60, 40), outline=Y.GREEN, width=4)
            d.text((Y.SAFE_X1 - 160, y), b_, font=Y.F(Y.BIG, 90), fill=Y.GREEN, anchor='mm')
    img = Y.camera(img, t, CUTS[6], punches=[T(116), T(125), T(132), T(138), T(144), T(150)], shakes=[T(150)])
    return Y.color_flash(img, t, [T(138), T(144), T(150)], Y.GREEN, 0.1, 0.22), True
ev(CUTS[6], 'whoosh', 0.7); ev(T(113), 'bubble'); ev(T(116), 'pop_hi', 0.5); ev(T(117), 'click', 0.5); ev(T(126), 'click', 0.5)
for a_, b_, t0, t1 in PAIRS: ev(t0, 'pop'); ev(t0 + 0.2, 'swoosh_up', 0.4); ev(t1, 'ding', 0.6)

# 8 CTA
CTA_T = [T(156), T(159), T(161), T(167)]
def s8(t):
    img = chat_bg(t); img = Y.dust(img, t, 40, 17, Y.GOLD, 45)
    img = SP(img, lambda b: title(b, [('se ti è stata', 'serif', 90, Y.WHITE), ('UTILE', 'big', 110, Y.GOLD)], 420), t, CUTS[7], enter='drop', idle='float', seed=33)
    img = Y.cta_four(img, t, CTA_T, 'DOMANDA', y0=640)
    return Y.camera(img, t, CUTS[7], punches=CTA_T, push=0.03), True
ev(CUTS[7], 'swoosh_up'); ev(T(155), 'pop'); ev(CTA_T[0], 'pop'); ev(CTA_T[1], 'pop_hi'); ev(CTA_T[1] + 0.05, 'bubble', 0.6); ev(CTA_T[2], 'bubble'); ev(T(165), 'pop', 0.5); ev(CTA_T[3], 'swoosh_up'); ev(CTA_T[3] + 0.1, 'coin')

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
NAME = 'yardfx_dm1_tre_domande'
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
        S.music_lofi(os.path.join(D, 'base.wav'), DUR, 84)
        a = S.mix(os.path.join(D, 'audio.m4a'), DUR, voce=os.path.join(D, 'voce.mp3'), musica=os.path.join(D, 'base.wav'), eventi=EV, music_db=-17)
        for tag in ['ig', 'tt']:
            lst = os.path.join(D, f'list_{tag}.txt'); open(lst, 'w').write(f"file 'main.mp4'\nfile 'outro_{tag}.mp4'\n")
            subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-i', a, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'copy', '-shortest', '-movflags', '+faststart',
                            os.path.join(D, f'{NAME}_{"instagram" if tag == "ig" else "tiktok"}.mp4')], check=True)
        print('ok', DUR, len(EV))
