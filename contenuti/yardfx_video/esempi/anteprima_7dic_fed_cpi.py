"""Anteprima settimana 7-11 dicembre 2026 (lun 7/12): FED mercoledì 20:00, CPI giovedì 14:30. Struttura in 8 pezzi.
Prezzo: l'oro ha chiuso venerdì 4/12 vicino ai 3.800 (spot ~3.782-3.795 dopo l'NFP negativo). Livelli: resistenza 3.800, supporto 3.700.
Base nuova S.music_synth (synthwave). Transizioni: carta strappata, zoom, whip, blur, tendina.
1 HOOK   NOTTE        T0   MERCOLEDÌ la FED · GIOVEDÌ il CPI · 3.800 luminoso
2 INTRO  POSTER SCURO T13  linea del tempo LUN-VEN con MER e GIO accesi · cosa GUARDARE · giorno per giorno
3 CORPO  TERMINALE    T22  scheda calendario in prospettiva, lente sulla riga FED 20:00 · RIALZO DEI TASSI
4 LOOP   NERO-ROSSO   T35  il giorno più PERICOLOSO · GIOVEDÌ che sale lettera per lettera
5 CORPO  PROGETTO     T42  14:30 · INFLAZIONE CPI · termometro che sale · PIÙ ALTO DELLE ATTESE -> moneta ORO che scende · DI SOLITO
6 LOOP   RAGGI BLU    T58  TRE STRADE
7 CORPO  TERMINALE    T64  grafico con 3.800 e 3.700 + tre frecce: SALIRE / LATERALE / SCENDERE
8 CTA    NOTTE        T88  4 paletti (SOPRA/SOTTO)"""
import sys, os, math, json, random
sys.path.insert(0, '/home/user/bot-telegram/contenuti/yardfx_video'); import yardfx as Y; import suoni as S
from PIL import Image, ImageDraw, ImageFilter
D = os.path.dirname(os.path.abspath(__file__))
WORDS = json.load(open(os.path.join(D, 'words.json')))
for i, s in [(12, '3.800.'), (65, '3.800,'), (73, '3.700'), (75, '3.800'), (81, '3.700,')]: WORDS[i][0] = s
G = Y.make_groups(WORDS)
T = lambda i: WORDS[i][1]
VEND = WORDS[-1][2]
KEYS = {2, 6, 12, 16, 19, 24, 26, 32, 34, 39, 41, 44, 47, 51, 55, 57, 61, 62, 65, 67, 71, 75, 79, 81, 83, 87, 92, 93, 97, 99, 101, 103}
CUTS = [0, T(13), T(22), T(35), T(42), T(58), T(64), T(88), VEND + 0.3]
OUT_LEN = 4.2; DUR = CUTS[-1] + OUT_LEN
TRANS = ['tear', 'zoom', 'whip', 'blur', 'wipe', 'whip_v', 'zoom']
TD = 0.4; TIKTOK = os.environ.get('TIKTOK') == '1'
EV = []
def ev(t, n, g=1.0): EV.append((round(t, 3), n, g))
SP = Y.sprite; CX = Y.SAFE_CX; CH = Y.CHALK
def big(b, s, xy, size, col, font=Y.BIG): ImageDraw.Draw(b).text(xy, s, font=Y.F(font, size), fill=col, anchor='mm')
def title(b, parts, y): Y.mixed_title(ImageDraw.Draw(b), parts, y, cx=CX)
PRICE = (3790.0, 1.7)

