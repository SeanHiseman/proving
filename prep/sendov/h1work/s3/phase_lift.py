"""Test lifted 21-word cliques at the only remaining nine-odd-arc supports."""
from functools import lru_cache
from itertools import combinations
import sys

from cliques import all_cliques,graph,rot
from trisat import check,tri_ok
from weighted_run import reduced_patterns


@lru_cache(None)
def excess_cliques():
    words,adj=graph(9)
    masks=sorted({m for m in all_cliques(adj,len(words),21) if m.bit_count()==21})
    assert len(masks)==4
    return [[w for i,w in enumerate(words) if mask>>i&1] for mask in masks]


def maps(pattern):
    seam=next(i+1 for i,a in enumerate(pattern) if a%2)
    pattern=pattern[seam:]+pattern[:seam]
    k=sum(pattern)
    d=sum(a>=2 for a in pattern)
    for u in range(1<<d):
        if u.bit_count()%2:
            continue
        physical=region=parity=slot=0
        mapping={}
        for gap in pattern:
            mapping[physical]=region+9*parity
            mapping[physical+k]=region+9*(parity^1)
            if gap>=2:
                parity ^= (u>>slot)&1
                slot+=1
            physical+=gap
            region+=gap%2
        assert physical==k and region==9 and parity==0
        yield u,mapping


def test(pattern):
    k=sum(pattern)
    survivors=[]
    for u,mapping in maps(pattern):
        for index,clique in enumerate(excess_cliques()):
            lists=[sum(1<<d for d,v in mapping.items() if w>>v&1) for w in clique]
            if any(not a & rot(b,k,2*k) for a,b in combinations(lists,2)):
                continue
            ans=check(k,lists)
            if ans is not None:
                for (i,j),d in ans.items():
                    assert lists[i]>>d&1 and lists[j]>>((d+k)%(2*k))&1
                for i,j,h in combinations(range(len(lists)),3):
                    assert tri_ok(ans[i,j],ans[j,h],(ans[i,h]+k)%(2*k),k)
                survivors.append((u,index))
    return survivors


if __name__=="__main__":
    for k in map(int,sys.argv[1:]):
        for pattern in reduced_patterns(k,9):
            print("".join(map(str,pattern)),test(pattern),flush=True)
