# Bottom-up greedy 2-colouring along the up-ish order (offsets c-2..c+2) for J={c-1,c}.
# A point is coloured A unless it is the top of a bad triple whose other two points are A; then B (same test).
import sys, random, pickle, itertools
from functools import cmp_to_key
from cliques import graph
from trisat import check
from halfpart import badtriples, two_col
def up_order(K,N,conf,c):
    M=2*K
    dd=lambda p,q: conf[p,q] if (p,q) in conf else (conf[q,p]+K)%M
    off=lambda p,q: (dd(p,q)-c+K)%M-K
    # sort by sweep along c: p before q iff d(p,q) in [c-m, c+m] (half-turn centred at c)
    m=(K-1)//2
    lt=lambda p,q: ((dd(p,q)-(c-m))%M) < K
    return sorted(range(N),key=cmp_to_key(lambda p,q: -1 if lt(p,q) else 1)), dd
def greedy(K,N,conf,c,bad,prefer=0):
    order,dd=up_order(K,N,conf,c); pos={p:i for i,p in enumerate(order)}
    top={}
    for t in bad:
        t=sorted(t,key=lambda x:pos[x]); top.setdefault(t[2],[]).append((t[0],t[1]))
    col={}
    for p in order:
        for choice in (prefer,1-prefer):
            if not any(col.get(a)==choice and col.get(b)==choice for a,b in top.get(p,[])):
                col[p]=choice; break
        else: return None
    return col
K=int(sys.argv[1]); N=int(sys.argv[2]); per=int(sys.argv[3])
if len(sys.argv)>4: cs=pickle.load(open(sys.argv[4],'rb'))[:per]
else:
    V,adj=graph(K); n=len(V); random.seed(73); cs=[]
    while len(cs)<per:
        R=[];P=list(range(n))
        while len(R)<N and P:
            v=random.choice(P); R.append(v); P=[u for u in P if u!=v and (adj[v]>>u)&1]
        if len(R)<N: continue
        cc=check(K,[V[v] for v in R])
        if cc: cs.append(cc)
ok_any=0; ok_part=0; stats=[]
for conf in cs:
    works=[c for c in range(K) if two_col(N,badtriples(K,N,conf,((c-1)%K,c)))]
    g=[c for c in range(K) if greedy(K,N,conf,c,badtriples(K,N,conf,((c-1)%K,c))) is not None]
    ok_part+=bool(works); ok_any+=bool(g); stats.append((len(works),len(g),set(g)<=set(works)))
print('K',K,'N',N,'configs',len(cs),'| partition exists:',ok_part,'| greedy succeeds for some c:',ok_any,'| (#working c, #greedy c) sample',stats[:8],flush=True)