def s1(t):
    img = Y.night_bg(t); img = Y.light_beams(img, t); img = Y.dust(img, t, 45, 3, Y.GOLD, 45)
    img = Y.spotlight(img, CX + 50 * math.sin(t * 1.3), 80, 1000, 600, 55)
    img = SP(img, lambda b: title(b, [('MERCOLEDÌ', 'big', 110, Y.WHITE), ('la', 'serif', 80, Y.MUTE), ('FED', 'big', 120, Y.GOLD)], 420), t, -0.4, enter='drop', idle='float', seed=1)
    img = SP(img, lambda b: title(b, [('GIOVEDÌ', 'big', 110, Y.WHITE), ('il', 'serif', 80, Y.MUTE), ('CPI', 'big', 120, Y.RED)], 620), t, T(4), enter='left', idle='float', seed=2)
    if t > T(8): img = Y.blur_in(img, lambda b: title(b, [("e l'oro è vicino ai", 'serif', 76, Y.WHITE)], 830), t, T(8), 0.3, 'float', 3)
    if t > T(12):
        img = Y.pulse_rings(img, CX, 1040, t - T(12), Y.GOLD, 1.3, 3, 420)
        img = SP(img, lambda b: Y.number_roll(b, '3.800', (CX, 1040), 230, Y.GOLD, t, T(12), 0.6), t, T(12), enter='stamp', idle='breathe', seed=4, dur=0.3)
    img = Y.camera(img, t, 0, punches=[T(2), T(6), T(12) + 0.6], shakes=[T(12) + 0.6])
    img = Y.color_flash(img, t, [T(12) + 0.6], Y.GOLD, 0.15, 0.3)
    return Y.color_flash(img, t, [T(6)], Y.RED, 0.12, 0.25), True
ev(0, 'boom', 0.7); ev(0.05, 'whoosh', 0.6); ev(T(2), 'pop'); ev(T(4), 'swipe', 0.6); ev(T(6), 'pop_hi'); ev(T(8), 'swoosh_up', 0.4); [ev(T(12) + k * 0.07, 'tick', 0.5) for k in range(8)]; ev(T(12) + 0.6, 'ding', 0.7)

DAYS = [('LUN', '7', ''), ('MAR', '8', ''), ('MER', '9', 'FED'), ('GIO', '10', 'CPI'), ('VEN', '11', '')]
def s2(t):
    img = Y.poster_bg(t, dark=True)
    img = SP(img, lambda b: title(b, [('cosa', 'serif', 100, Y.WHITE), ('GUARDARE', 'big', 130, Y.GOLD)], 420), t, T(15), enter='drop', idle='float', seed=5)
    act = 2 if t < T(19) + 0.4 else 3
    img = SP(img, lambda b: Y.timeline_nodes(b, [(g, n, tag if t > T(19) else '') for g, n, tag in DAYS], 760, act, t, T(13), x0=150, x1=880), t, T(13), enter='none', idle='float', seed=6, amp=0.3)
    img = SP(img, lambda b: title(b, [('giorno per', 'serif', 80, Y.WHITE), ('GIORNO', 'big', 110, Y.WHITE)], 1080), t, T(19), enter='rise', idle='float', seed=7)
    img = Y.camera(img, t, CUTS[1], punches=[T(16), T(19), T(21)], shakes=[T(21)])
    return Y.color_flash(img, t, [T(19)], Y.GOLD, 0.12, 0.25), True
ev(CUTS[1], 'swipe', 0.7); [ev(T(13) + 0.1 + k * 0.12, 'tick', 0.4) for k in range(5)]; ev(T(15), 'pop'); ev(T(19), 'ding', 0.6); ev(T(21), 'pop_hi', 0.5)

ROWS = [('MER 9', '20:00', 'FED: decisione tassi'), ('GIO 10', '14:30', 'Inflazione CPI')]
QUAD = [(90, 560), (990, 610), (1000, 1020), (80, 990)]
def s3(t):
    img = Y.term_bg(); img = Y.light_sweep(img, t + 1.3, 3.4, 200, 30); img = Y.dust(img, t, 25, 11, Y.ICE, 30)
    Y.price_widget(ImageDraw.Draw(img), *PRICE)
    img = SP(img, lambda b: title(b, [('MERCOLEDÌ', 'big', 120, Y.WHITE), ('alle', 'serif', 80, Y.MUTE), ('20', 'big', 120, Y.GOLD)], 380), t, T(22), enter='drop', idle='float', seed=8)
    rows = [[(g, Y.GOLD), (h, Y.WHITE), n] for g, h, n in ROWS]
    card = Y.ui_card(rows, ['', '', ''], '', 900, highlight=0 if t > T(26) else None, col_w=[190, 160, 550])
    q = Y.card_flip_quad(QUAD, t, CUTS[2]); img = Y.perspective(img, card, q)
    if t > T(26):
        ry = card.info['row_y'][0]; rh = card.info['rh']
        pts = [Y.map_point(card, q, x, y) for x, y in [(40, ry + 8), (860, ry + 8), (860, ry + rh - 8), (40, ry + rh - 8)]]
        xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
        img = Y.zoom_callout(img, (min(xs), min(ys), max(xs), max(ys)), (CX, 1180), 1.05, (t - T(26)) / 0.4)
    if t > T(32): img = SP(img, lambda b: Y.key_box(ImageDraw.Draw(b), 'RIALZO DEI TASSI', (CX, 1380), 66, Y.ease((t - T(32)) / 0.35)), t, T(32), enter='pop', idle='breathe', seed=9)
    img = Y.camera(img, t, CUTS[2], punches=[T(24), T(26), T(32)], shakes=[T(32)])
    return Y.color_flash(img, t, [T(32)], Y.GOLD, 0.13, 0.28), True
