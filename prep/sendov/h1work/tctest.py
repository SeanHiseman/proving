# Lemma TC (over-approximated discrete version): exists class c such that all tight-cycle straddle hops at class c have the same type.
import sys, itertools, random
from pysat.solvers import Solver
from lmodel import encode
def tc_classes(K,t,N):
    K2=2*K
    D={}
    for (i,j),a in t.items(): D[i,j]=a; D[j,i]=(a+K)%K2
    ev=[(x,y) for x in range(N) for y in range(N) if x!=y]
    adj={e:[] for e in ev}; strad=[]
    for p in range(N):
        inc=[(e,0) for e in ev if e[0]==p]+[(e,1) for e in ev if e[1]==p]
        for (u,tu),(v,tv) in itertools.permutations(inc,2):
            d=(D[v]-D[u])%K2
            if d==2 and tu!=tv: adj[u].append(v); strad.append((u,v,p))
            elif d==0 and tu==tv: adj[u].append(v)
    # reachability via BFS per start (cache)
    cache={}
    def reach_set(a):
        if a in cache: return cache[a]
        seen={a}; st=[a]
        while st:
            x=st.pop()
            for y in adj[x]:
                if y not in seen: seen.add(y); st.append(y)
        cache[a]=seen; return seen
    used={}
    for u,v,p in strad:
        if u not in reach_set(v): continue
        ray=lambda e: D[e] if e[0]==p else (D[e]+K)%K2
        r1,r2=ray(u),ray(v)
        for ch in range(K2):
            if {r1,r2}=={(ch-1)%K2,(ch+1+K)%K2}: break
        used.setdefault(ch%K,set()).add(0 if ch<K else 1)
    return used
if __name__=="__main__":
    K=int(sys.argv[1]); N=int(sys.argv[2]); trials=int(sys.argv[3]); random.seed(int(sys.argv[4]) if len(sys.argv)>4 else 0)
    cl,pool,T=encode(K,N); ok=0; tot=0; notight=0
    for tr in range(trials):
        with Solver(name='cadical195',bootstrap_with=cl) as s:
            s.set_phases([v if random.random()<0.5 else -v for v in range(1,pool.top+1)])
            if not s.solve(): print('UNSAT'); break
            md=set(l for l in s.get_model() if l>0)
        t={(i,j):a for i,j in itertools.combinations(range(N),2) for a in range(K) if T(i,j,a) in md}
        u=tc_classes(K,t,N); tot+=1
        if not u: notight+=1; ok+=1; continue
        if any(len(u.get(c,set()))<=1 for c in range(K)): ok+=1
        else: print('TC fails:',{c:sorted(v) for c,v in u.items()})
    print('K',K,'N',N,'TC holds',ok,'of',tot,'(no tight cycles:',notight,')')
