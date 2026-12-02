# Independent (SAT-free) check of "L(K) < target":
#  (1) every blocked core is unrealizable: pure-Python backtracking over pair directions
#      delta(p,q) in V_p ∩ (V_q+K), with every triangle required to be valid;
#  (2) no clique of size >= target in the separation graph avoids all cores: branch-and-bound
#      clique search with greedy-colouring bounds and core pruning.
import sys, itertools, time
from maxsets import maximal_sets
K=int(sys.argv[1]); target=int(sys.argv[2]); corefile=sys.argv[3]; M=2*K
V=maximal_sets(K); n=len(V)
def els(S): return [d for d in range(M) if (S>>d)&1]
def valid(a,b,c):   # directions of p->q, q->r, r->p
    f=lambda x: 2<=x%M<=K
    return (f(b-a) and f(c-b) and f(a-c)) or (f(a-b) and f(b-c) and f(c-a))
def realizable(words):
    N=len(words); pairs=list(itertools.combinations(range(N),2))
    opts={}
    for p,q in pairs:
        Bq={(d+K)%M for d in els(words[q])}
        opts[p,q]=[d for d in els(words[p]) if d in Bq]
        if not opts[p,q]: return False
    pairs.sort(key=lambda pq: len(opts[pq]))
    asg={}
    def D(p,q): return asg[p,q] if p<q else (asg[q,p]+K)%M
    def ok(p,q):
        for r in range(N):
            if r in (p,q): continue
            if (min(p,r),max(p,r)) in asg and (min(q,r),max(q,r)) in asg:
                if not valid(D(p,q),D(q,r),D(r,p)): return False
        return True
    def bt(i):
        if i==len(pairs): return True
        p,q=pairs[i]
        for d in opts[p,q]:
            asg[p,q]=d
            if ok(p,q) and bt(i+1): return True
            del asg[p,q]
        return False
    return bt(0)
cores=[list(map(int,l.split())) for l in open(corefile) if l.strip()]
t0=time.time()
for c in cores:
    assert not realizable([V[v] for v in c]), ('core realizable!',c)
    # minimality is not needed for soundness
print('(1) all',len(cores),'cores unrealizable (backtracking)',round(time.time()-t0,1),'s',flush=True)
def rot(S,k): return ((S<<k)|(S>>(M-k)))&((1<<M)-1)
adj=[0]*n
for i in range(n):
    Bi=rot(V[i],K)
    for j in range(n):
        if i!=j and V[j]&Bi: adj[i]|=1<<j
for c in cores:
    for u,v in itertools.combinations(c,2): assert (adj[u]>>v)&1, 'core is not a clique?'
cmask=[sum(1<<v for v in c) for c in cores]
def colour(P):
    order=[];bounds=[];col=0;U=P
    while U:
        col+=1;Q=U
        while Q:
            v=(Q&-Q).bit_length()-1; Q&=~(1<<v)&~adj[v]; U&=~(1<<v); order.append(v); bounds.append(col)
    return order,bounds
found=[0]; nodes=[0]
def prune(R,P):
    for cm in cmask:
        rest=cm&~R
        if rest and rest&(rest-1)==0: P&=~rest
    return P
def expand(R,P,size):
    nodes[0]+=1
    if size>=target: found[0]+=1; return
    P=prune(R,P)
    order,bounds=colour(P)
    for idx in range(len(order)-1,-1,-1):
        if size+bounds[idx]<target: return
        v=order[idx]
        expand(R|1<<v,P&adj[v],size+1)
        P&=~(1<<v)
        if found[0]: return
expand(0,(1<<n)-1,0)
print('(2) cliques of size >=',target,'avoiding all cores:',found[0],'| B&B nodes',nodes[0],round(time.time()-t0,1),'s')
print('VERIFIED L(%d) < %d'%(K,target) if found[0]==0 else 'NOT VERIFIED')
