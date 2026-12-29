"""Capodanno: oggi non apro il grafico (ven 1/1/2027 ore 10:00). Mindset, la storia Instagram resta sotto i 59 s (video intero).
Il 2/1 è sabato (mercato chiuso): «lunedì riparto». Niente «spread» (inglese) -> «il costo per entrare».
1 HOOK   NOTTE      T0   1 GENNAIO · GRAFICO CHIUSO · NON È PIGRIZIA
2 INTRO  POSTER     T14  3 MOTIVI · il terzo CONTA DI PIÙ
3 UNO    TERMINALE  T28  MERCATI CHIUSI · linea piatta · POCHI OPERATORI
4 DUE    BLUEPRINT  T45  SALTI STRANI · COSTO PER ENTRARE ↑ · MOVIMENTO FINTO
5 LOOP   NERO-ROSSO T68  il motivo VERO · È UN ALTRO
6 TRE    CREMA      T75  RIPOSARE È NEL PIANO · TUTTI I GIORNI -> PER NOIA -> ERRORI
7 FRASE  NOTTE      T97  LUNEDÌ RIPARTO · le 3 regole · BUON ANNO
8 CTA    NOTTE      T119 (commenta UNA PAROLA) · 9 INVITO T144
MUSICA: S.music_keys, music_db -20 (31/12 synth, 30/12 lofi)."""
import sys, os, math, json, subprocess
sys.path.insert(0, '/home/user/bot-telegram/contenuti/yardfx_video'); import yardfx as Y; import suoni as S
from PIL import Image, ImageDraw
D = os.path.dirname(os.path.abspath(__file__))
WORDS = json.load(open(os.path.join(D, 'words.json')))
TIKTOK = os.environ.get('TIKTOK') == '1'
G = Y.make_groups(WORDS)
T = lambda i: WORDS[i][1]
LAST_TT = 150
TT_CUT = (WORDS[LAST_TT][2] + WORDS[LAST_TT + 1][1]) / 2
VEND = (TT_CUT - 0.25) if TIKTOK else WORDS[-1][2]
KEYS = {6, 9, 13, 19, 21, 25, 31, 33, 37, 43, 44, 52, 53, 56, 60, 67, 71, 74, 76, 80, 83, 91, 96, 98, 103, 106, 109, 113, 116, 118}
CUTS = [0, T(14), T(28), T(45), T(68), T(75), T(97), T(119), T(144), VEND + 0.3]
OUT_LEN = 3.8 if TIKTOK else 2.6; DUR = CUTS[-1] + OUT_LEN
TRANS = ['zoom', 'whip', 'tear', 'whip_v', 'wipe', 'blur', 'zoom', 'wipe']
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
    img = Y.letter_rise(img, '1 GENNAIO', (CX, 330), 150, Y.GOLD, t, -0.3)
    if t > T(5):
        img = SP(img, lambda b: card(b, (200, 520, 880, 860), (22, 24, 30), (90, 90, 100)), t, T(5), enter='pop', idle='float', seed=1)
        d = ImageDraw.Draw(img)
        for i in range(9):
            x = 250 + i * 68; o = 800 - (i % 3) * 30 - i * 15; c = o - 50 if i % 2 == 0 else o + 40
            candle(d, x, o, c, min(o, c) - 25, max(o, c) + 25, 30)
        if t > T(7): img = SP(img, lambda b: Y.stamp(b, 'OGGI NON LO APRO', (CX, 960), 90, Y.RED, -6), t, T(7), enter='stamp', idle='wobble', seed=2, dur=0.3, amp=0.4)
    if t > T(10): img = SP(img, lambda b: Y.pill(ImageDraw.Draw(b), 'E NON È PIGRIZIA', (CX, 1130), Y.GOLD, 64, filled=True) or b, t, T(10), enter='pop', idle='breathe', seed=3)
    img = Y.camera(img, t, 0, punches=[0.3, T(6), T(9), T(13)], shakes=[T(7)])
    return Y.color_flash(img, t, [T(7)], Y.RED, 0.12, 0.22), True
