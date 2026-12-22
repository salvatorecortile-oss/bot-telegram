"""Musica di fondo ed effetti sonori YardFX, generati da zero (nessun copyright).
uso:  import suoni as S
      S.music('base.wav', durata, bpm=96, mood='tensione'|'positivo'|'calmo')
      eventi = [(1.2,'pop'), (3.0,'whoosh'), (4.1,'ding'), ...]
      S.mix('finale.m4a', durata, voce='voce.mp3', musica='base.wav', eventi=eventi)
Basi: music (trap), music_cinematic, music_minimal, music_deep, music_lofi, music_synth, music_clock, music_keys
       e GENERI NUOVI con strumenti diversi: music_carillon (valzer natalizio), music_guitar (chitarra acustica), music_chip (8-bit), music_swing (jazz),
       music_dembow (latino), music_piano (ballad), music_pizzicato (investigativo)
Effetti: pop, pop_hi, whoosh, swoosh_up, ding, trin, coin, stamp, boom, click, tick, riser, glitch, swipe, bubble, alert
"""
import numpy as np, subprocess, wave, math, random
SR = 44100

def _t(d): return np.arange(int(SR * d)) / SR
def _env(n, a=0.005, r=0.2):
    t = np.arange(n) / SR; e = np.minimum(1, t / max(a, 1e-4)) * np.exp(-t / max(r, 1e-4)); return e
def _noise(d, seed=0): return np.random.default_rng(seed).uniform(-1, 1, int(SR * d))
def _lp(x, k):  # passa-basso semplice (media mobile esponenziale)
    y = np.empty_like(x); acc = 0.0
    for i, v in enumerate(x): acc += k * (v - acc); y[i] = acc
    return y
def _hp(x, k): return x - _lp(x, k)

def pop(pitch=1.0):
    t = _t(0.12); f = 900 * pitch * np.exp(-t * 30) + 250 * pitch
    return 0.8 * np.sin(2 * np.pi * np.cumsum(f) / SR) * _env(len(t), 0.002, 0.03)
def pop_hi(): return pop(1.6)
def bubble():
    t = _t(0.15); f = 300 + 1400 * (t / 0.15) ** 0.6
    return 0.6 * np.sin(2 * np.pi * np.cumsum(f) / SR) * _env(len(t), 0.003, 0.05)
def click():
    n = _noise(0.02, 3) * _env(int(SR * 0.02), 0.0005, 0.004); return 0.7 * _hp(n, 0.3)
def tick(): return 0.5 * np.sin(2 * np.pi * 2400 * _t(0.03)) * _env(int(SR * 0.03), 0.0005, 0.008)
def ding(freq=1318.5):
    t = _t(1.2); x = sum(a * np.sin(2 * np.pi * freq * m * t) for a, m in [(1, 1), (0.5, 2.76), (0.25, 5.4), (0.15, 8.9)])
    return 0.35 * x * _env(len(t), 0.002, 0.35)
def trin():
    a = ding(1760); b = ding(2349); out = np.zeros(len(a) + int(SR * 0.09)); out[:len(a)] += a; out[int(SR * 0.09):] += b * 0.9; return out * 0.8
def coin():
    a = ding(1975) * 0.7; b = ding(2637) * 0.7; out = np.zeros(len(a) + int(SR * 0.06)); out[:len(a)] += a; out[int(SR * 0.06):] += b; return out
def whoosh(d=0.45, up=True):
    n = _noise(d, 5); t = _t(d); k = 0.02 + 0.25 * (t / d if up else 1 - t / d)
    y = np.empty_like(n); acc = 0.0
    for i, v in enumerate(n): acc += k[i] * (v - acc); y[i] = acc
    env = np.sin(np.pi * t / d) ** 2; return 1.6 * y * env
def swoosh_up(): return whoosh(0.35, True)
def swipe(): return whoosh(0.25, False)
def stamp():
    t = _t(0.35); body = np.sin(2 * np.pi * (70 + 60 * np.exp(-t * 25)) * t) * _env(len(t), 0.001, 0.12)
    sn = _lp(_noise(0.35, 7), 0.25) * _env(len(t), 0.001, 0.04)
    return 0.9 * body + 0.6 * sn
def boom():
    t = _t(1.0); return 0.95 * np.sin(2 * np.pi * (45 + 80 * np.exp(-t * 18)) * t) * _env(len(t), 0.002, 0.35)
def riser(d=1.0):
    t = _t(d); f = 200 + 1600 * (t / d) ** 2; tone = np.sin(2 * np.pi * np.cumsum(f) / SR) * 0.25
    return (tone + 0.4 * _hp(_noise(d, 11), 0.2) * (t / d)) * (t / d) ** 1.5
def glitch():
    r = np.random.default_rng(13); out = []
    for _ in range(6):
        seg = r.uniform(-1, 1, int(SR * 0.018)) * r.uniform(0.3, 0.8)
        if r.random() < 0.5: seg = np.sign(np.sin(2 * np.pi * r.uniform(200, 900) * _t(0.018))) * 0.4
        out.append(seg)
    return np.concatenate(out)
def alert():
    t = _t(0.5); x = np.sin(2 * np.pi * 880 * t) * (t < 0.12) + np.sin(2 * np.pi * 1175 * t) * ((t > 0.15) & (t < 0.3))
    return 0.35 * x * _env(len(t), 0.002, 0.4)

