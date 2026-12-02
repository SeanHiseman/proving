import sys, itertools, random
from pysat.solvers import Solver
from lmodel import encode
K=int(sys.argv[1]); N=int(sys.argv[2]); trials=int(sys.argv[3]); random.seed(int(sys.argv[4])); K2=2*K
cl,pool,T=encode(K,N)
from collections import Counter
st=Counter()
for tr in range(trials):
    with Solver(name='cadical195',bootstrap_with=cl) as s:
        s.set_phases([v if random.random()<0.5 else -v for v in range(1,pool.top+1)])
        s.solve(); md=set(l for l in s.get_model() if l>0)
    t={(i,j):a for i,j in itertools.combinations(range(N),2) for a in range(K) if T(i,j,a) in md}
    D={}
    for (i,j),a in t.items(): D[i,j]=a; D[j,i]=(a+K)%K2
    R={p:set(D[p,q] for q in range(N) if q!=p) for p in range(N)}
    ds=[sum(1 for p in range(N) if {(c-2)%K2,(c+K)%K2,(c+2)%K2}<=R[p] or {(c-2+K)%K2,c%K2,(c+2+K)%K2}<=R[p]) for c in range(K)]
    free={c for c in range(K) if ds[c]==0}
    # hull edges: pair (p,q) with all other r: (D[p,r]-D[p,q]) mod 2K in [0,K] and (D[q,r]-D[q,p]) mod 2K in [K,2K] (same side)
    hull=[]
    for p,q in itertools.permutations(range(N),2):
        ok=all(0<=(D[p,r]-D[p,q])%K2<=K for r in range(N) if r not in (p,q))
        if ok: hull.append(D[p,q]%K)
    hullc=set(hull)
    st['n']+=1
    st['some hull class free']+=bool(hullc&free)
    st['all hull classes free']+=hullc<=free
    st['#hull classes %d'%len(hullc)]+=1
print(K,N,dict(st))
