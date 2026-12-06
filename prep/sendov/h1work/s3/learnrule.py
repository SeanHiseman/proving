# Find all colouring rules f: profile (h_below,h_above in G_c) -> {0,1} that work (for some c) on every config.
import sys, pickle, random, itertools, glob
from halfpart import badtriples
from hcol import heights
sets=[]
for f in sys.argv[1:]:
    K=int(f.split('_')[1]); N=int(f.split('_')[2].split('.')[0]); 
    for conf in pickle.load(open(f,'rb')): sets.append((K,N,conf))
PROF=[(a,b) for a in range(1,6) for b in range(1,6) if a+b<=6]
pid={p:i for i,p in enumerate(PROF)}
cons=[]   # per config: list over c of list of triples of profile ids (constraints), or None if height>4
for K,N,conf in sets:
    per=[]
    for c in range(K):
        pr=heights(K,N,conf,c,1)
        if max(a+b-1 for a,b in pr.values())>4: per.append(None); continue
        per.append([tuple(pid[pr[x]] for x in t) for t in badtriples(K,N,conf,((c-1)%K,c))])
    cons.append(per)
print('configs',len(cons),'profiles',len(PROF))
P=len(PROF); good=[]
for mask in range(1<<P):
    col=[(mask>>i)&1 for i in range(P)]
    ok=True
    for per in cons:
        if not any(cc is not None and all(not(col[a]==col[b]==col[d]) for a,b,d in cc) for cc in per): ok=False; break
    if ok: good.append(mask)
print('rules working on all configs:',len(good))
for mask in good[:12]:
    print('  B-profiles:',[PROF[i] for i in range(P) if (mask>>i)&1])
