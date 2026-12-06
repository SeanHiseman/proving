# Is there a universal colouring g(window word on classes c-2..c+2) valid at EVERY K5-free (config,c)?
import sys, pickle, itertools
from pysat.solvers import Solver
from halfpart import badtriples
from k5check import has_k5
def wword(K,conf,N,p,c):
    M=2*K; w=['.']*5
    for q in range(N):
        if q==p: continue
        d=conf[p,q] if (p,q) in conf else (conf[q,p]+K)%M
        o=(d-c+K)%M-K
        if -2<=o<=2: w[o+2]='+'
        elif o>=K-2 or o<=-K+2:
            oo=o-K if o>0 else o+K
            w[oo+2]='-'
    return ''.join(w)
words={}; cons=[]; inst=0
for f in sys.argv[1:]:
    cs=pickle.load(open(f,'rb')); K=int(f.split('_')[1])
    for conf in cs:
        N=1+max(max(k) for k in conf)
        for c in range(K):
            bad=badtriples(K,N,conf,((c-1)%K,c))
            if has_k5(N,bad): continue
            inst+=1
            W={p:wword(K,conf,N,p,c) for p in range(N)}
            for w in W.values(): words.setdefault(w,len(words)+1)
            for t in bad:
                ids=sorted(set(words[W[x]] for x in t))
                cons.append(ids)
print('instances',inst,'distinct window words',len(words))
with Solver(name='cadical195') as s:
    triv=False
    for ids in cons:
        if len(ids)==1: triv=True; break
        s.add_clause(ids); s.add_clause([-i for i in ids])
    if triv: print('NO word rule: some bad triple has three equal window words')
    elif s.solve():
        mm=set(l for l in s.get_model() if l>0); inv={v:k for k,v in words.items()}
        A=sorted(inv[i] for i in inv if i in mm); B=sorted(inv[i] for i in inv if i not in mm)
        print('word rule EXISTS. A:',A); print('B:',B)
    else: print('NO universal window-word rule (UNSAT)')
