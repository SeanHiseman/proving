# On stored configs: (1) partition form with J={c-1,c} for each c; (2) DS counts per class; (3) Half Lemma value
import sys, pickle, itertools
from halfpart import badtriples, two_col
from whichc_stats import stats
from halfstr import maxT
K=int(sys.argv[1]); N=int(sys.argv[2]); cs=pickle.load(open('confs_%d_%d.pkl'%(K,N),'rb'))
for i,conf in enumerate(cs):
    ok=[two_col(N,badtriples(K,N,conf,((c-1)%K,c))) for c in range(K)]
    ds,use,dots=stats(K,N,conf)
    best=max(maxT(N,badtriples(K,N,conf,((c-1)%K,c))) for c in range(K)) if not any(ok) else None
    print('config',i,'partition works at c:',''.join('Y' if o else '.' for o in ok),' DS per class',ds, '' if best is None else 'best |T| adjacent J: %d'%best,flush=True)
