# Sendov weighted functional F = sum 2^kappa in the circular discrete model; test deletability
import sys, random, itertools
from pysat.solvers import Solver
from satmodel import encode
from sample_check import decode
def kappa(K,classes):
    cs=sorted(set(classes))
    if not cs: return None
    gaps=[(cs[(i+1)%len(cs)]-cs[i])%K or K for i in range(len(cs))]
    return sum(max(0,g//2-1) for g in gaps)
def F(K,D,pts):
    if len(pts)<2: return None
    return sum(2**kappa(K,[D[p,q]%K for q in pts if q!=p]) for p in pts)
K=int(sys.argv[1]); N=int(sys.argv[2]); trials=int(sys.argv[3]); m=K//2 if K%2==0 else (K-1)//2
B=2**m if K%2==0 else 5*2**(m-2)
cl,pool=encode(K,N,sort0=False)
nodel=0; viol=0
for t in range(trials):
    with Solver(name='cadical195',bootstrap_with=cl) as s:
        s.set_phases([v if random.random()<0.5 else -v for v in range(1,pool.top+1)])
        p,q=random.sample(range(N),2); d=random.randrange(2*K)
        if not s.solve(assumptions=[pool.id(('x',min(p,q),max(p,q),d))]): continue
        D=decode(s.get_model(),pool,K,N)
    pts=list(range(N)); f=F(K,D,pts)
    if f>B: viol+=1; print("W VIOLATED",f)
    if N>3:
        best=max(F(K,D,[x for x in pts if x!=q]) for q in pts)
        if best<f: nodel+=1
print("K",K,"N",N,"Wviol",viol,"no-deletable",nodel,"of",trials)
