# Fractional Half Lemma: t* = min over point weights y (sum 1) of max over (J, compressible T) of y(T).
# Column generation: master LP over columns (J,T); pricing = weighted MaxSAT per J.
import sys, random, itertools
import numpy as np
from scipy.optimize import linprog
from pysat.formula import WCNF
from pysat.examples.rc2 import RC2
from cliques import graph
from trisat import check
from halfpart import badtriples
def price(N,badJ,y):
    best=(-1,None,None)
    for J,bad in badJ.items():
        w=WCNF()
        for t in bad: w.append([-(x+1) for x in t])
        for i in range(N):
            wt=int(round(y[i]*1e6))
            if wt>0: w.append([i+1],weight=wt)
        with RC2(w) as rc: m=rc.compute()
        T=frozenset(l-1 for l in m if 0<l<=N); val=sum(y[i] for i in T)
        if val>best[0]: best=(val,J,T)
    return best
def tstar(K,N,conf):
    Js=list(itertools.combinations(range(K),2)); badJ={J:badtriples(K,N,conf,J) for J in Js}
    cols=[]; y=np.ones(N)/N
    for it in range(200):
        val,J,T=price(N,badJ,y)
        if cols and val<=z+1e-7: break
        cols.append(T)
        # dual: min z s.t. y(T_i) <= z, sum y = 1, y>=0 ; vars (y_0..y_{N-1}, z)
        A=[[1.0 if p in T else 0.0 for p in range(N)]+[-1.0] for T in cols]
        res=linprog(c=[0]*N+[1],A_ub=A,b_ub=[0]*len(cols),A_eq=[[1]*N+[0]],b_eq=[1],bounds=[(0,None)]*N+[(None,None)],method='highs')
        y=res.x[:N]; z=res.x[N]
    return z,y
if __name__=="__main__":
    K=int(sys.argv[1]); Ns=[int(x) for x in sys.argv[2].split(',')]; per=int(sys.argv[3])
    V,adj=graph(K); n=len(V); random.seed(47)
    for N in Ns:
        done=tries=0; worst=1.0
        while done<per and tries<200000:
            tries+=1; R=[];P=list(range(n))
            while len(R)<N and P:
                v=random.choice(P); R.append(v); P=[u for u in P if u!=v and (adj[v]>>u)&1]
            if len(R)<N: continue
            conf=check(K,[V[v] for v in R])
            if not conf: continue
            done+=1; z,y=tstar(K,N,conf); worst=min(worst,z)
            if z<0.5-1e-6: print('  FRACTIONAL FAILS t*=',round(z,4),'y=',np.round(y,3),flush=True)
        print('K',K,'N',N,'configs',done,'worst t*',round(worst,4),flush=True)
