import sys, time, numpy as np
from math import isqrt, gcd
from fractions import Fraction as F
which = sys.argv[1]; T0 = time.time()
def out(*a): print(which, f'[{time.time()-T0:.0f}s]', *a, flush=True)
PR = [7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73]
QR = {p: np.zeros(p, dtype=bool) for p in PR}
for p in PR:
    for r in range(p): QR[p][r * r % p] = True
def hits(a, X, chunk=2_000_000):
    res = []
    for lo in range(1, X + 1, chunk):
        x = np.arange(lo, min(X + 1, lo + chunk), dtype=np.int64)
        keep = np.ones(len(x), dtype=bool)
        for p in PR:
            xm = x % p
            v = ((a[0] * xm + 1) % p) * ((a[1] * xm + 1) % p) % p * ((a[2] * xm + 1) % p) % p
            keep &= QR[p][v]
        for xv in x[keep].tolist():
            v = (a[0] * xv + 1) * (a[1] * xv + 1) * (a[2] * xv + 1)
            if isqrt(v) ** 2 == v: res.append(xv)
    return res
if which == 'mo511399':
    for a, X in [((1, 2, 53), 10**8), ((1, 3, 8), 10**8), ((1, 24, 97), 10**7), ((1, 7, 22), 10**7), ((1, 5, 26), 10**7)]:
        h = hits(a, X); out(a, 'x<=%g' % X, len(h), h[:12])
        if len(h) >= 6: out('FOUND >= 6 for', a)
    best = []
    for c in range(3, 41):
        for b in range(2, c):
            for a1 in range(1, b):
                h = hits((a1, b, c), 200000)
                if len(h) >= 5: best.append((len(h), (a1, b, c), h[:10]))
    best.sort(reverse=True); out('triples c<=40, x<=2e5, >=5 hits:', best[:8])
elif which == 'mo245688':
    def issq(fr):
        if fr < 0: return False
        a, b = fr.numerator, fr.denominator
        return isqrt(a) ** 2 == a and isqrt(b) ** 2 == b
    S = set()
    for q in range(1, 90):
        for p in range(1, q):
            if gcd(p, q) == 1:
                t = F(p, q); S.add((1 - t * t) / (1 + t * t)); S.add(2 * t / (1 + t * t))
    Sl = sorted(y for y in S if 0 < y < 1); out('|S|', len(Sl))
    n = 0
    for i, y1 in enumerate(Sl):
        for y2 in Sl[:i]:
            s = y1 + y2
            if s <= 1 and issq(1 - s * s) and issq(1 - (y1 - y2) ** 2):
                out('FOUND y1, y2 =', y1, y2); n += 1
                if n >= 3: break
        if n >= 3: break
    out('done')
