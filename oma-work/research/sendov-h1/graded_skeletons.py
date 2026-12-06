"""Graded census of full blow-ups of many-center skeletons, lifted to larger odd K.

Ezio99's graded bound for all configurations is equivalent to
  sum_p P_p(x) <= 2 O_m + x E_{m-1}  (coefficientwise)
for every skeleton, since the full binary blow-up realizes sum_p P_p.
Exhaustive at K<=13 (ROUND11), so only lifts to K>=15 are informative.

python graded_skeletons.py H      lift every archived witness by <=H double ticks
python graded_skeletons.py check  explicit blow-ups versus the transfer census
"""
import json
import sys
from itertools import combinations
from pathlib import Path

from graded_blowup import budget, census
from graded_search import changes
from trisat import tri_ok


def load():
    rows = []
    for path in sorted(Path(".").glob("deletion_*.json*")):
        if path.suffix == ".jsonl":
            rows += [r for line in path.read_text().splitlines()
                     if "edges" in (r := json.loads(line))]
        else:
            data = json.loads(path.read_text())
            rows += data["witnesses"] if isinstance(data, dict) else data
    return [(r["K"], r["n"], dict(zip(combinations(range(r["n"]), 2), r["edges"])))
            for r in rows]


def valid(conf, n, k):
    rays = {}
    for (p, q), d in conf.items():
        rays[p, q], rays[q, p] = d, (d+k) % (2*k)
    for tri in combinations(range(n), 3):
        angles = []
        for p in tri:
            a, b = [rays[p, q] for q in tri if q != p]
            angles.append(min((a-b) % (2*k), (b-a) % (2*k)))
        if max(angles) > k-2 or sum(angles) != k:
            return False
    return True


def stretch(conf, k, inserts):
    """Insert 2*inserts[i] ticks after the i-th occupied class (and antipode)."""
    classes = sorted({d % k for d in conf.values()})
    shift, acc = {}, 0
    for i, c in enumerate(classes):
        shift[c] = acc
        acc += 2*inserts[i]
    k2 = k + acc
    return {e: d % k + shift[d % k] + (d//k)*k2 for e, d in conf.items()}, k2


def compositions(total, parts):
    if parts == 1:
        yield (total,)
        return
    for first in range(total+1):
        for rest in compositions(total-first, parts-1):
            yield (first,) + rest


def lifts(hmax):
    worst = {}
    seen = 0
    for k, n, conf in load():
        assert valid(conf, n, k)
        gaps = len({d % k for d in conf.values()})
        for h in range(hmax+1):
            for ins in compositions(h, gaps):
                c2, k2 = stretch(conf, k, ins)
                hist, bound = census(c2, k2), budget(k2)
                seen += 1
                excess = max(hist.get(c, 0) - b for c, b in bound.items())
                assert set(hist) <= set(bound), (k2, hist)
                if excess > 0:
                    print("VIOLATION", k2, ins, k, n, dict(hist), bound, flush=True)
                for c, b in bound.items():
                    r = hist.get(c, 0) / b
                    if r > worst.get((k2, c), (0,))[0]:
                        worst[k2, c] = (r, hist.get(c, 0), b, k, n, ins)
    print("lifted skeletons checked", seen)
    for k2, c in sorted(worst):
        r, got, b, k, n, ins = worst[k2, c]
        print("K", k2, "grade", c, "max %d / %d = %.3f" % (got, b, r), "from K", k, "n", n)


def blowup(conf, n, k):
    """Explicit full binary blow-up (ROUND5): alternate free classes per gap."""
    stars = [set() for _ in range(n)]
    for (p, q), d in conf.items():
        stars[p].add(d % k)
        stars[q].add(d % k)
    levels = []
    for star in stars:
        blocked = {(c+h) % k for c in star for h in (-1, 0, 1)}
        start = min(star)
        chosen = []
        for j in range(1, k):
            c = (start+j) % k
            if c not in blocked and (not chosen or chosen[-1] != (c-1) % k):
                chosen.append(c)
        levels.append(chosen)
    points = [(p, b) for p in range(n) for b in range(1 << len(levels[p]))]
    edges, rays = {}, [0]*len(points)
    for i, j in combinations(range(len(points)), 2):
        (p, a), (q, b) = points[i], points[j]
        d = conf[p, q] if p != q else levels[p][(a ^ b).bit_length()-1]
        edges[i, j] = d
        rays[i] |= 1 << d
        rays[j] |= 1 << ((d+k) % (2*k))
    for i, j, h in combinations(range(len(points)), 3):
        assert tri_ok(edges[i, j], edges[j, h], (edges[i, h]+k) % (2*k), k)
    hist = {}
    for w in rays:
        hist[changes(w, k)] = hist.get(changes(w, k), 0) + 1
    return len(points), hist


def check(limit=12):
    done = 0
    for k, n, conf in load():
        for ins in [(0,)*20, (1,)+(0,)*19, (0, 2)+(0,)*18]:
            gaps = len({d % k for d in conf.values()})
            c2, k2 = stretch(conf, k, ins[:gaps])
            size, hist = blowup(c2, n, k2)
            assert hist == dict(census(c2, k2)), (k2, hist, census(c2, k2))
            done += 1
            print("explicit", k2, n, size, sorted(hist.items()), flush=True)
        if done >= limit:
            break
    print("explicit blow-ups agree with transfer census:", done)


if __name__ == "__main__":
    if sys.argv[1] == "check":
        check()
    else:
        lifts(int(sys.argv[1]))
