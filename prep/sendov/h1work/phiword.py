# Per-point score Phi_p = sum_c ([p in DS_c] - e_p(c)) for the (I1)+(I2) identity.
# Words: f on Z/2K, f(d+K)=-f(d), values in {+1,-1,0}, no adjacent opposite signs, not all 0.
import sys, itertools
K=int(sys.argv[1]); m=(K-1)//2; K2=2*K
def words():
    for vals in itertools.product((1,-1,0),repeat=K):
        if not any(vals): continue
        f=list(vals)+[-v for v in vals]
        if any(f[d]*f[(d+1)%K2]==-1 for d in range(K2)): continue
        yield tuple(f)
def bit(f,dirs):
    s=set(f[d%K2] for d in dirs)-{0}
    if len(s)==2: return None   # ambiguous
    return s.pop() if s else 0
def straddle(f,c): return f[(c-1)%K2]!=0 and f[(c-1)%K2]==-f[(c+1)%K2]
def ds(f,c): return f[(c-2)%K2]!=0 and f[(c-2)%K2]==f[(c+2)%K2]==-f[c%K2]
def e(f,c):
    # (I1): buckets [c-1,c,c+1], then pairs
    tot=0
    if not straddle(f,c):
        bk=[[c-1,c,c+1]]+[[c+2+2*i,c+3+2*i] for i in range(m-1)]
        stars=sum(1 for b in bk if bit(f,b)==0)
        tot+=2**stars-1
    # (I2): [c-2,c-1],[c],[c+1,c+2], then pairs
    win=[bit(f,[c-2,c-1]),bit(f,[c]),bit(f,[c+1,c+2])]
    outer=[[c+3+2*i,c+4+2*i] for i in range(m-2)]
    so=sum(1 for b in outer if bit(f,b)==0)
    cnt=0
    for w in itertools.product((1,-1),repeat=3):
        if w in ((1,-1,1),(-1,1,-1)): continue
        if all(x==0 or x==y for x,y in zip(win,w)): cnt+=1
    cov=cnt*2**so
    tot+=cov-1-(1 if straddle(f,c) else 0)+(1 if ds(f,c) else 0)
    return tot
res={}
for f in words():
    r=sum(ds(f,c) for c in range(K)); E=sum(e(f,c) for c in range(K))
    phi=r-E
    res[f]=(phi,r,E)
pos=[(v,f) for f,v in res.items() if v[0]>0]
print('K',K,'words',len(res),'Phi>0 words',len(pos))
from collections import Counter
print('Phi distribution',sorted(Counter(v[0] for v in res.values()).items())[-8:])
def show(f): return ''.join({1:'+',-1:'-',0:'.'}[x] for x in f[:K])
for v,f in sorted(pos,reverse=True)[:30]: print(show(f),'Phi',v[0],'DS-classes',v[1],'waste',v[2])
