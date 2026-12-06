import sys, itertools
from pysat.solvers import Solver
try:
    from pysat.card import CardEnc, EncType
except ImportError:   # pycard DLL blocked by Application Control: use the pure-Python stand-in in s3/mycard.py
    import sys as _s, os as _o; _s.path.insert(0,_o.path.join(_o.path.dirname(_o.path.abspath(__file__)),'s3')); from mycard import CardEnc, EncType
from pysat.formula import IDPool
K=int(sys.argv[1]); target=int(sys.argv[2]); m=(K-1)//2; K2=2*K
inv2=(m+1)%K  # 2^{-1} mod K
words=[]
for d in range(K):
    act=sorted(set([d%K,(d+1)%K]+[(d+1+2*i)%K for i in range(1,m)]))
    for bits in itertools.product([1,-1],repeat=len(act)):
        f=[0]*K2
        for t,b in zip(act,bits): f[t]=b; f[(t+K)%K2]=-b
        if any(f[t]*f[(t+1)%K2]==-1 for t in range(K2)): continue
        words.append((d,tuple(f[:K])))
words=sorted(set(words))
W=len(words)
pool=IDPool(); x=[pool.id(i) for i in range(W)]
cl=[]
for i,j in itertools.combinations(range(W),2):
    a,b=words[i][1],words[j][1]
    if not any(a[t]*b[t]==-1 for t in range(K)): cl.append([-x[i],-x[j]])
cl+=CardEnc.atleast(x,bound=target,vpool=pool,encoding=EncType.seqcounter).clauses
with Solver(name='cadical195',bootstrap_with=cl) as s:
    assert s.solve()
    md=set(l for l in s.get_model() if l>0)
    fam=[words[i] for i in range(W) if x[i] in md]
from collections import Counter
print('defect-position distribution',sorted(Counter(d for d,_ in fam).items()))
for d,w in sorted(fam):
    # arc form: position s = t*inv2 mod K ; show signs in s-order
    arc=['.']*K
    for t in range(K):
        if w[t]!=0: arc[(t*inv2)%K]={1:'+',-1:'-'}[w[t]]
    print(d,''.join({1:'U',-1:'D',0:'.'}[c] for c in w),' arc-form:',''.join(arc))
