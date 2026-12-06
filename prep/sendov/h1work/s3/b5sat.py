# Exhaustive SAT test of (b): is there a D(K) configuration with a bad 5-set ("pentagon along c") at EVERY class c?
# Bad 5-set at c: points p1..p5 with o(pi,pj) in [-2,2] for i<j (offset of d(pi,pj) from c), and no i<j<k with
# (o(pi,pj),o(pj,pk)) in {(-2,2),(2,-2)}.  UNSAT => some class is pentagon-free for every configuration of size N.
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
for c in range(K):
    x={(k,p):new('x',c,k,p) for k in range(5) for p in range(N)}
    for k in range(5): cl.append([x[k,p] for p in range(N)])
    for k,l in itertools.combinations(range(5),2):
        for p in range(N):
            for q in range(N):
                lits=[D(p,q,c+o) for o in range(-2,3) if p!=q and D(p,q,c+o) is not None]
                cl.append([-x[k,p],-x[l,q]]+lits)
    for k,l,mm in itertools.combinations(range(5),3):
        for p,q,r in itertools.permutations(range(N),3):
            for a,b in ((-2,2),(2,-2)):
                A=D(p,q,c+a); B=D(q,r,c+b)
                if A is None or B is None: continue
                cl.append([-x[k,p],-x[l,q],-x[mm,r],-A,-B])
t0=time.time()
with Solver(name='cadical195',bootstrap_with=cl) as S: r=S.solve()
print('K',K,'N',N,'(b) FAILS: every class has a pentagon' if r else '(b) holds (UNSAT)',round(time.time()-t0,1),'s clauses',len(cl),flush=True)
