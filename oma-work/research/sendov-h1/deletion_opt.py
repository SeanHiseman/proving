"""Exact CP-SAT formulation for strict one-point deletion sinks in cut order."""
import argparse
import json
from itertools import combinations
from pathlib import Path

from ortools.sat.python import cp_model
from contract_check import directions, valid
from deletion_sample import audit, masks


def build(k, n):
    model = cp_model.CpModel()
    pairs = list(combinations(range(n), 2))
    edge = {p: [model.new_bool_var("") for _ in range(k)] for p in pairs}
    for row in edge.values():
        model.add_exactly_one(row)
    for i,j,h in combinations(range(n), 3):
        for a,x in enumerate(edge[i,j]):
            for b,y in enumerate(edge[j,h]):
                model.add_bool_or([~x, ~y, *(v for c,v in enumerate(edge[i,h])
                                             if valid(a,b,c+k,2*k,k))])
    # Rotate the cut to the first occupied ray at the first point. All its
    # other rays stay in the forward half, so it is still first after sorting.
    model.add_bool_or([edge[0,j][0] for j in range(1,n)])
    value = masks(k)
    m = (k-1)//2
    value[0] = 1 << m  # Monotone extension; a star here always has neighbors.
    # Compile the one-mask lookup into its monotone boundary for each output
    # bit. This avoids duplicating a 2^K-row SAT table for every deletion.
    boundaries = []
    for power in range(1,m):
        good = [w >= 1 << power for w in value]
        true_max, false_min = [], []
        for mask, ok in enumerate(good):
            inside = [c for c in range(k) if mask >> c & 1]
            outside = [c for c in range(k) if not mask >> c & 1]
            if ok and all(not good[mask | (1 << c)] for c in outside):
                true_max.append(outside)
            if not ok and all(good[mask ^ (1 << c)] for c in inside):
                false_min.append(inside)
        boundaries.append((true_max, false_min))

    def weight(occ):
        outputs = []
        for true_max, false_min in boundaries:
            z = model.new_bool_var("")
            for outside in true_max:
                model.add_bool_or([z, *(occ[c] for c in outside)])
            for inside in false_min:
                model.add_bool_or([~z, *(~occ[c] for c in inside)])
            outputs.append(z)
        return 1+sum((1 << i)*z for i,z in enumerate(outputs))

    weights, after = [], [[] for _ in range(n)]
    for p in range(n):
        rows = {q: edge[min(p,q),max(p,q)] for q in range(n) if q != p}
        occ, repeated = [], []
        for c in range(k):
            count = sum(row[c] for row in rows.values())
            present, twice = model.new_bool_var(""), model.new_bool_var("")
            for bit, bound in ((present, 1), (twice, 2)):
                model.add(count >= bound).only_enforce_if(bit)
                model.add(count < bound).only_enforce_if(~bit)
            occ.append(present)
            repeated.append(twice)
        weights.append(weight(occ))
        for q,row in rows.items():
            left = []
            for c,x in enumerate(row):
                z = model.new_bool_var("")
                model.add(z == repeated[c]).only_enforce_if(x)
                model.add(z == occ[c]).only_enforce_if(~x)
                left.append(z)
            after[q].append(weight(left))
    total = sum(weights)
    for remaining in after:
        model.add(sum(remaining) < total)
    # The exact substitution theorem and the established values of L(K).
    if k in (7,9,11):
        model.add(total <= 5 << (m-2))
    model.maximize(total)
    return model, edge, total


def solve(k, n, seconds, workers, hints):
    model, edge, total = build(k,n)
    if hints:
        _, rays = directions(dict(zip(edge,hints)),k)
        first = min(range(n),key=lambda p: sum(rays[p,q]>=k for q in range(n) if q!=p))
        shift = min(rays[first,q] for q in range(n) if q!=first)
        rays = {p:(d-shift)%(2*k) for p,d in rays.items()}
        order = sorted(range(n),key=lambda p: sum(rays[p,q]>=k for q in range(n) if q!=p))
        for i,j in edge:
            d = rays[order[i],order[j]]
            assert d < k
            for c,x in enumerate(edge[i,j]):
                model.add_hint(x, int(d == c))
    solver = cp_model.CpSolver()
    solver.parameters.num_workers = workers
    solver.parameters.max_time_in_seconds = seconds
    solver.parameters.random_seed = 50409
    status = solver.solve(model)
    result = dict(K=k,n=n,status=solver.status_name(status),seconds=round(solver.wall_time,2),
                  best_bound=solver.best_objective_bound,workers=workers)
    if status in (cp_model.FEASIBLE, cp_model.OPTIMAL):
        conf = {p: next(c for c,v in enumerate(row) if solver.value(v)) for p,row in edge.items()}
        w, deleted = audit(conf,k)
        assert sum(w) == solver.value(total) and max(deleted) < sum(w)
        result.update(W=sum(w), weights=w, deleted=deleted, edges=list(conf.values()))
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("k", type=int)
    parser.add_argument("sizes", type=int, nargs="+")
    parser.add_argument("--seconds", type=int, default=90)
    parser.add_argument("--workers", type=int, choices=range(1,5), default=2)
    parser.add_argument("--hints", type=Path)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    hints = json.loads(args.hints.read_text()) if args.hints else []
    with args.output.open("w", encoding="utf-8") as out:
        for n in args.sizes:
            hint = next((r["edges"] for r in hints if (r["K"],r["n"]) == (args.k,n)), None)
            row = solve(args.k,n,args.seconds,args.workers,hint)
            print(json.dumps(row), file=out, flush=True)
            print({k:v for k,v in row.items() if k != "edges"}, flush=True)
