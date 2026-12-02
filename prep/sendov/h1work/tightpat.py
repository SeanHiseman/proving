# Tight-cycle type patterns via layered DP (over-approximated zero hops), on a sampled L(K) configuration.
import sys, itertools, random
from pysat.solvers import Solver
from lmodel import encode
def build(K,N,t):
    K2=2*K; D={}
    for (i,j),a in t.items(): D[i,j]=a; D[j,i]=(a+K)%K2
    ev=[(x,y) for x in range(N) for y in range(N) if x!=y]
    S={e:[] for e in ev}; Z={e:[] for e in ev}
    for p in range(N):
        inc=[(e,0) for e in ev if e[0]==p]+[(e,1) for e in ev if e[1]==p]
        for (u,tu),(v,tv) in itertools.permutations(inc,2):
            d=(D[v]-D[u])%K2
            if d==2 and tu!=tv:
                ch=(D[u]+1)%K2 if tu==0 else (D[u]+1+K)%K2
                S[u].append((v,ch%K,0 if ch<K else 1,p))
            elif d==0 and tu==tv: Z[u].append(v)
    zc={}
    for e in ev:
        seen={e}; st=[e]
        while st:
            x=st.pop()
            for y in Z[x]:
                if y not in seen: seen.add(y); st.append(y)
        zc[e]=seen
    return D,ev,S,zc
def patterns(K,N,t):
    D,ev,S,zc=build(K,N,t)
    pats=set()
    for s in ev:
        layer={(e,()) for e in zc[s]}
        for j in range(K):
            nxt=set()
            for e,pat in layer:
                for v,c,typ,p in S[e]:
                    np=pat+((c,typ),)
                    for w in zc[v]: nxt.add((w,np))
            layer=nxt
            if not layer: break
        for e,pat in layer:
            if e==s: pats.add(tuple(sorted(pat)))
    return pats
if __name__=="__main__":
    K=int(sys.argv[1]); N=int(sys.argv[2]); random.seed(int(sys.argv[3]))
    cl,pool,T=encode(K,N)
    with Solver(name='cadical195',bootstrap_with=cl) as s:
        s.set_phases([v if random.random()<0.5 else -v for v in range(1,pool.top+1)])
        s.solve(); md=set(l for l in s.get_model() if l>0)
    t={(i,j):a for i,j in itertools.combinations(range(N),2) for a in range(K) if T(i,j,a) in md}
    for i in range(N): print(' '.join('.' if j<=i else str(t[i,j]) for j in range(N)))
    P=patterns(K,N,t)
    print('#distinct tight-cycle type patterns',len(P))
    for pat in sorted(P): print('  ',''.join('+-'[typ] for c,typ in pat))
