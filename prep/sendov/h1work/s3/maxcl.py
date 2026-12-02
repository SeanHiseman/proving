# Enumerate all maximum cliques (size t) of the pure separation graph; report symmetry orbits.
import sys, time
from pysat.formula import IDPool
from pysat.solvers import Solver
from pysat.card import CardEnc, EncType
from cliques import graph
K=int(sys.argv[1]); t=int(sys.argv[2]); M=2*K
V,adj=graph(K); n=len(V); idx={S:i for i,S in enumerate(V)}
def rot(S,k): k%=M; return ((S<<k)|(S>>(M-k)))&((1<<M)-1)
def refl(S): return sum(1<<((-d)%M) for d in range(M) if (S>>d)&1)
def word(S): return ''.join('+' if (S>>c)&1 else ('-' if (S>>(c+K))&1 else '.') for c in range(K))
pool=IDPool(); z=[pool.id(('z',v)) for v in range(n)]; cl=[]
for u in range(n):
    for v in range(u+1,n):
        if not (adj[u]>>v)&1: cl.append([-z[u],-z[v]])
cl+=CardEnc.atleast(z,bound=t,vpool=pool,encoding=EncType.seqcounter).clauses
S=Solver(name='cadical195',bootstrap_with=cl); found=[]
t0=time.time()
while S.solve():
    m=S.get_model(); ch=frozenset(v for v in range(n) if m[z[v]-1]>0); found.append(ch)
    S.add_clause([-z[v] for v in ch])
    if len(found)>5000: print('too many'); break
print('K',K,'max cliques of size',t,':',len(found),round(time.time()-t0,1),'s')
# orbits under dihedral group
def img(ch,k,r):
    out=set()
    for v in ch:
        S=V[v]; S=refl(S) if r else S; out.add(idx[rot(S,k)])
    return frozenset(out)
seen=set(); orbits=[]
for ch in found:
    if ch in seen: continue
    orb={img(ch,k,r) for k in range(M) for r in (0,1)}
    seen|=orb; orbits.append((ch,len(orb)))
print('orbits:',len(orbits),'sizes',[o[1] for o in orbits])
for ch,sz in orbits[:6]:
    stab=[(k,r) for k in range(M) for r in (0,1) if img(ch,k,r)==ch]
    print('orbit size',sz,'stabilizer',stab)
    print('  ',' '.join(sorted(word(V[v]) for v in ch)))
