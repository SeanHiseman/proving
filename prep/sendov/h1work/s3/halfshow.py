import sys, itertools, random
from pysat.formula import WCNF
from pysat.examples.rc2 import RC2
from cliques import graph, all_cliques
from trisat import check
from half import arc_junctions
from showconf import words
K=int(sys.argv[1]); N=int(sys.argv[2]); shows=int(sys.argv[3]); M=2*K
V,adj=graph(K); n=len(V)
cls=list(set(c for c in all_cliques(adj,n,N) if bin(c).count('1')==N)); random.seed(5); random.shuffle(cls)
shown=0
for c in cls:
    sets=[V[i] for i in range(n) if (c>>i)&1]; conf=check(K,sets)
    if not conf: continue
    A,W=words(K,N,conf)
    rays={p:[] for p in range(N)}
    for (p,q),d in conf.items(): rays[p].append((d,q)); rays[q].append(((d+K)%M,p))
    res=[]
    for J in itertools.combinations(range(K),2):
        Js={J[0],J[1],J[0]+K,J[1]+K}; bad=set()
        for p in range(N):
            for (d,q),(e,r) in itertools.combinations(rays[p],2):
                a=min((d-e)%M,(e-d)%M)
                if a-len(arc_junctions(d,e,K)&Js)>K-4: bad.add((p,q,r))
        w=WCNF()
        for p,q,r in bad: w.append([-(p+1),-(q+1),-(r+1)])
        for i in range(N): w.append([i+1],weight=1)
        with RC2(w) as rc: mdl=rc.compute(); T=[l-1 for l in mdl if 0<l<=N]
        res.append((len(T),J,T))
    best=max(r[0] for r in res)
    print('config words:',' '.join(W)); 
    for v,J,T in res:
        if v==best: print('  best',v,'junctions',J,'T words',' '.join(W[t] for t in T))
    shown+=1
    if shown>=shows: break
