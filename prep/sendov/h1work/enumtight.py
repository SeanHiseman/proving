import sys, itertools, random
from pysat.solvers import Solver
from lmodel import encode
K=int(sys.argv[1]); N=int(sys.argv[2]); random.seed(int(sys.argv[3])); K2=2*K
cl,pool,T=encode(K,N)
with Solver(name='cadical195',bootstrap_with=cl) as s:
    s.set_phases([v if random.random()<0.5 else -v for v in range(1,pool.top+1)])
    s.solve(); md=set(l for l in s.get_model() if l>0)
t={(i,j):a for i,j in itertools.combinations(range(N),2) for a in range(K) if T(i,j,a) in md}
D={}
for (i,j),a in t.items(): D[i,j]=a; D[j,i]=(a+K)%K2
ev=[(x,y) for x in range(N) for y in range(N) if x!=y]
out={e:[] for e in ev}
for p in range(N):
    inc=[(e,0) for e in ev if e[0]==p]+[(e,1) for e in ev if e[1]==p]
    for (u,tu),(v,tv) in itertools.permutations(inc,2):
        d=(D[v]-D[u])%K2
        if d==2 and tu!=tv:
            ch=(D[u]+1)%K2 if tu==0 else (D[u]+1+K)%K2  # signed class of straddle (normalized + type)
            out[u].append((v,'S',p,ch%K,0 if ch<K else 1))
        elif d==0 and tu==tv: out[u].append((v,'Z',p,None,None))
# enumerate tight cycles starting from events at tick 0 or 1 (each cycle passes some event of tick parity); canonical: start at min event id with smallest tick in its parity class
cycles=set()
def dfs(start,cur,nS,path,visited):
    if nS==K:
        if cur==start: cycles.add(tuple(path)); 
        return
    for (v,kind,p,c,typ) in out[cur]:
        if kind=='S':
            if v==start and nS+1!=K: continue
            dfs(start,v,nS+1,path+[(c,typ,p)],visited)
        else:
            if v in visited: continue
            dfs(start,v,nS,path,visited|{v})
        if len(cycles)>400: return
for st in ev:
    if D[st] in (0,1): dfs(st,st,0,[],{st})
pats={}
for cyc in cycles:
    pat=tuple(sorted((c,typ) for c,typ,p in cyc))
    pats.setdefault(pat,[]).append(cyc)
print('config labels:'); 
for i in range(N): print(' '.join('.' if j<=i else str(t[i,j]) for j in range(N)))
print('#tight cycles found',len(cycles),'#distinct type patterns',len(pats))
for pat,cs in list(pats.items())[:12]:
    print(' types by class:',''.join('+-'[typ] for c,typ in sorted(pat)),' example pivots:',[p for c,typ,p in cs[0]])
