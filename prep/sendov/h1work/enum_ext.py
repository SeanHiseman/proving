# enumerate extremal L(K) solutions, decompose into modules (intervals seen uniformly)
import sys, itertools
from pysat.solvers import Solver
from lmodel import encode
K=int(sys.argv[1]); N=int(sys.argv[2]); LIM=int(sys.argv[3])
cl,pool,T=encode(K,N)
def modules(t):
    res=[]
    for a in range(N):
        for b in range(a+1,N):
            if b-a+1==N: continue
            I=range(a,b+1)
            ok=all(len({t[min(x,y),max(x,y)] for y in I})==1 for x in range(N) if x<a or x>b)
            if ok: res.append((a,b))
    return res
def maximal_modules(t):
    ms=modules(t)
    return [m for m in ms if not any(o!=m and o[0]<=m[0] and m[1]<=o[1] for o in ms)]
seen=0
with Solver(name='cadical195',bootstrap_with=cl) as s:
    while seen<LIM and s.solve():
        mdl=set(l for l in s.get_model() if l>0)
        t={(i,j):a for i,j in itertools.combinations(range(N),2) for a in range(K) if T(i,j,a) in mdl}
        mm=maximal_modules(t)
        sizes=sorted(b-a+1 for a,b in mm)
        print('maxmods',mm,'sizes',sizes)
        seen+=1
        s.add_clause([-T(i,j,t[i,j]) for i,j in itertools.combinations(range(N),2)])
