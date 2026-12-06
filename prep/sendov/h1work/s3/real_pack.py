"""Pointwise odd-arc lemma on real skeletons (ROUND12 §6c).

Same count as cube_pack.py, with S' = empty and odd k, but the centers form an
actual D(K) configuration. It uses the linear (H2) form: N points in order,
forward labels a_ij in the occupied class set A, betweenness, gap >= 2, and the
twist. The cut junction K-1|0 lies in the wrap arc, which must be odd (arc 0).
A forward ray of p has sign + and a backward ray sign -. The type of p is its
set of regions with signs; N(type, k) is cube_pack.weight.

python real_pack.py K "A" N k [seconds [least]]   (least: feasibility of sum >= least)
  A = comma-separated classes, or "all", or "all-5,6"
"""
import sys
from math import comb

from ortools.sat.python import cp_model

from cube_pack import weight


def regions(K, A):
    A = sorted(A)
    arcs = [(A[i], A[(i+1) % len(A)], (A[(i+1) % len(A)] - A[i]) % K or K) for i in range(len(A))]
    wrap = arcs[-1]
    assert wrap[2] % 2 == 1, "the wrap arc must be odd"
    order = [wrap] + arcs[:-1]          # arc 0 first, then cyclically
    reg, r = {}, -1
    for (lo, hi, ln) in order:
        if ln % 2:
            r += 1
        reg[hi] = r                     # class hi follows this arc
    n = r + 1
    return n, reg


def solve(K, A, N, k, seconds=600, workers=2, least=None):
    n, reg = regions(K, A)
    e = (n - 1)//2
    target = 2*comb(e, k) + (comb(e-1, k-1) if k else 0)
    types = []
    from itertools import product
    for mask in range(1, 1 << n):
        cuts = [i for i in range(n) if mask >> i & 1]
        for signs in product((0, 1), repeat=len(cuts)):
            w = weight(n, cuts, signs, k)
            if w:
                types.append((cuts, signs, w))
    m = cp_model.CpModel()
    P = [(i, j) for i in range(N) for j in range(i+1, N)]
    x = {(i, j, v): m.NewBoolVar(f"x{i}_{j}_{v}") for (i, j) in P for v in A}
    a = {}
    for (i, j) in P:
        m.AddExactlyOne(x[i, j, v] for v in A)
        a[i, j] = m.NewIntVar(0, K-1, f"a{i}_{j}")
        m.Add(a[i, j] == sum(v*x[i, j, v] for v in A))
    for i in range(N):
        for j in range(i+1, N):
            for l in range(j+1, N):
                b = m.NewBoolVar("")
                m.Add(a[i, j] <= a[i, l]).OnlyEnforceIf(b)
                m.Add(a[i, l] <= a[j, l]).OnlyEnforceIf(b)
                m.Add(a[i, j] + 2 <= a[j, l]).OnlyEnforceIf(b)
                m.Add(a[j, l] <= a[i, l]).OnlyEnforceIf(b.Not())
                m.Add(a[i, l] <= a[i, j]).OnlyEnforceIf(b.Not())
                m.Add(a[j, l] + 2 <= a[i, j]).OnlyEnforceIf(b.Not())
    if 0 in A and K-1 in A:
        for p in range(N):
            for side in (0, 1):
                nb = [(p, q) for q in range(p+1, N)] if side == 0 else [(q, p) for q in range(p)]
                for e1 in nb:
                    for e2 in nb:
                        if e1 != e2:
                            m.AddBoolOr([x[e1 + (0,)].Not(), x[e2 + (K-1,)].Not()])
    for v in A:
        m.AddBoolOr([x[i, j, v] for (i, j) in P])
    fwd, bwd = {}, {}
    for p in range(N):
        for r in range(n):
            vs = [v for v in A if reg[v] == r]
            for side, store in ((0, fwd), (1, bwd)):
                lits = ([x[p, q, v] for q in range(p+1, N) for v in vs] if side == 0
                        else [x[q, p, v] for q in range(p) for v in vs])
                f = m.NewBoolVar("")
                if lits:
                    m.AddMaxEquality(f, lits)
                else:
                    m.Add(f == 0)
                store[p, r] = f
    obj = []
    for p in range(N):
        sels = []
        for t, (cuts, signs, w) in enumerate(types):
            s = m.NewBoolVar("")
            sign = dict(zip(cuts, signs))
            for r in range(n):
                if r not in sign:
                    m.AddImplication(s, fwd[p, r].Not())
                    m.AddImplication(s, bwd[p, r].Not())
                elif sign[r] == 0:
                    m.AddImplication(s, fwd[p, r])
                    m.AddImplication(s, bwd[p, r].Not())
                else:
                    m.AddImplication(s, bwd[p, r])
                    m.AddImplication(s, fwd[p, r].Not())
            sels.append(s)
            obj.append(w*s)
        m.AddAtMostOne(sels)
    if least:
        m.Add(sum(obj) >= least)
    else:
        m.Maximize(sum(obj))
    solver = cp_model.CpSolver()
    solver.parameters.max_time_in_seconds = seconds
    solver.parameters.num_workers = workers
    st = solver.Solve(m)
    lab = None
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        lab = {(i, j): solver.Value(a[i, j]) for (i, j) in P}
    if least:
        val = sum(solver.Value(t) for t in obj) if lab else 0
        return solver.StatusName(st), val, least, target, e, lab
    return solver.StatusName(st), solver.ObjectiveValue(), solver.BestObjectiveBound(), target, e, lab


def parse(K, s):
    if s.startswith("all"):
        drop = {int(t) for t in s[4:].split(",") if t} if "-" in s else set()
        return [v for v in range(K) if v not in drop]
    return [int(t) for t in s.split(",")]


if __name__ == "__main__":
    K, A, N, k = int(sys.argv[1]), parse(int(sys.argv[1]), sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
    sec = float(sys.argv[5]) if len(sys.argv) > 5 else 600
    least = int(sys.argv[6]) if len(sys.argv) > 6 else None
    st, val, bound, target, e, lab = solve(K, A, N, k, sec, least=least)
    print(f"K={K} A={sys.argv[2]} N={N} k={k} e={e}: {st} max {val:.0f} bound {bound:.0f} target {target}"
          f" {'EXCEEDS' if val > target else 'ok'}", flush=True)
    if lab and val > target:
        print(lab)
