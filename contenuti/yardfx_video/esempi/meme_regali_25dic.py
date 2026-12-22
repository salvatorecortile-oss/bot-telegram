"""Meme ven 25/12/2026: «Il regalo che ogni trader vorrebbe». VIDEO DI PROVA CON UNO STILE NUOVO (richiesta del 22/12: cambiare tutto per testare).
Mai usati prima: sfondo GIALLO pieno (Y.yellow_bg), nuovo mondo NATALE rosso con neve che cade e carta da regalo, pacchi regalo che si aprono,
lettera a Babbo Natale scritta a mano (Y.typewriter_big con font Caveat), meme a due metà (Y.split_meme), barre orizzontali (Y.h_bars),
scossa della camera (Y.shake), citazione (Y.quote), evidenziatore (Y.marker), sottotitoli classici (Y.captions invece di captions_pop),
chiusura a lista con spunte invece dei 4 riquadri, musica nuova S.music_carillon (valzer 3/4 con carillon, sonagli e contrabbasso pizzicato) e 5 transizioni nuove scritte qui:
ante che si aprono, spinta laterale, pixel, ribaltamento e iride quadrata.
1 HOOK    NATALE   T0   lettera «Caro Babbo Natale,» scritta a mano + 4 pacchi numerati · QUATTRO REGALI
2 INTRO   GIALLO   T10  L'ULTIMO (pacco 4 con ?) · è l'unico che puoi farti DA SOLO (evidenziatore)
3 REGALO1 NATALE   T19  pacco 1 si apre: STOP SALVO PER 1 PIP · poi meme a due metà COSA VORREI / COSA SUCCEDE
4 REGALO2 GIALLO   T42  pacco 2: NFP SENZA SPIKE · candela con due spike, scossa · SU E GIÙ IN UN SECONDO
5 REGALO3 NATALE V T59  pacco 3: SPREAD NORMALE · barre normale/Natale · timbro PROPRIO QUANDO ENTRI
6 LOOP    GIALLO   T75  il regalo PIÙ IMPORTANTE (lettere che cadono)
7 REGALO4 NATALE   T82  pacco 4 si apre con raggi: LA PAZIENZA · di aspettare la CHIUSURA DELLA CANDELA · citazione «non te lo porta nessuno» SI ALLENA
8 CTA     GIALLO   T105 BUON NATALE + lista con spunte (segui, mi piace, commenta IL TUO REGALO, condividi)
9 INVITO  NATALE   T131"""
import sys, os, math, json, subprocess, random
sys.path.insert(0, '/home/user/bot-telegram/contenuti/yardfx_video'); import yardfx as Y; import suoni as S
from PIL import Image, ImageDraw, ImageFilter
D = os.path.dirname(os.path.abspath(__file__))
WORDS = json.load(open(os.path.join(D, 'words.json')))
TIKTOK = os.environ.get('TIKTOK') == '1'
G = Y.make_groups(WORDS)
T = lambda i: WORDS[i][1]
LAST_TT = 137
TT_CUT = (WORDS[LAST_TT][2] + WORDS[LAST_TT + 1][1]) / 2
VEND = (TT_CUT - 0.25) if TIKTOK else WORDS[-1][2]
KEYS = {2, 8, 9, 11, 13, 18, 19, 21, 24, 28, 32, 34, 37, 42, 44, 46, 49, 55, 58, 59, 61, 62, 65, 69, 71, 74, 77, 79, 82, 84, 88, 90, 96, 100, 104, 106}
CUTS = [0, T(10), T(19), T(42), T(59), T(75), T(82), T(105), T(131), VEND + 0.3]
OUT_LEN = 3.8 if TIKTOK else 2.6; DUR = CUTS[-1] + OUT_LEN
TRANS = ['doors', 'push', 'pixel', 'flip', 'iris', 'push_v', 'pixel', 'doors']
TD = 0.45
EV = []
def ev(t, n, g=1.0): EV.append((round(t, 3), n, g))
SP = Y.sprite; CX = Y.SAFE_CX; INK = Y.INK; E = Y.ease
XRED, XRED2, XGREEN, XGREEN2, SNOW = (150, 24, 32), (70, 8, 14), (22, 92, 52), (8, 38, 22), (250, 248, 240)
def big(b, s, xy, size, col, font=Y.BIG): ImageDraw.Draw(b).text(xy, s, font=Y.F(font, size), fill=col, anchor='mm')
def title(b, parts, y, cx=CX): Y.mixed_title(ImageDraw.Draw(b), parts, y, cx=cx)

