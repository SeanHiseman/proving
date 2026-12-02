# For classes c where the partition works (J={c-1,c}): min number of colour switches along the c-order
# (p < q iff d(p,q) in [c-m, c+m]) among valid colourings. Small => a sweep-line colouring.
import sys, random, itertools, pickle
from functools import cmp_to_key
from cliques import graph
from trisat import check
from halfpart import badtriples, two_col
def order(K,N,conf,c):
    M=2*K; m=(K-1)//2
    dd=lambda p,q: conf[p,q] if (p,q) in conf else (conf[q,p]+K)%M
    lt=lambda p,q: ((dd(p,q)-(c-m))%M) < K
    return sorted(range(N),key=cmp_to_key(lambda p,q: -1 if lt(p,q) else 1))
def minswitch(K,N,conf,c,bad,smax=4):
    ordr=order(K,N,conf,c); pos={p:i for i,p in enumerate(ordr)}
    for s in range(0,smax+1):
        for cuts in itertools.combinations(range(1,N),s):
            col=[0]*N; k=0; cs=set(cuts)
            for i in range(N):
                if i in cs: k^=1
                col[ordr[i]]=k
            if all(len({col[x] for x in t})>1 for t in bad): return s
    return None
K=int(sys.argv[1]); N=int(sys.argv[2]); per=int(sys.argv[3])
if len(sys.argv)>4: cs=pickle.load(open(sys.argv[4],'rb'))[:per]
else:
    V,adj=graph(K); n=len(V); random.seed(67); cs=[]
    while len(cs)<per:
        R=[];P=list(range(n))
        while len(R)<N and P:
            v=random.choice(P); R.append(v); P=[u for u in P if u!=v and (adj[v]>>u)&1]
        if len(R)<N: continue
        cc=check(K,[V[v] for v in R])
        if cc: cs.append(cc)
H={}
for conf in cs:
    best=None
    for c in range(K):
        bad=badtriples(K,N,conf,((c-1)%K,c))
        if not two_col(N,bad): continue
        s=minswitch(K,N,conf,c,bad)
        if s is not None and (best is None or s<best): best=s
    H[best]=H.get(best,0)+1
print('K',K,'N',N,'configs',len(cs),'min switches over working c -> count',sorted(H.items(),key=lambda x:(x[0] is None, x[0] or 0)),flush=True)
