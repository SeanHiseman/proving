# Structural fiber lemma (*): exists class c such that, for window W_c of half-width j (2j+1 classes)
# and the m-j outer 2-buckets, NO fiber F_x contains an end-pair point (a point p in F_x with rays to
# points of F_x at directions c-j and c+j, or at c-j+K and c+j+K).  (*) at j => fibers compress to
# D(2j+1) => N <= L(2j+1) * 2^(m-j).  Search for a counterexample: every c has a violation.
import sys, itertools, time
sys.path.insert(0,'..')
from pysat.solvers import Solver
from lmodel import encode
K=int(sys.argv[1]); N=int(sys.argv[2]); jw=int(sys.argv[3])
K2=2*K; m=(K-1)//2
cl,pool,T=encode(K,N)
cl.append([T(0,N-1,a) for a in range(m+1)])
def D(p,q,d):   # literal: direction p->q equals d (in Z/2K)
    if p<q: return T(p,q,d) if d<K else None
    return T(q,p,d-K) if d>=K else None
R={}
for p in range(N):
    for d in range(K2):
        ls=[D(p,q,d) for q in range(N) if q!=p and D(p,q,d)]
        r=pool.id(('r',p,d)); R[p,d]=r
        cl.append([-r]+ls)
        for l in ls: cl.append([r,-l])
for c in range(K):
    buckets=[((c+jw+1+2*i)%K,(c+jw+2+2*i)%K) for i in range(m-jw)]
    viol=[]
    for x in itertools.product((0,1),repeat=m-jw):
        f={}
        for p in range(N):
            fp=pool.id(('f',c,x,p)); f[p]=fp
            for i,(a,b) in enumerate(buckets):
                opp=[R[p,(a+K)%K2],R[p,(b+K)%K2]] if x[i]==0 else [R[p,a],R[p,b]]
                for o in opp: cl.append([-fp,-o])
        for p in range(N):
            for s in (0,K):
                v=pool.id(('v',c,x,p,s)); viol.append(v)
                cl.append([-v,f[p]])
                for d in ((c-jw+s)%K2,(c+jw+s)%K2):
                    ys=[]
                    for q in range(N):
                        if q==p or D(p,q,d) is None: continue
                        y=pool.id(('y',c,x,p,q,d)); ys.append(y)
                        cl.append([-y,f[q]]); cl.append([-y,D(p,q,d)])
                    cl.append([-v]+ys)
    cl.append(viol)
t0=time.time()
with Solver(name='cadical195',bootstrap_with=cl) as S: r=S.solve()
print('K',K,'N',N,'j',jw,'SAT ((*) FAILS)' if r else 'UNSAT ((*) holds)',round(time.time()-t0,1),flush=True)
