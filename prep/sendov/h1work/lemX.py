# Lemma X: exists class c such that at most 2^(m-2) points have no ray in class c.
# Search counterexample: for every class c, at least 2^(m-2)+1 points have no class-c ray.
import sys, itertools, time
from pysat.solvers import Solver
try:
    from pysat.card import CardEnc, EncType
except ImportError:   # pycard DLL blocked by Application Control: use the pure-Python stand-in in s3/mycard.py
    import sys as _s, os as _o; _s.path.insert(0,_o.path.join(_o.path.dirname(_o.path.abspath(__file__)),'s3')); from mycard import CardEnc, EncType
from lmodel import encode
K=int(sys.argv[1]); N=int(sys.argv[2]); m=(K-1)//2; need=2**(m-2)+1
cl,pool,T=encode(K,N)
for c in range(K):
    frees=[]
    for p in range(N):
        f=pool.id(('free',p,c)); frees.append(f)
        for q in range(N):
            if q==p: continue
            cl.append([-f,-T(min(p,q),max(p,q),c)])
    cl+=CardEnc.atleast(frees,bound=need,vpool=pool,encoding=EncType.seqcounter).clauses
t0=time.time()
with Solver(name='cadical195',bootstrap_with=cl) as s:
    r=s.solve(); print(K,N,'counterexample' if r else 'holds',round(time.time()-t0,2),flush=True)
