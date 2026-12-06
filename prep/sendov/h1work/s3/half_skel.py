"""ROUND10: skeleton upper bound for the Half Lemma on full blow-ups, and a local search.

For a skeleton S (weights w(p) = 2^r(p)) and junction pair J:
  h_J(S) = max over J-compressible Z subset of S of  sum_{p in Z} min(w(p), 2^{r_{K-2}(p; Z/J)})
(single-center Z counts w(p)).  For the full blow-up X(S):  alpha_J(X) <= h_J(S)
(the centers met by a compressible T form a compressible Z, and T/J is a substitution
into Z/J, so each module obeys the D(K-2) capacity bound).
rho(S) = max_J h_J(S) / W(S);  rho < 1/2  =>  X(S) violates the Half Lemma.

python half_skel.py K steps seed source.pkl [max_centers]
"""
import pickle
import random
import sys
import time
from itertools import combinations

from half_blowup import full_dirs, check_all, phi_map, valid, r_of, blowup, alpha_all
from half_local import insert_point, delete, add


def weights_D(n, D, k):
    return [1 << r_of([D[p, q] % k for q in range(n) if q != p], k) for p in range(n)]


def h_all(n, D, k, w=None, stop_below=None):
    """Return (max_J h_J, argmax J). If stop_below is given, stop once h >= stop_below."""
    w = w or weights_D(n, D, k)
    k2 = k - 2
    best, bestJ = 0, None
    for js in combinations(range(k), 2):
        ph = phi_map(k, js)
        cd = {e: ph[v] for e, v in D.items()}
        badwith = [[set() for _ in range(n)] for _ in range(n)]
        for a, b, c in combinations(range(n), 3):
            if not valid(cd[a, b], cd[b, c], cd[c, a], 2 * k2, k2):
                badwith[a][b].add(c); badwith[a][c].add(b); badwith[b][c].add(a)
                badwith[b][a].add(c); badwith[c][a].add(b); badwith[c][b].add(a)

        def value(Z):
            if len(Z) == 1:
                return w[Z[0]]
            tot = 0
            for p in Z:
                r = r_of([cd[p, q] % k2 for q in Z if q != p], k2)
                tot += min(w[p], 1 << r)
            return tot

        hJ = 0
        stack = [((), tuple(range(n)))]
        while stack:
            Z, cand = stack.pop()
            if Z:
                v = value(list(Z))
                hJ = max(hJ, v)
            # prune: value of any extension <= current-part bound + remaining weights
            if Z:
                ub = sum(w[p] for p in Z) + sum(w[c] for c in cand)
                if ub <= max(hJ, best):
                    continue
            for i, v in enumerate(cand):
                newc = tuple(c for c in cand[i + 1:]
                             if not any(c in badwith[a][v] for a in Z))
                stack.append((Z + (v,), newc))
        if hJ > best:
            best, bestJ = hJ, js
        if stop_below is not None and best >= stop_below:
            break
    return best, bestJ


FULL_COVER = False  # set by --cover: blow-ups leaving a class unused are trivial (Lemma U)


def covers_all(n, D, k):
    """Does the canonical full blow-up use every line class?"""
    from half_blowup import levels_of
    used = {v % k for v in D.values()}
    for p in range(n):
        used |= set(levels_of([D[p, q] % k for q in range(n) if q != p], k))
    return len(used) == k


def rho(n, D, k):
    w = weights_D(n, D, k)
    W = sum(w)
    if FULL_COVER and not covers_all(n, D, k):
        return 1.0, None, W, None, w
    h, J = h_all(n, D, k, w)
    return h / W, h, W, J, w


if __name__ == "__main__":
    k, steps, seed, src = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
    maxc = int(sys.argv[5]) if len(sys.argv) > 5 else 10
    if "--cover" in sys.argv:
        FULL_COVER = True
    rng = random.Random(seed)
    confs = pickle.load(open(src, "rb")) if src != "random" else None
    t0 = time.time()
    while True:
        if confs is None:  # grow a random configuration by SAT insertions
            n, D = 2, {(0, 1): 0, (1, 0): k}
            while n < maxc:
                dirs = insert_point(n, D, k, rng)
                n, D = add(n, D, dirs, k)
        else:
            n, D = full_dirs(rng.choice(confs), k)
        while n > rng.randint(5, maxc):
            n, D = delete(n, D, rng.randrange(n))
        cur = rho(n, D, k)
        if cur[2] > n and cur[0] < 1.0:
            break
    best = cur
    print(f"start centers={n} rho={cur[0]:.3f} h={cur[1]} W={cur[2]} w={cur[4]}", flush=True)
    for it in range(steps):
        mv = rng.random()
        if mv < 0.25 and n < maxc:
            dirs = insert_point(n, D, k, rng)
            if dirs is None:
                continue
            n2, D2 = add(n, D, dirs, k)
        elif mv < 0.35 and n > 4:
            n2, D2 = delete(n, D, rng.randrange(n))
        else:
            n1, D1 = delete(n, D, rng.randrange(n))
            dirs = insert_point(n1, D1, k, rng)
            if dirs is None:
                continue
            n2, D2 = add(n1, D1, dirs, k)
        assert check_all(n2, D2, k) is None
        new = rho(n2, D2, k)
        if new[0] <= cur[0] + 1e-9 or rng.random() < 0.05:
            n, D, cur = n2, D2, new
            if cur[0] < best[0]:
                best = cur
                pickle.dump((n, D), open(f"half_skel_best_{k}_{seed}.pkl", "wb"))
                print(f"[{time.time() - t0:.0f}s] it {it} new best rho={cur[0]:.3f} h={cur[1]} W={cur[2]} "
                      f"centers={n} w={cur[4]} J={cur[3]}", flush=True)
                if cur[0] < 0.5:
                    print("*** rho < 1/2: blow-up violates the Half Lemma; verifying explicitly", flush=True)
                    N, DX, _ = blowup({(i, j): D[i, j] for i in range(n) for j in range(i + 1, n)}, k)
                    assert check_all(N, DX, k) is None
                    res = alpha_all(N, DX, k, seconds=120)
                    print("   explicit max_J alpha =", max((v[0] or 0) for v in res.values()), "of", N, flush=True)
                    break
        if it % 25 == 0:
            print(f"[{time.time() - t0:.0f}s] it {it} cur rho={cur[0]:.3f} (W={cur[2]}, centers={n}) best={best[0]:.3f}",
                  flush=True)
    print("final best rho", best[0], "h", best[1], "W", best[2], "w", best[4], flush=True)
