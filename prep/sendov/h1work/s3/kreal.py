# Max clique of maximal sparse words such that every subset of size <= s is triangle-realizable.
# Lazy: outer SAT over cliques; check all subsets of size 3..s of the found clique; block bad ones.
import sys, itertools, time
from pysat.formula import IDPool
from pysat.solvers import Solver
from pysat.card import CardEnc, EncType
from cliques import graph
from trisat import check
from functools import lru_cache
K=int(sys.argv[1]); target=int(sys.argv[2]); s=int(sys.argv[3])
V,adj=graph(K); n=len(V)
@lru_cache(maxsize=None)
def real(tup): return check(K,[V[v] for v in tup]) is not None
pool=IDPool(); z=[pool.id(('z',v)) for v in range(n)]; cl=[]
for u in range(n):
    for v in range(u+1,n):
        if not (adj[u]>>v)&1: cl.append([-z[u],-z[v]])
cl+=CardEnc.atleast(z,bound=target,vpool=pool,encoding=EncType.seqcounter).clauses
S=Solver(name='cadical195',bootstrap_with=cl); it=0; t0=time.time(); blocked={}
while S.solve():
    m=S.get_model(); ch=[v for v in range(n) if m[z[v]-1]>0]; it+=1
    bad=None
    for r in range(3,s+1):
        for sub in itertools.combinations(ch,r):
            if not real(sub):
                # only minimal: all proper subsets realizable (guaranteed for r=3; checked progressively)
                bad=sub; break
        if bad: break
    if bad is None:
        print('K',K,'target',target,'s',s,': FAMILY EXISTS with all',s,'-subsets realizable; full realizable?',real(tuple(ch)),'iter',it,round(time.time()-t0,1),flush=True); break
    blocked[len(bad)]=blocked.get(len(bad),0)+1
    S.add_clause([-z[v] for v in bad])
else:
    print('K',K,'target',target,'s',s,': NONE (every',target,'-clique has a non-realizable subset of size <=',s,') iter',it,'blocked',blocked,round(time.time()-t0,1),flush=True)
