"""ROUND10: adversarial blow-ups (random levels, bit order, orientations) of skeletons.

python half_search2.py K source samples seed [minW]
  source = a .pkl list of configurations, or 'witness' (ROUND9 deletion witnesses at this K)
Each sample: random subset of a source configuration (or the whole witness), random
admissible blow-up, all triangles checked, then junction pairs tried until one admits a
compressible half (CP-SAT).  Failures are saved and re-checked exactly over all J.
"""
import json, pickle, random, sys, time
from collections import Counter
from itertools import combinations
from half_blowup import blowup, check_all, bad_triples, compressible, alpha_all
from half_search import feasible_half, sub_conf, weights
from half_scan import decode_edges

def run_one(conf, k, rng, order, score):
    N, D, owner = blowup(conf, k, rng=rng)
    assert check_all(N, D, k) is None
    target = (N + 1) // 2
    unk = 0
    for js in sorted(order, key=lambda j: -score[j]):
        ok, T = feasible_half(N, bad_triples(N, D, k, js), target)
        if ok:
            assert compressible(T, D, k, js); score[js] += 1
            return N, D, js, unk
        if ok is None: unk += 1
    return N, D, None, unk

if __name__ == "__main__":
    k, src, samples, seed = int(sys.argv[1]), sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
    minW = int(sys.argv[5]) if len(sys.argv) > 5 else 0
    rng = random.Random(seed)
    if src == "witness":
        confs = []
        for f in ("deletion_examples.json", "deletion_extended.json"):
            confs += [decode_edges(e["n"], e["edges"]) for e in json.load(open(f)) if e["K"] == k]
    else:
        confs = pickle.load(open(src, "rb"))
    order = list(combinations(range(k), 2)); score = Counter({j: 0 for j in order})
    t0, tested, hist, worst = time.time(), 0, Counter(), []
    while tested < samples:
        c = rng.choice(confs); n = 1 + max(max(e) for e in c)
        if src == "witness" and rng.random() < 0.5:
            keep = list(range(n))
        else:
            keep = sorted(rng.sample(range(n), rng.randint(4, min(n - 1, 16))))
        sc = sub_conf(c, keep); W = sum(weights(sc, k))
        if W < minW or W == len(keep): continue
        tested += 1; hist[W] += 1
        N, D, js, unk = run_one(sc, k, rng, order, score)
        if js is None:
            print(f"*** CANDIDATE K={k} keep={keep} W={W} unknown={unk}", flush=True)
            pickle.dump((sc, D), open(f"half_cand2_{k}_{seed}_{tested}.pkl", "wb"))
            res = alpha_all(N, D, k, seconds=120)
            print("   exact max alpha:", max((v[0] or 0) for v in res.values()), "of", N, flush=True)
        if tested % 50 == 0:
            print(f"[{time.time()-t0:.0f}s] tested {tested} W-hist {sorted(hist.items())[-6:]} top J {score.most_common(3)}", flush=True)
    print("done", tested, flush=True)
