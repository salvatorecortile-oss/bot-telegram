"""Anteprima di dicembre 2026 (NFP venerdì 4, FED mercoledì 9, CPI giovedì 10), pubblicata lunedì 30/11 — voce Salvatore (Speechify).
Ricetta ANTEPRIMA: Notte -> Notte -> Quaderno -> Terminale -> Terminale -> Notte.
S1 NOTTE      T0   DICEMBRE gigante · decide l'ANNO · moneta d'oro con «dell'ORO»
S2 NOTTE      T4   linea del tempo MAR 1 - VEN 4 con VENERDÌ acceso · 14:30 · dati sul LAVORO americano · timbro NFP
S3 QUADERNO   T15  «mercoledì 9» a mano · 20:00 · icona banca · la FED decide sui TASSI · il mercato si aspetta un RIALZO (freccia su)
S4 TERMINALE  T30  scheda calendario in prospettiva con i 3 dati; lente sulla riga CPI (giovedì 10, 14:30)
S5 TERMINALE  T37  grafico a candele con widget del prezzo: intorno ai 3.650, SUPPORTO 3.600, RESISTENZA 3.700
S6 NOTTE      T49  se ti è stata UTILE + 4 paletti (commenta SOPRA/SOTTO)
OUTRO              logo animato + Telegram (Instagram: 'CERCAMI SU TELEGRAM'; TikTok: solo icona e @yard_fx)"""
import sys, os, math, json, random
sys.path.insert(0, '/home/user/bot-telegram/contenuti/yardfx_video'); import yardfx as Y; import suoni as S
from PIL import Image, ImageDraw
D = os.path.dirname(os.path.abspath(__file__))
WORDS = json.load(open(os.path.join(D, 'words.json')))
for i, s in [(41, '3.650.'), (45, '3.600,'), (48, '3.700.')]: WORDS[i][0] = s
G = Y.make_groups(WORDS)
T = lambda i: WORDS[i][1]
VEND = WORDS[-1][2]
KEYS = {0, 2, 3, 4, 7, 12, 14, 15, 18, 20, 23, 29, 30, 33, 36, 41, 43, 45, 47, 48, 53, 54, 58, 60, 62, 64}
CUTS = [0, T(4), T(15), T(30), T(37), T(49), VEND + 0.3]
OUT_LEN = 4.2; DUR = CUTS[-1] + OUT_LEN
TRANS = ['zoom', 'wipe', 'whip', 'blur', 'whip_v']
TD = 0.4; TIKTOK = os.environ.get('TIKTOK') == '1'
EV = []
def ev(t, n, g=1.0): EV.append((round(t, 3), n, g))
SP = Y.sprite
def big(b, s, xy, size, col, font=Y.BIG): ImageDraw.Draw(b).text(xy, s, font=Y.F(font, size), fill=col, anchor='mm')
PRICE = (3653.0, 0.0)

