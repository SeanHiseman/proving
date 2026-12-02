import sys, itertools, random
from pysat.solvers import Solver
from lmodel import encode
K=int(sys.argv[1]); N=int(sys.argv[2]); trials=int(sys.argv[3]); random.seed(int(sys.argv[4]))
m=(K-1)//2; K2=2*K
AA=set()
for d in range(K):
    act=frozenset([d%K,(d+1)%K]+[(d+1+2*i)%K for i in range(1,m)])
    AA.add(act)
cl,pool,T=encode(K,N)
for tr in range(trials):
    with Solver(name='cadical195',bootstrap_with=cl) as s:
        s.set_phases([v if random.random()<0.5 else -v for v in range(1,pool.top+1)])
        s.solve(); md=set(l for l in s.get_model() if l>0)
    t={(i,j):a for i,j in itertools.combinations(range(N),2) for a in range(K) if T(i,j,a) in md}
    out=[]; nAA=0; nsub=0
    for j in range(N):
        w=['.']*K
        for i in range(N):
            if i<j: w[t[i,j]]='U'
            if i>j: w[t[j,i]]='D'
        act=frozenset(k for k in range(K) if w[k]!='.')
        isAA=act in AA; sub=any(act<=a for a in AA)
        nAA+=isAA; nsub+=sub
        out.append(''.join(w)+('*' if isAA else ('s' if sub else ' ')))
    print('config',tr,'AA-exact',nAA,'AA-sub',nsub,'of',N); print('  '+' '.join(out))
