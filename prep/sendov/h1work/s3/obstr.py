# Minimal non-2-colourable sub-hypergraphs of the bad-triple hypergraph at failing classes c (J={c-1,c}).
import sys, pickle, itertools
from collections import Counter
from halfpart import badtriples, two_col
def minimal_core(N,bad):
    pts=sorted(set().union(*bad)); 
    # deletion-minimise points
    cur=list(pts)
    for p in list(cur):
        trial=[x for x in cur if x!=p]; S=set(trial)
        sub=[t for t in bad if t<=S]
        if not two_col(N,sub): cur=trial
    S=set(cur); sub=[t for t in bad if t<=S]
    # deletion-minimise triples
    tri=list(sub)
    for t in list(tri):
        trial=[x for x in tri if x!=t]
        if not two_col(N,trial): tri=trial
    return cur,tri
shapes=Counter(); ex={}
for f in sys.argv[1:]:
    cs=pickle.load(open(f,'rb')); K=int(f.split('_')[1])
    for conf in cs:
        N=1+max(max(k) for k in conf)
        for c in range(K):
            bad=badtriples(K,N,conf,((c-1)%K,c))
            if two_col(N,bad): continue
            pts,tri=minimal_core(N,list(bad))
            deg=sorted(Counter(x for t in tri for x in t).values())
            key=(K,len(pts),len(tri),tuple(deg)); shapes[key]+=1
            ex.setdefault(key,(f,conf,c,pts,tri))
for k,v in sorted(shapes.items()): print('K %d core points %d triples %d degrees %s : %d'%(k+(v,)) if False else ('K',k[0],'points',k[1],'triples',k[2],'deg',k[3],'count',v))
pickle.dump(ex,open('obstr_ex.pkl','wb'))