# ---------- mondo NATALE: gradiente, carta da regalo, neve ----------
_BG = {}
def _grad(c1, c2):
    k = (c1, c2)
    if k not in _BG:
        im = Image.new('RGB', (Y.W, Y.H)); d = ImageDraw.Draw(im)
        for y in range(Y.H):
            a = y / Y.H; d.line([(0, y), (Y.W, y)], fill=tuple(int(c1[i] * (1 - a) + c2[i] * a) for i in range(3)))
        ov = Image.new('RGB', (Y.W, Y.H), (0, 0, 0)); od = ImageDraw.Draw(ov)
        for x in range(-Y.H, Y.W, 90): od.line([(x, 0), (x + Y.H, Y.H)], fill=(255, 255, 255), width=14)
        im = Image.blend(im, Image.composite(ov, im, ov.convert('L')), 0.05)
        _BG[k] = im.filter(ImageFilter.GaussianBlur(1))
    return _BG[k].copy()
FLAKES = [(random.Random(i).uniform(0, 1080), random.Random(i + 99).uniform(0, 1920), random.Random(i + 7).uniform(2, 7), random.Random(i + 3).uniform(40, 120)) for i in range(90)]
def snow(img, t):
    d = ImageDraw.Draw(img)
    for x0, y0, r, sp in FLAKES:
        y = (y0 + t * sp) % 1960 - 20; x = x0 + 18 * math.sin(t * 0.8 + y0)
        d.ellipse((x - r, y - r, x + r, y + r), fill=SNOW)
    return img
def xmas_bg(t, green=False):
    img = _grad(XGREEN, XGREEN2) if green else _grad(XRED, XRED2)
    return snow(img, t)

# ---------- pacco regalo che si apre ----------
def gift(img, cx, cy, s, col, rib, t, t_open=None, n=None):
    d = ImageDraw.Draw(img); op = E((t - t_open) / 0.5) if t_open is not None and t > t_open else 0
    if op > 0:
        for k in range(14):
            ang = k / 14 * 2 * math.pi; rr = s * (0.6 + 1.2 * op)
            x, y = cx + rr * math.cos(ang), cy - s * 0.5 + rr * math.sin(ang) * 0.7
            if op < 1: d.ellipse((x - 7, y - 7, x + 7, y + 7), fill=Y.GOLD)
    d.rectangle((cx - s, cy - s * 0.6, cx + s, cy + s * 0.9), fill=col, outline=INK, width=5)
    d.rectangle((cx - s * 0.15, cy - s * 0.6, cx + s * 0.15, cy + s * 0.9), fill=rib)
    ly = cy - s * 0.6 - 1400 * op; lx = cx + 700 * op; lid = Image.new('RGBA', (int(s * 2.4), int(s * 1.2)), (0, 0, 0, 0)); ld = ImageDraw.Draw(lid)
    w, h = lid.size; ld.rectangle((0, h * 0.5, w - 1, h - 1), fill=col, outline=INK, width=5); ld.rectangle((w / 2 - s * 0.15, h * 0.5, w / 2 + s * 0.15, h - 1), fill=rib)
    ld.ellipse((w / 2 - s * 0.55, 0, w / 2 - 4, h * 0.55), outline=rib, width=12); ld.ellipse((w / 2 + 4, 0, w / 2 + s * 0.55, h * 0.55), outline=rib, width=12)
    lid = lid.rotate(-40 * op, expand=True, resample=Image.BICUBIC)
    img.paste(lid, (int(lx - lid.size[0] / 2), int(ly - lid.size[1] * 0.75)), lid)
    if n is not None:
        d = ImageDraw.Draw(img); d.ellipse((cx + s * 0.55, cy + s * 0.35, cx + s * 1.15, cy + s * 0.95), fill=SNOW, outline=INK, width=4)
        d.text((cx + s * 0.85, cy + s * 0.65), str(n), font=Y.F(Y.BIG, int(s * 0.45)), fill=INK, anchor='mm')
    return img
GC = [((40, 120, 200), Y.GOLD), (Y.GOLD, XRED), ((40, 140, 80), SNOW), ((235, 70, 60), Y.GOLD)]

# ---------- transizioni nuove ----------
def tr_push(a, b, p, vert=False):
    e = E(p); out = Image.new('RGB', (Y.W, Y.H), Y.DARK)
    if vert: o = int(Y.H * e); out.paste(a, (0, -o)); out.paste(b, (0, Y.H - o))
    else: o = int(Y.W * e); out.paste(a, (-o, 0)); out.paste(b, (Y.W - o, 0))
    return out
