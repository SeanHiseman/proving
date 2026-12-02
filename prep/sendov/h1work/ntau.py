# test N + tau <= 3*2^(m-1) with tau = min hitting set of tight cycles (over-approx: straddle + zero hops both ways)
import sys, itertools, random
from pysat.solvers import Solver
from lmodel import encode
def tight_free(K,D,alive):
    K2=2*K; pts=sorted(alive)
    ev=[(x,y) for x in pts for y in pts if x!=y]
    adj={e:[] for e in ev}; strad=[]
    for p in pts:
        inc=[(e,0) for e in ev if e[0]==p]+[(e,1) for e in ev if e[1]==p]
        for (u,tu),(v,tv) in itertools.permutations(inc,2):
            d=(D[v]-D[u])%K2
            if d==2 and tu!=tv: adj[u].append(v); strad.append((u,v))
            elif d==0 and tu==tv: adj[u].append(v)
    cache={}
    def reach(a):
        if a in cache: return cache[a]
        seen={a}; st=[a]
        while st:
            x=st.pop()
            for y in adj[x]:
                if y not in seen: seen.add(y); st.append(y)
        cache[a]=seen; return seen
    return not any(u in reach(v) for u,v in strad)
def tau(K,D,N):
    for r in range(N+1):
        for X in itertools.combinations(range(N),r):
            if tight_free(K,D,set(range(N))-set(X)): return r
K=int(sys.argv[1]); N=int(sys.argv[2]); trials=int(sys.argv[3]); random.seed(int(sys.argv[4]))
m=(K-1)//2; cap=3*2**(m-1)
cl,pool,T=encode(K,N)
from collections import Counter
cnt=Counter(); viol=0
for tr in range(trials):
    with Solver(name='cadical195',bootstrap_with=cl) as s:
        s.set_phases([v if random.random()<0.5 else -v for v in range(1,pool.top+1)])
        s.solve(); md=set(l for l in s.get_model() if l>0)
    t={(i,j):a for i,j in itertools.combinations(range(N),2) for a in range(K) if T(i,j,a) in md}
    D={}
    for (i,j),a in t.items(): D[i,j]=a; D[j,i]=(a+K)%(2*K)
    tt=tau(K,D,N); cnt[tt]+=1
    if N+tt>cap: viol+=1
print('K',K,'N',N,'tau distribution',dict(cnt),'violations of N+tau<=',cap,':',viol)
