import itertools, numpy as np
from fractions import Fraction as F
def seq(k,N):
    s=[F(1)]*k
    for n in range(k,N):
        s.append(sum(s[n-j]*s[n-k+j] for j in range(1,k//2+1))/s[n-k])
    return s
data={0:[],1:[]}
for par in (0,1):
    for m in range(5,70):
        k=2*m+par; s=seq(k,2*k+1)
        A=(s[2*k]*m).numerator
        data[par].append((m,A))
R=range(-12,13)
C=np.array(list(itertools.product(R,repeat=4)),dtype=np.int64)
for par in (0,1):
    alive=np.ones(len(C),bool)
    for m,A in data[par]:
        if m<7: continue
        v=(C[:,0]+C[:,1]*pow(2,m,m)+C[:,2]*pow(4,m,m)+C[:,3]*pow(8,m,m)-(A%m))%m
        alive&=(v==0)
    print('parity',par,'fits (c0 + c1*2^m + c2*4^m + c3*8^m):',[tuple(x) for x in C[alive][:10]],alive.sum())
