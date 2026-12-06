# require >= need DS at each class in a given set A (linear model); SAT/UNSAT
import sys, itertools, time
from pysat.solvers import Solver
try:
    from pysat.card import CardEnc, EncType
except ImportError:   # pycard DLL blocked by Application Control: use the pure-Python stand-in in s3/mycard.py
    import sys as _s, os as _o; _s.path.insert(0,_o.path.join(_o.path.dirname(_o.path.abspath(__file__)),'s3')); from mycard import CardEnc, EncType
from lmodel import encode
K=int(sys.argv[1]); N=int(sys.argv[2]); need=int(sys.argv[3]); A=[int(x) for x in sys.argv[4].split(',')]; K2=2*K
cl,pool,TT=encode(K,N)
cl.append([TT(0,N-1,a) for a in range((K-1)//2+1)])
R={}
for p in range(N):
    for d in range(K2):
        ls=[TT(p,q,d) for q in range(p+1,N)] if d<K else [TT(q,p,d-K) for q in range(p)]
        r=pool.id(('r',p,d)); R[p,d]=r
        cl.append([-r]+ls)
        for l in ls: cl.append([r,-l])
for c in A:
    zs=[]
    for p in range(N):
        for dirs in (((c-2)%K2,(c+K)%K2,(c+2)%K2),((c-2+K)%K2,c%K2,(c+2+K)%K2)):
            z=pool.id(('ds',c,p,dirs)); zs.append(z)
            for d in dirs: cl.append([-z,R[p,d]])
    cl+=CardEnc.atleast(zs,bound=need,vpool=pool,encoding=EncType.seqcounter).clauses
t0=time.time()
with Solver(name='cadical195',bootstrap_with=cl) as s:
    r=s.solve(); print(K,N,'>=',need,'DS at classes',A,':','SAT' if r else 'UNSAT',round(time.time()-t0,1),flush=True)
