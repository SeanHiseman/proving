"""Graded census of every five-center labeling from five_centers.py (one narrow center).

A skeleton with W = 5*2^(m-2) = sum_c b_c must have census exactly b_c in every
grade if Ezio99's graded conjecture holds. Run: python graded_five.py
"""
from collections import Counter
from itertools import product

from five_centers import EDGES, TRIPLES, order_types
from graded_blowup import budget, census


def labelings():
    for size, ranks in order_types():
        for split in range(1, 4):
            labels = (0,)*split + (1,)*(4-split) + tuple(r+2 for r in ranks)
            if any(not min(labels[a], labels[b]) <= labels[h] <= max(labels[a], labels[b])
                   or labels[a] == labels[b] for a, h, b in TRIPLES):
                continue
            need_two = {min(labels[a], labels[b]) for a, _, b in TRIPLES
                        if abs(labels[a]-labels[b]) == 1}
            wrap_two = any({labels[a], labels[b]} == {0, size+1}
                           and labels[h] in (0, size+1) for a, h, b in TRIPLES)
            if 0 in need_two:
                continue
            domains = [range(2 if i in need_two or (i == size+1 and wrap_two) else 1, 4)
                       for i in range(1, size+2)]
            for gaps in product(*domains):
                k = 1 + sum(gaps)
                if k < 5 or k % 2 == 0:
                    continue
                ticks = [0, 1]
                for gap in gaps[:-1]:
                    ticks.append(ticks[-1] + gap)
                yield k, {EDGES[e]: ticks[v] for e, v in enumerate(labels)}


if __name__ == "__main__":
    seen, equal, bad = Counter(), Counter(), 0
    for k, conf in labelings():
        hist, bound = census(conf, k), budget(k)
        seen[k] += 1
        if any(hist.get(c, 0) > b for c, b in bound.items()) or set(hist) - set(bound):
            bad += 1
            print("VIOLATION", k, conf, sorted(hist.items()), sorted(bound.items()))
        if sum(hist.values()) == sum(bound.values()):
            equal[k] += 1
            assert dict(hist) == bound, (k, conf, hist)
    print("K labelings W-equality(all graded-equal)")
    for k in sorted(seen):
        print(k, seen[k], equal[k])
    print("violations", bad)
