# Linear 1-D model L(K): order 1..N, labels t_ij in 0..K-1 (i<j)
# (B) t_ik between t_ij,t_jk ; (M) |t_ij-t_jk|>=2 ; (E) no point has two right-labels {0,K-1} or two left-labels {0,K-1}
import sys, itertools, time
from pysat.formula import IDPool
from pysat.solvers import Solver
try:
    from pysat.card import CardEnc, EncType
except ImportError:   # pycard DLL blocked by Application Control: use the pure-Python stand-in in s3/mycard.py
    import sys as _s, os as _o; _s.path.insert(0,_o.path.join(_o.path.dirname(_o.path.abspath(__file__)),'s3')); from mycard import CardEnc, EncType
def encode(K,N):
    pool=IDPool(); cl=[]
    T=lambda i,j,a: pool.id(('t',i,j,a))
    for i,j in itertools.combinations(range(N),2):
        vs=[T(i,j,a) for a in range(K)]; cl.append(vs)
        for x,y in itertools.combinations(vs,2): cl.append([-x,-y])
    for i,j,k in itertools.combinations(range(N),3):
        for a in range(K):
            for b in range(K):
                if abs(a-b)<2: cl.append([-T(i,j,a),-T(j,k,b)]); continue
                lo,hi=min(a,b),max(a,b)
                for c in range(K):
                    bad = not (lo<=c<=hi)
                    if {a,b}=={0,K-1} and c in (0,K-1): bad=True
                    if bad: cl.append([-T(i,j,a),-T(j,k,b),-T(i,k,c)])
    return cl,pool,T
def solve(K,N,extra=None):
    cl,pool,T=encode(K,N)
    if extra: cl+=extra(pool,T)
    with Solver(name='cadical195',bootstrap_with=cl) as s:
        r=s.solve()
        if not r: return None
        m=set(l for l in s.get_model() if l>0)
        return {(i,j):a for i,j in itertools.combinations(range(N),2) for a in range(K) if T(i,j,a) in m}
def show(K,N,t):
    for i in range(N):
        print(' '.join('.' if j<=i else str(t[i,j]) for j in range(N)))
if __name__=="__main__":
    K=int(sys.argv[1]); N=int(sys.argv[2])
    t0=time.time(); t=solve(K,N); print(K,N,'SAT' if t else 'UNSAT',round(time.time()-t0,2))
    if t: show(K,N,t)
