"""ROUND10: the K=33, 165-point configuration of ROUND5 (no adjacent same-J partition).

(1) Single-subset Half Lemma: for each adjacent J, is there a compressible subset of size 83?
(2) Mixed partition: S = T1 u T2 with T1 compressible under J1 and T2 under J2 (J1 != J2).
    This still gives |S| <= 2 L(K-2).  We test pairs of junction pairs.

python half_mixed.py [adjacent|all]
"""
import sys
import time
from itertools import combinations

import numpy as np
from ortools.sat.python import cp_model

from substitution_obstructions import build, K
from half_blowup import phi_map, valid


def bad_list(Dm, k, js, tri):
    ph = np.array(phi_map(k, js))
    k2, mod2 = k - 2, 2 * (k - 2)
    i, j, h = tri
    a, b, c = ph[Dm[i, j]], ph[Dm[j, h]], ph[Dm[h, i]]
    t = np.stack([(b - a) % mod2, (c - b) % mod2, (a - c) % mod2])
    ok1 = ((t >= 2) & (t <= k2)).all(axis=0)
    tn = (-t) % mod2
    ok2 = ((tn >= 2) & (tn <= k2)).all(axis=0)
    bad = ~(ok1 | ok2)
    return np.stack([i[bad], j[bad], h[bad]], axis=1)


def solve(n, bad1, bad2=None, target=None, seconds=60):
    m = cp_model.CpModel()
    x = [m.NewBoolVar("") for _ in range(n)]
    for a, b, c in bad1:
        m.AddBoolOr([x[a].Not(), x[b].Not(), x[c].Not()])
    if bad2 is not None:
        for a, b, c in bad2:
            m.AddBoolOr([x[a], x[b], x[c]])
    if target:
        m.Add(sum(x) >= target)
    s = cp_model.CpSolver()
    s.parameters.max_time_in_seconds = seconds
    s.parameters.num_workers = 2
    st = s.Solve(m)
    return s.StatusName(st), [i for i in range(n) if s.Value(x[i])] if st in (cp_model.OPTIMAL, cp_model.FEASIBLE) else None


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "adjacent"
    D = build("pentagon")
    n = len(D)
    Dm = np.array([[0 if v is None else v for v in row] for row in D], dtype=np.int64)
    tri = tuple(np.array(v) for v in zip(*combinations(range(n), 3)))
    Js = [tuple(sorted(((c - 1) % K, c))) for c in range(K)] if mode == "adjacent" else \
        list(combinations(range(K), 2))
    t0 = time.time()
    bads = {js: bad_list(Dm, K, js, tri) for js in Js}
    print(f"{n} points, {len(Js)} junction pairs, bad-triple counts min/max",
          min(len(b) for b in bads.values()), max(len(b) for b in bads.values()), f"({time.time() - t0:.0f}s)", flush=True)
    # (1) single subset
    half = (n + 1) // 2
    for js in Js[:6]:
        st, T = solve(n, bads[js], target=half)
        if T:
            Dd = {(p, q): D[p][q] for p in T for q in T if p != q}
            assert all(valid(*(phi_map(K, js)[Dd[e]] for e in ((p, q), (q, r), (r, p))), 2 * (K - 2), K - 2)
                       for p, q, r in combinations(T, 3))
        print("single subset", js, st, len(T) if T else None, flush=True)
    # (2) mixed partitions
    found = 0
    for J1, J2 in combinations(Js, 2):
        st, T1 = solve(n, bads[J1], bads[J2], seconds=30)
        if T1 is not None:
            T2 = [i for i in range(n) if i not in set(T1)]
            print("mixed partition", J1, J2, st, "sizes", len(T1), len(T2), flush=True)
            found += 1
            if found >= 3:
                break
    print("mixed partitions found:", found, f"({time.time() - t0:.0f}s)")
