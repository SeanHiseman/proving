"""Independent upper-certificate check. Run: python verify_graded.py K c limit cores.txt.

Enumerate maximal sparse ray sets, backtrack over core edge labels, and check
each orbit of a selected vertex with Glucose and a native totalizer.
"""
from itertools import combinations
from pathlib import Path
import sys

from pysat.card import CardEnc, EncType
from pysat.solvers import Glucose4
from maxsets import maximal_sets


def realizable(words, k):
    n = len(words)
    edges = {}
    rays = [{d for d in range(2*k) if w >> d & 1} for w in words]
    options = {(i,j): [d for d in rays[i] if (d+k)%(2*k) in rays[j]]
               for i,j in combinations(range(n),2)}
    pairs = sorted(options,key=lambda pair: len(options[pair]))

    def angle(d,e):
        return min((d-e)%(2*k),(e-d)%(2*k))

    def assign(t):
        if t == len(pairs):
            return True
        i,j = pairs[t]
        for d in options[i,j]:
            edges[i,j], edges[j,i] = d, (d+k)%(2*k)
            for r in range(n):
                if (i,r) in edges and (j,r) in edges:
                    angles = (angle(edges[i,j],edges[i,r]), angle(edges[j,i],edges[j,r]),
                              angle(edges[r,i],edges[r,j]))
                    if max(angles) > k-2 or sum(angles) != k:
                        break
            else:
                if assign(t+1):
                    return True
            del edges[i,j], edges[j,i]
        return False
    return assign(0)


def verify(k, grade, limit, filename):
    words = sorted(w for w in maximal_sets(k) if k-w.bit_count() == grade)
    index = {w:i for i,w in enumerate(words)}
    rays = [[d for d in range(2*k) if w >> d & 1] for w in words]
    def permutation(sign,t):
        return [index[sum(1 << ((sign*d+t)%(2*k)) for d in row)] for row in rays]
    transforms = [permutation(sign,t) for sign in (-1,1) for t in range(2*k)]
    antipode = permutation(1,k)
    blocked = set()
    rows = Path(filename).read_text().splitlines()
    for line in rows:
        core = list(map(int,line.split()))
        assert not realizable(core,k), core
        for tr in transforms:
            blocked.add(tuple(sorted(tr[index[w]] for w in core)))
    # Some selected word is in the earliest selected orbit. Move that word to
    # its representative. All other selected words must be its neighbors.
    remaining = set(range(len(words)))
    branches = 0
    while remaining:
        root = min(remaining)
        vertices = sorted(v for v in remaining if words[v] & words[antipode[root]])
        ids = {v:i+1 for i,v in enumerate(vertices)}
        clauses = [[-ids[u],-ids[v]] for u,v in combinations(vertices,2)
                   if not words[u] & words[antipode[v]]]
        for core in blocked:
            if all(v == root or v in ids for v in core):
                clauses.append([-ids[v] for v in core if v != root])
        # One selected word is the root, hence a violation needs 'limit' others.
        groups = []
        for v in vertices:
            for group in groups:
                if all(not words[u] & words[antipode[v]] for u in group):
                    group.append(v)
                    break
            else:
                groups.append([v])
        if len(groups) >= limit:
            flags = [len(ids)+i+1 for i in range(len(groups))]
            clauses.extend([-f, *(ids[v] for v in group)] for f,group in zip(flags,groups))
            clauses += CardEnc.atleast(flags,bound=limit,encoding=EncType.totalizer).clauses
            with Glucose4(bootstrap_with=clauses) as solver:
                if solver.solve():
                    raise ValueError(f"uncovered clique at root {words[root]}")
        remaining -= {tr[root] for tr in transforms}
        branches += 1
        print("orbit", branches, "checked", flush=True)
    print(f"verified K={k} c={grade} upper={limit}, {len(words)} words, "
          f"{len(rows)} core rows, {len(blocked)} images, {branches} orbit branches")


if __name__ == "__main__":
    verify(*map(int,sys.argv[1:4]),sys.argv[4])
