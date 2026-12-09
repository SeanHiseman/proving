"""Solver-free certificates for all grades of the nine- and eleven-region slices."""
from functools import lru_cache
from itertools import combinations, product
from math import comb
from pathlib import Path
import sys

from region_families import threshold


def orderable(words, q):
    # A label records both the region and the order of the pair at cut zero.
    # At cut t its comparison is unchanged iff the region is at least t.
    edges = list(combinations(range(len(words)),2))
    domains = []
    for i,j in edges:
        a,b = words[i]
        c,d = words[j]
        conflicts = (a&d) | (b&c)
        domains.append({h for h in range(2*q) if conflicts >> (h%q) & 1})
    domains[0] = {h for h in domains[0] if h<q}  # reverse all orders if needed

    @lru_cache(None)
    def valid(a,b,c):
        # a=ij, b=jk, c=ik. Forbid a cyclic comparison at every cut.
        for t in range(q):
            x,y,z = [(d<q) ^ (d%q<t) for d in (a,b,c)]
            if x == y != z:
                return False
        return True

    constraints = []
    for i,j,k in combinations(range(len(words)),3):
        tri = tuple(edges.index(e) for e in [(i,j),(j,k),(i,k)])
        triples = [ds for ds in product(*(domains[e] for e in tri)) if valid(*ds)]
        constraints.append((tri,triples))

    def search(state):
        while True:
            changed = False
            for (a,b,c), rows in constraints:
                supported = [(x,y,z) for x,y,z in rows if x in state[a] and y in state[b] and z in state[c]]
                if not supported:
                    return False
                for e, values in zip((a,b,c),zip(*supported)):
                    new = set(values)
                    if new != state[e]:
                        state[e] = new
                        changed = True
            if not changed:
                break
        choices = [(len(v),e) for e,v in enumerate(state) if len(v)>1]
        if not choices:
            return True
        _, e = min(choices)
        for h in sorted(state[e]):
            branch = state[:]
            branch[e] = {h}
            if search(branch):
                return True
        return False

    return search(domains)


def images(core, q, grade):
    # Read the signed masks on the universal cover, then take one new period.
    for step in (-1,1):
        for start in range(2*q):
            result = []
            for w in core:
                masks = [0,0]
                for i in range(q):
                    wrap,j = divmod(start+step*i,q)
                    for s in (0,1):
                        if w[s]>>j&1:
                            masks[s ^ ((wrap*grade)&1)] |= 1<<i
                result.append(tuple(masks))
            yield frozenset(result)
            yield frozenset(w[::-1] for w in result)


def verify(q):
    blocked = {}
    for line in Path(__file__).with_name('region_cores.txt').read_text().splitlines():
        size,c,*masks = map(int,line.split())
        if size != q:
            continue
        core = list(zip(masks[::2],masks[1::2]))
        assert not orderable(core,q), core
        blocked.setdefault(c,set()).update(images(core,q,c))
        print('excluded core',q,c,len(core),flush=True)
    e = q//2
    for c in range(e+1):
        limit = 2*comb(e,c) + (comb(e-1,c-1) if c else 0)
        count = 0
        for family in threshold(q,c,limit+1):
            members = set(family)
            assert any(core <= members for core in blocked.get(c,())), (q,c,family)
            count += 1
        print('q',q,'grade',c,'limit',limit,'threshold families excluded',count,flush=True)


if __name__ == '__main__':
    for q in map(int,sys.argv[1:]):
        verify(q)
