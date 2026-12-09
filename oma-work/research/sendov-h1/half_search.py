"""ROUND10: random search for Half Lemma counterexamples among full blow-ups.

Skeletons = random subsets of stored D(K) configurations (any subset is again a D(K)
configuration).  For each, the full blow-up X is built and checked; then junction pairs
are tried (most successful first) until one admits a compressible subset of size
ceil(|X|/2) (CP-SAT feasibility).  If none does, the blow-up is a candidate
counterexample and is saved with an exact per-J table.

python half_search.py K source.pkl samples seed [minW]
"""
import pickle
import random
import sys
import time
from collections import Counter
from itertools import combinations

from ortools.sat.python import cp_model

from half_blowup import blowup, full_dirs, check_all, bad_triples, compressible, alpha_all, r_of


def sub_conf(conf, keep):
    idx = {p: i for i, p in enumerate(keep)}
    return {(idx[a], idx[b]): v for (a, b), v in conf.items() if a in idx and b in idx}


def weights(conf, k):
    n, d = full_dirs(conf, k)
    return [1 << r_of([d[p, q] % k for q in range(n) if q != p], k) for p in range(n)]


def feasible_half(N, bad, target, seconds=30.0):
    m = cp_model.CpModel()
    x = [m.NewBoolVar("") for _ in range(N)]
    for a, b, c in bad:
        m.AddBoolOr([x[a].Not(), x[b].Not(), x[c].Not()])
    m.Add(sum(x) >= target)
    s = cp_model.CpSolver()
    s.parameters.max_time_in_seconds = seconds
    s.parameters.num_workers = 2
    st = s.Solve(m)
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        return True, [i for i in range(N) if s.Value(x[i])]
    if st == cp_model.INFEASIBLE:
        return False, None
    return None, None


def test(conf, k, order, score):
    N, D, owner = blowup(conf, k)
    assert check_all(N, D, k) is None
    target = (N + 1) // 2
    unknown = 0
    for js in sorted(order, key=lambda j: -score[j]):
        bad = bad_triples(N, D, k, js)
        ok, T = feasible_half(N, bad, target)
        if ok:
            assert compressible(T, D, k, js)
            score[js] += 1
            return N, js, unknown
        if ok is None:
            unknown += 1
    return N, None, unknown


if __name__ == "__main__":
    k = int(sys.argv[1])
    src = sys.argv[2]
    samples = int(sys.argv[3])
    rng = random.Random(int(sys.argv[4]))
    minW = int(sys.argv[5]) if len(sys.argv) > 5 else 0
    confs = pickle.load(open(src, "rb"))
    order = list(combinations(range(k), 2))
    score = Counter({j: 0 for j in order})
    t0 = time.time()
    tested, hist = 0, Counter()
    while tested < samples:
        c = rng.choice(confs)
        n = 1 + max(max(e) for e in c)
        s = rng.randint(4, min(n - 1, 16))
        keep = sorted(rng.sample(range(n), s))
        sc = sub_conf(c, keep)
        w = weights(sc, k)
        W = sum(w)
        if W < minW or W == s:
            continue
        tested += 1
        N, js, unk = test(sc, k, order, score)
        hist[W] += 1
        if js is None:
            print(f"*** CANDIDATE: K={k} keep={keep} weights={w} W={W} unknown={unk}", flush=True)
            pickle.dump(sc, open(f"half_cand_{k}_{tested}.pkl", "wb"))
            res = alpha_all(*blowup(sc, k)[:2], k, seconds=120)
            print("   exact:", max((v[0] or 0) for v in res.values()), "of", N,
                  "non-optimal:", sum(1 for v in res.values() if v[1] not in ("OPTIMAL", "TRIVIAL")), flush=True)
        if tested % 25 == 0:
            print(f"[{time.time() - t0:.0f}s] tested {tested}, W histogram {sorted(hist.items())}, "
                  f"top J {score.most_common(4)}", flush=True)
    print("done", tested, "no candidate" if True else "", flush=True)
