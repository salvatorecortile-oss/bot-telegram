"""Recap 30 novembre - 4 dicembre 2026 (sab 5/12) — PRIMO VIDEO CON LA STRUTTURA IN 8 PEZZI (REGOLE_VIDEO_FINO_ALLA_FINE.md).
Numeri dal report ufficiale YardFX Elite: 8 operazioni, 3 vinte, 3 perse, 2 BE, win rate 50%, -197 pips. Lunedì 0 operazioni, venerdì fuori dall'NFP
(da Salvatore e dalla cronologia MT5: le operazioni di venerdì sono tutte prima delle 14:30). Novembre: 4 settimane positive su 4 (recap del 28/11).
1 HOOK        ROSSO     T0   -197 PIPS già nel primo fotogramma · questa SETTIMANA · timbro IN NEGATIVO
2 INTRO       POSTER    T9   ti faccio vedere TUTTO · anche gli STOP (barrato rosso) · e cosa ho IMPARATO (a mano)
3 CORPO       TERMINALE T20  8 caselle: 3 verdi VINTE, 3 rosse PERSE, 2 grigie IN PARI
4 LOOP        NOTTE     T31  la scelta più IMPORTANTE · punto di domanda che pulsa · VENERDÌ
5 CORPO       PROGETTO  T39  giorni LUN-VEN: LUN «0» con linea a zig-zag SENZA DIREZIONE · VEN «NFP» con timbro FUORI DALLA NEWS
6 LOOP        RAGGI     T59  c'è una cosa che CONTA DI PIÙ · -197 che si spegne
7 CORPO       QUADERNO  T70  le 4 settimane di novembre disegnate con la spunta verde + questa in rosso · CAPITA A TUTTI · fa parte del TRADING
8 CTA         NOTTE     T95  se ti è stata UTILE + 4 paletti (commenta VERDE/ROSSO) · outro
Base: music_minimal (riflessiva). Transizioni: blur, whip_v, tendina, zoom, carta strappata, blur, whip. Zona sicura TikTok."""
import sys, os, math, json, random
sys.path.insert(0, '/home/user/bot-telegram/contenuti/yardfx_video'); import yardfx as Y; import suoni as S
from PIL import Image, ImageDraw, ImageFilter
D = os.path.dirname(os.path.abspath(__file__))
WORDS = json.load(open(os.path.join(D, 'words.json')))
for i, s in [(1, '197'), (69, '197.')]: pass
G = Y.make_groups(WORDS)
T = lambda i: WORDS[i][1]
VEND = WORDS[-1][2]
KEYS = {1, 4, 8, 12, 15, 19, 20, 23, 25, 30, 35, 38, 40, 45, 49, 52, 56, 58, 64, 69, 76, 80, 82, 84, 88, 90, 94, 99, 100, 104, 106, 108, 115}
CUTS = [0, T(9), T(20), T(31), T(39), T(59), T(70), T(95), VEND + 0.3]
OUT_LEN = 4.2; DUR = CUTS[-1] + OUT_LEN
TRANS = ['blur', 'whip_v', 'wipe', 'zoom', 'tear', 'blur', 'whip']
TD = 0.4; TIKTOK = os.environ.get('TIKTOK') == '1'
EV = []
def ev(t, n, g=1.0): EV.append((round(t, 3), n, g))
SP = Y.sprite; CX = Y.SAFE_CX; CH = Y.CHALK
def big(b, s, xy, size, col, font=Y.BIG): ImageDraw.Draw(b).text(xy, s, font=Y.F(font, size), fill=col, anchor='mm')
def title(b, parts, y): Y.mixed_title(ImageDraw.Draw(b), parts, y, cx=CX)

