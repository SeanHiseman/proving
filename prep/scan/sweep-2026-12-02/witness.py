import sys, time, math
from sympy import isprime, factorint, divisor_sigma, integer_nthroot, perfect_power
from fractions import Fraction as F
which = sys.argv[1]
T0 = time.time()
def out(*a): print(which, f'[{time.time()-T0:.0f}s]', *a, flush=True)
if which == 'a253176':   # least k with 3n*2^k +- 1 both prime, n = 1..78
    res = {}
    for n in range(1, 79):
        k = 0
        while k < 3000:
            m = 3 * n * 2 ** k
            if isprime(m - 1) and isprime(m + 1): break
            k += 1
        res[n] = k if k < 3000 else None
    bad = [n for n, k in res.items() if k is None]
    mx = max((k for k in res.values() if k is not None))
    out('no k<3000 for', bad, '| max k', mx, '| digits of largest', len(str(3 * 78 * 2 ** mx)))
    out('k values', res)
elif which == 'mo415350':   # x^3+1 = (x-k) y^3, 0<k<x
    for x in range(2, 200001):
        f = factorint(x + 1); g = factorint(x * x - x + 1)
        for p, e in g.items(): f[p] = f.get(p, 0) + e
        # enumerate cube divisors y^3 of x^3+1
        ys = [1]
        for p, e in f.items():
            ys = [y * p ** j for y in ys for j in range(e // 3 + 1)]
        for y in ys:
            d = (x ** 3 + 1) // y ** 3
            if 1 <= d < x: out('FOUND x,y,k =', x, y, x - d)
    out('searched x <= 200000')
elif which == 'mo406938':   # a^b+b^c+c^a = d^e distinct >1
    hits = 0
    for a in range(2, 26):
        for b in range(2, 26):
            for c in range(2, 26):
                if len({a, b, c}) < 3: continue
                s = a ** b + b ** c + c ** a
                pp = perfect_power(s)
                if pp:
                    d, e = pp
                    # perfect_power returns the largest exponent; try all factorizations d^e with e | exponent
                    for e2 in range(2, e + 1):
                        if e % e2 == 0:
                            d2 = d ** (e // e2)
                            if len({a, b, c, d2, e2}) == 5:
                                out('FOUND', (a, b, c, d2, e2)); hits += 1
    out('done a,b,c<=25 hits', hits)
elif which == 'mo368284':   # odd n>1, s(s(n)) = s(s(n)-n) + s(n)
    import numpy as np
    N = 400000; M = 6 * N
    sig = np.zeros(M + 1, dtype=np.int64)
    for d in range(1, M + 1): sig[d::d] += d
    for n in range(3, N, 2):
        s = int(sig[n])
        if s < M and s - n <= M and sig[s] == sig[s - n] + s: out('FOUND n =', n)
    out('searched odd n <', N)
elif which == 'mo269278':   # area x + area y = area z, rationals > 1
    area = lambda x: 2 * x * (x * x - 1) / (x * x + 1) ** 2
    vals = {}
    xs = [F(p, q) for q in range(1, 41) for p in range(q + 1, 120) if math.gcd(p, q) == 1]
    for z in xs: vals.setdefault(area(z), z)
    out('table', len(xs))
    for i, x in enumerate(xs):
        ax = area(x)
        for y in xs[i:]:
            z = vals.get(ax + area(y))
            if z is not None: out('FOUND', x, y, z)
    out('done')
elif which == 'mo348005':
    for n in range(1, 61):
        if isprime(math.factorial(9 * n) + math.factorial(n) + 1): out('PRIME at n =', n, 'digits', len(str(math.factorial(9 * n))))
    out('done n<=60')
elif which == 'mo255524':   # sigma(n!-1) = m^2
    for n in range(1, 31):
        t0 = time.time()
        N = math.factorial(n) - 1
        if N < 1: continue
        try:
            f = factorint(N, limit=None) if n < 24 else factorint(N)
        except Exception as ex: out(n, 'factor fail'); continue
        s = 1
        for p, e in f.items(): s *= (p ** (e + 1) - 1) // (p - 1)
        r, ex = integer_nthroot(s, 2)
        if ex: out('SQUARE at n =', n, 'm =', r)
        if time.time() - t0 > 60: out('slow at', n); break
    out('done')
if which == 'mo245688':   # y with 1-y^2 a rational square; need y1,y2,y1+y2,y1-y2 all such, y1,y2 != 0
    from fractions import Fraction as F
    from math import gcd, isqrt
    def issq(fr):
        if fr < 0: return False
        a, b = fr.numerator, fr.denominator
        return isqrt(a) ** 2 == a and isqrt(b) ** 2 == b
    S = set()
    for q in range(1, 400):
        for p in range(0, q + 1):
            if gcd(p, q) != 1: continue
            t = F(p, q); y = (1 - t * t) / (1 + t * t); S.add(y); S.add(-y)
    Sl = sorted(y for y in S if y != 0)
    out('|S| =', len(Sl))
    hits = 0
    for i, y1 in enumerate(Sl):
        if y1 <= 0: continue
        for y2 in Sl:
            if y2 <= 0 or y2 > y1: continue
            s, d = y1 + y2, y1 - y2
            if abs(s) <= 1 and issq(1 - s * s) and issq(1 - d * d):
                out('FOUND', y1, y2); hits += 1
                if hits > 5: break
        if hits > 5: break
    out('done')
elif which == 'mo511399':   # distinct a1<a2<a3, at least 6 x>0 with (a1x+1)(a2x+1)(a3x+1) square
    from math import isqrt
    best = []
    for a3 in range(3, 120):
        for a2 in range(2, a3):
            for a1 in range(1, a2):
                xs = [x for x in range(1, 3000) if isqrt(v := (a1*x+1)*(a2*x+1)*(a3*x+1)) ** 2 == v]
                if len(xs) >= 4: best.append((len(xs), (a1, a2, a3), xs[:8]))
                if len(xs) >= 6: out('FOUND', (a1, a2, a3), xs)
    best.sort(reverse=True); out('top', best[:5])
elif which == 'mo299705':
    for m in range(1, 13):
        v = (2*m)**(2*m+1) + m**(2*m+1)*(2*m+1)**m + (2*m+1)**(2*m)
        f = factorint(v, limit=10**6)
        out(m, 'small factors', {p: e for p, e in f.items() if p < 10**6})
