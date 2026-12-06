"""Type-weight relaxation for outside points around `size` saturated stars.

Same skeleton enumeration as typed3.py. Group the outside points by type (their
directions from the marked centers). Points of one type t pairwise use directions in
mask[t,t], so there are at most 2^cover_t of them, where cover_t is the minimum number
of adjacent pairs or singletons covering the line classes of mask[t,t] (ROUND5 bucket
argument). Two types that both occur must be compatible: mask[s,t] is nonempty.
So the number of outside points is at most V, the maximum of sum 2^cover_t over
pairwise compatible type families.

Unlike the word-based clique of typed3.py, V uses only marker-local masks, so the
four-star contraction argument applies to it (see ROUND7.md).
Prints, per K, the assignment count, max V, and the budget (5-size)*2^(m-2).
Usage: python typed_relax.py SIZE K [K ...]
"""
import sys
from itertools import combinations, product
from six_centers import bits, templates


def line_cover(classes, k):
    """Minimum number of adjacent pairs/singletons covering a set of line classes mod k."""
    if not classes:
        return 0
    if len(classes) == k:
        return (k + 1) // 2
    start = next(c for c in range(k) if c not in classes)
    total, run = 0, 0
    for i in range(1, k + 1):
        c = (start + i) % k
        if c in classes:
            run += 1
        else:
            total += (run + 1) // 2
            run = 0
    return total


def max_weight_clique(weights, adj):
    """Exact maximum weight clique; adj as list of bitmasks."""
    n = len(weights)
    order = sorted(range(n), key=lambda v: -weights[v])
    best = 0

    def expand(cand, total):
        nonlocal best
        if total > best:
            best = total
        if total + sum(weights[v] for v in cand) <= best:
            return
        for i, v in enumerate(cand):
            rest = [u for u in cand[i + 1:] if adj[v] >> u & 1]
            expand(rest, total + weights[v])
            if total + sum(weights[u] for u in cand[i:]) <= best:
                return

    expand(order, 0)
    return best


def run(k, size, show=3):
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
            n = len(ext)
            mask = [[0] * n for _ in range(n)]
            for s, a in enumerate(ext):
                for t, b in enumerate(ext):
                    m_ = full
                    for u, v in zip(a, b):
                        m_ &= allowed[u, v]
                    mask[s][t] = m_
            weights = []
            for t in range(n):
                cls = {d % k for d in bits(mask[t][t])}
                weights.append(1 << line_cover(cls, k))
            adj = [sum(1 << t for t in range(n) if t != s and mask[s][t]) for s in range(n)]
            value = max_weight_clique(weights, adj) if n else 0
            stats["largest"] = max(stats["largest"], value)
            if value > limit:
                stats["over"] += 1
                if stats["over"] <= show:
                    print("  over budget:", [bin(w) for w in star], edge, "V", value,
                          "weights", sorted(weights, reverse=True)[:8], flush=True)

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
