# Real configurations: compute H1-potential (M=K=2n-1), symmetrized hpot, then real crossing-graph edges,
# D(u,v)=hpot(v)-hpot(u)+2K*wrap; tight edges: (wt=1,D=2) or (wt=0,D=0). Find tight cycles (winding>=1) per parity.
import sys, math, itertools, random, cmath
from geomcheck import random_cfg, maxangle
from geomcheck2 import upper2
TWO_PI=2*math.pi
def analyze(S,n):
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
            p=sh.pop()
            dphi=(ang[j]-ang[i])%TWO_PI
            if not (1e-12<dphi<math.pi-1e-12): continue
            wt=0 if (b==p)==(d==p) else 1
            wrap=1 if pt[j]<pt[i] else 0
            edges.append((i,j,wt,wrap))
    psi=[0]*len(V)
    for it in range(len(V)+2):
        ch=False
        for i,j,wt,wrap in edges:
            g=wt-K*wrap
            if psi[i]+g>psi[j]: psi[j]=psi[i]+g; ch=True
        if not ch: break
    hpot=[psi[i]+psi[idx[(V[i][1],V[i][0])]]+K*sbit[i] for i in range(len(V))]
    tadj={i:[] for i in range(len(V))}; tstr=[]
    for i,j,wt,wrap in edges:
        D=hpot[j]-hpot[i]+2*K*wrap
        assert 2*wt<=D<=K, (D,wt)
        if (wt==1 and D==2) or (wt==0 and D==0):
            tadj[i].append(j)
            if wt==1: tstr.append((i,j))
    res=set()
    for (u,v) in tstr:
        par=hpot[u]%2
        if par in res: continue
        seen={v}; st=[v]; found=False
        while st:
            x=st.pop()
            if x==u: found=True; break
            for y in tadj[x]:
                if y not in seen: seen.add(y); st.append(y)
        if found: res.add(par)
    return res
if __name__=="__main__":
    random.seed(1)
    for n in (4,5):
        for jit in (0,1e-6,1e-4):
            S=upper2(n,jit=jit)
            print('upper2 n',n,'jit',jit,'N',len(S),'tight parities',sorted(analyze(S,n)))
    for n,N in ((4,8),(4,9)):
        cnt={}
        for tr in range(15):
            S=random_cfg(n,N,tries=6000)
            if S is None: continue
            r=tuple(sorted(analyze(S,n))); cnt[r]=cnt.get(r,0)+1
        print('random n',n,'N',N,cnt)