ev(CUTS[2], 'swipe'); ev(CUTS[2] + 0.05, 'whoosh', 0.6); ev(T(22), 'pop'); ev(T(24), 'ding', 0.5); ev(T(26), 'click', 0.8); ev(T(26) + 0.05, 'pop_hi', 0.6); ev(T(30), 'swoosh_up', 0.4); ev(T(32), 'stamp', 0.6)

def s4(t):
    img = Y.red_silhouette_bg(t)
    img = SP(img, lambda b: title(b, [('ma il giorno più', 'serif', 80, Y.WHITE)], 520), t, T(35), enter='drop', idle='float', seed=10)
    img = SP(img, lambda b: Y.stamp(b, 'PERICOLOSO', (CX, 680), 120, Y.RED, -5), t, T(39), enter='stamp', idle='wobble', seed=11, dur=0.3, amp=0.4)
    img = Y.letter_rise(img, 'GIOVEDÌ', (CX, 960), 190, Y.WHITE, t, T(41))
    img = Y.camera(img, t, CUTS[3], punches=[T(39), T(41)], shakes=[T(39)])
    return Y.color_flash(img, t, [T(39)], Y.RED, 0.16, 0.3), True
ev(CUTS[3], 'boom', 0.6); ev(T(35), 'riser', 0.4); ev(T(39), 'stamp'); ev(T(39) + 0.05, 'glitch', 0.5); ev(T(41), 'swoosh_up', 0.5)

def s5(t):
    img = Y.blueprint_bg(t); img = Y.dust(img, t, 30, 7, (150, 190, 240), 35)
    img = SP(img, lambda b: title(b, [('GIOVEDÌ', 'big', 110, CH), ('alle', 'serif', 76, CH), ('14:30', 'big', 120, Y.GOLD)], 330), t, T(42), enter='drop', idle='float', seed=12)
    img = SP(img, lambda b: title(b, [("l'inflazione", 'serif', 80, CH), ('CPI', 'big', 130, Y.RED)], 500), t, T(46), enter='left', idle='float', seed=13)
    d = ImageDraw.Draw(img)
    if t > T(48):
        a = Y.ease((t - T(48)) / 0.4); x = 300; y0, y1 = 620, 1080
        d.rounded_rectangle((x - 34, y0, x + 34, y1), radius=34, outline=CH, width=6); d.ellipse((x - 62, y1 - 30, x + 62, y1 + 94), outline=CH, width=6)
        lvl = y1 - (y1 - y0 - 40) * Y.ease((t - T(51)) / 0.8) * 0.85 if t > T(51) else y1 - 60
        d.rounded_rectangle((x - 18, lvl, x + 18, y1 + 10), radius=18, fill=Y.RED); d.ellipse((x - 46, y1 - 14, x + 46, y1 + 78), fill=Y.RED)
    if t > T(51): d.text((620, 700), 'PIÙ ALTO', font=Y.F(Y.BIG, 74), fill=Y.RED, anchor='mm'); d.text((620, 780), 'DELLE ATTESE', font=Y.F(Y.COND, 50), fill=CH, anchor='mm')
    if t > T(56):
        Y.arrow(d, 620, 830, 620, 920, Y.ease((t - T(56)) / 0.4), Y.RED, 7, 3)
        yy = 990 + 30 * Y.ease((t - T(56)) / 0.8); Y.gold_coin(d, 620, yy, 62)
        d.text((620, 1130), "PESA SULL'ORO", font=Y.F(Y.BIG, 60), fill=Y.GOLD, anchor='mm')
    img = SP(img, lambda b: Y.stamp(b, 'DI SOLITO', (CX, 1340), 70, Y.GOLD, -4), t, T(54), enter='stamp', idle='wobble', seed=14, dur=0.3, amp=0.4)
    img = Y.camera(img, t, CUTS[4], punches=[T(44), T(47), T(51), T(54), T(57)], shakes=[T(57)])
    return Y.color_flash(img, t, [T(47), T(57)], Y.RED, 0.12, 0.25), True
