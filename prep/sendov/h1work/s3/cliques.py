# Enumerate all cliques of size >= target in the "separation graph" of maximal sparse sets of Z/2K.
# A ~ B iff A ∩ (B+K) nonempty.  Every D(K) configuration with N points maps (extend each ray set to a
# maximal sparse set) to an N-clique.  Pure 1-D ("pair") bound = clique number.
import sys, time
from maxsets import maximal_sets
def rot(S,k,M): return ((S<<k)|(S>>(M-k)))&((1<<M)-1)
def graph(K):
    M=2*K; V=maximal_sets(K); n=len(V)
    adj=[0]*n
    for i in range(n):
        Bi=rot(V[i],K,M)
        for j in range(n):
            if i!=j and V[j]&Bi: adj[i]|=1<<j
    return V,adj
def color_bound(P,adj):
    # greedy colouring of candidate set P -> order + bounds
    order=[];bounds=[];col=0;U=P
    while U:
        col+=1; Q=U
        while Q:
            v=(Q&-Q).bit_length()-1; Q&=~(1<<v)&~adj[v]
            U&=~(1<<v); order.append(v); bounds.append(col)
    return order,bounds
def all_cliques(adj,n,target,limit=10**7):
    out=[]; best=[0]
    def expand(R,P,size):
        if P==0:
            if size>=target: out.append(R)
            best[0]=max(best[0],size); return
        order,bounds=color_bound(P,adj)
        for idx in range(len(order)-1,-1,-1):
            if size+bounds[idx]<target: return
            v=order[idx]
            expand(R|1<<v,P&adj[v],size+1)
            P&=~(1<<v)
            if size>=target and P==0: pass
        if size>=target: out.append(R)  # R maximal-or-not; record anyway (dedupe later)
    expand(0,(1<<n)-1,0)
    return out
if __name__=="__main__":
    K=int(sys.argv[1]); target=int(sys.argv[2])
    t0=time.time(); V,adj=graph(K); n=len(V)
    cl=all_cliques(adj,n,target)
    cl=sorted(set(cl))
    sizes={}
    for c in cl: sizes[bin(c).count('1')]=sizes.get(bin(c).count('1'),0)+1
    print('K',K,'vertices',n,'cliques>=target',len(cl),'by size',sorted(sizes.items()),round(time.time()-t0,2),'s')
