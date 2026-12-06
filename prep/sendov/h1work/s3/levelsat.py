# Exhaustive test of the LEVEL RULE: for some class c in Z/K (up direction c, J={c-1,c}), let h(p) = longest chain
# ending at p in the poset G_c (p->q iff d(p,q) in {c-1,c,c+1}); colour B iff h in {2,3}, A iff h in {1,4};
# then height(G_c) <= 4 and no bad triple is monochromatic.
# SAT search for a configuration where the rule fails at EVERY c.  UNSAT => rule holds for all configs of this size.
import sys, itertools, time
sys.path.insert(0,'..')
from pysat.solvers import Solver
from lmodel import encode
from half import arc_junctions
K=int(sys.argv[1]); N=int(sys.argv[2]); M=2*K; m=(K-1)//2
cl,pool,T=encode(K,N)
cl.append([T(0,N-1,a) for a in range(m+1)])     # reflection symmetry breaking (as in halfsat.py)
def D(p,q,d):
    if p<q: return T(p,q,d) if d<K else None
    return T(q,p,d-K) if d>=K else None
def dirs(p,q): return [d for d in range(M) if D(p,q,d) is not None]
new=lambda *k: pool.id(k)
fail_c=[]
for c in range(K):
    J=((c-1)%K,c); Jset={J[0],J[1],J[0]+K,J[1]+K}
    bad=lambda d,e: (min((d-e)%M,(e-d)%M)<=K-2) and (min((d-e)%M,(e-d)%M)-len(arc_junctions(d,e,K)&Jset) > K-4)
    up={(c-1)%M,c,(c+1)%M}
    # e[p,q] <-> p->q is a G_c up-edge
    e={}
    for p in range(N):
        for q in range(N):
            if p==q: continue
            lits=[D(p,q,d) for d in up if D(p,q,d) is not None]
            v=new('e',c,p,q); e[p,q]=v
            if not lits: cl.append([-v]); continue
            cl.append([-v]+lits)
            for l in lits: cl.append([v,-l])
    # levels: L[l][p] <-> exists chain of length >= l ending at p
    L={1:{p:None for p in range(N)}}
    for l in range(2,6):
        L[l]={}
        for p in range(N):
            v=new('L',c,l,p); L[l][p]=v; zs=[]
            for q in range(N):
                if q==p: continue
                z=new('z',c,l,q,p); zs.append(z)
                prev=L[l-1][q]
                if prev is None: cl+= [[-z,e[q,p]],[z,-e[q,p]]]
                else: cl+= [[-z,e[q,p]],[-z,prev],[z,-e[q,p],-prev]]
            cl.append([-v]+zs)
            for z in zs: cl.append([v,-z])
    # colour: col[p] true (B) <-> L2 & ~L4
    col={}
    for p in range(N):
        v=new('col',c,p); col[p]=v
        cl+= [[-v,L[2][p]],[-v,-L[4][p]],[v,-L[2][p],L[4][p]]]
    f=new('fail',c); fail_c.append(f)
    witnesses=[L[5][p] for p in range(N)]
    for x,y,z in itertools.combinations(range(N),3):
        for a,(q,r) in ((x,(y,z)),(y,(x,z)),(z,(x,y))):
            pairs=[(d,ee) for d in dirs(a,q) for ee in dirs(a,r) if bad(d,ee)]
            if not pairs: continue
            w=new('w',c,a,q,r)   # w -> (apex a has a bad pair to q,r) and triple monochromatic
            # w -> OR over bad (d,e) of D(a,q,d)&D(a,r,e): use: w -> for each non-bad (d,e): not(both)
            for d in dirs(a,q):
                for ee in dirs(a,r):
                    if not bad(d,ee): cl.append([-w,-D(a,q,d),-D(a,r,ee)])
            # monochromatic
            cl+= [[-w,-col[a],col[q]],[-w,col[a],-col[q]],[-w,-col[a],col[r]],[-w,col[a],-col[r]]]
            witnesses.append(w)
    cl.append([-f]+witnesses)
cl+= [[f] for f in fail_c]
t0=time.time()
with Solver(name='cadical195',bootstrap_with=cl) as S: r=S.solve()
print('K',K,'N',N,'LEVEL RULE FAILS at every c for some config (counterexample)' if r else 'LEVEL RULE HOLDS for all configs (UNSAT)',round(time.time()-t0,1),'s vars',pool.top,'clauses',len(cl),flush=True)