def tr_doors(a, b, p):
    e = E(p); out = b.copy(); o = int(Y.W / 2 * e)
    out.paste(a.crop((0, 0, Y.W // 2, Y.H)), (-o, 0)); out.paste(a.crop((Y.W // 2, 0, Y.W, Y.H)), (Y.W // 2 + o, 0)); return out
def tr_pixel(a, b, p):
    src = a if p < 0.5 else b; k = max(1, int(70 * (1 - abs(p - 0.5) * 2)))
    return src.resize((max(1, Y.W // k), max(1, Y.H // k)), Image.BILINEAR).resize((Y.W, Y.H), Image.NEAREST)
def tr_flip(a, b, p):
    out = Image.new('RGB', (Y.W, Y.H), Y.DARK); src = a if p < 0.5 else b; sx = max(2, int(Y.W * abs(1 - 2 * p)))
    out.paste(src.resize((sx, Y.H)), ((Y.W - sx) // 2, 0)); return out
def tr_iris(a, b, p):
    e = E(p); r = int(1200 * e); m = Image.new('L', (Y.W, Y.H), 0)
    ImageDraw.Draw(m).rounded_rectangle((Y.W / 2 - r, Y.H / 2 - r, Y.W / 2 + r, Y.H / 2 + r), radius=int(r * 0.25), fill=255)
    return Image.composite(b, a, m)

# 1 HOOK: lettera + 4 pacchi
def s1(t):
    img = xmas_bg(t); d = ImageDraw.Draw(img)
    img = SP(img, lambda b: ImageDraw.Draw(b).rounded_rectangle((140, 230, 900, 720), radius=24, fill=(250, 244, 228), outline=Y.GOLD, width=6) or b, t, -0.6, enter='drop', idle='float', seed=1)
    d = ImageDraw.Draw(img)
    for k in range(4): d.line([(190, 420 + k * 80), (850, 420 + k * 80)], fill=(210, 196, 170), width=2)
    img = Y.typewriter_big(img, 'Caro Babbo Natale,', (CX, 330), 98, XRED, t, -0.6, per=0.025, font=Y.HAND)
    if t > T(3): img = Y.typewriter_big(img, "quest'anno ogni trader", (CX, 470), 66, INK, t, T(3), per=0.025, font=Y.HAND)
    if t > T(6): img = Y.typewriter_big(img, 'vorrebbe solo...', (CX, 560), 66, INK, t, T(6), per=0.03, font=Y.HAND)
    for k in range(4):
        t0 = T(8) + k * 0.12
        if t > t0: img = SP(img, lambda b, k=k: gift(b, 205 + k * 210, 1010, 70, GC[k][0], GC[k][1], t, None, k + 1), t, t0, enter='drop', idle='float', seed=2 + k)
    if t > T(8): img = Y.glow_text(img, 'QUATTRO REGALI', (CX, 1290), 120, Y.GOLD)
    img = Y.camera(img, t, 0, punches=[T(2), T(8), T(9)], shakes=[T(9)])
    return Y.color_flash(img, t, [T(8)], Y.GOLD, 0.12, 0.22), True
ev(0, 'trin', 0.7); ev(0.05, 'whoosh', 0.4); [ev(0.1 + k * 0.12, 'tick', 0.25) for k in range(6)]; ev(T(3), 'click', 0.3); ev(T(6), 'click', 0.3)
[ev(T(8) + k * 0.12, 'pop', 0.6) for k in range(4)]; ev(T(9), 'boom', 0.4); ev(T(9) + 0.05, 'coin', 0.6)

# 2 GIALLO: l'ultimo, da solo
def s2(t):
    img = Y.yellow_bg()
    img = SP(img, lambda b: big(b, "L'ULTIMO", (CX, 420), 190, INK), t, T(10), enter='stamp', idle='breathe', seed=6, dur=0.3)
    img = SP(img, lambda b: gift(b, CX, 760, 120, GC[3][0], GC[3][1], t, None, 4), t, T(11), enter='spin', idle='sway', seed=7)
    if t > T(12): img = SP(img, lambda b: title(b, [("è l'unico che puoi", 'serif', 70, INK)], 1060), t, T(12), enter='rise', idle='float', seed=8)
    if t > T(16):
        Y.marker(img, (230, 1140, 850, 1290), E((t - T(16)) / 0.5), col=Y.WHITE, alpha=230)
        img = SP(img, lambda b: big(b, 'FARTI DA SOLO', (CX, 1215), 120, XRED), t, T(16), enter='pop', idle='float', seed=9)
    img = Y.camera(img, t, CUTS[1], punches=[T(10), T(13), T(18)], shakes=[T(18)])
    return img, False
ev(T(10), 'stamp', 0.7); ev(T(11), 'swoosh_up', 0.5); ev(T(12), 'pop', 0.4); ev(T(16), 'whoosh', 0.5); ev(T(18), 'ding', 0.6)

# 3 REGALO 1: pacco + meme a due metà
def chart_half(bg, hit, t, t0, label_col):
    img = bg.copy(); d = ImageDraw.Draw(img); top, bot = 560, 1380
    dy = -120 if hit else 0
    pts = [(170, 700), (290, 820), (380, 760), (470, 980), (560, 1080), (620, 1040), (720, 820), (820, 640), (900, 600)]
    if hit: pts[4] = (560, 1180)
    pts = [(x, y + dy) for x, y in pts]; ys = 1150 + dy
    for xx in range(150, 930, 30): d.line([(xx, ys), (xx + 16, ys)], fill=Y.RED, width=5)
    d.text((910, ys + 40), 'STOP', font=Y.F(Y.BIG, 48), fill=Y.RED, anchor='rm')
    a = E((t - t0) / 1.4); n = max(2, int(len(pts) * a)); Y.stroke(d, pts[:n], 1, INK if not hit else Y.WHITE, 10, seed=4)
    if a > 0.62:
        if hit:
            Y.stamp(img, 'STOP PRESO', (340, 1110 + dy), 60, Y.RED, -6)
            Y.circle(ImageDraw.Draw(img), 560, 1175 + dy, 60, 40, E((t - t0 - 0.9) / 0.3), Y.GOLD, 6, 9)
        else:
            Y.hand(ImageDraw.Draw(img), 'per un pip!', (560, 1260), 60, INK, 1)
    if a >= 1: big(img, 'E POI PARTE' if hit else 'SALVO', (790, 1060 + dy), 64, Y.GOLD if hit else Y.GREEN_K)
    return img
def s3(t):
    if t < T(29):
        img = xmas_bg(t)
        img = SP(img, lambda b: big(b, 'PRIMO', (CX, 330), 130, SNOW), t, T(19), enter='drop', idle='float', seed=10)
        img = gift(img, CX, 900, 150, GC[0][0], GC[0][1], t, T(20), 1)
        if t > T(21):
            def card(b):
                d = ImageDraw.Draw(b); d.rounded_rectangle((170, 1130, 880, 1420), radius=26, fill=SNOW, outline=Y.GOLD, width=6)
                d.text((CX, 1200), 'UNO STOP CHE', font=Y.F(Y.BIG, 70), fill=INK, anchor='mm')
                if t > T(23): d.text((CX, 1285), 'NON SCATTA', font=Y.F(Y.BIG, 80), fill=XRED, anchor='mm')
                if t > T(25): d.text((CX, 1370), 'PER UN SOLO PIP', font=Y.F(Y.COND, 58), fill=INK, anchor='mm')
            img = SP(img, card, t, T(21), enter='rise', idle='float', seed=11)
        img = Y.camera(img, t, CUTS[2], punches=[T(20), T(24), T(28)], shakes=[T(28)])
        return img, True
    top = chart_half(Y.yellow_bg(), False, t, T(29), Y.GREEN_K)
    bot = chart_half(Y.term_bg(), True, t, T(29) + 0.2, Y.GOLD)
    img = Y.split_meme(top, bot, '', '', 1.0); d = ImageDraw.Draw(img)
    img.paste(top.crop((0, 480, Y.W, 600)), (0, 0)); img.paste(bot.crop((0, 480, Y.W, 600)), (0, 966))
    for lab, y in (('COSA VORREI', 150), ('COSA SUCCEDE', 1110)):
        tw = d.textlength(lab, font=Y.F(Y.BIG, 70)); d.rounded_rectangle((Y.W / 2 - tw / 2 - 26, y - 50, Y.W / 2 + tw / 2 + 26, y + 50), radius=14, fill=Y.WHITE, outline=INK, width=3)
        d.text((Y.W / 2, y), lab, font=Y.F(Y.BIG, 70), fill=Y.DARK, anchor='mm')
    img = Y.camera(img, t, T(29), punches=[T(32), T(34), T(37)], shakes=[T(34)])
    return img, True
ev(T(19), 'pop', 0.6); ev(T(20), 'trin', 0.6); ev(T(20) + 0.05, 'swoosh_up', 0.5); ev(T(21), 'pop', 0.5); ev(T(23), 'stamp', 0.6); ev(T(25), 'click', 0.4)
ev(T(29), 'glitch', 0.5); ev(T(29) + 0.05, 'swipe', 0.6); ev(T(32), 'alert', 0.5); ev(T(34), 'stamp', 0.8); ev(T(37), 'whoosh', 0.6); ev(T(39), 'ding', 0.5)

# 4 REGALO 2: NFP, candela con due spike + scossa
def s4(t):
    img = Y.yellow_bg()
    img = SP(img, lambda b: big(b, 'SECONDO', (CX, 300), 120, INK), t, T(42), enter='drop', idle='float', seed=12)
    if t < T(47):
        img = gift(img, CX, 760, 130, GC[1][0], GC[1][1], t, T(43), 2)
        if t > T(44): img = SP(img, lambda b: big(b, 'NFP', (CX, 1050), 170, XRED), t, T(44), enter='stamp', idle='breathe', seed=13, dur=0.3)
        if t > T(45): img = SP(img, lambda b: title(b, [('senza', 'serif', 80, INK), ('SPIKE', 'big', 130, INK)], 1260), t, T(45), enter='rise', idle='float', seed=14)
    else:
        d = ImageDraw.Draw(img); d.rounded_rectangle((190, 430, 890, 1180), radius=26, fill=(20, 19, 24))
        d.text((230, 470), 'XAUUSD · M1 · ESCE IL DATO', font=Y.F(Y.COND, 36), fill=Y.MUTE, anchor='lm')
        s = t - T(47); up = E(s / 0.5); dn = E((s - 0.6) / 0.5); cx = 540; mid = 800
        top = mid - 290 * up; botm = mid + 300 * dn
        d.line([(cx, top), (cx, max(mid + 40, botm))], fill=Y.WHITE, width=8)
        cc = mid + 20 * dn
        d.rectangle((cx - 50, min(mid, cc), cx + 50, max(mid, cc) + 6), fill=Y.RED if dn > 0.5 else Y.GREEN)
        if up > 0.9: Y.arrow(d, 680, 720, 680, 540, 1, Y.GREEN, 8, 2)
        if dn > 0.9: Y.arrow(d, 400, 880, 400, 1080, 1, Y.RED, 8, 3)
        if t > T(53): img = SP(img, lambda b: big(b, 'SU E GIÙ', (CX, 1290), 120, INK), t, T(53), enter='stamp', idle='wobble', seed=15, dur=0.3, amp=0.4)
        if t > T(56): img = SP(img, lambda b: Y.stamp(b, 'IN UN SECONDO', (CX, 1430), 70, XRED, -4), t, T(56), enter='stamp', idle='float', seed=16, dur=0.3)
        if T(52) < t < T(58) + 0.4: img = Y.shake(img, t, 12, 31)
    img = Y.camera(img, t, CUTS[3], punches=[T(44), T(46), T(49), T(55)], shakes=[T(44)])
    return img, False
ev(T(42), 'pop', 0.6); ev(T(43), 'trin', 0.6); ev(T(44), 'stamp', 0.8); ev(T(45), 'swoosh_up', 0.5); ev(T(47), 'alert', 0.6); ev(T(47) + 0.05, 'riser', 0.3)
ev(T(47) + 0.5, 'boom', 0.4); ev(T(47) + 1.1, 'boom', 0.5); ev(T(53), 'glitch', 0.5); ev(T(53) + 0.05, 'stamp', 0.6); ev(T(56), 'stamp', 0.7)

# 5 REGALO 3: spread, barre
def s5(t):
    img = xmas_bg(t, True)
    img = SP(img, lambda b: big(b, 'TERZO', (CX, 300), 120, SNOW), t, T(59), enter='drop', idle='float', seed=17)
    img = SP(img, lambda b: gift(b, 280, 560, 100, GC[2][0], GC[2][1], t, T(60), 3), t, T(59), enter='left', idle='float', seed=18)
    if t > T(61): img = SP(img, lambda b: (big(b, 'SPREAD', (680, 520), 100, SNOW), big(b, 'NORMALE', (680, 620), 90, Y.GOLD))[0], t, T(61), enter='right', idle='float', seed=19)
    if t > T(63):
        def bars(b):
            d = ImageDraw.Draw(b); d.rounded_rectangle((150, 800, 900, 1130), radius=24, fill=(10, 30, 18), outline=SNOW, width=3)
            items = [('NORMALE', 0.22, Y.GREEN, '')]
            if t > T(69): items.append(('NATALE', 0.95, Y.RED, ''))
            Y.h_bars(d, items, (190, 840, 860, 1090), t, T(63), 0.4, True)
        img = SP(img, bars, t, T(63), enter='rise', idle='float', seed=20)
    if t > T(71): img = SP(img, lambda b: big(b, 'SI ALLARGA', (CX, 1230), 100, SNOW), t, T(71), enter='pop', idle='float', seed=21)
    if t > T(72): img = SP(img, lambda b: Y.stamp(b, 'PROPRIO QUANDO ENTRI', (CX, 1380), 74, Y.GOLD, -4), t, T(72), enter='stamp', idle='wobble', seed=22, dur=0.3, amp=0.4)
    img = Y.camera(img, t, CUTS[4], punches=[T(60), T(62), T(65), T(71), T(74)], shakes=[T(72)])
    return Y.color_flash(img, t, [T(72)], Y.RED, 0.12, 0.22), True
ev(T(59), 'pop', 0.6); ev(T(60), 'trin', 0.6); ev(T(61), 'swipe', 0.5); ev(T(63), 'swoosh_up', 0.5); ev(T(65), 'ding', 0.5); ev(T(69), 'whoosh', 0.5); ev(T(71), 'pop', 0.6); ev(T(72), 'stamp', 0.8)

# 6 LOOP giallo
def s6(t):
    img = Y.yellow_bg()
    img = SP(img, lambda b: title(b, [('ma il', 'serif', 90, INK), ('REGALO', 'big', 150, INK)], 700), t, T(75), enter='drop', idle='float', seed=23)
    if t > T(78): img = Y.typewriter_big(img, 'PIÙ IMPORTANTE', (CX, 900), 130, XRED, t, T(78), per=0.04)
    if t > T(80): img = SP(img, lambda b: title(b, [("è l'ultimo", 'serif', 80, INK)], 1080), t, T(80), enter='rise', idle='float', seed=24)
    img = Y.camera(img, t, CUTS[5], punches=[T(77), T(79)], shakes=[T(79)])
    return img, False
ev(T(75), 'riser', 0.35); ev(T(77), 'pop', 0.6); [ev(T(78) + k * 0.04, 'tick', 0.2) for k in range(0, 14, 2)]; ev(T(79), 'boom', 0.4); ev(T(80), 'swoosh_up', 0.4)

# 7 REGALO 4: la pazienza
def s7(t):
    img = xmas_bg(t)
    if t > T(83): img = Y.light_beams(img, t, Y.GOLD, 3, 30)
    img = SP(img, lambda b: big(b, 'QUARTO', (CX, 280), 110, SNOW), t, T(82), enter='drop', idle='float', seed=25)
    if t < T(91):
        img = gift(img, CX, 640, 110, GC[3][0], GC[3][1], t, T(83), 4)
        if t > T(84): img = Y.glow_text(img, 'LA PAZIENZA', (CX, 900), 150, Y.GOLD)
        if t > T(86): img = SP(img, lambda b: title(b, [('di aspettare la', 'serif', 64, SNOW)], 1050), t, T(86), enter='rise', idle='float', seed=26)
        if t > T(88):
            def cdl(b):
                d = ImageDraw.Draw(b); d.rounded_rectangle((170, 1130, 880, 1420), radius=24, fill=(30, 10, 12), outline=Y.GOLD, width=4)
                a = E((t - T(88)) / 1.0); d.line([(330, 1170), (330, 1390)], fill=SNOW, width=6)
                d.rectangle((300, 1360 - 160 * a, 360, 1360), fill=Y.GREEN)
                d.text((420, 1230), 'CHIUSURA', font=Y.F(Y.BIG, 70), fill=SNOW, anchor='lm'); d.text((420, 1320), 'DELLA CANDELA', font=Y.F(Y.BIG, 60), fill=Y.GOLD, anchor='lm')
            img = SP(img, cdl, t, T(88), enter='rise', idle='float', seed=27)
    else:
        d = ImageDraw.Draw(img)
        def q(b):
            Y.quote(ImageDraw.Draw(b), ['questo non te lo porta', '', '*NESSUNO'], 600, size=86, col=SNOW, accent=Y.GOLD)
        img = SP(img, q, t, T(91), enter='pop', idle='float', seed=28)
        if t > T(97): img = SP(img, lambda b: title(b, [('lo puoi solo', 'serif', 70, SNOW), ('ALLENARE', 'big', 120, Y.GOLD)], 1100), t, T(97), enter='rise', idle='breathe', seed=29)
        if t > T(101): img = SP(img, lambda b: Y.stamp(b, 'UN TRADE ALLA VOLTA', (CX, 1300), 74, SNOW, -4), t, T(101), enter='stamp', idle='wobble', seed=30, dur=0.3, amp=0.4)
    img = Y.camera(img, t, CUTS[6], punches=[T(83), T(84), T(88), T(91), T(96), T(100), T(102)], shakes=[T(96)], push=0.03)
    return Y.color_flash(img, t, [T(84)], Y.GOLD, 0.16, 0.3), True
ev(T(82), 'pop', 0.6); ev(T(83), 'trin', 0.9); ev(T(83) + 0.05, 'riser', 0.3); ev(T(84), 'boom', 0.5); ev(T(86), 'swoosh_up', 0.4); ev(T(88), 'pop', 0.6); ev(T(89), 'click', 0.4)
ev(T(91), 'swipe', 0.6); ev(T(96), 'stamp', 0.6); ev(T(97), 'swoosh_up', 0.4); ev(T(100), 'ding', 0.6); ev(T(101), 'stamp', 0.7)

# 8 CTA giallo: lista con spunte
CTA = [(T(112), 'SEGUIMI'), (T(113), 'METTI MI PIACE'), (T(117), 'COMMENTA IL TUO REGALO'), (T(126), 'CONDIVIDILO')]
def s8(t):
    img = Y.yellow_bg()
    img = Y.typewriter_big(img, 'BUON NATALE', (CX, 300), 150, XRED, t, T(105), per=0.05)
    if t > T(107): img = SP(img, lambda b: title(b, [('se ti è stata', 'serif', 70, INK), ('UTILE', 'big', 100, INK)], 470), t, T(107), enter='rise', idle='float', seed=31)
    d = ImageDraw.Draw(img)
    if t > T(111):
        d.rounded_rectangle((130, 600, 910, 1100), radius=26, fill=(255, 250, 230), outline=INK, width=5)
        for i, (t0, lab) in enumerate(CTA):
            if t < t0: continue
            y = 690 + i * 115; c = E((t - t0) / 0.35)
            Y.icon(d, 'spunta', 210, y, 64, c, Y.GREEN_K, 9, 60 + i)
            d.text((270, y), lab, font=Y.F(Y.BIG, 60 if i != 2 else 54), fill=XRED if i == 2 else INK, anchor='lm')
    return Y.camera(img, t, CUTS[7], punches=[c for c, _ in CTA] + [T(121)], push=0.03), False
ev(T(105), 'trin', 0.8); [ev(T(105) + k * 0.1, 'tick', 0.2) for k in range(0, 11, 2)]; ev(T(107), 'swoosh_up', 0.4); ev(T(111), 'pop', 0.4)
for c, _ in CTA: ev(c, 'pop_hi', 0.7); ev(c + 0.05, 'click', 0.5)
ev(T(121), 'bubble', 0.6); ev(T(126) + 0.1, 'coin', 0.6)

# 9 INVITO IN PRIVATO (mondo Natale)
def bubble_icon(d, cx, cy, s, col):
    d.rounded_rectangle((cx - s, cy - s * 0.7, cx + s, cy + s * 0.55), radius=int(s * 0.35), outline=col, width=10)
    d.polygon([(cx - s * 0.45, cy + s * 0.5), (cx - s * 0.75, cy + s * 0.95), (cx - s * 0.1, cy + s * 0.5)], fill=col)
    for k in (-1, 0, 1): d.ellipse((cx + k * s * 0.45 - 12, cy - 12 - s * 0.08, cx + k * s * 0.45 + 12, cy + 12 - s * 0.08), fill=col)
def link_icon(d, cx, cy, s, col):
    for dx in (-0.35, 0.35): d.rounded_rectangle((cx + dx * s - s * 0.45, cy - s * 0.22, cx + dx * s + s * 0.45, cy + s * 0.22), radius=int(s * 0.22), outline=col, width=10)
def s9(t):
    img = xmas_bg(t)
    img = SP(img, lambda b: title(b, [('se vuoi più', 'serif', 76, SNOW), ('INFORMAZIONI', 'big', 104, Y.GOLD)], 330), t, T(131), enter='drop', idle='float', seed=34)
    if t > T(135):
        img = SP(img, lambda b: bubble_icon(ImageDraw.Draw(b), CX, 620, 130, SNOW) or b, t, T(135), enter='pop', idle='float', seed=35)
        img = SP(img, lambda b: big(b, 'SCRIVIMI IN PRIVATO', (CX, 860), 92, SNOW), t, T(135) + 0.1, enter='stamp', idle='breathe', seed=36, dur=0.3)
    if not TIKTOK and t > T(138):
        img = SP(img, lambda b: title(b, [('o', 'serif', 70, SNOW)], 1010), t, T(138), enter='pop', idle='float', seed=37)
        img = SP(img, lambda b: link_icon(ImageDraw.Draw(b), CX, 1160, 120, Y.GOLD) or b, t, T(141), enter='pop', idle='float', seed=38)
        img = SP(img, lambda b: big(b, 'CLICCA IL LINK IN BIO', (CX, 1330), 88, Y.GOLD), t, T(139), enter='stamp', idle='breathe', seed=39, dur=0.3)
    img = Y.camera(img, t, CUTS[8], punches=[T(134), T(135), T(141)], push=0.03)
    return img, True
ev(T(131), 'pop'); ev(T(134), 'pop_hi', 0.5); ev(T(135), 'bubble'); ev(T(135) + 0.1, 'stamp', 0.6)
if not TIKTOK: ev(T(138), 'pop', 0.5); ev(T(141), 'click', 0.7); ev(T(139), 'stamp', 0.6)

def outro(t):
    c = CUTS[-2]; s = t - c; img = Y.night_bg(t); img = Y.light_beams(img, t); img = snow(img, t)
    img = Y.pulse_rings(img, Y.W // 2, 700, s, Y.GOLD, 1.4, 3, 420)
    img = Y.logo_reveal(img, t, c + 0.05, Y.W // 2, 700, 400)
    img = Y.telegram_cta(img, t, c + 1.2, 1150, line='' if TIKTOK else 'CERCAMI SU TELEGRAM')
    img = Y.camera(img, t, c, punches=[c + 0.6, c + 1.75], shakes=[c + 1.75], push=0.05)
    return Y.flash(img, t, [c], 0.18), True
c = CUTS[-2]
ev(c, 'boom', 0.8); ev(c + 0.05, 'whoosh', 0.8); ev(c + 0.6, 'trin', 0.8); ev(c + 0.75, 'swoosh_up', 0.5); ev(c + 1.2, 'whoosh', 0.9); ev(c + 1.45, 'pop'); ev(c + 1.75, 'stamp', 0.7); ev(c + 1.8, 'coin')
for c in CUTS[1:-1]: ev(c - 0.15, 'swipe', 0.7)

SC = [s1, s2, s3, s4, s5, s6, s7, s8, s9]
def scene(t):
    for i in range(len(SC)):
        if CUTS[i] <= t < CUTS[i + 1]: return SC[i](t)
    return outro(t)
TF = {'push': tr_push, 'push_v': lambda a, b, p: tr_push(a, b, p, True), 'doors': tr_doors, 'pixel': tr_pixel, 'flip': tr_flip, 'iris': tr_iris}
def frame(t):
    img, dark = scene(t)
    for i, c in enumerate(CUTS[1:-1]):
        if c <= t < c + TD and i < len(TRANS):
            prev, _ = scene(c - 0.01); img = TF[TRANS[i]](prev, img, (t - c) / TD)
    if T(29) <= t < CUTS[3]:
        ImageDraw.Draw(img).rectangle((0, 905, Y.W, 1015), fill=Y.DARK)
        Y.captions(img, t, WORDS, G, KEYS, True, y=960)
    else:
        Y.captions(img, t, WORDS, G, KEYS, dark, end=CUTS[7] - 0.05)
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
NAME = 'yardfx_meme_regali_25dic'
if __name__ == '__main__':
    m = sys.argv[1]; tag = 'tt' if TIKTOK else 'ig'
    if m == 'preview':
        Y.contact_sheet(frame, [float(x) for x in sys.argv[2:]], os.path.join(D, 'preview.png'), w=int(os.environ.get('PW', '180')))
    elif m == 'main':
        enc(os.path.join(D, 'main.mp4'), 0, int(CUTS[8] * Y.FPS))
    elif m == 'tail':
        enc(os.path.join(D, f'tail_{tag}.mp4'), int(CUTS[8] * Y.FPS), int(DUR * Y.FPS))
    elif m == 'mix':
        S.music_carillon(os.path.join(D, f'base_{tag}.wav'), DUR, seed=25)
        v = os.path.join(D, 'voce.mp3')
        if TIKTOK:
            v = os.path.join(D, 'voce_tt.wav'); Y.cut_voice(os.path.join(D, 'voce.mp3'), WORDS, LAST_TT, v)
        a = S.mix(os.path.join(D, f'audio_{tag}.m4a'), DUR, voce=v, musica=os.path.join(D, f'base_{tag}.wav'), eventi=EV, music_db=-20)
        lst = os.path.join(D, f'list_{tag}.txt'); open(lst, 'w').write(f"file 'main.mp4'\nfile 'tail_{tag}.mp4'\n")
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-i', a, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'copy', '-shortest', '-movflags', '+faststart',
                        os.path.join(D, f'{NAME}_{"tiktok" if TIKTOK else "instagram"}.mp4')], check=True)
        print('ok', DUR, len(EV))
