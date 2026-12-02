import sys, itertools
from cliques import graph, all_cliques
from cegar import inner
from trisat import bits
K=int(sys.argv[1]); target=int(sys.argv[2]); M=2*K
V,adj=graph(K); n=len(V)
def word(S):
    s=''
    for d in range(K):   # half-circle view: '+' ray at d, '-' ray at d+K, '.' none
        s+= '+' if (S>>d)&1 else ('-' if (S>>(d+K))&1 else '.')
    return s
cls=sorted(set(c for c in all_cliques(adj,n,target) if bin(c).count('1')==target))
for c in cls:
    chosen=[v for v in range(n) if (c>>v)&1]
    core=inner(K,[V[v] for v in chosen])
    print('clique words:',' '.join(word(V[v]) for v in chosen))
    print('  core:',' '.join(word(V[chosen[p]]) for p in core))