ev(0, 'boom', 0.6); ev(0.05, 'riser', 0.3); ev(T(5), 'pop', 0.5); ev(T(7), 'stamp', 0.9); ev(T(10), 'pop_hi', 0.5)

# 2 INTRO
def s2(t):
    img = Y.poster_bg(t)
    img = SP(img, lambda b: big(b, '3 MOTIVI', (CX, 450), 170, INK), t, T(17), enter='stamp', idle='float', seed=4, dur=0.3)
    if t > T(20): img = SP(img, lambda b: title(b, [('il terzo', 'serif', 86, INK)], 680), t, T(20), enter='drop', idle='float', seed=5)
    if t > T(24): img = SP(img, lambda b: Y.stamp(b, 'CONTA DI PIÙ', (CX, 860), 110, Y.RED, -5), t, T(24), enter='stamp', idle='wobble', seed=6, dur=0.3, amp=0.4)
    img = Y.camera(img, t, CUTS[1], punches=[T(19), T(21), T(25)], shakes=[T(25)], push=0.03)
    return img, False
ev(T(14), 'click', 0.6); ev(T(17), 'stamp', 0.6); ev(T(20), 'whoosh', 0.3); ev(T(24), 'stamp', 0.8)

# 3 UNO: mercati chiusi
def s3(t):
    img = Y.term_bg(); img = Y.dust(img, t, 20, 5, Y.GOLD, 20)
    img = SP(img, lambda b: head(b, 1, 'MERCATI CHIUSI', size=78), t, T(28), enter='left', idle='float', seed=7)
    d = ImageDraw.Draw(img)
    if t > T(29):
        Y.icon(d, 'banca', 300, 500, 90, E((t - T(29)) / 0.4), Y.GOLD, 8, 11)
        if t > T(33): d.rounded_rectangle((420, 465, 700, 535), radius=35, fill=Y.RED); d.text((560, 500), 'CHIUSO', font=Y.F(Y.BIG, 48), fill=(255, 255, 255), anchor='mm')
    if t > T(34):
        a = E((t - T(34)) / 1.0); d.rounded_rectangle((150, 620, 930, 900), radius=22, fill=(22, 24, 30), outline=(80, 80, 90), width=3)
        pts = [(180 + k * 25, 760 + 6 * math.sin(k * 1.7)) for k in range(int(30 * a) + 1)]
        if len(pts) > 1: d.line(pts, fill=Y.GOLD, width=5)
        if t > T(37): d.text((CX, 660), 'L\u2019ORO SI MUOVE POCHISSIMO', font=Y.F(Y.BIG, 44), fill=Y.WHITE, anchor='mm')
    if t > T(43):
        for k in range(10):
            x = 230 + k * 70; on = k < 3
            Y.icon(d, 'persone', x, 1040, 50, 1, Y.GOLD if on else (60, 60, 70), 6, 30 + k)
        img = SP(img, lambda b: big(b, 'POCHI OPERATORI', (CX, 1170), 80, Y.GOLD), t, T(43), enter='pop', idle='float', seed=8)
    img = Y.camera(img, t, CUTS[2], punches=[T(31), T(33), T(37), T(44)], push=0.03)
    return img, True
ev(T(28), 'swipe', 0.6); ev(T(29), 'pop', 0.4); ev(T(33), 'alert', 0.5); ev(T(34), 'swoosh_up', 0.3); ev(T(43), 'pop', 0.5)

