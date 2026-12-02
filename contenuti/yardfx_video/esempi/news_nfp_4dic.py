"""News venerdì 4/12/2026: NFP alle 14:30, l'ultimo dato sul lavoro prima della FED del 9 — voce Speechify «salvatore» (accelerata 8%).
Scritto il 2/12 come se fosse il 4/12 (regola del giorno prima). Attese da CNBC/Investing/Admiral Markets: circa 90 mila (ottobre 165 mila), disoccupazione 4,1%.
VARIATO (dossier/giornale): mondo POSTER chiaro con testata, POSTER SCURO per i numeri, Terminale per gli scenari, metafora dell'asse per il supporto,
base CINEMATICA, transizioni carta strappata. Tutto nella zona sicura TikTok (x 110-900). Linee guida rilette: niente promesse, niente Telegram su TikTok.
S1 POSTER       T0   testata «YardFX · news» · OGGI alle 14:30 · il dato che può decidere LA FED di mercoledì · timbro SALE O SCENDE?
S2 POSTER SCURO T17  NFP in tessere · nuovi posti di lavoro in AMERICA · barre ATTESE 90 MILA / OTTOBRE 165 MILA · DISOCCUPAZIONE 4,1%
S3 TERMINALE    T41  due scenari dal pallino del prezzo: FORTE -> tassi su -> l'oro SOFFRE (freccia rossa) · DEBOLE -> l'oro RESPIRA (freccia verde) · DI SOLITO
S4 POSTER SCURO T67  l'asse del supporto 3.570 con la moneta ORO, 3.600 il prezzo, linea RESISTENZA 3.700 sopra
S5 POSTER SCURO T82  se ti è stata UTILE + 4 paletti (SOPRA/SOTTO) · outro"""
import sys, os, math, json, random
sys.path.insert(0, '/home/user/bot-telegram/contenuti/yardfx_video'); import yardfx as Y; import suoni as S
from PIL import Image, ImageDraw, ImageFilter
D = os.path.dirname(os.path.abspath(__file__))
WORDS = json.load(open(os.path.join(D, 'words.json')))
for i, s in [(71, '3.600.'), (76, '3.570.'), (81, '3.700.')]: WORDS[i][0] = s
G = Y.make_groups(WORDS)
T = lambda i: WORDS[i][1]
VEND = WORDS[-1][2]
KEYS = {2, 8, 10, 12, 14, 16, 18, 21, 25, 27, 30, 33, 35, 37, 40, 45, 47, 54, 56, 60, 63, 66, 71, 74, 76, 79, 81, 86, 87, 91, 93, 95, 97}
CUTS = [0, T(17), T(41), T(67), T(82), VEND + 0.3]
OUT_LEN = 4.2; DUR = CUTS[-1] + OUT_LEN
TRANS = ['tear', 'zoom', 'tear', 'blur']
TD = 0.4; TIKTOK = os.environ.get('TIKTOK') == '1'
EV = []
def ev(t, n, g=1.0): EV.append((round(t, 3), n, g))
SP = Y.sprite; CX = Y.SAFE_CX
def big(b, s, xy, size, col, font=Y.BIG): ImageDraw.Draw(b).text(xy, s, font=Y.F(font, size), fill=col, anchor='mm')
def title(b, parts, y): Y.mixed_title(ImageDraw.Draw(b), parts, y, cx=CX)
def head(d, dark):
    ink = Y.WHITE if dark else Y.INK
    d.text((110, 150), 'YardFX · news', font=Y.F(Y.SERIF, 52), fill=ink, anchor='ls')
    d.text((900, 146), 'VEN 4 DIC', font=Y.F(Y.COND, 34), fill=Y.RED, anchor='rs')
    d.line([(110, 168), (900, 168)], fill=ink, width=4); d.line([(110, 178), (900, 178)], fill=ink, width=1)

# ---------- S1 POSTER: oggi alle 14:30 ----------
def s1(t):
    img = Y.poster_bg(t); d = ImageDraw.Draw(img); head(d, False)
    img = Y.blur_in(img, lambda b: title(b, [('oggi alle', 'serif', 100, Y.INK)], 340), t, -0.4, 0.3, 'float', 1)
    img = SP(img, lambda b: big(b, '14:30', (CX, 520), 260, Y.RED), t, -0.3, enter='stamp', idle='breathe', seed=2, dur=0.3)
    img = Y.blur_in(img, lambda b: title(b, [('il dato che può decidere', 'serif', 66, Y.INK)], 760), t, T(5), 0.35, 'float', 3)
    img = SP(img, lambda b: big(b, 'LA FED', (CX, 880), 150, Y.INK), t, T(10), enter='pop', idle='float', seed=4)
    img = SP(img, lambda b: title(b, [('di', 'serif', 70, Y.MUTE), ('MERCOLEDÌ', 'big', 90, Y.GOLDK)], 1040), t, T(12), enter='rise', idle='float', seed=5)
    if t > T(13): img = SP(img, lambda b: Y.gold_coin(ImageDraw.Draw(b), CX, 1200, 70), t, T(13), enter='pop', idle='wobble', seed=6, amp=0.6)
    img = SP(img, lambda b: Y.stamp(b, 'SALE O SCENDE?', (CX, 1380), 96, Y.RED, -4), t, T(14), enter='stamp', idle='wobble', seed=7, dur=0.3, amp=0.4)
    img = Y.camera(img, t, 0, punches=[T(2), T(10), T(12), T(14)], shakes=[T(14)])
    return Y.color_flash(img, t, [T(10), T(14)], Y.RED, 0.12, 0.28), False
