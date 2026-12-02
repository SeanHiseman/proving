# L(K) N-point infeasibility check with reversal symmetry breaking (t_{0,N-1} <= (K-1)/2).
import sys, time, itertools
from pysat.solvers import Solver
from lmodel import encode
K=int(sys.argv[1]); N=int(sys.argv[2]); m=(K-1)//2
cl,pool,T=encode(K,N)
cl.append([T(0,N-1,a) for a in range(m+1)])
t0=time.time()
with Solver(name='cadical195',bootstrap_with=cl) as s:
    r=s.solve()
    print(K,N,'SAT' if r else 'UNSAT',round(time.time()-t0,1),flush=True)
