# Sanity check of the geometric reduction: real point set with all angles < pi - pi/n
# -> crossing graph -> Bellman-Ford potential (M = K = 2n-1) -> hpot -> delta -> check D(K) triangle constraints.
import sys, math, random, itertools
import numpy as np
TWO_PI=2*math.pi
def angle(x,z,y):
    a=x-z; b=y-z
    c=(a.real*b.real+a.imag*b.imag)/(abs(a)*abs(b)); return math.acos(max(-1,min(1,c)))
def maxangle(S):
    return max(angle(S[i],S[k],S[j]) for k in range(len(S)) for i,j in itertools.combinations([x for x in range(len(S)) if x!=k],2))
def run(S,n):
    K=2*n-1; N=len(S)
    V=[(p,q) for p in range(N) for q in range(N) if p!=q]
    idx={v:i for i,v in enumerate(V)}
    ang=[ (math.atan2((S[q]-S[p]).imag,(S[q]-S[p]).real)-math.pi/2) for (p,q) in V]
    phi0=random.uniform(0.01,math.pi-0.01)
    pt=[ (a-phi0)%TWO_PI for a in ang]
    sbit=[1 if x>math.pi else 0 for x in pt]
    edges=[]
    for i,(a,b) in enumerate(V):
        for j,(c,d) in enumerate(V):
            if i==j: continue
            shared=({a,b}&{c,d})
            if len(shared)!=1: continue
            p=shared.pop()
            dphi=(ang[j]-ang[i])%TWO_PI
            if not (1e-12<dphi<math.pi-1e-12): continue
            sgn_u=(b==p); sgn_v=(d==p)
            wt=0 if sgn_u==sgn_v else 1
            wrap=1 if pt[j]<pt[i] else 0
            edges.append((i,j,wt-K*wrap))   # gain; psi(v) >= psi(u) + gain
    psi=[0]*len(V)
    for it in range(len(V)+2):
        ch=False
        for i,j,g in edges:
            if psi[i]+g>psi[j]: psi[j]=psi[i]+g; ch=True
        if not ch: break
    else:
        return 'POSITIVE CYCLE (uncrossing bound violated?)'
    if ch: return 'POSITIVE CYCLE'
    hpot=[psi[i]+psi[idx[(V[i][1],V[i][0])]]+K*sbit[i] for i in range(len(V))]
    delta={}
    for i,(p,q) in enumerate(V): delta[p,q]=hpot[i]%(2*K)
    bad=0
    for p,q in V:
        if (delta[q,p]-delta[p,q])%(2*K)!=K: return 'ANTISYM FAIL'
    def cyc(a,b): d=(a-b)%(2*K); return min(d,2*K-d)
    for x,y,z in itertools.combinations(range(N),3):
        ax=cyc(delta[x,y],delta[x,z]); ay=cyc(delta[y,x],delta[y,z]); az=cyc(delta[z,x],delta[z,y])
        if max(ax,ay,az)>K-2 or ax+ay+az!=K: bad+=1
    return 'ok' if bad==0 else f'TRIANGLE FAIL {bad}'
def random_cfg(n,N,tries=4000):
    lim=math.pi-math.pi/n
    S=[complex(random.gauss(0,1),random.gauss(0,1)) for _ in range(N)]
    # hill-climb to reduce max angle
    cur=maxangle(S)
    for t in range(tries):
        if cur<lim-1e-6: return S
        k=random.randrange(N); old=S[k]
        S[k]=old+complex(random.gauss(0,0.3),random.gauss(0,0.3))*random.choice([1,0.1,0.01])
        new=maxangle(S)
        if new<=cur: cur=new
        else: S[k]=old
    return S if cur<lim-1e-6 else None
if __name__=="__main__":
    n=int(sys.argv[1]); N=int(sys.argv[2]); trials=int(sys.argv[3])
    res={}
    got=0
    for t in range(trials):
        S=random_cfg(n,N)
        if S is None: continue
        got+=1
        r=run(S,n); res[r]=res.get(r,0)+1
    print('n',n,'N',N,'configs',got,res)
