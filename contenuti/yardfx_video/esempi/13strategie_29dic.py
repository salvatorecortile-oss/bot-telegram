"""Le 13 strategie base in un solo video (mar 29/12/2026 ore 10:00). Una scena veloce per strategia: numero, nome, regola BUY e SELL in una riga.
Regole prese da esempi/checklist_strategie.py (stesse della checklist). Voce TEMPO 1.04, ~115 s (durata libera: 13 strategie non si tagliano).
Pronuncia: aggiunto 'bollinger': 'bòllinger' al dizionario; «un erre» mostrato come «1R» (token uniti, words_raw.json = originale).
STRUTTURA: HOOK (13 caselle) · INTRO (regola buy/sell, la 13 le tiene in piedi) · 1-6 · LOOP «siamo a metà» · 7-13 · FRASE (checklist: scegline una,
demo, stop) · CTA CHECKLIST · INVITO. Ogni strategia: barra di avanzamento 13 punti in alto, numero gigante in filigrana, carta BUY verde e SELL rossa
che entrano sulla parola «buy» / «sell» della voce. Sfondi a rotazione (terminale, notte, blueprint, scuro).
MUSICA: S.music_dembow (mai usata), music_db -20 (28/12 pizzicato, 27/12 swing)."""
import sys, os, math, json, subprocess
sys.path.insert(0, '/home/user/bot-telegram/contenuti/yardfx_video'); import yardfx as Y; import suoni as S
from PIL import Image, ImageDraw
D = os.path.dirname(os.path.abspath(__file__))
WORDS = json.load(open(os.path.join(D, 'words.json')))
TIKTOK = os.environ.get('TIKTOK') == '1'
G = Y.make_groups(WORDS)
T = lambda i: WORDS[i][1]
LAST_TT = 301
TT_CUT = (WORDS[LAST_TT][2] + WORDS[LAST_TT + 1][1]) / 2
VEND = (TT_CUT - 0.25) if TIKTOK else WORDS[-1][2]
ST = [31, 45, 58, 77, 90, 105, 125, 145, 164, 184, 206, 225, 245]
LOOP_I, CLOSE_I, CTA_I, INV_I = 118, 264, 276, 295
KEYS = {0, 1, 13, 15, 19, 22, 30, 120, 122, 266, 268, 270, 273} | set(ST) | {i for i, w in enumerate(WORDS[:CTA_I]) if w[0].lower().strip('.,:') in ('buy', 'sell')}
CUTS = [0, T(10)] + [T(i) for i in ST[:6]] + [T(LOOP_I)] + [T(i) for i in ST[6:]] + [T(CLOSE_I), T(CTA_I), T(INV_I), VEND + 0.3]
OUT_LEN = 3.8 if TIKTOK else 2.6; DUR = CUTS[-1] + OUT_LEN
TRANS = (['whip', 'whip_v'] * 12)[:len(CUTS) - 2]
TRANS[0] = 'zoom'; TRANS[7] = 'tear'; TRANS[8] = 'tear'; TRANS[15] = 'blur'; TRANS[16] = 'wipe'; TRANS[17] = 'zoom'
TD = 0.35
EV = []
def ev(t, n, g=1.0): EV.append((round(t, 3), n, g))
SP = Y.sprite; CX = Y.SAFE_CX; INK = Y.INK; E = Y.ease
def big(b, s, xy, size, col, font=Y.BIG): ImageDraw.Draw(b).text(xy, s, font=Y.F(font, size), fill=col, anchor='mm')
def title(b, parts, y, cx=CX): Y.mixed_title(ImageDraw.Draw(b), parts, y, cx=cx)

