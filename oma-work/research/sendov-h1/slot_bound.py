"""Capped slot bound for the graded census of a full blow-up (ROUND12 §7).

Global occupied line classes cut Z/K into arcs. Arc i has n_i = floor(len/2)
full slots and, if odd, one half-slot h_i. Center p's gap j (a run of arcs)
has floor(o_j/2) extra transitions beyond its full slots; they are sent to a
chosen set of half-slots of odd arcs in that gap (H_p is the union).
A point maps to the set S of change positions. At most one point per center
and at most two points overall map to each S (antipodal argument). Hence

  census_c <= sum_S min(2, #{p : S cap H subset H_p, S passes p's parity test}).

Without the cap the right side equals the census exactly (sanity check).
"""
from itertools import combinations, product
from math import comb


def parity_poly(n, odd, c):
    """Coefficients of E_n or O_n up to degree c."""
    return [comb(n, i) if i % 2 == odd else 0 for i in range(c+1)]


def mul(a, b, c):
    out = [0]*(c+1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b[:c+1-i]):
                out[i+j] += x*y
    return out


def structure(conf, k):
    """Arcs, odd arcs and, per center, gaps as (arc list, reversal parity)."""
    n = 1 + max(max(e) for e in conf)
    stars = [set() for _ in range(n)]
    for (p, q), d in conf.items():
        stars[p].add(d)
        stars[q].add((d+k) % (2*k))
    classes = sorted({d % k for s in stars for d in s})
    pos = {c: i for i, c in enumerate(classes)}
    arcs = [((classes[(i+1) % len(classes)] - c) % k) or k for i, c in enumerate(classes)]
    centers = []
    for rays in stars:
        rays = sorted(rays, key=lambda d: d % k)
        gaps = []
        for a, b in zip(rays, rays[1:] + [rays[0]]):
            change = (a < k) ^ (b < k) ^ (b % k <= a % k)
            i, j = pos[a % k], pos[b % k]
            span = [(i+t) % len(arcs) for t in range(((j-i) % len(arcs)) or len(arcs))]
            gaps.append((span, int(change)))
        centers.append(gaps)
    return arcs, centers


def choices(arcs, centers):
    """All ways to pick floor(o/2) odd arcs in every gap of every center."""
    per_center = []
    for gaps in centers:
        options = [[()]]
        for span, _ in gaps:
            odd = [i for i in span if arcs[i] % 2]
            options.append(list(combinations(odd, len(odd)//2)))
        per_center.append([frozenset(x for part in pick for x in part)
                           for pick in product(*options)])
    return per_center


def bound(arcs, centers, H, c, cap=2):
    """Capped (or uncapped, cap=None) slot bound polynomial up to degree c."""
    half = sorted(set().union(*H))
    full = [a//2 for a in arcs]
    total = [0]*(c+1)
    for r in range(len(half)+1):
        for A in combinations(half, r):
            A = set(A)
            # parity of S-count in arc i = full parity v_i + [i in A]
            for v in product((0, 1), repeat=len(arcs)):
                passing = 0
                for p, gaps in enumerate(centers):
                    if not A <= H[p]:
                        continue
                    if all(sum(v[i] + (i in A) for i in span) % 2 == ch for span, ch in gaps):
                        passing += 1
                if not passing:
                    continue
                poly = [1] + [0]*c
                for i, n in enumerate(full):
                    poly = mul(poly, parity_poly(n, v[i], c), c)
                weight = passing if cap is None else min(cap, passing)
                for i in range(c+1-r):
                    total[i+r] += weight*poly[i]
    return total
