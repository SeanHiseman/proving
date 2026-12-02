# Rule: A = G_c-maximal (always compressible), B = S \ A. Does some c make B compressible too (J={c-1,c})?
# Also the mirror rule with G_c-minimal. Report which c work and their G_c heights.
import sys, random
from cliques import graph
from trisat import check
from halfpart import badtriples
from gmax import gsets
from height import height
K=int(sys.argv[1]); Ns=[int(x) for x in sys.argv[2].split(',')]; per=int(sys.argv[3])
V,adj=graph(K); n=len(V); random.seed(37)
for N in Ns:
    done=tries=0; fail=0; hstat={}
    while done<per and tries<200000:
        tries+=1; R=[];P=list(range(n))
        while len(R)<N and P:
            v=random.choice(P); R.append(v); P=[u for u in P if u!=v and (adj[v]>>u)&1]
        if len(R)<N: continue
        conf=check(K,[V[v] for v in R])
        if not conf: continue
        done+=1; ok=False
        for c in range(2*K):
            mx,mn=gsets(K,N,conf,c); bad=badtriples(K,N,conf,((c-1)%K,c%K)); h=height(K,N,conf,c,1)
            for X in (mx,mn):
                B=set(range(N))-X
                good=not any(t<=B for t in bad)
                key=(h,good); hstat[key]=hstat.get(key,0)+1
                ok|=good
        if not ok: fail+=1
    print('K',K,'N',N,'configs',done,'no c works:',fail,'| (height,B compressible)->count',sorted(hstat.items()),flush=True)
