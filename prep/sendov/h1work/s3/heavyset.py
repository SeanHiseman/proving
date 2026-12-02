# Linear model L(K): which sets of classes can simultaneously be "heavy" (>= need double straddlers)?
# Classes c in Z/K; rays of point p: right label t -> direction t, left label t -> direction t+K (in Z/2K).
# DS at c: rays {c-2, c+K, c+2} (type A: middle ray at c+K) or {c-2+K, c, c+2+K} (type B: middle ray at c).
import sys, itertools, time
sys.path.insert(0,'..')
from pysat.solvers import Solver
from pysat.card import CardEnc, EncType
from lmodel import encode
def build(K,N,heavy,need=2,typespec=None):
    K2=2*K; cl,pool,T=encode(K,N)
    R={}
    for p in range(N):
        for d in range(K2):
            ls=[T(p,q,d) for q in range(p+1,N)] if d<K else [T(q,p,d-K) for q in range(p)]
            r=pool.id(('r',p,d)); R[p,d]=r
            cl.append([-r]+ls)
            for l in ls: cl.append([r,-l])
    Z={}
    for c in range(K):
        for p in range(N):
            for typ,dirs in (('A',((c-2)%K2,(c+K)%K2,(c+2)%K2)),('B',((c-2+K)%K2,c%K2,(c+2+K)%K2))):
                z=pool.id(('ds',c,p,typ)); Z[c,p,typ]=z
                for d in dirs: cl.append([-z,R[p,d]])
                cl.append([z]+[-R[p,d] for d in dirs])
    for c in heavy:
        zs=[Z[c,p,t] for p in range(N) for t in 'AB']
        cl+=CardEnc.atleast(zs,bound=need,vpool=pool,encoding=EncType.seqcounter).clauses
    if typespec:
        for (c,t,lo) in typespec:
            zs=[Z[c,p,t] for p in range(N)]
            if lo>0: cl+=CardEnc.atleast(zs,bound=lo,vpool=pool,encoding=EncType.seqcounter).clauses
            else: cl+=[[-z] for z in zs]
    return cl,pool,T,Z
def solve(K,N,heavy,need=2,typespec=None):
    cl,pool,T,Z=build(K,N,heavy,need,typespec)
    with Solver(name='cadical195',bootstrap_with=cl) as s:
        if not s.solve(): return None
        m=set(l for l in s.get_model() if l>0)
        prof=[(sum(Z[c,p,'A'] in m for p in range(N)),sum(Z[c,p,'B'] in m for p in range(N))) for c in range(K)]
        t={(i,j):a for i,j in itertools.combinations(range(N),2) for a in range(K) if T(i,j,a) in m}
        return prof,t
if __name__=="__main__":
    K=int(sys.argv[1]); N=int(sys.argv[2]); heavy=[int(x) for x in sys.argv[3].split(',')]
    t0=time.time(); r=solve(K,N,heavy)
    print(K,N,heavy,'SAT' if r else 'UNSAT',round(time.time()-t0,1), r[0] if r else '',flush=True)
