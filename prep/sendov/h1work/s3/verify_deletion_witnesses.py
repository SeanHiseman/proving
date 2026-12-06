"""Independent angle and free-class checks of the round-nine JSON witnesses."""
import json
from itertools import combinations
from pathlib import Path


def verify(row):
    k,n = row["K"],row["n"]
    pairs = list(combinations(range(n),2))
    assert len(row["edges"])==len(pairs)
    rays = dict(zip(pairs,row["edges"]))
    assert all(0<=d<2*k for d in rays.values())
    rays.update({(q,p):(d+k)%(2*k) for (p,q),d in list(rays.items())})
    for tri in combinations(range(n),3):
        angles = []
        for p in tri:
            a,b = [rays[p,q] for q in tri if q!=p]
            angles.append(min((a-b)%(2*k),(b-a)%(2*k)))
        assert max(angles)<=k-2 and sum(angles)==k
    def weights(points):
        out = []
        for p in points:
            blocked = {(rays[p,q]+h)%k for q in points if q!=p for h in (-1,0,1)}
            # In each free run, greedily pick the first available class.
            start = min(blocked)
            chosen = set()
            for j in range(1,k):
                c = (start+j)%k
                if c not in blocked and (c-1)%k not in chosen:
                    chosen.add(c)
            out.append(1 << len(chosen))
        return out
    w = weights(range(n))
    deleted = [sum(weights([q for q in range(n) if q!=p])) for p in range(n)]
    assert w==row["weights"] and sum(w)==row["W"]
    assert deleted==row["deleted"] and max(deleted)<sum(w)


if __name__ == "__main__":
    rows = []
    for path in sorted(Path(".").glob("deletion_*.json*")):
        if path.suffix==".jsonl":
            rows.extend(r for line in path.read_text().splitlines() if "edges" in (r:=json.loads(line)))
        else:
            data = json.loads(path.read_text())
            rows.extend(data["witnesses"] if isinstance(data,dict) else data)
    for row in rows:
        verify(row)
    seed = next(r for r in rows if r["K"]==11 and r["n"]==8 and r["W"]==33)
    missing = next(c for c in range(11) if c not in [d%11 for d in seed["edges"]])
    for h in range(1,6):
        k = 11+2*h
        edges = [(d%11)+2*h*((d%11)>missing)+(d//11)*k for d in seed["edges"]]
        verify(dict(K=k,n=8,edges=edges,W=33 << h,weights=[w << h for w in seed["weights"]],
                    deleted=[w << h for w in seed["deleted"]]))
    print(len(rows),"archived witnesses checked; five lifted eight-center examples checked")
