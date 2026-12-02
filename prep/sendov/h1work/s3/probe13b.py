import time, pickle, sys
from pysat.formula import IDPool
from pysat.solvers import Solver
from pysat.card import CardEnc, EncType
from cliques import graph
K=13; N=81; solver=sys.argv[1]; enc=sys.argv[2]
V,adj=graph(K); n=len(V)
pool=IDPool(); z=[pool.id(('z',v)) for v in range(n)]; cl=[]
w0=V.index(sum(1<<d for d in range(K-1))); cl.append([z[w0]])
for u in range(n):
    for v in range(u+1,n):
        if not (adj[u]>>v)&1: cl.append([-z[u],-z[v]])
for (u,v,w) in pickle.load(open('badtri_13.pkl','rb')): cl.append([-z[u],-z[v],-z[w]])
cl+=CardEnc.atleast(z,bound=N,vpool=pool,encoding=getattr(EncType,enc)).clauses
t=time.time(); S=Solver(name=solver,bootstrap_with=cl); r=S.solve(); print(solver,enc,'outer',r,round(time.time()-t,1),flush=True)
