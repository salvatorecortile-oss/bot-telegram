"""Fuffa vs realtà #5: il mito dell'1% al giorno (dom 3/1/2027 ore 10:00, anticipato dal 6/1 al posto di «I miei 4 numeri del 2026»,
che si recupera più avanti in un giorno con due uscite). Linee guida: niente «diventa ricco col trading», nessuna percentuale di
guadagno, nessuna accusa: si parla del mito. 1,01^250 = 12,03. 5 stop di fila all'1% = circa -4,9%.
1 HOOK    NOTTE      T0   1% AL GIORNO · SEMBRA POCO · NON TORNA
2 INTRO   POSTER     T15  FUFFA vs REALTÀ #5 · IL MITO DELL'1% · alla fine cosa guardo io
3 MITO    BLUEPRINT  T39  curva composta 250 giorni · 12 VOLTE
4 LOOP    NERO-ROSSO T64  SEMBRA FACILE · C'È UN DETTAGLIO
5 DETTAGLIO TERMINALE T73 250 caselle tutte verdi · 250 SU 250 · NESSUNO STOP · NON SUCCEDE
6 REALTÀ  TERMINALE  T99  5 stop di fila -5% circa · È NORMALE · LOTTO RADDOPPIATO · IL CONTO SI ROMPE
7 IO      CREMA      T152 RISCHIO PER OPERAZIONE · REGOLE RISPETTATE · prima si protegge
8 CTA T185 (RISCHIO) · 9 INVITO T204
MUSICA: S.music_clock, music_db -20 (2/1 cinematic, 1/1 keys)."""
import sys, os, math, json, subprocess
sys.path.insert(0, '/home/user/bot-telegram/contenuti/yardfx_video'); import yardfx as Y; import suoni as S
from PIL import Image, ImageDraw
D = os.path.dirname(os.path.abspath(__file__))
WORDS = json.load(open(os.path.join(D, 'words.json')))
TIKTOK = os.environ.get('TIKTOK') == '1'
G = Y.make_groups(WORDS)
T = lambda i: WORDS[i][1]
LAST_TT = 210
TT_CUT = (WORDS[LAST_TT][2] + WORDS[LAST_TT + 1][1]) / 2
VEND = (TT_CUT - 0.25) if TIKTOK else WORDS[-1][2]
KEYS = {4, 6, 14, 17, 21, 32, 38, 47, 53, 59, 60, 65, 69, 72, 76, 83, 88, 90, 93, 98, 103, 109, 115, 118, 125, 129, 131, 141, 143, 145, 151, 162, 167, 168, 173, 177, 181, 184}
CUTS = [0, T(15), T(39), T(64), T(73), T(99), T(152), T(185), T(204), VEND + 0.3]
OUT_LEN = 3.8 if TIKTOK else 2.6; DUR = CUTS[-1] + OUT_LEN
TRANS = ['zoom', 'tear', 'whip_v', 'whip', 'wipe', 'blur', 'zoom', 'wipe']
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
    img = Y.night_bg(t); img = Y.dust(img, t, 50, 3, Y.GOLD, 60)
    img = Y.letter_rise(img, '1%', (CX, 420), 300, Y.GOLD, t, -0.3)
    img = SP(img, lambda b: big(b, 'AL GIORNO', (CX, 640), 110, Y.WHITE), t, T(2), enter='pop', idle='float', seed=1) if t > T(2) else img
    if t > T(5): img = SP(img, lambda b: Y.pill(ImageDraw.Draw(b), 'SEMBRA POCO', (CX, 800), Y.GREEN, 60, filled=True) or b, t, T(5), enter='pop', idle='breathe', seed=2)
    if t > T(7): img = SP(img, lambda b: Y.hand(ImageDraw.Draw(b), 'fai il conto...', (CX, 940), 66, Y.ICE, E((t - T(7)) / 0.6)) or b, t, T(7), enter='none', idle='float', seed=3)
    if t > T(12): img = SP(img, lambda b: Y.stamp(b, 'NON TORNA', (CX, 1120), 130, Y.RED, -6), t, T(12), enter='stamp', idle='wobble', seed=4, dur=0.3, amp=0.4)
    img = Y.camera(img, t, 0, punches=[0.3, T(4), T(6), T(14)], shakes=[T(13)])
    return Y.color_flash(img, t, [T(12)], Y.RED, 0.12, 0.22), True
