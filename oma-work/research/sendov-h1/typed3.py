"""Typed clique bound for outside points around `size` saturated stars.

Same skeleton enumeration as four_stars.py. Each outside point is a pair
(type, word): its directions from the marked centers, and a maximal sparse
set of directions (no two at cyclic distance K-1 or K) containing its rays
back to the marked centers. Two outside points of types a, b are adjacent
when some direction d from the first to the second lies in the type-pair
mask (valid triangles with every marked center), in the first word, and
with d+K in the second word. Actual outside points form a clique.

Prints, for each K, the number of normalized assignments, the largest typed
clique number, and the budget (5-size)*2^(m-2).
Usage: python typed3.py SIZE K [K ...]
"""
import sys
from itertools import combinations, product
from six_centers import bits, templates
from maxsets import maximal_sets


def max_clique(n, adj):
    """Exact clique number of a graph given as bitmask adjacency (greedy colouring bound)."""
    best = 0

    def colour_order(P):
        order, bounds, colour = [], [], 0
        U = P
        while U:
            colour += 1
            Q = U
            while Q:
                v = (Q & -Q).bit_length() - 1
                Q &= ~(1 << v) & ~adj[v]
                U &= ~(1 << v)
                order.append(v)
                bounds.append(colour)
        return order, bounds

    def expand(size, P):
        nonlocal best
        order, bounds = colour_order(P)
        for i in range(len(order) - 1, -1, -1):
            if size + bounds[i] <= best:
                return
            v = order[i]
            NP = P & adj[v]
            if NP:
                expand(size + 1, NP)
            elif size + 1 > best:
                best = size + 1
            P &= ~(1 << v)

    expand(0, (1 << n) - 1)
    return best


def run(k, size):
    mod = 2 * k
    full = (1 << mod) - 1
    lines = (1 << k) - 1
    words = templates(k)
    opposite = lambda w: ((w << k) | (w >> k)) & full
    containing = [0] * mod
    for i, w in enumerate(words):
        for d in bits(w):
            containing[d] |= 1 << i
    adjacency = []
    for w in words:
        nb = 0
        for d in bits(opposite(w)):
            nb |= containing[d]
        adjacency.append(nb)

    def valid(a, b, c):
        turns = ((b - a) % mod, (c - b) % mod, (a - c) % mod)
        return all(2 <= x <= k for x in turns) or all(2 <= (-x) % mod <= k for x in turns)

    allowed = {(a, b): sum(1 << d for d in range(mod) if valid(a, d, (b + k) % mod))
               for a in range(mod) for b in range(mod)}
    sparse = maximal_sets(k)
    pairs = list(combinations(range(size), 2))
    triples = list(combinations(range(size), 3))
    seen = set()
    stats = {"assignments": 0, "largest": 0, "over": 0}
    limit = (5 - size) << ((k - 5) // 2)

    def test(indices):
        star = [words[i] for i in indices]
        marks = 0
        for w in star:
            marks |= (w | (w >> k)) & lines
        cover = marks | (marks << k)
        if (cover | cover >> 1 | cover >> 2 | cover >> 3 | cover >> 4) & lines != lines:
            return
        key = min(tuple(sorted(((w >> d) | (w << (mod - d))) & full for w in star))
                  for d in range(mod) if any(w >> d & w >> ((d + 1) % mod) & 1 for w in star))
        if key in seen:
            return
        seen.add(key)
        rays = list(product(*(list(bits(w)) for w in star)))
        for choice in product(*(bits(star[i] & opposite(star[j])) for i, j in pairs)):
            edge = dict(zip(pairs, choice))
            if not all(allowed[edge[i, j], edge[i, h]] >> edge[j, h] & 1 for i, j, h in triples):
                continue
            ext = [r for r in rays if all(allowed[edge[i, j], r[i]] >> r[j] & 1 for i, j in pairs)]
            stats["assignments"] += 1
            verts = []
            for t, r in enumerate(ext):
                need = 0
                for d in r:
                    need |= 1 << ((d + k) % mod)
                verts.extend((t, w) for w in sparse if w & need == need)
            mask = {}
            for s, a in enumerate(ext):
                for t, b in enumerate(ext):
                    m_ = full
                    for u, v in zip(a, b):
                        m_ &= allowed[u, v]
                    mask[s, t] = m_
            n = len(verts)
            adj = [0] * n
            for x in range(n):
                s, u = verts[x]
                for y in range(x + 1, n):
                    t, v = verts[y]
                    if mask[s, t] & u & opposite(v):
                        adj[x] |= 1 << y
                        adj[y] |= 1 << x
            omega = max_clique(n, adj) if n else 0
            stats["largest"] = max(stats["largest"], omega)
            if omega > limit:
                stats["over"] += 1
                if stats["over"] <= 3:
                    print("  over budget:", [bin(w) for w in star], edge, "omega", omega, flush=True)

    def extend(chosen, candidates):
        if len(chosen) == size:
            test(chosen)
            return
        while candidates.bit_count() >= size - len(chosen):
            bit = candidates & -candidates
            i = bit.bit_length() - 1
            candidates ^= bit
            extend(chosen + [i], candidates & adjacency[i])

    for i, w in enumerate(words):
        if w & 3 == 3:
            extend([i], adjacency[i])
    return stats, limit


if __name__ == "__main__":
    size = int(sys.argv[1])
    for k in map(int, sys.argv[2:]):
        stats, limit = run(k, size)
        print(k, stats, "budget", limit, flush=True)
