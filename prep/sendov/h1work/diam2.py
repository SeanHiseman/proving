import sys, random
from collections import Counter
from geomcheck import random_cfg
from diam import test
n=int(sys.argv[1]); sizes=[int(x) for x in sys.argv[2].split(',')]; trials=int(sys.argv[3]); random.seed(int(sys.argv[4]))
for N in sizes:
    cnt=Counter(); got=0
    for tr in range(trials):
        S=random_cfg(n,N,tries=12000)
        if S is None: continue
        got+=1
        a,b,_=test(S,n); cnt[(a,b)]+=1
    print('n',n,'N',N,'configs',got,'(DS at diameter class, min DS):',dict(cnt),flush=True)
