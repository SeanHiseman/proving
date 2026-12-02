# Pair-labelled local model: delta(p,q) antisymmetric, only local angle constraints at each point (no triangle sums).
import sys, itertools, time
from pysat.solvers import Solver
from pysat.formula import IDPool
K=int(sys.argv[1]); N=int(sys.argv[2]); K2=2*K
pool=IDPool(); cl=[]
X=lambda p,q,d: pool.id(('x',p,q,d))
def lit(p,q,d):
    d%=K2
    return X(p,q,d) if p<q else X(q,p,(d+K)%K2)
for p,q in itertools.combinations(range(N),2):
    vs=[X(p,q,d) for d in range(K2)]; cl.append(vs)
    for a,b in itertools.combinations(vs,2): cl.append([-a,-b])
for p in range(N):
    others=[q for q in range(N) if q!=p]
    for x,y in itertools.combinations(others,2):
        for d in range(K2):
            for e in ((d+K-1)%K2,(d+K)%K2,(d+K+1)%K2):
                cl.append([-lit(p,x,d),-lit(p,y,e)])
cl.append([X(0,1,0)])
t0=time.time()
with Solver(name='cadical195',bootstrap_with=cl) as s:
    r=s.solve(); print(K,N,'local pair model:','SAT' if r else 'UNSAT',round(time.time()-t0,1),flush=True)