ev(CUTS[4], 'whoosh', 0.7); ev(T(42), 'pop'); ev(T(44), 'ding', 0.5); ev(T(46), 'swipe', 0.5); ev(T(48), 'click', 0.5); ev(T(51), 'riser', 0.3); ev(T(51) + 0.3, 'alert', 0.5); ev(T(54), 'stamp', 0.6); ev(T(56), 'swoosh_up', 0.4); ev(T(57), 'boom', 0.5)

def s6(t):
    img = Y.sunburst_bg(t, col=(20, 50, 120), col2=(8, 14, 34)); img = Y.dust(img, t, 40, 5, Y.ICE, 40)
    img = Y.pulse_rings(img, CX, 760, t, Y.GOLD, 1.3, 3, 380)
    img = SP(img, lambda b: Y.glow_text(b, '3', (CX, 740), 360, Y.GOLD, (130, 90, 20)), t, T(61), enter='stamp', idle='breathe', seed=15, dur=0.3)
    img = SP(img, lambda b: big(b, 'STRADE', (CX, 1000), 140, Y.WHITE), t, T(62), enter='pop', idle='float', seed=16)
    img = SP(img, lambda b: title(b, [('possibili', 'serif', 80, Y.WHITE)], 1150), t, T(63), enter='rise', idle='float', seed=17)
    img = Y.camera(img, t, CUTS[5], punches=[T(61), T(62)], shakes=[T(61)])
    return Y.color_flash(img, t, [T(61)], Y.GOLD, 0.15, 0.3), True
ev(CUTS[5], 'swoosh_up', 0.6); ev(T(61), 'boom', 0.6); ev(T(62), 'pop'); ev(T(63), 'pop_hi', 0.5)

def _cs():
    r = random.Random(4); cs = []; p = 3640
    for v in [3655, 3672, 3660, 3690, 3705, 3698, 3720, 3741, 3733, 3756, 3768, 3760, 3778, 3790]:
        o = p; c = v + r.uniform(-2, 2); h = max(o, c) + r.uniform(3, 9); l = min(o, c) - r.uniform(3, 9)
        cs.append({'o': o, 'h': h, 'l': l, 'c': c, 'g': c > o}); p = c
    return cs
