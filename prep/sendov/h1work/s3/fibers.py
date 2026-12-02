# Fiber sizes for window W_c (2j+1 classes centred at c) in sampled D(K) configurations.
import sys, itertools, random
from cliques import graph, all_cliques
from trisat import check
from showconf import words
def fibers(K,A,c,j):
    m=(K-1)//2; M=2*K; nb=m-j
    buckets=[((c+j+1+2*i)%K,(c+j+2+2*i)%K) for i in range(nb)]
    res=[]
    for x in itertools.product((0,1),repeat=nb):
        F=[]
        for p in range(len(A)):
            ok=True
            for i,(a,b) in enumerate(buckets):
                plus={a,b}&A[p]; minus={(a+K)%M,(b+K)%M}&A[p]
                if (x[i]==0 and minus) or (x[i]==1 and plus): ok=False;break
            if ok: F.append(p)
        res.append(len(F))
    return res
if __name__=="__main__":
    K=int(sys.argv[1]); N=int(sys.argv[2]); j=int(sys.argv[3]); samples=int(sys.argv[4])
    V,adj=graph(K); n=len(V)
    cls=sorted(set(c for c in all_cliques(adj,n,N) if bin(c).count('1')==N))
    random.seed(1); random.shuffle(cls); got=0
    L={(9,2):5,(9,3):10,(11,2):5,(11,3):10,(11,4):20}[(K,j)]
    for cq in cls:
        sets=[V[i] for i in range(n) if (cq>>i)&1]
        conf=check(K,sets)
        if not conf: continue
        A,W=words(K,N,conf)
        prof=[max(fibers(K,A,c,j)) for c in range(K)]
        print('max fiber per class',prof,' classes with all fibers <=',L,':',[c for c in range(K) if prof[c]<=L])
        got+=1
        if got>=samples: break
