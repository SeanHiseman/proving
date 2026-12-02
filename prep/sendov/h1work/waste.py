# For a configuration, at class c: compute codes in 3-coding and 5-coding, list DS points and wasted codes.
import sys, itertools, random
from pysat.solvers import Solver
from lmodel import encode
K=int(sys.argv[1]); N=int(sys.argv[2]); seed=int(sys.argv[3]); K2=2*K; m=(K-1)//2
random.seed(seed)
cl,pool,T=encode(K,N)
with Solver(name='cadical195',bootstrap_with=cl) as s:
    s.set_phases([v if random.random()<0.5 else -v for v in range(1,pool.top+1)])
    s.solve(); md=set(l for l in s.get_model() if l>0)
t={(i,j):x for i,j in itertools.combinations(range(N),2) for x in range(K) if T(i,j,x) in md}
D={}
for (i,j),x in t.items(): D[i,j]=x; D[j,i]=(x+K)%K2
R={p:set(D[p,q] for q in range(N) if q!=p) for p in range(N)}
def sign_in(p,classes):
    # bucket given as list of classes in order; direction-based sign: '+' if ray at c (c in [cls]) taken as direction value base, '-' if c+K
    s=set()
    for (c,plusdir) in classes:
        if plusdir in R[p]: s.add('+')
        if (plusdir+K)%K2 in R[p]: s.add('-')
    assert len(s)<=1,(p,classes,s)
    return s.pop() if s else '*'
def codes(c):
    # 5-coding: B_L dirs c-2,c-1 ; B_0 dir c ; B_R dirs c+1,c+2 ; outer buckets dirs (c+3,c+4),...
    BL=[(None,(c-2)%K2),(None,(c-1)%K2)]; B0=[(None,c%K2)]; BR=[(None,(c+1)%K2),(None,(c+2)%K2)]
    outer=[[(None,(c+3+2*i)%K2),(None,(c+4+2*i)%K2)] for i in range(m-2)]
    return [BL,B0,BR]+outer
def codes3(c):
    W=[(None,(c-1)%K2),(None,c%K2),(None,(c+1)%K2)]
    outer=[[(None,(c+2+2*i)%K2),(None,(c+3+2*i)%K2)] for i in range(m-1)]
    return [W]+outer
for c in range(K):
    DS=[p for p in range(N) if {(c-2)%K2,(c+K)%K2,(c+2)%K2}<=R[p] or {(c-2+K)%K2,c%K2,(c+2+K)%K2}<=R[p]]
    Str=[p for p in range(N) if ((c-1)%K2 in R[p] and (c+1+K)%K2 in R[p]) or ((c-1+K)%K2 in R[p] and (c+1)%K2 in R[p])]
    # 5-coding cylinders
    B5=codes(c); allc5=list(itertools.product('+-',repeat=len(B5)))
    zz=lambda code: code[:3] in (('+','-','+'),('-','+','-'))
    cov5=set()
    for p in range(N):
        pat=[sign_in(p,b) for b in B5]
        for code in allc5:
            if all(pc=='*' or pc==cc for pc,cc in zip(pat,code)) and not zz(code): cov5.add(code)
    W2_unused=sum(1 for code in allc5 if not zz(code) and code not in cov5)
    B3=codes3(c)
    cov3=set(); 
    for p in range(N):
        if p in Str: continue
        pat=[sign_in(p,b) for b in B3]
        for code in itertools.product('+-',repeat=len(B3)):
            if all(pc=='*' or pc==cc for pc,cc in zip(pat,code)): cov3.add(code)
    W1_unused=2**m-len(cov3)
    print('class',c,'|DS|',len(DS),'|Str|',len(Str),'unused codes: 3-coding',W1_unused,' 5-coding(non-zz)',W2_unused, ' DS points',DS)
print('---- detail ----')
for c in range(K):
    DS=[p for p in range(N) if {(c-2)%K2,(c+K)%K2,(c+2)%K2}<=R[p] or {(c-2+K)%K2,c%K2,(c+2+K)%K2}<=R[p]]
    if not DS: continue
    B5=codes(c); allc5=list(itertools.product('+-',repeat=len(B5)))
    zz=lambda code: code[:3] in (('+','-','+'),('-','+','-'))
    cov5=set()
    for p in range(N):
        pat=[sign_in(p,b) for b in B5]
        for code in allc5:
            if all(pc=='*' or pc==cc for pc,cc in zip(pat,code)) and not zz(code): cov5.add(code)
    unused=[''.join(code) for code in allc5 if not zz(code) and code not in cov5]
    B3=codes3(c); cov3=set()
    Str=[p for p in range(N) if ((c-1)%K2 in R[p] and (c+1+K)%K2 in R[p]) or ((c-1+K)%K2 in R[p] and (c+1)%K2 in R[p])]
    for p in range(N):
        if p in Str: continue
        pat=[sign_in(p,b) for b in B3]
        for code in itertools.product('+-',repeat=len(B3)):
            if all(pc=='*' or pc==cc for pc,cc in zip(pat,code)): cov3.add(code)
    unused3=[''.join(code) for code in itertools.product('+-',repeat=len(B3)) if code not in cov3]
    print('class',c,'DS codes(5):',{p:''.join(sign_in(p,b) for b in B5) for p in DS},' unused5:',unused,' DS codes(3):',{p:''.join(sign_in(p,b) for b in B3) for p in DS},' unused3:',unused3)
