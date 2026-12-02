import sys, itertools, random
from pysat.solvers import Solver
from lmodel import encode
K=int(sys.argv[1]); N=int(sys.argv[2]); trials=int(sys.argv[3]); seed=int(sys.argv[4]) if len(sys.argv)>4 else 0
random.seed(seed)
cl,pool,T=encode(K,N)
for tr in range(trials):
    with Solver(name='cadical195',bootstrap_with=cl) as s:
        s.set_phases([v if random.random()<0.5 else -v for v in range(1,pool.top+1)])
        s.solve(); md=set(l for l in s.get_model() if l>0)
    t={(i,j):a for i,j in itertools.combinations(range(N),2) for a in range(K) if T(i,j,a) in md}
    print('--- config',tr)
    for j in range(N):
        w=['.']*K
        for i in range(N):
            if i<j: w[t[i,j]]='U' if w[t[i,j]] in '.U' else '!'
            if i>j: w[t[j,i]]='D' if w[t[j,i]] in '.D' else '!'
        full=w+[{'U':'D','D':'U','.':'.'}[c] for c in w]
        # turn ticks: empty runs between opposite directions in full cyclic word
        print(j,''.join(w),' full:',''.join(full))
