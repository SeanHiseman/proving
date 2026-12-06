# Exhaustive SAT test of the PAIR-SPLIT LEMMA: every D(K) configuration has an adjacent direction pair {a,a+1}
# (a in 0..K-1) such that both P+ (no ray at a+K,a+1+K) and P- (no ray at a,a+1) compress after deleting
# directions {a,a+1,a+K,a+1+K}.  We search for a configuration where for EVERY a, P+ or P- fails.
# UNSAT => lemma holds for all configurations of this size.  (mode 'one': only require the larger half... not used)
import sys, itertools, time
sys.path.insert(0,'..')
from pysat.solvers import Solver
from lmodel import encode
K=int(sys.argv[1]); N=int(sys.argv[2]); M=2*K; m=(K-1)//2
cl,pool,T=encode(K,N)
cl.append([T(0,N-1,a) for a in range(m+1)])     # reflection symmetry breaking (as in halfsat.py)
def D(p,q,d):
    d%=M
    if p<q: return T(p,q,d) if d<K else None
    return T(q,p,d-K) if d>=K else None
new=lambda *k: pool.id(k)
def badpair(x,y,dele):
    ang=min((x-y)%M,(y-x)%M)
    lo=x if (y-x)%M==ang else y
    return ang-sum(1 for t in range(1,ang) if (lo+t)%M in dele) > K-4
fails=[]
for a in range(K):
    dele={a,(a+1)%M,(a+K)%M,(a+1+K)%M}
    fa=[]
    for s,(f1,f2) in (('+',((a+K)%M,(a+1+K)%M)),('-',(a,(a+1)%M))):
        inP={}
        for p in range(N):
            v=new('in',a,s,p); inP[p]=v
            lits=[D(p,q,f) for q in range(N) if q!=p for f in (f1,f2) if D(p,q,f) is not None]
            for l in lits: cl.append([-v,-l])
            cl.append([v]+lits)
        wit=[]
        for p in range(N):
            for q,r in itertools.combinations([x for x in range(N) if x!=p],2):
                w=new('w',a,s,p,q,r); wit.append(w)
                cl+= [[-w,inP[p]],[-w,inP[q]],[-w,inP[r]]]
                xs=[x for x in range(M) if D(p,q,x) is not None]; ys=[y for y in range(M) if D(p,r,y) is not None]
                for x in xs:
                    good=[D(p,r,y) for y in ys if badpair(x,y,dele)]
                    cl.append([-w,-D(p,q,x)]+good)
        f=new('fail',a,s); fa.append(f); cl.append([-f]+wit)
    fails.append(fa)
for fa in fails: cl.append(fa)        # for every a: P+ fails or P- fails
t0=time.time()
with Solver(name='cadical195',bootstrap_with=cl) as S:
    r=S.solve()
    if r:
        ms=set(l for l in S.get_model() if l>0)
        conf={(i,j):a for i,j in itertools.combinations(range(N),2) for a in range(K) if T(i,j,a) in ms}
        import pickle; pickle.dump([conf],open('pairsplit_cex_%d_%d.pkl'%(K,N),'wb'))
print('K',K,'N',N,'COUNTEREXAMPLE to pair-split (saved)' if r else 'PAIR-SPLIT HOLDS (UNSAT)',round(time.time()-t0,1),'s vars',pool.top,'clauses',len(cl),flush=True)
