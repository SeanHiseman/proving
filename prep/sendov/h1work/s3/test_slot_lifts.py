"""Capped slot bound on lifts of archived skeletons. python test_slot_lifts.py H"""
import sys
from graded_skeletons import load, stretch, compositions
from test_slot import check

hmax = int(sys.argv[1])
fails = seen = 0
worst = {}
for k, n, conf in load():
    gaps = len({d % k for d in conf.values()})
    for h in range(1, hmax+1):
        for ins in compositions(h, gaps):
            c2, k2 = stretch(conf, k, ins)
            e, (excess, cap, H), hist, b, total = check(c2, k2, limit=60)
            seen += 1
            worst[e] = max(worst.get(e, -10**9), excess)
            if excess > 0:
                fails += 1
                print("FAIL", k, n, ins, "K2", k2, "e", e, "excess", excess, flush=True)
print("lifted checked", seen, "failures", fails, "max excess by e", sorted(worst.items()))
