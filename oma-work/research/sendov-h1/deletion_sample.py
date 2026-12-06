"""Sample strict deletion sinks. Run in the s3 directory, or pass --data."""
import argparse
import json
import pickle
import random
from collections import Counter
from itertools import combinations
from pathlib import Path

from contract_check import directions, r_of, valid


def masks(k):
    return [1 << r_of({c for c in range(k) if a >> c & 1}, k)[0]
            for a in range(1 << k)]


def fresh(k, n, count, rng):
    """One-hot forward labels in cut order. Block each returned labeling."""
    from pysat.solvers import Solver

    pairs = list(combinations(range(n), 2))
    edge = {p: list(range(1+i*k, 1+(i+1)*k)) for i, p in enumerate(pairs)}
    with Solver(name="glucose4") as solver:
        for row in edge.values():
            solver.add_clause(row)
            for a, b in combinations(row, 2):
                solver.add_clause([-a, -b])
        for i, j, h in combinations(range(n), 3):
            for a, x in enumerate(edge[i, j]):
                for b, y in enumerate(edge[j, h]):
                    support = [v for c, v in enumerate(edge[i, h])
                               if valid(a, b, c+k, 2*k, k)]
                    solver.add_clause([-x, -y, *support])
        for _ in range(count):
            solver.set_phases([rng.choice(row) for row in edge.values()])
            for attempt in range(16):
                assumptions = ([rng.choice(edge[p]) for p in rng.sample(pairs, 3)]
                               if attempt < 15 else [])
                if solver.solve(assumptions=assumptions):
                    break
            else:
                return
            model = set(solver.get_model())
            answer = {p: next(i for i, v in enumerate(row) if v in model)
                      for p, row in edge.items()}
            solver.add_clause([-edge[p][v] for p, v in answer.items()])
            yield answer


def inspect(conf, k):
    n, rays = directions(conf, k)
    assert len(conf) == n*(n-1)//2
    assert all(0 <= d < 2*k for d in conf.values())
    assert all(valid(rays[i,j], rays[j,h], rays[h,i], 2*k, k)
               for i, j, h in combinations(range(n), 3))
    return n, rays


def audit(conf, k):
    """Rebuild the remaining class sets from scratch for every deletion."""
    n, rays = inspect(conf, k)
    def values(points):
        return [1 << r_of({rays[p,q] % k for q in points if q != p}, k)[0]
                for p in points]
    weights = values(range(n))
    deleted = [sum(values([q for q in range(n) if q != p])) for p in range(n)]
    return weights, deleted


def explore(conf, k, table, rng, record):
    n, rays = inspect(conf, k)
    by_class = [[0]*k for _ in range(n)]
    for (p, q), d in rays.items():
        by_class[p][d % k] |= 1 << q
    seen = {}
    def choices(state):
        if state in seen:
            return seen[state]
        points = [p for p in range(n) if state >> p & 1]
        base, gain, weights = 0, dict.fromkeys(points, 0), {}
        for p in points:
            incident = [v & state for v in by_class[p]]
            mask = sum(1 << c for c, v in enumerate(incident) if v)
            w = weights[p] = table[mask]
            base += w
            for c, v in enumerate(incident):
                if v and v & (v-1) == 0:
                    gain[v.bit_length()-1] += table[mask ^ (1 << c)] - w
        moves = [(gain[p]-weights[p], p) for p in points if gain[p] >= weights[p]]
        if not moves:
            sub = {(i,j): rays[points[i],points[j]]
                   for i,j in combinations(range(len(points)), 2)}
            record(k, sub, base)
        seen[state] = moves
        return moves

    def walk(state, greedy):
        while state.bit_count() >= 3:
            moves = choices(state)
            if not moves:
                break
            _, p = max(moves) if greedy else rng.choice(moves)
            state ^= 1 << p

    full = (1 << n)-1
    # Include induced random starts. A sink need not be on an improving path
    # from the complete input. All moves after choosing a start are improving or flat.
    starts = [full]
    for _ in range(18):
        pts = rng.sample(range(n), rng.randint(min(8,n), min(n, 18)))
        starts.append(sum(1 << p for p in pts))
    for state in starts:
        walk(state, True)
        walk(state, False)
    frontier = [full]
    for _ in range(3):
        nxt = set()
        for state in frontier:
            if state.bit_count() >= 3:
                moves = choices(state)
                for _, p in rng.sample(moves, min(3, len(moves))):
                    nxt.add(state ^ (1 << p))
        frontier = sorted(nxt)
    for state in frontier:
        walk(state, False)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--data", type=Path, default=Path("."))
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    rng = random.Random(50409)
    best, counts, sources = {}, Counter(), {}
    def record(k, conf, total):
        n = 1+max(j for _,j in conf)
        counts[k,n] += 1
        if total > best.get((k,n), {}).get("W", 0):
            w, deleted = audit(conf, k)
            assert sum(w) == total and max(deleted) < total
            best[k,n] = dict(K=k, n=n, W=total, weights=w, deleted=deleted,
                             edges=[conf[p] for p in combinations(range(n), 2)])
    for k in (7, 9, 11):
        table = masks(k)
        for prefix in ("samp", "hard", "confs"):
            for f in sorted(args.data.glob(f"{prefix}_{k}_*.pkl")):
                with f.open("rb") as stream:
                    configs = pickle.load(stream)
                sources[f.name] = len(configs)
                for conf in configs:
                    explore(conf, k, table, rng, record)
        for n in ((8,9,10) if k == 7 else (8,9,10,12,14)):
            label = f"SAT_{k}_{n}"
            sources[label] = 0
            for conf in fresh(k, n, 18, rng):
                sources[label] += 1
                explore(conf, k, table, rng, record)
        print(k, sorted((n,v["W"]) for (kk,n),v in best.items() if kk == k), flush=True)
    result = dict(seed=50409, sources=sources,
                  witnesses=[dict(v, hits=counts[key]) for key,v in sorted(best.items())])
    args.output.write_text(json.dumps(result, indent=1)+"\n", encoding="utf-8")


if __name__ == "__main__":
    main()
