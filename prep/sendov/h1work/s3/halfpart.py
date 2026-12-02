# Partition version: is there a junction pair J such that the bad-triple hypergraph (under J) is 2-colourable,
# i.e. S splits into two parts each compressible to D(K-2)? Sampled configurations.
import sys, itertools, random
from pysat.solvers import Solver
from cliques import graph, all_cliques
from trisat import check
from half import arc_junctions
def badtriples(K,N,conf,J):
    M=2*K; Js={J[0],J[1],J[0]+K,J[1]+K}; rays={p:[] for p in range(N)}
    for (p,q),d in conf.items(): rays[p].append((d,q)); rays[q].append(((d+K)%M,p))
    bad=set()
    for p in range(N):
        for (d,q),(e,r) in itertools.combinations(rays[p],2):
            a=min((d-e)%M,(e-d)%M)
            if a-len(arc_junctions(d,e,K)&Js)>K-4: bad.add(frozenset((p,q,r)))
    return bad
def two_col(N,bad):
    with Solver(name='cadical195') as s:
        for t in bad:
            t=[x+1 for x in t]; s.add_clause(t); s.add_clause([-x for x in t])
        return s.solve()
if __name__=="__main__":
    K=int(sys.argv[1]); Ns=[int(x) for x in sys.argv[2].split(',')]; per=int(sys.argv[3])
    V,adj=graph(K); n=len(V); random.seed(11)
    for N in Ns:
        done=fail=0; tries=0; cnt=[]
        while done<per and tries<20000:
            tries+=1
            R=[];P=list(range(n))
            while len(R)<N and P:
                v=random.choice(P); R.append(v); P=[u for u in P if u!=v and (adj[v]>>u)&1]
            if len(R)<N: continue
            conf=check(K,[V[v] for v in R])
            if not conf: continue
            done+=1
            good=[J for J in itertools.combinations(range(K),2) if two_col(N,badtriples(K,N,conf,J))]
            cnt.append(len(good))
            if not good: fail+=1
        print('K',K,'N',N,'configs',done,'no 2-colourable J:',fail,'min #good J',min(cnt) if cnt else None,flush=True)
