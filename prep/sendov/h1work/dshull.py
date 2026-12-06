# Is some HULL-EDGE class always light (DS<=1)?  SAT search for a config where every class carrying a hull edge has DS>=2.
import sys, itertools, time
from pysat.solvers import Solver
try:
    from pysat.card import CardEnc, EncType
except ImportError:   # pycard DLL blocked by Application Control: use the pure-Python stand-in in s3/mycard.py
    import sys as _s, os as _o; _s.path.insert(0,_o.path.join(_o.path.dirname(_o.path.abspath(__file__)),'s3')); from mycard import CardEnc, EncType
from lmodel import encode
K=int(sys.argv[1]); N=int(sys.argv[2]); K2=2*K
cl,pool,T=encode(K,N)
R={}
for p in range(N):
    for d in range(K2):
        ls=[T(p,q,d) for q in range(p+1,N)] if d<K else [T(q,p,d-K) for q in range(p)]
        r=pool.id(('r',p,d)); R[p,d]=r
        cl.append([-r]+ls)
        for l in ls: cl.append([r,-l])
big={}
for c in range(K):
    zs=[]
    for p in range(N):
        for dirs in (((c-2)%K2,(c+K)%K2,(c+2)%K2),((c-2+K)%K2,c%K2,(c+2+K)%K2)):
            z=pool.id(('ds',c,p,dirs)); zs.append(z)
            for d in dirs: cl.append([-z,R[p,d]])
    b=pool.id(('big',c)); big[c]=b
    for clause in CardEnc.atleast(zs,bound=2,vpool=pool,encoding=EncType.seqcounter).clauses: cl.append([-b]+clause)
def lab_lt(x,y,u,v):  # literal-set meaning t_xy < t_uv : aux var
    a=pool.id(('lt',x,y,u,v))
    # a <-> OR_{s<t} T(x,y,s)&T(u,v,t); we need both directions
    for s in range(K):
        for t in range(K):
            if s<t: cl.append([a,-T(x,y,s),-T(u,v,t)])
            else: cl.append([-a,-T(x,y,s),-T(u,v,t)])
    return a
for i,j in itertools.combinations(range(N),2):
    left=[]
    for k in range(N):
        if k in (i,j): continue
        if k<i: left.append(lab_lt(k,i,i,j))
        elif k<j: left.append(lab_lt(k,j,i,k))   # t_ik > t_kj  <=> t_kj < t_ik
        else: left.append(lab_lt(i,j,j,k))       # t_jk > t_ij
    # if all left or all right, then hull edge -> its class must be big
    for c in range(K):
        cl.append([-l for l in left]+[-T(i,j,c),big[c]])
        cl.append([l for l in left]+[-T(i,j,c),big[c]])
cl.append([T(0,N-1,a) for a in range((K-1)//2+1)])
t0=time.time()
with Solver(name='cadical195',bootstrap_with=cl) as s:
    r=s.solve(); print(K,N,'every hull-edge class has DS>=2:','SAT (rule fails)' if r else 'UNSAT (some hull-edge class is light)',round(time.time()-t0,1),flush=True)
