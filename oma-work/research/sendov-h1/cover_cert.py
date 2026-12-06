"""Exact fractional-cover certificates for the pointwise odd-arc lemma (ROUND12 §6).

H = Z/n, n = 2e+1 (odd arcs in cyclic order). A system: cut points split H into
cyclic intervals B with parities r_B. N(k) = [x^k] prod_B F^{r_B}_{floor(|B|/2)}.
Z subset H is valid if |Z cap B| = r_B mod 2 for all B. Since every Z is valid
for at most two centers of a skeleton (antipodal argument), any lam >= 0 with
sum_{Z valid} lam_Z >= N(k) for all systems bounds sum_p N_p(k) by 2 sum lam,
and by integrality by floor(2 sum lam). The lemma needs this <= 2C(e,k)+C(e-1,k-1).

lam is taken dihedral-invariant (no loss: average an optimum over the group).
GLOP finds lam; the certificate is then checked exactly with Fractions.

python cover_cert.py E
"""
import sys
from fractions import Fraction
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


def target(e, k):
    return 2*comb(e, k) + (comb(e-1, k-1) if k >= 1 else 0)


def setup(e):
    n = 2*e+1
    full = (1 << n) - 1

    def rot(z, t):
        return ((z << t) | (z >> (n-t))) & full

    def refl(z):
        return sum(1 << ((n-i) % n) for i in range(n) if z >> i & 1)
    images = lambda z: {rot(w, t) for w in (z, refl(z)) for t in range(n)}
    orbit_of, orbits = {}, []
    for z in range(1 << n):
        if z not in orbit_of:
            imgs = images(z)
            for w in imgs:
                orbit_of[w] = len(orbits)
            orbits.append(sorted(imgs))
    systems, seen = [], set()
    for cuts in range(1, 1 << n):
        pts = [i for i in range(n) if cuts >> i & 1]
        masks = [sum(1 << ((pts[t]+s) % n)
                     for s in range(((pts[(t+1) % len(pts)] - pts[t]) % n) or n))
                 for t in range(len(pts))]
        for r in product((0, 1), repeat=len(masks)):
            key = min(tuple(sorted(zip((rot(mk, t) if s == 0 else rot(refl(mk), t) for mk in masks), r)))
                      for s in (0, 1) for t in range(n))
            if key in seen:
                continue
            seen.add(key)
            # count valid Z per orbit
            cover = [0]*len(orbits)
            for z in range(1 << n):
                if all(bin(z & mk).count("1") % 2 == rb for mk, rb in zip(masks, r)):
                    cover[orbit_of[z]] += 1
            N = [1]
            for mk, rb in zip(masks, r):
                N = mul(N, par(bin(mk).count("1")//2, rb))
            systems.append((cover, N))
    return orbits, systems


def certify(e, orbits, systems, k):
    solver = pywraplp.Solver.CreateSolver("GLOP")
    lam = [solver.NumVar(0, solver.infinity(), f"o{i}") for i in range(len(orbits))]
    rows = [(cover, N[k]) for cover, N in systems if k < len(N) and N[k]]
    for cover, need in rows:
        solver.Add(sum(c*l for c, l in zip(cover, lam) if c) >= need)
    solver.Minimize(sum(2*len(o)*l for o, l in zip(orbits, lam)))
    solver.Solve()
    approx = solver.Objective().Value()
    # exact certificate: rationalize, then scale up to repair any rounding
    q = [Fraction(l.solution_value()).limit_denominator(10**6) for l in lam]
    q = [max(x, Fraction(0)) for x in q]
    worst = min(Fraction(sum(c*x for c, x in zip(cover, q)), need) for cover, need in rows)
    if worst < 1:
        q = [x / worst for x in q]
    assert all(sum(c*x for c, x in zip(cover, q)) >= need for cover, need in rows)
    value = 2*sum(len(o)*x for o, x in zip(orbits, q))
    return approx, value, len(rows), {o[0]: str(x) for o, x in zip(orbits, q) if x}


if __name__ == "__main__":
    e = int(sys.argv[1])
    orbits, systems = setup(e)
    print(f"e={e}: {len(orbits)} Z-orbits, {len(systems)} systems up to symmetry", flush=True)
    import json
    certs = {}
    for k in range(e+1):
        approx, value, rows, lam = certify(e, orbits, systems, k)
        certs[k] = lam
        t = target(e, k)
        ok = value < t + 1
        print(f"  k={k}: LP {approx:.4f}  exact cert {float(value):.4f} ({value})  target {t}"
              f"  floor-OK {ok}  rows {rows}", flush=True)
    with open(f"cover_cert_e{e}.json", "w") as f:
        json.dump({str(k): v for k, v in certs.items()}, f, indent=0)
