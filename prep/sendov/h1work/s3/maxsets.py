# Maximal "sparse" direction sets A in Z/2K: no two elements at cyclic distance K-1 or K.
import sys
def maximal_sets(K):
    M=2*K
    bad=[0]*M
    for d in range(M):
        b=0
        for e in range(M):
            dist=min((d-e)%M,(e-d)%M)
            if dist in (K-1,K): b|=1<<e
        bad[d]=b
    res=[]
    # DFS over sparse sets, keep maximal ones
    def ok(S):
        x=S
        while x:
            d=(x&-x).bit_length()-1; x&=x-1
            if S&bad[d]: return False
        return True
    out=[]
    def rec(i,S,forb):
        if i==M:
            # maximal?
            for d in range(M):
                if not (S>>d)&1 and not (forb>>d)&1: return
            out.append(S); return
        if not (forb>>i)&1:
            rec(i+1,S|1<<i,forb|bad[i])
        rec(i+1,S,forb)
    rec(0,0,0)
    # filter maximality properly (forb includes elements conflicting with chosen)
    return out
if __name__=="__main__":
    K=int(sys.argv[1]); S=maximal_sets(K); print(K,len(S))
