# Exhaustive test of the PARTITION form of the Half Lemma with J={c-1,c}:
#   "every D(K) configuration with N points has a class c and a 2-colouring with no monochromatic bad triple".
# CEGAR: outer = linear-model configuration + clauses "colouring chi does not work for class c" (some
# monochromatic triple is bad); inner = for each c, try to 2-colour; if some c works, block (c,chi).
import sys, itertools, time
sys.path.insert(0,'..')
from pysat.solvers import Solver
from lmodel import encode
from half import arc_junctions
from halfpart import badtriples, two_col
K=int(sys.argv[1]); N=int(sys.argv[2]); M=2*K; m=(K-1)//2
cl,pool,T=encode(K,N)
cl.append([T(0,N-1,a) for a in range(m+1)])          # reflection symmetry breaking (as in halfsat.py)
def D(p,q,d):
    if p<q: return T(p,q,d) if d<K else None
    return T(q,p,d-K) if d>=K else None
def dirs(p,q): return [d for d in range(M) if D(p,q,d) is not None]
badtab={}
Js=[((c-1)%K,c) for c in range(K)]
for J in Js:
    Jset={J[0],J[1],J[0]+K,J[1]+K}
    for d in range(M):
        for e in range(M):
            a=min((d-e)%M,(e-d)%M)
            if a<=K-2: badtab[J,d,e]= a-len(arc_junctions(d,e,K)&Jset) > K-4
Bv={}
extra=[]
def Bvar(J,p,q,r):
    key=(J,p,min(q,r),max(q,r))
    if key in Bv: return Bv[key]
    b=pool.id(('B',)+key); Bv[key]=b
    for d in dirs(p,q):
        for e in dirs(p,r):
            if (J,d,e) in badtab and not badtab[J,d,e]: extra.append([-b,-D(p,q,d),-D(p,r,e)])
    return b
S=Solver(name='cadical195',bootstrap_with=cl)
def conf_of(model):
    ms=set(l for l in model if l>0); conf={}
    for i,j in itertools.combinations(range(N),2):
        for a in range(K):
            if T(i,j,a) in ms: conf[i,j]=a     # direction from i to j is a (i<j)
    return conf
def colouring(conf,J):
    from pysat.solvers import Solver as S2
    bad=badtriples(K,N,conf,J)
    with S2(name='cadical195') as s:
        for t in bad:
            t=[y+1 for y in t]; s.add_clause(t); s.add_clause([-y for y in t])
        if not s.solve(): return None
        mm=set(l for l in s.get_model() if l>0); return [(i+1) in mm for i in range(N)]
it=0; t0=time.time(); blocked=0
while True:
    for c_ in extra: S.add_clause(c_)
    extra.clear()
    if not S.solve():
        print('K',K,'N',N,'PARTITION FORM HOLDS (exhaustive) | iterations',it,'blocked',blocked,round(time.time()-t0,1),'s',flush=True); break
    conf=conf_of(S.get_model()); it+=1; found=False
    for J in Js:
        chi=colouring(conf,J)
        if chi is None: continue
        found=True; blocked+=1
        lits=[]
        for U in (True,False):
            pts=[p for p in range(N) if chi[p]==U]
            for x,y,zz in itertools.combinations(pts,3):
                lits+= [Bvar(J,x,y,zz),Bvar(J,y,x,zz),Bvar(J,zz,x,y)]
        S.add_clause(lits) if lits else None
        if not lits: print('  colouring with a part of size <3 works for every config?'); 
    if not found:
        print('K',K,'N',N,'COUNTEREXAMPLE to partition form:',conf,flush=True); break
    if it%50==0: print('  it',it,'blocked',blocked,round(time.time()-t0,1),flush=True)
