# For configs S: for each class c and sign s, U_s(c) = {p : p has no ray at (c,s)} (U_+ ∪ U_- = S, and
# U_s(c) has no class-c edges). Test: is U_s(c) compressible under J={c-1,c}? largest compressible subset?
import sys, itertools, random
from pysat.formula import WCNF
from pysat.examples.rc2 import RC2
from cliques import graph
from trisat import check
from halfpart import badtriples
def maxT(N,bad,allowed):
    w=WCNF()
    for t in bad:
        if all(x in allowed for x in t): w.append([-(x+1) for x in t])
    for i in allowed: w.append([i+1],weight=1)
    with RC2(w) as rc: m=rc.compute(); return sum(1 for l in m if 0<l<=N and (l-1) in allowed)
def U(K,N,conf,c,s):
    has=set()
    for (p,q),d in conf.items():
        for x,dd in ((p,d),(q,(d+K)%(2*K))):
            if dd%K==c and (dd<K)==(s>0): has.add(x)
    return set(range(N))-has
if __name__=="__main__":
    K=int(sys.argv[1]); Ns=[int(x) for x in sys.argv[2].split(',')]; per=int(sys.argv[3])
    V,adj=graph(K); n=len(V); random.seed(7)
    for N in Ns:
        done=tries=0; stats={'Ucomp':0,'Uhalf':0,'best_ratio':1.0}
        while done<per and tries<20000:
            tries+=1; R=[];P=list(range(n))
            while len(R)<N and P:
                v=random.choice(P); R.append(v); P=[u for u in P if u!=v and (adj[v]>>u)&1]
            if len(R)<N: continue
            conf=check(K,[V[v] for v in R])
            if not conf: continue
            done+=1; best=0; anycomp=False
            for c in range(K):
                bad=badtriples(K,N,conf,((c-1)%K,c))
                for s in (1,-1):
                    u=U(K,N,conf,c,s); m=maxT(N,bad,u); best=max(best,m)
                    if m==len(u) and 2*m>=N: anycomp=True
            stats['Ucomp']+=anycomp; stats['Uhalf']+=(2*best>=N); stats['best_ratio']=min(stats['best_ratio'],best/N)
        print('K',K,'N',N,'configs',done,'some U_s(c) fully compressible & >=N/2:',stats['Ucomp'],
              '| best compressible subset of some U >= N/2:',stats['Uhalf'],'| worst ratio',round(stats['best_ratio'],3),flush=True)
