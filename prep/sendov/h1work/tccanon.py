import sys, itertools, random
from pysat.solvers import Solver
from lmodel import encode
from tctest import tc_classes
K=int(sys.argv[1]); N=int(sys.argv[2]); trials=int(sys.argv[3]); random.seed(int(sys.argv[4]) if len(sys.argv)>4 else 0)
cl,pool,T=encode(K,N)
stat={'most':0,'any':0,'n':0,'goodcount':[]}
for tr in range(trials):
    with Solver(name='cadical195',bootstrap_with=cl) as s:
        s.set_phases([v if random.random()<0.5 else -v for v in range(1,pool.top+1)])
        s.solve(); md=set(l for l in s.get_model() if l>0)
    t={(i,j):a for i,j in itertools.combinations(range(N),2) for a in range(K) if T(i,j,a) in md}
    u=tc_classes(K,t,N)
    if not u: continue
    good=[c for c in range(K) if len(u.get(c,set()))<=1]
    use=[sum(1 for v in t.values() if v==c) for c in range(K)]
    mx=max(use); most=[c for c in range(K) if use[c]==mx]
    stat['n']+=1; stat['any']+=bool(good); stat['most']+=any(c in good for c in most); stat['goodcount'].append(len(good))
print(K,N,stat['n'],'TC at a most-used class:',stat['most'],'TC somewhere:',stat['any'],'#good classes dist',sorted(set(stat['goodcount'])))
