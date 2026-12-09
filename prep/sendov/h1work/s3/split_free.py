"""Largest D(K) configuration with no split-good class (exact SAT).

Class c is split-good when, for J = {c-1, c}, both parts of the bucket split (half_bucket.split:
T- = points with a ray in direction c-1+K or c+K, T+ = the rest) contain no J-bad triple.
Then the configuration is a union of two D(K-2) configurations, so N <= 2 L(K-2).
If every configuration with N > B(K) had a split-good class, H1 would follow by induction.
This program asks whether an N-point configuration exists with NO split-good class.

Free model: one direction in Z/2K per pair, every triangle valid (half_blowup.valid).

python split_free.py K N [seconds]
"""
from itertools import combinations, product
import sys
import time

from pysat.card import CardEnc, EncType
from pysat.formula import IDPool
from pysat.solvers import Solver

from half_blowup import phi_map, valid, check_all


def build(k, n):
    mod = 2 * k
    pool = IDPool()
    x = lambda p, q, v: pool.id(("x", p, q, v))       # direction of p->q is v (p<q)
    cnf = []
    pairs = list(combinations(range(n), 2))
    for p, q in pairs:
        lits = [x(p, q, v) for v in range(mod)]
        cnf.append(lits)
        cnf += CardEnc.atmost(lits, 1, vpool=pool, encoding=EncType.pairwise).clauses
    cnf.append([x(0, 1, 0)])                          # rotation symmetry

    def lit(p, q, v):                                 # direction p->q equals v
        return x(p, q, v) if p < q else x(q, p, (v + k) % mod)

    triples = list(combinations(range(n), 3))
    combos = [(a, b, c) for a, b, c in product(range(mod), repeat=3)]
    ok = {t for t in combos if valid(t[0], t[1], (t[2] + k) % mod, mod, k)}
    for i, j, h in triples:                           # a = d(i,j), b = d(j,h), c = d(i,h)
        for a, b, c in combos:
            if (a, b, c) not in ok:
                cnf.append([-x(i, j, a), -x(j, h, b), -x(i, h, c)])
    k2 = k - 2
    for c in range(k):
        js = tuple(sorted(((c - 1) % k, c % k)))
        ph = phi_map(k, js)
        neg = {(c - 1 + k) % mod, (c + k) % mod}
        s = lambda p: pool.id(("s", c, p))           # p in T- at class c
        for p in range(n):
            outs = [lit(p, q, v) for q in range(n) if q != p for v in neg]
            cnf.append([-s(p)] + outs)
            cnf += [[s(p), -o] for o in outs]
        witnesses = []
        for i, j, h in triples:
            bvar = pool.id(("b", c, i, j, h))
            witnesses.append(bvar)
            for a, b, cc in ok:                       # valid in D(K) but not J-bad: forbid
                if valid(ph[a], ph[b], ph[(cc + k) % mod], 2 * k2, k2):
                    cnf.append([-bvar, -x(i, j, a), -x(j, h, b), -x(i, h, cc)])
            for u, w in ((i, j), (i, h)):
                cnf.append([-bvar, -s(u), s(w)])
                cnf.append([-bvar, s(u), -s(w)])
        cnf.append(witnesses)                         # some part is not compressible
    return pool, cnf


if __name__ == "__main__":
    k, n = int(sys.argv[1]), int(sys.argv[2])
    t0 = time.time()
    pool, cnf = build(k, n)
    print(f"K={k} N={n}: {len(cnf)} clauses, {pool.top} variables ({time.time()-t0:.0f}s)", flush=True)
    with Solver(name="cadical195", bootstrap_with=cnf) as solver:
        sat = solver.solve()
        if sat:
            model = set(l for l in solver.get_model() if l > 0)
            D = {}
            for p, q in combinations(range(n), 2):
                v = next(v for v in range(2 * k) if pool.id(("x", p, q, v)) in model)
                D[p, q], D[q, p] = v, (v + k) % (2 * k)
            assert check_all(n, D, k) is None
            print("SAT: configuration with no split-good class:", {pq: D[pq] for pq in combinations(range(n), 2)})
        else:
            print("UNSAT: every configuration of this size has a split-good class")
    print(f"done {time.time()-t0:.0f}s", flush=True)
