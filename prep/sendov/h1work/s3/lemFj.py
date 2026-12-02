# Lemma F test: exists class c such that every fiber F_x (points compatible with full outer code x,
# outer buckets {c+3,c+4},{c+5,c+6},...,{c+K-4,c+K-3}) has <= 5 points.
# Search for a counterexample: for EVERY c some fiber has >= 6 points.
import sys, itertools, time
sys.path.insert(0,'..')
from pysat.solvers import Solver
from pysat.card import CardEnc, EncType
from lmodel import encode
K=int(sys.argv[1]); N=int(sys.argv[2]); big=int(sys.argv[3]); jw=int(sys.argv[4])
K2=2*K; m=(K-1)//2
cl,pool,T=encode(K,N)
cl.append([T(0,N-1,a) for a in range(m+1)])  # reversal symmetry breaking
R={}
for p in range(N):
    for d in range(K2):
        ls=[T(p,q,d) for q in range(p+1,N)] if d<K else [T(q,p,d-K) for q in range(p)]
        r=pool.id(('r',p,d)); R[p,d]=r
        cl.append([-r]+ls)
        for l in ls: cl.append([r,-l])
for c in range(K):
    buckets=[((c+jw+1+2*j)%K,(c+jw+2+2*j)%K) for j in range(m-jw)]
    sels=[]
    for x in itertools.product((0,1),repeat=m-jw):
        mem=[]
        for p in range(N):
            # p in fiber iff for each bucket j, p has no ray on the side opposite to x_j
            f=pool.id(('f',c,x,p)); mem.append(f)
            for j,(a,b) in enumerate(buckets):
                # side '+': directions a,b in [0,2K) as a,b ; side '-': a+K,b+K
                plus=[R[p,a],R[p,b]]; minus=[R[p,(a+K)%K2],R[p,(b+K)%K2]]
                opp=minus if x[j]==0 else plus
                for o in opp: cl.append([-f,-o])
        s=pool.id(('sel',c,x)); sels.append(s)
        card=CardEnc.atleast(mem,bound=big,vpool=pool,encoding=EncType.seqcounter)
        for clause in card.clauses: cl.append([-s]+clause)
    cl.append(sels)
t0=time.time()
with Solver(name='cadical195',bootstrap_with=cl) as S:
    r=S.solve()
print(K,N,'big',big,'SAT (Lemma F FAILS)' if r else 'UNSAT (Lemma F holds)',round(time.time()-t0,1),flush=True)
