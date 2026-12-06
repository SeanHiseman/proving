"""Search for configurations admitting a prescribed number of grade-c side vectors.

The outer search uses pairwise separation. A failed triangle test excludes the
entire dihedral orbit of its core. A witness is also checked on its actual rays.
Run from s3 with python graded_search2.py K c count [checkpoint] (lazy triangle inner).
"""
import sys
import time
from itertools import combinations
from pathlib import Path

from pysat.formula import IDPool
from pysat.solvers import Solver

from lazy_inner import lazy_inner as inner
from cliques import color_bound, rot
from mycard import CardEnc
from orbit_cegar import permutations
from trisat import check, tri_ok


def changes(mask, k):
    rays = [d if mask >> d & 1 else d + k for d in range(k)
            if (mask | (mask >> k)) >> d & 1]
    signs = [d < k for d in rays]
    return sum(x != y for x, y in zip(signs, signs[1:] + [not signs[0]]))


def side_words(k, c):
    words = []
    for first in range(1 << k):
        side = first | (((1 << k) - 1 - first) << k)
        successor = rot(side, 2*k-1, 2*k)
        flips = side ^ successor
        if flips.bit_count() != 2*c or flips & rot(flips, 1, 2*k):
            continue
        words.append(side & successor)
    assert len(words) == len(set(words))
    return words


def run(k, grade, target, checkpoint=None):
    words = side_words(k, grade)
    ids = {word: i+1 for i, word in enumerate(words)}
    transforms = permutations(words,k)
    clauses = [[-ids[a], -ids[b]] for a, b in combinations(words, 2)
               if not a & rot(b, k, 2*k)]
    pool = IDPool(start_from=len(words)+1)
    adj = [sum(1 << j for j,b in enumerate(words) if rot(a,k,2*k) & b) for a in words]
    order, colors = color_bound((1 << len(words))-1, adj)
    flags = [pool.id(("color", i)) for i in range(max(colors))]
    for i,flag in enumerate(flags,1):
        clauses.append([-flag] + [v+1 for v,col in zip(order,colors) if col == i])
    clauses += CardEnc.atleast(flags, bound=target, vpool=pool).clauses
    # Rotate a source's first outgoing ray to zero. Its remaining rays lie in
    # [0,k-2], by sparsity. The selector can represent any such source.
    selectors = []
    for i,w in enumerate(words):
        if not w & 1:
            continue
        source = pool.id(("source",i))
        selectors.append(source)
        clauses.append([-source, i+1])
        arc = w & ((1 << (k-1))-1)
        for j,v in enumerate(words):
            if i != j and not rot(arc,k,2*k) & v:
                clauses.append([-source, -j-1])
    clauses.append(selectors)
    iterations = 0
    with Solver(name="cadical195", bootstrap_with=clauses) as outer:
        def block(core_words):
            idx = [ids[w]-1 for w in core_words]
            for orbit in {tuple(sorted(tr[i] for i in idx)) for tr in transforms}:
                outer.add_clause([-x-1 for x in orbit])

        if checkpoint and checkpoint.exists():
            for line in checkpoint.read_text().splitlines():
                block(list(map(int,line.split())))
        T0 = time.time()
        while outer.solve():
            t0 = time.time()
            print('outer solved %.1fs' % (t0-T0), flush=True)
            model = set(outer.get_model())
            chosen = [w for w in words if ids[w] in model][:target]
            core = inner(k, chosen)
            iterations += 1
            print('iter', iterations, 'core', None if core is None else len(core), '%.1fs' % (time.time()-t0), flush=True)
            if core is None:
                edges = check(k, chosen)
                rays = [0]*target
                for (p,q),d in edges.items():
                    assert chosen[p] >> d & 1 and chosen[q] >> ((d+k)%(2*k)) & 1
                    rays[p] |= 1 << d
                    rays[q] |= 1 << ((d+k)%(2*k))
                for p,q,r in combinations(range(target),3):
                    assert tri_ok(edges[p,q], edges[q,r], (edges[p,r]+k)%(2*k), k)
                print("SAT", k, grade, target, "iterations", iterations,
                      "intrinsic grades", [changes(w,k) for w in rays], flush=True)
                print("templates", chosen)
                print("forward edges", [edges[t] for t in combinations(range(target),2)])
                return
            core_words = [chosen[i] for i in core]
            T0 = time.time()
            block(core_words)
            if checkpoint:
                with checkpoint.open("a") as output:
                    print(*core_words, file=output)
            if iterations % 50 == 0:
                print("cores", iterations, flush=True)
    print("UNSAT", k, grade, target, "words", len(words), "cores", iterations)


if __name__ == "__main__":
    run(*map(int, sys.argv[1:4]), Path(sys.argv[4]) if len(sys.argv)>4 else None)