# ---------- S1 NOTTE: dicembre decide ----------
def s1(t):
    img = Y.night_bg(t); img = Y.light_beams(img, t); img = Y.dust(img, t, 50, 3, Y.GOLD, 50)
    img = Y.spotlight(img, Y.W // 2 + 50 * math.sin(t * 1.3), 80, 1000, 600, 55)
    img = SP(img, lambda b: Y.glow_text(b, 'DICEMBRE', (Y.W // 2, 520), 210, Y.WHITE, (90, 100, 140)), t, -0.4, enter='stamp', idle='breathe', seed=1, dur=0.3)
    img = Y.blur_in(img, lambda b: Y.mixed_title(ImageDraw.Draw(b), [('decide', 'serif', 100, Y.MUTE), ("L'ANNO", 'big', 140, Y.GOLD)], 760), t, T(1), 0.35, 'float', 2)
    if t > T(3):
        img = Y.pulse_rings(img, Y.W // 2, 1060, t - T(3), Y.GOLD, 1.3, 3, 420)
        def coin(b):
            d = ImageDraw.Draw(b); r = 150 * (0.6 + 0.4 * Y.ease((t - T(3)) / 0.4)); Y.gold_coin(d, Y.W // 2, 1060, int(r), 'ORO'); return b
        img = SP(img, coin, t, T(3), enter='pop', idle='wobble', seed=3, amp=0.5)
        img = SP(img, lambda b: Y.mixed_title(ImageDraw.Draw(b), [("dell'", 'serif', 90, Y.MUTE), ('ORO', 'big', 120, Y.GOLD)], 1300), t, T(3), enter='rise', idle='float', seed=4)
    img = Y.camera(img, t, 0, punches=[T(2), T(3)], shakes=[T(3)])
    return Y.color_flash(img, t, [T(2), T(3)], Y.GOLD, 0.15, 0.32), True
ev(0, 'boom', 0.8); ev(0.05, 'stamp', 0.6); ev(T(1), 'swoosh_up', 0.5); ev(T(2), 'pop_hi'); ev(T(3), 'coin'); ev(T(3), 'boom', 0.6); ev(T(3) + 0.1, 'trin', 0.5)

# ---------- S2 NOTTE: venerdì 4 l'NFP ----------
DAYS = [('MAR', '1', ''), ('MER', '2', ''), ('GIO', '3', ''), ('VEN', '4', 'NFP')]
def s2(t):
    img = Y.night_bg(t); img = Y.dust(img, t, 40, 13, Y.GOLD, 40); img = Y.light_beams(img, t + 2, n=2, strength=16)
    items = [(g, n, tag if t > T(14) else '') for g, n, tag in DAYS]
    img = SP(img, lambda b: Y.timeline_nodes(b, items, 330, 3 if t > T(5) else None, t, CUTS[1], x0=180, x1=900), t, CUTS[1], enter='none', idle='float', seed=5, amp=0.3)
    img = SP(img, lambda b: Y.mixed_title(ImageDraw.Draw(b), [('VENERDÌ', 'big', 130, Y.WHITE), ('4', 'big', 130, Y.GOLD), ('alle', 'serif', 80, Y.MUTE)], 640), t, T(4), enter='drop', idle='float', seed=6)
    if t > T(7): img = Y.pulse_rings(img, Y.W // 2, 800, t - T(7), Y.GOLD, 1.4, 2, 420)
    img = SP(img, lambda b: Y.number_roll(b, '14:30', (Y.W // 2, 800), 230, Y.GOLD, t, T(7), 0.6), t, T(7), enter='stamp', idle='breathe', seed=7, dur=0.35)
    img = Y.blur_in(img, lambda b: Y.mixed_title(ImageDraw.Draw(b), [('i dati sul', 'serif', 80, Y.MUTE), ('LAVORO', 'big', 120, Y.WHITE)], 1020), t, T(10), 0.35, 'float', 8)
    img = SP(img, lambda b: Y.mixed_title(ImageDraw.Draw(b), [('americano', 'serif', 80, Y.MUTE)], 1120), t, T(13), enter='rise', idle='float', seed=9)
    img = SP(img, lambda b: Y.stamp(b, 'NFP', (Y.W // 2, 1300), 150, Y.RED, -4), t, T(14), enter='stamp', idle='wobble', seed=10, dur=0.3, amp=0.4)
    img = Y.camera(img, t, CUTS[1], punches=[T(5), T(7) + 0.6, T(12), T(14)], shakes=[T(14)])
    img = Y.color_flash(img, t, [T(7) + 0.6], Y.GOLD, 0.15, 0.3)
    return Y.color_flash(img, t, [T(14)], Y.RED, 0.15, 0.3), True
ev(CUTS[1], 'swipe'); [ev(CUTS[1] + 0.1 + k * 0.12, 'tick', 0.4) for k in range(4)]; ev(T(4), 'pop'); ev(T(5), 'ding', 0.6)
[ev(T(7) + k * 0.07, 'tick', 0.5) for k in range(8)]; ev(T(7) + 0.6, 'boom', 0.7); ev(T(10), 'whoosh', 0.5); ev(T(12), 'pop_hi'); ev(T(13), 'swoosh_up', 0.4); ev(T(14), 'stamp'); ev(T(14) + 0.05, 'glitch', 0.4)

# ---------- S3 QUADERNO: la FED ----------
def s3(t):
    img = Y.grid_paper()
    img = SP(img, lambda b: Y.hand(ImageDraw.Draw(b), 'mercoledì 9', (Y.W // 2, 360), 110, Y.INK, Y.ease((t - T(15)) / 0.6)), t, T(15), enter='none', idle='float', seed=11)
    img = SP(img, lambda b: Y.mixed_title(ImageDraw.Draw(b), [('alle', 'serif', 90, Y.INK), ('20:00', 'big', 150, Y.RED)], 560), t, T(17), enter='pop', idle='breathe', seed=12)
    def bank(b):
        d = ImageDraw.Draw(b); Y.icon(d, 'banca', Y.W // 2, 760, 220, Y.ease((t - T(19)) / 0.6), Y.INK, 9, 13); return b
    if t > T(19): img = SP(img, bank, t, T(19), enter='pop', idle='float', seed=13, anchor=(Y.W // 2, 760))
    img = SP(img, lambda b: Y.mixed_title(ImageDraw.Draw(b), [('la', 'serif', 80, Y.INK), ('FED', 'big', 120, Y.GOLDK), ('decide sui', 'serif', 80, Y.INK), ('TASSI', 'big', 120, Y.INK)], 1000), t, T(20), enter='left', idle='float', seed=14)
    img = Y.blur_in(img, lambda b: Y.mixed_title(ImageDraw.Draw(b), [('il mercato si aspetta un', 'serif', 72, Y.INK)], 1130), t, T(24), 0.35, 'float', 15)
    if t > T(29):
        Y.dashed_arrow(ImageDraw.Draw(img), 300, 1330, 300, 1190, Y.ease((t - T(29)) / 0.4), Y.RED)
    img = SP(img, lambda b: Y.stamp(b, 'RIALZO', (Y.W // 2 + 60, 1270), 110, Y.RED, -5), t, T(29), enter='stamp', idle='wobble', seed=16, dur=0.3, amp=0.4)
    img = Y.camera(img, t, CUTS[2], punches=[T(17), T(20), T(23), T(29)], shakes=[T(29)], push=0.04)
    return Y.color_flash(img, t, [T(29)], Y.RED, 0.14, 0.25), False
ev(CUTS[2], 'whoosh', 0.7); ev(T(15), 'click', 0.6); ev(T(17), 'pop'); ev(T(19), 'bubble'); ev(T(20), 'swipe', 0.6); ev(T(23), 'pop_hi'); ev(T(24), 'whoosh', 0.4); ev(T(29), 'stamp'); ev(T(29) + 0.05, 'swoosh_up', 0.5)

# ---------- S4 TERMINALE: il calendario ----------
ROWS = [('VEN 4', '14:30', 'NFP'), ('MER 9', '20:00', 'FED tassi'), ('GIO 10', '14:30', 'Inflazione CPI')]
QUAD = [(90, 560), (990, 610), (1000, 1150), (80, 1120)]
def s4(t):
    img = Y.term_bg(); img = Y.light_sweep(img, t + 1.3, 3.4, 200, 30); img = Y.dust(img, t, 25, 11, Y.ICE, 30)
    Y.price_widget(ImageDraw.Draw(img), *PRICE)
    img = SP(img, lambda b: Y.mixed_title(ImageDraw.Draw(b), [('GIOVEDÌ', 'big', 130, Y.WHITE), ('10', 'big', 130, Y.GOLD)], 380), t, T(30), enter='drop', idle='float', seed=17)
    rows = [[(g, Y.GOLD), (h, Y.WHITE), n] for g, h, n in ROWS]
    act = 2 if t > T(33) else None
    card = Y.ui_card(rows, ['', '', ''], '', 900, highlight=act, col_w=[200, 170, 530])
    q = Y.card_flip_quad(QUAD, t, CUTS[3]); img = Y.perspective(img, card, q)
    if act is not None:
        ry = card.info['row_y'][act]; rh = card.info['rh']
        pts = [Y.map_point(card, q, x, y) for x, y in [(40, ry + 8), (860, ry + 8), (860, ry + rh - 8), (40, ry + rh - 8)]]
        xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
        img = Y.zoom_callout(img, (min(xs), min(ys), max(xs), max(ys)), (Y.W // 2, 1330), 1.05, (t - T(33)) / 0.4)
    img = Y.camera(img, t, CUTS[3], punches=[T(31), T(33), T(36)], shakes=[T(36)])
    return Y.color_flash(img, t, [T(33), T(36)], Y.GOLD, 0.14, 0.3), True
ev(CUTS[3], 'swipe'); ev(CUTS[3] + 0.05, 'whoosh', 0.6); ev(T(30), 'pop'); ev(T(31), 'tick', 0.6); ev(T(33), 'click', 0.8); ev(T(33) + 0.05, 'pop_hi', 0.6); ev(T(35), 'swoosh_up', 0.4); ev(T(36), 'ding', 0.8)

# ---------- S5 TERMINALE: livelli ----------
def _cs():
    r = random.Random(9); cs = []; p = 3520
    for v in [3512, 3478, 3452, 3490, 3528, 3560, 3548, 3585, 3604, 3596, 3622, 3641, 3633, 3660, 3672, 3655, 3648, 3661, 3650, 3653]:
        o = p; c = v + r.uniform(-1.5, 1.5); h = max(o, c) + r.uniform(3, 10); l = min(o, c) - r.uniform(3, 10)
        cs.append({'o': o, 'h': h, 'l': l, 'c': c, 'g': c > o}); p = c
    return cs
CS = _cs()
def s5(t):
    img = Y.term_bg(); img = Y.light_sweep(img, t + 0.7, 3.2, 200, 30); img = Y.dust(img, t, 25, 17, Y.ICE, 30)
    Y.price_widget(ImageDraw.Draw(img), *PRICE)
    img = SP(img, lambda b: Y.mixed_title(ImageDraw.Draw(b), [("l'oro è", 'serif', 80, Y.MUTE), ('INTORNO', 'big', 110, Y.WHITE), ('ai', 'serif', 80, Y.MUTE)], 330), t, T(37), enter='drop', idle='float', seed=19)
    def chart(b):
        lv = []
        if t > T(45): lv.append((3600, '3.600', Y.GOLD))
        if t > T(48): lv.append((3700, '3.700', Y.RED))
        Y.candles_chart(b, CS, (110, 520, 970, 1100), 3420, 3720, (t - T(37)) / 1.4, levels=lv)
        return b
    img = SP(img, chart, t, T(37), enter='rise', idle='float', seed=20, amp=0.3)
    img = SP(img, lambda b: Y.number_roll(b, '3.650', (Y.W // 2, 1200), 150, Y.WHITE, t, T(41), 0.6), t, T(41), enter='stamp', idle='breathe', seed=21, dur=0.3)
    if t > T(43): img = SP(img, lambda b: Y.mixed_title(ImageDraw.Draw(b), [('SUPPORTO', 'big', 80, Y.GOLD), ('3.600' if t > T(45) else '', 'big', 80, Y.GOLD)], 1370), t, T(43), enter='left', idle='float', seed=22)
    if t > T(47): img = SP(img, lambda b: Y.mixed_title(ImageDraw.Draw(b), [('RESISTENZA', 'big', 80, Y.RED), ('3.700' if t > T(48) else '', 'big', 80, Y.RED)], 1480), t, T(47), enter='right', idle='float', seed=23)
    img = Y.camera(img, t, CUTS[4], punches=[T(41) + 0.6, T(45), T(48)], shakes=[T(41) + 0.6])
    img = Y.color_flash(img, t, [T(45)], Y.GOLD, 0.14, 0.3)
    return Y.color_flash(img, t, [T(48)], Y.RED, 0.14, 0.28), True
ev(CUTS[4], 'swipe', 0.8); ev(T(37), 'pop'); [ev(T(37) + k * 0.08, 'tick', 0.35) for k in range(16)]
[ev(T(41) + k * 0.07, 'tick', 0.5) for k in range(8)]; ev(T(41) + 0.6, 'boom', 0.6); ev(T(43), 'swipe', 0.5); ev(T(45), 'ding', 0.7); ev(T(47), 'swipe', 0.5); ev(T(48), 'stamp', 0.7)

# ---------- S6 CTA ----------
CTA_T = [T(54), T(57), T(59), T(64)]
def s6(t):
    img = Y.night_bg(t); img = Y.dust(img, t, 50, 17, Y.GOLD, 55)
    img = SP(img, lambda b: Y.mixed_title(ImageDraw.Draw(b), [('se ti è stata', 'serif', 90, Y.WHITE), ('UTILE', 'big', 110, Y.GOLD)], 420), t, CUTS[5], enter='drop', idle='float', seed=33)
    img = Y.cta_four(img, t, CTA_T, 'SOPRA/SOTTO', y0=640)
    return Y.camera(img, t, CUTS[5], punches=CTA_T, push=0.03), True
ev(CUTS[5], 'swoosh_up'); ev(T(53), 'pop'); ev(CTA_T[0], 'pop'); ev(CTA_T[1], 'pop_hi'); ev(CTA_T[1] + 0.05, 'bubble', 0.6); ev(CTA_T[2], 'bubble'); ev(T(60), 'pop', 0.5); ev(T(62), 'pop', 0.5); ev(CTA_T[3], 'swoosh_up'); ev(CTA_T[3] + 0.1, 'coin')

def outro(t):
    s = t - CUTS[6]; img = Y.night_bg(t); img = Y.light_beams(img, t); img = Y.dust(img, t, 50, 19, Y.GOLD, 60)
    img = Y.pulse_rings(img, Y.W // 2, 700, s, Y.GOLD, 1.4, 3, 420)
    img = Y.logo_reveal(img, t, CUTS[6] + 0.05, Y.W // 2, 700, 400)
    img = Y.telegram_cta(img, t, CUTS[6] + 1.2, 1150, line='' if TIKTOK else 'CERCAMI SU TELEGRAM')
    img = Y.camera(img, t, CUTS[6], punches=[CUTS[6] + 0.6, CUTS[6] + 1.75], shakes=[CUTS[6] + 1.75], push=0.05)
    return Y.flash(img, t, [CUTS[6]], 0.18), True
ev(CUTS[6], 'boom', 0.8); ev(CUTS[6] + 0.05, 'whoosh', 0.8); ev(CUTS[6] + 0.6, 'trin', 0.8); ev(CUTS[6] + 0.75, 'swoosh_up', 0.5)
ev(CUTS[6] + 1.2, 'whoosh', 0.9); ev(CUTS[6] + 1.45, 'pop'); ev(CUTS[6] + 1.75, 'stamp', 0.7); ev(CUTS[6] + 1.8, 'coin')
for c in CUTS[1:-1]: ev(c - 0.15, 'whoosh', 0.9)

SC = [s1, s2, s3, s4, s5, s6]
def scene(t):
    for i in range(len(SC)):
        if CUTS[i] <= t < CUTS[i + 1]: return SC[i](t)
    return outro(t)
def frame(t):
    img, dark = scene(t)
    for i, c in enumerate(CUTS[1:-1]):
        if c <= t < c + TD and i < len(TRANS):
            prev, _ = scene(c - 0.01); p = (t - c) / TD
            img = {'whip': lambda: Y.whip(prev, img, p, 1), 'whip_v': lambda: Y.whip_v(prev, img, p, 1), 'blur': lambda: Y.blur_cross(prev, img, p), 'zoom': lambda: Y.zoom_through(prev, img, p), 'wipe': lambda: Y.circle_wipe(prev, img, p)}[TRANS[i]]()
    img = Y.captions_pop(img, t, WORDS, G, KEYS, dark, end=CUTS[5] - 0.05)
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
NAME = 'yardfx_anteprima_dicembre'
if __name__ == '__main__':
    import subprocess
    m = sys.argv[1]
    if m == 'preview':
        Y.contact_sheet(frame, [float(x) for x in sys.argv[2:]], os.path.join(D, 'preview.png'), w=180)
    elif m == 'main':
        enc(os.path.join(D, 'main.mp4'), 0, int(CUTS[6] * Y.FPS))
    elif m == 'outro':
        enc(os.path.join(D, 'outro_tt.mp4' if TIKTOK else 'outro_ig.mp4'), int(CUTS[6] * Y.FPS), int(DUR * Y.FPS))
    elif m == 'mix':
        S.music(os.path.join(D, 'base.wav'), DUR, 96, 'tensione')
        a = S.mix(os.path.join(D, 'audio.m4a'), DUR, voce=os.path.join(D, 'voce.mp3'), musica=os.path.join(D, 'base.wav'), eventi=EV, music_db=-17)
        for tag in ['ig', 'tt']:
            lst = os.path.join(D, f'list_{tag}.txt'); open(lst, 'w').write(f"file 'main.mp4'\nfile 'outro_{tag}.mp4'\n")
            subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-i', a, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'copy', '-shortest', '-movflags', '+faststart',
                            os.path.join(D, f'{NAME}_{"instagram" if tag == "ig" else "tiktok"}.mp4')], check=True)
        print('ok', DUR, len(EV))