STRATS = [
    ('RSI', 'M15 · 14 PERIODI', 'SOTTO 30 E RISALE', 'SOPRA 70 E RISCENDE'),
    ('PIN BAR', 'SUPPORTO E RESISTENZA', 'CODA SUL SUPPORTO', 'CODA SULLA RESISTENZA'),
    ('INCROCIO EMA', '9 · 21 · 200', '9 SOPRA 21 · SOPRA 200', 'TUTTO AL CONTRARIO'),
    ('SCATOLA ASIATICA', 'DALL\'1:00 ALLE 8:00', 'CHIUDE SOPRA IL MASSIMO', 'CHIUDE SOTTO IL MINIMO'),
    ('TREND SU H1', 'ENTRATA SU M15', 'H1 SU · RIMBALZO EMA 50', 'H1 GIÙ · RIMBALZO EMA 50'),
    ('DIVERGENZA RSI', 'LA SPINTA SI ESAURISCE', 'PREZZO ↓ · RSI ↑', 'PREZZO ↑ · RSI ↓'),
    ('FIBONACCI', 'ZONA 50% - 61,8%', 'NELLA ZONA · CHIUDE VERDE', 'NELLA ZONA · CHIUDE ROSSA'),
    ('DOPPIO MINIMO / MASSIMO', 'M15', '2 MINIMI · ROMPE IL MASSIMO', '2 MASSIMI · ROMPE IL MINIMO'),
    ('ROTTURA E RETEST', 'NON ENTRO SULLA ROTTURA', 'RETEST · CHIUDE VERDE', 'RETEST · CHIUDE ROSSA'),
    ('STOP CON L\'ATR', '1,5 × ATR', 'STOP SOTTO IL MINIMO', 'STOP SOPRA IL MASSIMO'),
    ('LONDRA O NEW YORK', 'IL RANGE DELLA NOTTE', 'MASSIMO ROTTO · BUY LIMIT', 'MINIMO ROTTO · SELL LIMIT'),
    ('BOLLINGER', 'SOLO IN LATERALE · TP LINEA DI MEZZO', 'TOCCA LA BANDA BASSA', 'TOCCA LA BANDA ALTA'),
    ('LA GESTIONE', 'BREAK-EVEN E CHIUSURE PARZIALI', None, None),
]
def find(start, end, key):
    for i in range(start, end):
        if WORDS[i][0].lower().strip('.,:') == key: return i
    return start
ENDS = ST[1:6] + [LOOP_I] + ST[7:] + [CLOSE_I]
BS = [(find(s, e, 'buy'), find(s, e, 'sell')) for s, e in zip(ST, ENDS)]

def progress(d, k, t, t0, dark=True):
    x0, gap, y = 175, 61, 235
    for i in range(13):
        x = x0 + i * gap; done = i < k; cur = i == k
        r = 17 if cur else 12
        col = Y.GOLD if cur else (Y.GREEN if done else ((70, 70, 80) if dark else (200, 196, 186)))
        d.ellipse((x - r, y - r, x + r, y + r), fill=col)
    d.text((910, y), f'{k + 1}/13', font=Y.F(Y.COND, 40), fill=Y.GOLD, anchor='rm') if False else None

def wrap_lines(s, size, maxw):
    f = Y.F(Y.BIG, size); words = s.split(); lines = ['']
    for w in words:
        test = (lines[-1] + ' ' + w).strip()
        if f.getlength(test) <= maxw: lines[-1] = test
        else: lines.append(w)
    return lines
def rule_card(b, y, lab, txt, col, fill):
    d = ImageDraw.Draw(b); x0, x1 = 130, 950
    lines = wrap_lines(txt, 64, x1 - x0 - 60); h = 96 + 74 * len(lines)
    d.rounded_rectangle((x0, y, x1, y + h), radius=26, fill=fill, outline=col, width=5)
    d.rounded_rectangle((x0 + 30, y - 32, x0 + 230, y + 32), radius=32, fill=col)
    d.text((x0 + 130, y), lab, font=Y.F(Y.BIG, 50), fill=(255, 255, 255), anchor='mm')
    for j, ln in enumerate(lines): d.text(((x0 + x1) / 2, y + 88 + 74 * j), ln, font=Y.F(Y.BIG, 64), fill=(255, 255, 255), anchor='mm')
    return b

