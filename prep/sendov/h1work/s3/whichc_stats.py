def stats(K,N,conf):
    M=2*K
    rays={p:set() for p in range(N)}
    for (p,q),d in conf.items(): rays[p].add(d); rays[q].add((d+K)%M)
    ds=[0]*K; use=[0]*K; dots=[0]*K
    for p in range(N):
        cl={d%K for d in rays[p]}
        for c in range(K):
            if c not in cl: dots[c]+=1
            else: use[c]+=1
            # double straddler at c: rays {c-2, c+K, c+2} or antipodal version
            for s in (0,K):
                if {(c-2+s)%M,(c+K+s)%M,(c+2+s)%M}<=rays[p]: ds[c]+=1
    return ds,use,dots
