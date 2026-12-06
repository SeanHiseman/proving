# In the AA-word 1-D model: search a pairwise-separated family of size >= T where every class has >= 2 DS words.
import sys, itertools, time
from pysat.solvers import Solver
try:
    from pysat.card import CardEnc, EncType
except ImportError:   # pycard DLL blocked by Application Control: use the pure-Python stand-in in s3/mycard.py
    import sys as _s, os as _o; _s.path.insert(0,_o.path.join(_o.path.dirname(_o.path.abspath(__file__)),'s3')); from mycard import CardEnc, EncType
from pysat.formula import IDPool
K=int(sys.argv[1]); T=int(sys.argv[2]); m=(K-1)//2; K2=2*K
words=[]
for d in range(K):
    act=sorted(set([d%K,(d+1)%K]+[(d+1+2*i)%K for i in range(1,m)]))
    for bits in itertools.product([1,-1],repeat=len(act)):
        f=[0]*K2
        for t,b in zip(act,bits): f[t]=b; f[(t+K)%K2]=-b
        if any(f[t]*f[(t+1)%K2]==-1 for t in range(K2)): continue
        words.append(tuple(f))
words=sorted(set(words))
# rays of a word in the L-model sense: tick t with f=+1 (U) means left label t -> direction t+K ; f=-1 (D) right label -> direction t
def rays(f):
    R=set()
    for t in range(K):
        if f[t]==1: R.add((t+K)%K2)
        elif f[t]==-1: R.add(t)
    return R
RW=[rays(w) for w in words]
def isDS(R,c): return {(c-2)%K2,(c+K)%K2,(c+2)%K2}<=R or {(c-2+K)%K2,c%K2,(c+2+K)%K2}<=R
pool=IDPool(); x=[pool.id(i) for i in range(len(words))]; cl=[]
for i,j in itertools.combinations(range(len(words)),2):
    if not any(words[i][t]*words[j][t]==-1 for t in range(K2)): cl.append([-x[i],-x[j]])
cl+=CardEnc.atleast(x,bound=T,vpool=pool,encoding=EncType.seqcounter).clauses
for c in range(K):
    ds=[x[i] for i in range(len(words)) if isDS(RW[i],c)]
    cl+=CardEnc.atleast(ds,bound=2,vpool=pool,encoding=EncType.seqcounter).clauses
with Solver(name='cadical195',bootstrap_with=cl) as s:
    r=s.solve(); print('AA model K',K,'family>=',T,'with DS>=2 at every class:','SAT' if r else 'UNSAT')