ev(0, 'boom', 0.6); ev(0.05, 'riser', 0.3); ev(T(2), 'pop', 0.5); ev(T(5), 'pop_hi', 0.5); ev(T(7), 'whoosh', 0.3); ev(T(12), 'stamp', 0.9)

# 2 INTRO
def s2(t):
    img = Y.poster_bg(t)
    img = SP(img, lambda b: (big(b, 'FUFFA vs REALTÀ', (CX, 330), 90, INK), big(b, '#5', (CX, 460), 150, Y.RED))[0] or b, t, T(15), enter='drop', idle='float', seed=5)
    if t > T(20): img = SP(img, lambda b: card(b, (150, 600, 930, 740), (255, 255, 255), INK, "IL MITO DELL'1% AL GIORNO", 58, INK), t, T(20), enter='rise', idle='float', seed=6)
    if t > T(27): img = SP(img, lambda b: Y.pill(ImageDraw.Draw(b), 'ALLA FINE: COSA GUARDO IO', (CX, 880), Y.GOLDK, 50) or b, t, T(27), enter='pop', idle='breathe', seed=7)
    img = Y.camera(img, t, CUTS[1], punches=[T(17), T(21), T(32), T(38)], push=0.03)
    return img, False
ev(T(15), 'click', 0.6); ev(T(17), 'stamp', 0.5); ev(T(20), 'swoosh_up', 0.4); ev(T(27), 'pop', 0.5)

# 3 IL MITO: curva composta
def s3(t):
    img = Y.blueprint_bg(t)
    img = SP(img, lambda b: card(b, (150, 250, 560, 350), (14, 22, 44), Y.GOLD, 'IL MITO', 60, Y.GOLD), t, T(39), enter='left', idle='float', seed=8)
    d = ImageDraw.Draw(img); box = (170, 430, 910, 1060)
    d.rounded_rectangle((150, 410, 930, 1080), radius=22, fill=(14, 22, 44), outline=(70, 90, 130), width=3)
    if t > T(41):
        a = E((t - T(41)) / max(0.5, T(59) - T(41))); n = max(2, int(250 * a))
        pts = [(box[0] + i / 250 * (box[2] - box[0]), box[3] - (1.01 ** i - 1) / 11.03 * (box[3] - box[1])) for i in range(n)]
        d.line(pts, fill=Y.GREEN, width=6)
        d.text((box[0], box[3] + 0), '', fill=Y.WHITE)
    if t > T(47): d.text((CX, 1120), '250 GIORNI DI MERCATO', font=Y.F(Y.BIG, 56), fill=Y.WHITE, anchor='mm')
    if t > T(51): img = SP(img, lambda b: Y.pill(ImageDraw.Draw(b), 'INTERESSE COMPOSTO', (CX, 1220), Y.ICE, 48, filled=True) or b, t, T(51), enter='pop', idle='breathe', seed=9)
    if t > T(58): img = SP(img, lambda b: (big(b, '12 VOLTE', (560, 560), 120, Y.GOLD), big(b, 'IL CONTO DI PARTENZA', (560, 660), 44, Y.WHITE))[0] or b, t, T(58), enter='stamp', idle='breathe', seed=10, dur=0.3)
    img = Y.camera(img, t, CUTS[2], punches=[T(47), T(53), T(59), T(60)], push=0.03)
    return img, True
ev(T(39), 'swipe', 0.6); ev(T(41), 'riser', 0.4); ev(T(47), 'click', 0.4); ev(T(51), 'pop', 0.4); ev(T(58), 'coin', 0.7)

# 4 LOOP
def s4(t):
    img = Y.red_silhouette_bg(t)
    img = SP(img, lambda b: title(b, [('sembra', 'serif', 90, Y.WHITE), ('FACILE', 'big', 140, Y.WHITE)], 640), t, T(64), enter='drop', idle='float', seed=11)
    if t > T(66): img = Y.letter_rise(img, "C'È UN DETTAGLIO", (CX, 860), 104, Y.RED, t, T(66))
    img = Y.camera(img, t, CUTS[3], punches=[T(65), T(69)], shakes=[T(72)])
    return Y.color_flash(img, t, [T(72)], Y.RED, 0.12, 0.22), True
