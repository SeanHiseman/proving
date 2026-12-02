# Does the class c with the fewest bad triples (J={c-1,c}) always admit the partition?
import sys, random, pickle
from cliques import graph
from trisat import check
from halfpart import badtriples, two_col
def test(K,N,conf):
    B={c:badtriples(K,N,conf,((c-1)%K,c)) for c in range(K)}
    mn=min(len(b) for b in B.values())
    return all(two_col(N,B[c]) for c in range(K) if len(B[c])==mn), any(two_col(N,B[c]) for c in range(K)), mn
K=int(sys.argv[1]); N=int(sys.argv[2]); per=int(sys.argv[3])
if len(sys.argv)>4:
    cs=pickle.load(open(sys.argv[4],'rb'))
else:
    V,adj=graph(K); n=len(V); random.seed(61); cs=[]
    while len(cs)<per:
        R=[];P=list(range(n))
        while len(R)<N and P:
            v=random.choice(P); R.append(v); P=[u for u in P if u!=v and (adj[v]>>u)&1]
        if len(R)<N: continue
        c=check(K,[V[v] for v in R])
        if c: cs.append(c)
fails=0
for conf in cs:
    a,b,mn=test(K,N,conf)
    if not a: fails+=1
print('K',K,'N',N,'configs',len(cs),'min-bad-triple class fails:',fails,flush=True)
