# Heights of up-ish relations: U_c^w : p->q if d(p,q) in {c-w..c+w} (Z/2K). min over c of the longest chain.
# If some c has height(U_c^2) <= 4, splitting levels {1,2},{3,4} gives two compressible halves (J={c-1,c}).
import sys, random
from functools import lru_cache
from cliques import graph
from trisat import check
def height(K,N,conf,c,w):
    M=2*K; succ={p:[] for p in range(N)}
    for (p,q),d in conf.items():
        o=(d-c+K)%M-K
        if -w<=o<=w: succ[p].append(q)
        o2=((d+K)%M-c+K)%M-K
        if -w<=o2<=w: succ[q].append(p)
    memo={}
    def h(p,stack=()):
        if p in memo: return memo[p]
        assert p not in stack, 'cycle'
        v=1+max([h(q,stack+(p,)) for q in succ[p]],default=0); memo[p]=v; return v
    return max(h(p) for p in range(N))
if __name__=="__main__":
    K=int(sys.argv[1]); Ns=[int(x) for x in sys.argv[2].split(',')]; per=int(sys.argv[3])
    V,adj=graph(K); n=len(V); random.seed(31)
    for N in Ns:
        done=tries=0; H1={}; H2={}
        while done<per and tries<200000:
            tries+=1; R=[];P=list(range(n))
            while len(R)<N and P:
                v=random.choice(P); R.append(v); P=[u for u in P if u!=v and (adj[v]>>u)&1]
            if len(R)<N: continue
            conf=check(K,[V[v] for v in R])
            if not conf: continue
            done+=1
            a=min(height(K,N,conf,c,1) for c in range(2*K)); b=min(height(K,N,conf,c,2) for c in range(2*K))
            H1[a]=H1.get(a,0)+1; H2[b]=H2.get(b,0)+1
        print('K',K,'N',N,'configs',done,'min_c height G_c (w=1):',sorted(H1.items()),' min_c height U_c (w=2):',sorted(H2.items()),flush=True)
