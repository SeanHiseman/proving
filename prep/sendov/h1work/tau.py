# Min number of points to delete so that no tight cycle remains (recompute on the subset using S's potential ticks).
import sys, math, random, itertools
from geomcheck2 import upper2
TWO_PI=2*math.pi
def prep(S,n):
    K=2*n-1; N=len(S)
    V=[(p,q) for p in range(N) for q in range(N) if p!=q]
    idx={v:i for i,v in enumerate(V)}
    ang=[(math.atan2((S[q]-S[p]).imag,(S[q]-S[p]).real)-math.pi/2) for (p,q) in V]
    phi0=random.uniform(0.01,math.pi-0.01)
    pt=[(a-phi0)%TWO_PI for a in ang]
    sbit=[1 if x>math.pi else 0 for x in pt]
    edges=[]
    for i,(a,b) in enumerate(V):
        for j,(c,d) in enumerate(V):
            if i==j: continue
            sh={a,b}&{c,d}
            if len(sh)!=1: continue
            p=sh.pop(); dphi=(ang[j]-ang[i])%TWO_PI
            if not (1e-12<dphi<math.pi-1e-12): continue
            wt=0 if (b==p)==(d==p) else 1
            wrap=1 if pt[j]<pt[i] else 0
            edges.append((i,j,wt,wrap))
    psi=[0]*len(V)
    for it in range(len(V)+2):
        ch=False
        for i,j,wt,wrap in edges:
            if psi[i]+wt-K*wrap>psi[j]: psi[j]=psi[i]+wt-K*wrap; ch=True
        if not ch: break
    hpot=[psi[i]+psi[idx[(V[i][1],V[i][0])]]+K*sbit[i] for i in range(len(V))]
    tedges=[]
    for i,j,wt,wrap in edges:
        D=hpot[j]-hpot[i]+2*K*wrap
        if (wt==1 and D==2) or (wt==0 and D==0): tedges.append((i,j,wt))
    return V,tedges
def has_tight(V,tedges,alive):
    ok=lambda i: V[i][0] in alive and V[i][1] in alive
    adj={}
    for i,j,wt in tedges:
        if ok(i) and ok(j): adj.setdefault(i,[]).append(j)
    for i,j,wt in tedges:
        if wt!=1 or not(ok(i) and ok(j)): continue
        seen={j}; st=[j]
        while st:
            x=st.pop()
            if x==i: return True
            for y in adj.get(x,[]):
                if y not in seen: seen.add(y); st.append(y)
    return False
random.seed(3)
for n in (3,4,5):
    S=upper2(n); N=len(S); V,te=prep(S,n)
    best=None
    for r in range(0,N+1):
        for X in itertools.combinations(range(N),r):
            if not has_tight(V,te,set(range(N))-set(X)): best=(r,X); break
        if best: break
    print('n',n,'N',N,'tau',best[0],'example hitting set',best[1],'target 2^(n-3)=',2**(n-3))
