"""Fractional-cover LP for the pointwise odd-arc lemma (ROUND12 §6).

H = 2e+1 odd arcs. A system is a partition of H into blocks B with parities r_B.
N(k) = [x^k] prod F^{r_B}_{floor(|B|/2)},  V(Z) = [Z valid] = [|Z cap B| = r_B mod 2].
Each Z is valid for at most 2 centers, so weights lam_Z >= 0 with
sum_{Z valid} lam_Z >= N(k) for every system give sum_p N_p(k) <= 2 sum lam_Z.
Target: 2C(e,k) + C(e-1,k-1).

python cover_lp.py sym EMAX        weights depending on |Z| only; all set partitions
python cover_lp.py cyc E           weights on subsets; blocks = cyclic intervals
"""
import sys
from functools import lru_cache
from itertools import product
from math import comb

from ortools.linear_solver import pywraplp


def par(n, r):
    return [comb(n, i) if i % 2 == r else 0 for i in range(n+1)]


def mul(a, b):
    out = [0]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i+j] += x*y
    return out


def partitions(n, maxpart=None):
    maxpart = maxpart or n
    if n == 0:
        yield ()
        return
    for first in range(min(n, maxpart), 0, -1):
        for rest in partitions(n-first, first):
            yield (first,) + rest


def target(e, k):
    return 2*comb(e, k) + (comb(e-1, k-1) if k >= 1 else 0)


def sym_lp(e, k):
    n = 2*e+1
    solver = pywraplp.Solver.CreateSolver("GLOP")
    lam = [solver.NumVar(0, solver.infinity(), f"l{j}") for j in range(n+1)]
    rows = 0
    for blocks in partitions(n):
        for r in product((0, 1), repeat=len(blocks)):
            N = [1]
            V = [1]
            for b, rb in zip(blocks, r):
                N = mul(N, par(b//2, rb))
                V = mul(V, par(b, rb))
            need = N[k] if k < len(N) else 0
            if need:
                solver.Add(sum(lam[j]*V[j] for j in range(n+1)) >= need)
                rows += 1
    solver.Minimize(sum(2*comb(n, j)*lam[j] for j in range(n+1)))
    solver.Solve()
    return solver.Objective().Value(), [l.solution_value() for l in lam], rows


def cyc_lp(e, k):
    n = 2*e+1
    solver = pywraplp.Solver.CreateSolver("GLOP")
    lam = [solver.NumVar(0, solver.infinity(), f"z{z}") for z in range(1 << n)]
    rows = 0
    # cyclic interval partitions: choose a nonempty set of cut points
    for cuts in range(1, 1 << n):
        pts = [i for i in range(n) if cuts >> i & 1]
        blocks = [[(pts[t]+s) % n for s in range(((pts[(t+1) % len(pts)] - pts[t]) % n) or n)]
                  for t in range(len(pts))]
        for r in product((0, 1), repeat=len(blocks)):
            N = [1]
            for b, rb in zip(blocks, r):
                N = mul(N, par(len(b)//2, rb))
            need = N[k] if k < len(N) else 0
            if not need:
                continue
            masks = [sum(1 << i for i in b) for b in blocks]
            valid = [z for z in range(1 << n)
                     if all(bin(z & mk).count("1") % 2 == rb for mk, rb in zip(masks, r))]
            solver.Add(sum(lam[z] for z in valid) >= need)
            rows += 1
    solver.Minimize(sum(2*l for l in lam))
    solver.Solve()
    return solver.Objective().Value(), rows


if __name__ == "__main__":
    if sys.argv[1] == "sym":
        for e in range(1, int(sys.argv[2])+1):
            for k in range(0, e+1):
                val, lam, rows = sym_lp(e, k)
                nz = {j: round(v, 4) for j, v in enumerate(lam) if v > 1e-9}
                print(f"e={e} k={k}: LP {val:.4f} target {target(e, k)} rows {rows} lam {nz}", flush=True)
    else:
        e = int(sys.argv[2])
        for k in range(0, e+1):
            val, rows = cyc_lp(e, k)
            print(f"e={e} k={k}: cyclic LP {val:.4f} target {target(e, k)} rows {rows}", flush=True)
