import sys
from fractions import Fraction as F
def seq(k,N):
    s=[F(1)]*k
    for n in range(k,N):
        s.append(sum(s[n-j]*s[n-k+j] for j in range(1,k//2+1))/s[n-k])
    return s
def sg(r,q): return r if r<=q//2 else r-q
for par in (0,1):
    print('parity',par)
    for m in range(4,int(sys.argv[1])):
        k=2*m+par
        s=seq(k,2*k+2)
        A=s[2*k]*m; assert A.denominator==1; A=A.numerator
        Bq=s[2*k+1]*(2*m-1)
        txt=f'B mod 2m-1={sg(Bq.numerator%(2*m-1),2*m-1)}' if Bq.denominator==1 else 'B frac'
        print(f' m={m:3d} k={k:3d} A mod m={sg(A%m,m):5d}  {txt}')