# 1 HOOK
def s1(t):
    img = Y.red_silhouette_bg(t)
    img = Y.pulse_rings(img, CX, 620, t, Y.RED, 1.6, 3, 460)
    img = SP(img, lambda b: Y.glow_text(b, '-197', (CX, 600), 300, Y.RED, (120, 20, 20)), t, -0.4, enter='stamp', idle='breathe', seed=1, dur=0.3)
    img = SP(img, lambda b: big(b, 'PIPS', (CX, 820), 140, Y.WHITE), t, -0.3, enter='pop', idle='float', seed=2)
    img = Y.blur_in(img, lambda b: title(b, [('questa', 'serif', 90, Y.WHITE), ('SETTIMANA', 'big', 110, Y.WHITE)], 1060), t, T(3), 0.3, 'float', 3)
    img = SP(img, lambda b: Y.stamp(b, 'IN NEGATIVO', (CX, 1260), 110, Y.RED, -5), t, T(8), enter='stamp', idle='wobble', seed=4, dur=0.3, amp=0.4)
    img = Y.camera(img, t, 0, punches=[T(1), T(4), T(8)], shakes=[T(8)])
    return Y.color_flash(img, t, [T(8)], Y.RED, 0.16, 0.3), True
ev(0, 'boom', 0.8); ev(0.05, 'stamp', 0.6); ev(T(3), 'swoosh_up', 0.4); ev(T(4), 'pop'); ev(T(8), 'stamp'); ev(T(8) + 0.05, 'glitch', 0.5)

# 2 INTRO
def s2(t):
    img = Y.poster_bg(t)
    img = Y.blur_in(img, lambda b: title(b, [('ti faccio vedere', 'serif', 90, Y.INK)], 420), t, T(9), 0.3, 'float', 5)
    img = SP(img, lambda b: big(b, 'TUTTO', (CX, 610), 230, Y.INK), t, T(12), enter='stamp', idle='breathe', seed=6, dur=0.3)
    img = SP(img, lambda b: title(b, [('anche gli', 'serif', 80, Y.INK), ('STOP', 'big', 130, Y.RED)], 880), t, T(13), enter='left', idle='float', seed=7)
    d = ImageDraw.Draw(img)
    if t > T(17): Y.hand(d, 'e cosa ho imparato', (CX, 1080), 90, Y.GOLDK, Y.ease((t - T(17)) / 0.8)); Y.stroke(d, [(250, 1130), (760, 1120)], Y.ease((t - T(19)) / 0.4), Y.GOLDK, 6, seed=8)
    img = Y.camera(img, t, CUTS[1], punches=[T(12), T(15), T(19)], shakes=[T(15)], push=0.04)
    return Y.color_flash(img, t, [T(15)], Y.RED, 0.12, 0.25), False
ev(CUTS[1], 'whoosh', 0.6); ev(T(9), 'swoosh_up', 0.4); ev(T(12), 'boom', 0.6); ev(T(13), 'swipe', 0.5); ev(T(15), 'stamp', 0.6); ev(T(17), 'click', 0.5); ev(T(19), 'ding', 0.6)

# 3 CORPO: 8 operazioni
def s3(t):
    img = Y.term_bg(); img = Y.light_sweep(img, t, 3.2, 200, 35); img = Y.dust(img, t, 30, 7, Y.ICE, 30)
    img = SP(img, lambda b: title(b, [('8', 'big', 140, Y.GOLD), ('operazioni', 'serif', 90, Y.WHITE)], 420), t, T(20), enter='drop', idle='float', seed=9)
    d = ImageDraw.Draw(img); cs, g = 150, 22; x0 = CX - (4 * cs + 3 * g) / 2
    for i in range(8):
        r, c = divmod(i, 4); x = x0 + c * (cs + g); y = 560 + r * (cs + g)
        col = (52, 54, 62); t0 = None
        if i < 3: t0 = T(22) + i * 0.12; cc = Y.GREEN
        elif i < 6: t0 = T(24) + (i - 3) * 0.12; cc = Y.RED
        else: t0 = T(27) + (i - 6) * 0.12; cc = (160, 162, 170)
        a = Y.ease((t - T(20) - i * 0.04) / 0.3)
        if a <= 0: continue
        if t > t0: col = cc
        s = cs * (0.6 + 0.4 * a); cx_, cy_ = x + cs / 2, y + cs / 2
        d.rounded_rectangle((cx_ - s / 2, cy_ - s / 2, cx_ + s / 2, cy_ + s / 2), radius=18, fill=col)
    if t > T(23): d.text((x0 + 10, 1000), '3 VINTE', font=Y.F(Y.BIG, 66), fill=Y.GREEN, anchor='lm')
    if t > T(25): d.text((x0 + 10, 1090), '3 PERSE', font=Y.F(Y.BIG, 66), fill=Y.RED, anchor='lm')
    if t > T(28): d.text((x0 + 10, 1180), '2 IN PARI', font=Y.F(Y.BIG, 66), fill=(190, 192, 200), anchor='lm')
    img = Y.camera(img, t, CUTS[2], punches=[T(20), T(23), T(25), T(28)], shakes=[T(25)])
    img = Y.color_flash(img, t, [T(23)], Y.GREEN, 0.12, 0.25)
    return Y.color_flash(img, t, [T(25)], Y.RED, 0.12, 0.25), True
