"""Exact pairwise model for the pointwise odd-arc lemma: subcube packing (ROUND12 §6b).

Cyclic order: arc 0, R_0, arc 1, R_1, ..., arc n-1, R_{n-1} (n = 2e+1).
A center is a partial sign function a on the regions holding its classes.
The block between consecutive cuts R_i -> R_j has parity [a_i != a_j]. The
block containing arc 0 also adds k, the twist from |Z| = k mod 2.
N(a, k) = [x^k] prod_B F^{r_B}_{floor(|B|/2)}.
Each edge pq lies in a common region where a_p, a_q differ, so the subcubes
{g total : g extends a_p} are pairwise disjoint. The maximum of sum N over
disjoint families bounds sum_p N_p(S', k), and POL needs 2C(e,k)+C(e-1,k-1).

python cube_pack.py E [K...]
"""
import sys
from itertools import product
from math import comb

from ortools.sat.python import cp_model


def par(n, r):
    return [comb(n, i) if i % 2 == r else 0 for i in range(n+1)]


def mul(a, b):
    out = [0]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i+j] += x*y
    return out


def weight(n, cuts, signs, k):
    poly = [1]
    for t, i in enumerate(cuts):
        j = cuts[(t+1) % len(cuts)]
        size = ((j - i) % n) or n
        r = int(signs[t] != signs[(t+1) % len(cuts)])
        if len(cuts) == 1 or j <= i:      # this block contains arc 0
            r ^= k & 1
        poly = mul(poly, par(size//2, r))
    return poly[k] if k < len(poly) else 0


def solve(e, k, seconds=600):
    n = 2*e+1
    types = []
    for mask in range(1, 1 << n):
        cuts = [i for i in range(n) if mask >> i & 1]
        for signs in product((0, 1), repeat=len(cuts)):
            w = weight(n, cuts, signs, k)
            if w:
                types.append((cuts, signs, w))
    model = cp_model.CpModel()
    x = [model.NewBoolVar(f"t{i}") for i in range(len(types))]
    members = [[] for _ in range(1 << n)]
    for i, (cuts, signs, w) in enumerate(types):
        fixed = sum(1 << c for c in cuts)
        val = sum(1 << c for c, s in zip(cuts, signs) if s)
        free = [c for c in range(n) if not fixed >> c & 1]
        for bits in product((0, 1), repeat=len(free)):
            g = val | sum(1 << c for c, b in zip(free, bits) if b)
            members[g].append(i)
    for lst in members:
        if len(lst) > 1:
            model.AddAtMostOne(x[i] for i in lst)
    # symmetry: global sign flip; fix nothing else
    model.Maximize(sum(w*x[i] for i, (_, _, w) in enumerate(types)))
    solver = cp_model.CpSolver()
    solver.parameters.max_time_in_seconds = seconds
    solver.parameters.num_workers = 2
    status = solver.Solve(model)
    chosen = [types[i] for i in range(len(types)) if solver.Value(x[i])]
    return (solver.StatusName(status), solver.ObjectiveValue(), solver.BestObjectiveBound(),
            len(types), chosen)


if __name__ == "__main__":
    e = int(sys.argv[1])
    ks = [int(a) for a in sys.argv[2:]] or range(e+1)
    for k in ks:
        status, val, bound, ntypes, chosen = solve(e, k)
        target = 2*comb(e, k) + (comb(e-1, k-1) if k else 0)
        print(f"e={e} k={k}: {status} max {val:.0f} (bound {bound:.0f}) target {target}"
              f" types {ntypes} {'OK' if bound <= target else 'EXCEEDS'}", flush=True)
        if val > target:
            for cuts, signs, w in chosen:
                print("   ", cuts, signs, w)
