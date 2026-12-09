"""Scale the K=7 Bucket Half Lemma counterexample up: lift D(K-2) -> D(K) by
inverting a junction contraction, then blow up (half_blowup.blowup), and report
the bucket margins at every class.  Run from s3.

python bucket_lift.py [levels]   (levels = how many lift+blow-up steps, default 3)
"""
from itertools import combinations
import json
import sys

from half_blowup import blowup, check_all, mis3, phi_map
from half_bucket import split, bad_inside


def B(k):
    return 5 * 2 ** ((k - 1) // 2 - 2)


def lift(n, D, k2, js):
    """D(k2) configuration -> D(k2+2) configuration whose contraction at js is D."""
    k = k2 + 2
    ph = phi_map(k, js)
    pre = {}
    for x in range(2 * k):
        pre.setdefault(ph[x], x)  # first preimage; the merged position stays unused
    conf = {(p, q): pre[D[p, q]] for p, q in combinations(range(n), 2)}
    return conf


def margins(n, D, k):
    """Per class c: (|T+|, |T-|, alpha+, alpha-) with alpha = max subset with no J-bad triple."""
    out = []
    for c in range(k):
        js = ((c - 1) % k, c)
        row = []
        for part in split(n, D, k, c):
            idx = {p: i for i, p in enumerate(part)}
            bad = [tuple(idx[p] for p in t) for t in bad_inside(part, D, k, js)]
            a, st, _ = mis3(len(part), bad, seconds=120)
            assert st in ('OPTIMAL', 'TRIVIAL'), st
            row.append((len(part), a))
        out.append(row)
    return out


def report(tag, n, D, k):
    m = margins(n, D, k)
    best = max(max(a for _, a in row) for row in m)
    need = (n + 1) // 2
    print(f'{tag}: K={k} N={n} B={B(k)} best bucket alpha={best} need={need} '
          f'BHL {"holds" if best >= need else "FAILS"}  per class {m}', flush=True)
    return best >= need


def main(levels):
    w = json.load(open('bucket_cex_7_7.json'))
    k, n = w['K'], w['N']
    D = {}
    for p, q, d in w['edges']:
        D[p, q] = d
        D[q, p] = (d + k) % (2 * k)
    assert check_all(n, D, k) is None
    report('witness', n, D, k)
    frontier = [('w', n, D, k)]
    for _ in range(levels):
        nxt = []
        for tag, n0, D0, k0 in frontier:
            k1 = k0 + 2
            for js in combinations(range(k1), 2):
                conf = lift(n0, D0, k0, js)
                nl = n0
                Dl = {}
                for (p, q), d in conf.items():
                    Dl[p, q] = d
                    Dl[q, p] = (d + k1) % (2 * k1)
                assert check_all(nl, Dl, k1) is None, ('lift invalid', tag, js)
                N, DB, _ = blowup(conf, k1)
                assert check_all(N, DB, k1) is None, ('blowup invalid', tag, js)
                if N == n0:
                    continue  # nothing added; same as a smaller case
                t = f'{tag}>{js}'
                if not report(t, N, DB, k1):
                    nxt.append((t, N, DB, k1))
        # keep only failing configurations, deduplicated by size profile, to bound the work
        seen, frontier = set(), []
        for item in sorted(nxt, key=lambda x: -x[1]):
            key = item[1]
            if key not in seen:
                seen.add(key)
                frontier.append(item)
        print(f'-- next level frontier: {[(t, N) for t, N, _, _ in frontier]}', flush=True)
        if not frontier:
            break


if __name__ == '__main__':
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 3)
