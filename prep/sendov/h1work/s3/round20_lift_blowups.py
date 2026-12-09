"""Round 20. Check BHL on the full blow-ups of the lifted 9-class seeds."""
from collections import Counter
from itertools import combinations

from bucket_lift import lift
from half_blowup import blowup, check_all, full_dirs
from half_bucket import bad_inside, split
from round20_profile import witnesses


def half_subset(part,d,k,c,need):
    # Branch on a bad triple. Any independent subset omits one of its vertices.
    if len(part) < need:
        return None
    triples = [sum(1 << p for p in t)
               for t in bad_inside(part,d,k,((c-1) % k,c))]
    def visit(available):
        if available.bit_count() < need:
            return None
        for t in triples:
            if t & available == t:
                for p in part:
                    if (1 << p) & t:
                        found = visit(available ^ (1 << p))
                        if found is not None:
                            return found
                return None
        return [p for p in part if available & (1 << p)][:need]
    return visit(sum(1 << p for p in part))


def test(n,d,k):
    need = (n+1)//2
    next_need = (n+2)//2
    holds = False
    for c in range(k):
        plus,minus = split(n,d,k,c)
        locked = [p for p in plus if any((d[p,q]-(c-1)) % (2*k) in (0,1)
                                          for q in range(n) if q != p)]
        if any(half_subset(t,d,k,c,next_need) for t in (minus,locked)):
            return 'persists'
        if not holds:
            holds = any(half_subset(t,d,k,c,need) for t in (minus,plus))
    return 'holds' if holds else 'fails'


if __name__ == '__main__':
    k=11
    totals=Counter()
    for name in ('bucket_cex_9_11_many.json','bucket_cex_9_11.json'):
        for i,w in enumerate(witnesses(name)):
            _,old = full_dirs({(p,q):v for p,q,v in w['edges']},9)
            batch=Counter()
            for js in combinations(range(k),2):
                n,d,_ = blowup(lift(11,old,9,js),k)
                assert check_all(n,d,k) is None
                if n == 11:
                    status = 'raw'
                else:
                    status = test(n,d,k)
                batch[n,status] += 1
                if status == 'fails':
                    print('FAIL',name,i,js,n,flush=True)
            totals.update(batch)
            print(name,i,sorted(batch.items()),flush=True)
    print('totals',sorted(totals.items()),flush=True)
