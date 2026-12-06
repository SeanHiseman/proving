# CEGAR search for an L(K) config where NO interior c in 1..K-3 admits S' (|S'|>=ceil(N/2)) avoiding
# labels {c,c+1} and wide straddles {t_qp,t_pr}={c-1,c+2}.  UNSAT => halving lemma holds for (K,N).
import sys, itertools, time
from pysat.solvers import Solver
try:
    from pysat.card import CardEnc, EncType
except ImportError:   # pycard DLL blocked by Application Control: use the pure-Python stand-in in s3/mycard.py
    import sys as _s, os as _o; _s.path.insert(0,_o.path.join(_o.path.dirname(_o.path.abspath(__file__)),'s3')); from mycard import CardEnc, EncType
from pysat.formula import IDPool
from lmodel import encode
K=int(sys.argv[1]); N=int(sys.argv[2]); need=int(sys.argv[3]) if len(sys.argv)>3 else (N+1)//2
cl,pool,T=encode(K,N)
cl.append([T(0,N-1,a) for a in range((K-1)//2+1)])
W={}
for c in range(1,K-2):
    for q,p,r in itertools.combinations(range(N),3):
        w=pool.id(('w',c,q,p,r)); W[c,q,p,r]=w
        u1=pool.id(('u1',c,q,p,r)); u2=pool.id(('u2',c,q,p,r))
        cl+= [[-w,u1,u2],[-u1,T(q,p,c-1)],[-u1,T(p,r,c+2)],[-u2,T(q,p,c+2)],[-u2,T(p,r,c-1)]]
def find_sub(t,c):
    cc=[]; x=lambda p:p+1
    for (i,j),a in t.items():
        if a in (c,c+1): cc.append([-x(i),-x(j)])
    for q,p,r in itertools.combinations(range(N),3):
        if {t[q,p],t[p,r]}=={c-1,c+2}: cc.append([-x(q),-x(p),-x(r)])
    vp=IDPool(start_from=N+1)
    cc+=CardEnc.equals([x(p) for p in range(N)],bound=need,vpool=vp,encoding=EncType.seqcounter).clauses
    with Solver(name='cadical195',bootstrap_with=cc) as s:
        if not s.solve(): return None
        m=s.get_model(); return [p for p in range(N) if m[p]>0]
t0=time.time(); it=0
s=Solver(name='cadical195',bootstrap_with=cl)
while True:
    it+=1
    if not s.solve():
        print(K,N,'need',need,'UNSAT: halving lemma holds; iterations',it,round(time.time()-t0,1),flush=True); break
    m=set(l for l in s.get_model() if l>0)
    t={(i,j):a for i,j in itertools.combinations(range(N),2) for a in range(K) if T(i,j,a) in m}
    found=False
    for c in range(1,K-2):
        S=find_sub(t,c)
        if S is None: continue
        found=True
        lits=[T(i,j,a) for i,j in itertools.combinations(S,2) for a in (c,c+1)]
        lits+=[W[c,q,p,r] for q,p,r in itertools.combinations(S,3)]
        s.add_clause(lits)
    if not found:
        print(K,N,'need',need,'COUNTEREXAMPLE after',it,'iterations'); 
        for i in range(N): print(' '.join('.' if j<=i else str(t[i,j]) for j in range(N)))
        break
    if it%200==0: print('  it',it,round(time.time()-t0,1),flush=True)
