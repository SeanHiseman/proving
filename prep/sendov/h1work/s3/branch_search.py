"""Orbit-branch CEGAR for graded upper bounds: the search form of verify_graded.

For each dihedral orbit (in the verifier's order) fix its representative as a
selected word; every other selected word is a neighbor. Find limit further
pairwise-compatible neighbors avoiding all known core images; test the
candidate with lazy_inner; block the core's images everywhere. A branch is
closed when its SAT problem is UNSAT. Closing every branch proves that no
configuration has more than limit grade-c points, and the core file is then a
certificate for verify_graded.py (same branch structure, no extra pruning).

python branch_search.py K c limit out.txt [seed files...]
Cores found are appended to out.txt; seed files (same format) are loaded first.
"""
import sys
import time
from itertools import combinations

from pysat.card import CardEnc, EncType
from pysat.solvers import Solver

from lazy_inner import lazy_inner
from maxsets import maximal_sets


def main(k, grade, limit, out, seeds):
    words = sorted(w for w in maximal_sets(k) if k - w.bit_count() == grade)
    index = {w: i for i, w in enumerate(words)}
    rays = [[d for d in range(2*k) if w >> d & 1] for w in words]

    def permutation(sign, t):
        return [index[sum(1 << ((sign*d+t) % (2*k)) for d in row)] for row in rays]
    transforms = [permutation(s, t) for s in (-1, 1) for t in range(2*k)]
    antipode = permutation(1, k)
    blocked = set()

    def images(core):
        return {tuple(sorted(tr[index[w]] for w in core)) for tr in transforms}

    rows = 0
    for name in seeds + [out]:
        try:
            lines = open(name).read().splitlines()
        except FileNotFoundError:
            continue
        for line in lines:
            blocked |= images(list(map(int, line.split())))
            rows += 1
    print(f"K={k} c={grade} limit={limit}: {len(words)} words, {rows} seed rows,"
          f" {len(blocked)} images", flush=True)

    remaining = set(range(len(words)))
    branch, found, t_start = 0, 0, time.time()
    while remaining:
        root = min(remaining)
        branch += 1
        # As in verify_graded: words of already-closed orbits are excluded,
        # since a clique meeting an earlier orbit was covered by its branch.
        vertices = sorted(v for v in remaining if words[v] & words[antipode[root]])
        ids = {v: i+1 for i, v in enumerate(vertices)}
        clauses = [[-ids[u], -ids[v]] for u, v in combinations(vertices, 2)
                   if not words[u] & words[antipode[v]]]
        groups = []
        for v in vertices:
            for group in groups:
                if all(not words[u] & words[antipode[v]] for u in group):
                    group.append(v)
                    break
            else:
                groups.append([v])
        if len(groups) < limit:
            print(f"branch {branch} root {root}: {len(groups)} groups < {limit}, closed", flush=True)
            remaining -= {tr[root] for tr in transforms}
            continue
        flags = [len(ids)+i+1 for i in range(len(groups))]
        clauses += [[-f, *(ids[v] for v in g)] for f, g in zip(flags, groups)]
        clauses += CardEnc.atleast(flags, bound=limit, top_id=len(ids)+len(groups),
                                   encoding=EncType.totalizer).clauses

        def core_clause(core):
            if all(v == root or v in ids for v in core):
                return [-ids[v] for v in core if v != root]
            return None
        with Solver(name="cadical195", bootstrap_with=clauses) as solver:
            for core in blocked:
                c = core_clause(core)
                if c is not None:
                    solver.add_clause(c)
            iters = 0
            while solver.solve():
                iters += 1
                model = solver.get_model()
                chosen = [root] + [v for v in vertices if model[ids[v]-1] > 0]
                sub = lazy_inner(k, [words[v] for v in chosen])
                if sub is None:
                    print("SAT: realizable set of", len(chosen), "grade", grade, "templates",
                          [words[v] for v in chosen], flush=True)
                    return
                core = [words[chosen[i]] for i in sub]
                with open(out, "a") as f:
                    print(*core, file=f)
                found += 1
                for img in images(core):
                    if img not in blocked:
                        blocked.add(img)
                        c = core_clause(img)
                        if c is not None:
                            solver.add_clause(c)
                if iters % 20 == 0:
                    print(f"  branch {branch} iters {iters} cores {found}"
                          f" {time.time()-t_start:.0f}s", flush=True)
        print(f"branch {branch} root {root}: closed after {iters} cores,"
              f" {len(vertices)} neighbors, {time.time()-t_start:.0f}s", flush=True)
        remaining -= {tr[root] for tr in transforms}
    print(f"UNSAT K={k} c={grade}: no {limit+1} grade-{grade} points;"
          f" {branch} branches, {found} new cores, {time.time()-t_start:.0f}s", flush=True)


if __name__ == "__main__":
    main(int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), sys.argv[4], sys.argv[5:])
