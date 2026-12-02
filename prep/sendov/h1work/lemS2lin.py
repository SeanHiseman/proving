# Lemma S' in the linear model (circular classes): search config with, for every class c, both straddle types present.
import sys, itertools, time
from pysat.solvers import Solver
from lmodel import encode
K=int(sys.argv[1]); N=int(sys.argv[2]); K2=2*K
cl,pool,T=encode(K,N)
def lab(i,j,a): return T(min(i,j),max(i,j),a)
# ray directions: for i<j, i has ray dir t, j has ray dir t+K
R={}
for p in range(N):
    for d in range(K2):
        ls=[]
        for q in range(N):
            if q==p: continue
            if p<q: 
                if d<K: ls.append(lab(p,q,d))
            else:
                if d>=K: ls.append(lab(q,p,d-K))
        r=pool.id(('r',p,d)); R[p,d]=r
        cl.append([-r]+ls)
        for l in ls: cl.append([r,-l])
for c in range(K):
    for typ in (0,1):
        ts=[]
        for p in range(N):
            a,b=((c-1)%K2,(c+1+K)%K2) if typ==0 else ((c-1+K)%K2,(c+1)%K2)
            t=pool.id(('s',p,c,typ)); ts.append(t); cl+=[[-t,R[p,a]],[-t,R[p,b]]]
        cl.append(ts)
t0=time.time()
with Solver(name='cadical195',bootstrap_with=cl) as s:
    r=s.solve(); print(K,N,'SAT' if r else 'UNSAT',round(time.time()-t0,2),flush=True)
