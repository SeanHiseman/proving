import sys, itertools, time
try:
    from pysat.card import CardEnc, EncType
except ImportError:   # pycard DLL blocked by Application Control: use the pure-Python stand-in in s3/mycard.py
    import sys as _s, os as _o; _s.path.insert(0,_o.path.join(_o.path.dirname(_o.path.abspath(__file__)),'s3')); from mycard import CardEnc, EncType
from pysat.solvers import Solver
from satmodel import encode
K=int(sys.argv[1]); N=int(sys.argv[2]); T=int(sys.argv[3])  # require |Str_c|>=T for all c
K2=2*K
cl,pool=encode(K,N)
def lit(p,q,d):
    if p<q: return pool.id(('x',p,q,d%K2))
    return pool.id(('x',q,p,(d+K)%K2))
R={}
for p in range(N):
    for d in range(K2):
        r=pool.id(('r',p,d)); R[p,d]=r
        ls=[lit(p,q,d) for q in range(N) if q!=p]
        cl.append([-r]+ls)
        for l in ls: cl.append([r,-l])
S={}
for p in range(N):
    for c in range(K):
        s=pool.id(('s',p,c)); S[p,c]=s
        a1,b1=R[p,(c-1)%K2],R[p,(c+1+K)%K2]
        a2,b2=R[p,(c-1+K)%K2],R[p,(c+1)%K2]
        t1=pool.id(('t1',p,c)); t2=pool.id(('t2',p,c))
        cl += [[-t1,a1],[-t1,b1],[t1,-a1,-b1],[-t2,a2],[-t2,b2],[t2,-a2,-b2],[-s,t1,t2],[s,-t1],[s,-t2]]
for c in range(K):
    enc=CardEnc.atleast([S[p,c] for p in range(N)],bound=T,vpool=pool,encoding=EncType.seqcounter)
    cl+=enc.clauses
t=time.time()
with Solver(name='cadical195',bootstrap_with=cl) as s:
    r=s.solve(); print(K,N,T,'SAT' if r else 'UNSAT',round(time.time()-t,2),flush=True)
    if r:
        m=set(l for l in s.get_model() if l>0)
        for p,q in itertools.combinations(range(N),2):
            for d in range(K2):
                if lit(p,q,d) in m: print(p,q,d)
