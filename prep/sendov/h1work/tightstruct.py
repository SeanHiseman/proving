import sys, math, random, itertools
from geomcheck2 import upper2
from tau import prep, has_tight
random.seed(3)
for n in (4,5):
    S=upper2(n); N=len(S); V,te=prep(S,n)
    nA=2**(n-2); nB=2**(n-2); nC=2**(n-3)
    lab=lambda p: ('A%d'%p) if p<nA else (('B%d'%(p-nA)) if p<nA+nB else ('C%d'%(p-nA-nB)))
    full=set(range(N))
    # points whose removal kills all tight cycles alone? and which points lie on some tight cycle
    on=[]
    for p in range(N):
        # p lies on a tight cycle iff there is a tight cycle using an event incident to p: check by restricting tight edges to those whose hop point... approximate: removing p changes nothing?
        pass
    # minimal hitting sets of size tau
    tau=None; sets=[]
    for r in range(0,N+1):
        for X in itertools.combinations(range(N),r):
            if not has_tight(V,te,full-set(X)): sets.append(X)
        if sets: tau=r; break
    print('n',n,'tau',tau,'#min hitting sets',len(sets))
    for X in sets[:12]: print('  ',[lab(p) for p in X])
    # does each cluster pair alone have tight cycles?
    A=set(range(nA)); B=set(range(nA,nA+nB)); C=set(range(nA+nB,N))
    for name,T in (('A',A),('B',B),('C',C),('AB',A|B),('AC',A|C),('BC',B|C)):
        print('  subset',name,'size',len(T),'has tight cycle:',has_tight(V,te,T))
