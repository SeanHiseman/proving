# CEGAR for "no D(K) configuration with `target` points", improved:
#  - all triangle-unrealizable word triples (tri13.py) added to the outer problem up front,
#  - hull symmetry (WLOG the clique contains the hull word [0,K-2]),
#  - cores appended to a file as found (resumable: existing cores in the file are loaded),
#  - per-phase timing.
import sys, time, pickle, os
from pysat.formula import IDPool
from pysat.solvers import Solver
from pysat.card import CardEnc, EncType
from cliques import graph
from cegar import inner
K=int(sys.argv[1]); target=int(sys.argv[2]); corefile=sys.argv[3]
V,adj=graph(K); n=len(V)
pool=IDPool(); z=[pool.id(('z',v)) for v in range(n)]; cl=[]
w0=V.index(sum(1<<d for d in range(K-1))); cl.append([z[w0]])
for u in range(n):
    for v in range(u+1,n):
        if not (adj[u]>>v)&1: cl.append([-z[u],-z[v]])
for (u,v,w) in pickle.load(open('badtri_%d.pkl'%K,'rb')): cl.append([-z[u],-z[v],-z[w]])
cl+=CardEnc.atleast(z,bound=target,vpool=pool,encoding=EncType.seqcounter).clauses
outer=Solver(name='cadical195',bootstrap_with=cl)
old=[]
if os.path.exists(corefile):
    for line in open(corefile):
        if line.strip(): old.append([int(x) for x in line.split()])
for c in old: outer.add_clause([-z[v] for v in c])
print('K',K,'target',target,'loaded cores',len(old),flush=True)
fh=open(corefile,'a'); it=0; t0=time.time(); To=Ti=0.0; sizes={}
while True:
    a=time.time(); r=outer.solve(); To+=time.time()-a
    if not r: break
    m=outer.get_model(); ch=[v for v in range(n) if m[z[v]-1]>0]
    a=time.time(); core=inner(K,[V[v] for v in ch]); Ti+=time.time()-a; it+=1
    if core is None:
        print('K',K,'N',target,'CONFIGURATION EXISTS at iteration',it,flush=True); print('clique',ch); sys.exit(0)
    b=[ch[p] for p in core]; outer.add_clause([-z[v] for v in b]); fh.write(' '.join(map(str,b))+'\n'); fh.flush()
    sizes[len(b)]=sizes.get(len(b),0)+1
    if it%10==0: print('  it',it,'cores',sorted(sizes.items()),'outer',round(To,1),'inner',round(Ti,1),flush=True)
print('K',K,'N',target,'NO CONFIGURATION (hull-normalised): L(K) <',target,'| new iterations',it,'core sizes',sorted(sizes.items()),'outer',round(To,1),'inner',round(Ti,1),'total',round(time.time()-t0,1),flush=True)
