# Lemma DS: exists class c with at most 1 double straddler (rays at c-2, c+K, c+2  or  c-2+K, c, c+2+K).
# Search counterexample: every class has >= 2 double straddlers.
import sys, itertools, time
from pysat.solvers import Solver
try:
    from pysat.card import CardEnc, EncType
except ImportError:   # pycard DLL blocked by Application Control: use the pure-Python stand-in in s3/mycard.py
    import sys as _s, os as _o; _s.path.insert(0,_o.path.join(_o.path.dirname(_o.path.abspath(__file__)),'s3')); from mycard import CardEnc, EncType
from satmodel import encode
K=int(sys.argv[1]); N=int(sys.argv[2]); need=int(sys.argv[3]) if len(sys.argv)>3 else 2; K2=2*K
cl,pool=encode(K,N)
def lit(p,q,d):
    d%=K2
    if p<q: return pool.id(('x',p,q,d))
    return pool.id(('x',q,p,(d+K)%K2))
R={}
for p in range(N):
    for d in range(K2):
        r=pool.id(('r',p,d)); R[p,d]=r
        ls=[lit(p,q,d) for q in range(N) if q!=p]
        cl.append([-r]+ls)
        for l in ls: cl.append([r,-l])
for c in range(K):
    zs=[]
    for p in range(N):
        for dirs in (((c-2)%K2,(c+K)%K2,(c+2)%K2),((c-2+K)%K2,c%K2,(c+2+K)%K2)):
            z=pool.id(('ds',c,p,dirs)); zs.append(z)
            for d in dirs: cl.append([-z,R[p,d]])
    cl+=CardEnc.atleast(zs,bound=need,vpool=pool,encoding=EncType.seqcounter).clauses
t0=time.time()
with Solver(name='cadical195',bootstrap_with=cl) as s:
    r=s.solve(); print(K,N,'every class has >=',need,'double straddlers:', 'SAT (lemma fails)' if r else 'UNSAT (lemma holds)',round(time.time()-t0,1),flush=True)
