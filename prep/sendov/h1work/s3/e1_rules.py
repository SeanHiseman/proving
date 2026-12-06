"""Which canonical half-slot rule satisfies the pointwise e=1 lemma? python e1_rules.py"""
from collections import Counter
from itertools import product
from slot_bound import structure
from e1_lemma import consistent
from graded_five import labelings


def T_max(arcs, centers, rule):
    odd = [i for i, a in enumerate(arcs) if a % 2]
    choice = []
    for gaps in centers:
        pick = None
        for span, _ in gaps:
            inside = [i for i in span if i in odd]   # in gap order
            if len(inside) >= 2:
                pick = rule(inside)
        choice.append(pick)
    free = [i for i, a in enumerate(arcs) if a // 2 >= 1]
    worst = 0
    for bits in product((0, 1), repeat=len(free)):
        if sum(bits) % 2:
            continue
        w = [0]*len(arcs)
        for i, b in zip(free, bits):
            w[i] = b
        t = 0
        for a in odd:
            wa = list(w); wa[a] ^= 1
            t += sum(1 for p, g in enumerate(centers) if choice[p] == a and consistent(g, wa))
        worst = max(worst, t)
    return worst

rules = {"first": lambda s: s[0], "last": lambda s: s[-1],
         "second": lambda s: s[1], "middle-of-3/first-of-2": lambda s: s[1] if len(s) == 3 else s[0],
         "middle-of-3/last-of-2": lambda s: s[1] if len(s) == 3 else s[-1]}
stats = {r: Counter() for r in rules}
for k, conf in labelings():
    arcs, centers = structure(conf, k)
    if sum(a % 2 for a in arcs) != 3:
        continue
    for r, f in rules.items():
        stats[r][T_max(arcs, centers, f)] += 1
for r in rules:
    print(r, sorted(stats[r].items()))
