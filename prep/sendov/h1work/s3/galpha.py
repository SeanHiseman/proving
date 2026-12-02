# alpha(G_c): largest set with no edge in directions {c-1,c,c+1} (as lines). Such a set is compressible
# under J={c-1,c}. Is max_c alpha(G_c) >= N/2 ?
import sys, random
from pysat.formula import WCNF
from pysat.examples.rc2 import RC2
from cliques import graph
from trisat import check
def alpha(K,N,conf,c):
    L={(c-1)%K,c%K,(c+1)%K}; w=WCNF()
    for (p,q),d in conf.items():
        if d%K in L: w.append([-(p+1),-(q+1)])
    for i in range(N): w.append([i+1],weight=1)
    with RC2(w) as rc: m=rc.compute(); return sum(1 for l in m if 0<l<=N)
if __name__=="__main__":
    K=int(sys.argv[1]); Ns=[int(x) for x in sys.argv[2].split(',')]; per=int(sys.argv[3])
    V,adj=graph(K); n=len(V); random.seed(23)
    for N in Ns:
        done=tries=0; worst=1.0; hist={}
        while done<per and tries<200000:
            tries+=1; R=[];P=list(range(n))
            while len(R)<N and P:
                v=random.choice(P); R.append(v); P=[u for u in P if u!=v and (adj[v]>>u)&1]
            if len(R)<N: continue
            conf=check(K,[V[v] for v in R])
            if not conf: continue
            done+=1; a=[alpha(K,N,conf,c) for c in range(K)]; b=max(a)
            worst=min(worst,b/N); hist[b]=hist.get(b,0)+1
        print('K',K,'N',N,'configs',done,'worst max_c alpha/N',round(worst,3),'hist of max_c alpha',sorted(hist.items()),flush=True)
