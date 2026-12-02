# L(K) with rotation symmetry breaking: cut chosen so label 0 is (one of) the most-used classes.
# Optional cube-and-conquer over (t_{0,1}, t_{0,N-1}).
import sys, itertools, time
from multiprocessing import Pool
from pysat.solvers import Solver
from lmodel import encode
def build(K,N,cap):
    cl,pool,T=encode(K,N)
    pairs=list(itertools.combinations(range(N),2))
    def counter(t):
        # s[k] for k=1..cap : s_i[k] <-> (sum of first i lits >= k), full equivalence
        prev=[None]*(cap+1)
        for idx,(i,j) in enumerate(pairs):
            x=T(i,j,t); cur=[None]*(cap+1)
            for k in range(1,cap+1):
                if k>idx+1: break
                v=pool.id(('cnt',t,idx,k)); cur[k]=v
                a=prev[k]                      # sum_{<idx} >= k
                b=prev[k-1] if k>1 else True   # sum_{<idx} >= k-1
                # v <-> a or (b and x)
                if a is not None: cl.append([-a,v])
                if b is True: cl.append([-x,v])
                elif b is not None: cl.append([-b,-x,v])
                lits=[-v]
                if a is not None: lits.append(a)
                lits2=[-v,x]+([a] if a is not None else [])
                if b is True: cl.append(lits2)
                elif b is not None: cl.append(lits2); cl.append([-v,b]+([a] if a is not None else []))
                else: cl.append([-v]+([a] if a is not None else []))
            prev=cur
        return prev
    cnt={t:counter(t) for t in range(K)}
    for t in range(1,K):
        for k in range(1,cap+1):
            if cnt[t][k] is not None and cnt[0][k] is not None: cl.append([-cnt[t][k],cnt[0][k]])
    return cl,pool,T
def run(args):
    K,N,cap,cube=args
    cl,pool,T=build(K,N,cap)
    t0=time.time()
    with Solver(name='cadical195',bootstrap_with=cl) as s:
        r=s.solve(assumptions=[T(i,j,a) for (i,j,a) in cube])
    return cube,r,round(time.time()-t0,1)
if __name__=="__main__":
    K=int(sys.argv[1]); N=int(sys.argv[2]); cap=int(sys.argv[3]); workers=int(sys.argv[4]) if len(sys.argv)>4 else 0
    if workers==0:
        print(K,N,run((K,N,cap,[]))[1:],flush=True)
    else:
        cubes=[[(0,1,a),(0,N-1,b)] for a in range(K) for b in range(K)]
        done=0; t0=time.time()
        with Pool(workers) as P:
            for cube,r,dt in P.imap_unordered(run,[(K,N,cap,c) for c in cubes]):
                done+=1
                print('cube',cube,'SAT' if r else 'UNSAT',dt,'done',done,'/',len(cubes),round(time.time()-t0),flush=True)
                if r: print('FOUND SAT CUBE -> configuration exists'); P.terminate(); break
