# Find L(K) config with DS>=2 at the given classes; print each point's word (f by class) and DS classes.
import sys, itertools
from pysat.solvers import Solver
try:
    from pysat.card import CardEnc, EncType
except ImportError:   # pycard DLL blocked by Application Control: use the pure-Python stand-in in s3/mycard.py
    import sys as _s, os as _o; _s.path.insert(0,_o.path.join(_o.path.dirname(_o.path.abspath(__file__)),'s3')); from mycard import CardEnc, EncType
from lmodel import encode
K=int(sys.argv[1]); N=int(sys.argv[2]); A=[int(x) for x in sys.argv[3].split(',')]; K2=2*K
cl,pool,T=encode(K,N)
cl.append([T(0,N-1,a) for a in range((K-1)//2+1)])
R={}
for p in range(N):
    for d in range(K2):
        ls=[T(p,q,d) for q in range(p+1,N)] if d<K else [T(q,p,d-K) for q in range(p)]
        r=pool.id(('r',p,d)); R[p,d]=r
        cl.append([-r]+ls)
        for l in ls: cl.append([r,-l])
for c in A:
    zs=[]
    for p in range(N):
        for dirs in (((c-2)%K2,(c+K)%K2,(c+2)%K2),((c-2+K)%K2,c%K2,(c+2+K)%K2)):
            z=pool.id(('ds',c,p,dirs)); zs.append(z)
            for d in dirs: cl.append([-z,R[p,d]])
    cl+=CardEnc.atleast(zs,bound=2,vpool=pool,encoding=EncType.seqcounter).clauses
with Solver(name='cadical195',bootstrap_with=cl) as s:
    if not s.solve(): print('UNSAT'); sys.exit()
    m=set(l for l in s.get_model() if l>0)
t={(i,j):a for i,j in itertools.combinations(range(N),2) for a in range(K) if T(i,j,a) in m}
rays={p:set() for p in range(N)}
for (i,j),a in t.items(): rays[i].add(a); rays[j].add(a+K)
def f(p,c): return '+' if c in rays[p] else ('-' if c+K in rays[p] else '.')
def isds(p,c):
    return {(c-2)%K2,(c+K)%K2,(c+2)%K2}<=rays[p] and 'A' or ({(c-2+K)%K2,c%K2,(c+2+K)%K2}<=rays[p] and 'B') or ''
print('classes 0..%d'%(K-1))
for p in range(N):
    w=''.join(f(p,c) for c in range(K))
    ds=[(c,isds(p,c)) for c in range(K) if isds(p,c)]
    print(p,w,'DS:',ds)
for c in range(K):
    print('class',c,'DS',[ (p,isds(p,c)) for p in range(N) if isds(p,c)])
