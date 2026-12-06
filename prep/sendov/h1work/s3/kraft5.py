# Szekeres-style product test with a 5-class window W={c-2..c+2} and m-2 outer adjacent-direction pairs.
# d_c(p) = number of outer pairs where p has no ray; S_c = sum_p 2^{d_c(p)} = sum_x |F_x| (x in {+-}^{m-2}).
# Question: is min_c S_c <= 5*2^(m-2)?  Also report max fiber size.
import sys, pickle, itertools
def run(K,N,conf):
    M=2*K; m=(K-1)//2
    dd=lambda p,q: conf[p,q] if (p,q) in conf else (conf[q,p]+K)%M
    rays={p:set(dd(p,q) for q in range(N) if q!=p) for p in range(N)}
    best=None
    for c in range(K):
        outer=[((c+3+2*i)%K,(c+4+2*i)%K) for i in range(m-2)]   # class pairs
        S=0; codes={}
        for p in range(N):
            code=[]
            for a,b in outer:
                s=set()
                for d in rays[p]:
                    if d%K in (a,b): s.add(+1 if (d-a)%M < 2 else -1)   # 'up' side: directions a, a+1 (a+1 may wrap)
                assert len(s)<=1, (c,p,s)
                code.append(s.pop() if s else 0)
            codes[p]=code; S+=2**code.count(0)
        fib=0
        for x in itertools.product((1,-1),repeat=m-2):
            f=sum(1 for p in range(N) if all(cc==0 or cc==xx for cc,xx in zip(codes[p],x)))
            fib=max(fib,f)
        if best is None or S<best[0]: best=(S,c,fib)
    return best
for f in sys.argv[1:]:
    cs=pickle.load(open(f,'rb')); K=int(f.split('_')[1]); m=(K-1)//2
    res=[]
    for conf in cs:
        N=1+max(max(k) for k in conf)
        res.append(run(K,N,conf)+(N,))
    print(f,'K',K,'bound',5*2**(m-2),'| (min_c S_c, c, max fiber, N):',sorted(set(res))[-6:], 'violations',sum(r[0]>5*2**(m-2) for r in res),'/',len(res))
