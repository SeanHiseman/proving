"""Explicit strict sinks from cyclic polygons, glued polygons, and gap expansions."""
import json
from itertools import combinations, combinations_with_replacement, product
from pathlib import Path

from deletion_sample import audit


def lift(conf, k, step, new_k):
    return {p: step[d % k]+(d//k)*new_k for p,d in conf.items()}


def main():
    best = {}
    def record(k, conf, source):
        n = 1+max(j for _,j in conf)
        w,deleted = audit(conf,k)
        if max(deleted) >= sum(w):
            return
        key = k,n
        if sum(w) > best.get(key,{}).get("W",0):
            best[key] = dict(K=k,n=n,W=sum(w),source=source,weights=w,deleted=deleted,
                             edges=[conf[p] for p in combinations(range(n),2)])

    for k in (7,9,11):
        # Chord angles on a regular k-gon after a common rotation.
        for n in range(8,k+1):
            for pts in combinations(range(k),n):
                if pts[0] == 0:
                    record(k,{(i,j): pts[i]+pts[j] for i,j in combinations(range(n),2)},"polygon")
        # A cut into two polygon blocks. Their occupied lines avoid the
        # joining line 0 and both its neighbors, making mixed triangles valid.
        blocks = {}
        for size in range(3,k-2):
            base = {(i,j):i+j for i,j in combinations(range(size),2)}
            blocks[size] = [lift(base,size,levels,k)
                            for levels in combinations(range(2,k-1),size)]
        for a,b in combinations_with_replacement(blocks,2):
            if not 8 <= a+b <= 12:
                continue
            for ca,cb in product(blocks[a],blocks[b]):
                conf = {**ca, **{(a+i,a+j):d for (i,j),d in cb.items()},
                        **{(i,a+j):0 for i in range(a) for j in range(b)}}
                record(k,conf,"two polygons")
    for path in sorted(Path(".").glob("deletion_*.jsonl")):
        if path.exists():
            for line in path.read_text().splitlines():
                row = json.loads(line)
                if "edges" in row:
                    source = "equal-weight SAT" if "target_weight" in row else "CP-SAT"
                    record(row["K"],dict(zip(combinations(range(row["n"]),2),row["edges"])), source)
    for (k,n),row in sorted(best.copy().items()):
        if k == 9:
            conf = dict(zip(combinations(range(n),2),row["edges"]))
            for cut in range(k):
                record(11,lift(conf,k,[c+2*(c>cut) for c in range(k)],11), "expanded K=9 gap")
    rows = [r for _,r in sorted(best.items())]
    Path("deletion_examples.json").write_text(json.dumps(rows,indent=1)+"\n",encoding="utf-8")
    print([(r["K"],r["n"],r["W"],r["source"]) for r in rows])


if __name__ == "__main__":
    main()
