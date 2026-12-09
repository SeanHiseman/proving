"""Round 20. Check bucket chains, cover sizes and section deficits on actual failures."""
from collections import Counter
from itertools import combinations
import json
from math import comb
from pathlib import Path
import sys

from half_blowup import check_all, full_dirs
from half_bucket import bad_inside, split
from section_census import census


def profile(w):
    k, n = w['K'], w['N']
    _, d = full_dirs({(x, y): t for x, y, t in w['edges']}, k)
    assert check_all(n, d, k) is None
    masks = [sum(1 << x for x in {d[p, q] for q in range(n) if q != p})
             for p in range(n)]
    templates, holes = census(masks, k, show=False)
    grades = Counter(t.count(None) for t in templates)
    deficits = Counter(len(levels) for _, levels, _ in holes)
    e = k // 2
    slack = {g: deficits[g] - (e - 1) * comb(e-2, g-2)
             for g in range(3, e+1, 2)}
    assert all(deficits[g] == 2*k*comb(e,g) - (k-g)*grades[g]
               for g in range(1, e+1, 2))
    data = []
    exterior_losses = []
    incidents = Counter()
    for c in range(k):
        for part in split(n, d, k, c):
            triples = set(bad_inside(part, d, k, ((c-1) % k, c)))
            precedes = {(p,q) for p in part for q in part if p != q
                        and (d[p,q]-(c-2)) % (2*k) in (0,3)}
            paths = {(p,q,r) for p,q in precedes for r in part if (q,r) in precedes}
            assert all((p,r) in precedes for p,q,r in paths)
            assert triples == {tuple(sorted(t)) for t in paths}
            for p in {q for _,q,_ in paths}:
                assert any(templates[p][i % k] is None for i in (c-1,c))
                incidents[p] += 1
            four = {(p,q,r,s) for p,q,r in paths for s in part if (r,s) in precedes}
            assert not any((s,t) in precedes for *_,s in four for t in part)
            # A chain of length 3 costs one deletion; a chain of length 4 costs two.
            packs = [(sum(1 << v for v in chain), cost)
                     for chains,cost in ((paths,1),(four,2)) for chain in chains]
            # To share any exterior completion, even the original signed rays
            # must agree wherever two chain members have marks outside the window.
            outside = set(range(k)) - {(c+i) % k for i in (-2,-1,0,1)}
            conflicts = {((1 << p) | (1 << q), i) for p,q in combinations(part,2)
                         for i in outside if (masks[p] >> i & masks[q] >> (i+k) & 1)
                         or (masks[q] >> i & masks[p] >> (i+k) & 1)}
            def packing(exterior):
                dp = {0:0}
                for mask,cost in packs:
                    if exterior and any(mask & pair == pair for pair,_ in conflicts):
                        continue
                    for used,z in list(dp.items()):
                        if not used & mask:
                            dp[mask|used] = max(dp.get(mask|used,0), z+cost)
                return max(dp.values())
            tau = next(r for r in range(len(part)+1)
                       if any(all(set(cover).intersection(t) for t in triples)
                              for cover in combinations(part,r)))
            assert packing(False) == tau
            compatible = packing(True)
            if compatible < tau:
                exterior_losses.append((c,part,tau,compatible,sorted(paths),sorted(conflicts)))
            data.append((c,len(part),tau,len(triples),len(four)))
    for p,t in enumerate(templates):
        grade = t.count(None)
        assert incidents[p] <= 2 * min(grade,k-2*grade)
    need = (n+1)//2
    best = max(z-t for _,z,t,_,_ in data)
    assert best < need
    return dict(grades=dict(grades),slack=slack,best=best,need=need,
                max_tau=max(t for _,_,t,_,_ in data),
                big_taus=sorted({t for _,z,t,_,_ in data if z >= need}),
                class_misses=[need-max(z-t for i,z,t,_,_ in data if i == c)
                              for c in range(k)],
                four_parts=sum(f>0 for _,_,_,_,f in data),
                total_inc=sum(incidents.values()),parts=data,exterior_losses=exterior_losses)


def witnesses(name):
    w = json.loads(Path(name).read_text())
    return w if isinstance(w,list) else [w]


if __name__ == '__main__':
    for name in sys.argv[1:]:
        for i,w in enumerate(witnesses(name)):
            print(json.dumps(dict(source=name,index=i,**profile(w))),flush=True)
