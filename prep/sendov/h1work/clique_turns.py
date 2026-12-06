# 1-D model, maximal words; constrain number of words with exactly 1 turn per half-turn to <= cap
import sys, itertools
from pysat.solvers import Solver
try:
    from pysat.card import CardEnc, EncType
except ImportError:   # pycard DLL blocked by Application Control: use the pure-Python stand-in in s3/mycard.py
    import sys as _s, os as _o; _s.path.insert(0,_o.path.join(_o.path.dirname(_o.path.abspath(__file__)),'s3')); from mycard import CardEnc, EncType
from pysat.formula import IDPool
K=int(sys.argv[1]); target=int(sys.argv[2]); cap=int(sys.argv[3]); K2=2*K
def valid(f): return not any(f[t]*f[(t+1)%K2]==-1 for t in range(K2))
words=[]
for bits in itertools.product([0,1,-1],repeat=K):
    f=list(bits)+[-b for b in bits]
    if all(b==0 for b in bits) or not valid(f): continue
    ok=True
    for t in range(K):
        if f[t]==0:
            for b in (1,-1):
                g=list(f); g[t]=b; g[t+K]=-b
                if valid(g): ok=False
    if ok: words.append(tuple(f))
def turns(f):
    nz=[c for c in f if c!=0]
    return sum(1 for i in range(len(nz)) if nz[i]!=nz[(i+1)%len(nz)])//2
W=len(words)
from collections import Counter
print('turn distribution',Counter(turns(w) for w in words))
pool=IDPool(); x=[pool.id(i) for i in range(W)]
cl=[]
for i,j in itertools.combinations(range(W),2):
    a,b=words[i],words[j]
    if not any(a[t]*b[t]==-1 for t in range(K2)): cl.append([-x[i],-x[j]])
cl+=CardEnc.atleast(x,bound=target,vpool=pool,encoding=EncType.seqcounter).clauses
one=[x[i] for i in range(W) if turns(words[i])==1]
cl+=CardEnc.atmost(one,bound=cap,vpool=pool,encoding=EncType.seqcounter).clauses
with Solver(name='cadical195',bootstrap_with=cl) as s:
    r=s.solve(); print('K',K,'clique>=',target,'with <=',cap,'one-turn words:','SAT' if r else 'UNSAT')
    if r:
        md=set(l for l in s.get_model() if l>0)
        for i in range(W):
            if x[i] in md: print(''.join({1:'U',-1:'D',0:'.'}[c] for c in words[i][:K]),turns(words[i]))
