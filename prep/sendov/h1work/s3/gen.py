# Generate diverse realizable D(K) configurations of size N: outer clique SAT (with triangle-unrealizable triples
# excluded) under random assumptions, inner trisat.check; unrealizable cliques get their core blocked.
import sys, random, pickle, time
from pysat.formula import IDPool
from pysat.solvers import Solver
from pysat.card import CardEnc, EncType
from cliques import graph
from trisat import check
from cegar import inner
def configs(K,N,count,seed=1,force=3,verbose=False):
    V,adj=graph(K); n=len(V); rnd=random.Random(seed)
    pool=IDPool(); z=[pool.id(('z',v)) for v in range(n)]; cl=[]
    for u in range(n):
        for v in range(u+1,n):
            if not (adj[u]>>v)&1: cl.append([-z[u],-z[v]])
    try:
        for (u,v,w) in pickle.load(open('badtri_%d.pkl'%K,'rb')): cl.append([-z[u],-z[v],-z[w]])
    except FileNotFoundError: pass
    cl+=CardEnc.atleast(z,bound=N,vpool=pool,encoding=EncType.seqcounter).clauses
    S=Solver(name='cadical195',bootstrap_with=cl); out=[]; seen=set(); tries=0
    while len(out)<count and tries<50*count:
        tries+=1
        assum=[z[v] for v in rnd.sample(range(n),force)]
        if not S.solve(assumptions=assum): continue
        m=S.get_model(); ch=[v for v in range(n) if m[z[v]-1]>0][:N] if False else [v for v in range(n) if m[z[v]-1]>0]
        ch=ch[:N] if len(ch)>N else ch
        key=frozenset(ch)
        if key in seen: continue
        conf=check(K,[V[v] for v in ch])
        if conf is None:
            core=inner(K,[V[v] for v in ch]); S.add_clause([-z[ch[p]] for p in core]); continue
        seen.add(key); out.append(conf)
        S.add_clause([-z[v] for v in ch])   # do not return the same clique again
        if verbose: print('  got config',len(out),flush=True)
    return out
if __name__=="__main__":
    K=int(sys.argv[1]); N=int(sys.argv[2]); cnt=int(sys.argv[3])
    t0=time.time(); cs=configs(K,N,cnt,verbose=True)
    pickle.dump(cs,open('confs_%d_%d.pkl'%(K,N),'wb')); print(len(cs),'configs',round(time.time()-t0,1),'s')
