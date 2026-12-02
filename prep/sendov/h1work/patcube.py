import sys, itertools, random
from pysat.solvers import Solver
from lmodel import encode
from tightpat import patterns
K=int(sys.argv[1]); N=int(sys.argv[2]); trials=int(sys.argv[3]); random.seed(int(sys.argv[4]))
cl,pool,T=encode(K,N)
for tr in range(trials):
    with Solver(name='cadical195',bootstrap_with=cl) as s:
        s.set_phases([v if random.random()<0.5 else -v for v in range(1,pool.top+1)])
        s.solve(); md=set(l for l in s.get_model() if l>0)
    t={(i,j):a for i,j in itertools.combinations(range(N),2) for a in range(K) if T(i,j,a) in md}
    P=patterns(K,N,t)
    if not P: print('no tight cycles'); continue
    vecs=[tuple(typ for c,typ in pat) for pat in P]
    free=[c for c in range(K) if len({v[c] for v in vecs})==2]
    cube=(len(P)==2**len(free))
    print('patterns',len(P),'free classes',free,'subcube' if cube else 'NOT subcube')