ev(T(64), 'riser', 0.3); ev(T(65), 'pop', 0.5); ev(T(66), 'boom', 0.4); ev(T(72), 'glitch', 0.4)

# 5 IL DETTAGLIO: 250 giorni tutti verdi
def s5(t):
    img = Y.term_bg(); img = Y.dust(img, t, 20, 5, Y.GOLD, 20)
    img = SP(img, lambda b: big(b, 'OGNI SINGOLO GIORNO', (CX, 300), 80, Y.WHITE), t, T(73), enter='drop', idle='float', seed=12)
    d = ImageDraw.Draw(img)
    if t > T(76):
        a = E((t - T(76)) / max(0.5, T(85) - T(76))); n = int(250 * a)
        for i in range(250):
            r, c = divmod(i, 25); x = 160 + c * 30; y = 420 + r * 30
            d.rectangle((x, y, x + 24, y + 24), fill=Y.GREEN if i < n else (40, 40, 48))
    if t > T(85): img = SP(img, lambda b: big(b, '250 SU 250', (CX, 800), 110, Y.GREEN), t, T(85), enter='stamp', idle='breathe', seed=13, dur=0.3)
    if t > T(89): img = SP(img, lambda b: big(b, 'NESSUNO STOP · NESSUNA SETTIMANA STORTA', (CX, 930), 44, Y.WHITE), t, T(89), enter='rise', idle='float', seed=14)
    if t > T(94): img = SP(img, lambda b: Y.stamp(b, 'NEL TRADING VERO NON SUCCEDE', (CX, 1110), 66, Y.RED, -4), t, T(94), enter='stamp', idle='wobble', seed=15, dur=0.3, amp=0.4)
    img = Y.camera(img, t, CUTS[4], punches=[T(76), T(83), T(88), T(90), T(93), T(98)], shakes=[T(98)], push=0.03)
    return Y.color_flash(img, t, [T(94)], Y.RED, 0.1, 0.2), True
ev(T(73), 'swipe', 0.6); ev(T(76), 'riser', 0.4); ev(T(85), 'stamp', 0.6); ev(T(89), 'pop', 0.4); ev(T(94), 'stamp', 0.9)

# 6 LA REALTÀ: stop di fila e lotto raddoppiato
def s6(t):
    img = Y.term_bg(); img = Y.dust(img, t, 20, 7, Y.RED, 20)
    img = SP(img, lambda b: card(b, (150, 250, 600, 350), (10, 50, 30), Y.GREEN, 'LA REALTÀ', 60, Y.GREEN), t, T(99), enter='left', idle='float', seed=16)
    d = ImageDraw.Draw(img)
    if t > T(105):
        d.rounded_rectangle((150, 410, 930, 900), radius=22, fill=(16, 18, 24), outline=(70, 70, 80), width=3)
        d.text((180, 450), 'RISCHIO 1% PER OPERAZIONE', font=Y.F(Y.BIG, 40), fill=Y.MUTE, anchor='lm')
        for k in range(5):
            tt = T(118) + 0.18 * k
            if t < tt: continue
            x = 220 + k * 130; h = 60 + 50 * k
            d.rectangle((x, 540, x + 90, 540 + h * E((t - tt) / 0.25)), fill=Y.RED)
            d.text((x + 45, 515), 'STOP', font=Y.F(Y.BIG, 30), fill=Y.RED, anchor='mm')
        if t > T(124): d.text((CX, 850), 'CIRCA -5%', font=Y.F(Y.BIG, 70), fill=Y.RED, anchor='mm')
    if t > T(128): img = SP(img, lambda b: Y.pill(ImageDraw.Draw(b), 'È NORMALE', (CX, 980), Y.GOLD, 58, filled=True) or b, t, T(128), enter='pop', idle='breathe', seed=17)
    if t > T(134): img = SP(img, lambda b: card(b, (150, 1060, 930, 1180), (60, 14, 14), Y.RED, 'LOTTO RADDOPPIATO PER RECUPERARE', 46, Y.RED), t, T(134), enter='rise', idle='float', seed=18)
    if t > T(146): img = SP(img, lambda b: Y.stamp(b, 'IL CONTO SI ROMPE', (CX, 1310), 84, Y.RED, -5), t, T(146), enter='stamp', idle='wobble', seed=19, dur=0.3, amp=0.4)
    img = Y.camera(img, t, CUTS[5], punches=[T(103), T(109), T(115), T(125), T(129), T(141), T(151)], shakes=[T(151)], push=0.03)
    return Y.color_flash(img, t, [T(146)], Y.RED, 0.1, 0.2), True
