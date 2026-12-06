"""Dual of the cover LP at (e,k): which systems carry the bad fractional configuration."""
import sys
from math import comb
from ortools.linear_solver import pywraplp
from cover_cert import setup

e, k = int(sys.argv[1]), int(sys.argv[2])
n = 2*e+1
orbits, systems = setup(e)
solver = pywraplp.Solver.CreateSolver("GLOP")
lam = [solver.NumVar(0, solver.infinity(), f"o{i}") for i in range(len(orbits))]
rows = []
for idx, (cover, N) in enumerate(systems):
    if k < len(N) and N[k]:
        rows.append((idx, solver.Add(sum(c*l for c, l in zip(cover, lam) if c) >= N[k]), N[k], cover))
solver.Minimize(sum(2*len(o)*l for o, l in zip(orbits, lam)))
solver.Solve()
print("LP", solver.Objective().Value())
# need the system descriptions: recompute masks for representatives
from itertools import product
full = (1 << n) - 1
reps = []
seen = set()
rot = lambda z, t: ((z << t) | (z >> (n-t))) & full
refl = lambda z: sum(1 << ((n-i) % n) for i in range(n) if z >> i & 1)
for cuts in range(1, 1 << n):
    pts = [i for i in range(n) if cuts >> i & 1]
    masks = [sum(1 << ((pts[t]+s) % n) for s in range(((pts[(t+1) % len(pts)] - pts[t]) % n) or n))
             for t in range(len(pts))]
    for r in product((0, 1), repeat=len(masks)):
        key = min(tuple(sorted(zip((rot(mk, t) if s == 0 else rot(refl(mk), t) for mk in masks), r)))
                  for s in (0, 1) for t in range(n))
        if key in seen:
            continue
        seen.add(key)
        reps.append((cuts, [bin(mk).count("1") for mk in masks], r))
for idx, con, need, cover in rows:
    y = con.dual_value()
    if y > 1e-9:
        cuts, sizes, r = reps[idx]
        print(f"y={y:.4f} N={need} cut points {[i for i in range(n) if cuts>>i&1]} block sizes {sizes} parities {r}")
used = [(i, l.solution_value()) for i, l in enumerate(lam) if l.solution_value() > 1e-9]
print("primal lam on orbits:", [(bin(orbits[i][0]).count('1'), round(v, 4), len(orbits[i])) for i, v in used])
