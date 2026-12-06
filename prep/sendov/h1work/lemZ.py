# Lemma Z test: search config where for EVERY c, some T of size t has all pairwise classes in W_c={c-2..c+2}
import sys, itertools, time
try:
    from pysat.card import CardEnc, EncType
except ImportError:   # pycard DLL blocked by Application Control: use the pure-Python stand-in in s3/mycard.py
    import sys as _s, os as _o; _s.path.insert(0,_o.path.join(_o.path.dirname(_o.path.abspath(__file__)),'s3')); from mycard import CardEnc, EncType
from pysat.solvers import Solver
from satmodel import encode
K=int(sys.argv[1]); N=int(sys.argv[2]); t=int(sys.argv[3]); w=int(sys.argv[4]) if len(sys.argv)>4 else 5
K2=2*K
cl,pool=encode(K,N)
def X(p,q,d): return pool.id(('x',p,q,d))
for c in range(K):
    W={(c+i)%K for i in range(-(w//2),w-w//2)}
    ys=[pool.id(('y',c,p)) for p in range(N)]
    for p,q in itertools.combinations(range(N),2):
        # if both chosen then class in W
        cl.append([-ys[p],-ys[q]]+[X(p,q,d) for d in range(K2) if d%K in W])
    cl+=CardEnc.atleast(ys,bound=t,vpool=pool,encoding=EncType.seqcounter).clauses
tm=time.time()
with Solver(name='cadical195',bootstrap_with=cl) as s:
    r=s.solve(); print(K,N,t,w,'SAT' if r else 'UNSAT',round(time.time()-tm,2),flush=True)
