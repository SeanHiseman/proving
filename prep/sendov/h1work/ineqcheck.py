import sys, itertools, random
from pysat.solvers import Solver
from lmodel import encode
K=int(sys.argv[1]); N=int(sys.argv[2]); trials=int(sys.argv[3]); random.seed(int(sys.argv[4])); m=(K-1)//2; K2=2*K
cl,pool,T=encode(K,N); bad1=bad2=0; minDS=[]
for tr in range(trials):
    with Solver(name='cadical195',bootstrap_with=cl) as s:
        s.set_phases([v if random.random()<0.5 else -v for v in range(1,pool.top+1)])
        s.solve(); md=set(l for l in s.get_model() if l>0)
    t={(i,j):a for i,j in itertools.combinations(range(N),2) for a in range(K) if T(i,j,a) in md}
    R={p:set() for p in range(N)}
    for (i,j),a in t.items(): R[i].add(a); R[j].add((a+K)%K2)
    ds_list=[]
    for c in range(K):
        st=sum(1 for p in range(N) if ((c-1)%K2 in R[p] and (c+1+K)%K2 in R[p]) or ((c-1+K)%K2 in R[p] and (c+1)%K2 in R[p]))
        ds=sum(1 for p in range(N) if {(c-2)%K2,(c+K)%K2,(c+2)%K2}<=R[p] or {(c-2+K)%K2,c%K2,(c+2+K)%K2}<=R[p])
        if N>2**m+st: bad1+=1
        if N+st-ds>3*2**(m-1): bad2+=1
        ds_list.append(ds)
    minDS.append(min(ds_list))
from collections import Counter
print('K',K,'N',N,'violations I1:',bad1,'I2:',bad2,'min_c |DS_c| distribution',dict(Counter(minDS)))
