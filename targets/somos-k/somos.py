from fractions import Fraction as F
import sys
def seq(k,N):
    s=[F(1)]*k
    for n in range(k,N):
        s.append(sum(s[n-j]*s[n-k+j] for j in range(1,k//2+1))/s[n-k])
    return s
bad=[];rows=[]
for k in range(8,int(sys.argv[1])):
    s=seq(k,2*k+2)
    first=next(n for n,x in enumerate(s) if x.denominator!=1) if any(x.denominator!=1 for x in s) else None
    ok = all(x.denominator==1 for x in s[:2*k]) and (s[2*k].denominator!=1 or s[2*k+1].denominator!=1)
    if not ok: bad.append(k)
    rows.append((k,first,s[k],s[k+1],s[2*k].denominator,s[2*k+1].denominator))
print('violations',bad)
for r in rows[:30]: print(r)