ev(CUTS[2], 'swipe'); ev(T(20), 'pop'); [ev(T(20) + k * 0.04, 'tick', 0.3) for k in range(8)]; [ev(T(22) + k * 0.12, 'pop_hi', 0.5) for k in range(3)]; ev(T(23), 'ding', 0.6)
[ev(T(24) + k * 0.12, 'pop', 0.5) for k in range(3)]; ev(T(25), 'alert', 0.5); [ev(T(27) + k * 0.12, 'click', 0.5) for k in range(2)]

# 4 LOOP
def s4(t):
    img = Y.night_bg(t); img = Y.light_beams(img, t); img = Y.dust(img, t, 45, 3, Y.GOLD, 45)
    img = Y.spotlight(img, CX + 50 * math.sin(t * 1.3), 80, 1000, 600, 55)
    img = SP(img, lambda b: title(b, [('ma la scelta più', 'serif', 80, Y.WHITE)], 380), t, T(31), enter='drop', idle='float', seed=10)
    img = SP(img, lambda b: big(b, 'IMPORTANTE', (CX, 520), 130, Y.GOLD), t, T(35), enter='pop', idle='breathe', seed=11)
    img = Y.pulse_rings(img, CX, 800, t, Y.GOLD, 1.2, 3, 260)
    img = Y.glow_text(img, '?', (CX, 800), int(260 + 20 * math.sin(t * 5)), Y.WHITE, (120, 100, 60))
    img = SP(img, lambda b: Y.key_box(ImageDraw.Draw(b), 'VENERDÌ', (CX, 1100), 90, Y.ease((t - T(38)) / 0.35)), t, T(38), enter='stamp', idle='breathe', seed=12, dur=0.3)
    img = Y.camera(img, t, CUTS[3], punches=[T(35), T(38)], shakes=[T(38)])
    return Y.color_flash(img, t, [T(38)], Y.GOLD, 0.15, 0.3), True
ev(CUTS[3], 'whoosh', 0.7); ev(T(31), 'riser', 0.4); ev(T(35), 'pop'); ev(T(37), 'tick', 0.5); ev(T(38), 'stamp', 0.7); ev(T(38) + 0.05, 'ding', 0.6)

