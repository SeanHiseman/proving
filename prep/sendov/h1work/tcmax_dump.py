# max number of simultaneously mixed classes with pure tight cycles: indicator per class, cycles enforced only if indicator true
import sys, itertools, time
from pysat.solvers import Solver
try:
    from pysat.card import CardEnc, EncType
except ImportError:   # pycard DLL blocked by Application Control: use the pure-Python stand-in in s3/mycard.py
    import sys as _s, os as _o; _s.path.insert(0,_o.path.join(_o.path.dirname(_o.path.abspath(__file__)),'s3')); from mycard import CardEnc, EncType
from satmodel import encode
K=int(sys.argv[1]); N=int(sys.argv[2]); T=int(sys.argv[3]); K2=2*K
cl,pool=encode(K,N)
def lit(p,q,d):
    d%=K2
    if p<q: return pool.id(('x',p,q,d))
    return pool.id(('x',q,p,(d+K)%K2))
EV=[(x,y) for x in range(N) for y in range(N) if x!=y]
M=[]
for c in range(K):
    mc=pool.id(('mixed',c)); M.append(mc)
    for b in (0,1):
        tau0=(c-1)%K2
        if tau0%2: tau0=(tau0+K)%K2
        first_gives=(tau0+1)%K2; need_first=((first_gives<K)==(b==0))
        X={(i,e):pool.id(('X',c,b,i,e)) for i in range(K) for e in EV}
        P={(i,p):pool.id(('P',c,b,i,p)) for i in range(K) for p in range(N)}
        for i in range(K):
            xs=[X[i,e] for e in EV]; cl.append([-mc]+xs)
            for a_,b_ in itertools.combinations(xs,2): cl.append([-a_,-b_])
            ps=[P[i,p] for p in range(N)]; cl.append([-mc]+ps)
            for a_,b_ in itertools.combinations(ps,2): cl.append([-a_,-b_])
            tick=(tau0+2*i)%K2; j=(i+1)%K
            for (x,y) in EV:
                e=(x,y)
                cl.append([-X[i,e],lit(x,y,tick)])
                cl.append([-X[i,e],P[i,x],P[i,y]])
                cl.append([-X[i,e],-P[i,x]]+[X[j,(z,x)] for z in range(N) if z!=x])
                cl.append([-X[i,e],-P[i,y]]+[X[j,(y,z)] for z in range(N) if z!=y])
                if i==0: cl.append([-X[0,e],P[0,x] if need_first else P[0,y]])
cl+=CardEnc.atleast(M,bound=T,vpool=pool,encoding=EncType.seqcounter).clauses
t0=time.time()
with Solver(name='cadical195',bootstrap_with=cl) as s:
    r=s.solve()
    if r:
        md0=set(l for l in s.get_model() if l>0)
        D={}
        for p in range(N):
            for q in range(N):
                if p<q:
                    for d in range(K2):
                        if pool.id(('x',p,q,d)) in md0: D[p,q]=d; D[q,p]=(d+K)%K2
        import json; json.dump({str(k):v for k,v in D.items()},open('mix_cfg.json','w'))
    if r:
        md=set(l for l in s.get_model() if l>0)
        print(K,N,'>=',T,'mixed: SAT, mixed set',[c for c in range(K) if M[c] in md],round(time.time()-t0,1),flush=True)
    else: print(K,N,'>=',T,'mixed: UNSAT',round(time.time()-t0,1),flush=True)
