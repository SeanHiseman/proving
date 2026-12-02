import sys, itertools
def load(K,lines):
    D={}
    for ln in lines:
        p,q,d=map(int,ln.split()); D[p,q]=d; D[q,p]=(d+K)%(2*K)
    N=max(max(k) for k in D)+1
    return D,N
def stats(K,D,N):
    K2=2*K
    R={p:set(D[p,q] for q in range(N) if q!=p) for p in range(N)}
    out=[]
    for c in range(K):
        sp=[p for p in range(N) if (c-1)%K2 in R[p] and (c+1+K)%K2 in R[p]]
        sm=[p for p in range(N) if (c-1+K)%K2 in R[p] and (c+1)%K2 in R[p]]
        use=sum(1 for p,q in itertools.combinations(range(N),2) if D[p,q]%K==c)
        out.append((c,use,len(sp),len(sm)))
    return out
if __name__=="__main__":
    K=int(sys.argv[1]); lines=[l for l in open(sys.argv[2]).read().split('\n')[1:] if l.strip()]
    D,N=load(K,lines)
    for row in stats(K,D,N): print("class %d: pairs=%d str+=%d str-=%d"%row)
    for p in range(N): print(p, sorted(D[p,q] for q in range(N) if q!=p))
