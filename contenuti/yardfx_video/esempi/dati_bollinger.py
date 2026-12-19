"""serie didattiche XAUUSD con bande di Bollinger vere (20 periodi, 2 deviazioni) calcolate sulle chiusure."""
import math, random, statistics
def bands(cl, n=20, k=2):
    out = []
    for i in range(len(cl)):
        if i < n - 1: out.append(None); continue
        w = cl[i - n + 1:i + 1]; m = sum(w) / n; sd = statistics.pstdev(w); out.append((m + k * sd, m, m - k * sd))
    return out
def build(closes, seed):
    r = random.Random(seed); bars = []; prev = closes[0]
    for c in closes:
        o = prev; h = max(o, c) + r.uniform(0.6, 2.2); l = min(o, c) - r.uniform(0.6, 2.2); bars.append([o, h, l, c]); prev = c
    return bars
def laterale(seed=3, n=40, base=3700, amp=8.0):
    r = random.Random(seed)
    return [base + amp * math.sin(i * 0.62) + r.uniform(-2.2, 2.2) for i in range(n)]
def segnale(side='buy', seed=3, after=4):
    """laterale, ultima candela che tocca la banda (bassa per buy, alta per sell) e chiude dentro, poi 'after' candele verso la media."""
    cl = laterale(seed); bars = build(cl, seed); b = bands(cl)
    up, mid, lo = b[-1]; s = 1 if side == 'buy' else -1
    edge = lo if side == 'buy' else up
    o = cl[-1]; c = max(o + 2.2, edge + 3.5) if side == 'buy' else min(o - 2.2, edge - 3.5)
    cl2 = cl + [c]; b2 = bands(cl2); edge = b2[-1][2] if side == 'buy' else b2[-1][0]
    ext = edge - s * 2.5
    sig = [o, max(o, c, ext) + (0.8 if side == 'buy' else 0), min(o, c, ext) - (0.8 if side == 'sell' else 0), c]
    if side == 'buy': sig[2] = ext
    else: sig[1] = ext
    bars.append(sig); cl = cl2
    r = random.Random(seed + 9)
    for k in range(after):
        target = bands(cl)[-1][1]; c = cl[-1] + (target - cl[-1]) * 0.45 + s * r.uniform(0.5, 1.5)
        o = cl[-1]; bars.append([o, max(o, c) + r.uniform(0.5, 1.5), min(o, c) - r.uniform(0.5, 1.5), c]); cl.append(c)
    return bars, bands(cl)
def trend(seed=5):
    """laterale stretto, poi parte un trend rialzista: le bande si allargano e le candele chiudono fuori una dopo l'altra."""
    r = random.Random(seed)
    cl = [3700 + 3.0 * math.sin(i * 0.7) + r.uniform(-1.2, 1.2) for i in range(32)]
    for k in range(8): cl.append(cl[-1] + 5.5 + r.uniform(0, 2.5))
    return build(cl, seed), bands(cl)
if __name__ == '__main__':
    for side in ('buy', 'sell'):
        bars, b = segnale(side); print(side, [round(x, 1) for x in bars[-5]], [round(x, 1) for x in b[-5]])
    bars, b = trend()
    for i in range(30, 40): print(round(bars[i][3], 1), [round(x, 1) for x in b[i]])
