"""Search for a threshold family passing every signed test on faces of dimension <= d.

Like face_search.py, but the local test is physical: the words meeting a common
d-face (no opposite fixed bits outside its free regions) must be realizable in
D(q) with each edge on a class where its endpoints have opposite fixed signs
(trisat.check). Valid for actual configurations, whose template signs are physical.
Deletion-minimal failing restrictions are banned with all their D(q) symmetry images.
"""
from itertools import combinations
from pathlib import Path
import sys
import time

from pysat.card import CardEnc, EncType
from pysat.solvers import Solver

from cliques import color_bound
from region_families import templates
from region_orders import orbit
from trisat import check


def local_core(chosen, q, d):
    """A deletion-minimal signed-unrealizable restriction to some face of dim <= d, or None."""
    sets = [p | (n << q) for p, n in chosen]
    n = len(chosen)
    full = (1 << q) - 1
    for F in combinations(range(q), d):
        out = full ^ sum(1 << i for i in F)
        nbr = [0]*n
        for i, j in combinations(range(n), 2):
            (a, b), (c, e) = chosen[i], chosen[j]
            if not ((a & e) | (b & c)) & out:
                nbr[i] |= 1 << j
                nbr[j] |= 1 << i
        found = []

        def bk(R, P, X):
            if found:
                return
            if not P and not X:
                members = [i for i in range(n) if R >> i & 1]
                if len(members) >= 3 and check(q, [sets[i] for i in members]) is None:
                    found.append(members)
                return
            pivot = (P | X).bit_length()-1
            for v in range(n):
                if P >> v & 1 and not nbr[pivot] >> v & 1:
                    bk(R | 1 << v, P & nbr[v], X & nbr[v])
                    P &= ~(1 << v)
                    X |= 1 << v

        bk(0, (1 << n)-1, 0)
        if found:
            keep = found[0]
            i = 0
            while i < len(keep):
                trial = keep[:i] + keep[i+1:]
                if len(trial) >= 2 and check(q, [sets[j] for j in trial]) is None:
                    keep = trial
                else:
                    i += 1
            return [chosen[j] for j in keep], F
    return None


def run(q, k, target, d, filename):
    t0 = time.time()
    words = templates(q, k)
    n = len(words)
    ids = {w: i+1 for i, w in enumerate(words)}
    neighbors = [sum(1 << i for i, (c, e) in enumerate(words) if a & e or b & c) for a, b in words]
    seen, blocked, rounds = set(), set(), 0
    sizes = {}
    for root in words:
        if root in seen:
            continue
        i = ids[root]-1
        pool = neighbors[i] & ~sum(1 << (ids[w]-1) for w in seen)
        order, colors = color_bound(pool, neighbors)
        seen.update(next(iter(x)) for x in orbit([root], q, k % 2))
        if not colors or max(colors) < target-1:
            continue
        groups = [[] for _ in range(max(colors))]
        for j, c in zip(order, colors):
            groups[c-1].append(j+1)
        flags = [n+j+1 for j in range(len(groups))]
        cnf = [[-a-1, -b-1] for a, b in combinations(order, 2) if not (neighbors[a] >> b & 1)]
        cnf += [[-f, *g] for f, g in zip(flags, groups)]
        cnf += CardEnc.atleast(flags, bound=target-1, top_id=n+len(groups), encoding=EncType.totalizer).clauses
        local = {words[j] for j in order} | {root}
        with Solver(name='cadical195', bootstrap_with=cnf) as solver:
            def ban(row):
                if row <= local:
                    solver.add_clause([-ids[w] for w in row if w != root])
            for row in blocked:
                ban(row)
            while solver.solve():
                model = set(solver.get_model())
                chosen = [root] + [words[j] for j in order if j+1 in model][:target-1]
                assert len(chosen) == target
                hit = None
                for dim in range(3, d+1):
                    hit = local_core(chosen, q, dim)
                    if hit:
                        break
                if hit is None:
                    Path(filename).write_text(repr(chosen)+'\n')
                    print('signed-face-free witness', q, k, len(chosen), filename, flush=True)
                    return
                core, F = hit
                rounds += 1
                sizes[len(core)] = sizes.get(len(core), 0) + 1
                with open(filename + '.cores', 'a') as f:
                    print(repr(core), file=f)
                for img in orbit(core, q, k % 2):
                    row = frozenset(img)
                    if row not in blocked:
                        blocked.add(row)
                        ban(row)
                if rounds % 25 == 0:
                    print(f'  rounds {rounds} core sizes {sorted(sizes.items())} images {len(blocked)} {time.time()-t0:.0f}s', flush=True)
        print('closed root', i, 'rounds', rounds, 'images', len(blocked), f'{time.time()-t0:.0f}s', flush=True)
    print('no signed-face-free threshold family', q, k, target, 'd', d, 'rounds', rounds,
          'core sizes', sorted(sizes.items()), f'{time.time()-t0:.0f}s', flush=True)


if __name__ == '__main__':
    run(*map(int, sys.argv[1:5]), sys.argv[5])
