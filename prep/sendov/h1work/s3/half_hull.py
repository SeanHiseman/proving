"""ROUND10: is a hull-anchored junction pair always a Half Lemma witness?

For a point v whose rays lie in an open half-turn (a hull vertex), let alpha be the first
direction of its ray arc and beta the last (counterclockwise, directions in Z/2K).
Candidate junction pairs (junction j merges line classes j, j+1):
  S0 = {a-1, a}, S1 = {a, a+1}     (a = alpha mod K)
  E0 = {b-1, b}, E1 = {b-2, b-1}   (b = beta mod K)
Report, per configuration, whether some hull vertex and some candidate admits a
compressible subset of size ceil(N/2), and which candidate types succeed.

python half_hull.py            # stored configurations, and full blow-ups of their subsets
"""
import pickle
import random
import sys
from collections import Counter
from itertools import combinations

from half_blowup import blowup, full_dirs, check_all, bad_triples, compressible
from half_search import feasible_half, sub_conf, weights


def hull_arcs(N, D, k):
    mod = 2 * k
    out = []
    for v in range(N):
        ds = sorted({D[v, u] for u in range(N) if u != v})
        if len(ds) == 1:
            out.append((v, ds[0], ds[0]))
            continue
        # largest cyclic gap between successive occupied directions
        gaps = [((ds[(i + 1) % len(ds)] - ds[i]) % mod, i) for i in range(len(ds))]
        g, i = max(gaps)
        if g > k:  # rays fit in an arc shorter than a half-turn
            alpha = ds[(i + 1) % len(ds)]
            beta = ds[i]
            out.append((v, alpha, beta))
    return out


def candidates(alpha, beta, k):
    a, b = alpha % k, beta % k
    raw = {"S0": (a - 1, a), "S1": (a, a + 1), "E0": (b - 1, b), "E1": (b - 2, b - 1)}
    return {t: tuple(sorted(x % k for x in js)) for t, js in raw.items()}


def analyse(N, D, k, cache=None):
    target = (N + 1) // 2
    cache = {} if cache is None else cache
    types = Counter()
    anyok = False
    for v, al, be in hull_arcs(N, D, k):
        for t, js in candidates(al, be, k).items():
            if js[0] == js[1]:
                continue
            if js not in cache:
                ok, T = feasible_half(N, bad_triples(N, D, k, js), target)
                if ok:
                    assert compressible(T, D, k, js)
                cache[js] = ok
            if cache[js]:
                types[t] += 1
                anyok = True
    return anyok, types, cache


if __name__ == "__main__":
    srcs = [("samp_7_8.pkl", 7), ("samp_7_10.pkl", 7), ("hard_7_7.pkl", 7), ("hard_7_8.pkl", 7),
            ("hard_7_9.pkl", 7), ("samp_9_16.pkl", 9), ("ds0_cex_9_10.pkl", 9),
            ("confs_9_20.pkl", 9), ("confs_11_40.pkl", 11)]
    tot, fails = Counter(), []
    for f, k in srcs:
        for idx, c in enumerate(pickle.load(open(f, "rb"))):
            n, d = full_dirs(c, k)
            ok, types, _ = analyse(n, d, k)
            tot[f, ok] += 1
            if not ok:
                fails.append((f, idx, n))
            tot["types"] += 0
            for t, x in types.items():
                tot["type:" + t] += 1 if x else 0
    print("full configurations:", {k: v for k, v in tot.items() if k != "types"})
    print("failures (file, index, N):", fails[:20], len(fails))
    # blow-ups of random subsets
    rng = random.Random(7)
    bt, bfail = Counter(), []
    for f, k, reps in (("confs_9_20.pkl", 9, 60), ("samp_9_16.pkl", 9, 60), ("confs_11_40.pkl", 11, 60)):
        confs = pickle.load(open(f, "rb"))
        done = 0
        while done < reps:
            c = rng.choice(confs)
            n = 1 + max(max(e) for e in c)
            keep = sorted(rng.sample(range(n), rng.randint(4, min(n - 1, 14))))
            sc = sub_conf(c, keep)
            if sum(weights(sc, k)) == len(keep):
                continue
            done += 1
            N, D, _ = blowup(sc, k)
            ok, types, _ = analyse(N, D, k)
            bt[f, ok] += 1
            if not ok:
                bfail.append((f, keep, N))
    print("blow-ups:", dict(bt))
    print("blow-up failures:", bfail[:10], len(bfail))
