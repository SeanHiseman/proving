"""Round 20. Exact one-point search for fixed lift blow-ups left by the stable-half test."""
from collections import Counter
from itertools import combinations
import json
from pathlib import Path
from time import monotonic

from pysat.solvers import Solver

from bucket_lift import lift
from half_blowup import blowup, check_all, full_dirs, valid
from half_bucket import split
from round20_lift_blowups import half_subset, test
from round20_profile import witnesses
from round20_seeds import ordered_witness


def extension(n,d,k,fixed=None,seconds=20):
    # z[p,t] means the new vertex sends direction t to old point p.
    mod = 2*k
    z = [[1+p*mod+t for t in range(mod)] for p in range(n)]
    limit = monotonic()+seconds
    with Solver(name='cadical195') as sat:
        for row in z:
            sat.add_clause(row)
            for a,b in combinations(row,2):
                sat.add_clause([-a,-b])
        if fixed is not None:
            for p,t in enumerate(fixed):
                sat.add_clause([z[p][t]])
        for p,q in combinations(range(n),2):
            for t in range(mod):
                for u in range(mod):
                    if not valid(t,d[p,q],(u+k)%mod,mod,k):
                        sat.add_clause([-z[p][t],-z[q][u]])
        # Store only bucket memberships that can vary with the new rays.
        flags = {}
        for c in range(k):
            plus,minus = split(n,d,k,c)
            terms = {n:[row[t] for row in z for t in (c+k-1,c+k)]}
            for p in plus:
                if all((d[p,q]-(c-1)) % k >= 2 for q in range(n) if q != p):
                    terms[p] = [z[p][t % mod] for t in (c-1,c)]
            for p,lits in terms.items():
                v = n*mod+1+len(flags)
                flags[c,p] = v
                sat.add_clause([-v]+lits)
                for a in lits:
                    sat.add_clause([-a,v])
        dd = d.copy()
        while monotonic() < limit:
            sat.conf_budget(50000)
            answer = sat.solve_limited()
            if answer is None:
                continue
            if not answer:
                return 'UNSAT',None
            m = set(sat.get_model())
            rays = [next(t for t,v in enumerate(row) if v in m) for row in z]
            for p,t in enumerate(rays):
                dd[n,p],dd[p,n] = t,(t+k)%mod
            assert check_all(n+1,dd,k) is None
            for c in range(k):
                found = False
                for neg,part in enumerate(split(n+1,dd,k,c)):
                    u = half_subset(part,dd,k,c,(n+2)//2)
                    if u is None:
                        continue
                    # Reusing the old certificate forces its memberships and
                    # (only if it contains n) its internal new ray directions.
                    block = [(-1 if neg else 1)*flags[c,p] for p in u if (c,p) in flags]
                    if n in u:
                        block.extend(-z[p][rays[p]] for p in u if p != n)
                    assert all(l not in m for l in block)
                    sat.add_clause(block)
                    found = True
                    break
                if found:
                    break
            else:
                return 'SAT',ordered_witness(n+1,dd,k)
        return 'UNKNOWN',None


if __name__ == '__main__':
    k=11
    w = witnesses('bucket_cex_11_13.json')[0]
    n,d = full_dirs({(p,q):t for p,q,t in w['edges']},k)
    old = {(p,q):t for (p,q),t in d.items() if max(p,q) < n-1}
    assert extension(n-1,old,k,[d[n-1,p] for p in range(n-1)])[0] == 'SAT'
    assert extension(n,d,k)[0] == 'UNSAT'
    print('positive and negative controls passed',flush=True)
    totals = Counter()
    for name in ('bucket_cex_9_11_many.json','bucket_cex_9_11.json'):
        for i,w in enumerate(witnesses(name)):
            _,old = full_dirs({(p,q):t for p,q,t in w['edges']},9)
            for j,h in combinations(range(k),2):
                n,d,_ = blowup(lift(11,old,9,(j,h)),k)
                if n == 11 or test(n,d,k) == 'persists':
                    continue
                outcome,ext = extension(n,d,k)
                if outcome == 'UNKNOWN':
                    print('retry after 20s',name,i,(j,h),n,flush=True)
                    outcome,ext = extension(n,d,k,seconds=135)
                totals[outcome] += 1
                print(name,i,(j,h),n,outcome,flush=True)
                if ext is not None:
                    Path(f'round20_lift_growth_{name[:-5]}_{i}_{j}_{h}.json').write_text(json.dumps(ext))
    print('totals',totals,flush=True)
