import sys, math, cmath
from geomcheck2 import upper2
from bands import setup, pure_cycles
def wind(poly,z):
    tot=0.0
    for i in range(len(poly)):
        a=poly[i]-z; b=poly[(i+1)%len(poly)]-z
        tot+=cmath.phase(b/a)
    return round(tot/(2*math.pi))
for n in (4,5):
    S=upper2(n); V,ang,hp,strad,K=setup(S,n)
    cyc=pure_cycles(V,hp,strad,K,limit=400)
    from collections import Counter
    res=Counter()
    for c in cyc:
        piv=[p for (u,v,p,dp) in c]
        poly=[]
        for p in piv:
            if not poly or poly[-1]!=p: poly.append(p)
        if len(poly)>1 and poly[0]==poly[-1]: poly.pop()
        on=set(poly)
        ws=[wind([S[p] for p in poly],S[x]) for x in range(len(S)) if x not in on]
        res[(len(on),min(ws) if ws else None,max(ws) if ws else None)]+=1
    print('n',n,'(#pivots, min winding of others, max winding):',dict(res))
