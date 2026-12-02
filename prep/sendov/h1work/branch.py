import sys, itertools, random
from pysat.solvers import Solver
from lmodel import encode
from tightpat import build
K=int(sys.argv[1]); N=int(sys.argv[2]); random.seed(int(sys.argv[3])); K2=2*K
cl,pool,T=encode(K,N)
with Solver(name='cadical195',bootstrap_with=cl) as s:
    s.set_phases([v if random.random()<0.5 else -v for v in range(1,pool.top+1)])
    s.solve(); md=set(l for l in s.get_model() if l>0)
t={(i,j):a for i,j in itertools.combinations(range(N),2) for a in range(K) if T(i,j,a) in md}
D,ev,Sg,zc=build(K,N,t)
# events on tight cycles: e on a closed walk; compute reachability over straddle+zero edges
adj={e:[v for v,c,typ,p in Sg[e]]+[w for w in zc[e] if w!=e] for e in ev}
def reach(a):
    seen={a}; st=[a]
    while st:
        x=st.pop()
        for y in adj[x]:
            if y not in seen: seen.add(y); st.append(y)
    return seen
R={e:reach(e) for e in ev}
oncyc=lambda u,v: u in R[v]   # edge u->v lies on a cycle iff u reachable from v
from collections import defaultdict
bylayer=defaultdict(list)
for e in ev:
    deps=set()
    for v,c,typ,p in Sg[e]:
        if oncyc(e,v): deps.add(('F' if p==e[0] else 'S',c,typ))
    if deps: bylayer[D[e]].append((e,sorted(deps)))
for tick in sorted(bylayer):
    br=[(e,d) for e,d in bylayer[tick] if len({x[0] for x in d})>1]
    print('tick',tick,'#events',len(bylayer[tick]),'branching events (both S and F):',br[:4])
