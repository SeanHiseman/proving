"""Bucket-split margins for the Half Lemma (ROUND10 (P3)), on the configurations in hl_data.json.

For each class c take J = {c-1, c} and split the points by their sign on the bucket {c-1, c}
(half_bucket.split; points with no ray there go to T+). Inside a part, the only J-bad triples
are 3-flips (apex with rays in classes c-2 and c+1 at angle K-3). Let tau(T) be the least
number of points meeting every 3-flip of T. Then T minus such a cover compresses, so

    margin(c) = max over sides of (|T_side| - tau(T_side)) - ceil(N/2) >= 0

proves the Half Lemma at J. Prints, per configuration and class, |T+|, |T-|, tau+, tau-,
the margin, and whether hl_data found any compressible half at that J.

python hl_bucket.py [hl_data.json] [hl_bucket.json]
"""
import json
import sys

from half_blowup import full_dirs, mis3
from half_bucket import bad_inside, is_flip, split


def tau(T, D, k, c):
    js = tuple(sorted(((c - 1) % k, c % k)))
    flips = bad_inside(T, D, k, js)
    assert all(is_flip(t, D, k, c) for t in flips)
    if not flips:
        return 0, 0
    idx = {p: i for i, p in enumerate(T)}
    v, st, _ = mis3(len(T), [tuple(idx[p] for p in t) for t in flips], seconds=120)
    assert st in ("OPTIMAL", "TRIVIAL"), st
    return len(T) - v, len(flips)


if __name__ == "__main__":
    src = sys.argv[1] if len(sys.argv) > 1 else "hl_data.json"
    out = sys.argv[2] if len(sys.argv) > 2 else "hl_bucket.json"
    rows = []
    for item in json.load(open(src)):
        k, n = item["K"], item["N"]
        conf = {(i, j): d for i, j, d in item["edges"]}
        _, D = full_dirs(conf, k)
        need = (n + 1) // 2
        per = []
        for c in range(k):
            plus, minus = split(n, D, k, c)
            tp, fp = tau(plus, D, k, c)
            tm, fm = tau(minus, D, k, c)
            margin = max(len(plus) - tp, len(minus) - tm) - need
            js = tuple(sorted(((c - 1) % k, c % k)))
            works = item["J"][f"{js[0]},{js[1]}"]["works"]
            per.append(dict(c=c, plus=len(plus), minus=len(minus), tau_plus=tp, tau_minus=tm,
                            flips_plus=fp, flips_minus=fm, margin=margin, works=works))
            assert not (margin >= 0 and works is False)
        good = [r["c"] for r in per if r["margin"] >= 0]
        print(f"{item['tag']}: K={k} N={n} bucket margin >= 0 at classes {good}; "
              f"adjacent J that work {[r['c'] for r in per if r['works']]}", flush=True)
        for r in per:
            print(f"   c={r['c']:2d} |T+|={r['plus']:3d} |T-|={r['minus']:3d} tau+={r['tau_plus']:2d} "
                  f"tau-={r['tau_minus']:2d} margin={r['margin']:3d} works={r['works']}")
        rows.append(dict(tag=item["tag"], K=k, N=n, classes=per))
    json.dump(rows, open(out, "w"), indent=1)