ev(0, 'stamp', 0.7); ev(0.05, 'boom', 0.6); ev(T(2), 'ding', 0.6); ev(T(5), 'swoosh_up', 0.4); ev(T(10), 'pop'); ev(T(12), 'swipe', 0.5); ev(T(13), 'coin', 0.6); ev(T(14), 'stamp'); ev(T(16), 'riser', 0.3)

# ---------- S2 POSTER SCURO: i numeri dell'NFP ----------
def s2(t):
    img = Y.poster_bg(t, dark=True); d = ImageDraw.Draw(img); head(d, True)
    img = Y.letter_tiles(img, 'NFP', t, T(18), y=340, size=150, col=Y.GOLD, ink=Y.INK)
    img = SP(img, lambda b: title(b, [('i nuovi posti di', 'serif', 66, Y.WHITE), ('LAVORO', 'big', 88, Y.WHITE)], 540), t, T(20), enter='rise', idle='float', seed=8)
    img = SP(img, lambda b: title(b, [('in', 'serif', 66, Y.MUTE), ('AMERICA', 'big', 88, Y.GOLD)], 650), t, T(25), enter='pop', idle='float', seed=9)
    def bars(b):
        d = ImageDraw.Draw(b)
        for i, (lab, v, col, t0, txt) in enumerate([('ATTESE', 90, Y.GOLD, T(27), '90 MILA'), ('OTTOBRE', 165, (150, 150, 158), T(33), '165 MILA')]):
            a = Y.ease((t - t0) / 0.5)
            if a <= 0: continue
            y = 800 + i * 150; d.text((120, y), lab, font=Y.F(Y.COND, 50), fill=Y.WHITE, anchor='lm')
            d.rounded_rectangle((350, y - 32, 350 + 330 * v / 165 * a, y + 32), radius=12, fill=col)
            if a >= 1: d.text((350 + 330 * v / 165 + 20, y), txt, font=Y.F(Y.BIG, 56), fill=col, anchor='lm')
        return b
    img = SP(img, bars, t, T(27), enter='none', idle='float', seed=10, amp=0.3)
    img = SP(img, lambda b: Y.key_box(ImageDraw.Draw(b), 'DISOCCUPAZIONE 4,1%', (CX, 1150), 64, Y.ease((t - T(37)) / 0.35)), t, T(37), enter='pop', idle='breathe', seed=11)
    img = Y.camera(img, t, CUTS[1], punches=[T(18), T(21), T(30), T(35), T(40)], shakes=[T(40)])
    return Y.color_flash(img, t, [T(18), T(30)], Y.GOLD, 0.12, 0.28), True
ev(CUTS[1], 'swipe', 0.7); [ev(T(18) + k * 0.12, 'tick', 0.5) for k in range(3)]; ev(T(18) + 0.4, 'ding', 0.6); ev(T(20), 'swoosh_up', 0.4); ev(T(25), 'pop'); ev(T(27), 'swoosh_up', 0.5)
ev(T(30), 'coin', 0.6); ev(T(33), 'swoosh_up', 0.4); ev(T(35), 'pop_hi', 0.6); ev(T(37), 'pop'); ev(T(40), 'ding', 0.6)

