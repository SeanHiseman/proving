# Exhaustive CEGAR test of (a) at class c=m (WLOG by rotation): no configuration whose bad-triple hypergraph at c
# is pentagon-free but not 2-colourable.  Linear model with cut 0, so window [m-2,m+2] = labels of i<j pairs.
import sys, itertools, time
sys.path.insert(0,'..')
from pysat.solvers import Solver
from lmodel import encode
K=int(sys.argv[1]); N=int(sys.argv[2]); m=(K-1)//2; lo,hi=m-2,m+2
cl,pool,T=encode(K,N)
new=lambda *k: pool.id(k)
inw={}; sw={}
for i,j in itertools.combinations(range(N),2):
    v=new('inw',i,j); inw[i,j]=v; lits=[T(i,j,a) for a in range(lo,hi+1)]
    cl.append([-v]+lits); cl+= [[v,-l] for l in lits]
for i,j,k in itertools.combinations(range(N),3):
    v=new('sw',i,j,k); sw[i,j,k]=v
    a1=new('sa',i,j,k); a2=new('sb',i,j,k)
    cl+= [[-a1,T(i,j,lo)],[-a1,T(j,k,hi)],[a1,-T(i,j,lo),-T(j,k,hi)],
          [-a2,T(i,j,hi)],[-a2,T(j,k,lo)],[a2,-T(i,j,hi),-T(j,k,lo)],
          [-v,a1,a2],[v,-a1],[v,-a2]]
for Q in itertools.combinations(range(N),5):      # no pentagon along c
    cl.append([-inw[p] for p in itertools.combinations(Q,2)]+[sw[t] for t in itertools.combinations(Q,3)])
def badset(t):
    i,j,k=t; return [inw[i,j],inw[j,k],-sw[i,j,k]]
it=0; t0=time.time()
S=Solver(name='cadical195',bootstrap_with=cl)
while True:
    if not S.solve(): print('K',K,'N',N,'(a) HOLDS at c=m: every pentagon-free configuration is 2-colourable | iterations',it,round(time.time()-t0,1),'s',flush=True); break
    it+=1; ms=set(l for l in S.get_model() if l>0)
    t={(i,j):a for i,j in itertools.combinations(range(N),2) for a in range(K) if T(i,j,a) in ms}
    bad=[(i,j,k) for i,j,k in itertools.combinations(range(N),3)
         if lo<=t[i,j]<=hi and lo<=t[j,k]<=hi and (t[i,j],t[j,k]) not in ((lo,hi),(hi,lo))]
    with Solver(name='cadical195') as s2:
        for b in bad: s2.add_clause([x+1 for x in b]); s2.add_clause([-x-1 for x in b])
        if not s2.solve():
            print('K',K,'N',N,'COUNTEREXAMPLE to (a): pentagon-free, not 2-colourable',t,flush=True); break
        col=set(l for l in s2.get_model() if l>0)
    # block this colouring: some monochromatic triple must be bad (aux var per triple)
    mono=[tr for tr in itertools.combinations(range(N),3) if len({(x+1) in col for x in tr})==1]
    zs=[]
    for tr in mono:
        z=new('z',it,tr); zs.append(z)
        for l in badset(tr): S.add_clause([-z,l])
    S.add_clause(zs)