# 4 DUE: salti strani
SPK = [0, 2, -1, 1, 18, -6, 2, -20, 4, 1, 22, -3, 0, -15, 2]
def s4(t):
    img = Y.blueprint_bg(t)
    img = SP(img, lambda b: head(b, 2, 'SALTI STRANI', size=78), t, T(45), enter='left', idle='float', seed=9)
    d = ImageDraw.Draw(img)
    if t > T(49):
        a = E((t - T(49)) / 1.2); n = max(2, int(len(SPK) * a)); y = 640; pts = []
        for k in range(n): y -= SPK[k] * 6; pts.append((170 + k * 52, y))
        d.line(pts, fill=Y.ICE, width=6)
    if t > T(55):
        img = SP(img, lambda b: card(b, (160, 900, 920, 1030), (14, 22, 44), Y.RED), t, T(55), enter='rise', idle='float', seed=10)
        d = ImageDraw.Draw(img); d.text((200, 965), 'COSTO PER ENTRARE', font=Y.F(Y.BIG, 56), fill=Y.WHITE, anchor='lm')
        if t > T(59): d.text((880, 965), '↑', font=Y.F(Y.BIG, 90), fill=Y.RED, anchor='rm')
    if t > T(61): img = SP(img, lambda b: big(b, 'PAGHI DI PIÙ', (CX, 1140), 74, Y.WHITE), t, T(61), enter='pop', idle='float', seed=11)
    if t > T(65): img = SP(img, lambda b: Y.stamp(b, 'MOVIMENTO FINTO', (CX, 1300), 86, Y.RED, -4), t, T(65), enter='stamp', idle='wobble', seed=12, dur=0.3, amp=0.4)
    img = Y.camera(img, t, CUTS[3], punches=[T(52), T(53), T(56), T(60), T(67)], shakes=[T(53), T(67)], push=0.03)
    return Y.color_flash(img, t, [T(65)], Y.RED, 0.1, 0.2), True
ev(T(45), 'swipe', 0.6); ev(T(49), 'glitch', 0.4); ev(T(55), 'swoosh_up', 0.4); ev(T(59), 'alert', 0.5); ev(T(61), 'pop', 0.4); ev(T(65), 'stamp', 0.8)

# 5 LOOP
def s5(t):
    img = Y.red_silhouette_bg(t)
    img = SP(img, lambda b: title(b, [('ma il motivo', 'serif', 86, Y.WHITE), ('VERO', 'big', 140, Y.WHITE)], 640), t, T(68), enter='drop', idle='float', seed=13)
    if t > T(72): img = Y.letter_rise(img, 'È UN ALTRO', (CX, 860), 110, Y.RED, t, T(72))
    img = Y.camera(img, t, CUTS[4], punches=[T(71), T(74)], shakes=[T(74)])
    return Y.color_flash(img, t, [T(74)], Y.RED, 0.12, 0.22), True
ev(T(68), 'riser', 0.3); ev(T(71), 'pop', 0.5); ev(T(72), 'boom', 0.4)

# 6 TRE: riposare
def s6(t):
    img = Y.cream_bg()
    img = SP(img, lambda b: head(b, 3, 'RIPOSARE', dark=False, size=84), t, T(75), enter='left', idle='float', seed=14)
    if t > T(77): img = SP(img, lambda b: ImageDraw.Draw(b).text((245, 385), 'FA PARTE DEL PIANO', font=Y.F(Y.BIG, 62), fill=Y.GOLDK, anchor='lm') or b, t, T(77), enter='left', idle='float', seed=15)
    if t > T(81): img = SP(img, lambda b: card(b, (150, 520, 930, 660), (255, 255, 255), INK, 'OPERI TUTTI I GIORNI', 60, INK), t, T(81), enter='rise', idle='float', seed=16)
    if t > T(86):
        d = ImageDraw.Draw(img); d.text((CX, 720), '↓', font=Y.F(Y.BIG, 80), fill=Y.GOLDK, anchor='mm')
        img = SP(img, lambda b: card(b, (150, 780, 930, 920), (255, 244, 220), Y.GOLDK, 'OPERI PER NOIA', 66, Y.GOLDK), t, T(86), enter='rise', idle='float', seed=17)
    if t > T(92):
        d = ImageDraw.Draw(img); d.text((CX, 980), '↓', font=Y.F(Y.BIG, 80), fill=Y.RED, anchor='mm')
        img = SP(img, lambda b: Y.stamp(b, 'ERRORI', (CX, 1120), 130, Y.RED, -5), t, T(94), enter='stamp', idle='wobble', seed=18, dur=0.3, amp=0.4) if t > T(94) else img
    if t > T(83): img = SP(img, lambda b: Y.icon(ImageDraw.Draw(b), 'orologio', 880, 300, 60, 1, Y.GOLDK, 7, 19) or b, t, T(83), enter='pop', idle='wobble', seed=19)
    img = Y.camera(img, t, CUTS[5], punches=[T(76), T(80), T(83), T(91), T(96)], shakes=[T(96)], push=0.03)
    return img, False
