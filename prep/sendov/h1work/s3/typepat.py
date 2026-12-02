# Enumerate realizable heavy-type patterns: for each class c, (hasA_c, hasB_c) among DS points,
# subject to the classes in `heavy` each having >= 2 double straddlers.
import sys, time
from pysat.solvers import Solver
from heavyset import build
K=int(sys.argv[1]); N=int(sys.argv[2]); heavy=[int(x) for x in sys.argv[3].split(',')]; lim=int(sys.argv[4]) if len(sys.argv)>4 else 200
cl,pool,T,Z=build(K,N,heavy)
H={}
for c in range(K):
    for t in 'AB':
        h=pool.id(('has',c,t)); H[c,t]=h
        zs=[Z[c,p,t] for p in range(N)]
        cl.append([-h]+zs)
        for z in zs: cl.append([h,-z])
S=Solver(name='cadical195',bootstrap_with=cl); pats=[]; t0=time.time()
while len(pats)<lim and S.solve():
    m=set(l for l in S.get_model() if l>0)
    pat=''.join({(1,0):'A',(0,1):'B',(1,1):'X',(0,0):'.'}[(int(H[c,'A'] in m),int(H[c,'B'] in m))] for c in range(K))
    pats.append(pat); print(pat,round(time.time()-t0,1),flush=True)
    S.add_clause([(-H[c,t] if H[c,t] in m else H[c,t]) for c in range(K) for t in 'AB'])
print('patterns',len(pats))
