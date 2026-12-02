# Precompute all triangle-unrealizable triples of maximal sparse words (pairwise separated) for given K.
import sys, time, itertools, pickle
from cliques import graph
from trisat import tri_ok
K=int(sys.argv[1]); M=2*K
V,adj=graph(K); n=len(V)
t0=time.time()
al={}
for u in range(n):
    for v in range(n):
        if u!=v and (adj[u]>>v)&1:
            al[u,v]=[d for d in range(M) if (V[u]>>d)&1 and (V[v]>>((d+K)%M))&1]
okt=[[[tri_ok(a,b,c,K) for c in range(M)] for b in range(M)] for a in range(M)]
nb=[[v for v in range(n) if (adj[u]>>v)&1] for u in range(n)]
edges=sum(len(x) for x in nb)//2
print('K',K,'n',n,'edges',edges,'density',round(2*edges/(n*(n-1)),3),flush=True)
bad=[]; tri=0
for u in range(n):
    for v in nb[u]:
        if v<=u: continue
        common=[w for w in nb[u] if w>v and (adj[v]>>w)&1]
        A=al[u,v]
        for w in common:
            tri+=1
            B=al[v,w]; C=al[u,w]
            if not any(okt[a][b][(c+K)%M] for a in A for b in B for c in C): bad.append((u,v,w))
print('triangles',tri,'unrealizable',len(bad),round(time.time()-t0,1),'s',flush=True)
pickle.dump(bad,open('badtri_%d.pkl'%K,'wb'))
