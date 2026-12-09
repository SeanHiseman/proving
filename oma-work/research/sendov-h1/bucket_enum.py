"""Find many distinct Bucket Half Lemma counterexamples at (K, N) and try to grow each
by one point (then again from any success).  Run from s3.

python bucket_enum.py K N [count] [tries]

Diversity: random label assumptions on a few pairs, plus a blocking clause per found
labeling.  "Distinct" means distinct under rotation/reflection of the direction circle
and relabeling of points (a sorted ray-multiset invariant; not a complete test).
Growth: one (N+1)-point solver; the old points are fixed by assumptions, the new point
takes each position in the linear order.  Budgets are in conflicts; UNKNOWN = budget hit.
"""
import json
import random
import sys
from itertools import combinations

from pysat.solvers import Solver

from bucketsat import build
from half_blowup import check_all

BUDGET = 200000


class Model:
    def __init__(self, k, n):
        self.k, self.n = k, n
        clauses, _, self.rays, self.pairs = build(k, n, False)
        self.s = Solver(name='cadical195', bootstrap_with=clauses)

    def solve(self, assumptions):
        self.s.conf_budget(BUDGET)
        r = self.s.solve_limited(assumptions=assumptions)
        if r is None:
            return 'UNKNOWN'
        if not r:
            return None
        m = set(self.s.get_model())
        return [[p, q, next(d for d, lit in self.rays[p, q].items() if lit in m)]
                for p, q in self.pairs]

    def lit(self, p, q, d):
        return self.rays[p, q][d]


def invariant(k, n, edges):
    mod = 2 * k
    D = {}
    for p, q, d in edges:
        D[p, q] = d
        D[q, p] = (d + k) % mod
    best = None
    for r in range(mod):
        for sgn in (1, -1):
            key = tuple(sorted(tuple(sorted((sgn * D[p, q] + r) % mod for q in range(n) if q != p))
                               for p in range(n)))
            best = key if best is None or key < best else best
    return best


def grow(models, w):
    """Return a failing (N+1)-point extension of witness w, 'UNKNOWN', or None."""
    k, n = w['K'], w['N']
    if n + 1 not in models:
        models[n + 1] = Model(k, n + 1)
    mdl = models[n + 1]
    unknown = False
    for s in range(n + 1):
        new = lambda i: i if i < s else i + 1
        r = mdl.solve([mdl.lit(new(p), new(q), d) for p, q, d in w['edges']])
        if r == 'UNKNOWN':
            unknown = True
        elif r:
            return dict(K=k, N=n + 1, edges=r)
    return 'UNKNOWN' if unknown else None


def main(k, n, count, tries):
    rng = random.Random(0)
    base = Model(k, n)
    found, seen = [], set()
    for t in range(tries):
        if len(found) >= count:
            break
        assume = [base.lit(p, q, rng.randrange(k))
                  for p, q in rng.sample(base.pairs, 3)]
        r = base.solve(assume)
        if not r or r == 'UNKNOWN':
            continue
        base.s.add_clause([-base.lit(p, q, d) for p, q, d in r])  # never this labeling again
        inv = invariant(k, n, r)
        if inv in seen:
            continue
        seen.add(inv)
        found.append(dict(K=k, N=n, edges=r))
        print(f'try {t}: new witness #{len(found)}', flush=True)
    json.dump(found, open(f'bucket_cex_{k}_{n}_many.json', 'w'))
    print(f'{len(found)} distinct witnesses at K={k} N={n} '
          f'({len(seen)} invariants) after {t + 1} tries', flush=True)

    models = {}
    for i, w in enumerate(found):
        chain, cur = [], w
        while True:
            g = grow(models, cur)
            if g is None or g == 'UNKNOWN':
                break
            D = {}
            for p, q, d in g['edges']:
                D[p, q] = d
                D[q, p] = (d + k) % (2 * k)
            assert check_all(g['N'], D, k) is None
            chain.append(g['N'])
            json.dump(g, open(f'bucket_grow_{k}_{g["N"]}_from{i}.json', 'w'))
            cur = g
        print(f'witness #{i + 1}: grows to {chain or "nothing"}; '
              f'last step {"UNKNOWN (budget)" if g == "UNKNOWN" else "no extension"}', flush=True)


if __name__ == '__main__':
    a = sys.argv[1:]
    main(int(a[0]), int(a[1]), int(a[2]) if len(a) > 2 else 30, int(a[3]) if len(a) > 3 else 400)
