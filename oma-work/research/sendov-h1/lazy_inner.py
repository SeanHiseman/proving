"""Lazy-triangle version of cegar.inner: same contract, far fewer clauses.

lazy_inner(K, sets) returns None if the ray sets admit edge labels with every
triangle valid, else a deletion-minimal unrealizable subset (indices).
Triangle clauses are added only when a model violates them, so every clause
is one that cegar.inner would also contain; cores are therefore sound.
"""
from itertools import combinations

from pysat.formula import IDPool
from pysat.solvers import Solver

from trisat import bits, tri_ok


def lazy_inner(K, sets):
    M = 2*K
    N = len(sets)
    pool = IDPool()
    sel = [pool.id(("e", p)) for p in range(N)]
    var = {}
    clauses = []
    for p, q in combinations(range(N), 2):
        back = {(d+K) % M for d in bits(sets[q], M)}
        vs = []
        for d in bits(sets[p], M):
            if d in back:
                v = pool.id((p, q, d))
                var[v] = (p, q, d)
                vs.append(v)
        clauses.append([-sel[p], -sel[q]] + vs)
        clauses += [[-x, -y] for x, y in combinations(vs, 2)]
    solver = Solver(name="cadical195", bootstrap_with=clauses)

    def solve(active):
        while True:
            if not solver.solve(assumptions=[sel[p] for p in active]):
                return False
            label = {}
            for v in solver.get_model():
                if v > 0 and v in var:
                    p, q, d = var[v]
                    label[p, q] = d
            bad = 0
            for p, q, r in combinations(sorted(active), 3):
                a, b, c = label[p, q], label[q, r], label[p, r]
                if not tri_ok(a, b, (c+K) % M, K):
                    solver.add_clause([-pool.id((p, q, a)), -pool.id((q, r, b)),
                                       -pool.id((p, r, c))])
                    bad += 1
            if not bad:
                return True

    try:
        if solve(range(N)):
            return None
        index = {s: p for p, s in enumerate(sel)}
        cur = sorted(index[x] for x in solver.get_core())
        i = 0
        while i < len(cur):
            trial = cur[:i] + cur[i+1:]
            if not solve(trial):
                core = {index[x] for x in solver.get_core()}
                cur = [p for p in trial if p in core]
            else:
                i += 1
        return cur
    finally:
        solver.delete()
