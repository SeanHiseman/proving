import sys, math, random, itertools
from geomcheck2 import upper2
from geomcheck import random_cfg
from tau import prep
def edge_types(S,n):
    K=2*n-1; N=len(S)
    V,te=prep(S,n)
    adj={}
    for i,j,wt in te: adj.setdefault(i,[]).append(j)
    # reachability closure to find which straddle edges lie on a cycle
    def reach(a,b):
        seen={a}; st=[a]
        while st:
            x=st.pop()
            if x==b: return True
            for y in adj.get(x,[]):
                if y not in seen: seen.add(y); st.append(y)
        return False
    # need ticks: recompute hpot-based ticks: reuse prep internals by recomputing quickly
    return V,te,reach
random.seed(5)
import tau as T
def analyze(S,n):
    K=2*n-1; N=len(S)
    # replicate prep but keep hpot
    import math
    TWO_PI=2*math.pi
    V=[(p,q) for p in range(N) for q in range(N) if p!=q]; idx={v:i for i,v in enumerate(V)}
    ang=[(math.atan2((S[q]-S[p]).imag,(S[q]-S[p]).real)-math.pi/2) for (p,q) in V]
    phi0=random.uniform(0.01,math.pi-0.01); pt=[(a-phi0)%TWO_PI for a in ang]; sbit=[1 if x>math.pi else 0 for x in pt]
    edges=[]
    for i,(a,b) in enumerate(V):
        for j,(c,d) in enumerate(V):
            if i==j: continue
            sh={a,b}&{c,d}
            if len(sh)!=1: continue
            p=sh.pop(); dphi=(ang[j]-ang[i])%TWO_PI
            if not (1e-12<dphi<math.pi-1e-12): continue
            edges.append((i,j,0 if (b==p)==(d==p) else 1,1 if pt[j]<pt[i] else 0,p))
    psi=[0]*len(V)
    for it in range(len(V)+2):
        ch=False
        for i,j,wt,wrap,p in edges:
            if psi[i]+wt-K*wrap>psi[j]: psi[j]=psi[i]+wt-K*wrap; ch=True
        if not ch: break
    hp=[psi[i]+psi[idx[(V[i][1],V[i][0])]]+K*sbit[i] for i in range(len(V))]
    tick=[h%(2*K) for h in hp]
    tadj={}; strad=[]
    for i,j,wt,wrap,p in edges:
        D=hp[j]-hp[i]+2*K*wrap
        if (wt==1 and D==2) or (wt==0 and D==0):
            tadj.setdefault(i,[]).append(j)
            if wt==1: strad.append((i,j,p))
    def reach(a,b):
        seen={a}; st=[a]
        while st:
            x=st.pop()
            if x==b: return True
            for y in tadj.get(x,[]):
                if y not in seen: seen.add(y); st.append(y)
        return False
    used={}
    for i,j,p in strad:
        if not reach(j,i): continue
        # rays at p: event (p,a) -> ray dir tick; event (a,p) -> ray dir tick+K
        def ray(e):
            return tick[e] if V[e][0]==p else (tick[e]+K)%(2*K)
        r1,r2=ray(i),ray(j)
        # normalize to (chat-1, chat+1+K): find chat with {r1,r2}=={chat-1,chat+1+K}
        for ch in range(2*K):
            if {r1,r2}=={(ch-1)%(2*K),(ch+1+K)%(2*K)}: break
        c=ch%K; typ=0 if ch<K else 1
        used.setdefault(c,set()).add(typ)
    return used
for n in (4,5):
    print('upper2 n',n,sorted((c,sorted(t)) for c,t in analyze(upper2(n),n).items()))
for n,N in ((4,9),(4,10)):
    for tr in range(6):
        S=random_cfg(n,N,tries=8000)
        if S is None: continue
        u=analyze(S,n)
        print('random n',n,'N',N,'classes with tight straddles',len(u),'both types at classes',[c for c,t in u.items() if len(t)==2])
