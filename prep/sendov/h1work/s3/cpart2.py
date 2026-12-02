# For J={c-1,c} (merge classes c-1,c,c+1): for how many c does the c-partition exist?
import sys, random
from cliques import graph, all_cliques
from trisat import check
from cpart import cpart_ok
K=int(sys.argv[1]); Ns=[int(x) for x in sys.argv[2].split(',')]; per=int(sys.argv[3]); seed=int(sys.argv[4]) if len(sys.argv)>4 else 17
V,adj=graph(K); n=len(V); random.seed(seed)
for N in Ns:
    done=tries=0; hist={}
    while done<per and tries<200000:
        tries+=1; R=[];P=list(range(n))
        while len(R)<N and P:
            v=random.choice(P); R.append(v); P=[u for u in P if u!=v and (adj[v]>>u)&1]
        if len(R)<N: continue
        conf=check(K,[V[v] for v in R])
        if not conf: continue
        done+=1
        k=sum(cpart_ok(K,N,conf,c,((c-1)%K,c)) for c in range(K)); hist[k]=hist.get(k,0)+1
        if k==0: print('  FAIL example found',flush=True)
    print('K',K,'N',N,'configs',done,'tries',tries,'#c that work -> count',sorted(hist.items()),flush=True)