CS = _cs()
def s7(t):
    img = Y.term_bg(); img = Y.light_sweep(img, t + 0.7, 3.2, 200, 30)
    Y.price_widget(ImageDraw.Draw(img), *PRICE)
    lv = [(3800, '3.800', Y.RED), (3700, '3.700', Y.GOLD)]
    def chart(b):
        Y.candles_chart(b, CS, (110, 470, 560, 1250), 3620, 3880, 1, levels=lv); return b
    img = SP(img, chart, t, T(64), enter='rise', idle='float', seed=18, amp=0.3)
    d = ImageDraw.Draw(img); sx, sy = 560, 1250 - (3790 - 3620) / 260 * 780
    paths = []
    if t > T(64): paths.append(((880, 520), 'SALIRE', Y.GREEN))
    if t > T(72): paths.append(((880, sy + 10), 'LATERALE', (170, 172, 180)))
    if t > T(80): paths.append(((880, 1180), 'SCENDERE', Y.RED))
    t0s = [T(64), T(72), T(80)]
    for k, (end, lab, col) in enumerate(paths):
        a = Y.ease((t - t0s[k]) / 0.6); Y.dashed_arrow(d, sx, sy, sx + (end[0] - sx) * a, sy + (end[1] - sy) * a, 1, col, 5, 16)
        if a >= 1: f = Y.F(Y.COND, 40); tw = d.textlength(lab, font=f); d.rounded_rectangle((end[0] - tw - 30, end[1] - 50, end[0] + 4, end[1] - 6), radius=8, fill=Y.CARD, outline=col, width=2); d.text((end[0] - 13, end[1] - 28), lab, font=f, fill=col, anchor='rm')
    if t > T(64): img = SP(img, lambda b: title(b, [('sopra', 'serif', 60, Y.MUTE), ('3.800', 'big', 80, Y.GREEN)], 380), t, T(64), enter='drop', idle='float', seed=19) if t < T(72) else img
    if T(72) <= t < T(80): img = SP(img, lambda b: title(b, [('tra 3.700 e 3.800', 'big', 70, Y.WHITE)], 380), t, T(72), enter='drop', idle='float', seed=20)
    if t >= T(80): img = SP(img, lambda b: title(b, [('sotto', 'serif', 60, Y.MUTE), ('3.700', 'big', 80, Y.RED)], 380), t, T(80), enter='drop', idle='float', seed=21)
    img = Y.camera(img, t, CUTS[6], punches=[T(65), T(71), T(73), T(79), T(81), T(87)], shakes=[T(87)])
    img = Y.color_flash(img, t, [T(71)], Y.GREEN, 0.12, 0.25)
    return Y.color_flash(img, t, [T(87)], Y.RED, 0.12, 0.25), True
ev(CUTS[6], 'swipe'); [ev(CUTS[6] + k * 0.06, 'tick', 0.3) for k in range(10)]; ev(T(64), 'swoosh_up', 0.5); ev(T(67), 'click', 0.5); ev(T(71), 'ding', 0.6); ev(T(72), 'whoosh', 0.5); ev(T(79), 'pop', 0.5)
ev(T(80), 'swipe', 0.5); ev(T(83), 'click', 0.5); ev(T(87), 'alert', 0.5)

CTA_T = [T(93), T(96), T(98), T(103)]
def s8(t):
    img = Y.night_bg(t); img = Y.dust(img, t, 50, 17, Y.GOLD, 55)
    img = SP(img, lambda b: title(b, [('se ti è stata', 'serif', 90, Y.WHITE), ('UTILE', 'big', 110, Y.GOLD)], 420), t, CUTS[7], enter='drop', idle='float', seed=33)
    img = Y.cta_four(img, t, CTA_T, 'SOPRA/SOTTO', y0=640)
    return Y.camera(img, t, CUTS[7], punches=CTA_T, push=0.03), True
ev(CUTS[7], 'swoosh_up'); ev(T(92), 'pop'); ev(CTA_T[0], 'pop'); ev(CTA_T[1], 'pop_hi'); ev(CTA_T[1] + 0.05, 'bubble', 0.6); ev(CTA_T[2], 'bubble'); ev(T(99), 'pop', 0.5); ev(T(101), 'pop', 0.5); ev(CTA_T[3], 'swoosh_up'); ev(CTA_T[3] + 0.1, 'coin')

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
NAME = 'yardfx_anteprima_7dic'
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
        S.music_synth(os.path.join(D, 'base.wav'), DUR, 100)
        a = S.mix(os.path.join(D, 'audio.m4a'), DUR, voce=os.path.join(D, 'voce.mp3'), musica=os.path.join(D, 'base.wav'), eventi=EV, music_db=-17)
        for tag in ['ig', 'tt']:
            lst = os.path.join(D, f'list_{tag}.txt'); open(lst, 'w').write(f"file 'main.mp4'\nfile 'outro_{tag}.mp4'\n")
            subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-i', a, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'copy', '-shortest', '-movflags', '+faststart',
                            os.path.join(D, f'{NAME}_{"instagram" if tag == "ig" else "tiktok"}.mp4')], check=True)
        print('ok', DUR, len(EV))
