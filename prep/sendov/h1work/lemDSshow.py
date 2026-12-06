# Lemma DS in the linear model: rays of point j: right labels t (j<k) -> direction t ; left labels t (i<j) -> direction t+K.
# Search counterexample: every class c has >= need double straddlers (rays {c-2,c+K,c+2} or {c-2+K,c,c+2+K}).
import sys, itertools, time
from pysat.solvers import Solver
try:
    from pysat.card import CardEnc, EncType
except ImportError:   # pycard DLL blocked by Application Control: use the pure-Python stand-in in s3/mycard.py
    import sys as _s, os as _o; _s.path.insert(0,_o.path.join(_o.path.dirname(_o.path.abspath(__file__)),'s3')); from mycard import CardEnc, EncType
from lmodel import encode
K=int(sys.argv[1]); N=int(sys.argv[2]); need=int(sys.argv[3]); K2=2*K
cl,pool,T=encode(K,N)
cl.append([T(0,N-1,a) for a in range((K-1)//2+1)])   # reversal symmetry breaking
R={}
for p in range(N):
    for d in range(K2):
        ls=[T(p,q,d) for q in range(p+1,N)] if d<K else []
        ls+=[T(q,p,d-K) for q in range(p)] if d>=K else []
        r=pool.id(('r',p,d)); R[p,d]=r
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
    r=s.solve(); print(K,N,"need",need,"SAT" if r else "UNSAT",flush=True)
    if r:
        md=set(l for l in s.get_model() if l>0)
        t={(i,j):a for i,j in itertools.combinations(range(N),2) for a in range(K) if T(i,j,a) in md}
        Rr={p:set() for p in range(N)}
        for (i,j),a in t.items(): Rr[i].add(a); Rr[j].add((a+K)%K2)
        for c in range(K):
            ds=[p for p in range(N) if {(c-2)%K2,(c+K)%K2,(c+2)%K2}<=Rr[p] or {(c-2+K)%K2,c%K2,(c+2+K)%K2}<=Rr[p]]
            print("  class",c,"DS points",ds)
        for p in range(N): print("  point",p,"rays",sorted(Rr[p]))
