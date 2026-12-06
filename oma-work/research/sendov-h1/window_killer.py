"""Search for a D(K) configuration in which every window needs a large transversal.

hamiltoneyeinc's bound: N <= 2^m + tau_w for every window w, where tau_w is the minimum
vertex cover of the window-w chains. In direction terms a window-w chain is a triangle
(i, j, h) whose apex j has rays to i and h in directions {w+K, w+2} or {w+2+K, w}:
an angle of exactly K-2 between line classes w and w+2. Their route needs some window
with tau_w <= 2^(m-2). This asks CP-SAT for N points in which every window has
tau_w >= 2^(m-2)+1 (so the route fails there even though N may be small).
Usage: python window_killer.py K N
"""
import sys
from itertools import combinations
from ortools.sat.python import cp_model


def main(k, n):
    mod = 2 * k
    need = 2 ** ((k - 1) // 2 - 2) + 1
    m = cp_model.CpModel()
    x = {}
    for i, j in combinations(range(n), 2):
        for d in range(mod):
            x[i, j, d] = m.NewBoolVar("")
        m.AddExactlyOne(x[i, j, d] for d in range(mod))
    m.Add(x[0, 1, 0] == 1)

    def ray(p, q, d):
        return x[p, q, d] if p < q else x[q, p, (d + k) % mod]

    def valid(a, b, c):
        turns = ((b - a) % mod, (c - b) % mod, (a - c) % mod)
        return all(2 <= t <= k for t in turns) or all(2 <= (-t) % mod <= k for t in turns)

    for i, j, h in combinations(range(n), 3):
        for a in range(mod):
            for b in range(mod):
                bad = [c for c in range(mod) if not valid(a, b, (c + k) % mod)]
                # i->j = a, j->h = b, i->h = c (so h->i = c+K)
                for c in bad:
                    m.AddBoolOr([x[i, j, a].Not(), x[j, h, b].Not(), x[i, h, c].Not()])
    chain = {}
    for w in range(k):
        pats = [((w + k) % mod, (w + 2) % mod), ((w + 2 + k) % mod, w % mod)]
        for j in range(n):
            for i, h in combinations([v for v in range(n) if v != j], 2):
                z = m.NewBoolVar("")
                opts = []
                for a, b in pats:
                    for p, q in ((i, h), (h, i)):
                        y = m.NewBoolVar("")
                        m.AddBoolAnd([ray(j, p, a), ray(j, q, b)]).OnlyEnforceIf(y)
                        m.AddBoolOr([ray(j, p, a).Not(), ray(j, q, b).Not()]).OnlyEnforceIf(y.Not())
                        opts.append(y)
                m.AddMaxEquality(z, opts)
                chain[w, j, i, h] = z
        for size in range(need - 1, need):
            for S in combinations(range(n), size):
                s = set(S)
                m.AddBoolOr([z for (ww, j, i, h), z in chain.items()
                             if ww == w and not ({i, j, h} & s)])
    solver = cp_model.CpSolver()
    solver.parameters.max_time_in_seconds = 600
    solver.parameters.num_workers = 4
    res = solver.Solve(m)
    print(f"K={k} N={n} every window tau>={need}:", solver.StatusName(res), flush=True)
    if res in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        conf = {(i, j): next(d for d in range(mod) if solver.Value(x[i, j, d]))
                for i, j in combinations(range(n), 2)}
        print(conf)


if __name__ == "__main__":
    main(int(sys.argv[1]), int(sys.argv[2]))
