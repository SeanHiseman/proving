import sys, itertools, random
from pysat.solvers import Solver
from lmodel import encode
from collections import Counter
K=int(sys.argv[1]); N=int(sys.argv[2]); trials=int(sys.argv[3]); random.seed(int(sys.argv[4])); K2=2*K
cl,pool,T=encode(K,N); tot=Counter()
for tr in range(trials):
    with Solver(name='cadical195',bootstrap_with=cl) as s:
        s.set_phases([v if random.random()<0.5 else -v for v in range(1,pool.top+1)])
        s.solve(); md=set(l for l in s.get_model() if l>0)
    t={(i,j):x for i,j in itertools.combinations(range(N),2) for x in range(K) if T(i,j,x) in md}
    R={p:set() for p in range(N)}
    for (i,j),x in t.items(): R[i].add(x); R[j].add((x+K)%K2)
    DS=[sum(1 for p in range(N) if {(c-2)%K2,(c+K)%K2,(c+2)%K2}<=R[p] or {(c-2+K)%K2,c%K2,(c+2+K)%K2}<=R[p]) for c in range(K)]
    tot[sum(DS)]+=1
print(K,N,'total DS incidences distribution',dict(sorted(tot.items())),' (2K =',2*K,')')
