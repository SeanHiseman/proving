"""Targeted insertion search. Only accept a sink after rebuilding all deletions."""
import json
from itertools import combinations
from pathlib import Path

from deletion_sample import audit, inspect, masks
from contract_check import valid


def extensions(conf,k,table,limit=30000):
    n, rays = inspect(conf,k)
    full = (1 << (2*k))-1
    star = [sum(1 << c for c in {rays[p,q]%k for q in range(n) if q!=p}) for p in range(n)]
    loss = [[table[s]-table[s | (1 << (d%k))] for d in range(2*k)] for s in star]
    allowed = {}
    for p,q in rays:
        for a in range(2*k):
            allowed[p,q,a] = sum(1 << b for b in range(2*k)
                                 if valid(rays[p,q],b,(a+k)%(2*k),2*k,k))
    new = {}
    nodes = 0
    def search(domains,mask,lost):
        nonlocal nodes
        if nodes >= limit:
            return
        nodes += 1
        if not domains:
            candidate = {**conf, **{(p,n):d for p,d in new.items()}}
            w, deleted = audit(candidate,k)
            if sum(w)>max(deleted):
                yield candidate,w,deleted
            return
        p = min(domains,key=lambda i: domains[i].bit_count())
        for d in sorted((d for d in range(2*k) if domains[p] >> d & 1),key=loss[p].__getitem__):
            newmask = mask | (1 << (d%k))
            cost = lost+loss[p][d]
            if cost >= table[newmask]:
                continue
            next_domains = {q:v & allowed[p,q,d] for q,v in domains.items() if q!=p}
            if all(next_domains.values()):
                new[p] = d
                yield from search(next_domains,newmask,cost)
                del new[p]
            if nodes >= limit:
                break
    yield from search(dict.fromkeys(range(n),full),0,0)


def main():
    best, seeds = {}, []
    rows = json.loads(Path("deletion_examples.json").read_text())
    rows += json.loads(Path("deletion_samples.json").read_text())["witnesses"]
    for path in Path(".").glob("deletion_opt*.jsonl"):
        rows.extend(r for line in path.read_text().splitlines() if "edges" in (r:=json.loads(line)))
    for row in rows:
        if 7 <= row["n"] <= 10:
            seeds.append((row["K"],row["n"],tuple(row["edges"])))
    seen = set(seeds)
    tables = {k:masks(k) for k in (7,9,11)}
    for k,n,edges in sorted(seen):
        conf = dict(zip(combinations(range(n),2),edges))
        # Insertion, or replacing one of the original centers.
        for omitted in [None,*range(n)]:
            pts = [p for p in range(n) if p!=omitted]
            if len(pts)<7:
                continue
            sub = {(i,j):conf[pts[i],pts[j]] for i,j in combinations(range(len(pts)),2)}
            for new,w,deleted in extensions(sub,k,tables[k]):
                key = k,len(w)
                if sum(w)>best.get(key,{}).get("W",0):
                    best[key] = dict(K=k,n=len(w),W=sum(w),weights=w,deleted=deleted,
                                     edges=[new[e] for e in combinations(range(len(w)),2)])
                    print(k,len(w),sum(w),flush=True)
    Path("deletion_extended.json").write_text(json.dumps(list(best.values()),indent=1)+"\n",encoding="utf-8")


if __name__ == "__main__":
    main()
