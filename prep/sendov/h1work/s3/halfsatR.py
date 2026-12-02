# Adversarial search for a counterexample to the Half Lemma: a D(K) configuration (linear model) such that
# for EVERY junction pair {J1,J2} (contract -> D(K-2)) EVERY subset of size s=ceil(N/2) contains a bad triple.
# bad(p;q,r | J): rays d=dir(p->q), e=dir(p->r), angle a, jin = #contracted junctions inside the shorter arc,
# bad iff a - jin > K-4.
import sys, itertools, time
sys.path.insert(0,'..')
from pysat.solvers import Solver
from lmodel import encode
from half import arc_junctions
K=int(sys.argv[1]); N=int(sys.argv[2]); M=2*K; m=(K-1)//2; s=(N+1)//2
cl,pool,T=encode(K,N)
cl.append([T(0,N-1,a) for a in range(m+1)])
def D(p,q,d):
    if p<q: return T(p,q,d) if d<K else None
    return T(q,p,d-K) if d>=K else None
def dirs(p,q): return [d for d in range(M) if D(p,q,d) is not None]
MODE=sys.argv[3] if len(sys.argv)>3 else "all"
Jpairs=[J for J in itertools.combinations(range(K),2) if MODE=="all" or (MODE=="adj")==(((J[1]-J[0])%K) in (1,K-1))]
badtab={}
for J in Jpairs:
    Js={J[0],J[1],J[0]+K,J[1]+K}
    for d in range(M):
        for e in range(M):
            a=min((d-e)%M,(e-d)%M)
            if a>K-2: continue
            badtab[J,d,e]= a-len(arc_junctions(d,e,K)&Js) > K-4
B={}
def Bvar(J,p,q,r):
    key=(J,p,min(q,r),max(q,r))
    if key in B: return B[key]
    b=pool.id(('B',)+key); B[key]=b
    for d in dirs(p,q):
        for e in dirs(p,r):
            if (J,d,e) in badtab and not badtab[J,d,e]:
                cl.append([-b,-D(p,q,d),-D(p,r,e)])
    return b
for J in Jpairs:
    for U in itertools.combinations(range(N),s):
        lits=[]
        for p in U:
            for q,r in itertools.combinations([u for u in U if u!=p],2): lits.append(Bvar(J,p,q,r))
        cl.append(lits)
print('vars',pool.top,'clauses',len(cl),flush=True)
t0=time.time()
with Solver(name='cadical195',bootstrap_with=cl) as S: r=S.solve()
print('K',K,'N',N,'s',s,'SAT (HALF LEMMA FAILS)' if r else 'UNSAT (Half Lemma holds)',round(time.time()-t0,1),flush=True)
