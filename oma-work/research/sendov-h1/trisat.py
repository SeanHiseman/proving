# For each clique of maximal sparse sets, test whether a D(K) configuration exists with
# A_p ⊆ V_p for all p (directions delta(p,q) in V_p ∩ (V_q + K)), all triangles valid:
# the three edge directions a=δ(p,q), b=δ(q,r), c=δ(r,p) turn consistently: increments
# (b-a,c-b,a-c) mod 2K all in [2,K], or (a-b,b-c,c-a) mod 2K all in [2,K].
import sys, itertools, time
from pysat.formula import IDPool
from pysat.solvers import Solver
from cliques import graph, all_cliques
def tri_ok(a,b,c,K):
    M=2*K
    f=lambda x: 2<=x%M<=K
    return (f(b-a) and f(c-b) and f(a-c)) or (f(a-b) and f(b-c) and f(c-a))
def bits(S,M): return [d for d in range(M) if (S>>d)&1]
def check(K,sets,extra=None):
    M=2*K; N=len(sets); pool=IDPool(); cl=[]
    allowed={}
    for p,q in itertools.combinations(range(N),2):
        Bq={(d+K)%M for d in bits(sets[q],M)}
        al=[d for d in bits(sets[p],M) if d in Bq]
        assert al
        allowed[p,q]=al
        vs=[pool.id((p,q,d)) for d in al]; cl.append(vs)
        for x,y in itertools.combinations(vs,2): cl.append([-x,-y])
    for p,q,r in itertools.combinations(range(N),3):
        for a in allowed[p,q]:
            for b in allowed[q,r]:
                for c2 in allowed[p,r]:
                    if not tri_ok(a,b,(c2+K)%M,K):
                        cl.append([-pool.id((p,q,a)),-pool.id((q,r,b)),-pool.id((p,r,c2))])
    if extra: cl+=extra(pool,allowed)
    with Solver(name='cadical195',bootstrap_with=cl) as s:
        r=s.solve()
        if not r: return None
        m=set(l for l in s.get_model() if l>0)
        return {(p,q):d for (p,q),al in allowed.items() for d in al if pool.id((p,q,d)) in m}
if __name__=="__main__":
    K=int(sys.argv[1]); target=int(sys.argv[2])
    V,adj=graph(K); n=len(V)
    cls=sorted(set(c for c in all_cliques(adj,n,target) if bin(c).count('1')==target))
    print('K',K,'cliques of size',target,':',len(cls),flush=True)
    t0=time.time(); nsat=0
    for idx,c in enumerate(cls):
        sets=[V[i] for i in range(n) if (c>>i)&1]
        r=check(K,sets)
        if r: nsat+=1
        if idx<10 or r: print(idx,'SAT' if r else 'UNSAT',round(time.time()-t0,2),flush=True)
    print('total SAT',nsat,'of',len(cls),round(time.time()-t0,1),'s')
