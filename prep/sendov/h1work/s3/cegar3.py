# Parallel CEGAR for "no D(K) configuration with `target` points" (hull-normalised).
# Each worker appends its cores to cores_<K>_<target>/w<id>.txt and loads all other workers' cores each iteration.
# Worker 0 (master) uses no assumptions: its UNSAT is the result. Helpers (id>0) solve under random assumptions
# (`force` random vertices forced into the clique) to find different cores; on UNSAT they redraw.
import sys, time, pickle, os, random, glob
from pysat.formula import IDPool
from pysat.solvers import Solver
from pysat.card import CardEnc, EncType
from cliques import graph
from cegar import inner
K=int(sys.argv[1]); target=int(sys.argv[2]); wid=int(sys.argv[3]); force=int(sys.argv[4]) if len(sys.argv)>4 else 3
d='cores_%d_%d'%(K,target); os.makedirs(d,exist_ok=True)
V,adj=graph(K); n=len(V); rnd=random.Random(1000+wid)
pool=IDPool(); z=[pool.id(('z',v)) for v in range(n)]; cl=[]
w0=V.index(sum(1<<x for x in range(K-1))); cl.append([z[w0]])
# second hull word (WLOG after rotation+reflection): the last point of the sweep order has rays in [K,2K-2]=H_K
# or [K+1,2K-1]=H_{K+1}; reflection d -> K-2-d fixes H_0 and swaps H_{K-1}, H_{K+1}.
def Hw(x): return sum(1<<((x+i)%(2*K)) for i in range(K-1))
if os.environ.get('HULL2'): cl.append([z[V.index(Hw(K))],z[V.index(Hw(K+1))]])
for u in range(n):
    for v in range(u+1,n):
        if not (adj[u]>>v)&1: cl.append([-z[u],-z[v]])
for (u,v,w) in pickle.load(open('badtri_%d.pkl'%K,'rb')): cl.append([-z[u],-z[v],-z[w]])
cl+=CardEnc.atleast(z,bound=target,vpool=pool,encoding=EncType.seqcounter).clauses
S=Solver(name='glucose4' if wid%2 else 'cadical195',bootstrap_with=cl)
pos={}
def load():
    k=0
    for f in glob.glob(os.path.join(d,'w*.txt'))+(['c%d_%d.txt'%(K,target)] if os.path.exists('c%d_%d.txt'%(K,target)) else []):
        if os.path.basename(f)=='w%d.txt'%wid: continue
        with open(f) as fh:
            fh.seek(pos.get(f,0)); data=fh.read()
            last=data.rfind('\n')
            if last<0: continue
            for line in data[:last].split('\n'):
                if line.strip(): S.add_clause([-z[int(x)] for x in line.split()]); k+=1
            pos[f]=pos.get(f,0)+len(data[:last+1].encode())
    return k
mine=open(os.path.join(d,'w%d.txt'%wid),'a'); it=0; t0=time.time(); tot=load()
print('worker',wid,'K',K,'target',target,'loaded',tot,flush=True)
assum=[]
while True:
    if os.path.exists(os.path.join(d,'DONE')): print('worker',wid,'stopping: DONE flag',flush=True); break
    if wid>0 and not assum: assum=[z[v] for v in rnd.sample(range(n),force)]
    r=S.solve(assumptions=assum)
    if not r:
        if wid==0:
            print('K',K,'N',target,'NO CONFIGURATION (hull-normalised): L(K) <',target,'| iterations',it,'cores loaded',tot,round(time.time()-t0,1),'s',flush=True); open(os.path.join(d,'DONE'),'w').write('unsat'); break
        assum=[]; tot+=load(); continue
    m=S.get_model(); ch=[v for v in range(n) if m[z[v]-1]>0]
    core=inner(K,[V[v] for v in ch]); it+=1
    if core is None:
        print('K',K,'N',target,'CONFIGURATION EXISTS (worker',wid,')',flush=True); print('clique',ch,flush=True); open(os.path.join(d,'DONE'),'w').write('sat'); break
    b=[ch[p] for p in core]; S.add_clause([-z[v] for v in b]); mine.write(' '.join(map(str,b))+'\n'); mine.flush()
    tot+=1+load()
    if wid>0 and it%3==0: assum=[]
    if it%10==0: print('  worker',wid,'it',it,'cores known',tot,round(time.time()-t0,1),'s',flush=True)
