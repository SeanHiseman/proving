# Test universal colouring rules f(h_below, h_above) in the G_c poset (offsets -1..1), J={c-1,c}.
import sys, random, pickle
from cliques import graph
from trisat import check
from halfpart import badtriples
from hcol import heights
rules={
 'hb_odd':      lambda a,b: a%2,
 'ha_odd':      lambda a,b: b%2,
 'a+b_odd':     lambda a,b: (a+b)%2,
 'hb>=2':       lambda a,b: int(a>=2),
 'ha>=2':       lambda a,b: int(b>=2),
 'hb>ha':       lambda a,b: int(a>b),
 'hb>=ha':      lambda a,b: int(a>=b),
 'hb in{2,3}':  lambda a,b: int(a in (2,3)),
 'floor((a-1)/2)%2': lambda a,b: ((a-1)//2)%2,
 'a<=b? a%2 : 1-b%2': lambda a,b: a%2 if a<=b else 1-(b%2),
}
def ok(N,bad,col): return all(len({col[x] for x in t})>1 for t in bad)
K=int(sys.argv[1]); N=int(sys.argv[2]); per=int(sys.argv[3])
if len(sys.argv)>4: cs=pickle.load(open(sys.argv[4],'rb'))[:per]
else:
    V,adj=graph(K); n=len(V); random.seed(83); cs=[]
    while len(cs)<per:
        R=[];P=list(range(n))
        while len(R)<N and P:
            v=random.choice(P); R.append(v); P=[u for u in P if u!=v and (adj[v]>>u)&1]
        if len(R)<N: continue
        cc=check(K,[V[v] for v in R])
        if cc: cs.append(cc)
score={r:0 for r in rules}; maxh=0
for conf in cs:
    good={r:False for r in rules}
    for c in range(K):
        bad=badtriples(K,N,conf,((c-1)%K,c)); pr=heights(K,N,conf,c,1)
        maxh=max(maxh,max(a for a,b in pr.values()))
        for r,f in rules.items():
            if not good[r] and ok(N,bad,{p:f(*pr[p]) for p in range(N)}): good[r]=True
    for r in rules: score[r]+=good[r]
print('K',K,'N',N,'configs',len(cs),'max G-height',maxh,'| rule -> #configs where it works for some c:',score,flush=True)