# ---------- S3 TERMINALE: i due scenari ----------
def s3(t):
    img = Y.term_bg(); img = Y.light_sweep(img, t, 3.2, 200, 35); img = Y.dust(img, t, 30, 7, Y.ICE, 30)
    d = ImageDraw.Draw(img); sx, sy = 220, 900
    img = Y.pulse_rings(img, sx, sy, t, Y.WHITE, 1.0, 2, 90, 3); img = Y.glow_text(img, '•', (sx, sy - 8), int(110 + 12 * math.sin(t * 6)), Y.WHITE, (120, 120, 160))
    d = ImageDraw.Draw(img)
    if t > T(41): img = SP(img, lambda b: title(b, [('se il dato esce', 'serif', 70, Y.MUTE), ('FORTE', 'big', 100, Y.RED)], 330), t, T(41), enter='drop', idle='float', seed=12)
    if t > T(47): img = SP(img, lambda b: title(b, [('la FED alza i', 'serif', 60, Y.MUTE), ('TASSI', 'big', 80, Y.WHITE)], 450), t, T(47), enter='rise', idle='float', seed=13)
    d = ImageDraw.Draw(img)
    if t > T(59):
        Y.dashed_arrow(d, sx + 40, sy + 30, 760, 1200, Y.ease((t - T(59)) / 0.6), Y.RED, 6, 18)
        if t > T(60): d.text((760, 1260), "l'oro SOFFRE", font=Y.F(Y.BIG, 62), fill=Y.RED, anchor='mm')
    if t > T(57): img = SP(img, lambda b: Y.stamp(b, 'DI SOLITO', (640, 1000), 54, Y.GOLD, -5), t, T(57), enter='stamp', idle='wobble', seed=14, dur=0.3, amp=0.4)
    d = ImageDraw.Draw(img)
    if t > T(63):
        Y.dashed_arrow(d, sx + 40, sy - 30, 760, 620, Y.ease((t - T(63)) / 0.6), Y.GREEN, 6, 18)
        d.text((760, 570), 'DEBOLE', font=Y.F(Y.BIG, 62), fill=Y.GREEN, anchor='mm')
        if t > T(66): d.text((760, 680), "l'oro RESPIRA", font=Y.F(Y.BIG, 52), fill=Y.GREEN, anchor='mm')
    img = Y.camera(img, t, CUTS[2], punches=[T(45), T(54), T(60), T(63), T(66)], shakes=[T(60)])
    img = Y.color_flash(img, t, [T(45), T(60)], Y.RED, 0.12, 0.25)
    return Y.color_flash(img, t, [T(63), T(66)], Y.GREEN, 0.12, 0.25), True
ev(CUTS[2], 'whoosh', 0.7); ev(T(41), 'pop'); ev(T(45), 'alert', 0.5); ev(T(47), 'swoosh_up', 0.4); ev(T(54), 'pop_hi', 0.6); ev(T(57), 'stamp', 0.6); ev(T(59), 'swipe', 0.6); ev(T(60), 'boom', 0.5)
ev(T(63), 'swoosh_up', 0.6); ev(T(63) + 0.1, 'pop'); ev(T(66), 'ding', 0.7)

# ---------- S4 POSTER SCURO: supporto e resistenza ----------
def s4(t):
    img = Y.poster_bg(t, dark=True); d = ImageDraw.Draw(img); head(d, True)
    img = SP(img, lambda b: title(b, [("l'oro è vicino ai", 'serif', 70, Y.WHITE)], 300), t, T(67), enter='drop', idle='float', seed=15)
    img = SP(img, lambda b: Y.number_roll(b, '3.600', (CX, 430), 150, Y.GOLD, t, T(71), 0.6), t, T(71), enter='stamp', idle='breathe', seed=16, dur=0.3)
    d = ImageDraw.Draw(img)
    if t > T(77):
        a = Y.ease((t - T(77)) / 0.5); xe = 150 + 710 * a
        for xx in range(150, int(xe), 30): d.line([(xx, 610), (min(xx + 18, xe), 610)], fill=Y.RED, width=6)
        img = SP(img, lambda b: title(b, [('sopra, la', 'serif', 56, Y.MUTE), ('RESISTENZA', 'big', 80, Y.RED)], 575), t, T(77), enter='drop', idle='float', seed=17)
    img = SP(img, lambda b: Y.number_roll(b, '3.700', (CX, 680), 90, Y.RED, t, T(81), 0.5), t, T(81), enter='stamp', idle='breathe', seed=18, dur=0.3)
    if t > T(72):
        img = Y.level_plank(img, t, None, None, cx=CX, y=1060, wdt=560, col=Y.WHITE)
        img = SP(img, lambda b: title(b, [('sotto, il', 'serif', 56, Y.MUTE), ('SUPPORTO', 'big', 80, Y.GOLD)], 900), t, T(72), enter='rise', idle='float', seed=19)
    img = SP(img, lambda b: Y.number_roll(b, '3.570', (CX, 1380), 110, Y.GOLD, t, T(76), 0.5), t, T(76), enter='stamp', idle='breathe', seed=20, dur=0.3)
    img = Y.camera(img, t, CUTS[3], punches=[T(71) + 0.6, T(74), T(76) + 0.5, T(79), T(81) + 0.5], shakes=[T(76) + 0.5])
    img = Y.color_flash(img, t, [T(71) + 0.6, T(76) + 0.5], Y.GOLD, 0.13, 0.28)
    return Y.color_flash(img, t, [T(81) + 0.5], Y.RED, 0.13, 0.28), True
