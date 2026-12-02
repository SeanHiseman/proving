import sys, itertools, random
from pysat.solvers import Solver
from lmodel import encode
from tctest import tc_classes
K=int(sys.argv[1]); N=int(sys.argv[2]); trials=int(sys.argv[3]); random.seed(int(sys.argv[4]) if len(sys.argv)>4 else 0)
cl,pool,T=encode(K,N)
from collections import Counter
pat=Counter(); maxmixed=0; noncontig=0
for tr in range(trials):
    with Solver(name='cadical195',bootstrap_with=cl) as s:
        s.set_phases([v if random.random()<0.5 else -v for v in range(1,pool.top+1)])
        s.solve(); md=set(l for l in s.get_model() if l>0)
    t={(i,j):a for i,j in itertools.combinations(range(N),2) for a in range(K) if T(i,j,a) in md}
    u=tc_classes(K,t,N)
    if not u: continue
    mixed=[c for c in range(K) if len(u.get(c,set()))==2]
    maxmixed=max(maxmixed,len(mixed))
    # contiguity in natural cyclic order
    ms=set(mixed)
    runs=sum(1 for c in range(K) if c in ms and (c-1)%K not in ms)
    if len(ms) not in (0,K) and runs>1: noncontig+=1
    # contiguity in step-2 order
    ms2=set(mixed); runs2=sum(1 for c in range(K) if c in ms2 and (c-2)%K not in ms2)
    pat[(len(mixed),runs,runs2)]+=1
print(K,N,'max mixed',maxmixed,'(len,runs natural,runs step2) counts',dict(pat))