ev(T(75), 'click', 0.6); ev(T(77), 'pop', 0.4); ev(T(81), 'swoosh_up', 0.4); ev(T(86), 'swoosh_up', 0.4); ev(T(91), 'pop', 0.4); ev(T(94), 'stamp', 0.8)

# 7 FRASE: lunedì riparto + buon anno
def s7(t):
    img = Y.night_bg(t); img = Y.dust(img, t, 70, 13, Y.GOLD, 80)
    img = SP(img, lambda b: (big(b, 'LUNEDÌ RIPARTO', (CX, 250), 92, Y.WHITE), big(b, 'CON LE MIE 3 REGOLE', (CX, 345), 56, Y.MUTE))[0] or b, t, T(97), enter='drop', idle='float', seed=20)
    rows = [('1', 'ASPETTO LA CONFERMA', T(104), Y.GOLD), ('2', 'SENZA PAURA, SENZA FRETTA', T(107), Y.GREEN), ('3', 'NIENTE CONTRO TREND', T(114), Y.ICE)]
    img = Y.summary_arrows(img, rows, t, y0=470, gap=140)
    if t > T(117): img = Y.letter_rise(img, 'BUON ANNO', (CX, 1060), 150, Y.GOLD, t, T(117))
    img = Y.camera(img, t, CUTS[6], punches=[T(98), T(106), T(113), T(116), T(118)], push=0.03)
    return Y.color_flash(img, t, [T(117)], Y.GOLD, 0.12, 0.25), True
ev(T(97), 'whoosh', 0.4); ev(T(104), 'swipe', 0.35); ev(T(107), 'swipe', 0.35); ev(T(114), 'swipe', 0.35); ev(T(117), 'boom', 0.5); ev(T(117) + 0.05, 'trin', 0.7)

# 8 CTA
CTA_T = [T(125), T(126), T(130), T(139)]
def s8(t):
    img = Y.night_bg(t); img = Y.dust(img, t, 50, 17, Y.GOLD, 55)
    img = SP(img, lambda b: title(b, [('se ti è stato', 'serif', 80, Y.WHITE), ('UTILE', 'big', 110, Y.GOLD)], 230), t, T(119), enter='drop', idle='float', seed=46)
    if t > T(124): img = SP(img, lambda b: Y.pill(ImageDraw.Draw(b), 'SALVALO', (CX, 345), Y.GOLD, 46, filled=True) or b, t, T(124), enter='stamp', idle='breathe', seed=47, dur=0.3)
    img = Y.cta_four(img, t, CTA_T, 'UNA PAROLA', y0=560)
    return Y.camera(img, t, CUTS[7], punches=[T(124)] + CTA_T, push=0.03), True
ev(T(119), 'pop'); ev(T(123), 'pop_hi', 0.5); ev(T(124), 'stamp', 0.6); ev(CTA_T[0], 'pop'); ev(CTA_T[1], 'pop_hi'); ev(CTA_T[1] + 0.05, 'bubble', 0.6); ev(CTA_T[2], 'bubble'); ev(CTA_T[3], 'swoosh_up'); ev(CTA_T[3] + 0.1, 'coin')

# 9 INVITO IN PRIVATO
def bubble_icon(d, cx, cy, s, col):
    d.rounded_rectangle((cx - s, cy - s * 0.7, cx + s, cy + s * 0.55), radius=int(s * 0.35), outline=col, width=10)
    d.polygon([(cx - s * 0.45, cy + s * 0.5), (cx - s * 0.75, cy + s * 0.95), (cx - s * 0.1, cy + s * 0.5)], fill=col)
    for k in (-1, 0, 1): d.ellipse((cx + k * s * 0.45 - 12, cy - 12 - s * 0.08, cx + k * s * 0.45 + 12, cy + 12 - s * 0.08), fill=col)