ev(T(99), 'swipe', 0.6); ev(T(105), 'click', 0.4); [ev(T(118) + 0.18 * k, 'tick', 0.35) for k in range(5)]; ev(T(124), 'glitch', 0.4); ev(T(128), 'pop', 0.5); ev(T(134), 'alert', 0.5); ev(T(146), 'stamp', 0.9)

# 7 COSA GUARDO IO
def s7(t):
    img = Y.cream_bg()
    img = SP(img, lambda b: big(b, 'COSA GUARDO IO', (CX, 300), 96, INK), t, T(152), enter='drop', idle='float', seed=20)
    if t > T(161): img = SP(img, lambda b: card(b, (150, 450, 930, 590), (255, 255, 255), Y.GOLDK, '1  RISCHIO PER OPERAZIONE', 56, INK), t, T(161), enter='rise', idle='float', seed=21)
    if t > T(166): img = SP(img, lambda b: card(b, (150, 630, 930, 770), (255, 255, 255), Y.GOLDK, '2  REGOLE RISPETTATE', 56, INK), t, T(166), enter='rise', idle='float', seed=22)
    if t > T(169): img = SP(img, lambda b: (big(b, 'IL CONTO PRIMA SI PROTEGGE', (CX, 900), 60, INK), big(b, 'POI SI FA CRESCERE', (CX, 985), 72, Y.GREEN_K) if t > T(174) else None)[0] or b, t, T(169), enter='rise', idle='float', seed=23)
    if t > T(178): img = SP(img, lambda b: Y.pill(ImageDraw.Draw(b), 'ESEMPIO DIDATTICO · NON UNA GARANZIA', (CX, 1130), Y.GOLDK, 42) or b, t, T(178), enter='pop', idle='breathe', seed=24)
    img = Y.camera(img, t, CUTS[6], punches=[T(154), T(162), T(167), T(173), T(177)], push=0.03)
    return img, False
ev(T(152), 'click', 0.6); ev(T(161), 'swoosh_up', 0.4); ev(T(166), 'swoosh_up', 0.4); ev(T(169), 'pop', 0.4); ev(T(174), 'ding', 0.5); ev(T(178), 'pop_hi', 0.4)

# 8 CTA
CTA_T = [T(191), T(192), T(196), T(199)]
def s8(t):
    img = Y.night_bg(t); img = Y.dust(img, t, 50, 17, Y.GOLD, 55)
    img = SP(img, lambda b: title(b, [('se ti è stato', 'serif', 80, Y.WHITE), ('UTILE', 'big', 110, Y.GOLD)], 230), t, T(185), enter='drop', idle='float', seed=46)
    if t > T(190): img = SP(img, lambda b: Y.pill(ImageDraw.Draw(b), 'SALVALO', (CX, 345), Y.GOLD, 46, filled=True) or b, t, T(190), enter='stamp', idle='breathe', seed=47, dur=0.3)
    img = Y.cta_four(img, t, CTA_T, 'RISCHIO', y0=560)
    return Y.camera(img, t, CUTS[7], punches=[T(190)] + CTA_T, push=0.03), True
ev(T(185), 'pop'); ev(T(189), 'pop_hi', 0.5); ev(T(190), 'stamp', 0.6); ev(CTA_T[0], 'pop'); ev(CTA_T[1], 'pop_hi'); ev(CTA_T[1] + 0.05, 'bubble', 0.6); ev(CTA_T[2], 'bubble'); ev(CTA_T[3], 'swoosh_up'); ev(CTA_T[3] + 0.1, 'coin')

# 9 INVITO IN PRIVATO
def bubble_icon(d, cx, cy, s, col):
    d.rounded_rectangle((cx - s, cy - s * 0.7, cx + s, cy + s * 0.55), radius=int(s * 0.35), outline=col, width=10)
    d.polygon([(cx - s * 0.45, cy + s * 0.5), (cx - s * 0.75, cy + s * 0.95), (cx - s * 0.1, cy + s * 0.5)], fill=col)
    for k in (-1, 0, 1): d.ellipse((cx + k * s * 0.45 - 12, cy - 12 - s * 0.08, cx + k * s * 0.45 + 12, cy + 12 - s * 0.08), fill=col)
