import sys, random, itertools
from pysat.formula import WCNF
from pysat.examples.rc2 import RC2
from cliques import graph
from trisat import check
from halfpart import badtriples
K=int(sys.argv[1]); N=int(sys.argv[2]); shows=int(sys.argv[3]); M=2*K
V,adj=graph(K); n=len(V); random.seed(int(sys.argv[4]) if len(sys.argv)>4 else 29); shown=0
while shown<shows:
    R=[];P=list(range(n))
    while len(R)<N and P:
        v=random.choice(P); R.append(v); P=[u for u in P if u!=v and (adj[v]>>u)&1]
    if len(R)<N: continue
    conf=check(K,[V[v] for v in R])
    if not conf: continue
    dd=lambda p,q: conf[p,q] if (p,q) in conf else (conf[q,p]+K)%M
    for c in range(K):
        bad=badtriples(K,N,conf,((c-1)%K,c)); w=WCNF()
        for t in bad: w.append([-(x+1) for x in t])
        for i in range(N): w.append([i+1],weight=1)
        with RC2(w) as rc: m=rc.compute(); T=[l-1 for l in m if 0<l<=N]
        if 2*len(T)<N: continue
        # up-ish edges: p->q with dd(p,q) in c-2..c+2 ; label offset
        ups=[(p,q,(dd(p,q)-c+K)%M-K) for p in range(N) for q in range(N) if p!=q and -2<=((dd(p,q)-c+K)%M-K)<=2]
        print('c',c,'|T|',len(T),'T',T)
        print('   up-ish edges p->q (offset from c):',' '.join('%d->%d(%+d)%s'%(p,q,o,'*' if (p in T and q in T) else '') for p,q,o in ups))
        print('   bad triples:',len(bad))
        break
    shown+=1