ev(CUTS[3], 'swipe', 0.7); ev(T(67), 'pop'); [ev(T(71) + k * 0.07, 'tick', 0.5) for k in range(8)]; ev(T(71) + 0.6, 'ding', 0.6); ev(T(72), 'click', 0.7); ev(T(74), 'pop_hi', 0.5)
[ev(T(76) + k * 0.07, 'tick', 0.5) for k in range(7)]; ev(T(76) + 0.5, 'coin', 0.7); ev(T(77), 'swipe', 0.5); ev(T(79), 'pop', 0.6); [ev(T(81) + k * 0.07, 'tick', 0.5) for k in range(7)]; ev(T(81) + 0.5, 'stamp', 0.7)

# ---------- S5 CTA ----------
CTA_T = [T(87), T(90), T(92), T(97)]
def s5(t):
    img = Y.poster_bg(t, dark=True); img = Y.dust(img, t, 40, 17, Y.GOLD, 45)
    img = SP(img, lambda b: title(b, [('se ti è stata', 'serif', 90, Y.WHITE), ('UTILE', 'big', 110, Y.GOLD)], 420), t, CUTS[4], enter='drop', idle='float', seed=33)
    img = Y.cta_four(img, t, CTA_T, 'SOPRA/SOTTO', y0=640)
    return Y.camera(img, t, CUTS[4], punches=CTA_T, push=0.03), True
ev(CUTS[4], 'swoosh_up'); ev(T(86), 'pop'); ev(CTA_T[0], 'pop'); ev(CTA_T[1], 'pop_hi'); ev(CTA_T[1] + 0.05, 'bubble', 0.6); ev(CTA_T[2], 'bubble'); ev(T(93), 'pop', 0.5); ev(T(95), 'pop', 0.5); ev(CTA_T[3], 'swoosh_up'); ev(CTA_T[3] + 0.1, 'coin')

def outro(t):
    s = t - CUTS[5]; img = Y.night_bg(t); img = Y.light_beams(img, t); img = Y.dust(img, t, 50, 19, Y.GOLD, 60)
    img = Y.pulse_rings(img, Y.W // 2, 700, s, Y.GOLD, 1.4, 3, 420)
    img = Y.logo_reveal(img, t, CUTS[5] + 0.05, Y.W // 2, 700, 400)
    img = Y.telegram_cta(img, t, CUTS[5] + 1.2, 1150, line='' if TIKTOK else 'CERCAMI SU TELEGRAM')
    img = Y.camera(img, t, CUTS[5], punches=[CUTS[5] + 0.6, CUTS[5] + 1.75], shakes=[CUTS[5] + 1.75], push=0.05)
    return Y.flash(img, t, [CUTS[5]], 0.18), True
ev(CUTS[5], 'boom', 0.8); ev(CUTS[5] + 0.05, 'whoosh', 0.8); ev(CUTS[5] + 0.6, 'trin', 0.8); ev(CUTS[5] + 0.75, 'swoosh_up', 0.5)
ev(CUTS[5] + 1.2, 'whoosh', 0.9); ev(CUTS[5] + 1.45, 'pop'); ev(CUTS[5] + 1.75, 'stamp', 0.7); ev(CUTS[5] + 1.8, 'coin')
for c in CUTS[1:-1]: ev(c - 0.15, 'whoosh', 0.9)

SC = [s1, s2, s3, s4, s5]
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
    img = Y.captions_pop(img, t, WORDS, G, KEYS, dark, end=CUTS[4] - 0.05)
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
NAME = 'yardfx_news_nfp_4dic'
if __name__ == '__main__':
    import subprocess
    m = sys.argv[1]
    if m == 'preview':
        Y.contact_sheet(frame, [float(x) for x in sys.argv[2:]], os.path.join(D, 'preview.png'), w=180)
    elif m == 'main':
        enc(os.path.join(D, 'main.mp4'), 0, int(CUTS[5] * Y.FPS))
    elif m == 'outro':
        enc(os.path.join(D, 'outro_tt.mp4' if TIKTOK else 'outro_ig.mp4'), int(CUTS[5] * Y.FPS), int(DUR * Y.FPS))
    elif m == 'mix':
        S.music_cinematic(os.path.join(D, 'base.wav'), DUR, 80)
        a = S.mix(os.path.join(D, 'audio.m4a'), DUR, voce=os.path.join(D, 'voce.mp3'), musica=os.path.join(D, 'base.wav'), eventi=EV, music_db=-17)
        for tag in ['ig', 'tt']:
            lst = os.path.join(D, f'list_{tag}.txt'); open(lst, 'w').write(f"file 'main.mp4'\nfile 'outro_{tag}.mp4'\n")
            subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-i', a, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'copy', '-shortest', '-movflags', '+faststart',
                            os.path.join(D, f'{NAME}_{"instagram" if tag == "ig" else "tiktok"}.mp4')], check=True)
        print('ok', DUR, len(EV))
