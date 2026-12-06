# Can a valid colouring (J={c-1,c}) be chosen as a function of height profiles in the up-ish poset?
# profiles: G (offsets -1..1) and U (offsets -2..2): (h_below, h_above). Test all 2-colourings of profile values.
import sys, random, pickle, itertools
from cliques import graph
from trisat import check
from halfpart import badtriples, two_col
from pysat.solvers import Solver
def heights(K,N,conf,c,w):
    M=2*K; succ={p:set() for p in range(N)}; pred={p:set() for p in range(N)}
    for (p,q),d in conf.items():
        for a,b,dd in ((p,q,d),(q,p,(d+K)%M)):
            o=(dd-c+K)%M-K
            if -w<=o<=w: succ[a].add(b); pred[b].add(a)
    hb={}; ha={}
    def HB(p):
        if p not in hb: hb[p]=1+max([HB(q) for q in pred[p]],default=0)
        return hb[p]
    def HA(p):
        if p not in ha: ha[p]=1+max([HA(q) for q in succ[p]],default=0)
        return ha[p]
    return {p:(HB(p),HA(p)) for p in range(N)}
def profile_colourable(N,bad,prof):
    vals=sorted(set(prof.values())); vid={v:i+1 for i,v in enumerate(vals)}
    with Solver(name='cadical195') as s:
        for t in bad:
            lits=sorted(set(vid[prof[x]] for x in t))
            if len(lits)==1: return False
            s.add_clause(lits); s.add_clause([-l for l in lits])
        return s.solve()
if __name__=="__main__":
    K=int(sys.argv[1]); N=int(sys.argv[2]); per=int(sys.argv[3])
    if len(sys.argv)>4: cs=pickle.load(open(sys.argv[4],'rb'))[:per]
    else:
        V,adj=graph(K); n=len(V); random.seed(79); cs=[]
        while len(cs)<per:
            R=[];P=list(range(n))
            while len(R)<N and P:
                v=random.choice(P); R.append(v); P=[u for u in P if u!=v and (adj[v]>>u)&1]
            if len(R)<N: continue
            cc=check(K,[V[v] for v in R])
            if cc: cs.append(cc)
        res={"G":0,'U':0,'GU':0}
    for conf in cs:
        okG=okU=okGU=False
        for c in range(K):
            bad=badtriples(K,N,conf,((c-1)%K,c))
            if not two_col(N,bad): continue
            pG=heights(K,N,conf,c,1); pU=heights(K,N,conf,c,2)
            okG|=profile_colourable(N,bad,pG); okU|=profile_colourable(N,bad,pU)
            okGU|=profile_colourable(N,bad,{p:(pG[p],pU[p]) for p in range(N)})
        res['G']+=okG; res['U']+=okU; res['GU']+=okGU
    print('K',K,'N',N,'configs',len(cs),'| colouring as function of G-profile:',res['G'],'U-profile:',res['U'],'both:',res['GU'],flush=True)