SFX = {'pop': pop, 'pop_hi': pop_hi, 'bubble': bubble, 'click': click, 'tick': tick, 'ding': ding, 'trin': trin, 'coin': coin,
       'whoosh': whoosh, 'swoosh_up': swoosh_up, 'swipe': swipe, 'stamp': stamp, 'boom': boom, 'riser': riser, 'glitch': glitch, 'alert': alert}

# ---------------- musica ----------------
def _kick():
    t = _t(0.4); return np.sin(2 * np.pi * (50 + 110 * np.exp(-t * 30)) * t) * _env(len(t), 0.001, 0.15)
def _snare():
    t = _t(0.25); return 0.5 * _hp(_noise(0.25, 21), 0.35) * _env(len(t), 0.001, 0.07) + 0.3 * np.sin(2 * np.pi * 190 * t) * _env(len(t), 0.001, 0.05)
def _hat(o=False):
    d = 0.12 if o else 0.04; return 0.25 * _hp(_noise(d, 31), 0.6) * _env(int(SR * d), 0.0005, d / 3)
def _note(freq, d, kind='pad'):
    t = _t(d)
    if kind == 'pad':
        x = sum(np.sin(2 * np.pi * freq * m * t + m) / m for m in (1, 2, 3)) * 0.3
        return x * np.minimum(1, t / 0.4) * np.minimum(1, (d - t) / 0.4)
    if kind == 'bass': return 0.7 * np.tanh(2 * np.sin(2 * np.pi * freq * t)) * _env(len(t), 0.005, d * 0.6)
    if kind == 'pluck': return 0.3 * (np.sin(2 * np.pi * freq * t) + 0.4 * np.sin(4 * np.pi * freq * t)) * _env(len(t), 0.002, 0.18)
def _hz(semi): return 440 * 2 ** (semi / 12)

MOODS = {   # accordi in semitoni rispetto a La 440 (A)
    'tensione': [[-12, -9, -5], [-16, -12, -9], [-19, -15, -12], [-14, -10, -7]],   # Am F D(m) G
    'positivo': [[-9, -5, -2], [-14, -10, -7], [-12, -9, -5], [-16, -12, -9]],
    'calmo':    [[-12, -9, -5], [-17, -14, -10], [-16, -12, -9], [-14, -10, -7]],
}
def music(out, dur, bpm=96, mood='tensione', seed=1):
    """base trap/lo-fi: cassa, rullante, charleston, basso, accordi e arpeggio. Volume pensato per stare sotto la voce."""
    beat = 60 / bpm; n = int(SR * (dur + 1)); mix = np.zeros(n); r = random.Random(seed)
    def add(sig, at, g=1.0):
        i = int(at * SR); j = min(n, i + len(sig))
        if i < n: mix[i:j] += g * sig[:j - i]
    chords = MOODS[mood]; bar = 4 * beat; nb = int(dur / bar) + 2
    for b in range(nb):
        t0 = b * bar; ch = chords[b % len(chords)]
        for s in ch: add(_note(_hz(s + 12), bar, 'pad'), t0, 0.22)
        add(_note(_hz(ch[0] - 12), beat * 1.5, 'bass'), t0, 0.5); add(_note(_hz(ch[0] - 12), beat, 'bass'), t0 + beat * 2.5, 0.45)
        for k in range(8):
            add(_note(_hz(ch[k % 3] + 24), beat / 2, 'pluck'), t0 + k * beat / 2, 0.12)
        intro = b == 0
        for k in range(4):
            if not intro or k >= 2: add(_kick(), t0 + k * beat, 0.8 if k in (0, 2) else 0.0)
            if k in (1, 3) and not intro: add(_snare(), t0 + k * beat, 0.55)
        if not intro: add(_kick(), t0 + 3.5 * beat, 0.5)
        for k in range(16 if not intro else 0):
            add(_hat(k % 8 == 6), t0 + k * beat / 4, 0.5 if k % 2 == 0 else 0.3)
    mix = mix[:int(SR * dur)]
    fade = int(SR * 1.5); mix[-fade:] *= np.linspace(1, 0, fade)
    _write(out, mix / (np.max(np.abs(mix)) + 1e-9) * 0.8)
    return out

def music_cinematic(out, dur, bpm=76, seed=2):
    """base CINEMATICA lenta (dal video 'poster' del 18/11): drone scuro, sub-basso lungo, cassa rada e pianoforte a gocce.
    Per ganci drammatici, strategie 'serie', mindset. Meno ritmo della trap: lascia spazio alla voce."""
    beat = 60 / bpm; n = int(SR * (dur + 1)); mix = np.zeros(n); r = random.Random(seed)
    def add(sig, at, g=1.0):
        i = int(at * SR); j = min(n, i + len(sig))
        if i < n: mix[i:j] += g * sig[:j - i]
    prog = [[-12, -9, -5], [-17, -12, -8], [-14, -10, -7], [-19, -15, -12]]; bar = 4 * beat
    for b in range(int(dur / bar) + 2):
        t0 = b * bar; ch = prog[b % 4]
        for s in ch: add(_note(_hz(s), bar * 1.1, 'pad'), t0, 0.3)
        add(_note(_hz(ch[0] - 24), bar, 'bass'), t0, 0.55)
        if b > 0: add(_kick(), t0, 0.9); add(_kick(), t0 + 2.5 * beat, 0.5)
        for k in range(3): add(_note(_hz(ch[r.randrange(3)] + 24), beat * 1.5, 'pluck'), t0 + r.choice([0.5, 1.5, 2, 3]) * beat, 0.16)
        if b > 1:
            for k in range(8): add(_hat(False), t0 + k * beat / 2, 0.18)
    mix = mix[:int(SR * dur)]; fade = int(SR * 1.5); mix[-fade:] *= np.linspace(1, 0, fade)
    _write(out, mix / (np.max(np.abs(mix)) + 1e-9) * 0.8); return out

