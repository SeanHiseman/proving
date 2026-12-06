"""Resume a finite L(K) search using complete dihedral orbits of point cores.

Run from s3, e.g. python orbit_cegar.py 13 81 orbit_13_81.txt.
Uses the precomputed badtri_K.pkl from tri13.py. Each new row persists one
unrealizable point set, sufficient to reconstruct all its orbit clauses.
"""
from itertools import combinations
from pathlib import Path
from random import Random
import pickle
import sys

from pysat.formula import IDPool
from pysat.solvers import Solver
from cegar import inner
from cliques import color_bound, graph, rot
from mycard import CardEnc


def permutations(words, k):
    index = {word: i for i, word in enumerate(words)}
    mirror = [sum(1 << (-d % (2*k)) for d in range(2*k) if w >> d & 1)
              for w in words]
    return [[index[rot(w, a, 2*k)] for w in base]
            for base in (words, mirror) for a in range(2*k)]


def run(k, target, checkpoint):
    words, neighbors = graph(k)
    n = len(words)
    pool = IDPool(start_from=n+1)
    transforms = permutations(words, k)
    random = Random(504)
    order, colors = color_bound((1 << n)-1, neighbors)
    groups = [[] for _ in range(max(colors))]
    for v, color in zip(order, colors):
        groups[color-1].append(v+1)
    with Solver(name="cadical195") as solver:
        for u, v in combinations(range(n), 2):
            if not neighbors[u] >> v & 1:
                solver.add_clause([-u-1, -v-1])
        # At most one member per color, so count occupied colors.
        occupied = [pool.id(("used", i)) for i in range(len(groups))]
        for flag, group in zip(occupied, groups):
            solver.add_clause([-flag, *group])
        for clause in CardEnc.atleast(occupied, target, vpool=pool).clauses:
            solver.add_clause(clause)
        # One hull point can extend to the consecutive word [0,K-2].
        solver.add_clause([1 + words.index((1 << (k-1))-1)])
        with open(f"badtri_{k}.pkl", "rb") as source:
            for core in pickle.load(source):
                solver.add_clause([-v-1 for v in core])
        blocked = set()

        def block(core):
            for perm in transforms:
                image = tuple(sorted(perm[v] for v in core))
                if image not in blocked:
                    blocked.add(image)
                    solver.add_clause([-v-1 for v in image])

        for path in [Path(f"c{k}_{target}.txt"), *Path(f"cores_{k}_{target}").glob("w*.txt"), checkpoint]:
            if path.exists():
                for line in path.read_text().splitlines():
                    if line.strip():
                        block(list(map(int, line.split())))
        print(f"{len(groups)} colors, {len(blocked)} orbit clauses initially", flush=True)
        with checkpoint.open("a") as output:
            count = 0
            while solver.solve():
                positives = set(solver.get_model())
                chosen = [v for v in range(n) if v+1 in positives]
                random.shuffle(chosen)
                # First try a small induced subinstance. A satisfiable sample
                # gives no conclusion about the entire clique.
                for pts in (chosen[:20], chosen[:36], chosen):
                    core = inner(k, [words[v] for v in pts])
                    if core is not None:
                        core = sorted(pts[i] for i in core)
                        block(core)
                        print(*core, file=output, flush=True)
                        break
                else:
                    print("Full triangle instance SAT on", sorted(chosen), flush=True)
                    return
                count += 1
                if count % 25 == 0:
                    print(f"{count} new cores, {len(blocked)} orbit clauses", flush=True)
            print(f"UNSAT: L({k}) < {target}; {count} new cores", flush=True)


if __name__ == "__main__":
    run(int(sys.argv[1]), int(sys.argv[2]), Path(sys.argv[3]))
