"""ROUND10: universal hull-anchored rules (every hull vertex v, candidate type t works?)."""
import pickle, random, sys
from collections import Counter
from itertools import combinations
from half_blowup import blowup, full_dirs, bad_triples, compressible
from half_search import feasible_half, sub_conf, weights
from half_hull import hull_arcs, candidates

def table(N, D, k):
    target = (N + 1) // 2
    work = {}
    for js in combinations(range(k), 2):
        ok, T = feasible_half(N, bad_triples(N, D, k, js), target)
        if ok: assert compressible(T, D, k, js)
        work[js] = bool(ok)
    return work

def stats(N, D, k):
    work = table(N, D, k)
    hv = hull_arcs(N, D, k)
    res = {}
    for t in ("S0", "S1", "E0", "E1"):
        res["all_" + t] = all(work[candidates(a, b, k)[t]] for v, a, b in hv)
        res["some_" + t] = any(work[candidates(a, b, k)[t]] for v, a, b in hv)
    res["all_v_any"] = all(any(work[js] for js in candidates(a, b, k).values()) for v, a, b in hv)
    res["all_v_S0orS1"] = all(work[candidates(a, b, k)["S0"]] or work[candidates(a, b, k)["S1"]] for v, a, b in hv)
    cand = {js for v, a, b in hv for js in candidates(a, b, k).values()}
    return res, len(hv), len(cand), sum(work.values()), len(work)

if __name__ == "__main__":
    agg, frac, bad = Counter(), [], []
    items = []
    for f, k in [("samp_7_8.pkl", 7), ("samp_7_10.pkl", 7), ("hard_7_7.pkl", 7), ("hard_7_8.pkl", 7),
                 ("hard_7_9.pkl", 7), ("samp_9_16.pkl", 9), ("ds0_cex_9_10.pkl", 9), ("confs_9_20.pkl", 9),
                 ("confs_11_40.pkl", 11)]:
        for idx, c in enumerate(pickle.load(open(f, "rb"))):
            n, d = full_dirs(c, k); items.append((f"{f}#{idx}", n, d, k))
    rng = random.Random(11)
    for f, k, reps in (("samp_9_16.pkl", 9, 40), ("confs_11_40.pkl", 11, 30)):
        confs = pickle.load(open(f, "rb")); done = 0
        while done < reps:
            c = rng.choice(confs); n = 1 + max(max(e) for e in c)
            keep = sorted(rng.sample(range(n), rng.randint(4, min(n - 1, 14)))); sc = sub_conf(c, keep)
            if sum(weights(sc, k)) == len(keep): continue
            done += 1; N, D, _ = blowup(sc, k); items.append((f"blowup:{f}:{keep}", N, D, k))
    for tag, N, D, k in items:
        res, nh, nc, nw, nj = stats(N, D, k)
        for key, v in res.items(): agg[key, v] += 1
        frac.append((k, nh, nc, nw, nj))
        for key in ("all_S0", "all_v_any", "all_v_S0orS1"):
            if not res[key]: bad.append((key, tag, N))
    print("rule outcomes (rule, holds) -> count:")
    for key in sorted(agg): print("  ", key, agg[key])
    for k in (7, 9, 11):
        rows = [r for r in frac if r[0] == k]
        if rows:
            print(f"K={k}: items {len(rows)}, mean hull vertices {sum(r[1] for r in rows)/len(rows):.1f}, "
                  f"mean candidate J {sum(r[2] for r in rows)/len(rows):.1f}, mean working J {sum(r[3] for r in rows)/len(rows):.1f} of {rows[0][4]}")
    print("first violations:", bad[:12])
