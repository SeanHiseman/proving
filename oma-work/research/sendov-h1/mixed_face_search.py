"""Search for an over-target family of mixed odd grades passing every signed <=d face test.

Same local test as signed_face_search.py, but grades 1,3,5,... are searched together,
so obstructions mixing grades (e.g. a grade-1, grade-3, grade-5 triangle) are used.
Templates of different grades never share a completion, so they are always separated.
"""
from itertools import combinations
from pathlib import Path
import sys
import time

from pysat.card import CardEnc, EncType
from pysat.solvers import Solver

from region_families import templates
from region_orders import orbit
from signed_face_search import local_core


def run(q, target, d, filename):
    t0 = time.time()
    words = [w for k in range(1, q//2+1, 2) for w in templates(q, k)]
    n = len(words)
    ids = {w: i+1 for i, w in enumerate(words)}
    sep = lambda x, y: x[0] & y[1] or x[1] & y[0]
    cnf = [[-ids[x], -ids[y]] for x, y in combinations(words, 2) if not sep(x, y)]
    cnf += CardEnc.atleast(list(range(1, n+1)), bound=target, top_id=n, encoding=EncType.seqcounter).clauses
    rounds, sizes, blocked = 0, {}, set()
    with Solver(name='cadical195', bootstrap_with=cnf) as solver:
        while solver.solve():
            model = set(solver.get_model())
            chosen = [w for w in words if ids[w] in model]
            hit = None
            for dim in range(3, d+1):
                hit = local_core(chosen, q, dim)
                if hit:
                    break
            if hit is None:
                Path(filename).write_text(repr(chosen)+'\n')
                print('signed-face-free mixed witness', q, len(chosen), filename, f'{time.time()-t0:.0f}s', flush=True)
                return
            core, F = hit
            rounds += 1
            sizes[len(core)] = sizes.get(len(core), 0) + 1
            with open(filename + '.cores', 'a') as f:
                print(repr(core), file=f)
            for img in orbit(core, q, 1):
                row = frozenset(img)
                if row not in blocked:
                    blocked.add(row)
                    solver.add_clause([-ids[w] for w in row])
            if rounds % 10 == 0:
                print(f'  rounds {rounds} core sizes {sorted(sizes.items())} images {len(blocked)} {time.time()-t0:.0f}s', flush=True)
    print('no signed-face-free mixed family', q, target, 'd', d, 'rounds', rounds,
          'core sizes', sorted(sizes.items()), f'{time.time()-t0:.0f}s', flush=True)


if __name__ == '__main__':
    run(int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), sys.argv[4])
