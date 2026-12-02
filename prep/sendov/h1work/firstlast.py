# For each cut position a in Z/2K: order points by the tournament (p->q if delta(p,q) in [a,a+K)), take first/last, class of their pair; is it DS-free?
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
    t={(i,j):x for i,j in itertools.combinations(range(N),2) for x in range(K) if T(i,j,x) in md}
    D={}
    for (i,j),x in t.items(): D[i,j]=x; D[j,i]=(x+K)%K2
    R={p:set(D[p,q] for q in range(N) if q!=p) for p in range(N)}
    DS=[sum(1 for p in range(N) if {(c-2)%K2,(c+K)%K2,(c+2)%K2}<=R[p] or {(c-2+K)%K2,c%K2,(c+2+K)%K2}<=R[p]) for c in range(K)]
    good=0
    for a in range(K2):
        outdeg={p:sum(1 for q in range(N) if q!=p and (D[p,q]-a)%K2<K) for p in range(N)}
        first=max(range(N),key=lambda p:outdeg[p]); last=min(range(N),key=lambda p:outdeg[p])
        c=D[first,last]%K
        good+= DS[c]==0
    st['cuts with DS-free first-last class (of %d)'%K2+': %d'%good]+=1
print(K,N,dict(st))
