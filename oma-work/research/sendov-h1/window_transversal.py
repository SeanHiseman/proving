"""Test the window-transversal route of hamiltoneyeinc/erdos504-lean on stored configurations.

Their Lean theorem (TransversalReduction.lean): for C : TBConfig N (2n-1) and any set T
meeting every chain i<j<k with a(i,j) <= 2 and a(j,k) <= 2, N <= 2^(n-1) + |T|.
Rotating the cut gives the same bound at every 3-class window. So the child step follows if
min over cuts c of tau_c (minimum chain transversal) is <= 2^(n-3) = 2^(m-2), K = 2m+1.

Configurations are dicts {(i,j): d} with i<j, d the direction in Z/2K (reverse is d+K).
Usage: python window_transversal.py   (runs on the stored pickles)
"""
import pickle
import sys
from itertools import combinations
from ortools.sat.python import cp_model


def direction(conf, K, p, q):
    return conf[p, q] if p < q else (conf[q, p] + K) % (2 * K)


def cut_labels(conf, K, N, c):
    """Order and labels at cut c: p before q iff (d(p,q)-c) mod 2K < K."""
    lab = {}
    for p in range(N):
        for q in range(N):
            if p != q:
                lab[p, q] = (direction(conf, K, p, q) - c) % (2 * K)
    # p precedes q iff lab < K; rank = number of predecessors
    rank = {p: sum(1 for q in range(N) if q != p and lab[q, p] < K) for p in range(N)}
    order = sorted(range(N), key=lambda p: rank[p])
    assert sorted(rank.values()) == list(range(N)), "cut order is not linear"
    a = {}
    for x in range(N):
        for y in range(x + 1, N):
            p, q = order[x], order[y]
            assert lab[p, q] < K
            a[x, y] = lab[p, q]
    return a


def check_tb(a, N, K):
    for i, j, k in combinations(range(N), 3):
        x, y, z = a[i, j], a[j, k], a[i, k]
        assert min(x, y) <= z <= max(x, y), "betweenness"
        assert abs(x - y) >= 2, "middle gap"
    for j in range(N):
        outs = {a[j, k] for k in range(j + 1, N)}
        ins = {a[i, j] for i in range(j)}
        assert not (0 in outs and K - 1 in outs), "war"
        assert not (0 in ins and K - 1 in ins), "wal"


def min_transversal(chains, N):
    if not chains:
        return 0
    m = cp_model.CpModel()
    x = [m.NewBoolVar(f"x{i}") for i in range(N)]
    for t in chains:
        m.AddBoolOr([x[v] for v in t])
    m.Minimize(sum(x))
    s = cp_model.CpSolver()
    s.parameters.max_time_in_seconds = 60
    r = s.Solve(m)
    assert r == cp_model.OPTIMAL
    return int(s.ObjectiveValue())


def analyse(conf, K):
    N = 1 + max(max(e) for e in conf)
    m = (K - 1) // 2
    budget = 2 ** (m - 2)
    taus = []
    for c in range(2 * K):
        a = cut_labels(conf, K, N, c)
        check_tb(a, N, K)
        chains = [(i, j, k) for i, j, k in combinations(range(N), 3) if a[i, j] <= 2 and a[j, k] <= 2]
        pos = {j for i, j, k in chains if a[i, j] == 2}   # out 0, in 2 (middle j)
        neg = {j for i, j, k in chains if a[i, j] == 0}
        taus.append((min_transversal(chains, N), len(pos), len(neg), len(chains)))
    return N, budget, taus


if __name__ == "__main__":
    for f, K in (("samp_7_10.pkl", 7), ("confs_9_20.pkl", 9), ("confs_11_40.pkl", 11)):
        confs = pickle.load(open(f, "rb"))
        worst = 0
        for idx, conf in enumerate(confs):
            N, budget, taus = analyse(conf, K)
            best = min(t[0] for t in taus)
            worst = max(worst, best)
            if idx < 3 or best > budget:
                print(f"{f}[{idx}] N={N} budget={budget} min_c tau={best} "
                      f"per-cut tau={[t[0] for t in taus]} |T+|,|T-|={[(t[1], t[2]) for t in taus][:6]}...",
                      flush=True)
        print(f"{f}: {len(confs)} configs, worst min-tau {worst}, budget {2 ** ((K - 1) // 2 - 2)}", flush=True)
