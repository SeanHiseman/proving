import sys,random,itertools
from pysat.solvers import Solver
from satmodel import encode
from sample_check import decode, lemmaB
from lemmaB2 import lemmaB2
K=int(sys.argv[1]); N=int(sys.argv[2]); trials=int(sys.argv[3])
cl,pool=encode(K,N,sort0=False)
fB=0; fB2=0
for t in range(trials):
    with Solver(name='cadical195',bootstrap_with=cl) as s:
        s.set_phases([v if random.random()<0.5 else -v for v in range(1,pool.top+1)])
        p,q=random.sample(range(N),2); d=random.randrange(2*K)
        if not s.solve(assumptions=[pool.id(('x',min(p,q),max(p,q),d))]): continue
        D=decode(s.get_model(),pool,K,N)
    if not lemmaB(K,D,N):
        fB+=1
        r=lemmaB2(K,D,N)
        if r is None: fB2+=1; print("B2 FAIL",D)
print("K",K,"N",N,"failsB",fB,"failsB2",fB2)
