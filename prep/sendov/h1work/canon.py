import sys, random, itertools
from pysat.solvers import Solver
from lmodel import encode
K=int(sys.argv[1]); N=int(sys.argv[2]); trials=int(sys.argv[3]); m=(K-1)//2; K2=2*K
cl,pool,T=encode(K,N)
stats={'most':0,'least':0,'any':0,'n':0}
for tr in range(trials):
    with Solver(name='cadical195',bootstrap_with=cl) as s:
        s.set_phases([v if random.random()<0.5 else -v for v in range(1,pool.top+1)])
        if not s.solve(): break
        mdl=set(l for l in s.get_model() if l>0)
    t={(i,j):a for i,j in itertools.combinations(range(N),2) for a in range(K) if T(i,j,a) in mdl}
    R={p:set() for p in range(N)}
    for (i,j),a in t.items(): R[i].add(a); R[j].add(a+K)
    use=[sum(1 for v in t.values() if v==c) for c in range(K)]
    strc=[sum(1 for p in range(N) if ((c-1)%K2 in R[p] and (c+1+K)%K2 in R[p]) or ((c-1+K)%K2 in R[p] and (c+1)%K2 in R[p])) for c in range(K)]
    ok=[x<=2**(m-2) for x in strc]
    stats['n']+=1
    stats['any']+=any(ok)
    stats['most']+=ok[max(range(K),key=lambda c:use[c])]
    stats['least']+=ok[min(range(K),key=lambda c:use[c])]
print(K,N,stats)
