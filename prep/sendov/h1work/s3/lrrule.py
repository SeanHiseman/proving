# Universal colouring rule from heights in U^L (offsets -2..1) and U^R (offsets -1..2)?  Profiles:
#   mode 'L'  : (hL_below,)            mode 'LR': (hL_below,hR_below)
#   mode 'full': (hL_below,hL_above,hR_below,hR_above)
import sys, pickle, itertools
from pysat.solvers import Solver
from halfpart import badtriples
from k5check import has_k5
def heights(K,N,conf,c,lo,hi):
    M=2*K; succ={p:[] for p in range(N)}; pred={p:[] for p in range(N)}
    for p in range(N):
        for q in range(N):
            if p==q: continue
            d=conf[p,q] if (p,q) in conf else (conf[q,p]+K)%M
            o=(d-c+K)%M-K
            if lo<=o<=hi: succ[p].append(q); pred[q].append(p)
    hb={};ha={}
    def B(p):
        if p not in hb: hb[p]=1+max([B(q) for q in pred[p]],default=0)
        return hb[p]
    def A(p):
        if p not in ha: ha[p]=1+max([A(q) for q in succ[p]],default=0)
        return ha[p]
    return {p:(B(p),A(p)) for p in range(N)}
mode=sys.argv[1]
prof_id={}; cons=[]; inst=0; maxh=0
for f in sys.argv[2:]:
    cs=pickle.load(open(f,'rb')); K=int(f.split('_')[1])
    for conf in cs:
        N=1+max(max(k) for k in conf)
        for c in range(K):
            bad=badtriples(K,N,conf,((c-1)%K,c))
            if has_k5(N,bad): continue
            inst+=1
            L=heights(K,N,conf,c,-2,1); R=heights(K,N,conf,c,-1,2)
            maxh=max(maxh,max(sum(v)-1 for v in L.values()),max(sum(v)-1 for v in R.values()))
            P={p:{'L':(L[p][0],),'LR':(L[p][0],R[p][0]),'full':L[p]+R[p]}[mode] for p in range(N)}
            for v in P.values(): prof_id.setdefault(v,len(prof_id)+1)
            for t in bad: cons.append(sorted(set(prof_id[P[x]] for x in t)))
print('mode',mode,'instances',inst,'max height U^L/U^R',maxh,'profiles',len(prof_id))
with Solver(name='cadical195') as s:
    if any(len(i)==1 for i in cons): print('NO rule: a bad triple with equal profiles'); sys.exit()
    for ids in cons: s.add_clause(ids); s.add_clause([-i for i in ids])
    if s.solve():
        mm=set(l for l in s.get_model() if l>0); inv={v:k for k,v in prof_id.items()}
        print('RULE EXISTS. A-profiles:',sorted(inv[i] for i in inv if i in mm))
    else: print('NO universal rule (UNSAT)')
