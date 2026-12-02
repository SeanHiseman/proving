import sys, itertools, random
from pysat.solvers import Solver
from lmodel import encode
K=int(sys.argv[1]); N=int(sys.argv[2]); trials=int(sys.argv[3]); random.seed(int(sys.argv[4])); K2=2*K
cl,pool,T=encode(K,N)
from collections import Counter
st=Counter()
for tr in range(trials):
    with Solver(name='cadical195',bootstrap_with=cl) as s:
        s.set_phases([v if random.random()<0.5 else -v for v in range(1,pool.top+1)])
        s.solve(); md=set(l for l in s.get_model() if l>0)
    t={(i,j):a for i,j in itertools.combinations(range(N),2) for a in range(K) if T(i,j,a) in md}
    R={p:set() for p in range(N)}
    for (i,j),a in t.items(): R[i].add(a); R[j].add((a+K)%K2)
    ds=[sum(1 for p in range(N) if {(c-2)%K2,(c+K)%K2,(c+2)%K2}<=R[p] or {(c-2+K)%K2,c%K2,(c+2+K)%K2}<=R[p]) for c in range(K)]
    use=[sum(1 for v in t.values() if v==c) for c in range(K)]
    free=[c for c in range(K) if ds[c]==0]
    mn=min(use); mx=max(use)
    st['n']+=1
    st['#free=%d'%len(free)]+=1
    st['least-used free']+=any(ds[c]==0 for c in range(K) if use[c]==mn)
    st['most-used free']+=any(ds[c]==0 for c in range(K) if use[c]==mx)
    # straddle-count based
    strd=[sum(1 for p in range(N) if ((c-1)%K2 in R[p] and (c+1+K)%K2 in R[p]) or ((c-1+K)%K2 in R[p] and (c+1)%K2 in R[p])) for c in range(K)]
    st['min-straddler class free']+=any(ds[c]==0 for c in range(K) if strd[c]==min(strd))
print(K,N,dict(st))