BGS = ['term', 'night', 'blue', 'dark']
def bg(k, t):
    m = BGS[k % 4]
    if m == 'term': img = Y.term_bg(); return Y.dust(img, t, 20, k, Y.GOLD, 20)
    if m == 'night': return Y.night_bg(t, rays=False)
    if m == 'blue': return Y.blueprint_bg(t)
    return Y.dark_bg(t, seed=k)

def make_strat(k):
    name, sub, buy, sell = STRATS[k]; t0 = T(ST[k]); bi, si = BS[k]
    def s(t):
        img = bg(k, t)
        lay = Image.new('RGBA', (Y.W, Y.H), (0, 0, 0, 0)); ImageDraw.Draw(lay).text((1010, 1500), f'{k + 1:02d}', font=Y.F(Y.BIG, 560), fill=(255, 255, 255, 14), anchor='rs')
        img.paste(lay, (0, 0), lay); d = ImageDraw.Draw(img)
        progress(d, k, t, t0)
        img = SP(img, lambda b: (Y.number_badge(ImageDraw.Draw(b), k + 1, (175, 370), 1.0, Y.GOLD), None)[0] or b, t, t0, enter='pop', idle='float', seed=100 + k)
        fs = 82 if len(name) < 14 else (66 if len(name) < 19 else 56)
        img = SP(img, lambda b: (ImageDraw.Draw(b).text((250, 370), name, font=Y.F(Y.BIG, fs), fill=Y.WHITE, anchor='lm'), ImageDraw.Draw(b).text((250, 445), sub, font=Y.F(Y.COND, 40), fill=Y.MUTE, anchor='lm'))[0] or b, t, t0 + 0.05, enter='left', idle='float', seed=120 + k)
        if buy is None:
            if t > T(250): img = SP(img, lambda b: rule_card(b, 600, 'A +1R', 'CHIUDO METÀ', Y.GOLD, (60, 46, 14)), t, T(250), enter='pop', idle='float', seed=140)
            if t > T(254): img = SP(img, lambda b: rule_card(b, 880, 'POI', 'STOP ALL\'ENTRATA', Y.GREEN, (14, 50, 30)), t, T(254), enter='pop', idle='float', seed=141)
            if t > T(bi): img = SP(img, lambda b: Y.pill(ImageDraw.Draw(b), 'BUY E SELL', (CX, 1230), Y.GOLD, 56, filled=True) or b, t, T(bi), enter='stamp', idle='breathe', seed=142, dur=0.3)
        else:
            if t > T(bi) - 0.25: img = SP(img, lambda b: rule_card(b, 650, 'BUY', buy, Y.GREEN, (14, 50, 30)), t, T(bi) - 0.25, enter='left', idle='float', seed=160 + k)
            if t > T(si) - 0.25: img = SP(img, lambda b: rule_card(b, 990, 'SELL', sell, Y.RED, (60, 14, 14)), t, T(si) - 0.25, enter='right', idle='float', seed=180 + k)
        img = Y.camera(img, t, t0, punches=[t0 + 0.1, T(bi), T(si)], push=0.03)
        return img, True
    ev(t0, 'swipe', 0.5); ev(t0 + 0.05, 'pop_hi', 0.4); ev(T(bi) - 0.25, 'pop', 0.5); ev(T(bi), 'ding' if buy else 'stamp', 0.4)
    if buy: ev(T(si) - 0.25, 'pop', 0.5); ev(T(si), 'click', 0.4)
    else: ev(T(250), 'pop', 0.5); ev(T(254), 'pop', 0.5)
    return s
SS = [make_strat(k) for k in range(13)]

