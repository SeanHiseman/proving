# Does the Half Lemma hold with J={c-1,c} at a minimum-straddler class c?  (straddler at c: rays in
# classes c-1 and c+1 at angle K-2).  Report worst ratio for c in argmin |Str_c| vs best over all c.
import sys, random, itertools
from pysat.formula import WCNF
from pysat.examples.rc2 import RC2
from cliques import graph
from trisat import check
from halfpart import badtriples
def maxT(N,bad):
    w=WCNF()
    for t in bad: w.append([-(x+1) for x in t])
    for i in range(N): w.append([i+1],weight=1)
    with RC2(w) as rc: m=rc.compute(); return sum(1 for l in m if 0<l<=N)
def straddlers(K,N,conf):
    M=2*K; rays={p:set() for p in range(N)}
    for (p,q),d in conf.items(): rays[p].add(d); rays[q].add((d+K)%M)
    S=[0]*K
    for p in range(N):
        for c in range(K):
            if any(x%K==(c-1)%K and y%K==(c+1)%K and min((x-y)%M,(y-x)%M)==K-2 for x in rays[p] for y in rays[p]): S[c]+=1
    return S
if __name__=="__main__":
    K=int(sys.argv[1]); Ns=[int(x) for x in sys.argv[2].split(',')]; per=int(sys.argv[3])
    V,adj=graph(K); n=len(V); random.seed(43)
    for N in Ns:
        done=tries=0; worst_min=1.0; worst_any=1.0
        while done<per and tries<200000:
            tries+=1; R=[];P=list(range(n))
            while len(R)<N and P:
                v=random.choice(P); R.append(v); P=[u for u in P if u!=v and (adj[v]>>u)&1]
            if len(R)<N: continue
            conf=check(K,[V[v] for v in R])
            if not conf: continue
            done+=1; S=straddlers(K,N,conf); mn=min(S)
            vals={c:maxT(N,badtriples(K,N,conf,((c-1)%K,c))) for c in range(K)}
            worst_min=min(worst_min,max(vals[c] for c in range(K) if S[c]==mn)/N); worst_any=min(worst_any,max(vals.values())/N)
        print('K',K,'N',N,'configs',done,'| J={c-1,c}: worst best-over-all-c',round(worst_any,3),'| worst best-over-min-straddler-c',round(worst_min,3),flush=True)
