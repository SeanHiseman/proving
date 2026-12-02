# Lemma DS check via cliques: for every `target`-clique of maximal sparse sets, is there a D(K)
# configuration (directions within the sets) with >= need double straddlers at EVERY class?
# DS at class c: rays at {c-2, c+K, c+2} or {c-2+K, c, c+2+K}.
import sys, itertools, time
from pysat.card import CardEnc, EncType
from cliques import graph, all_cliques
from trisat import check
K=int(sys.argv[1]); target=int(sys.argv[2]); need=int(sys.argv[3]); M=2*K
V,adj=graph(K); n=len(V)
cls=sorted(set(c for c in all_cliques(adj,n,target) if bin(c).count('1')==target))
print('cliques',len(cls),flush=True)
def extra_for(N):
    def extra(pool,allowed):
        cl=[]
        R={}
        for p in range(N):
            for d in range(M):
                ls=[pool.id((p,q,d)) for q in range(p+1,N) if d in allowed[p,q]]
                ls+=[pool.id((q,p,(d+K)%M)) for q in range(p) if (d+K)%M in allowed[q,p]]
                r=pool.id(('r',p,d)); R[p,d]=r
                cl.append([-r]+ls)
                for l in ls: cl.append([r,-l])
        for c in range(K):
            zs=[]
            for p in range(N):
                for dirs in (((c-2)%M,(c+K)%M,(c+2)%M),((c-2+K)%M,c%M,(c+2+K)%M)):
                    z=pool.id(('ds',c,p,dirs)); zs.append(z)
                    for d in dirs: cl.append([-z,R[p,d]])
            cl+=CardEnc.atleast(zs,bound=need,vpool=pool,encoding=EncType.seqcounter).clauses
        return cl
    return extra
t0=time.time(); bad=0
for idx,c in enumerate(cls):
    sets=[V[i] for i in range(n) if (c>>i)&1]
    r=check(K,sets,extra_for(len(sets)))
    if r: bad+=1; print('COUNTEREXAMPLE clique',idx,flush=True)
print('K',K,'N',target,'need',need,'violations',bad,'of',len(cls),round(time.time()-t0,1),'s')