def music_minimal(out, dur, bpm=104, seed=3):
    """base MINIMAL (dai video 'analista' del 18/11): solo un pad morbido e un tic regolare tipo orologio.
    Per spiegoni con tanti numeri e grafici (cascata, griglia 10x10): la voce è protagonista."""
    beat = 60 / bpm; n = int(SR * (dur + 1)); mix = np.zeros(n)
    def add(sig, at, g=1.0):
        i = int(at * SR); j = min(n, i + len(sig))
        if i < n: mix[i:j] += g * sig[:j - i]
    prog = [[-12, -8, -5], [-10, -7, -3]]; bar = 4 * beat
    for b in range(int(dur / bar) + 2):
        t0 = b * bar; ch = prog[b % 2]
        for s in ch: add(_note(_hz(s + 12), bar, 'pad'), t0, 0.2)
        for k in range(4): add(_hat(False), t0 + k * beat, 0.35 if k % 2 == 0 else 0.2)
        add(_note(_hz(ch[0] - 12), beat, 'bass'), t0, 0.25)
    mix = mix[:int(SR * dur)]; fade = int(SR * 1.5); mix[-fade:] *= np.linspace(1, 0, fade)
    _write(out, mix / (np.max(np.abs(mix)) + 1e-9) * 0.7); return out

def music_deep(out, dur, bpm=120, seed=4):
    """base DEEP HOUSE morbida (02/12/2026, per variare): cassa dritta in quattro, charleston aperto in levare, battito di mani
    sul 2 e sul 4, accordi a stacco in levare e basso sincopato. Più luminosa e ritmata della trap: per strategie e lezioni."""
    beat = 60 / bpm; n = int(SR * (dur + 1)); mix = np.zeros(n); r = random.Random(seed)
    def add(sig, at, g=1.0):
        i = int(at * SR); j = min(n, i + len(sig))
        if i < n: mix[i:j] += g * sig[:j - i]
    prog = [[-16, -12, -9, -5], [-14, -10, -7, -2], [-17, -13, -10, -5], [-12, -9, -5, -2]]; bar = 4 * beat
    for b in range(int(dur / bar) + 2):
        t0 = b * bar; ch = prog[b % 4]; intro = b == 0
        for k in range(4):
            if not intro: add(_kick(), t0 + k * beat, 0.75)
            add(_hat(True), t0 + k * beat + beat / 2, 0.35)
            if k in (1, 3) and not intro: add(_snare(), t0 + k * beat, 0.3)
        for k in (0.5, 1.5, 2.75, 3.5):
            for s in ch: add(_note(_hz(s + 12), beat * 0.35, 'pluck'), t0 + k * beat, 0.09)
        for s in ch[:3]: add(_note(_hz(s), bar, 'pad'), t0, 0.12)
        for k, off in enumerate((0, 0.75, 1.5, 2.5, 3.25)): add(_note(_hz(ch[0] - 24 + (12 if k == 3 else 0)), beat * 0.45, 'bass'), t0 + off * beat, 0.42)
    mix = mix[:int(SR * dur)]; fade = int(SR * 1.5); mix[-fade:] *= np.linspace(1, 0, fade)
    _write(out, mix / (np.max(np.abs(mix)) + 1e-9) * 0.8); return out

def music_lofi(out, dur, bpm=84, seed=5):
    """base LO-FI (5/12/2026, per variare: Salvatore ha chiesto una musica mai usata): accordi jazz morbidi in stile piano elettrico
    con tremolo, batteria rilassata con lo swing, basso caldo e il fruscio del vinile sotto. Calma e «da studio»:
    per DM, lezioni, mindset."""
    beat = 60 / bpm; n = int(SR * (dur + 1)); mix = np.zeros(n); r = random.Random(seed)
    def add(sig, at, g=1.0):
        i = int(at * SR); j = min(n, i + len(sig))
        if i < n and j > i: mix[i:j] += g * sig[:j - i]
    def keys(freqs, d):
        t = np.arange(int(SR * d)) / SR; env = np.exp(-t * 1.6) * (1 - np.exp(-t * 60))
        trem = 1 + 0.18 * np.sin(2 * np.pi * 5.5 * t); sig = sum(np.sin(2 * np.pi * f * t) + 0.25 * np.sin(4 * np.pi * f * t) for f in freqs)
        return sig * env * trem / len(freqs)
    prog = [[-9, -5, -2, 2], [-14, -10, -7, -3], [-12, -8, -5, -1], [-7, -3, 0, 4]]; bar = 4 * beat; sw = beat * 0.16
    for b in range(int(dur / bar) + 2):
        t0 = b * bar; ch = prog[b % 4]
        add(keys([_hz(s) for s in ch], bar * 0.95), t0, 0.5); add(keys([_hz(s + 12) for s in ch[1:]], beat * 1.2), t0 + 2.5 * beat + sw, 0.22)
        add(_note(_hz(ch[0] - 24), beat * 1.6, 'bass'), t0, 0.45); add(_note(_hz(ch[2] - 24), beat * 0.9, 'bass'), t0 + 2.5 * beat + sw, 0.35)
        if b > 0:
            add(_kick(), t0, 0.6); add(_kick(), t0 + 2.5 * beat + sw, 0.45); add(_snare(), t0 + beat, 0.32); add(_snare(), t0 + 3 * beat, 0.32)
            for k in range(8): add(_hat(False), t0 + k * beat / 2 + (sw if k % 2 else 0), 0.22 if k % 2 else 0.3)
    crackle = np.zeros(n); rr = np.random.RandomState(seed)
    idx = rr.randint(0, n, int(dur * 40)); crackle[idx] = rr.uniform(-0.25, 0.25, len(idx))
    mix += crackle + 0.012 * rr.randn(n)
    mix = mix[:int(SR * dur)]; fade = int(SR * 1.5); mix[-fade:] *= np.linspace(1, 0, fade)
    _write(out, mix / (np.max(np.abs(mix)) + 1e-9) * 0.75); return out

