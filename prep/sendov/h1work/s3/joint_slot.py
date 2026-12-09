"""Unrestricted pairwise capacity with one retained full slot (ROUND13)."""
from itertools import product
import sys
from functools import lru_cache

def atoms(k, allowed, twist):
    @lru_cache(None)
    def weight(mask):
        cuts = [i for i in range(k) if mask >> i & 1]
        gaps = [((b-a)%k or k) for a,b in zip(cuts,cuts[1:]+cuts[:1])]
        return 1 << sum(max(g//2-1,0) for g in gaps)

    def valid(p,m):
        if (p & (m<<1)) or (m & (p<<1)):
            return False
        before = p if twist else m
        other = m if twist else p
        return not ((p&1 and before>>(k-1)) or (m&1 and other>>(k-1)))

    out = []
    for row in product((0,1,2),repeat=len(allowed)):
        p = sum(1<<i for i,s in zip(allowed,row) if s==1)
        m = sum(1<<i for i,s in zip(allowed,row) if s==2)
        mask = p|m
        if not mask or not valid(p,m):
            continue
        w = weight(mask)
        for i,s in zip(allowed,row):
            if s:
                continue
            b = 1<<i
            ways = int(valid(p|b,m))+int(valid(p,m|b))
            if ways*weight(mask|b)>=w:
                break
        else:
            out.append((p,m,w))
    return out


def solve(k,allowed,twist,limit):
    from pysat.solvers import Solver
    from pysat.card import CardEnc,EncType
    types = atoms(k,allowed,twist)
    # Incompatible types have intersecting sign subcubes.
    clauses = [[-i-1,-j-1] for i,(p,m,_) in enumerate(types)
               for j,(u,v,_) in enumerate(types[:i]) if not ((p&v)|(m&u))]
    expanded = []
    top = len(types)
    for i,(_,_,w) in enumerate(types):
        expanded.append(i+1)
        for _ in range(w-1):
            top+=1
            clauses.append([-top,i+1])
            expanded.append(top)
    clauses += CardEnc.atleast(expanded,bound=limit,top_id=top,encoding=EncType.cardnetwrk).clauses
    with Solver(name="cadical195",bootstrap_with=clauses) as solver:
        ok=solver.solve()
        print("K",k,"allowed",allowed,"twist",twist,"atoms",len(types),"threshold",limit,
              "SAT" if ok else "UNSAT",flush=True)
        if ok:
            positive=set(solver.get_model())
            taken=[a for i,a in enumerate(types,1) if i in positive]
            assert sum(w for _,_,w in taken)>=limit
            for i,(p,m,_) in enumerate(taken):
                assert all((p&v)|(m&u) for u,v,_ in taken[:i])
            print("selected",taken)


if __name__=="__main__":
    k,missing,twist,threshold=map(int,sys.argv[1:])
    solve(k,list(range(k-missing)),twist,threshold)
