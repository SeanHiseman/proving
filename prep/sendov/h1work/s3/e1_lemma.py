"""Pointwise e=1 lemma test (ROUND12 §6).

For a skeleton with exactly three odd arcs, choose for each center with an
extra transition one half-slot a(p) in the gap holding it. For every even
parity pattern w' of the full slots, count
    T(w') = sum_a #{p : a(p) = a, p consistent with w' + e_a}.
The graded bound for the skeleton follows if T(w') <= 3 for all w'
(A = {} part is at most 2 per S automatically). Report max T for the best choice.

python e1_lemma.py five | archive H
"""
import sys
from itertools import product

from slot_bound import structure


def consistent(gaps, w):
    return all(sum(w[i] for i in span) % 2 == ch for span, ch in gaps)


def max_T(arcs, centers):
    odd = [i for i, a in enumerate(arcs) if a % 2]
    assert len(odd) == 3
    options = []
    for gaps in centers:
        opts = [None]
        for span, _ in gaps:
            inside = [i for i in span if i in odd]
            if len(inside) >= 2:
                opts = inside
        options.append(opts)
    free = [i for i, a in enumerate(arcs) if a // 2 >= 1]
    patterns = []
    for bits in product((0, 1), repeat=len(free)):
        if sum(bits) % 2 == 0:
            w = [0]*len(arcs)
            for i, b in zip(free, bits):
                w[i] = b
            patterns.append(w)
    best = None
    for choice in product(*options):
        worst = 0
        for w in patterns:
            t = 0
            for a in odd:
                wa = list(w)
                wa[a] ^= 1
                t += sum(1 for p, gaps in enumerate(centers)
                         if choice[p] == a and consistent(gaps, wa))
            worst = max(worst, t)
            if best is not None and worst >= best:
                break
        if best is None or worst < best:
            best = worst
        if best <= 3:
            break
    return best


if __name__ == "__main__":
    from collections import Counter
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
    for k, conf in rows:
        arcs, centers = structure(conf, k)
        if sum(a % 2 for a in arcs) != 3:
            continue
        t = max_T(arcs, centers)
        hist[t] += 1
        if t > 3 and hist[t] <= 3:
            print("T =", t, "K", k, "arcs", arcs, "conf", conf, flush=True)
    print("e=1 skeletons by best max T:", sorted(hist.items()))
