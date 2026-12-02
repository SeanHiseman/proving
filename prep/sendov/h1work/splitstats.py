import sys, itertools, random
from pysat.solvers import Solver
from lmodel import encode
K=int(sys.argv[1]); N=int(sys.argv[2]); trials=int(sys.argv[3])
cl,pool,T=encode(K,N)
for tr in range(trials):
    with Solver(name='cadical195',bootstrap_with=cl) as s:
        s.set_phases([v if random.random()<0.5 else -v for v in range(1,pool.top+1)])
        if not s.solve(): print('UNSAT'); break
        md=set(l for l in s.get_model() if l>0)
    t={(i,j):a for i,j in itertools.combinations(range(N),2) for a in range(K) if T(i,j,a) in md}
    sv=t[0,N-1]
    A=[j for j in range(1,N-1) if t[0,j]<=sv<=t[j,N-1]]
    B=[j for j in range(1,N-1) if t[0,j]>=sv>=t[j,N-1]]
    labA=sorted({t[i,j] for i,j in itertools.combinations(A,2)}); labB=sorted({t[i,j] for i,j in itertools.combinations(B,2)})
    P1=sorted(set(t[0,j] for j in range(1,N))); PN=sorted(set(t[j,N-1] for j in range(N-1)))
    print('s',sv,'|A|',len(A),'|B|',len(B),'labA',labA,'labB',labB,'R1',P1,'LN',PN)