def music_synth(out, dur, bpm=100, seed=6):
    """base SYNTHWAVE (5/12/2026, per variare): cassa dritta, rullante largo sul 2 e sul 4, basso pulsante in ottavi,
    arpeggio brillante in sedicesimi e accordi lunghi anni '80. Energica ma pulita: per anteprime e news con tensione."""
    beat = 60 / bpm; n = int(SR * (dur + 1)); mix = np.zeros(n)
    def add(sig, at, g=1.0):
        i = int(at * SR); j = min(n, i + len(sig))
        if i < n and j > i: mix[i:j] += g * sig[:j - i]
    prog = [[-12, -9, -5], [-16, -12, -9], [-19, -15, -12], [-14, -10, -7]]; bar = 4 * beat
    for b in range(int(dur / bar) + 2):
        t0 = b * bar; ch = prog[b % 4]; intro = b == 0
        for s in ch: add(_note(_hz(s + 12), bar, 'pad'), t0, 0.16)
        for k in range(8): add(_note(_hz(ch[0] - 12), beat * 0.45, 'bass'), t0 + k * beat / 2, 0.32)
        for k in range(16): add(_note(_hz(ch[k % 3] + 24 + (12 if k % 8 == 7 else 0)), beat * 0.22, 'pluck'), t0 + k * beat / 4, 0.08)
        if not intro:
            for k in range(4): add(_kick(), t0 + k * beat, 0.7)
            add(_snare(), t0 + beat, 0.45); add(_snare(), t0 + 3 * beat, 0.45)
            for k in range(8): add(_hat(k % 2 == 1), t0 + k * beat / 2, 0.22)
    mix = mix[:int(SR * dur)]; fade = int(SR * 1.5); mix[-fade:] *= np.linspace(1, 0, fade)
    _write(out, mix / (np.max(np.abs(mix)) + 1e-9) * 0.8); return out

def music_clock(out, dur, bpm=88, seed=7):
    """base CONTO ALLA ROVESCIA (9/12/2026, per le news con orario): tic-tac di orologio, cassa a battito di cuore
    (due colpi ravvicinati), drone scuro in minore e campanelle alte rade. Tensione pulita sotto la voce, senza rullante."""
    beat = 60 / bpm; n = int(SR * (dur + 1)); mix = np.zeros(n); r = random.Random(seed)
    def add(sig, at, g=1.0):
        i = int(at * SR); j = min(n, i + len(sig))
        if i < n and j > i: mix[i:j] += g * sig[:j - i]
    prog = [[-12, -9, -5], [-16, -12, -9], [-14, -10, -7], [-17, -13, -10]]; bar = 4 * beat
    for b in range(int(dur / bar) + 2):
        t0 = b * bar; ch = prog[b % 4]
        for s_ in ch: add(_note(_hz(s_ - 12), bar * 1.05, 'pad'), t0, 0.22)
        add(_note(_hz(ch[0] - 24), bar * 0.9, 'bass'), t0, 0.35)
        for k in range(8): add(_hat(k % 2 == 1), t0 + k * beat / 2, 0.16 if k % 2 else 0.24)
        if b > 0:
            for k in (0, 2): add(_kick(), t0 + k * beat, 0.75); add(_kick(), t0 + k * beat + 0.22, 0.45)
        for k in range(2): add(_note(_hz(ch[r.randrange(3)] + 36), beat * 2, 'pluck'), t0 + r.choice([1, 1.5, 3, 3.5]) * beat, 0.12)
    mix = mix[:int(SR * dur)]; fade = int(SR * 1.5); mix[-fade:] *= np.linspace(1, 0, fade)
    _write(out, mix / (np.max(np.abs(mix)) + 1e-9) * 0.8); return out