def link_icon(d, cx, cy, s, col):
    for dx in (-0.35, 0.35): d.rounded_rectangle((cx + dx * s - s * 0.45, cy - s * 0.22, cx + dx * s + s * 0.45, cy + s * 0.22), radius=int(s * 0.22), outline=col, width=10)
def s10(t):
    img = Y.night_bg(t); img = Y.light_beams(img, t); img = Y.dust(img, t, 40, 23, Y.GOLD, 45)
    img = SP(img, lambda b: title(b, [('se vuoi più', 'serif', 76, Y.WHITE), ('INFORMAZIONI', 'big', 104, Y.GOLD)], 330), t, T(144), enter='drop', idle='float', seed=34)
    if t > T(148):
        img = SP(img, lambda b: bubble_icon(ImageDraw.Draw(b), CX, 620, 130, Y.WHITE) or b, t, T(148), enter='pop', idle='float', seed=35)
        img = SP(img, lambda b: big(b, 'SCRIVIMI IN PRIVATO', (CX, 860), 76, Y.WHITE), t, T(148) + 0.1, enter='stamp', idle='breathe', seed=36, dur=0.3)
    if not TIKTOK and t > T(151):
        img = SP(img, lambda b: title(b, [('o', 'serif', 70, Y.WHITE)], 1010), t, T(151), enter='pop', idle='float', seed=37)
        img = SP(img, lambda b: link_icon(ImageDraw.Draw(b), CX, 1160, 120, Y.GOLD) or b, t, T(154), enter='pop', idle='float', seed=38)
        img = SP(img, lambda b: big(b, 'CLICCA IL LINK IN BIO', (CX, 1330), 76, Y.GOLD), t, T(152), enter='stamp', idle='breathe', seed=39, dur=0.3)
    img = Y.camera(img, t, CUTS[8], punches=[T(147), T(148), T(154)], push=0.03)
    return Y.color_flash(img, t, [T(148)], Y.GOLD, 0.1, 0.2), True
ev(T(144), 'pop'); ev(T(147), 'pop_hi', 0.5); ev(T(148), 'bubble'); ev(T(148) + 0.1, 'stamp', 0.6)
if not TIKTOK: ev(T(151), 'pop', 0.5); ev(T(154), 'click', 0.7); ev(T(152), 'stamp', 0.6)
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

SC = [s1, s2, s3, s4, s5, s6, s7, s8, s10]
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
NAME = 'yardfx_capodanno_1gen'
if __name__ == '__main__':
    m = sys.argv[1]; tag = 'tt' if TIKTOK else 'ig'
    if m == 'preview':
        Y.contact_sheet(frame, [float(x) for x in sys.argv[2:]], os.path.join(D, 'preview.png'), w=int(os.environ.get('PW','180')))
    elif m == 'main':
        enc(os.path.join(D, 'main.mp4'), 0, int(CUTS[8] * Y.FPS))
    elif m == 'tail':
        enc(os.path.join(D, f'tail_{tag}.mp4'), int(CUTS[8] * Y.FPS), int(DUR * Y.FPS))
    elif m == 'mix':
        S.music_keys(os.path.join(D, f'base_{tag}.wav'), DUR)
        v = os.path.join(D, 'voce.mp3')
        if TIKTOK:
            v = os.path.join(D, 'voce_tt.wav'); Y.cut_voice(os.path.join(D, 'voce.mp3'), WORDS, LAST_TT, v)
        a = S.mix(os.path.join(D, f'audio_{tag}.m4a'), DUR, voce=v, musica=os.path.join(D, f'base_{tag}.wav'), eventi=EV, music_db=-20)
        lst = os.path.join(D, f'list_{tag}.txt'); open(lst, 'w').write(f"file 'main.mp4'\nfile 'tail_{tag}.mp4'\n")
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-i', a, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'copy', '-shortest', '-movflags', '+faststart',
                        os.path.join(D, f'{NAME}_{"tiktok" if TIKTOK else "instagram"}.mp4')], check=True)
        print('ok', DUR, len(EV))
