# Exhaustive test of Lemma B (odd K): exists block c={c,c+1} and 2-colouring chi with
#  (i) no pair of class in {c,c+1} inside a colour class, (ii) no block-straddle triple (p;x,y) monochromatic.
# Search for a counterexample: for every c and every chi, chi fails.
import sys, itertools, time
from pysat.solvers import Solver
from satmodel import encode
K=int(sys.argv[1]); N=int(sys.argv[2]); K2=2*K
cl,pool=encode(K,N)
def lit(p,q,d):
    d%=K2
    if p<q: return pool.id(('x',p,q,d))
    return pool.id(('x',q,p,(d+K)%K2))
# z[c,p,x,y] -> block-straddle (p;x,y) at block c (any class of xy; triple with class(xy) in block is auto-split but harmless to include)
Z={}
for c in range(K):
    for p in range(N):
        for x in range(N):
            for y in range(N):
                if len({p,x,y})<3: continue
                for (dx,dy) in [((c-1)%K2,(c+2+K)%K2),((c-1+K)%K2,(c+2)%K2)]:
                    z=pool.id(('z',c,p,x,y,dx)); Z.setdefault((c,p,x,y),[]).append(z)
                    cl.append([-z,lit(p,x,dx)]); cl.append([-z,lit(p,y,dy)])
nclauses=0
for c in range(K):
    blk=[c%K2,(c+1)%K2,(c+K)%K2,(c+1+K)%K2]
    for mask in range(1<<(N-1)):   # fix colour of point N-1 = 0 (global flip symmetry)
        col=[(mask>>i)&1 for i in range(N-1)]+[0]
        clause=[]
        for x,y in itertools.combinations(range(N),2):
            if col[x]==col[y]: clause+=[lit(x,y,d) for d in blk]
        for (cc,p,x,y),zs in Z.items():
            if cc==c and col[p]==col[x]==col[y]: clause+=zs
        cl.append(clause); nclauses+=1
t0=time.time()
with Solver(name='cadical195',bootstrap_with=cl) as s:
    r=s.solve(); print(K,N,'Lemma B COUNTEREXAMPLE' if r else 'Lemma B holds (exhaustive)',round(time.time()-t0,2),'colouring-clauses',nclauses,flush=True)
    if r:
        md=set(l for l in s.get_model() if l>0)
        for p,q in itertools.combinations(range(N),2):
            for d in range(K2):
                if pool.id(('x',p,q,d)) in md: print(p,q,d)
