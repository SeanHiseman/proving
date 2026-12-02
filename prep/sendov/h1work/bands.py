# For real configs: enumerate pure tight cycles (straddle hops only) via layered DP, compute pivot ranks over time.
import sys, math, random, itertools
from geomcheck2 import upper2
TWO_PI=2*math.pi
def setup(S,n,seed=3):
    random.seed(seed)
    K=2*n-1; N=len(S)
    V=[(p,q) for p in range(N) for q in range(N) if p!=q]; idx={v:i for i,v in enumerate(V)}
    ang=[(math.atan2((S[q]-S[p]).imag,(S[q]-S[p]).real)-math.pi/2)%TWO_PI for (p,q) in V]
    phi0=random.uniform(0.01,math.pi-0.01); pt=[(a-phi0)%TWO_PI for a in ang]; sbit=[1 if x>math.pi else 0 for x in pt]
    edges=[]
    for i,(a,b) in enumerate(V):
        for j,(c,d) in enumerate(V):
            if i==j: continue
            sh={a,b}&{c,d}
            if len(sh)!=1: continue
            p=sh.pop(); dphi=(ang[j]-ang[i])%TWO_PI
            if not (1e-12<dphi<math.pi-1e-12): continue
            edges.append((i,j,0 if (b==p)==(d==p) else 1,1 if pt[j]<pt[i] else 0,p,dphi))
    psi=[0]*len(V)
    for it in range(len(V)+2):
        ch=False
        for i,j,wt,wrap,p,dp in edges:
            if psi[i]+wt-K*wrap>psi[j]: psi[j]=psi[i]+wt-K*wrap; ch=True
        if not ch: break
    hp=[psi[i]+psi[idx[(V[i][1],V[i][0])]]+K*sbit[i] for i in range(len(V))]
    strad=[(i,j,p,dp) for i,j,wt,wrap,p,dp in edges if wt==1 and hp[j]-hp[i]+2*K*wrap==2]
    return V,ang,hp,strad,K
def rank_of(S,p,t):
    fp=(S[p]*complex(math.cos(t),-math.sin(t))).real
    return sum(1 for x in range(len(S)) if x!=p and (S[x]*complex(math.cos(t),-math.sin(t))).real>fp)
def pure_cycles(V,hp,strad,K,limit=2000):
    out={}
    for i,j,p,dp in strad: out.setdefault(i,[]).append((j,p,dp))
    cycles=[]
    starts=[i for i in out if hp[i]%2==0]
    def dfs(start,cur,path,depth):
        if len(cycles)>=limit: return
        if depth==K:
            if cur==start: cycles.append(list(path))
            return
        for j,p,dp in out.get(cur,[]):
            if depth<K-1 and j==start: continue
            path.append((cur,j,p,dp)); dfs(start,j,path,depth+1); path.pop()
    for s in starts: dfs(s,s,[],0)
    return cycles
if __name__=="__main__":
    n=int(sys.argv[1]); S=upper2(n); V,ang,hp,strad,K=setup(S,n)
    cyc=pure_cycles(V,hp,strad,K)
    print('n',n,'#pure tight cycles found',len(cyc))
    bands={}
    for c in cyc:
        ranks=set()
        for (u,v,p,dp) in c:
            t=ang[u]+dp/2   # mid-time of hop
            ranks.add(rank_of(S,p,t))
        bands[tuple(sorted(ranks))]=bands.get(tuple(sorted(ranks)),0)+1
    print('rank sets along cycles (mid-hop ranks):',bands)
