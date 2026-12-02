import sys, itertools, random
from collections import Counter
from pysat.solvers import Solver
from lmodel import encode
from tightpat import patterns
K=int(sys.argv[1]); N=int(sys.argv[2]); trials=int(sys.argv[3]); random.seed(int(sys.argv[4]))
cl,pool,T=encode(K,N)
order=[(2*i)%K for i in range(K)]
cnt=Counter()
for tr in range(trials):
    with Solver(name='cadical195',bootstrap_with=cl) as s:
        s.set_phases([v if random.random()<0.5 else -v for v in range(1,pool.top+1)])
        s.solve(); md=set(l for l in s.get_model() if l>0)
    t={(i,j):a for i,j in itertools.combinations(range(N),2) for a in range(K) if T(i,j,a) in md}
    for pat in patterns(K,N,t):
        typ=dict(pat)
        seq=[typ[c] for c in order]
        ch=sum(1 for i in range(K) if seq[i]!=seq[(i+1)%K])
        cnt[ch]+=1
print(K,N,'#changes (step-2 order) over all patterns:',dict(cnt))
