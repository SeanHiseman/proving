# require >=1 DS at every class except a given free set
import sys, itertools, time
from pysat.solvers import Solver
from lmodel import encode
K=int(sys.argv[1]); N=int(sys.argv[2]); free=set(int(x) for x in sys.argv[3].split(',')) if sys.argv[3] else set(); K2=2*K
cl,pool,TT=encode(K,N)
R={}
for p in range(N):
    for d in range(K2):
        ls=[TT(p,q,d) for q in range(p+1,N)] if d<K else [TT(q,p,d-K) for q in range(p)]
        r=pool.id(('r',p,d)); R[p,d]=r
        cl.append([-r]+ls)
        for l in ls: cl.append([r,-l])
for c in range(K):
    if c in free: continue
    zs=[]
    for p in range(N):
        for dirs in (((c-2)%K2,(c+K)%K2,(c+2)%K2),((c-2+K)%K2,c%K2,(c+2+K)%K2)):
            z=pool.id(('ds',c,p,dirs)); zs.append(z)
            for d in dirs: cl.append([-z,R[p,d]])
    cl.append(zs)
t0=time.time()
with Solver(name='cadical195',bootstrap_with=cl) as s:
    r=s.solve(); print(K,N,'DS at all classes except',sorted(free),':','SAT' if r else 'UNSAT',round(time.time()-t0,1),flush=True)
