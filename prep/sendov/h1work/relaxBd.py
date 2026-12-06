# Linear model with betweenness (B) only enforced when |t_ij - t_jk| == 2 (straddle at middle point); (M),(E) always.
# Test: every class has >= need double straddlers.
import sys, itertools, time
from pysat.solvers import Solver
from pysat.formula import IDPool
try:
    from pysat.card import CardEnc, EncType
except ImportError:   # pycard DLL blocked by Application Control: use the pure-Python stand-in in s3/mycard.py
    import sys as _s, os as _o; _s.path.insert(0,_o.path.join(_o.path.dirname(_o.path.abspath(__file__)),'s3')); from mycard import CardEnc, EncType
K=int(sys.argv[1]); N=int(sys.argv[2]); need=int(sys.argv[3]); mode=sys.argv[4] if len(sys.argv)>4 else 'strad'; K2=2*K
pool=IDPool(); cl=[]
T=lambda i,j,a: pool.id(('t',i,j,a))
for i,j in itertools.combinations(range(N),2):
    vs=[T(i,j,a) for a in range(K)]; cl.append(vs)
    for x,y in itertools.combinations(vs,2): cl.append([-x,-y])
for i,j,k in itertools.combinations(range(N),3):
    for a in range(K):
        for b in range(K):
            if abs(a-b)<2: cl.append([-T(i,j,a),-T(j,k,b)]); continue
            lo,hi=min(a,b),max(a,b)
            for c in range(K):
                bad=False
                if {a,b}=={0,K-1} and c in (0,K-1): bad=True
                enforceB = (mode=="full") or (mode=="strad" and abs(a-b)==2) or (mode.startswith("d") and abs(a-b)<=int(mode[1:]))
                if enforceB and not (lo<=c<=hi): bad=True
                # (E) local form also: no point with two same-side labels {0,K-1}
                if bad: cl.append([-T(i,j,a),-T(j,k,b),-T(i,k,c)])
    # (E) local: i has right labels t_ij, t_ik ; k has left labels t_ik, t_jk
    for a in (0,K-1):
        cl.append([-T(i,j,a),-T(i,k,K-1-a)])
        cl.append([-T(i,k,a),-T(j,k,K-1-a)])
cl.append([T(0,N-1,a) for a in range((K-1)//2+1)])
R={}
for p in range(N):
    for d in range(K2):
        ls=[T(p,q,d) for q in range(p+1,N)] if d<K else [T(q,p,d-K) for q in range(p)]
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
    r=s.solve(); print(K,N,'need',need,'mode',mode,'SAT (DS fails)' if r else 'UNSAT (DS holds)',round(time.time()-t0,1),flush=True)