# HOOK
def s_hook(t):
    img = Y.night_bg(t); img = Y.dust(img, t, 40, 3, Y.GOLD, 45)
    img = Y.word_stack(img, [('13', 'big', -0.3), ('STRATEGIE', 'big', 0.15), ('in un solo video', 'small', T(2))], CX, 330, t, col_small=(230, 226, 216), col_big=Y.GOLD)
    d = ImageDraw.Draw(img)
    for i in range(13):
        tt = 0.25 + 0.07 * i
        if t < tt: continue
        a = E((t - tt) / 0.25); r, c = divmod(i, 5); x = 200 + c * 170; y = 820 + r * 170; s = 62 * a
        d.rounded_rectangle((x - s, y - s, x + s, y + s), radius=18, fill=(40, 32, 14), outline=Y.GOLD, width=4)
        if a > 0.6: d.text((x, y), str(i + 1), font=Y.F(Y.BIG, 64), fill=Y.WHITE, anchor='mm')
    if t > T(6): img = SP(img, lambda b: Y.stamp(b, 'SALVALO', (CX, 1380), 110, Y.GREEN, -5), t, T(6), enter='stamp', idle='wobble', seed=2, dur=0.3, amp=0.4)
    img = Y.camera(img, t, 0, punches=[0.2, T(1), T(6)], shakes=[T(6)])
    return img, True
ev(0, 'boom', 0.6); ev(0.05, 'whoosh', 0.4); [ev(0.25 + 0.07 * i, 'tick', 0.25) for i in range(13)]; ev(T(6), 'stamp', 0.8)

# INTRO
def s_intro(t):
    img = Y.poster_bg(t)
    img = SP(img, lambda b: title(b, [('per ognuna', 'serif', 86, INK)], 420), t, T(10), enter='drop', idle='float', seed=4)
    if t > T(15): img = SP(img, lambda b: Y.pill(ImageDraw.Draw(b), 'REGOLA BUY', (CX - 200, 600), Y.GREEN_K, 60, filled=True) or b, t, T(15), enter='pop', idle='float', seed=5)
    if t > T(19): img = SP(img, lambda b: Y.pill(ImageDraw.Draw(b), 'REGOLA SELL', (CX + 200, 600), Y.RED, 60, filled=True) or b, t, T(19), enter='pop', idle='float', seed=6)
    if t > T(22):
        img = SP(img, lambda b: (ImageDraw.Draw(b).rounded_rectangle((CX - 110, 760, CX + 110, 980), radius=30, fill=INK), big(b, '13', (CX, 870), 140, Y.GOLD))[0] or b, t, T(22), enter='stamp', idle='wobble', seed=7, dur=0.3, amp=0.4)
    if t > T(26): img = SP(img, lambda b: (big(b, 'LE TIENE IN PIEDI', (CX, 1100), 80, INK), big(b, 'TUTTE', (CX, 1200), 100, Y.RED))[0] or b, t, T(26), enter='rise', idle='float', seed=8)
    img = Y.camera(img, t, CUTS[1], punches=[T(15), T(19), T(22), T(30)], shakes=[T(30)], push=0.03)
    return img, False
ev(T(10), 'click', 0.6); ev(T(15), 'pop', 0.5); ev(T(19), 'pop', 0.5); ev(T(22), 'stamp', 0.7); ev(T(26), 'swoosh_up', 0.4); ev(T(30), 'boom', 0.4)

# LOOP a metà
def s_loop(t):
    img = Y.red_silhouette_bg(t); d = ImageDraw.Draw(img); t0 = T(LOOP_I)
    x0, x1, y = 160, 920, 640; w = (x1 - x0) * 6 / 13 * E((t - t0) / 0.6)
    d.rounded_rectangle((x0, y - 34, x1, y + 34), radius=34, outline=(120, 120, 130), width=3); d.rounded_rectangle((x0, y - 34, x0 + max(68, w), y + 34), radius=34, fill=Y.GOLD)
    d.text((CX, y - 90), '6 / 13', font=Y.F(Y.BIG, 70), fill=Y.WHITE, anchor='mm')
    img = SP(img, lambda b: title(b, [('siamo a', 'serif', 80, Y.WHITE), ('METÀ', 'big', 120, Y.GOLD)], 810), t, t0, enter='drop', idle='float', seed=9)
    if t > T(121): img = Y.letter_rise(img, 'NON MOLLARE', (CX, 1000), 130, Y.RED, t, T(121))
    img = Y.camera(img, t, t0, punches=[T(120), T(122)], shakes=[T(124)])
    return Y.color_flash(img, t, [T(124)], Y.RED, 0.12, 0.22), True