def music_keys(out, dur, bpm=82, seed=8):
    """base TASTIERA (11/12/2026, per i video «Fuffa vs realtà» e i numeri): accordi spezzati tipo pianoforte elettrico,
    basso morbido, cassa leggera sull'1 e sul 3, charleston in ottavi molto basso. Seria ma calda, lascia spazio alla voce."""
    beat = 60 / bpm; n = int(SR * (dur + 1)); mix = np.zeros(n); r = random.Random(seed)
    def add(sig, at, g=1.0):
        i = int(at * SR); j = min(n, i + len(sig))
        if i < n and j > i: mix[i:j] += g * sig[:j - i]
    def key(freq, d):
        t = _t(d); return (np.sin(2 * np.pi * freq * t) + 0.35 * np.sin(4 * np.pi * freq * t) + 0.12 * np.sin(6 * np.pi * freq * t)) * np.exp(-t * 2.6) * np.minimum(1, t / 0.004) * 0.3
    prog = [[-9, -5, -2, 3], [-14, -10, -7, -2], [-12, -9, -5, 0], [-16, -12, -9, -5]]; bar = 4 * beat
    for b in range(int(dur / bar) + 2):
        t0 = b * bar; ch = prog[b % 4]
        for k, s_ in enumerate(ch): add(key(_hz(s_), bar), t0 + k * 0.03, 0.32)
        for k, s_ in enumerate([ch[1], ch[2], ch[3], ch[2]]): add(key(_hz(s_ + 12), beat * 1.5), t0 + (k + 0.5) * beat, 0.14)
        add(_note(_hz(ch[0] - 24), bar * 0.8, 'bass'), t0, 0.3)
        if b > 0:
            add(_kick(), t0, 0.55); add(_kick(), t0 + 2 * beat, 0.4)
            for k in range(8): add(_hat(k % 2 == 1), t0 + k * beat / 2, 0.12)
    mix = mix[:int(SR * dur)]; fade = int(SR * 1.5); mix[-fade:] *= np.linspace(1, 0, fade)
    _write(out, mix / (np.max(np.abs(mix)) + 1e-9) * 0.8); return out

