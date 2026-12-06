"""Pointwise odd-arc lemma for general e (ROUND12 §6).

Center p, gap G with o_G odd arcs: floor(o_G/2) extra transitions. For a parity
pattern w' of the full slots, p needs |Y cap G| = r_G (mod 2) for its extra
changes Y, where r_G = pi_G - sum_{i in G} w'_i. Its number of points with k
extra changes is N_p(k) = [x^k] prod_G F^{r_G}_{floor(o_G/2)}(x).
Sufficient for the graded bound of the skeleton (Vandermonde split of b_c):
    sum_p N_p(k) <= 2 C(e,k) + C(e-1,k-1)   for all w', k.
Full-slot patterns: w'_i free where arc i has a full slot, 0 otherwise.

python e_lemma.py five | archive H
"""
import sys
from collections import Counter
from itertools import product
from math import comb

from slot_bound import structure


def par_poly(n, r):
    return [comb(n, i) if i % 2 == r else 0 for i in range(n+1)]


def polymul(a, b):
    out = [0]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i+j] += x*y
    return out


def worst_excess(arcs, centers):
    odd = {i for i, a in enumerate(arcs) if a % 2}
    e = (len(odd) - 1)//2
    target = [2*comb(e, k) + (comb(e-1, k-1) if k >= 1 else 0) for k in range(e+1)]
    free = [i for i, a in enumerate(arcs) if a // 2 >= 1]
    worst = None
    for bits in product((0, 1), repeat=len(free)):
        w = [0]*len(arcs)
        for i, b in zip(free, bits):
            w[i] = b
        total = [0]*(e+1)
        for gaps in centers:
            poly = [1]
            for span, ch in gaps:
                o = sum(1 for i in span if i in odd)
                r = (ch - sum(w[i] for i in span)) % 2
                poly = polymul(poly, par_poly(o//2, r))
            for k, v in enumerate(poly):
                total[k] += v
        ex = max(t - b for t, b in zip(total, target))
        if worst is None or ex > worst[0]:
            worst = (ex, total, target)
    return e, worst


if __name__ == "__main__":
    rows = []
    if sys.argv[1] == "five":
        from graded_five import labelings
        rows = list(labelings())
    else:
        from graded_skeletons import load, stretch, compositions
        for k, n, conf in load():
            for h in range(int(sys.argv[2])+1):
                for ins in compositions(h, len({d % k for d in conf.values()})):
                    rows.append(stretch(conf, k, ins)[::-1])
    hist = Counter()
    shown = 0
    for k, conf in rows:
        arcs, centers = structure(conf, k)
        e, (ex, total, target) = worst_excess(arcs, centers)
        hist[e, ex] += 1
        if ex > 0 and shown < 5:
            shown += 1
            print("EXCESS", ex, "K", k, "e", e, "arcs", arcs, "total", total, "target", target, flush=True)
    print("(e, worst excess): count", sorted(hist.items()))
