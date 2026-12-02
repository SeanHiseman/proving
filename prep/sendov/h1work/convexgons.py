import sys, itertools, math, random
from geomcheck2 import upper2
from tau import prep, has_tight
def orient(a,b,c):
    return (b.real-a.real)*(c.imag-a.imag)-(b.imag-a.imag)*(c.real-a.real)
def convex_position(P):
    # all points are vertices of their convex hull (strict)
    n=len(P)
    for i in range(n):
        # point i is in convex position iff not inside triangle of others... use hull test: exists line through P[i] with all others strictly on one side
        others=[P[j] for j in range(n) if j!=i]
        angs=sorted(math.atan2((q-P[i]).imag,(q-P[i]).real) for q in others)
        gaps=[(angs[(k+1)%len(angs)]-angs[k])%(2*math.pi) for k in range(len(angs))]
        if len(angs)==1: continue
        if max(gaps)<=math.pi+1e-15: return False
    return True
random.seed(3)
for n in (3,4):
    S=upper2(n); N=len(S); K=2*n-1
    gons=[X for X in itertools.combinations(range(N),K) if convex_position([S[i] for i in X])]
    print('n',n,'N',N,'#convex',K,'-gons:',len(gons))
    # min hitting set of convex K-gons
    for r in range(0,N+1):
        hs=[X for X in itertools.combinations(range(N),r) if all(set(X)&set(g) for g in gons)]
        if hs: print('  min hitting set of convex gons size',r,'count',len(hs),'e.g.',hs[:4]); break
    V,te=prep(S,n)
    # is every hitting set of convex gons also a hitting set of tight cycles?
    full=set(range(N))
    bad=[X for X in hs if has_tight(V,te,full-set(X))]
    print('  of those, still containing a tight cycle:',len(bad))
