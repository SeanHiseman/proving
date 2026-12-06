import sys
def S(x):
    s=0
    while x: s+=x%10; x//=10
    return s
B=int(sys.argv[1])
from collections import Counter
worst=[]; hist=Counter()
for b in range(2,B+1):
    if b%10==0: continue
    for a in range(1,b):
        if a%10==0 or (b-a)%9: continue
        n=1
        while S(n*a)==S(n*b): n+=1
        hist[min(n,30)]+=1
        if n>=b: print('COUNTEREXAMPLE',a,b,n)
        if n>20: worst.append((n/b,n,a,b))
worst.sort(reverse=True)
print('hist (n capped at 30):',sorted(hist.items()))
for w in worst[:25]: print('ratio %.3f n=%d a=%d b=%d'%w)
