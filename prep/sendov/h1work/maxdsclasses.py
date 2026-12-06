# max number of classes having >=1 double straddler (full linear model)
import sys, itertools, time
from pysat.solvers import Solver
try:
    from pysat.card import CardEnc, EncType
except ImportError:   # pycard DLL blocked by Application Control: use the pure-Python stand-in in s3/mycard.py
    import sys as _s, os as _o; _s.path.insert(0,_o.path.join(_o.path.dirname(_o.path.abspath(__file__)),'s3')); from mycard import CardEnc, EncType
from lmodel import encode
K=int(sys.argv[1]); N=int(sys.argv[2]); T=int(sys.argv[3]); K2=2*K
cl,pool,TT=encode(K,N)
R={}
for p in range(N):
    for d in range(K2):
        ls=[TT(p,q,d) for q in range(p+1,N)] if d<K else [TT(q,p,d-K) for q in range(p)]
        r=pool.id(('r',p,d)); R[p,d]=r
        cl.append([-r]+ls)
        for l in ls: cl.append([r,-l])
M=[]
for c in range(K):
    mc=pool.id(('m',c)); M.append(mc); zs=[]
    for p in range(N):
        for dirs in (((c-2)%K2,(c+K)%K2,(c+2)%K2),((c-2+K)%K2,c%K2,(c+2+K)%K2)):
            z=pool.id(('ds',c,p,dirs)); zs.append(z)
            for d in dirs: cl.append([-z,R[p,d]])
    cl.append([-mc]+zs)
cl+=CardEnc.atleast(M,bound=T,vpool=pool,encoding=EncType.seqcounter).clauses
t0=time.time()
with Solver(name='cadical195',bootstrap_with=cl) as s:
    r=s.solve()
    if r:
        md=set(l for l in s.get_model() if l>0)
        print(K,N,'>=',T,'DS-classes: SAT, DS-free classes:',[c for c in range(K) if M[c] not in md],round(time.time()-t0,1),flush=True)
    else: print(K,N,'>=',T,'DS-classes: UNSAT',round(time.time()-t0,1),flush=True)
