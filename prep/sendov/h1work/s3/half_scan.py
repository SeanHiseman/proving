"""ROUND10 driver: Half Lemma on full blow-ups of stored skeletons.

python half_scan.py witnesses      # deletion witnesses (ROUND9 JSON files)
python half_scan.py pickles        # stored configurations used as skeletons
"""
import json
import pickle
import sys
import time
from itertools import combinations

from half_blowup import blowup, full_dirs, check_all, alpha_all, r_of


def decode_edges(n, edges):
    conf = {}
    it = iter(edges)
    for i in range(n):
        for j in range(i + 1, n):
            conf[i, j] = next(it)
    return conf


def skel_weights(conf, k):
    n, d = full_dirs(conf, k)
    return [1 << r_of([d[p, q] % k for q in range(n) if q != p], k) for p in range(n)]


def run(conf, k, tag, seconds=60.0):
    n, d = full_dirs(conf, k)
    bad = check_all(n, d, k)
    assert bad is None, ("skeleton invalid", tag, bad)
    w = skel_weights(conf, k)
    t0 = time.time()
    N, D, owner = blowup(conf, k)
    assert N == sum(w)
    bad = check_all(N, D, k)
    assert bad is None, ("blow-up invalid", tag, bad)
    res = alpha_all(N, D, k, seconds=seconds)
    vals = [(v[0], js) for js, v in res.items() if v[0] is not None]
    unk = [js for js, v in res.items() if v[1] not in ("OPTIMAL", "TRIVIAL")]
    best = max(v for v, _ in vals)
    arg = sorted(js for v, js in vals if v == best)
    ok = 2 * best >= N
    print(f"{tag}: K={k} centers={n} weights={w} N=W={N} max_J alpha={best} "
          f"ratio={best / N:.3f} {'OK' if ok else '*** HALF LEMMA FAILS ***'} "
          f"argmax J={arg[:6]}{'...' if len(arg) > 6 else ''} non-optimal={len(unk)} "
          f"({time.time() - t0:.1f}s)", flush=True)
    return N, best, res


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "witnesses"
    if mode == "witnesses":
        seen = set()
        for f in ("deletion_examples.json", "deletion_extended.json"):
            for e in json.load(open(f)):
                conf = decode_edges(e["n"], e["edges"])
                key = (e["K"], tuple(sorted(conf.items())))
                if key in seen:
                    continue
                seen.add(key)
                w = skel_weights(conf, e["K"])
                assert w == e["weights"], (w, e["weights"])
                run(conf, e["K"], f"{f}:{e.get('source', '')}:n{e['n']}W{e['W']}")
    elif mode == "pickles":
        for f, k in (("samp_7_8.pkl", 7), ("samp_7_10.pkl", 7), ("hard_7_7.pkl", 7),
                     ("hard_7_8.pkl", 7), ("hard_7_9.pkl", 7), ("samp_9_16.pkl", 9),
                     ("ds0_cex_9_10.pkl", 9), ("confs_9_20.pkl", 9)):
            confs = pickle.load(open(f, "rb"))
            worst = None
            for idx, c in enumerate(confs):
                w = skel_weights(c, k)
                if sum(w) == len(w):
                    continue  # blow-up equals the configuration; tested in earlier rounds
                N, best, _ = run(c, k, f"{f}#{idx}")
                if worst is None or best / N < worst[0]:
                    worst = (best / N, idx)
            print(f, "worst ratio among non-trivial blow-ups:", worst, flush=True)
