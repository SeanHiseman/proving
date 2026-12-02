import time, pickle
from pysat.formula import IDPool
from pysat.solvers import Solver
from pysat.card import CardEnc, EncType
from cliques import graph
from cegar import inner
from trisat import check
K=13; N=81
V,adj=graph(K); n=len(V)
pool=IDPool(); z=[pool.id(('z',v)) for v in range(n)]; cl=[]
w0=V.index(sum(1<<d for d in range(K-1))); cl.append([z[w0]])
for u in range(n):
    for v in range(u+1,n):
        if not (adj[u]>>v)&1: cl.append([-z[u],-z[v]])
for (u,v,w) in pickle.load(open('badtri_13.pkl','rb')): cl.append([-z[u],-z[v],-z[w]])
cl+=CardEnc.atleast(z,bound=N,vpool=pool,encoding=EncType.seqcounter).clauses
for line in open('c13_81.txt'): cl.append([-z[int(x)] for x in line.split()])
t=time.time(); S=Solver(name='cadical195',bootstrap_with=cl); r=S.solve(); print('outer',r,round(time.time()-t,1),flush=True)
ch=[v for v in range(n) if S.get_model()[z[v]-1]>0]
t=time.time(); c=check(K,[V[v] for v in ch]); print('check (no core)',c is not None,round(time.time()-t,1),flush=True)
