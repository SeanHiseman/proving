# Canonical-class test for Lemma DS: at c* = argmin_c |Str_c|, is |DS_c*| <= 1?  Also print Str/DS vectors on failure.
import sys, random, pickle
from cliques import graph
from trisat import check
from halfstr import straddlers
from whichc_stats import stats
def run(K,N,cs):
    bad=0; worst=0
    for conf in cs:
        St=straddlers(K,N,conf); ds,_,_=stats(K,N,conf); mn=min(St)
        v=max(ds[c] for c in range(K) if St[c]==mn)   # worst over ties
        worst=max(worst,v)
        if v>1:
            bad+=1
            if bad<=2: print('   fail: Str',St,'DS',ds,flush=True)
    print('K',K,'N',N,'configs',len(cs),'min-Str class has DS>1 in',bad,'| worst DS there',worst,flush=True)
K=int(sys.argv[1]); N=int(sys.argv[2]); per=int(sys.argv[3])
if len(sys.argv)>4: cs=pickle.load(open(sys.argv[4],'rb'))
else:
    V,adj=graph(K); n=len(V); random.seed(71); cs=[]
    while len(cs)<per:
        R=[];P=list(range(n))
        while len(R)<N and P:
            v=random.choice(P); R.append(v); P=[u for u in P if u!=v and (adj[v]>>u)&1]
        if len(R)<N: continue
        c=check(K,[V[v] for v in R])
        if c: cs.append(c)
run(K,N,cs)