ev(T(LOOP_I), 'riser', 0.3); ev(T(120), 'ding', 0.5); ev(T(121), 'boom', 0.4); ev(T(124), 'glitch', 0.4)

# FRASE finale
def s_close(t):
    img = Y.term_bg(); img = Y.dust(img, t, 20, 9, Y.GREEN, 20); t0 = T(CLOSE_I)
    img = SP(img, lambda b: (big(b, 'NESSUNA', (CX, 330), 100, Y.WHITE), big(b, 'FUNZIONA SEMPRE', (CX, 440), 90, Y.RED))[0] or b, t, t0, enter='drop', idle='float', seed=10)
    Y.checklist(ImageDraw.Draw(img), ['SCEGLINE UNA', 'PROVALA IN DEMO', 'RISPETTA LO STOP'], (170, 600, 910, 920), t, T(267) - 0.4, dt=(T(273) - T(267)) / 2)
    img = Y.camera(img, t, t0, punches=[T(266), T(267), T(269), T(273)], push=0.03)
    return img, True
ev(T(CLOSE_I), 'swipe', 0.5); ev(T(266), 'alert', 0.4); ev(T(267), 'click', 0.5); ev(T(269), 'click', 0.5); ev(T(273), 'ding', 0.6)

# CTA
CTA_T = [T(282), T(283), T(287), T(290)]
def s_cta(t):
    img = Y.night_bg(t); img = Y.dust(img, t, 50, 17, Y.GOLD, 55)
    img = SP(img, lambda b: title(b, [('se ti è stato', 'serif', 80, Y.WHITE), ('UTILE', 'big', 110, Y.GOLD)], 230), t, T(CTA_I), enter='drop', idle='float', seed=46)
    if t > T(281): img = SP(img, lambda b: Y.pill(ImageDraw.Draw(b), 'SALVALO', (CX, 345), Y.GOLD, 46, filled=True) or b, t, T(281), enter='stamp', idle='breathe', seed=47, dur=0.3)
    img = Y.cta_four(img, t, CTA_T, 'CHECKLIST', y0=560)
    return Y.camera(img, t, CUTS[18], punches=[T(281)] + CTA_T, push=0.03), True
ev(T(CTA_I), 'pop'); ev(T(280), 'pop_hi', 0.5); ev(T(281), 'stamp', 0.6); ev(CTA_T[0], 'pop'); ev(CTA_T[1], 'pop_hi'); ev(CTA_T[1] + 0.05, 'bubble', 0.6); ev(CTA_T[2], 'bubble'); ev(CTA_T[3], 'swoosh_up'); ev(CTA_T[3] + 0.1, 'coin')

# 9 INVITO IN PRIVATO
def bubble_icon(d, cx, cy, s, col):
    d.rounded_rectangle((cx - s, cy - s * 0.7, cx + s, cy + s * 0.55), radius=int(s * 0.35), outline=col, width=10)
    d.polygon([(cx - s * 0.45, cy + s * 0.5), (cx - s * 0.75, cy + s * 0.95), (cx - s * 0.1, cy + s * 0.5)], fill=col)
    for k in (-1, 0, 1): d.ellipse((cx + k * s * 0.45 - 12, cy - 12 - s * 0.08, cx + k * s * 0.45 + 12, cy + 12 - s * 0.08), fill=col)
def link_icon(d, cx, cy, s, col):
    for dx in (-0.35, 0.35): d.rounded_rectangle((cx + dx * s - s * 0.45, cy - s * 0.22, cx + dx * s + s * 0.45, cy + s * 0.22), radius=int(s * 0.22), outline=col, width=10)
