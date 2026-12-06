# For each junction pair J: alpha(H_J) = max compressible T.  Report min/avg over J of alpha/N, adjacent J and all J.
import sys, pickle, itertools
from halfpart import badtriples
from mycard import max_ones
def alpha(N,bad):
    hard=[[-(x+1) for x in t] for t in bad]
    return max_ones(N,hard) if hard else N
for f in sys.argv[1:]:
    cs=pickle.load(open(f,'rb')); K=int(f.split('_')[1]); out=[]
    for conf in cs[:8]:
        N=1+max(max(k) for k in conf)
        adj=[alpha(N,badtriples(K,N,conf,(c,(c+1)%K)))/N for c in range(K)]
        al=[alpha(N,badtriples(K,N,conf,J)) /N for J in itertools.combinations(range(K),2)]
        out.append((round(sum(adj)/K,3),round(max(adj),3),round(sum(al)/len(al),3),round(max(al),3)))
    print(f,'(avg adjacent, max adjacent, avg all J, max all J) per config:',out,flush=True)
