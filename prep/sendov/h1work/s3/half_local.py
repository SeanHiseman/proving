"""ROUND10: local search for D(K) configurations with few Half Lemma junction pairs.

score(S) = number of junction pairs J for which some subset of size ceil(N/2) compresses.
The Half Lemma fails for S iff score(S) == 0.  Moves: delete a random point and insert a
new point found by CP-SAT with a random objective (all triangles enforced); occasionally
grow N by inserting without deleting.  Accept if the score does not increase (ties allowed).

python half_local.py K N_start N_max steps seed source.pkl
"""
import pickle
import random
import sys
import time
from itertools import combinations

from ortools.sat.python import cp_model

from half_blowup import valid, check_all, bad_triples, compressible
from half_search import feasible_half


def to_D(conf, k):
    n = 1 + max(max(e) for e in conf)
    D = {}
    for (i, j), v in conf.items():
        D[i, j] = v % (2 * k)
        D[j, i] = (v + k) % (2 * k)
    return n, D


def score(n, D, k, cap=None):
    target = (n + 1) // 2
    s, works = 0, []
    for js in combinations(range(k), 2):
        ok, T = feasible_half(n, bad_triples(n, D, k, js), target, seconds=20)
        if ok:
            assert compressible(T, D, k, js)
            s += 1
            works.append(js)
            if cap is not None and s > cap:
                return s, works
        elif ok is None:
            s += 1  # unknown counts as working (conservative)
    return s, works


def insert_point(n, D, k, rng, seconds=10.0):
    """Find directions from a new point to points 0..n-1 keeping every triangle valid."""
    mod = 2 * k
    m = cp_model.CpModel()
    x = [[m.NewBoolVar("") for _ in range(mod)] for _ in range(n)]
    for q in range(n):
        m.AddExactlyOne(x[q])
    allowed = {}
    for q, r in combinations(range(n), 2):
        for a in range(mod):
            for b in range(mod):
                # triangle new->q->r->new: directions a=d(new,q), D[q,r], d(r,new)=b+k
                if not valid(a, D[q, r], (b + k) % mod, mod, k):
                    m.AddBoolOr([x[q][a].Not(), x[r][b].Not()])
    m.Maximize(sum(rng.randint(0, 20) * x[q][a] for q in range(n) for a in range(mod)))
    s = cp_model.CpSolver()
    s.parameters.max_time_in_seconds = seconds
    s.parameters.num_workers = 2
    s.parameters.random_seed = rng.randint(0, 10 ** 6)
    st = s.Solve(m)
    if st not in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        return None
    return [next(a for a in range(mod) if s.Value(x[q][a])) for q in range(n)]


def delete(n, D, p):
    keep = [q for q in range(n) if q != p]
    idx = {q: i for i, q in enumerate(keep)}
    return n - 1, {(idx[a], idx[b]): v for (a, b), v in D.items() if a != p and b != p}


def add(n, D, dirs, k):
    D2 = dict(D)
    for q, a in enumerate(dirs):
        D2[n, q] = a
        D2[q, n] = (a + k) % (2 * k)
    return n + 1, D2


if __name__ == "__main__":
    k, n0, nmax, steps, seed, src = (int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]),
                                     int(sys.argv[4]), int(sys.argv[5]), sys.argv[6])
    rng = random.Random(seed)
    confs = pickle.load(open(src, "rb"))
    n, D = to_D(rng.choice(confs), k)
    while n > n0:
        n, D = delete(n, D, rng.randrange(n))
    assert check_all(n, D, k) is None
    cur, works = score(n, D, k)
    best = (cur, n)
    t0 = time.time()
    print(f"start N={n} score={cur} of {k * (k - 1) // 2}", flush=True)
    for it in range(steps):
        if n < nmax and rng.random() < 0.3:
            dirs = insert_point(n, D, k, rng)
            if dirs is None:
                continue
            n2, D2 = add(n, D, dirs, k)
        else:
            n1, D1 = delete(n, D, rng.randrange(n))
            dirs = insert_point(n1, D1, k, rng)
            if dirs is None:
                continue
            n2, D2 = add(n1, D1, dirs, k)
        assert check_all(n2, D2, k) is None
        sc, w2 = score(n2, D2, k, cap=cur + (1 if n2 > n else 0))
        if sc <= cur + (1 if n2 > n else 0):
            n, D, cur, works = n2, D2, sc, w2
            if sc == 0:
                print("*** HALF LEMMA COUNTEREXAMPLE", n, flush=True)
                pickle.dump(D, open(f"half_cex_{k}_{n}_{seed}.pkl", "wb"))
                break
        if (cur, -n) < (best[0], -best[1]):
            best = (cur, n)
            pickle.dump((n, D), open(f"half_local_best_{k}_{seed}.pkl", "wb"))
        if it % 20 == 0:
            print(f"[{time.time() - t0:.0f}s] it {it} N={n} score={cur} working J={works[:6]} best={best}",
                  flush=True)
    print("final", n, cur, "best", best, flush=True)