def _write(path, x):
    x = np.clip(x, -1, 1); d = (x * 32767).astype(np.int16)
    with wave.open(path, 'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(d.tobytes())

def sfx_track(out, dur, events, gain=0.8):
    """traccia degli effetti: events = [(tempo, 'nome'[, volume])]"""
    n = int(SR * dur); mix = np.zeros(n)
    for ev in events:
        at, name = ev[0], ev[1]; g = ev[2] if len(ev) > 2 else 1.0
        s = SFX[name](); i = int(max(0, at) * SR); j = min(n, i + len(s))
        if i < n: mix[i:j] += g * s[:j - i]
    _write(out, mix * gain / max(1.0, np.max(np.abs(mix))))
    return out

def mix(out, dur, voce=None, musica=None, eventi=(), music_db=-20, sfx_db=-7, duck=True):
    """mixa voce + musica (abbassata sotto la voce con sidechain) + effetti. Uscita AAC normalizzata -14 LUFS."""
    sfx = out + '.sfx.wav'; sfx_track(sfx, dur, eventi)
    ins = []; fc = []
    if voce: ins += ['-i', voce]
    if musica: ins += ['-i', musica]
    ins += ['-i', sfx]
    k = 0; labels = []
    if voce: fc.append(f'[{k}:a]aresample=44100,apad=whole_dur={dur},asplit=2[v][vs]'); k += 1
    if musica:
        fc.append(f'[{k}:a]aresample=44100,volume={music_db}dB,apad=whole_dur={dur}[m0]')
        if voce and duck: fc.append('[m0][vs]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=350[m]')
        else: fc.append('[m0]anull[m]')
        k += 1
    fc.append(f'[{k}:a]volume={sfx_db}dB[s]')
    ins_l = ('[v]' if voce else '') + ('[m]' if musica else '') + '[s]'; nin = (1 if voce else 0) + (1 if musica else 0) + 1
    fc.append(f'{ins_l}amix=inputs={nin}:normalize=0,loudnorm=I=-14:TP=-1.5,atrim=0:{dur}[out]')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', *ins, '-filter_complex', ';'.join(fc), '-map', '[out]', '-c:a', 'aac', '-b:a', '192k', out], check=True)
    return out

# ---------------- GENERI NUOVI (22/12): strumenti diversi, non solo accordi diversi ----------------
# Le basi sopra usano tutte lo stesso pad/arpeggio/batteria e su TikTok suonano «sempre uguali».
# Queste usano timbri diversi (corde pizzicate vere con Karplus-Strong, campanelli FM, onde quadre 8-bit,
# spazzole jazz) e generi diversi (valzer 3/4, swing, chiptune, chitarra acustica), con una MELODIA vera.
def _ks(freq, d, bright=0.5, decay=0.996, seed=0):
    """corda pizzicata (Karplus-Strong): chitarra, arpa, contrabbasso"""
    n = int(SR * d); N = max(2, int(SR / freq)); r = np.random.default_rng(seed)
    buf = r.uniform(-1, 1, N); buf = _lp(buf, bright) if bright < 1 else buf
    out = np.empty(n + N); out[:N] = buf; i = N
    while i < n + N:
        j = min(i + N, n + N); prev = out[i - N:j - N]; prev2 = out[i - N - 1:j - N - 1] if i - N - 1 >= 0 else np.concatenate(([0.0], out[i - N:j - N - 1]))
        if len(prev2) < len(prev): prev2 = np.concatenate(([prev[0]], prev2))
        out[i:j] = decay * 0.5 * (prev + prev2); i = j
    x = out[N:N + n]; return x * np.minimum(1, (d - np.arange(n) / SR) / 0.05)
def _bell(freq, d, ratio=3.5, idx=2.5, tau=0.6):
    """campanello FM (carillon, celesta, sonagli)"""
    t = _t(d); m = idx * np.exp(-t / (tau * 0.5)) * np.sin(2 * np.pi * freq * ratio * t)
    return np.sin(2 * np.pi * freq * t + m) * np.exp(-t / tau) * np.minimum(1, t / 0.002)
def _sq(freq, d, duty=0.5, rel=0.08):
    """onda quadra 8-bit"""
    t = _t(d); ph = (freq * t) % 1; x = np.where(ph < duty, 1.0, -1.0)
    return 0.25 * x * np.minimum(1, (d - t) / rel) * np.minimum(1, t / 0.003)
def _tri(freq, d):
    t = _t(d); ph = (freq * t) % 1; return 0.5 * (4 * np.abs(ph - 0.5) - 1) * np.minimum(1, (d - t) / 0.03)
def _shaker(d=0.06, seed=41): return 0.3 * _hp(_noise(d, seed), 0.7) * _env(int(SR * d), 0.004, d / 3)
def _brush(d=0.18, seed=51): return 0.25 * _lp(_noise(d, seed), 0.35) * _env(int(SR * d), 0.02, d / 2.5)
def _bus(dur):
    n = int(SR * (dur + 2)); mix = np.zeros(n)
    def add(sig, at, g=1.0):
        i = int(at * SR); j = min(n, i + len(sig))
        if 0 <= i < n: mix[i:j] += g * sig[:j - i]
    return mix, add
def _fin(out, mix, dur, echo=None, lp=None):
    if lp: mix = _lp(mix, lp)
    if echo:
        dl, g = echo; k = int(SR * dl); e = mix.copy()
        for rep in range(1, 4): e[k * rep:] += (g ** rep) * mix[:-k * rep]
        mix = e
    mix = mix[:int(SR * dur)]; fade = int(SR * 1.5); mix[-fade:] *= np.linspace(1, 0, fade)
    mix = mix / (np.sqrt(np.mean(mix ** 2)) + 1e-9) * 0.12          # stesso volume percepito per tutti i generi nuovi
    pk = np.max(np.abs(mix));  mix = mix / pk * 0.85 if pk > 0.85 else mix
    _write(out, mix); return out
def _melody(chords, bars, per_bar, r, lo=12, hi=26):
    """melodia semplice che resta sulle note dell'accordo e sulla scala, con frasi che si ripetono ogni 4 battute"""
    scale = [0, 2, 3, 5, 7, 8, 10]; motif = []
    for b in range(4):
        ch = chords[b % len(chords)]; cur = ch[r.randrange(3)] + 12; notes = []
        for k in range(per_bar):
            if k == 0: cur = ch[r.randrange(3)] + 12 + (12 if r.random() < 0.3 else 0)
            else: cur += r.choice([-2, -1, 1, 2, 0, 3])
            notes.append(None if (k % 2 == 1 and r.random() < 0.25) else max(lo - 12, min(hi + 12, cur)))
        motif.append(notes)
    return [motif[b % 4] for b in range(bars)]

def music_carillon(out, dur, bpm=150, seed=9):
    """VALZER DI NATALE in 3/4: carillon (campanelli FM) con melodia, sonagli da slitta, contrabbasso pizzicato.
    Niente cassa né rullante: suona come un carillon, per video natalizi, mindset leggeri, meme."""
    beat = 60 / bpm; bar = 3 * beat; r = random.Random(seed); mix, add = _bus(dur)
    ch = [[3, 7, 10], [8, 12, 15], [10, 14, 17], [3, 7, 10], [0, 3, 7], [5, 8, 12], [10, 14, 17], [3, 7, 10]]   # Mib Lab Sib Mib Do- Fa- Sib Mib
    nb = int(dur / bar) + 2; mel = _melody(ch, nb, 3, r)
    for b in range(nb):
        t0 = b * bar; c = ch[b % len(ch)]
        add(_ks(_hz(c[0] - 24), bar, 0.3, 0.995, b), t0, 0.55)
        for k in (1, 2):
            for s in c: add(_bell(_hz(s), beat * 1.5, 2.0, 1.2, 0.35), t0 + k * beat, 0.07)
        for k, nt in enumerate(mel[b]):
            if nt is not None and b > 0: add(_bell(_hz(nt), beat * 3, 3.0, 1.6, 0.7), t0 + k * beat, 0.32)
        if b > 1:
            for k in range(6): add(_shaker(0.08, 41 + k), t0 + k * beat / 2, 0.3 if k % 2 == 0 else 0.15)
    return _fin(out, mix, dur, echo=(beat * 0.75, 0.25), lp=0.45)

def music_guitar(out, dur, bpm=92, seed=10):
    """CHITARRA ACUSTICA (Karplus-Strong): pennata folk-pop giù-giù-su-su-giù-su, basso pizzicato, cajón (cassa sorda + schiocco).
    Calda e «umana»: per mindset, journal, storie personali."""
    beat = 60 / bpm; bar = 4 * beat; r = random.Random(seed); mix, add = _bus(dur)
    ch = [[-5, 2, 7, 11, 14], [-8, -1, 4, 7, 12], [-3, 4, 9, 12, 16], [-10, -3, 2, 6, 9]]   # Sol Mi- La- Re (voicing da chitarra)
    pat = [(0, 1, 1.0), (1, 1, 0.8), (1.5, -1, 0.5), (2.5, -1, 0.6), (3, 1, 0.8), (3.5, -1, 0.5)]
    for b in range(int(dur / bar) + 2):
        t0 = b * bar; c = ch[b % 4]
        for pos, dirn, g in pat:
            strs = c if dirn > 0 else c[::-1][:4]
            for k, s in enumerate(strs): add(_ks(_hz(s), beat * 1.2, 0.6, 0.994, b * 10 + k), t0 + pos * beat + k * 0.012, 0.11 * g)
        add(_ks(_hz(c[0] - 12), beat * 2, 0.25, 0.996, 99), t0, 0.5); add(_ks(_hz(c[0] - 5), beat * 2, 0.25, 0.996, 98), t0 + 2 * beat, 0.4)
        if b > 0:
            for k in range(4):
                add(_kick() * 0.6, t0 + k * beat, 0.5 if k in (0, 2) else 0.0)
                if k in (1, 3): add(_lp(_noise(0.12, 60 + k), 0.6) * _env(int(SR * 0.12), 0.001, 0.03), t0 + k * beat, 0.45)
    return _fin(out, mix, dur, lp=0.5)

def music_chip(out, dur, bpm=140, seed=11):
    """CHIPTUNE 8-bit (videogioco anni '80): melodia a onda quadra, basso a onda triangolare, batteria a rumore.
    Veloce e giocosa: per meme, sfide, quiz, «fuffa vs realtà» leggeri."""
    beat = 60 / bpm; bar = 4 * beat; r = random.Random(seed); mix, add = _bus(dur)
    ch = [[0, 4, 7], [-3, 0, 4], [5, 9, 12], [7, 11, 14]]   # Do La- Fa Sol
    nb = int(dur / bar) + 2; mel = _melody(ch, nb, 8, r)
    for b in range(nb):
        t0 = b * bar; c = ch[b % 4]
        for k in range(8): add(_tri(_hz(c[0] - 24 + (12 if k % 2 else 0)), beat / 2 * 0.9), t0 + k * beat / 2, 0.5)
        for k in range(16): add(_sq(_hz(c[k % 3] + 12), beat / 4 * 0.8, 0.125, 0.02), t0 + k * beat / 4, 0.12)
        if b > 0:
            for k, nt in enumerate(mel[b]):
                if nt is not None: add(_sq(_hz(nt), beat / 2 * 0.85, 0.5, 0.05), t0 + k * beat / 2, 0.3)
            for k in range(4):
                if k in (0, 2): add(np.sin(2 * np.pi * np.cumsum(120 * np.exp(-_t(0.15) * 25) + 40) / SR) * _env(int(SR * 0.15), 0.001, 0.06), t0 + k * beat, 0.7)
                if k in (1, 3): add(0.5 * _noise(0.1, 70 + k) * _env(int(SR * 0.1), 0.001, 0.04), t0 + k * beat, 0.5)
            for k in range(8): add(0.2 * _hp(_noise(0.02, 80 + k), 0.8), t0 + k * beat / 2, 0.4)
    return _fin(out, mix, dur, lp=0.55)

def music_swing(out, dur, bpm=126, seed=12):
    """JAZZ SWING da club: contrabbasso walking (Karplus-Strong), accordi di settima a campanello morbido (tipo piano elettrico),
    spazzole sul rullante e piatto ride in swing. Elegante: per spiegoni, recap, analisi."""
    beat = 60 / bpm; bar = 4 * beat; r = random.Random(seed); mix, add = _bus(dur)
    ch = [[2, 5, 9, 12], [7, 11, 14, 17], [0, 4, 7, 11], [-3, 0, 4, 7]]   # Re-7 Sol7 Domaj7 La-7
    for b in range(int(dur / bar) + 2):
        t0 = b * bar; c = ch[b % 4]; nxt = ch[(b + 1) % 4][0]
        walk = [c[0], c[1] if r.random() < 0.5 else c[0] + 2, c[2], nxt - 1 if r.random() < 0.6 else nxt + 1]
        for k, s in enumerate(walk): add(_ks(_hz(s - 24), beat * 1.1, 0.3, 0.993, b * 4 + k), t0 + k * beat, 0.6)
        for pos in r.choice([[1.66], [0.66, 2.66], [1.66, 3.33]]):
            for s in c: add(_bell(_hz(s), beat * 2, 1.0, 1.4, 0.5), t0 + pos * beat, 0.11)
        if b > 0:
            for k in range(4):
                add(0.25 * _hp(_noise(0.3, 90 + k), 0.5) * _env(int(SR * 0.3), 0.001, 0.12), t0 + k * beat, 0.35)
                if k in (1, 3): add(0.25 * _hp(_noise(0.3, 95 + k), 0.5) * _env(int(SR * 0.3), 0.001, 0.12), t0 + (k + 0.66) * beat, 0.25)
                if k in (1, 3): add(_brush(), t0 + k * beat, 0.6)
    return _fin(out, mix, dur, echo=(beat * 0.5, 0.15))

def _epiano(freq, d):
    """piano elettrico (FM morbido tipo Rhodes)"""
    t = _t(d); m = 1.2 * np.exp(-t / 0.4) * np.sin(2 * np.pi * freq * t)
    return (np.sin(2 * np.pi * freq * t + m) + 0.15 * np.sin(4 * np.pi * freq * t)) * np.exp(-t / 1.2) * np.minimum(1, t / 0.004) * np.minimum(1, (d - t) / 0.08)

def music_dembow(out, dur, bpm=96, seed=13):
    """LATINO / REGGAETON: ritmo dembow (cassa dritta + rullante «tum-ta-tum-ta»), basso sub, chitarra pizzicata a riff.
    Energica e ballabile: per meme, recap positivi, video veloci."""
    beat = 60 / bpm; bar = 4 * beat; r = random.Random(seed); mix, add = _bus(dur)
    ch = [[-12, -9, -5], [-16, -12, -9], [-19, -15, -12], [-14, -10, -7]]
    riff = [0, 2, 1, 2, 0, 2, 1, 0]
    for b in range(int(dur / bar) + 2):
        t0 = b * bar; c = ch[b % 4]
        for k in range(8):
            add(_ks(_hz(c[riff[k]] + 12), beat * 0.6, 0.7, 0.992, b * 8 + k), t0 + k * beat / 2, 0.22)
        add(np.sin(2 * np.pi * _hz(c[0] - 24) * _t(bar)) * _env(int(SR * bar), 0.01, bar / 2), t0, 0.45)
        if b > 0:
            for k in range(4):
                add(_kick(), t0 + k * beat, 0.8)
                add(_snare(), t0 + k * beat + 0.75 * beat, 0.5)
                if k % 2 == 1: add(_snare(), t0 + k * beat, 0.45)
            for k in range(8): add(_shaker(0.05, 120 + k), t0 + k * beat / 2, 0.35)
    return _fin(out, mix, dur, lp=0.55)

def music_piano(out, dur, bpm=72, seed=14):
    """PIANO BALLAD: piano elettrico con arpeggio lento e melodia, basso morbido, nessuna batteria (solo uno schiocco leggero).
    Emozionale e pulita: per storie personali, lezioni sugli errori, fine anno, regole per il 2027."""
    beat = 60 / bpm; bar = 4 * beat; r = random.Random(seed); mix, add = _bus(dur)
    ch = [[0, 4, 7], [-5, -1, 2], [-3, 0, 4], [-7, -3, 0]]   # Do Sol La- Fa
    nb = int(dur / bar) + 2; mel = _melody(ch, nb, 4, r)
    for b in range(nb):
        t0 = b * bar; c = ch[b % 4]
        add(_epiano(_hz(c[0] - 12), bar), t0, 0.4)
        for k, s in enumerate([c[0], c[1], c[2], c[1] + 12, c[2], c[1], c[0] + 12, c[2]]):
            add(_epiano(_hz(s), beat * 1.5), t0 + k * beat / 2, 0.16)
        if b > 0:
            for k, nt in enumerate(mel[b]):
                if nt is not None: add(_epiano(_hz(nt), beat * 1.8), t0 + k * beat, 0.3)
        if b > 1: add(0.2 * _hp(_noise(0.05, 130), 0.5) * _env(int(SR * 0.05), 0.001, 0.015), t0 + 2 * beat, 0.5)
    return _fin(out, mix, dur, echo=(beat * 0.75, 0.2), lp=0.5)

def music_pizzicato(out, dur, bpm=112, seed=15):
    """PIZZICATO «INVESTIGATIVO»: archi pizzicati (Karplus-Strong) a passo felpato, contrabbasso staccato, timpano e triangolo.
    Curiosa e furba, da «indagine»: per fuffa vs realtà, smascherare miti, quiz."""
    beat = 60 / bpm; bar = 4 * beat; r = random.Random(seed); mix, add = _bus(dur)
    ch = [[-12, -9, -5], [-14, -10, -7], [-16, -12, -9], [-17, -13, -10]]   # La- Sol Fa Mi (discesa)
    for b in range(int(dur / bar) + 2):
        t0 = b * bar; c = ch[b % 4]
        steps = [c[0], c[1], c[2], c[1] + 12, c[2] + 12, c[1] + 12, c[2], c[1]]
        for k, s in enumerate(steps):
            if k in (3, 7) and r.random() < 0.4: continue
            add(_ks(_hz(s + 12), beat * 0.4, 0.8, 0.985, b * 8 + k), t0 + k * beat / 2, 0.3)
        add(_ks(_hz(c[0] - 12), beat * 0.6, 0.4, 0.99, 200 + b), t0, 0.6); add(_ks(_hz(c[2] - 12), beat * 0.6, 0.4, 0.99, 300 + b), t0 + 2 * beat, 0.5)
        if b > 0:
            add(np.sin(2 * np.pi * (_hz(c[0] - 24)) * _t(0.6)) * _env(int(SR * 0.6), 0.002, 0.25), t0, 0.6)
            add(_bell(3520, 0.6, 2.76, 0.5, 0.3), t0 + 3 * beat, 0.08)
    return _fin(out, mix, dur, echo=(beat * 0.5, 0.15), lp=0.5)
