# 1-D model with all valid words (antiperiodic on Z/2K, no opposite within distance 1): max clique and example
import sys, itertools, time
from pysat.solvers import Solver
try:
    from pysat.card import CardEnc, EncType
except ImportError:   # pycard DLL blocked by Application Control: use the pure-Python stand-in in s3/mycard.py
    import sys as _s, os as _o; _s.path.insert(0,_o.path.join(_o.path.dirname(_o.path.abspath(__file__)),'s3')); from mycard import CardEnc, EncType
from pysat.formula import IDPool
K=int(sys.argv[1]); target=int(sys.argv[2]); K2=2*K
words=[]
for bits in itertools.product([0,1,-1],repeat=K):
    f=list(bits)+[-b for b in bits]
    if all(b==0 for b in bits): continue
    if any(f[t]*f[(t+1)%K2]==-1 for t in range(K2)): continue
    words.append(tuple(f))
# keep only maximal words (no zero can be filled) - WLOG in 1-D model
def maximal(f):
    for t in range(K):
        if f[t]==0:
            for b in (1,-1):
                g=list(f); g[t]=b; g[t+K]=-b
                if not any(g[s]*g[(s+1)%K2]==-1 for s in range(K2)): return False
    return True
words=[w for w in words if maximal(w)]
W=len(words)
pool=IDPool(); x=[pool.id(i) for i in range(W)]
cl=[]
for i,j in itertools.combinations(range(W),2):
    a,b=words[i],words[j]
    if not any(a[t]*b[t]==-1 for t in range(K2)): cl.append([-x[i],-x[j]])
cl+=CardEnc.atleast(x,bound=target,vpool=pool,encoding=EncType.seqcounter).clauses
with Solver(name='cadical195',bootstrap_with=cl) as s:
    r=s.solve(); print('K',K,'maximal words',W,'clique>=',target,'SAT' if r else 'UNSAT')
    if r:
        md=set(l for l in s.get_model() if l>0)
        for i in range(W):
            if x[i] in md: print(''.join({1:'U',-1:'D',0:'.'}[c] for c in words[i][:K]))
