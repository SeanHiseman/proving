# Pure 1-D clique number of the separation graph on maximal sparse sets (SAT, increasing target).
import sys, time
from pysat.formula import IDPool
from pysat.solvers import Solver
from pysat.card import CardEnc, EncType
from cliques import graph
K=int(sys.argv[1]); start=int(sys.argv[2])
V,adj=graph(K); n=len(V)
t=start
while True:
    pool=IDPool(); z=[pool.id(('z',v)) for v in range(n)]; cl=[]
    for u in range(n):
        for v in range(u+1,n):
            if not (adj[u]>>v)&1: cl.append([-z[u],-z[v]])
    cl+=CardEnc.atleast(z,bound=t,vpool=pool,encoding=EncType.seqcounter).clauses
    t0=time.time()
    with Solver(name='cadical195',bootstrap_with=cl) as S: r=S.solve()
    print('K',K,'clique >=',t,'SAT' if r else 'UNSAT',round(time.time()-t0,1),flush=True)
    if not r: break
    t+=1
