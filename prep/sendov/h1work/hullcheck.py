import itertools, math
from geomcheck2 import upper2
from convexgons import convex_position
from geomcheck import angle
n=4; S=upper2(n); N=len(S); K=2*n-1
gons=[X for X in itertools.combinations(range(N),K) if convex_position([S[i] for i in X])]
print('convex 7-gons:',gons)
def inside(poly,z):
    # poly in ccw order? compute by sorting around centroid
    c=sum(poly)/len(poly); P=sorted(poly,key=lambda w: math.atan2((w-c).imag,(w-c).real))
    for i in range(len(P)):
        a,b=P[i],P[(i+1)%len(P)]
        cr=(b.real-a.real)*(z.imag-a.imag)-(b.imag-a.imag)*(z.real-a.real)
        if cr<0: return False
    return True
for X in gons[:3]:
    poly=[S[i] for i in X]; out=[x for x in range(N) if x not in X and not inside(poly,S[x])]
    # interior angles
    c=sum(poly)/len(poly); order=sorted(X,key=lambda i: math.atan2((S[i]-c).imag,(S[i]-c).real))
    angs=[angle(S[order[i-1]],S[order[i]],S[order[(i+1)%K]])/math.pi for i in range(K)]
    print(X,'points outside:',out,'interior angles/pi:',[round(a,4) for a in angs],'limit',round(1-1/n,4))
