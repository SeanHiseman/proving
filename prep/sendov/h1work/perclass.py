import sys, itertools, random
from pysat.solvers import Solver
from lmodel import encode
K=int(sys.argv[1]); N=int(sys.argv[2]); trials=int(sys.argv[3]); random.seed(int(sys.argv[4])); K2=2*K
cl,pool,T=encode(K,N)
for tr in range(trials):
    with Solver(name='cadical195',bootstrap_with=cl) as s:
        s.set_phases([v if random.random()<0.5 else -v for v in range(1,pool.top+1)])
        s.solve(); md=set(l for l in s.get_model() if l>0)
    t={(i,j):x for i,j in itertools.combinations(range(N),2) for x in range(K) if T(i,j,x) in md}
    R={p:set() for p in range(N)}
    for (i,j),x in t.items(): R[i].add(x); R[j].add((x+K)%K2)
    Sp=[sum(1 for p in range(N) if (c-1)%K2 in R[p] and (c+1+K)%K2 in R[p]) for c in range(K)]
    Sm=[sum(1 for p in range(N) if (c-1+K)%K2 in R[p] and (c+1)%K2 in R[p]) for c in range(K)]
    DSp=[sum(1 for p in range(N) if {(c-2)%K2,(c+K)%K2,(c+2)%K2}<=R[p]) for c in range(K)]
    DSm=[sum(1 for p in range(N) if {(c-2+K)%K2,c%K2,(c+2+K)%K2}<=R[p]) for c in range(K)]
    use=[sum(1 for v in t.values() if v==c) for c in range(K)]
    users=[sum(1 for p in range(N) if c in R[p] or (c+K)%K2 in R[p]) for c in range(K)]
    print('config',tr)
    for c in range(K): print('  class',c,'use',use[c],'users',users[c],'Str+',Sp[c],'Str-',Sm[c],'DS+',DSp[c],'DS-',DSm[c], ' <-- DS-free' if DSp[c]+DSm[c]==0 else '')
