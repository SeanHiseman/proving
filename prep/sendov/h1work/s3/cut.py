# Cut partition: a down-set D of the up-ish relation (directions c-w..c+w) with D and S\D both compressible (J={c-1,c}).
import sys, random
from pysat.solvers import Solver
from cliques import graph
from trisat import check
from halfpart import badtriples
def cut_ok(K,N,conf,c,w,bad):
    M=2*K
    with Solver(name='cadical195') as s:
        for (p,q),d in conf.items():
            for a,b,dd in ((p,q,d),(q,p,(d+K)%M)):
                o=(dd-c+K)%M-K
                if -w<=o<=w: s.add_clause([-(b+1),a+1])   # b above a: b in D -> a in D
        for t in bad:
            t=[y+1 for y in t]; s.add_clause(t); s.add_clause([-y for y in t])
        return s.solve()
if __name__=="__main__":
    K=int(sys.argv[1]); Ns=[int(x) for x in sys.argv[2].split(',')]; per=int(sys.argv[3])
    V,adj=graph(K); n=len(V); random.seed(41)
    for N in Ns:
        done=tries=0; res={1:0,2:0}; cnt={1:[],2:[]}
        while done<per and tries<200000:
            tries+=1; R=[];P=list(range(n))
            while len(R)<N and P:
                v=random.choice(P); R.append(v); P=[u for u in P if u!=v and (adj[v]>>u)&1]
            if len(R)<N: continue
            conf=check(K,[V[v] for v in R])
            if not conf: continue
            done+=1
            for w in (1,2):
                k=sum(cut_ok(K,N,conf,c,w,badtriples(K,N,conf,((c-1)%K,c%K))) for c in range(K))
                cnt[w].append(k); res[w]+=(k>0)
        print('K',K,'N',N,'configs',done,'| some c has a G_c-cut (w=1):',res[1],'min #c',min(cnt[1]),'| U_c-cut (w=2):',res[2],'min #c',min(cnt[2]),flush=True)
