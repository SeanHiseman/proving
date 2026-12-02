# For (config, c) where the c-partition with J={c-1,c} fails, print a minimal obstruction.
import sys, random, itertools
from pysat.solvers import Solver
from cliques import graph
from trisat import check
from halfpart import badtriples
from cpart import rayc
from showconf import words
K=int(sys.argv[1]); N=int(sys.argv[2]); shows=int(sys.argv[3]); M=2*K
V,adj=graph(K); n=len(V); random.seed(int(sys.argv[4]) if len(sys.argv)>4 else 5); shown=0
def cls(d): return (d%K, '+' if d<K else '-')
while shown<shows:
    R=[];P=list(range(n))
    while len(R)<N and P:
        v=random.choice(P); R.append(v); P=[u for u in P if u!=v and (adj[v]>>u)&1]
    if len(R)<N: continue
    conf=check(K,[V[v] for v in R])
    if not conf: continue
    for c in range(K):
        J=((c-1)%K,c); bad=list(badtriples(K,N,conf,J)); plus,minus=rayc(K,N,conf,c)
        cons=[('B',p) for p in plus]+[('A',p) for p in minus]+[('T',t) for t in bad]
        def sat(cs):
            with Solver(name='cadical195') as s:
                for k,x in cs:
                    if k=='B': s.add_clause([-(x+1)])
                    elif k=='A': s.add_clause([x+1])
                    else:
                        t=[y+1 for y in x]; s.add_clause(t); s.add_clause([-y for y in t])
                return s.solve()
        if sat(cons): continue
        core=list(cons); i=0
        while i<len(core):
            trial=core[:i]+core[i+1:]
            if not sat(trial): core=trial
            else: i+=1
        dd=lambda p,q: conf[p,q] if (p,q) in conf else (conf[q,p]+K)%M
        print('FAIL K',K,'N',N,'c',c,'core:')
        for k,x in core:
            if k!='T': print('   ',k,x,'(has ray in class c)')
            else:
                x=sorted(x)
                print('    triple',x,' dirs:',{(a,b):cls(dd(a,b)) for a,b in itertools.permutations(x,2) if a<b})
        shown+=1
        break
