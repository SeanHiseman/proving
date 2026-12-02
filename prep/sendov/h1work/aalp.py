# Fractional cover LP for AA-word packing:
#   min sum_g y(g)  s.t.  sum_{g in Cyl(w)} y(g) >= 1  for every AA-word w,
# where g ranges over total antiperiodic sign functions (determined by g on ticks 0..K-1).
# The LP value upper-bounds the max separating family of AA-words (packing <= fractional cover).
import sys, itertools
from collections import defaultdict
import numpy as np
from scipy.optimize import linprog

K = int(sys.argv[1]); m = (K - 1) // 2; K2 = 2 * K

words = []
for d in range(K):
    act = sorted(set([d % K, (d + 1) % K] + [(d + 1 + 2 * i) % K for i in range(1, m)]))
    for bits in itertools.product([1, -1], repeat=len(act)):
        f = [0] * K2
        for t, b in zip(act, bits):
            f[t] = b; f[(t + K) % K2] = -b
        if any(f[t] * f[(t + 1) % K2] == -1 for t in range(K2)):
            continue
        words.append(tuple(f[:K]))
words = sorted(set(words))
G = list(itertools.product([1, -1], repeat=K))

A = np.zeros((len(words), len(G)))
for i, w in enumerate(words):
    for j, g in enumerate(G):
        if all(w[t] == 0 or w[t] == g[t] for t in range(K)):
            A[i, j] = -1.0
res = linprog(np.ones(len(G)), A_ub=A, b_ub=-np.ones(len(words)), bounds=(0, None), method='highs')
print('K', K, 'words', len(words), 'LP value', round(res.fun, 6), 'target', 5 * 2 ** (m - 2))

def changes(g):
    f = list(g) + [-x for x in g]
    return sum(1 for t in range(K2) if f[t] != f[(t + 1) % K2]) // 2

supp = defaultdict(list)
for j, g in enumerate(G):
    if res.x[j] > 1e-9:
        supp[changes(g)].append(round(res.x[j], 4))
for k in sorted(supp):
    print('  sign changes per half-turn', k, 'support size', len(supp[k]), 'values', sorted(set(supp[k]))[:8])
