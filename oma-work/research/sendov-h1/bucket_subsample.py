"""Bucket Half Lemma on random subsets of the stored extremal configurations in hl_data.json.

python bucket_subsample.py K per_size   (run from s3; seed 1)
"""
import json, random, sys
from itertools import combinations
sys.path.insert(0, '.')
from half_blowup import mis3
from half_bucket import split, bad_inside

def bhl(pts, D, k):
    n = len(pts); need = (n + 1) // 2
    sub = {(a, b): D[pts[a], pts[b]] for a in range(n) for b in range(n) if a != b}
    for c in range(k):
        js = ((c - 1) % k, c)
        for part in split(n, sub, k, c):
            if len(part) < need: continue
            idx = {p: i for i, p in enumerate(part)}
            bad = [tuple(idx[p] for p in t) for t in bad_inside(part, sub, k, js)]
            if not bad: return True
            v, st, _ = mis3(len(part), bad, lb=need, seconds=30)
            if st in ('OPTIMAL', 'FEASIBLE'): return True
            assert st == 'INFEASIBLE', st
    return False

K = int(sys.argv[1]); per = int(sys.argv[2])
rng = random.Random(1)
rows = [r for r in json.load(open('hl_data.json')) if r['K'] == K]
fails = 0; total = 0
for r in rows:
    D = {}
    for p, q, d in r['edges']:
        D[p, q] = d; D[q, p] = (d + K) % (2 * K)
    N = r['N']
    for s in range(N // 2 + 1, N + 1):
        for _ in range(per if s < N else 1):
            pts = sorted(rng.sample(range(N), s))
            total += 1
            if not bhl(pts, D, K):
                fails += 1
                print('FAIL', r['tag'], s, pts, flush=True)
print(f'K={K}: {total} subsets tested (sizes {N//2+1}..{N}), {fails} fail BHL', flush=True)
