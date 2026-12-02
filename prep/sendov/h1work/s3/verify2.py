# Cross-check of part (2) with other solvers/encodings: no clique of size >= target avoiding all cores.
import sys, itertools, time
from pysat.formula import IDPool
from pysat.solvers import Solver
from pysat.card import CardEnc, EncType
from maxsets import maximal_sets
K=int(sys.argv[1]); target=int(sys.argv[2]); corefile=sys.argv[3]; M=2*K
V=maximal_sets(K); n=len(V)
def rot(S,k): return ((S<<k)|(S>>(M-k)))&((1<<M)-1)
cores=[list(map(int,l.split())) for l in open(corefile) if l.strip()]
for name,enc in [(a,getattr(EncType,b)) for a,b in (x.split(':') for x in sys.argv[4].split(','))]:
    pool=IDPool(); z=[pool.id(v) for v in range(n)]; cl=[]
    for i in range(n):
        Bi=rot(V[i],K)
        for j in range(i+1,n):
            if not V[j]&Bi: cl.append([-z[i],-z[j]])
    cl+=CardEnc.atleast(z,bound=target,vpool=pool,encoding=enc).clauses
    for c in cores: cl.append([-z[v] for v in c])
    t0=time.time()
    with Solver(name=name,bootstrap_with=cl) as S: r=S.solve()
    print(name,enc,'SAT (clique exists)' if r else 'UNSAT (no clique avoiding cores)',round(time.time()-t0,1),'s',flush=True)
