import sys, math, random, itertools
from geomcheck2 import upper2
TWO_PI=2*math.pi
def tight_structure(S,n,seed=3):
    random.seed(seed)
    K=2*n-1; N=len(S)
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
    out=[]
    for i,j,p in strad:
        if not reach(j,i): continue
        ray=lambda e: tick[e] if V[e][0]==p else (tick[e]+K)%(2*K)
        r1,r2=ray(i),ray(j)
        for chh in range(2*K):
            if {r1,r2}=={(chh-1)%(2*K),(chh+1+K)%(2*K)}: break
        a=V[i][1] if V[i][0]==p else V[i][0]; b=V[j][1] if V[j][0]==p else V[j][0]
        out.append((chh%K, 0 if chh<K else 1, p, a, b, tick[i]%2))
    return out
if __name__=="__main__":
    n=int(sys.argv[1]); S=upper2(n); N=len(S)
    nA=2**(n-2); nB=2**(n-2)
    lab=lambda p: ('A%d'%p) if p<nA else (('B%d'%(p-nA)) if p<nA+nB else ('C%d'%(p-nA-nB)))
    st=tight_structure(S,n)
    from collections import defaultdict
    by=defaultdict(set)
    for c,b,p,a,bb,par in st: by[(c,b)].add((lab(p),lab(a),lab(bb)))
    for key in sorted(by): print('class',key[0],'bend',key[1],':',sorted(by[key]))
