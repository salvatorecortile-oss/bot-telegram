"""Checklist gratuita delle strategie base YardFX (quella che si manda in DM a chi commenta CHECKLIST).
Pagine 1080x1350 (4:5, si mandano come foto in DM su Instagram e TikTok) + un PDF unico.
Uso: python checklist_strategie.py CARTELLA_DI_USCITA
Quando esce una nuova Strategia base, aggiungila in STRATS e rigenera."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')); import yardfx as Y
from PIL import Image, ImageDraw
W, H = 1080, 1350
OUT = sys.argv[1] if len(sys.argv) > 1 else '.'
BADGE = Image.open(os.path.join(os.path.dirname(Y.__file__), 'logo_yardfx_badge.png')).convert('RGBA')

STRATS = [
    ('1', "L'RSI", 'Time frame M15 · RSI a 14 periodi (da 0 a 100: sotto 30 ipervenduto, sopra 70 ipercomprato)',
     ["L'RSI scende sotto 30 e poi risale sopra 30", 'Entro buy a candela chiusa', "Stop loss sotto l'ultimo minimo", 'Take profit: 2 volte il rischio'],
     ["L'RSI sale sopra 70 e poi riscende sotto 70", 'Entro sell a candela chiusa', "Stop loss sopra l'ultimo massimo", 'Take profit: 2 volte il rischio'],
     "In un trend forte l'RSI resta sopra 70 (o sotto 30) per ore", 'Non operare contro il trend: guarda prima la direzione su H1'),
    ('2', 'Supporto, resistenza e pin bar', 'Pin bar: candela con una coda lunga = il livello ha respinto il prezzo',
     ['Il prezzo arriva sul supporto', 'Chiude una pin bar con la coda lunga verso il basso', 'Entro buy. Stop loss oltre la coda', 'Take profit: la resistenza'],
     ['Il prezzo arriva sulla resistenza', "Chiude una pin bar con la coda lunga verso l'alto", 'Entro sell. Stop loss oltre la coda', 'Take profit: il supporto'],
     'Entrare prima che la candela chiuda', 'La coda si vede davvero solo alla chiusura: entro solo a candela chiusa'),
    ('3', 'Incrocio EMA 9 / 21 + EMA 200', 'EMA 9 veloce · EMA 21 lenta · EMA 200 = direzione',
     ['La EMA 9 incrocia sopra la EMA 21', 'Il prezzo è sopra la EMA 200', "Entro buy. Stop loss sotto l'ultimo minimo", 'Take profit: 2 volte il rischio'],
     ['La EMA 9 incrocia sotto la EMA 21', 'Il prezzo è sotto la EMA 200', "Entro sell. Stop loss sopra l'ultimo massimo", 'Take profit: 2 volte il rischio'],
     'In laterale gli incroci sono falsi segnali', 'Se il prezzo gira intorno alla EMA 200 e lei è piatta, non opero'),
    ('4', 'La scatola asiatica', "Dall'1:00 alle 8:00 (ora italiana) segno massimo e minimo: è la scatola",
     ['Una candela M15 chiude sopra il massimo', 'Entro buy. Stop loss dentro la scatola', "Take profit: l'altezza della scatola, sopra il massimo"],
     ['Una candela M15 chiude sotto il minimo', 'Entro sell. Stop loss dentro la scatola', "Take profit: l'altezza della scatola, sotto il minimo"],
     'La finta rottura: la candela esce e poi rientra', 'Entro solo a candela chiusa fuori. Se la candela dopo rientra, non entro'),
    ('5', 'Trend su H1, entrata su M15', 'H1 = direzione · M15 = momento di entrata · EMA 50 su M15',
     ['H1: massimi e minimi crescenti', "Su M15 il prezzo torna sull'EMA 50 e riparte in su", 'Entro buy. Stop loss sotto il minimo del ritracciamento', 'Take profit: almeno 2 volte il rischio'],
     ['H1: massimi e minimi decrescenti', "Su M15 il prezzo risale sull'EMA 50 e riparte in giù", 'Entro sell. Stop loss sopra il massimo del ritracciamento', 'Take profit: almeno 2 volte il rischio'],
     'Entrare contro il trend di H1', 'Prima guardo H1. Se va di lato (laterale), non opero'),
    ('6', 'La divergenza RSI', 'Time frame M15 · il prezzo continua ma l\'RSI no: la spinta si sta esaurendo',
     ['Prezzo: minimo più basso. RSI: minimo più alto', 'Candela di conferma verde chiusa: entro buy a mercato', "Stop loss sotto l'ultimo minimo", 'Take profit: almeno 2 volte il rischio'],
     ['Prezzo: massimo più alto. RSI: massimo più basso', 'Candela di conferma rossa chiusa: entro sell a mercato', "Stop loss sopra l'ultimo massimo", 'Take profit: almeno 2 volte il rischio'],
     'In un trend forte la divergenza si ripete e il prezzo continua', 'Entro solo a candela chiusa e solo vicino a un supporto o a una resistenza'),
    ('7', 'Il ritracciamento di Fibonacci', 'H1 = direzione · M15 = Fibonacci ed entrata · zona 50% - 61,8%',
     ['H1: massimi e minimi crescenti', 'Fibonacci dal minimo al massimo della spinta', 'Il prezzo torna nella zona e chiude una candela verde: entro buy a mercato', 'Stop loss sotto il minimo della spinta · Take profit sul massimo precedente'],
     ['H1: massimi e minimi decrescenti', 'Fibonacci dal massimo al minimo della spinta', 'Il prezzo risale nella zona e chiude una candela rossa: entro sell a mercato', 'Stop loss sopra il massimo della spinta · Take profit sul minimo precedente'],
     'Usare Fibonacci in laterale, senza una spinta chiara', 'Lo traccio solo dopo una spinta netta, a favore del trend di H1'),
    ('8', 'Doppio minimo e doppio massimo', 'Time frame M15, sopra un livello importante di H1 · il prezzo sbatte due volte sullo stesso punto',
     ['Due minimi quasi uguali con un massimo in mezzo', 'Una candela M15 chiude sopra quel massimo: entro buy a mercato', 'Stop loss sotto i due minimi', "Take profit: l'altezza della figura, misurata dalla rottura"],
     ['Due massimi quasi uguali con un minimo in mezzo', 'Una candela M15 chiude sotto quel minimo: entro sell a mercato', 'Stop loss sopra i due massimi', "Take profit: l'altezza della figura, verso il basso"],
     'Entrare sul secondo minimo (o massimo) prima della rottura', 'Aspetto la chiusura della candela oltre il livello in mezzo'),
    ('9', 'Rottura e retest', 'H1 = direzione · M15 = entrata · il livello dove il prezzo si è fermato più volte',
     ['H1: massimi e minimi crescenti', 'Candela M15 chiusa sopra la resistenza: rottura, non entro', 'Retest: torna sul livello e chiude verde sopra. Entro buy', 'Stop loss sotto il livello · Take profit: 2 volte il rischio'],
     ['H1: massimi e minimi decrescenti', 'Candela M15 chiusa sotto il supporto: rottura, non entro', 'Retest: torna sul livello e chiude rossa sotto. Entro sell', 'Stop loss sopra il livello · Take profit: 2 volte il rischio'],
     'Entrare sulla candela della rottura: spesso è una falsa rottura', 'Aspetto il retest e la candela di conferma. Se H1 è laterale, non opero'),
    ('10', "Lo stop con l'ATR", "ATR = quanto si muove in media una candela · M15 a 14 periodi (se segna 6, la candela si muove in media di 6 dollari)",
     ["Trovo l'ultimo minimo (esempio: 3.700)", "Calcolo 1,5 × ATR: con ATR 6 sono 9 dollari", 'Stop loss sotto il minimo di 9 dollari: 3.691', 'Take profit: 2 volte il rischio'],
     ["Trovo l'ultimo massimo (esempio: 3.750)", "Calcolo 1,5 × ATR: con ATR 6 sono 9 dollari", 'Stop loss sopra il massimo di 9 dollari: 3.759', 'Take profit: 2 volte il rischio, verso il basso'],
     'Lo stop a pochi dollari «così perdo poco»: con le news basta un\'ombra e sei fuori', "Lo stop va dove l'idea è sbagliata. Se il rischio è troppo, riduco i lotti, non lo stop"),
    ('11', 'Londra o New York?', "Londra alle 9:00, New York 14:30-15:30 (ora italiana) · H1 = direzione · M15 = entrata",
     ['H1 rialzista. Segno massimo e minimo della notte', 'M15 chiude sopra il massimo: buy limit sul massimo (retest)', "Stop loss sotto l'ultimo minimo · Take profit: 2 volte il rischio"],
     ['H1 ribassista. A New York uso il range della mattina', 'M15 chiude sotto il minimo: sell limit sul minimo (retest)', "Stop loss sopra l'ultimo massimo · Take profit: 2 volte il rischio"],
     'Operare quando il mercato dorme: pausa pranzo (12-14) e sera dopo le 19', 'Opero solo nelle due finestre. Se H1 è laterale, non opero'),
    ('12', 'Le bande di Bollinger', "Solo in laterale · bande a 20 periodi e 2 deviazioni · linea di mezzo = media delle ultime 20 candele",
     ['H1: niente massimi e minimi crescenti, il prezzo rimbalza tra due livelli (laterale)', 'Su M15 la candela tocca la banda bassa e chiude dentro', 'Entro buy a mercato. Stop loss sotto il minimo', 'Take profit: la linea di mezzo'],
     ['H1: laterale, come per il buy', 'Su M15 la candela tocca la banda alta e chiude dentro', 'Entro sell a mercato. Stop loss sopra il massimo', 'Take profit: la linea di mezzo'],
     'Usarla quando parte un trend: le bande si allargano e le candele chiudono fuori, una dopo l\'altra', 'Se le bande si aprono, non opero contro'),
    ('13', 'Break-even e chiusure parziali', "Gestione del trade · 1R = distanza tra entrata e stop loss (quanto rischio)",
     ['Il prezzo sale di 1R dalla mia entrata', 'Chiudo metà posizione', "Sposto lo stop loss all'entrata (pareggio)", 'Il resto va al take profit (es. 2R)'],
     ['Il prezzo scende di 1R dalla mia entrata', 'Chiudo metà posizione', "Sposto lo stop loss all'entrata, sopra il prezzo", 'Il resto va al take profit (es. 2R)'],
     'Spostare lo stop a pareggio troppo presto: un piccolo ritracciamento ti chiude e poi il prezzo va al target senza di te', 'Sposto lo stop solo dopo +1R e solo quando il prezzo ha superato un livello'),
]
PRIMA = ['Ho guardato la direzione su H1. Se è laterale, non opero',
         'So su quale time frame entro (di solito M15)',
         'Ho controllato il calendario: niente notizie forti nelle prossime ore',
         'Entro solo a candela chiusa, mai a metà candela',
         'Lo stop loss è deciso PRIMA di entrare',
         'Il take profit vale almeno 2 volte il rischio (o è un livello chiaro)',
         'Rischio al massimo l\'1% del conto in questa operazione',
         'Scrivo il trade nel mio journal, anche se va male']

def paper():
    return Y.grid_paper().crop((0, 0, W, H))
def wrap(d, s, font, maxw):
    out, line = [], ''
    for w in s.split():
        t = (line + ' ' + w).strip()
        if d.textlength(t, font=font) <= maxw: line = t
        else: out.append(line); line = w
    out.append(line); return out
def badge(img, cx, cy, size):
    b = BADGE.resize((size, int(size * BADGE.height / BADGE.width)), Image.LANCZOS); img.paste(b, (int(cx - b.width / 2), int(cy - b.height / 2)), b)
def footer(d, n):
    d.text((60, H - 46), 'Esempi didattici, non consigli finanziari. Il trading comporta rischi.', font=Y.F(Y.COND, 26), fill=Y.MUTE, anchor='lm')
    d.text((W - 60, H - 46), f'@yard.fx · {n}', font=Y.F(Y.COND, 28), fill=Y.GOLDK, anchor='rm')
def block(d, y, title, col, lines, w=960):
    f = Y.F(Y.SANS, 33); rows = []
    for s in lines: rows += [(k == 0, r) for k, r in enumerate(wrap(d, s, f, w - 110))]
    h = 76 + len(rows) * 42 + 14
    d.rounded_rectangle((60, y, 60 + w, y + h), radius=22, fill=Y.WHITE, outline=col, width=5)
    d.rounded_rectangle((60, y, 60 + w, y + 62), radius=22, fill=col); d.rectangle((60, y + 40, 60 + w, y + 62), fill=col)
    d.text((90, y + 32), title, font=Y.F(Y.BIG, 42), fill=Y.WHITE, anchor='lm')
    yy = y + 98
    for first, r in rows:
        if first: d.ellipse((92, yy - 7, 106, yy + 7), fill=col)
        d.text((126, yy), r, font=f, fill=Y.INK, anchor='lm'); yy += 42
    return y + h

pages = []
# copertina
img = paper(); d = ImageDraw.Draw(img); badge(img, W // 2, 250, 330)
Y.mixed_title(d, [('la', 'serif', 100, Y.INK), ('CHECKLIST', 'big', 150, Y.GOLDK)], 600)
d.text((W // 2, 700), 'delle strategie base', font=Y.F(Y.SERIF, 84), fill=Y.INK, anchor='mm')
d.text((W // 2, 830), f'{len(STRATS)} STRATEGIE SULL\'ORO (XAUUSD)', font=Y.F(Y.BIG, 70), fill=Y.INK, anchor='mm')
d.text((W // 2, 905), 'regole per comprare e per vendere, stop loss, take profit, trappole', font=Y.F(Y.SANS, 32), fill=Y.MUTE, anchor='mm')
Y.stamp(img, 'GRATIS', (W // 2, 1060), 100, Y.RED, -4)
d = ImageDraw.Draw(img); footer(d, 1); pages.append(img)
# prima di ogni operazione
img = paper(); d = ImageDraw.Draw(img); badge(img, W - 120, 110, 140)
Y.mixed_title(d, [('prima di ogni', 'serif', 80, Y.INK)], 130, cx=470); d.text((470, 215), 'OPERAZIONE', font=Y.F(Y.BIG, 110), fill=Y.GOLDK, anchor='mm')
y = 300; f = Y.F(Y.SANS, 34)
for s in PRIMA:
    rows = wrap(d, s, f, 820)
    d.rounded_rectangle((60, y, 1020, y + 40 + 46 * len(rows)), radius=18, fill=Y.WHITE, outline=(200, 200, 205), width=3)
    d.rounded_rectangle((86, y + 22, 128, y + 64), radius=8, outline=Y.GREEN_K, width=5)
    for k, r in enumerate(rows): d.text((156, y + 43 + 46 * k), r, font=f, fill=Y.INK, anchor='lm')
    y += 40 + 46 * len(rows) + 10
footer(d, 2); pages.append(img)
# una pagina per strategia
for i, (n, name, intro, buy, sell, trap, fix) in enumerate(STRATS):
    img = paper(); d = ImageDraw.Draw(img); badge(img, W - 110, 105, 130)
    d.text((60, 70), f'STRATEGIA BASE #{n}', font=Y.F(Y.COND, 40), fill=Y.GOLDK, anchor='lm')
    tf = Y.F(Y.BIG, 74 if len(name) < 22 else (60 if len(name) < 27 else 52)); d.text((60, 140), name.upper(), font=tf, fill=Y.INK, anchor='lm')
    yy = 205
    for r in wrap(d, intro, Y.F(Y.SERIF, 38), 900): d.text((60, yy), r, font=Y.F(Y.SERIF, 38), fill=Y.MUTE, anchor='lm'); yy += 44
    y = yy + 14
    y = block(d, y, 'BUY · PER COMPRARE', Y.GREEN_K, buy) + 18
    y = block(d, y, 'SELL · PER VENDERE', Y.RED, sell) + 18
    f = Y.F(Y.SANS, 33); tr = wrap(d, 'Trappola: ' + trap, f, 880); fx = wrap(d, 'Come evitarla: ' + fix, f, 880)
    h = 30 + 44 * (len(tr) + len(fx)) + 20
    d.rounded_rectangle((60, y, 1020, y + h), radius=22, fill=(255, 246, 220), outline=Y.GOLDK, width=4)
    yy = y + 40
    for r in tr: d.text((90, yy), r, font=f, fill=Y.RED, anchor='lm'); yy += 44
    for r in fx: d.text((90, yy), r, font=f, fill=Y.GREEN_K, anchor='lm'); yy += 44
    if y + h > H - 80: print('ATTENZIONE pagina troppo piena:', n, y + h)
    footer(d, i + 3); pages.append(img)
# chiusura
img = paper(); d = ImageDraw.Draw(img); badge(img, W // 2, 300, 360)
Y.mixed_title(d, [('la regola', 'serif', 90, Y.INK), ("D'ORO", 'big', 120, Y.GOLDK)], 640)
d.text((W // 2, 760), "mai più dell'1% del conto per operazione", font=Y.F(Y.SERIF, 56), fill=Y.INK, anchor='mm')
d.text((W // 2, 900), 'Prova ogni strategia su un conto demo', font=Y.F(Y.SANS, 38), fill=Y.INK, anchor='mm')
d.text((W // 2, 950), 'prima di usare soldi veri.', font=Y.F(Y.SANS, 38), fill=Y.INK, anchor='mm')
d.text((W // 2, 1080), 'Nuove strategie ogni settimana su @yard.fx', font=Y.F(Y.BIG, 50), fill=Y.GOLDK, anchor='mm')
footer(d, len(pages) + 1); pages.append(img)

os.makedirs(OUT, exist_ok=True)
for k, p in enumerate(pages): p.save(os.path.join(OUT, f'checklist_{k + 1:02d}.png'))
pages[0].save(os.path.join(OUT, 'Checklist_strategie_YardFX.pdf'), save_all=True, append_images=pages[1:], resolution=150)
print(len(pages), 'pagine')
