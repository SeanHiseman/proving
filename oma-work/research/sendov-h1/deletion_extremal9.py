"""Look for W=20 sinks among extremal realizations and their module quotients."""
import json
import random
from itertools import combinations
from math import comb
from pathlib import Path

import numpy as np
from cliques import all_cliques, graph, rot
from contract_check import directions
from deletion_sample import audit, explore, masks
from trisat import check


def all_subsets(conf, table, record):
    n,rays = directions(conf,9)
    half = n//2
    ids = np.arange(1 << n,dtype=np.int32)
    total = np.zeros(ids.size,dtype=np.int16)
    lookup = np.array(table,dtype=np.int16)
    for p in range(n):
        halves = []
        for pts in (range(half),range(half,n)):
            part = [0]
            for q in pts:
                bit = 0 if q==p else 1 << (rays[p,q]%9)
                part += [v | bit for v in part]
            halves.append(np.array(part,dtype=np.uint16))
        incident = (halves[1][:,None] | halves[0]).ravel()
        total += ((ids >> p) & 1)*lookup[incident]
    for pts in (list(range(n)),list(range(0,n,2)),list(range(1,16,2))):
        sample = {(i,j):rays[pts[i],pts[j]] for i,j in combinations(range(len(pts)),2)}
        w,deleted = audit(sample,9)
        state = sum(1 << p for p in pts)
        assert total[state]==sum(w)
        assert [total[state ^ (1 << p)] for p in pts]==deleted
    strict = np.ones(ids.size,dtype=bool)
    for p in range(n):
        block = 1 << p
        by_bit = total.reshape(-1,2*block)
        strict.reshape(-1,2*block)[:,block:] &= by_bit[:,block:] > by_bit[:,:block]
    for state in np.flatnonzero(strict):
        pts = [p for p in range(n) if int(state) >> p & 1]
        if len(pts)>=8:
            sub = {(i,j):rays[pts[i],pts[j]] for i,j in combinations(range(len(pts)),2)}
            record(9,sub,int(total[state]))


def module_quotients(conf):
    while True:
        n,d = directions(conf,9)
        yield conf
        # The smallest module containing i,j is obtained by adding any
        # outside point that sees two members in different directions.
        modules = set()
        for i,j in combinations(range(n),2):
            block = {i,j}
            while True:
                extra = {q for q in range(n) if q not in block and
                         any(d[q,p]!=d[q,i] for p in block)}
                if not extra:
                    break
                block.update(extra)
            if len(block)<n:
                modules.add(tuple(sorted(block)))
        if not modules:
            return
        block = min(modules,key=lambda b:(len(b),b))
        kept = [i for i in range(n) if i not in block[1:]]
        conf = {(i,j):d[kept[i],kept[j]] for i,j in combinations(range(len(kept)),2)}


def main():
    words,adj = graph(9)
    cliques = [c for c in all_cliques(adj,len(words),20) if c.bit_count()==20]
    rng = random.Random(50420)
    table = masks(9)
    best, orbits, prime_sizes = {},set(),set()
    realizable = tested = 0
    def record(k,conf,total):
        n = 1+max(j for _,j in conf)
        if n>=8 and total>best.get(n,{}).get("W",0):
            w,deleted = audit(conf,k)
            assert sum(w)==total and max(deleted)<total
            best[n] = dict(K=9,n=n,W=total,edges=[conf[p] for p in combinations(range(n),2)],
                           weights=w,deleted=deleted)
            print("sink",n,total,flush=True)
    for clique in cliques:
        chosen = [w for i,w in enumerate(words) if clique >> i & 1]
        key = min(tuple(sorted(rot(w,d,18) for w in chosen)) for d in range(18))
        if key in orbits:
            continue
        orbits.add(key)
        is_realizable = False
        for attempt in range(5):
            if attempt:
                rng.shuffle(chosen)
            conf = check(9,chosen)
            if conf is None:
                break
            is_realizable = True
            tested += 1
            all_subsets(conf,table,record)
            for quotient in module_quotients(conf):
                n = 1+max(j for _,j in quotient)
                if n>=8:
                    explore(quotient,9,table,rng,record)
            prime_sizes.add(n)
        realizable += is_realizable
    print(len(cliques),len(orbits),realizable,tested,sorted(prime_sizes),flush=True)
    result = dict(word_cliques=len(cliques),rotation_orbits=len(orbits),realizable_orbits=realizable,
                  realizations_sampled=tested,subsets_of_size_at_least_eight=tested*sum(comb(20,i) for i in range(8,21)),
                  prime_quotient_sizes=sorted(prime_sizes),witnesses=list(best.values()))
    Path("deletion_extremal9.json").write_text(json.dumps(result,indent=1)+"\n",encoding="utf-8")


if __name__ == "__main__":
    main()
