# 1-D model restricted to maximal alternating words AA(d): max clique of pairwise-opposite words.
import sys, itertools, time
from pysat.solvers import Solver
try:
    from pysat.card import CardEnc, EncType
except ImportError:   # pycard DLL blocked by Application Control: use the pure-Python stand-in in s3/mycard.py
    import sys as _s, os as _o; _s.path.insert(0,_o.path.join(_o.path.dirname(_o.path.abspath(__file__)),'s3')); from mycard import CardEnc, EncType
from pysat.formula import IDPool
K=int(sys.argv[1]); m=(K-1)//2; K2=2*K
words=[]
for d in range(K):
    act=[d%K,(d+1)%K]+[(d+1+2*i)%K for i in range(1,m)]
    act=sorted(set(act))
    # assign directions on half-turn ticks 0..K-1 for active ticks; ticks d,d+1 must agree in the twisted sense
    for bits in itertools.product([1,-1],repeat=len(act)):
        f=[0]*K2
        for t,b in zip(act,bits): f[t]=b; f[(t+K)%K2]=-b
        # local constraint: no opposite within distance 1 on the full cycle
        if any(f[t]*f[(t+1)%K2]==-1 for t in range(K2)): continue
        words.append(tuple(f))
words=sorted(set(words))
W=len(words)
def compat(a,b): return any(a[t]*b[t]==-1 for t in range(K2))
pool=IDPool(); x=[pool.id(i) for i in range(W)]
cl=[]
for i,j in itertools.combinations(range(W),2):
    if not compat(words[i],words[j]): cl.append([-x[i],-x[j]])
target=int(sys.argv[2])
cl+=CardEnc.atleast(x,bound=target,vpool=pool,encoding=EncType.seqcounter).clauses
t0=time.time()
with Solver(name='cadical195',bootstrap_with=cl) as s:
    r=s.solve(); print('K',K,'words',W,'clique>=',target,'SAT' if r else 'UNSAT',round(time.time()-t0,2))
