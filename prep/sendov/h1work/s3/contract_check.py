"""Weighted junction contraction on stored D(K) configurations, viewed as skeletons.

For a skeleton S (all points are centers), W(S) = sum_p 2^r(p) (ROUND5 gap formula).
Contracting a junction pair J = {j1, j2} (junction j merges line classes j and j+1)
gives a D(K-2) skeleton S/J if no triangle becomes invalid. Induction on K closes the
weighted bound whenever W(S) <= 2 W(S/J).

Claimed drop rule: r(p) - r'(p) <= 1 unless j1 and j2 lie in two different gaps of p,
both of even length >= 4. This script checks the drop rule against direct computation
and reports, per configuration, how many J are valid and how many satisfy W <= 2 W'.
Usage: python contract_check.py
"""
import pickle
from itertools import combinations


def valid(a, b, c, mod, k):
    turns = ((b - a) % mod, (c - b) % mod, (a - c) % mod)
    return all(2 <= x <= k for x in turns) or all(2 <= (-x) % mod <= k for x in turns)


def directions(conf, k):
    n = 1 + max(max(e) for e in conf)
    d = {}
    for (i, j), v in conf.items():
        d[i, j] = v
        d[j, i] = (v + k) % (2 * k)
    return n, d


def r_of(classes, k):
    cl = sorted(classes)
    if len(cl) == 1:
        gaps = [k]
    else:
        gaps = [(cl[(i + 1) % len(cl)] - cl[i]) % k for i in range(len(cl))]
    return sum(max(0, g // 2 - 1) for g in gaps), gaps, cl


def gap_index(cl, k, j):
    """Index of p's gap containing junction j (between classes j and j+1); None if gap 1."""
    for i, a in enumerate(cl):
        b = cl[(i + 1) % len(cl)] if len(cl) > 1 else a + k
        g = (b - a) % k or k
        if (j - a) % k < g:
            if g == 1:
                return None
            return i
    raise AssertionError


def contract(n, d, k, js):
    """Return new direction dict at K-2, or None if some triangle is invalid."""
    mod, k2 = 2 * k, k - 2
    # rotate so that no junction is K-1 (keeps the merge away from the wrap)
    rot = next(t for t in range(k) if all((j + t) % k != k - 1 for j in js))
    bounds = sorted(((j + rot) % k) for j in js) + sorted(((j + rot) % k) + k for j in js)

    def phi(x):
        x = (x + rot) % mod
        return x - sum(1 for b in bounds if b < x)

    nd = {e: phi(v) for e, v in d.items()}
    for i, j, h in combinations(range(n), 3):
        if not valid(nd[i, j], nd[j, h], nd[h, i], 2 * k2, k2):
            return None
    return nd


def weights(n, d, k):
    out = []
    for p in range(n):
        out.append(r_of({d[p, q] % k for q in range(n) if q != p}, k))
    return out


def analyse(conf, k):
    n, d = directions(conf, k)
    base = weights(n, d, k)
    W = sum(1 << r for r, _, _ in base)
    nvalid, ngood, bad_rule = 0, 0, 0
    for js in combinations(range(k), 2):
        nd = contract(n, d, k, js)
        if nd is None:
            continue
        nvalid += 1
        new = weights(n, nd, k - 2)
        W2 = sum(1 << r for r, _, _ in new)
        if W <= 2 * W2:
            ngood += 1
        for p in range(n):
            r, gaps, cl = base[p]
            drop = r - new[p][0]
            gi = [gap_index(cl, k, j) for j in js]
            predicted_big = (gi[0] is not None and gi[1] is not None and gi[0] != gi[1]
                             and all(gaps[g] % 2 == 0 and gaps[g] >= 4 for g in gi))
            if drop > 2 or drop < 0 or (drop == 2) != predicted_big:
                bad_rule += 1
    return n, W, nvalid, ngood, bad_rule


if __name__ == "__main__":
    for f, k in (("samp_7_10.pkl", 7), ("samp_7_8.pkl", 7), ("samp_9_16.pkl", 9),
                 ("confs_9_20.pkl", 9), ("confs_11_40.pkl", 11)):
        confs = pickle.load(open(f, "rb"))
        rows = [analyse(c, k) for c in confs]
        print(f, "K", k, "configs", len(rows),
              "| N,W:", sorted({(r[0], r[1]) for r in rows})[:4],
              "| valid J (min,max):", (min(r[2] for r in rows), max(r[2] for r in rows)),
              "| configs with a good J:", sum(1 for r in rows if r[3]),
              "| drop-rule mismatches:", sum(r[4] for r in rows), flush=True)
