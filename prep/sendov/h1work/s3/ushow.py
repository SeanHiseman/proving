import sys, itertools, random
from cliques import graph
from trisat import check
from halfpart import badtriples
from ucheck import U, maxT
from showconf import words
K=int(sys.argv[1]); N=int(sys.argv[2]); shows=int(sys.argv[3]); seed=int(sys.argv[4]) if len(sys.argv)>4 else 1
V,adj=graph(K); n=len(V); random.seed(seed); shown=0
while shown<shows:
    R=[];P=list(range(n))
    while len(R)<N and P:
        v=random.choice(P); R.append(v); P=[u for u in P if u!=v and (adj[v]>>u)&1]
    if len(R)<N: continue
    conf=check(K,[V[v] for v in R])
    if not conf: continue
    A,W=words(K,N,conf); print('words:',' '.join(W))
    for c in range(K):
        J=((c-1)%K,c); bad=badtriples(K,N,conf,J)
        row=[]
        for s in (1,-1):
            u=U(K,N,conf,c,s); row.append('U%s(%d) size %d maxcomp %d'%('+' if s>0 else '-',c,len(u),maxT(N,bad,u)))
        allm=maxT(N,bad,set(range(N)))
        print('  c',c,'J',J,'| global maxcomp',allm,'|',' ; '.join(row))
    shown+=1
