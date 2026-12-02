# Sample many D(K) configurations of size N and test Lemma B / Lemma S.
import sys, itertools, random, time
from pysat.solvers import Solver
from satmodel import encode

def decode(model,pool,K,N):
    m=set(l for l in model if l>0); D={}
    for p,q in itertools.combinations(range(N),2):
        for d in range(2*K):
            if pool.id(('x',p,q,d)) in m: D[p,q]=d; D[q,p]=(d+K)%(2*K)
    return D

def lemmaB(K,D,N):
    K2=2*K; good=[]
    for c in range(K):
        blk={c%K,(c+1)%K}
        edges=[(p,q) for p,q in itertools.combinations(range(N),2) if D[p,q]%K in blk]
        tris=[]
        for p in range(N):
            for x in range(N):
                if x==p: continue
                for y in range(N):
                    if y==p or y==x: continue
                    if (D[p,x]==(c-1)%K2 and D[p,y]==(c+2+K)%K2) or (D[p,x]==(c-1+K)%K2 and D[p,y]==(c+2)%K2):
                        tris.append((p,x,y))
        with Solver(name='minisat22') as s:
            for p,q in edges: s.add_clause([p+1,q+1]); s.add_clause([-(p+1),-(q+1)])
            for p,x,y in tris:
                s.add_clause([p+1,x+1,y+1]); s.add_clause([-(p+1),-(x+1),-(y+1)])
            if s.solve(): good.append(c)
    return good

def lemmaS(K,D,N):
    K2=2*K; R={p:set(D[p,q] for q in range(N) if q!=p) for p in range(N)}
    res=[]
    for c in range(K):
        sp=sum(1 for p in range(N) if (c-1)%K2 in R[p] and (c+1+K)%K2 in R[p])
        sm=sum(1 for p in range(N) if (c-1+K)%K2 in R[p] and (c+1)%K2 in R[p])
        res.append((sp,sm))
    return res

if __name__=="__main__":
    K=int(sys.argv[1]); N=int(sys.argv[2]); trials=int(sys.argv[3])
    m_=(K-1)//2
    cl,pool=encode(K,N,sort0=False)
    nvars=pool.top
    failsB=0; failsS=0
    for t in range(trials):
        with Solver(name='cadical195',bootstrap_with=cl) as s:
            ph=[v if random.random()<0.5 else -v for v in range(1,nvars+1)]
            try: s.set_phases(ph)
            except Exception: pass
            # random assumption to diversify
            p,q=random.sample(range(N),2); d=random.randrange(2*K)
            if not s.solve(assumptions=[pool.id(('x',min(p,q),max(p,q),d))]):
                continue
            D=decode(s.get_model(),pool,K,N)
        g=lemmaB(K,D,N)
        st=lemmaS(K,D,N)
        minS=min(a+b for a,b in st)
        if not g: failsB+=1; print("LemmaB FAIL",D if N<=8 else '')
        if K%2==1 and minS>2**(m_-2): failsS+=1; print("LemmaS FAIL",st)
    print("K",K,"N",N,"trials",trials,"failsB",failsB,"failsS",failsS)
