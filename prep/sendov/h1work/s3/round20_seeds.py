"""Round 20. Grow fixed witnesses and check all inverse-contraction seeds."""
from collections import Counter
from itertools import combinations
import json
from pathlib import Path

from bucket_enum import grow
from bucket_lift import lift
from half_blowup import check_all, full_dirs
from round20_profile import profile, witnesses


def ordered_witness(n,d,k):
    pts = sorted(range(n), key=lambda p: sum(d[q,p] < k for q in range(n) if q != p))
    edges = [(i,j,d[pts[i],pts[j]]) for i,j in combinations(range(n),2)]
    assert all(t < k for _,_,t in edges)
    return dict(K=k,N=n,edges=edges)


def try_seed(models, name, w):
    while True:
        ext = grow(models,w)
        if not isinstance(ext,dict):
            print(name,w['N'],'no failing extension' if ext is None else ext,flush=True)
            return
        w = ext
        path = Path(f'round20_growth_{name}_{w["N"]}.json')
        path.write_text(json.dumps(w))
        print(path,profile(w)['best'],flush=True)


if __name__ == '__main__':
    k = 11
    models = {}
    n = k
    d = {}
    for p in range(k):
        for h in range(1,1+k//2):
            q = (p+h) % k
            d[p,q], d[q,p] = 2*p, (2*p+k) % (2*k)
    cyclic = ordered_witness(n,d,k)
    print('circulant',profile(cyclic)['best'],flush=True)
    try_seed(models,'circulant',cyclic)
    try_seed(models,'direct',witnesses('bucket_cex_11_13.json')[0])

    counts = Counter()
    for name in ('bucket_cex_9_11_many.json','bucket_cex_9_11.json'):
        for i,w in enumerate(witnesses(name)):
            _,old = full_dirs({(x,y):t for x,y,t in w['edges']},9)
            for js in combinations(range(k),2):
                n,d = full_dirs(lift(11,old,9,js),k)
                assert check_all(n,d,k) is None
                missing = k-len({t % k for t in d.values()})
                assert missing == 2
                counts[missing] += 1
                if js == (0,1) and i == 0 and name.endswith('_many.json'):
                    try_seed(models,'raw_lift_control',ordered_witness(n,d,k))
            print('raw lifts checked',name,i+1,sum(counts.values()),flush=True)
    print('raw lifts by missing class count',counts,flush=True)