# 5 CORPO: lunedì e venerdì
DAYS = ['LUN', 'MAR', 'MER', 'GIO', 'VEN']
def s5(t):
    img = Y.blueprint_bg(t); d = ImageDraw.Draw(img); w, g = 140, 16; x0 = CX - (5 * w + 4 * g) / 2
    for i, dd in enumerate(DAYS):
        a = Y.ease((t - T(39) - i * 0.06) / 0.3)
        if a <= 0: continue
        x = x0 + i * (w + g); hot = (i == 0 and t < T(50)) or (i == 4 and t >= T(50))
        col = Y.GOLD if hot else (20, 50, 96)
        d.rounded_rectangle((x, 300, x + w, 370), radius=12, fill=col, outline=CH, width=2)
        d.text((x + w / 2, 335), dd, font=Y.F(Y.COND, 44), fill=Y.INK if hot else CH, anchor='mm')
    if t < T(50):
        img = SP(img, lambda b: title(b, [('lunedì', 'serif', 90, CH)], 520), t, T(39), enter='drop', idle='float', seed=13)
        img = SP(img, lambda b: Y.glow_text(b, '0', (CX, 700), 220, Y.GOLD, (130, 90, 20)), t, T(40), enter='stamp', idle='breathe', seed=14, dur=0.3)
        img = SP(img, lambda b: big(b, 'OPERAZIONI', (CX, 860), 90, CH), t, T(41), enter='rise', idle='float', seed=15)
        d = ImageDraw.Draw(img)
        if t > T(43):
            pts = [(170 + i * 24, 1060 + 60 * math.sin(i * 1.4) * (1 if i % 2 else -0.7)) for i in range(30)]
            Y.stroke(d, pts[:max(2, int(30 * Y.ease((t - T(43)) / 1.2)))], 1, CH, 6, seed=16, amp=1.2)
        if t > T(45): d.text((CX, 1200), 'MERCATO INSTABILE', font=Y.F(Y.BIG, 64), fill=Y.RED, anchor='mm')
        if t > T(46): img = SP(img, lambda b: title(b, [('senza', 'serif', 60, CH), ('DIREZIONE', 'big', 80, Y.GOLD)], 1320), t, T(46), enter='pop', idle='float', seed=17)
    else:
        img = SP(img, lambda b: title(b, [('venerdì', 'serif', 90, CH)], 520), t, T(50), enter='drop', idle='float', seed=18)
        if t > T(52): img = Y.pulse_rings(img, CX, 720, t - T(52), Y.RED, 1.2, 2, 300)
        img = SP(img, lambda b: Y.glow_text(b, 'NFP', (CX, 720), 220, Y.WHITE, (90, 100, 140)), t, T(52), enter='stamp', idle='breathe', seed=19, dur=0.3)
        img = SP(img, lambda b: Y.stamp(b, 'FUORI DALLA NEWS', (CX, 980), 66, Y.GREEN, -4), t, T(55), enter='stamp', idle='wobble', seed=20, dur=0.3, amp=0.4)
    img = Y.camera(img, t, CUTS[4], punches=[T(40), T(45), T(50), T(52), T(55)], shakes=[T(55)])
    img = Y.color_flash(img, t, [T(45)], Y.RED, 0.12, 0.25)
    return Y.color_flash(img, t, [T(55)], Y.GREEN, 0.12, 0.25), True
ev(CUTS[4], 'swipe', 0.7); [ev(T(39) + k * 0.06, 'tick', 0.4) for k in range(5)]; ev(T(40), 'boom', 0.5); ev(T(41), 'pop'); ev(T(43), 'riser', 0.3); ev(T(45), 'alert', 0.5); ev(T(46), 'pop_hi', 0.5)
ev(T(50), 'whoosh', 0.7); ev(T(52), 'ding', 0.6); ev(T(55), 'stamp'); ev(T(57), 'pop', 0.5)

# 6 LOOP
def s6(t):
    img = Y.sunburst_bg(t); img = Y.dust(img, t, 40, 5, Y.GOLD, 40)
    img = SP(img, lambda b: title(b, [("e c'è una cosa che", 'serif', 76, Y.WHITE)], 420), t, T(59), enter='drop', idle='float', seed=21)
    img = SP(img, lambda b: big(b, 'CONTA DI PIÙ', (CX, 600), 140, Y.GOLD), t, T(64), enter='pop', idle='breathe', seed=22)
    a = 1 - 0.6 * Y.ease((t - T(68)) / 0.8) if t > T(68) else 1
    if t > T(67): img = SP(img, lambda b: Y.glow_text(b, '-197', (CX, 900), 200, tuple(int(v * a) for v in Y.RED), (80, 20, 20)), t, T(67), enter='pop', idle='float', seed=23)
    img = Y.camera(img, t, CUTS[5], punches=[T(64), T(68)], shakes=[T(64)])
    return Y.color_flash(img, t, [T(64)], Y.GOLD, 0.15, 0.3), True
ev(CUTS[5], 'boom', 0.5); ev(T(59), 'swoosh_up', 0.4); ev(T(64), 'pop'); ev(T(64) + 0.05, 'ding', 0.6); ev(T(67), 'pop_hi', 0.5); ev(T(68), 'riser', 0.3)

