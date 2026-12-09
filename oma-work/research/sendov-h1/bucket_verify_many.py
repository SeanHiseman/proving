"""Independent check of a list of BHL witnesses (json list). Run from s3: python bucket_verify_many.py file.json"""
import json, sys
from itertools import combinations
sys.path.insert(0, '.')
from half_bucket import split, bad_inside, is_flip
from half_blowup import check_all
ws = json.load(open(sys.argv[1])); ok = 0; splits = set(); mixed_min = 99
for w in ws:
    K, N = w['K'], w['N']; D = {}
    for p, q, d in w['edges']:
        D[p, q] = d; D[q, p] = (d + K) % (2*K)
    assert check_all(N, D, K) is None
    need = (N+1)//2; best = 0
    for c in range(K):
        js = ((c-1) % K, c)
        parts = split(N, D, K, c)
        splits.add(tuple(sorted(len(p) for p in parts)))
        for part in parts:
            assert all(is_flip(t, D, K, c) for t in bad_inside(part, D, K, js))
            m = max((r for r in range(len(part), 0, -1) for U in combinations(part, r) if not bad_inside(U, D, K, js)), default=0)
            best = max(best, m)
        mx = max(r for r in range(N, 0, -1) for U in combinations(range(N), r) if not bad_inside(U, D, K, js))
        mixed_min = min(mixed_min, mx)
    assert best < need, best
    ok += best == need - 1
    classes = {D[p, q] % K for p in range(N) for q in range(N) if p != q}
    assert len(classes) == K
print(f'{len(ws)} witnesses: all valid, all fail BHL, all use every class; '
      f'{ok} miss by exactly one; bucket splits seen {sorted(splits)}; '
      f'smallest best mixed subset over all adjacent J: {mixed_min}')
