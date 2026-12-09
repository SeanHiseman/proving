"""Half Lemma data set: which junction pairs J admit a compressible half, per configuration.

For each configuration X (all triangles checked) and every junction pair J = {j1 < j2}
(junction j sits between classes j and j+1), record the number of bad triples under J,
whether some subset of >= ceil(N/2) points compresses to D(K-2) (CP-SAT), the exact
maximum alpha_J when cheap (N <= 40), and one compressible half when it exists.

Sources (all every-class-used, near or at the extremal size):
  K=9   all 14 rotation orbits of realizable 20-word cliques (one trisat realization each)
  K=9   confs_9_20.pkl, K=11 confs_11_40.pkl (stored extremal configurations)
  K=11  full blow-up of half_skel_best_11_8.pkl (W=31, cover search)
  K=13  ROUND11 three-cluster witness (80 points); blow-ups of half_skel_best_13_9/10.pkl

python hl_data.py [out.json]      (default hl_data.json; resumable, one source at a time)
"""
from itertools import combinations
import json
import pickle
import sys
import time

from cliques import all_cliques, graph, rot
from half_blowup import blowup, bad_triples, check_all, compressible, full_dirs, mis3
from half_search import feasible_half
from section_census import extremal
from trisat import check


def both(conf, k):
    n, d = full_dirs(conf, k)
    return n, d


def sources():
    k = 9
    words, adj = graph(k)
    seen = set()
    idx = 0
    for c in all_cliques(adj, len(words), 20):
        if c.bit_count() != 20:
            continue
        chosen = [w for i, w in enumerate(words) if c >> i & 1]
        key = min(tuple(sorted(rot(w, s, 2*k) for w in chosen)) for s in range(2*k))
        if key in seen:
            continue
        seen.add(key)
        conf = check(k, chosen)
        if conf is not None:
            yield f"k9_clique_orbit{idx}", k, conf
            idx += 1
    for f, k in (("confs_9_20.pkl", 9), ("confs_11_40.pkl", 11)):
        for i, conf in enumerate(pickle.load(open(f, "rb"))):
            yield f"{f}#{i}", k, conf
    for f, k in (("half_skel_best_11_8.pkl", 11), ("half_skel_best_13_9.pkl", 13), ("half_skel_best_13_10.pkl", 13)):
        n, D = pickle.load(open(f, "rb"))
        conf = {(i, j): D[i, j] for i in range(n) for j in range(i+1, n)}
        N, DX, _ = blowup(conf, k)
        yield f"blowup:{f}", k, {(i, j): DX[i, j] for i in range(N) for j in range(i+1, N)}
    _, edges = extremal(13)
    yield "three_cluster_13", 13, edges


def analyse(tag, k, conf):
    n, D = both(conf, k)
    assert check_all(n, D, k) is None, tag
    target = (n + 1) // 2
    used = sorted({d % k for d in conf.values()})
    rows = {}
    t0 = time.time()
    for js in combinations(range(k), 2):
        bad = bad_triples(n, D, k, js)
        ok, T = feasible_half(n, bad, target, seconds=60)
        if ok:
            assert compressible(T, D, k, js)
        alpha = None
        if n <= 40:
            v, st, _ = mis3(n, bad, seconds=60)
            alpha = v if st in ("OPTIMAL", "TRIVIAL") else None
        rows[f"{js[0]},{js[1]}"] = dict(bad=len(bad), works=ok, alpha=alpha, half=T)
    works = [j for j, r in rows.items() if r["works"]]
    print(f"{tag}: K={k} N={n} classes used {len(used)}/{k}; J with a compressible half: "
          f"{len(works)}/{len(rows)}; unknown {sum(r['works'] is None for r in rows.values())}"
          f" ({time.time()-t0:.0f}s)", flush=True)
    return dict(tag=tag, K=k, N=n, edges=[[i, j, conf[i, j]] for (i, j) in sorted(conf)], J=rows)


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "hl_data.json"
    try:
        data = json.load(open(out))
    except FileNotFoundError:
        data = []
    done = {d["tag"] for d in data}
    for tag, k, conf in sources():
        if tag in done:
            continue
        data.append(analyse(tag, k, conf))
        json.dump(data, open(out, "w"))
