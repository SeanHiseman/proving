# SAT encoding of discrete model D(K) with orientation variables.
import sys, itertools, time
from pysat.formula import CNF, IDPool
try:
    from pysat.card import CardEnc, EncType
except ImportError:   # pycard DLL blocked by Application Control: use the pure-Python stand-in in s3/mycard.py
    import sys as _s, os as _o; _s.path.insert(0,_o.path.join(_o.path.dirname(_o.path.abspath(__file__)),'s3')); from mycard import CardEnc, EncType
from pysat.solvers import Solver

def encode(K,N,sort0=True):
    K2=2*K
    pool=IDPool()
    cl=[]
    X=lambda p,q,d: pool.id(('x',p,q,d))
    def lit(p,q,d):  # literal for delta(p,q)=d with p!=q
        if p<q: return X(p,q,d%K2)
        return X(q,p,(d+K)%K2)
    for p,q in itertools.combinations(range(N),2):
        vs=[X(p,q,d) for d in range(K2)]
        cl.append(vs)
        for a,b in itertools.combinations(vs,2): cl.append([-a,-b])
    for x,y,z in itertools.combinations(range(N),3):
        o=pool.id(('o',x,y,z))
        # turns: at y from delta(x,y) to delta(y,z); at z from delta(y,z) to delta(z,x); at x from delta(z,x) to delta(x,y)
        for (P,Q,R) in [(x,y,z),(y,z,x),(z,x,y)]:
            for a in range(K2):
                for b in range(K2):
                    e=(b-a)%K2
                    if not (2<=e<=K):  # forbidden in ccw
                        cl.append([-o,-lit(P,Q,a),-lit(Q,R,b)])
                    if not (K<=e<=K2-2):
                        cl.append([o,-lit(P,Q,a),-lit(Q,R,b)])
    cl.append([X(0,1,0)])
    if sort0:
        for p in range(1,N-1):
            for a in range(K2):
                for b in range(a):
                    cl.append([-X(0,p,a),-X(0,p+1,b)])
    return cl,pool

if __name__=="__main__":
    K=int(sys.argv[1]); N=int(sys.argv[2]); sname=sys.argv[3] if len(sys.argv)>3 else 'cadical195'
    cl,pool=encode(K,N)
    t=time.time()
    with Solver(name=sname,bootstrap_with=cl) as s:
        r=s.solve()
        print(K,N,'SAT' if r else 'UNSAT',round(time.time()-t,2),flush=True)
        if r:
            m=set(l for l in s.get_model() if l>0)
            for p,q in itertools.combinations(range(N),2):
                for d in range(2*K):
                    if pool.id(('x',p,q,d)) in m: print(p,q,d)
