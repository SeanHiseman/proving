# Search for D(K) configs (circular model) where EVERY block c={c,c+1} has a problematic block-straddle triple:
# p with rays to x,y at directions (c-1, c+2+K) or (c-1+K, c+2), and class(xy) in {c-1, c+2}.
import sys, itertools, time
from pysat.solvers import Solver
from satmodel import encode
K=int(sys.argv[1]); N=int(sys.argv[2]); K2=2*K
cl,pool=encode(K,N)
def lit(p,q,d):
    d%=K2
    if p<q: return pool.id(('x',p,q,d))
    return pool.id(('x',q,p,(d+K)%K2))
def cls(p,q,c):  # class(pq)==c  -> literal list (either orientation)
    return [lit(p,q,c%K2), lit(p,q,(c+K)%K2)]
for c in range(K):
    trig=[]
    for p in range(N):
        for x in range(N):
            for y in range(N):
                if len({p,x,y})<3: continue
                for (dx,dy) in [((c-1)%K2,(c+2+K)%K2),((c-1+K)%K2,(c+2)%K2)]:
                    z=pool.id(('z',c,p,x,y,dx))
                    # z -> delta(p,x)=dx, delta(p,y)=dy, class(xy) in {c-1,c+2}
                    cl.append([-z,lit(p,x,dx)]); cl.append([-z,lit(p,y,dy)])
                    cl.append([-z]+cls(x,y,(c-1)%K)+cls(x,y,(c+2)%K))
                    trig.append(z)
    cl.append(trig)
t0=time.time()
with Solver(name='cadical195',bootstrap_with=cl) as s:
    r=s.solve(); print(K,N,'B-strong counterexample' if r else 'B-strong holds',round(time.time()-t0,2),flush=True)
