# Exact check of L(K) <= target-1 (no D(K) configuration with `target` points), by CEGAR:
# outer SAT: pick `target` maximal sparse sets forming a clique of the separation graph
#            (every D(K) configuration gives one: extend each point's ray set to a maximal sparse set);
# inner SAT: full triangle constraints with directions restricted to the sets; on UNSAT take the
#            core (set of points whose pairwise existence clauses are needed) and block that sub-clique.
import sys, itertools, time
from pysat.formula import IDPool
from pysat.solvers import Solver
from pysat.card import CardEnc, EncType
from cliques import graph
from trisat import tri_ok, bits
def inner(K,sets):
    M=2*K; N=len(sets); pool=IDPool(); cl=[]; allowed={}
    sel=[pool.id(('e',p)) for p in range(N)]
    for p,q in itertools.combinations(range(N),2):
        Bq={(d+K)%M for d in bits(sets[q],M)}
        al=[d for d in bits(sets[p],M) if d in Bq]; allowed[p,q]=al
        vs=[pool.id((p,q,d)) for d in al]
        cl.append([-sel[p],-sel[q]]+vs)
        for x,y in itertools.combinations(vs,2): cl.append([-x,-y])
    for p,q,r in itertools.combinations(range(N),3):
        for a in allowed[p,q]:
            for b in allowed[q,r]:
                for c2 in allowed[p,r]:
                    if not tri_ok(a,b,(c2+K)%M,K):
                        cl.append([-pool.id((p,q,a)),-pool.id((q,r,b)),-pool.id((p,r,c2))])
    s=Solver(name='cadical195',bootstrap_with=cl)
    if s.solve(assumptions=sel): s.delete(); return None
    core=set(s.get_core())
    # deletion-minimise the core
    cur=[x for x in sel if x in core]
    i=0
    while i<len(cur):
        trial=cur[:i]+cur[i+1:]
        if not s.solve(assumptions=trial):
            cs=set(s.get_core()); cur=[x for x in trial if x in cs]
        else: i+=1
    s.delete()
    return [sel.index(x) for x in cur]
def run(K,target,hull=False,extra=0,dump=None):
    blocked=[]
    V,adj=graph(K); n=len(V)
    pool=IDPool(); z=[pool.id(('z',v)) for v in range(n)]; cl=[]
    if hull:
        # WLOG (rotation) the clique contains the hull word = arc of directions [0, K-2]
        w0=V.index(sum(1<<d for d in range(K-1))); cl.append([z[w0]])
    for u in range(n):
        for v in range(u+1,n):
            if not (adj[u]>>v)&1: cl.append([-z[u],-z[v]])
    cl+=CardEnc.atleast(z,bound=target,vpool=pool,encoding=EncType.seqcounter).clauses
    outer=Solver(name='cadical195',bootstrap_with=cl)
    it=0; t0=time.time(); coresizes={}
    while outer.solve():
        m=outer.get_model(); chosen=[v for v in range(n) if m[z[v]-1]>0]
        sets=[V[v] for v in chosen]
        core=inner(K,sets)
        it+=1
        if core is None:
            print('K',K,'N',target,'CONFIGURATION EXISTS (iteration',it,')',round(time.time()-t0,1),flush=True)
            return chosen
        coresizes[len(core)]=coresizes.get(len(core),0)+1
        outer.add_clause([-z[chosen[p]] for p in core]); blocked.append([chosen[p] for p in core])
        # extra cores: drop one point of each found core and look again (up to `extra` times)
        alive=list(range(len(chosen))); found=[core]
        for _ in range(extra):
            drop={c[len(c)//2] for c in found}
            alive=[p for p in alive if p not in drop]
            c2=inner(K,[sets[p] for p in alive])
            if c2 is None: break
            c2=[alive[p] for p in c2]; found=[c2]
            coresizes[len(c2)]=coresizes.get(len(c2),0)+1
            outer.add_clause([-z[chosen[p]] for p in c2]); blocked.append([chosen[p] for p in c2])
        if it%10==0: print('  it',it,'cores',sorted(coresizes.items()),round(time.time()-t0,1),flush=True)
    if dump:
        with open(dump,'w') as fh:
            for b in blocked: fh.write(' '.join(map(str,b))+chr(10))
    print('K',K,'N',target,'NO CONFIGURATION: L(K) <',target,'| iterations',it,'core sizes',sorted(coresizes.items()),round(time.time()-t0,1),'s',flush=True)
    return None
if __name__=="__main__":
    run(int(sys.argv[1]),int(sys.argv[2]),len(sys.argv)>3 and sys.argv[3]=='hull',int(sys.argv[4]) if len(sys.argv)>4 else 0, sys.argv[5] if len(sys.argv)>5 else None)
