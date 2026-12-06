# Induction test: K -> K-2 by deleting classes {c,c+1} (interior c in 1..K-3).
# S' valid: no pair in S' labelled c or c+1, and no q<p<r in S' with {t_qp,t_pr}={c-1,c+2}.
# Report, for random L(K) configs, max over c of max |S'| versus ceil(N/2).
import sys, itertools, random, time
from pysat.solvers import Solver
try:
    from pysat.card import CardEnc, EncType
except ImportError:   # pycard DLL blocked by Application Control: use the pure-Python stand-in in s3/mycard.py
    import sys as _s, os as _o; _s.path.insert(0,_o.path.join(_o.path.dirname(_o.path.abspath(__file__)),'s3')); from mycard import CardEnc, EncType
from pysat.formula import IDPool
from lmodel import encode
def rand_cfg(K,N,seed):
    cl,pool,T=encode(K,N)
    rng=random.Random(seed)
    with Solver(name='glucose4',bootstrap_with=cl) as s:
        nv=pool.top
        s.set_phases([v if rng.random()<0.5 else -v for v in range(1,nv+1)])
        if not s.solve(): return None
        m=set(l for l in s.get_model() if l>0)
    return {(i,j):a for i,j in itertools.combinations(range(N),2) for a in range(K) if T(i,j,a) in m}
def maxsub(K,N,t,c,need):
    cl=[]
    x=lambda p:p+1
    for (i,j),a in t.items():
        if a in (c,c+1): cl.append([-x(i),-x(j)])
    for q,p,r in itertools.combinations(range(N),3):
        if {t[q,p],t[p,r]}=={c-1,c+2}: cl.append([-x(q),-x(p),-x(r)])
    pool=IDPool(start_from=N+1)
    cl+=CardEnc.atleast([x(p) for p in range(N)],bound=need,vpool=pool,encoding=EncType.seqcounter).clauses
    with Solver(name='cadical195',bootstrap_with=cl) as s:
        return s.solve()
K=int(sys.argv[1]); N=int(sys.argv[2]); trials=int(sys.argv[3])
need=(N+1)//2; bad=0
for sd in range(trials):
    t=rand_cfg(K,N,sd)
    if t is None: print('no config'); break
    good=[c for c in range(1,K-2) if maxsub(K,N,t,c,need)]
    if not good:
        bad+=1; print('seed',sd,'NO interior c gives |S\'|>=',need)
print(K,N,'trials',trials,'failures',bad)
