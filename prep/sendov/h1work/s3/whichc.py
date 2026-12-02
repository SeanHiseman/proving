# Which classes c admit the partition (J={c-1,c}, unforced 2-colouring of bad triples)? Compare with per-class stats.
import sys, random, itertools
from cliques import graph
from trisat import check
from halfpart import badtriples, two_col
from halfstr import straddlers
K=int(sys.argv[1]); N=int(sys.argv[2]); per=int(sys.argv[3]); M=2*K
V,adj=graph(K); n=len(V); random.seed(int(sys.argv[4]) if len(sys.argv)>4 else 53)
done=0
def stats(conf):
    rays={p:set() for p in range(N)}
    for (p,q),d in conf.items(): rays[p].add(d); rays[q].add((d+K)%M)
    ds=[0]*K; use=[0]*K; dots=[0]*K
    for p in range(N):
        cl={d%K for d in rays[p]}
        for c in range(K):
            if c not in cl: dots[c]+=1
            else: use[c]+=1
            # double straddler at c: rays {c-2, c+K, c+2} or antipodal version
            for s in (0,K):
                if {(c-2+s)%M,(c+K+s)%M,(c+2+s)%M}<=rays[p]: ds[c]+=1
    return ds,use,dots
while done<per:
    R=[];P=list(range(n))
    while len(R)<N and P:
        v=random.choice(P); R.append(v); P=[u for u in P if u!=v and (adj[v]>>u)&1]
    if len(R)<N: continue
    conf=check(K,[V[v] for v in R])
    if not conf: continue
    done+=1
    ok=[two_col(N,badtriples(K,N,conf,((c-1)%K,c))) for c in range(K)]
    st=straddlers(K,N,conf); ds,use,dots=stats(conf)
    print('config',done)
    print('   works ',''.join('Y' if o else '.' for o in ok))
    print('   Str   ',st); print('   DS    ',ds); print('   dots  ',dots)
