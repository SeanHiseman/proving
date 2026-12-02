# Lemma P test: does a D(K) configuration contain tight cycles of both tick parities?
# events at point p: (p,a) type 0 at tick delta(p,a); (a,p) type 1 at tick delta(p,a)+K.
# tight graph edges at a point p: straddle hop u->v with tick(v)-tick(u)=2 (mod 2K), opposite types;
# zero hop u->v same tick same type (both directions, over-approximation).
import sys, itertools, random
from pysat.solvers import Solver
from lmodel import encode
def circ_from_linear(K,t,N):
    D={}
    for (i,j),a in t.items(): D[i,j]=a; D[j,i]=(a+K)%(2*K)
    return D
def tight_parities(K,D,N):
    K2=2*K
    # event id: ordered pair (x,y); tick = D[x,y]; incident to x (type0) and y (type1)
    ev=[(x,y) for x in range(N) for y in range(N) if x!=y]
    tick={e:D[e] for e in ev}
    adj={e:[] for e in ev}; strad={e:[] for e in ev}
    for p in range(N):
        inc=[(e,0) for e in ev if e[0]==p]+[(e,1) for e in ev if e[1]==p]
        for (u,tu),(v,tv) in itertools.permutations(inc,2):
            d=(tick[v]-tick[u])%K2
            if d==2 and tu!=tv: adj[u].append(v); strad[u].append(v)
            elif d==0 and tu==tv: adj[u].append(v)
    res=set()
    for par in (0,1):
        nodes=[e for e in ev if tick[e]%2==par]
        S=set(nodes)
        # find cycle containing a straddle edge: for each straddle edge u->v, is u reachable from v?
        found=False
        for u in nodes:
            for v in strad[u]:
                # BFS from v to u
                seen={v}; st=[v]
                while st and not found:
                    x=st.pop()
                    if x==u: found=True; break
                    for y in adj[x]:
                        if y in S and y not in seen: seen.add(y); st.append(y)
                if found: break
            if found: break
        if found: res.add(par)
    return res
if __name__=="__main__":
    K=int(sys.argv[1]); N=int(sys.argv[2]); trials=int(sys.argv[3]); random.seed(int(sys.argv[4]) if len(sys.argv)>4 else 0)
    cl,pool,T=encode(K,N)
    stats={}
    for tr in range(trials):
        with Solver(name='cadical195',bootstrap_with=cl) as s:
            s.set_phases([v if random.random()<0.5 else -v for v in range(1,pool.top+1)])
            if not s.solve(): print('UNSAT'); break
            md=set(l for l in s.get_model() if l>0)
        t={(i,j):a for i,j in itertools.combinations(range(N),2) for a in range(K) if T(i,j,a) in md}
        r=tuple(sorted(tight_parities(K,circ_from_linear(K,t,N),N)))
        stats[r]=stats.get(r,0)+1
    print('K',K,'N',N,stats)
