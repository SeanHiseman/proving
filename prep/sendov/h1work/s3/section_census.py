"""Alternating-section usage of actual D(K) configurations (ROUND16 double count).

For each point build its sparse side word and template, check pairwise separation,
then list, for every rotated alternating section, which signed completions are used.
"""
from collections import Counter
from itertools import combinations, product
from math import comb
import sys

from graded_search import changes


def extremal(k):
    """The ROUND11 equality witness: three clusters over an outer triangle."""
    outer = {(0,1):0, (0,2):1, (1,2):k-1}
    levels = [range(3,k-1,2), range(2,k-2,2), range(3,k-3,2)]
    points = [(p,b) for p,ls in enumerate(levels) for b in range(1 << len(ls))]
    rays = [0]*len(points)
    edges = {}
    for i,j in combinations(range(len(points)),2):
        p,a = points[i]
        q,b = points[j]
        d = outer[p,q] if p != q else levels[p][(a^b).bit_length()-1]
        edges[i,j] = d
        rays[i] |= 1 << d
        rays[j] |= 1 << ((d+k) % (2*k))
    return rays, edges


def template(mask, k):
    """Side bits s_0..s_{k-1} (s_k = 1-s_0); region i fixed iff s_i == s_{i+1}."""
    s = [None]*k
    for d in range(k):
        for sign, bit in ((1, d), (0, d+k)):
            if mask >> bit & 1:
                for pos in (d, d+1):
                    if pos == k:
                        assert s[0] in (None, 1-sign)
                        s[0] = 1-sign
                    else:
                        assert s[pos] in (None, sign)
                        s[pos] = sign
    start = next(i for i in range(k) if s[i] is not None)
    for step in range(1, k+1):
        i = (start+step) % k
        if s[i] is None:
            prev = s[i-1] if i > 0 else 1-s[k-1]
            s[i] = prev
    ext = s + [1-s[0]]
    return tuple(ext[i] if ext[i] == ext[i+1] else None for i in range(k))


def completions(t, k):
    blanks = [i for i in range(k) if t[i] is None]
    for choice in product((0,1), repeat=len(blanks)):
        bits = list(t)
        for i,b in zip(blanks, choice):
            bits[i] = b
        ext = bits + [1-bits[0]]
        mask = sum(1 << i for i in range(k) if ext[i] != ext[i+1])
        yield mask, bits[0]


def census(rays, k, edges=None, show=True):
    e = k//2
    temps = [template(r, k) for r in rays]
    for r,t in zip(rays, temps):
        assert changes(r, k) == sum(x is None for x in t)
    if edges:
        for (i,j), d in edges.items():
            c = d % k
            assert temps[i][c] is not None and temps[j][c] is not None and temps[i][c] != temps[j][c]
    grades = Counter(sum(x is None for x in t) for t in temps)
    alt = [sum(1 << ((s+2*i) % k) for i in range(e)) for s in range(k)]
    full = (1 << k)-1
    used = [set() for _ in range(k)]
    for t in temps:
        for mask, b0 in completions(t, k):
            for s in range(k):
                if not mask & (full ^ alt[s]):
                    assert (mask, b0) not in used[s]
                    used[s].add((mask, b0))
    H = Counter()
    holes = []
    for s in range(k):
        level = {(s+2*i) % k: i for i in range(e)}
        for sub in range(1 << e):
            if bin(sub).count('1') % 2 == 0:
                continue
            mask = sum(1 << ((s+2*i) % k) for i in range(e) if sub >> i & 1)
            for b0 in (0,1):
                if (mask, b0) not in used[s]:
                    lv = tuple(i for i in range(e) if sub >> i & 1)
                    H[len(lv)] += 1
                    holes.append((s, lv, b0))
    if show:
        print(f"K={k} N={len(rays)} grades {sorted(grades.items())}")
        for g in sorted(grades):
            need = (e-1)*comb(e-2, g-2) if g >= 2 else 0
            print(f"  grade {g}: H={H[g]} (2qC(e,k)-(q-k)N = {2*k*comb(e,g)-(k-g)*grades[g]}), target needs {need}")
        per = Counter(s for s,_,_ in holes)
        print("  holes per section", [per[s] for s in range(k)])
    return temps, holes


if __name__ == "__main__":
    for k in map(int, sys.argv[1:]):
        rays, edges = extremal(k)
        temps, holes = census(rays, k, edges)
        for h in holes[:40]:
            print("   ", h)
