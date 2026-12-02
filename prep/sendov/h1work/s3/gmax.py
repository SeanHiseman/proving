# Lemma (proved on paper, see FINDINGS §6): for J={c-1,c}, the set of G_c-maximal points (no other point in
# directions c-1,c,c+1 of Z/2K) is compressible to D(K-2); same for G_c-minimal (directions c-1+K..c+1+K).
# Question: is max_c max(#max_c, #min_c) >= N/2 always?  Sampling + a direct check of the compressibility claim.
import sys, random, itertools
from cliques import graph
from trisat import check
from halfpart import badtriples
def gsets(K,N,conf,c):
    M=2*K; up={(c-1)%M,c,(c+1)%M}; dn={(x+K)%M for x in up}; hasup=set(); hasdn=set()
    for (p,q),d in conf.items():
        for x,dd in ((p,d),(q,(d+K)%M)):
            if dd in up: hasup.add(x)
            if dd in dn: hasdn.add(x)
    return set(range(N))-hasup, set(range(N))-hasdn
if __name__=="__main__":
    K=int(sys.argv[1]); Ns=[int(x) for x in sys.argv[2].split(',')]; per=int(sys.argv[3])
    V,adj=graph(K); n=len(V); random.seed(19)
    for N in Ns:
        done=tries=0; worst=1.0; lemma_viol=0
        while done<per and tries<200000:
            tries+=1; R=[];P=list(range(n))
            while len(R)<N and P:
                v=random.choice(P); R.append(v); P=[u for u in P if u!=v and (adj[v]>>u)&1]
            if len(R)<N: continue
            conf=check(K,[V[v] for v in R])
            if not conf: continue
            done+=1; best=0
            for c in range(2*K):
                mx,mn=gsets(K,N,conf,c); bad=badtriples(K,N,conf,((c-1)%K,c%K))
                for X in (mx,mn):
                    if any(t<=X for t in bad): lemma_viol+=1
                    best=max(best,len(X))
            worst=min(worst,best/N)
        print('K',K,'N',N,'configs',done,'worst max_c |G_c-max or min|/N =',round(worst,3),'| compressibility-lemma violations:',lemma_viol,flush=True)