def link_icon(d, cx, cy, s, col):
    for dx in (-0.35, 0.35): d.rounded_rectangle((cx + dx * s - s * 0.45, cy - s * 0.22, cx + dx * s + s * 0.45, cy + s * 0.22), radius=int(s * 0.22), outline=col, width=10)
def s10(t):
    img = Y.night_bg(t); img = Y.light_beams(img, t); img = Y.dust(img, t, 40, 23, Y.GOLD, 45)
    img = SP(img, lambda b: title(b, [('se vuoi più', 'serif', 76, Y.WHITE), ('INFORMAZIONI', 'big', 104, Y.GOLD)], 330), t, T(204), enter='drop', idle='float', seed=34)
    if t > T(208):
        img = SP(img, lambda b: bubble_icon(ImageDraw.Draw(b), CX, 620, 130, Y.WHITE) or b, t, T(208), enter='pop', idle='float', seed=35)
        img = SP(img, lambda b: big(b, 'SCRIVIMI IN PRIVATO', (CX, 860), 76, Y.WHITE), t, T(208) + 0.1, enter='stamp', idle='breathe', seed=36, dur=0.3)
    if not TIKTOK and t > T(211):
        img = SP(img, lambda b: title(b, [('o', 'serif', 70, Y.WHITE)], 1010), t, T(211), enter='pop', idle='float', seed=37)
        img = SP(img, lambda b: link_icon(ImageDraw.Draw(b), CX, 1160, 120, Y.GOLD) or b, t, T(214), enter='pop', idle='float', seed=38)
        img = SP(img, lambda b: big(b, 'CLICCA IL LINK IN BIO', (CX, 1330), 76, Y.GOLD), t, T(212), enter='stamp', idle='breathe', seed=39, dur=0.3)
    img = Y.camera(img, t, CUTS[8], punches=[T(207), T(208), T(214)], push=0.03)
    return Y.color_flash(img, t, [T(208)], Y.GOLD, 0.1, 0.2), True
ev(T(204), 'pop'); ev(T(207), 'pop_hi', 0.5); ev(T(208), 'bubble'); ev(T(208) + 0.1, 'stamp', 0.6)
if not TIKTOK: ev(T(211), 'pop', 0.5); ev(T(214), 'click', 0.7); ev(T(212), 'stamp', 0.6)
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
NAME = 'yardfx_fuffa5_unopercento_3gen'
if __name__ == '__main__':
    m = sys.argv[1]; tag = 'tt' if TIKTOK else 'ig'
    if m == 'preview':
        Y.contact_sheet(frame, [float(x) for x in sys.argv[2:]], os.path.join(D, 'preview.png'), w=int(os.environ.get('PW','180')))
    elif m == 'main':
        enc(os.path.join(D, 'main.mp4'), 0, int(CUTS[8] * Y.FPS))
    elif m == 'tail':
        enc(os.path.join(D, f'tail_{tag}.mp4'), int(CUTS[8] * Y.FPS), int(DUR * Y.FPS))
    elif m == 'mix':
        S.music_clock(os.path.join(D, f'base_{tag}.wav'), DUR)
        v = os.path.join(D, 'voce.mp3')
        if TIKTOK:
            v = os.path.join(D, 'voce_tt.wav'); Y.cut_voice(os.path.join(D, 'voce.mp3'), WORDS, LAST_TT, v)
        a = S.mix(os.path.join(D, f'audio_{tag}.m4a'), DUR, voce=v, musica=os.path.join(D, f'base_{tag}.wav'), eventi=EV, music_db=-20)
        lst = os.path.join(D, f'list_{tag}.txt'); open(lst, 'w').write(f"file 'main.mp4'\nfile 'tail_{tag}.mp4'\n")
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-i', a, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'copy', '-shortest', '-movflags', '+faststart',
                        os.path.join(D, f'{NAME}_{"tiktok" if TIKTOK else "instagram"}.mp4')], check=True)
        print('ok', DUR, len(EV))
