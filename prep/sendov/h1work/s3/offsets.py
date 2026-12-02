# Histogram of offsets (c - d) mod K between partition-working classes c (J={c-1,c}) and DS-free classes d.
import sys, random
from cliques import graph
from trisat import check
from halfpart import badtriples, two_col
from whichc_stats import stats
K=int(sys.argv[1]); N=int(sys.argv[2]); per=int(sys.argv[3])
V,adj=graph(K); n=len(V); random.seed(59)
done=0; H={}; always={o:0 for o in range(K)}; nDS=0
while done<per:
    R=[];P=list(range(n))
    while len(R)<N and P:
        v=random.choice(P); R.append(v); P=[u for u in P if u!=v and (adj[v]>>u)&1]
    if len(R)<N: continue
    conf=check(K,[V[v] for v in R])
    if not conf: continue
    done+=1
    ok=[two_col(N,badtriples(K,N,conf,((c-1)%K,c))) for c in range(K)]
    ds,use,dots=stats(K,N,conf)
    D=[d for d in range(K) if ds[d]==0]
    for d in D:
        nDS+=1
        for o in range(K):
            if ok[(d+o)%K]: always[o]+=1
print('K',K,'N',N,'configs',done,'DS-free classes seen',nDS)
print('  offset o: fraction of DS-free d with c=d+o working:',{o:round(always[o]/max(nDS,1),2) for o in range(K)})
