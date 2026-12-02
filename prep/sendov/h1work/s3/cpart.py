# c-partition test: S = A ⊔ B with A ⊆ U_+(c), B ⊆ U_-(c) (forced for points with a ray in class c),
# both A and B compressible under junction pair J. Which (c,J) work?
import sys, itertools, random
from pysat.solvers import Solver
from cliques import graph
from trisat import check
from halfpart import badtriples
def rayc(K,N,conf,c):
    plus=set(); minus=set()
    for (p,q),d in conf.items():
        for x,dd in ((p,d),(q,(d+K)%(2*K))):
            if dd%K==c: (plus if dd<K else minus).add(x)
    return plus,minus
def cpart_ok(K,N,conf,c,J,bad=None):
    plus,minus=rayc(K,N,conf,c)
    if bad is None: bad=badtriples(K,N,conf,J)
    with Solver(name='cadical195') as s:
        for p in plus: s.add_clause([-(p+1)])   # has (c,+) -> not in A (A must avoid (c,+))
        for p in minus: s.add_clause([p+1])
        for t in bad:
            t=[x+1 for x in t]; s.add_clause(t); s.add_clause([-x for x in t])
        return s.solve()
if __name__=="__main__":
    K=int(sys.argv[1]); Ns=[int(x) for x in sys.argv[2].split(',')]; per=int(sys.argv[3])
    V,adj=graph(K); n=len(V); random.seed(13)
    Jall=list(itertools.combinations(range(K),2))
    for N in Ns:
        done=tries=0; fails=0; kinds={}
        while done<per and tries<20000:
            tries+=1; R=[];P=list(range(n))
            while len(R)<N and P:
                v=random.choice(P); R.append(v); P=[u for u in P if u!=v and (adj[v]>>u)&1]
            if len(R)<N: continue
            conf=check(K,[V[v] for v in R])
            if not conf: continue
            done+=1; good=[]
            for J in Jall:
                bad=badtriples(K,N,conf,J)
                for c in range(K):
                    if cpart_ok(K,N,conf,c,J,bad):
                        rel=tuple(sorted(((J[0]-c)%K,(J[1]-c)%K))); good.append(rel)
            if not good: fails+=1
            for g in set(good): kinds[g]=kinds.get(g,0)+1
        print('K',K,'N',N,'configs',done,'no (c,J) works:',fails,'| J relative to c -> #configs:',sorted(kinds.items(),key=lambda x:-x[1])[:8],flush=True)
