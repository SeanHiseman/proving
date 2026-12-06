"""Independent check of cover_cert_e*.json (no symmetry reduction, no LP).

For every cut set and parity vector of the (2e+1)-cycle, check
sum over valid Z of lam_Z >= N(k), with lam_Z read from the orbit of Z
(rotations and reflections, recomputed here). Report floor(2 sum lam).
python verify_cover.py E
"""
import json
import sys
from fractions import Fraction
from itertools import product
from math import comb

e = int(sys.argv[1])
n = 2*e+1
full = (1 << n) - 1
rot = lambda z, t: ((z << t) | (z >> (n-t))) & full if t else z
refl = lambda z: sum(1 << ((n-i) % n) for i in range(n) if z >> i & 1)
certs = json.load(open(f"cover_cert_e{e}.json"))
for k in range(e+1):
    rep = {int(z): Fraction(v) for z, v in certs[str(k)].items()}
    lam = [Fraction(0)]*(1 << n)
    for z0, v in rep.items():
        for w in {rot(x, t) for x in (z0, refl(z0)) for t in range(n)}:
            assert lam[w] in (0, v)
            lam[w] = v
    total = 2*sum(lam)
    target = 2*comb(e, k) + (comb(e-1, k-1) if k else 0)
    checked = 0
    for cuts in range(1, 1 << n):
        pts = [i for i in range(n) if cuts >> i & 1]
        sizes = [((pts[(t+1) % len(pts)] - pts[t]) % n) or n for t in range(len(pts))]
        masks = [sum(1 << ((pts[t]+s) % n) for s in range(sizes[t])) for t in range(len(pts))]
        assert sum(sizes) == n and sum(masks) == full
        for r in product((0, 1), repeat=len(masks)):
            poly = [1]
            for size, rb in zip(sizes, r):
                f = [comb(size//2, i) if i % 2 == rb else 0 for i in range(size//2+1)]
                poly = [sum(poly[i]*f[j-i] for i in range(len(poly)) if 0 <= j-i < len(f))
                        for j in range(len(poly)+len(f)-1)]
            need = poly[k] if k < len(poly) else 0
            if not need:
                continue
            got = sum(lam[z] for z in range(1 << n)
                      if all(bin(z & mk).count("1") % 2 == rb for mk, rb in zip(masks, r)))
            assert got >= need, (k, cuts, r, got, need)
            checked += 1
    import math
    print(f"e={e} k={k}: {checked} systems covered; 2*sum(lam) = {total};"
          f" floor = {math.floor(total)}; target {target}; {'OK' if math.floor(total) <= target else 'FAILS'}")
