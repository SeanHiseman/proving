# Half Lemma test: for a D(K) configuration S, the largest T ⊆ S compressible to D(K-2) by contracting two
# junctions (J1,J2) in Z/K (junction j sits between classes j and j+1; contracting it merges them).
# Rays at p: directions d. For two rays d,e at p with angle a=cyclic dist (<=K-2), let jin = number of
# contracted junctions strictly inside the shorter arc (junction j inside iff both j and j+1 directions,
# taken mod K as lines, lie on the arc... computed on Z/2K). New angle a - jin must be <= K-4.
import sys, itertools, random
from pysat.formula import WCNF
from pysat.examples.rc2 import RC2
from cliques import graph, all_cliques
from trisat import check
def arc_junctions(d,e,K):
    # junction positions (in Z/2K, junction x = between directions x and x+1) strictly inside shorter arc d..e
    M=2*K; f=(e-d)%M
    if f<=K: start,L=d,f
    else: start,L=e,M-f
    return {(start+i)%M for i in range(L)}   # junctions start..start+L-1
def best_T(K,N,delta):
    M=2*K; rays={p:[] for p in range(N)}
    for (p,q),d in delta.items(): rays[p].append((d,q)); rays[q].append(((d+K)%M,p))
    best=(0,None)
    for J1,J2 in itertools.combinations(range(K),2):
        Js={J1,J2,J1+K,J2+K}
        bad=[]
        for p in range(N):
            for (d,q),(e,r) in itertools.combinations(rays[p],2):
                a=min((d-e)%M,(e-d)%M)
                jin=len(arc_junctions(d,e,K)&Js)
                if a-jin>K-4: bad.append((p,q,r))
        w=WCNF()
        for p,q,r in set(bad): w.append([-(p+1),-(q+1),-(r+1)])
        for i in range(N): w.append([i+1],weight=1)
        with RC2(w) as rc: mdl=rc.compute(); v=sum(1 for l in mdl if l>0 and l<=N)
        if v>best[0]: best=(v,(J1,J2))
    return best
if __name__=="__main__":
    K=int(sys.argv[1]); Ns=[int(x) for x in sys.argv[2].split(',')]; per=int(sys.argv[3])
    V,adj=graph(K); n=len(V); random.seed(3)
    for N in Ns:
        cls=list(set(c for c in all_cliques(adj,n,N) if bin(c).count('1')==N)) if N>=K+6 else None
        worst=1.0; done=0; tries=0
        while done<per and tries<5000:
            tries+=1
            if cls: c=random.choice(cls); sets=[V[i] for i in range(n) if (c>>i)&1]
            else:
                R=[];P=list(range(n))
                while len(R)<N and P:
                    v=random.choice(P); R.append(v); P=[u for u in P if u!=v and (adj[v]>>u)&1]
                if len(R)<N: continue
                sets=[V[v] for v in R]
            conf=check(K,sets)
            if not conf: continue
            v,J=best_T(K,N,conf); done+=1; worst=min(worst,v/N)
            if v*2<N: print('  HALF LEMMA FAILS: K',K,'N',N,'best',v,J,flush=True)
        print('K',K,'N',N,'configs',done,'worst ratio |T|/N',round(worst,3),flush=True)
