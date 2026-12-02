import sys, math, cmath, itertools, random
from geomcheck import run, maxangle
def sums(z,k):
    out=[]
    for mask in range(1<<k):
        out.append(sum(z**i for i in range(k) if mask>>i&1))
    return out
def upper2(n,d=1e-3,rho=0.05,jit=0.0):
    eta=math.pi/(2*n-1)
    z=rho*cmath.exp(2j*eta)
    A=0; B=1; C=cmath.exp(1j*eta)/(2*math.cos(eta))
    S=[A+d*cmath.exp(3j*eta)*s for s in sums(z,n-2)]+[B+d*cmath.exp(2j*eta)*s for s in sums(z,n-2)]+[C+d*cmath.exp(3j*eta)*s for s in sums(z,n-3)]
    return [s+complex(random.gauss(0,jit),random.gauss(0,jit)) for s in S]
for n in (3,4,5):
    for trial in range(3):
        S=upper2(n,jit=1e-9*trial)
        ma=maxangle(S)
        print('n',n,'N',len(S),'maxangle/pi',round(ma/math.pi,5),'v1',round(1-1/n,5),'v2',round(1-2/(2*n-1),5),'->',run(S,n) if ma<math.pi-math.pi/n else 'angle too big')
