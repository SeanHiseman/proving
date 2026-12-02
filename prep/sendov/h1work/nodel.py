# CP-SAT search (linear model) for configurations where no point is deletable: F(S\q) < F(S) for all q.
import sys, itertools
from ortools.sat.python import cp_model
def kap(K,mask):
    cs=[c for c in range(K) if mask>>c&1]
    if not cs: return -1
    gaps=[(cs[(i+1)%len(cs)]-cs[i])%K or K for i in range(len(cs))]
    return sum(max(0,g//2-1) for g in gaps)
K=int(sys.argv[1]); N=int(sys.argv[2]); T=float(sys.argv[3]) if len(sys.argv)>3 else 600
m=cp_model.CpModel()
t={}
for i,j in itertools.combinations(range(N),2):
    t[i,j]=m.NewIntVar(0,K-1,f't{i}_{j}')
def lab(i,j): return t[min(i,j),max(i,j)]
tab=[]
for a in range(K):
    for b in range(K):
        if abs(a-b)<2: continue
        for c in range(min(a,b),max(a,b)+1):
            if {a,b}=={0,K-1} and c in (0,K-1): continue
            tab.append((a,b,c))
for i,j,k in itertools.combinations(range(N),3):
    m.AddAllowedAssignments([t[i,j],t[j,k],t[i,k]],tab)
# eq[i,j,c]
eq={}
for i,j in itertools.combinations(range(N),2):
    for c in range(K):
        b=m.NewBoolVar(''); m.Add(t[i,j]==c).OnlyEnforceIf(b); m.Add(t[i,j]!=c).OnlyEnforceIf(b.Not()); eq[i,j,c]=b
def E(i,j,c): return eq[min(i,j),max(i,j),c]
masktab=[(msk,2**kap(K,msk) if msk else 0) for msk in range(1<<K)]
def weight(p,excl):
    others=[q for q in range(N) if q!=p and q not in excl]
    bits=[]
    for c in range(K):
        u=m.NewBoolVar(''); ls=[E(p,q,c) for q in others]
        m.AddBoolOr(ls).OnlyEnforceIf(u); 
        for l in ls: m.AddImplication(l,u)
        bits.append(u)
    msk=m.NewIntVar(0,(1<<K)-1,''); m.Add(msk==sum(bits[c]*(1<<c) for c in range(K)))
    w=m.NewIntVar(0,2**K,''); m.AddAllowedAssignments([msk,w],masktab)
    return w
W={p:weight(p,()) for p in range(N)}
Ftot=sum(W.values())
for q in range(N):
    Fq=sum(weight(p,(q,)) for p in range(N) if p!=q)
    m.Add(Fq<=Ftot-1)
s=cp_model.CpSolver(); s.parameters.num_workers=8; s.parameters.max_time_in_seconds=T
r=s.Solve(m); print(K,N,s.StatusName(r),round(s.WallTime(),1))
if r in (cp_model.OPTIMAL,cp_model.FEASIBLE):
    for i in range(N): print(' '.join('.' if j<=i else str(s.Value(t[i,j])) for j in range(N)))
    print('weights',[s.Value(W[p]) for p in range(N)])
