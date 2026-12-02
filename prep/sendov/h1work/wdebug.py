import random, itertools, sys
from pysat.solvers import Solver
from satmodel import encode
from sample_check import decode
def kappa(K,classes):
    cs=sorted(set(classes))
    gaps=[(cs[(i+1)%len(cs)]-cs[i])%K or K for i in range(len(cs))]
    return sum(max(0,g//2-1) for g in gaps)
K=6;N=6
cl,pool=encode(K,N,sort0=False)
random.seed(1)
for t in range(50):
    with Solver(name='cadical195',bootstrap_with=cl) as s:
        s.set_phases([v if random.random()<0.5 else -v for v in range(1,pool.top+1)])
        s.solve(); D=decode(s.get_model(),pool,K,N)
    ks=[kappa(K,[D[p,q]%K for q in range(N) if q!=p]) for p in range(N)]
    f=sum(2**k for k in ks)
    if f>8:
        for p in range(N): print(p,[D[p,q] for q in range(N) if q!=p], 'classes',sorted(set(D[p,q]%K for q in range(N) if q!=p)),'kappa',ks[p])
        print('F',f); break