# 7 CORPO: novembre 4 su 4
def s7(t):
    img = Y.grid_paper()
    img = SP(img, lambda b: title(b, [('non capitava da', 'serif', 80, Y.INK), ('UN MESE', 'big', 100, Y.GOLDK)], 330), t, T(70), enter='drop', idle='float', seed=24)
    img = SP(img, lambda b: title(b, [('novembre', 'serif', 76, Y.INK)], 470), t, T(77), enter='rise', idle='float', seed=25)
    d = ImageDraw.Draw(img); w, g = 140, 20; x0 = CX - (5 * w + 4 * g) / 2
    for i in range(5):
        t0 = T(80) + i * 0.25 if i < 4 else T(85)
        if t < t0: continue
        x = x0 + i * (w + g); col = Y.GREEN_K if i < 4 else Y.RED
        Y.stroke(d, [(x, 560), (x + w, 560), (x + w, 700), (x, 700), (x, 560)], 1, Y.INK, 5, seed=30 + i, amp=1.2)
        d.rectangle((x + 10, 570, x + w - 10, 690), fill=col)
        Y.icon(d, 'spunta' if i < 4 else 'croce', x + w / 2, 630, 70, Y.ease((t - t0) / 0.4), Y.WHITE, 8, 3)
    if t > T(80): img = SP(img, lambda b: title(b, [('4 settimane', 'serif', 76, Y.INK), ('POSITIVE', 'big', 96, Y.GREEN_K)], 820), t, T(80), enter='left', idle='float', seed=26)
    if t > T(83): d = ImageDraw.Draw(img); d.text((CX, 900), 'SU 4', font=Y.F(Y.BIG, 80), fill=Y.INK, anchor='mm')
    img = SP(img, lambda b: Y.stamp(b, 'CAPITA A TUTTI', (CX, 1080), 100, Y.RED, -4), t, T(88), enter='stamp', idle='wobble', seed=27, dur=0.3, amp=0.4)
    img = SP(img, lambda b: title(b, [('fa parte del', 'serif', 76, Y.INK), ('TRADING', 'big', 100, Y.INK)], 1290), t, T(91), enter='rise', idle='float', seed=28)
    img = Y.camera(img, t, CUTS[6], punches=[T(76), T(82), T(85), T(90), T(94)], shakes=[T(90)], push=0.04)
    img = Y.color_flash(img, t, [T(82)], Y.GREEN, 0.12, 0.25)
    return Y.color_flash(img, t, [T(85)], Y.RED, 0.12, 0.25), False
ev(CUTS[6], 'whoosh', 0.7); ev(T(70), 'pop'); ev(T(77), 'swoosh_up', 0.4); [ev(T(80) + k * 0.25, 'ding', 0.5) for k in range(4)]; ev(T(85), 'alert', 0.5); ev(T(88), 'stamp'); ev(T(91), 'pop'); ev(T(94), 'pop_hi', 0.5)

# 8 CTA
CTA_T = [T(100), T(103), T(105), T(115)]
def s8(t):
    img = Y.night_bg(t); img = Y.dust(img, t, 50, 17, Y.GOLD, 55)
    img = SP(img, lambda b: title(b, [('se ti è stata', 'serif', 90, Y.WHITE), ('UTILE', 'big', 110, Y.GOLD)], 420), t, CUTS[7], enter='drop', idle='float', seed=33)
    img = Y.cta_four(img, t, CTA_T, 'VERDE/ROSSO', y0=640)
    return Y.camera(img, t, CUTS[7], punches=CTA_T, push=0.03), True
ev(CUTS[7], 'swoosh_up'); ev(T(99), 'pop'); ev(CTA_T[0], 'pop'); ev(CTA_T[1], 'pop_hi'); ev(CTA_T[1] + 0.05, 'bubble', 0.6); ev(CTA_T[2], 'bubble'); ev(T(106), 'pop', 0.5); ev(T(108), 'pop', 0.5); ev(CTA_T[3], 'swoosh_up'); ev(CTA_T[3] + 0.1, 'coin')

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
NAME = 'yardfx_recap_30nov_4dic'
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
        S.music_minimal(os.path.join(D, 'base.wav'), DUR, 100)
        a = S.mix(os.path.join(D, 'audio.m4a'), DUR, voce=os.path.join(D, 'voce.mp3'), musica=os.path.join(D, 'base.wav'), eventi=EV, music_db=-17)
        for tag in ['ig', 'tt']:
            lst = os.path.join(D, f'list_{tag}.txt'); open(lst, 'w').write(f"file 'main.mp4'\nfile 'outro_{tag}.mp4'\n")
            subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-i', a, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'copy', '-shortest', '-movflags', '+faststart',
                            os.path.join(D, f'{NAME}_{"instagram" if tag == "ig" else "tiktok"}.mp4')], check=True)
        print('ok', DUR, len(EV))
