import sys, math, random, itertools
from geomcheck import random_cfg, maxangle
from geomcheck2 import upper2
TWO_PI=2*math.pi
def discretize(S,n,seed=1):
    rng=random.Random(seed)
    K=2*n-1; N=len(S)
    V=[(p,q) for p in range(N) for q in range(N) if p!=q]; idx={v:i for i,v in enumerate(V)}
    ang=[(math.atan2((S[q]-S[p]).imag,(S[q]-S[p]).real)-math.pi/2) for (p,q) in V]
    phi0=rng.uniform(0.01,math.pi-0.01); pt=[(a-phi0)%TWO_PI for a in ang]; sbit=[1 if x>math.pi else 0 for x in pt]
    edges=[]
    for i,(a,b) in enumerate(V):
        for j,(c,d) in enumerate(V):
            if i==j: continue
            sh={a,b}&{c,d}
            if len(sh)!=1: continue
            p=sh.pop(); dphi=(ang[j]-ang[i])%TWO_PI
            if not (1e-12<dphi<math.pi-1e-12): continue
            edges.append((i,j,0 if (b==p)==(d==p) else 1,1 if pt[j]<pt[i] else 0))
    psi=[0]*len(V)
    for it in range(len(V)+2):
        ch=False
        for i,j,wt,wrap in edges:
            if psi[i]+wt-K*wrap>psi[j]: psi[j]=psi[i]+wt-K*wrap; ch=True
        if not ch: break
    hp=[psi[i]+psi[idx[(V[i][1],V[i][0])]]+K*sbit[i] for i in range(len(V))]
    return {V[i]:hp[i]%(2*K) for i in range(len(V))}, K
def ds_counts(D,K,N):
    K2=2*K; R={p:set(D[p,q] for q in range(N) if q!=p) for p in range(N)}
    return [sum(1 for p in range(N) if {(c-2)%K2,(c+K)%K2,(c+2)%K2}<=R[p] or {(c-2+K)%K2,c%K2,(c+2+K)%K2}<=R[p]) for c in range(K)]
def test(S,n):
    D,K=discretize(S,n); N=len(S)
    ds=ds_counts(D,K,N)
    p,q=max(itertools.combinations(range(N),2),key=lambda pq: abs(S[pq[0]]-S[pq[1]]))
    c=D[p,q]%K
    return ds[c], min(ds), ds
for n in (4,5):
    S=upper2(n); print('upper2 n',n,'DS at diameter class / min DS / all:',test(S,n))
from collections import Counter
for n,N in ((4,7),(4,8)):
    cnt=Counter()
    for tr in range(25):
        S=random_cfg(n,N,tries=8000)
        if S is None: continue
        a,b,_=test(S,n); cnt[(a,b)]+=1
    print('random n',n,'N',N,'(DS at diameter class, min DS):',dict(cnt))
