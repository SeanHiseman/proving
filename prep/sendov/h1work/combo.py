import sys, itertools, random
from pysat.solvers import Solver
from lmodel import encode
K=int(sys.argv[1]); N=int(sys.argv[2]); trials=int(sys.argv[3]); random.seed(int(sys.argv[4])); K2=2*K; m=(K-1)//2
cl,pool,T=encode(K,N)
from collections import Counter
a=Counter(); b=Counter()
for tr in range(trials):
    with Solver(name='cadical195',bootstrap_with=cl) as s:
        s.set_phases([v if random.random()<0.5 else -v for v in range(1,pool.top+1)])
        s.solve(); md=set(l for l in s.get_model() if l>0)
    t={(i,j):x for i,j in itertools.combinations(range(N),2) for x in range(K) if T(i,j,x) in md}
    R={p:set() for p in range(N)}
    for (i,j),x in t.items(): R[i].add(x); R[j].add((x+K)%K2)
    St=[sum(1 for p in range(N) if ((c-1)%K2 in R[p] and (c+1+K)%K2 in R[p]) or ((c-1+K)%K2 in R[p] and (c+1)%K2 in R[p])) for c in range(K)]
    DS=[sum(1 for p in range(N) if {(c-2)%K2,(c+K)%K2,(c+2)%K2}<=R[p] or {(c-2+K)%K2,c%K2,(c+2+K)%K2}<=R[p]) for c in range(K)]
    same=min(DS)                      # same-class: need <=1
    cross=min(St)+min(DS[c]-St[c] for c in range(K))   # cross-class: need <=1
    a[same]+=1; b[cross]+=1
print(K,N,'min_c DS:',dict(a),' cross-combo min Str + min(DS-Str):',dict(b))
