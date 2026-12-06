"""Bounded SAT search for strict sinks in which every center has the same weight."""
import json
from itertools import combinations
from pathlib import Path
from threading import Timer
from pysat.formula import IDPool
from pysat.solvers import Solver
from contract_check import valid
from deletion_sample import audit, masks


def run(k,n,w,budget):
    weights = masks(k)
    weights[0] = 1 << ((k-1)//2)
    def boundary(threshold):
        return [m for m,v in enumerate(weights) if v>=threshold and
                all(weights[m | 1 << c]<threshold for c in range(k) if not m >> c & 1)]
    pool = IDPool()
    edges = {p:[pool.id() for _ in range(k)] for p in combinations(range(n),2)}
    with Solver(name="glucose4") as solver:
        for row in edges.values():
            solver.add_clause(row)
            for a,b in combinations(row,2):
                solver.add_clause([-a,-b])
        solver.add_clause([edges[0,j][0] for j in range(1,n)])
        for i,j,h in combinations(range(n),3):
            for a,x in enumerate(edges[i,j]):
                for b,y in enumerate(edges[j,h]):
                    solver.add_clause([-x,-y,*[v for c,v in enumerate(edges[i,h])
                                               if valid(a,b,c+k,2*k,k)]])
        lower, upper = boundary(w), boundary(2*w)
        for p in range(n):
            rows = [row for (i,j),row in edges.items() if p in (i,j)]
            if w>1:
                choices = []
                for m in lower:
                    choose = pool.id()
                    choices.append(choose)
                    for row in rows:
                        for c,x in enumerate(row):
                            if not m >> c & 1:
                                solver.add_clause([-choose,-x])
                solver.add_clause(choices)
            # Removing any single neighbor must leave some class outside
            # each maximal mask whose weight is at least twice the target.
            for m in upper:
                outside = [c for c in range(k) if not m >> c & 1]
                for omitted in range(len(rows)):
                    solver.add_clause([row[c] for j,row in enumerate(rows) if j!=omitted for c in outside])
        solver.conf_budget(budget)
        timer = Timer(20,solver.interrupt)
        timer.start()
        try:
            status = solver.solve_limited(expect_interrupt=True)
        finally:
            timer.cancel()
            timer.join()
        result = dict(K=k,n=n,target_weight=w,status={None:"UNKNOWN",True:"SAT",False:"UNSAT"}[status],
                      conflict_budget=budget,seconds_limit=20,conflicts=solver.accum_stats()["conflicts"])
        if status:
            vals = set(solver.get_model())
            conf = {e:next(c for c,x in enumerate(row) if x in vals) for e,row in edges.items()}
            ws,deleted = audit(conf,k)
            assert set(ws)=={w} and set(deleted)=={(n-1)*w}
            result.update(W=n*w,weights=ws,deleted=deleted,edges=list(conf.values()))
        return result


if __name__ == "__main__":
    with Path("deletion_equal.jsonl").open("w",encoding="utf-8") as out:
        for k,n,w in ((9,10,1),(11,10,1),(9,9,2),(9,10,2),(11,9,4),(11,10,4),(9,17,1)):
            row = run(k,n,w,12000)
            print(json.dumps(row),file=out,flush=True)
            print(k,n,w,row["status"],flush=True)
