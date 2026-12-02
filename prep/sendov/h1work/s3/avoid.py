# Max size of a D(K) configuration (linear model) that never uses direction class c.
import sys, itertools, time
sys.path.insert(0,'..')
from lmodel import solve
K=int(sys.argv[1]); c=int(sys.argv[2]); Ns=[int(x) for x in sys.argv[3].split(',')]
for N in Ns:
    ex=lambda pool,T: [[-T(i,j,c)] for i,j in itertools.combinations(range(N),2)]
    t0=time.time(); r=solve(K,N,ex)
    print('K',K,'avoid class',c,'N',N,'SAT' if r else 'UNSAT',round(time.time()-t0,1),flush=True)
