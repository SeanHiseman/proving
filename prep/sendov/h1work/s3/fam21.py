# Structure of the maximum word families (cliques) at K=9 (size 21): words, defect counts, DS/straddler stats.
import sys
from cliques import graph, all_cliques
K=int(sys.argv[1]); target=int(sys.argv[2]); M=2*K
V,adj=graph(K); n=len(V)
def word(b):
    w=['.']*K
    for d in range(M):
        if (b>>d)&1: w[d%K]='+' if d<K else '-'
    return ''.join(w)
def defects(w):
    # parity picture: g(c) = parity of the direction (c if '+', c+K if '-'); defect between consecutive defined
    # classes c<c' (cyclically, via dots) when parities do not alternate properly: g(c') - g(c) != (c'-c) mod 2
    defs=[i for i in range(K) if w[i]!='.']; out=[]
    for a,b in zip(defs,defs[1:]+[defs[0]+K]):
        da=a if w[a]=='+' else a+K; bb=b%K; db=bb if w[bb]=='+' else bb+K
        if b>=K: db+=K   # wrapped
        if ((db-da)%M) % 2 != (b-a)%2 or (db-da)%M>K: pass
        # simpler: a flip = opposite 'sign' in the untwisted sense across a gap, with the twist counted at the wrap
        sa=1 if w[a]=='+' else -1; sb=1 if w[bb]=='+' else -1
        if b>=K: sb=-sb
        if sa!=sb: out.append((a+1)%K)
    return out
cls=sorted(set(c for c in all_cliques(adj,n,target) if bin(c).count('1')==target))
print('number of',target,'-cliques:',len(cls))
for c in cls[:4]:
    idx=[i for i in range(n) if (c>>i)&1]
    ws=[word(V[i]) for i in idx]
    print('clique:')
    for i,w in zip(idx,ws): print('   %3d %s defects %s'%(i,w,defects(w)))
