# Max clique of maximal words (pure 1-D) + inductive compression constraints:
# for every window (centre c, half-width j, 2<=j<m) and full outer code x in {+,-}^(m-j):
#   #{chosen words w in fiber_x(c,j) that are end-pair-free at (c,j)} <= L(2j+1).
# fiber_x: w's sign on every outer 2-bucket {a,a+1} is x's or undefined (sign '+' = direction in {a,a+1}).
# end-pair at (c,j): w has rays (word elements) at both c-j and c+j, or at both c-j+K and c+j+K.
import sys, itertools, time
from pysat.formula import IDPool
from pysat.solvers import Solver
from pysat.card import CardEnc, EncType
from maxsets import maximal_sets
K=int(sys.argv[1]); target=int(sys.argv[2]); M=2*K; m=(K-1)//2
Lknown={5:5,7:10,9:20,11:40}
js=[int(x) for x in sys.argv[3].split(',')] if len(sys.argv)>3 else [j for j in range(2,m) if 2*j+1 in Lknown]
V=maximal_sets(K); n=len(V)
def rot(S,k): return ((S<<k)|(S>>(M-k)))&((1<<M)-1)
has=lambda w,d: (w>>(d%M))&1
pool=IDPool(); z=[pool.id(('z',v)) for v in range(n)]; cl=[]
for i in range(n):
    Bi=rot(V[i],K)
    for j in range(i+1,n):
        if not V[j]&Bi: cl.append([-z[i],-z[j]])
cl+=CardEnc.atleast(z,bound=target,vpool=pool,encoding=EncType.seqcounter).clauses
ncon=0
for j in js:
    Lj=Lknown[2*j+1]
    for c in range(K):
        buckets=[((c+j+1+2*i),(c+j+2+2*i)) for i in range(m-j)]
        for x in itertools.product((0,1),repeat=m-j):
            mem=[]
            for v,w in enumerate(V):
                ok=True
                for i,(a,b) in enumerate(buckets):
                    plus=has(w,a) or has(w,b); minus=has(w,a+K) or has(w,b+K)
                    if (x[i]==0 and minus) or (x[i]==1 and plus): ok=False; break
                if not ok: continue
                ep=(has(w,c-j) and has(w,c+j)) or (has(w,c-j+K) and has(w,c+j+K))
                if not ep: mem.append(z[v])
            if len(mem)>Lj:
                cl+=CardEnc.atmost(mem,bound=Lj,vpool=pool,encoding=EncType.seqcounter).clauses; ncon+=1
t0=time.time()
with Solver(name='cadical195',bootstrap_with=cl) as S: r=S.solve()
print('K',K,'target',target,'windows j',js,'constraints',ncon,':','SAT (1-D family survives)' if r else 'UNSAT (inductive constraints suffice)',round(time.time()-t0,1),'s',flush=True)
