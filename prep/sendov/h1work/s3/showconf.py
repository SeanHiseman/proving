# Get a D(K) configuration with N points (restricted to a given clique) and print actual words.
import sys, itertools, random
from cliques import graph, all_cliques
from trisat import check, bits
def words(K,N,conf):
    M=2*K; A=[set() for _ in range(N)]
    for (p,q),d in conf.items(): A[p].add(d); A[q].add((d+K)%M)
    W=[]
    for p in range(N):
        s=''
        for c in range(K): s+='+' if c in A[p] else ('-' if c+K in A[p] else '.')
        W.append(s)
    return A,W
def ds(K,A,c):
    M=2*K
    return [p for p in range(len(A)) if {(c-2)%M,(c+K)%M,(c+2)%M}<=A[p] or {(c-2+K)%M,c%M,(c+2+K)%M}<=A[p]]
def strad(K,A,c):
    M=2*K
    return [p for p in range(len(A)) if not ({c%M,(c+K)%M}&A[p]) and ({(c-1)%M,(c+1+K)%M}<=A[p] or {(c-1+K)%M,(c+1)%M}<=A[p])]
if __name__=="__main__":
    K=int(sys.argv[1]); N=int(sys.argv[2]); which=int(sys.argv[3]) if len(sys.argv)>3 else 0
    V,adj=graph(K); n=len(V)
    cls=sorted(set(c for c in all_cliques(adj,n,N) if bin(c).count('1')==N))
    random.seed(which); random.shuffle(cls)
    for c in cls:
        sets=[V[i] for i in range(n) if (c>>i)&1]
        conf=check(K,sets)
        if conf: break
    A,W=words(K,N,conf)
    for p in range(N): print(p,W[p])
    print('DS per class',[len(ds(K,A,c)) for c in range(K)])
    print('Str per class',[len(strad(K,A,c)) for c in range(K)])
