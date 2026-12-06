"""ROUND10: explicit Half Lemma check on the full blow-ups of the saved local-search optima."""
import pickle, sys, time
from itertools import combinations
from half_blowup import blowup, check_all, bad_triples, compressible, r_of
from half_search import feasible_half

for f, k in [(a, int(a.split("_")[3])) for a in sys.argv[1:]]:
    n, D = pickle.load(open(f, "rb"))
    conf = {(i, j): D[i, j] for i in range(n) for j in range(i + 1, n)}
    assert check_all(n, D, k) is None
    w = [1 << r_of([D[p, q] % k for q in range(n) if q != p], k) for p in range(n)]
    N, DX, _ = blowup(conf, k)
    assert check_all(N, DX, k) is None
    t0 = time.time(); target = (N + 1) // 2; hit = None; unk = 0
    for js in combinations(range(k), 2):
        ok, T = feasible_half(N, bad_triples(N, DX, k, js), target, seconds=60)
        if ok:
            assert compressible(T, DX, k, js); hit = js; break
        if ok is None: unk += 1
    print(f"{f}: K={k} centers={n} w={w} N=W={N}: compressible half {'found at J=' + str(hit) if hit else 'NOT found'}"
          f" (unknown {unk}, {time.time()-t0:.0f}s)", flush=True)
