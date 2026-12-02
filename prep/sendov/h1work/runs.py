import sys, itertools, random
from pysat.solvers import Solver
from lmodel import encode
K=int(sys.argv[1]); N=int(sys.argv[2]); trials=int(sys.argv[3]); random.seed(int(sys.argv[4])); K2=2*K
inv2=(K+1)//2
cl,pool,T=encode(K,N)
for tr in range(trials):
    with Solver(name='cadical195',bootstrap_with=cl) as s:
        s.set_phases([v if random.random()<0.5 else -v for v in range(1,pool.top+1)])
        s.solve(); md=set(l for l in s.get_model() if l>0)
    t={(i,j):x for i,j in itertools.combinations(range(N),2) for x in range(K) if T(i,j,x) in md}
    R={p:set() for p in range(N)}
    for (i,j),x in t.items(): R[i].add(x); R[j].add((x+K)%K2)
    print('config',tr)
    cover=[0]*K
    for p in range(N):
        dsc=[c for c in range(K) if {(c-2)%K2,(c+K)%K2,(c+2)%K2}<=R[p] or {(c-2+K)%K2,c%K2,(c+2+K)%K2}<=R[p]]
        if dsc:
            # positions in step-2 order: pos(c) = c*inv2 mod K
            pos=sorted((c*inv2)%K for c in dsc)
            for c in dsc: cover[(c*inv2)%K]+=1
            print('  point',p,'DS classes',dsc,'step-2 positions',pos)
    print('  coverage by step-2 position:',cover)
