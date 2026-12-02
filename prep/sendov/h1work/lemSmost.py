# Search: class c=m (middle label) is a most-used class, and |Str_c| >= 2^(m-2)+1.
import sys, itertools
from ortools.sat.python import cp_model
K=int(sys.argv[1]); N=int(sys.argv[2]); T=float(sys.argv[3]); mode=sys.argv[4] if len(sys.argv)>4 else 'max'
mm=(K-1)//2; c=mm; need=2**(mm-2)+1
m=cp_model.CpModel()
t={}
for i,j in itertools.combinations(range(N),2): t[i,j]=m.NewIntVar(0,K-1,'')
tab=[]
for a in range(K):
    for b in range(K):
        if abs(a-b)<2: continue
        for x in range(min(a,b),max(a,b)+1):
            if {a,b}=={0,K-1} and x in (0,K-1): continue
            tab.append((a,b,x))
for i,j,k in itertools.combinations(range(N),3): m.AddAllowedAssignments([t[i,j],t[j,k],t[i,k]],tab)
eq={}
for (i,j),v in t.items():
    for a in range(K):
        b=m.NewBoolVar(''); m.Add(v==a).OnlyEnforceIf(b); m.Add(v!=a).OnlyEnforceIf(b.Not()); eq[i,j,a]=b
use=[sum(eq[i,j,a] for i,j in t) for a in range(K)]
if mode=='max':
    for a in range(K): m.Add(use[c]>=use[a])
elif mode=='local':
    m.Add(use[c]>=use[c-1]); m.Add(use[c]>=use[c+1])
def has(p,lab,side):  # side 'R': right-label (p<q), 'L': left-label (q<p)
    ls=[eq[p,q,lab] for q in range(p+1,N)] if side=='R' else [eq[q,p,lab] for q in range(p)]
    b=m.NewBoolVar(''); 
    if ls: m.AddBoolOr(ls).OnlyEnforceIf(b); [m.AddImplication(l,b) for l in ls]
    else: m.Add(b==0)
    return b
S=[]
for p in range(N):
    a1=has(p,c-1,'R'); b1=has(p,c+1,'L'); a2=has(p,c-1,'L'); b2=has(p,c+1,'R')
    s1=m.NewBoolVar(''); m.AddBoolAnd([a1,b1]).OnlyEnforceIf(s1); m.AddBoolOr([a1.Not(),b1.Not()]).OnlyEnforceIf(s1.Not())
    s2=m.NewBoolVar(''); m.AddBoolAnd([a2,b2]).OnlyEnforceIf(s2); m.AddBoolOr([a2.Not(),b2.Not()]).OnlyEnforceIf(s2.Not())
    s=m.NewBoolVar(''); m.AddBoolOr([s1,s2]).OnlyEnforceIf(s); m.AddImplication(s1,s); m.AddImplication(s2,s); S.append(s)
m.Add(sum(S)>=need)
sv=cp_model.CpSolver(); sv.parameters.num_workers=8; sv.parameters.max_time_in_seconds=T
r=sv.Solve(m); print(K,N,mode,sv.StatusName(r),round(sv.WallTime(),1),flush=True)
if r in (cp_model.OPTIMAL,cp_model.FEASIBLE):
    for i in range(N): print(' '.join('.' if j<=i else str(sv.Value(t[i,j])) for j in range(N)))
    print('use',[sv.Value(u) for u in use],'str',[sv.Value(s) for s in S])
