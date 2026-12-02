# Exhaustive search (discrete circular model) for a TC violation using pure tight cycles:
# for every class c and bend b, a closed walk of K straddle hops (even ticks) whose class-c hop has bend b.
import sys, itertools, time
from pysat.solvers import Solver
from pysat.formula import IDPool
from satmodel import encode
K=int(sys.argv[1]); N=int(sys.argv[2]); K2=2*K
cl,pool=encode(K,N)   # pool already has x vars
def lit(p,q,d):
    d%=K2
    if p<q: return pool.id(('x',p,q,d))
    return pool.id(('x',q,p,(d+K)%K2))
EV=[(x,y) for x in range(N) for y in range(N) if x!=y]
CLS=[int(v) for v in sys.argv[3].split(",")] if len(sys.argv)>3 else list(range(K))
for c in CLS:
    for b in (0,1):
        tau0=(c-1)%K2 if (c-1)%2==0 else (c-1+K)%K2   # even representative of c-1 mod K
        if tau0%2: tau0=(tau0+K)%K2
        assert tau0%2==0 and (tau0+1)%K==c%K
        # required pivot status at hop 0: chat = tau0+1 (first) or tau0+1+K (second); b=0 means chat in [0,K) i.e. chat==c
        first_gives=(tau0+1)%K2
        need_first = ((first_gives<K) == (b==0))
        X={(i,e):pool.id(('X',c,b,i,e)) for i in range(K) for e in EV}
        P={(i,p):pool.id(('P',c,b,i,p)) for i in range(K) for p in range(N)}
        for i in range(K):
            xs=[X[i,e] for e in EV]; cl.append(xs)
            for a_,b_ in itertools.combinations(xs,2): cl.append([-a_,-b_])
            ps=[P[i,p] for p in range(N)]; cl.append(ps)
            for a_,b_ in itertools.combinations(ps,2): cl.append([-a_,-b_])
            tick=(tau0+2*i)%K2
            j=(i+1)%K
            for (x,y) in EV:
                e=(x,y)
                cl.append([-X[i,e],lit(x,y,tick)])
                cl.append([-X[i,e],P[i,x],P[i,y]])
                cl.append([-X[i,e],-P[i,x]]+[X[j,(z,x)] for z in range(N) if z!=x])
                cl.append([-X[i,e],-P[i,y]]+[X[j,(y,z)] for z in range(N) if z!=y])
                if i==0:
                    cl.append([-X[0,e],P[0,x] if need_first else P[0,y]])
t0=time.time()
with Solver(name='cadical195',bootstrap_with=cl) as s:
    r=s.solve(); print(K,N,'TC VIOLATION (pure cycles)' if r else 'no violation with pure cycles',round(time.time()-t0,1),flush=True)
