# Exhaustive SAT test of DS0 at given K, N: is there a D(K) configuration in which EVERY class c has a
# double straddler (a point p and e in {c, c+K} with rays at e+K, e-2, e+2)?  UNSAT => DS0 holds at this N.
import sys, itertools, time
sys.path.insert(0,'..')
from pysat.solvers import Solver
from lmodel import encode
K=int(sys.argv[1]); N=int(sys.argv[2]); M=2*K; m=(K-1)//2
cl,pool,T=encode(K,N)
cl.append([T(0,N-1,a) for a in range(m+1)])
def D(p,q,d):
    d%=M
    if p<q: return T(p,q,d) if d<K else None
    return T(q,p,d-K) if d>=K else None
new=lambda *k: pool.id(k)
ray={}
for p in range(N):
    for d in range(M):
        v=new('ray',p,d); ray[p,d]=v
        lits=[D(p,q,d) for q in range(N) if q!=p and D(p,q,d) is not None]
        for l in lits: cl.append([v,-l])
        cl.append([-v]+lits)
for c in range(K):
    fans=[]
    for p in range(N):
        for e in (c,c+K):
            f=new('fan',p,e); fans.append(f)
            for d in (e+K,e-2,e+2): cl.append([-f,ray[p,d%M]])
    cl.append(fans)
t0=time.time()
with Solver(name='cadical195',bootstrap_with=cl) as S: r=S.solve()
print('K',K,'N',N,'DS0 FAILS (config with a fan at every class)' if r else 'DS0 holds (UNSAT)',round(time.time()-t0,1),'s',flush=True)
