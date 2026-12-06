# Pair model + straddle-triangle consistency; search config with every class having >= need double straddlers.
import sys, itertools, time
from pysat.solvers import Solver
from pysat.formula import IDPool
try:
    from pysat.card import CardEnc, EncType
except ImportError:   # pycard DLL blocked by Application Control: use the pure-Python stand-in in s3/mycard.py
    import sys as _s, os as _o; _s.path.insert(0,_o.path.join(_o.path.dirname(_o.path.abspath(__file__)),'s3')); from mycard import CardEnc, EncType
NOTRI=("notri" in sys.argv)
K=int(sys.argv[1]); N=int(sys.argv[2]); need=int(sys.argv[3]); full=(len(sys.argv)>4 and sys.argv[4]=='full'); K2=2*K
pool=IDPool(); cl=[]
X=lambda p,q,d: pool.id(('x',p,q,d))
def lit(p,q,d):
    d%=K2
    return X(p,q,d) if p<q else X(q,p,(d+K)%K2)
def cyc(a,b): d=(a-b)%K2; return min(d,K2-d)
for p,q in itertools.combinations(range(N),2):
    vs=[X(p,q,d) for d in range(K2)]; cl.append(vs)
    for a,b in itertools.combinations(vs,2): cl.append([-a,-b])
for p in range(N):
    others=[q for q in range(N) if q!=p]
    for x,y in itertools.combinations(others,2):
        for d in range(K2):
            for e in ((d+K-1)%K2,(d+K)%K2,(d+K+1)%K2): cl.append([-lit(p,x,d),-lit(p,y,e)])
bad=[]
for a in range(K2):
    for b in range(K2):
        for c in range(K2):
            ax=cyc(a,c); ay=cyc((a+K)%K2,b); az=cyc((c+K)%K2,(b+K)%K2)
            if max(ax,ay,az)>K-2: continue
            if ax+ay+az!=K and (full or K-2 in (ax,ay,az)) and not NOTRI: bad.append((a,b,c))
for x,y,z in itertools.combinations(range(N),3):
    for a,b,c in bad: cl.append([-lit(x,y,a),-lit(y,z,b),-lit(x,z,c)])
R={}
for p in range(N):
    for d in range(K2):
        ls=[lit(p,q,d) for q in range(N) if q!=p]; r=pool.id(('r',p,d)); R[p,d]=r
        cl.append([-r]+ls)
        for l in ls: cl.append([r,-l])
for c in range(K):
    zs=[]
    for p in range(N):
        for dirs in (((c-2)%K2,(c+K)%K2,(c+2)%K2),((c-2+K)%K2,c%K2,(c+2+K)%K2)):
            z=pool.id(('ds',c,p,dirs)); zs.append(z)
            for d in dirs: cl.append([-z,R[p,d]])
    cl+=CardEnc.atleast(zs,bound=need,vpool=pool,encoding=EncType.seqcounter).clauses
cl.append([X(0,1,0)])
t0=time.time()
with Solver(name='cadical195',bootstrap_with=cl) as s:
    r=s.solve(); print(K,N,'need',need,'full' if full else 'straddle-tri','SAT (DS fails)' if r else 'UNSAT (DS holds)',round(time.time()-t0,1),flush=True)
