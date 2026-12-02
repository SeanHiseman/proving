import itertools
def compressible_blocks(K,D,P):
    """blocks {c,c+1} unused by pairs within P and with no block-straddle inside P"""
    K2=2*K; res=[]
    P=list(P)
    for c in range(K):
        blk={c%K,(c+1)%K}
        if any(D[p,q]%K in blk for p,q in itertools.combinations(P,2)): continue
        bad=False
        for p in P:
            R={D[p,x] for x in P if x!=p}
            if ((c-1)%K2 in R and (c+2+K)%K2 in R) or ((c-1+K)%K2 in R and (c+2)%K2 in R): bad=True;break
        if not bad: res.append(c)
    return res
def lemmaB2(K,D,N):
    """exists bipartition (P,Q) with every within-part... each part has a compressible block (brute force over all bipartitions)"""
    pts=list(range(N)); found=[]
    for mask in range(1<<(N-1)):
        P=[p for p in pts if (mask>>p)&1]; Q=[p for p in pts if not (mask>>p)&1]
        if compressible_blocks(K,D,P) and compressible_blocks(K,D,Q):
            return (P,Q)
    return None
