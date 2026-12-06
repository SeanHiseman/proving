# Defect structure of realizable configurations: for each point, its maximal-word defect set (via its actual rays:
# use the ray word itself, defects counted on the ray word), multiset of (#defects, defect-gap pattern).
import sys, pickle, itertools
from collections import Counter
K=int(sys.argv[1]); N=int(sys.argv[2]); M=2*K
cs=pickle.load(open(sys.argv[3],'rb'))
def word_of(conf,p):
    w=['.']*K
    for (a,b),d in conf.items():
        if a==p: dd=d
        elif b==p: dd=(d+K)%M
        else: continue
        w[dd%K]='+' if dd<K else '-'
    return ''.join(w)
def defects(w):
    defs=[i for i in range(K) if w[i]!='.']; out=[]
    for a,b in zip(defs,defs[1:]+[defs[0]+K]):
        bb=b%K; sa=1 if w[a]=='+' else -1; sb=1 if w[bb]=='+' else -1
        if b>=K: sb=-sb
        if sa!=sb: out.append((a+1)%K)   # defect located just after a (first dot of the gap)
    return out
inv=pow(2,-1,K)
for conf in cs:
    C=Counter()
    hull=[]
    for p in range(N):
        w=word_of(conf,p); D=sorted(defects(w))
        if len(D)==1: hull.append(D[0]); C['1']+=1
        else:
            idx=sorted((x*inv)%K for x in D)
            gaps=sorted(((idx[(i+1)%len(idx)]-idx[i])%K) for i in range(len(idx)))
            C['%d:%s'%(len(D),gaps)]+=1
    print('N',N,'one-defect positions',sorted(hull),'| patterns',dict(C))
