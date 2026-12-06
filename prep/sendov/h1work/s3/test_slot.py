"""Test the capped slot bound against b_c. python test_slot.py [archive|five N]"""
import random
import sys
from itertools import product

from graded_blowup import budget, census
from slot_bound import bound, choices, structure


def check(conf, k, limit=400, rng=random.Random(1)):
    m = k // 2
    arcs, centers = structure(conf, k)
    e = (sum(a % 2 for a in arcs) - 1) // 2
    hist, b = census(conf, k), budget(k)
    opts = choices(arcs, centers)
    total = 1
    for o in opts:
        total *= len(o)
    picks = (list(product(*opts)) if total <= limit
             else [tuple(rng.choice(o) for o in opts) for _ in range(limit)])
    exact = bound(arcs, centers, list(picks[0]), m, cap=None)
    assert all(exact[c] == hist.get(c, 0) for c in range(m+1)), (exact, hist)
    best = None
    for H in picks:
        cap = bound(arcs, centers, list(H), m)
        excess = max(cap[c] - b[c] for c in b)
        if best is None or excess < best[0]:
            best = (excess, cap, H)
        if excess <= 0:
            break
    return e, best, hist, b, total


if __name__ == "__main__":
    if sys.argv[1] == "archive":
        from graded_skeletons import load
        rows = load()
    else:
        from graded_five import labelings
        rows = [(k, None, conf) for k, conf in labelings()]
        random.Random(2).shuffle(rows)
        rows = rows[:int(sys.argv[2])]
    fails = 0
    for k, n, conf in rows:
        e, (excess, cap, H), hist, b, total = check(conf, k)
        if excess > 0:
            fails += 1
            print("FAIL K", k, "e", e, "excess", excess, "choices", total,
                  "cap", [cap[c] for c in b], "census", [hist.get(c, 0) for c in b],
                  "b", [b[c] for c in b], flush=True)
    print("checked", len(rows), "capped-slot failures", fails)