def s10(t):
    img = Y.night_bg(t); img = Y.light_beams(img, t); img = Y.dust(img, t, 40, 23, Y.GOLD, 45)
    img = SP(img, lambda b: title(b, [('se vuoi più', 'serif', 76, Y.WHITE), ('INFORMAZIONI', 'big', 104, Y.GOLD)], 330), t, T(295), enter='drop', idle='float', seed=34)
    if t > T(299):
        img = SP(img, lambda b: bubble_icon(ImageDraw.Draw(b), CX, 620, 130, Y.WHITE) or b, t, T(299), enter='pop', idle='float', seed=35)
        img = SP(img, lambda b: big(b, 'SCRIVIMI IN PRIVATO', (CX, 860), 76, Y.WHITE), t, T(299) + 0.1, enter='stamp', idle='breathe', seed=36, dur=0.3)
    if not TIKTOK and t > T(302):
        img = SP(img, lambda b: title(b, [('o', 'serif', 70, Y.WHITE)], 1010), t, T(302), enter='pop', idle='float', seed=37)
        img = SP(img, lambda b: link_icon(ImageDraw.Draw(b), CX, 1160, 120, Y.GOLD) or b, t, T(305), enter='pop', idle='float', seed=38)
        img = SP(img, lambda b: big(b, 'CLICCA IL LINK IN BIO', (CX, 1330), 76, Y.GOLD), t, T(303), enter='stamp', idle='breathe', seed=39, dur=0.3)
    img = Y.camera(img, t, CUTS[19], punches=[T(298), T(299), T(305)], push=0.03)
    return Y.color_flash(img, t, [T(299)], Y.GOLD, 0.1, 0.2), True
ev(T(295), 'pop'); ev(T(298), 'pop_hi', 0.5); ev(T(299), 'bubble'); ev(T(299) + 0.1, 'stamp', 0.6)
if not TIKTOK: ev(T(302), 'pop', 0.5); ev(T(305), 'click', 0.7); ev(T(303), 'stamp', 0.6)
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

SC = [s_hook, s_intro] + SS[:6] + [s_loop] + SS[6:] + [s_close, s_cta, s10]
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
    img = Y.captions_pop(img, t, WORDS, G, KEYS, dark, end=CUTS[18] - 0.05)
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
NAME = 'yardfx_13strategie_29dic'
if __name__ == '__main__':
    m = sys.argv[1]; tag = 'tt' if TIKTOK else 'ig'
    if m == 'preview':
        Y.contact_sheet(frame, [float(x) for x in sys.argv[2:]], os.path.join(D, 'preview.png'), w=int(os.environ.get('PW','180')))
    elif m == 'main':
        enc(os.path.join(D, 'main.mp4'), 0, int(CUTS[19] * Y.FPS))
    elif m == 'tail':
        enc(os.path.join(D, f'tail_{tag}.mp4'), int(CUTS[19] * Y.FPS), int(DUR * Y.FPS))
    elif m == 'mix':
        S.music_dembow(os.path.join(D, f'base_{tag}.wav'), DUR, seed=29)
        v = os.path.join(D, 'voce.mp3')
        if TIKTOK:
            v = os.path.join(D, 'voce_tt.wav'); Y.cut_voice(os.path.join(D, 'voce.mp3'), WORDS, LAST_TT, v)
        a = S.mix(os.path.join(D, f'audio_{tag}.m4a'), DUR, voce=v, musica=os.path.join(D, f'base_{tag}.wav'), eventi=EV, music_db=-20)
        lst = os.path.join(D, f'list_{tag}.txt'); open(lst, 'w').write(f"file 'main.mp4'\nfile 'tail_{tag}.mp4'\n")
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-i', a, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'copy', '-shortest', '-movflags', '+faststart',
                        os.path.join(D, f'{NAME}_{"tiktok" if TIKTOK else "instagram"}.mp4')], check=True)
        print('ok', DUR, len(EV))
