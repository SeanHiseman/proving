# Test Lemma S': exists c such that Str_c^+ or Str_c^- is empty.
# Search for counterexample: for all c, both types present.
import sys, itertools, time
from pysat.solvers import Solver
from satmodel import encode
K=int(sys.argv[1]); N=int(sys.argv[2])
K2=2*K
cl,pool=encode(K,N)
def lit(p,q,d):
    if p<q: return pool.id(('x',p,q,d%K2))
    return pool.id(('x',q,p,(d+K)%K2))
R={}
for p in range(N):
    for d in range(K2):
        r=pool.id(('r',p,d)); R[p,d]=r
        ls=[lit(p,q,d) for q in range(N) if q!=p]
        cl.append([-r]+ls)
        for l in ls: cl.append([r,-l])
for c in range(K):
    for typ in (0,1):
        ts=[]
        for p in range(N):
            if typ==0: a,b=R[p,(c-1)%K2],R[p,(c+1+K)%K2]
            else: a,b=R[p,(c-1+K)%K2],R[p,(c+1)%K2]
            t=pool.id(('t',p,c,typ)); ts.append(t)
            cl += [[-t,a],[-t,b]]
        cl.append(ts)
t=time.time()
with Solver(name='cadical195',bootstrap_with=cl) as s:
    r=s.solve(); print(K,N,'SAT' if r else 'UNSAT',round(time.time()-t,2),flush=True)
    if r:
        m=set(l for l in s.get_model() if l>0)
        for p,q in itertools.combinations(range(N),2):
            for d in range(K2):
                if lit(p,q,d) in m: print(p,q,d)
