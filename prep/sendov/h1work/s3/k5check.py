# (a) per (config,c): 2-colourable <=> no 5-set with all 10 triples bad?   (b) some c with no bad 5-set?
import sys, pickle, itertools
from halfpart import badtriples, two_col
def has_k5(N,bad):
    S=set(bad); pts=sorted(set().union(*bad)) if bad else []
    # adjacency on pairs to prune: a 5-set needs each point in >=6 bad triples within it
    for Q in itertools.combinations(pts,5):
        if all(frozenset(t) in S for t in itertools.combinations(Q,3)): return True
    return False
if __name__=="__main__":
    tot=agree=0; bfail=0; ncfg=0; mis=[]
    for f in sys.argv[1:]:
        cs=pickle.load(open(f,'rb')); K=int(f.split('_')[1])
        for conf in cs:
            ncfg+=1; N=1+max(max(k) for k in conf); free=[]
            for c in range(K):
                bad=badtriples(K,N,conf,((c-1)%K,c)); col=two_col(N,bad); k5=has_k5(N,bad)
                tot+=1; agree+=(col==(not k5)); free.append(not k5)
                if col!=(not k5): mis.append((f,c,col,k5))
            if not any(free): bfail+=1
    print('(class,config) pairs',tot,'| 2-colourable <=> K5-free in',agree,'| configs with every class containing a bad 5-set:',bfail,'of',ncfg)
    print('mismatches',mis[:5])
