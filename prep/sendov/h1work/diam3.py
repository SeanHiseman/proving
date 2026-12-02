import sys, random, itertools, cmath, math
from geomcheck import random_cfg
from diam import discretize
n=int(sys.argv[1]); N=int(sys.argv[2]); trials=int(sys.argv[3]); random.seed(int(sys.argv[4]))
shown=0
for tr in range(trials):
    S=random_cfg(n,N,tries=12000)
    if S is None: continue
    D,K=discretize(S,n); K2=2*K
    R={p:set(D[p,q] for q in range(N) if q!=p) for p in range(N)}
    u,v=max(itertools.combinations(range(N),2),key=lambda pq: abs(S[pq[0]]-S[pq[1]]))
    c=D[u,v]%K
    ds=[p for p in range(N) if {(c-2)%K2,(c+K)%K2,(c+2)%K2}<=R[p] or {(c-2+K)%K2,c%K2,(c+2+K)%K2}<=R[p]]
    if not ds: continue
    # normalize: u->0, v->1
    T=lambda z:(z-S[u])/(S[v]-S[u])
    print('config',tr,'diameter',u,v,'class',c,'DS points',ds)
    for p in ds:
        fan=[(q,D[p,q]) for q in range(N) if q!=p and D[p,q] in {(c-2)%K2,(c+K)%K2,(c+2)%K2,(c-2+K)%K2,c%K2,(c+2+K)%K2}]
        print('  DS point',p,'at',complex(round(T(S[p]).real,3),round(T(S[p]).imag,3)),'fan partners',[(q,d,complex(round(T(S[q]).real,3),round(T(S[q]).imag,3))) for q,d in fan])
    print('  all points:',[complex(round(T(z).real,3),round(T(z).imag,3)) for z in S])
    shown+=1
    if shown>=4: break
