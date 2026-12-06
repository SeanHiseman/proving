# Szekeres split along an adjacent direction pair {a,a+1}: P+ = points with no ray at a+K,a+1+K ("not a top"),
# P- = points with no ray at a,a+1.  Inside P+- there are no edges in classes a,a+1, so delete those directions.
# P compresses iff every angle (rays to other members) minus #deleted directions strictly inside the arc is <= K-4.
import sys, pickle, itertools
def compresses(K,conf,P,a):
    M=2*K; dele={a%M,(a+1)%M,(a+K)%M,(a+1+K)%M}
    dd=lambda p,q: conf[p,q] if (p,q) in conf else (conf[q,p]+K)%M
    for p in P:
        R=[dd(p,q) for q in P if q!=p]
        for x,y in itertools.combinations(R,2):
            ang=min((x-y)%M,(y-x)%M)
            if ang>K-2: return False
            lo,hi=(x,y) if (y-x)%M==ang else (y,x)
            inside=sum(1 for t in range(1,ang) if (lo+t)%M in dele)
            if ang-inside>K-4: return False
    return True
def run(K,N,conf):
    M=2*K
    dd=lambda p,q: conf[p,q] if (p,q) in conf else (conf[q,p]+K)%M
    out=[]
    for a in range(M):   # pair of directions {a,a+1}; a and a+K give the same split with roles swapped
        if a>=K: break
        Pp=[p for p in range(N) if not any(dd(p,q)%M in ((a+K)%M,(a+1+K)%M) for q in range(N) if q!=p)]
        Pm=[p for p in range(N) if not any(dd(p,q)%M in (a%M,(a+1)%M) for q in range(N) if q!=p)]
        cp=compresses(K,conf,Pp,a); cm=compresses(K,conf,Pm,a)
        out.append((a,len(Pp),cp,len(Pm),cm))
    both=[o for o in out if o[2] and o[4]]
    big=[o for o in out if (o[2] and o[1]>=N/2) or (o[4] and o[3]>=N/2)]
    return both,big,out
for f in sys.argv[1:]:
    cs=pickle.load(open(f,'rb')); K=int(f.split('_')[1])
    nb=ng=0; ex=None
    for conf in cs:
        N=1+max(max(k) for k in conf)
        both,big,out=run(K,N,conf)
        nb+=bool(both); ng+=bool(big)
        if not big and ex is None: ex=(N,out)
    print(f,'configs',len(cs),'| some pair with both halves compressible:',nb,'| some pair with a compressible half >= N/2:',ng)
    if ex: print('   example failure N',ex[0],ex[1])
