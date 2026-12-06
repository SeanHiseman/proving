"""ROUND10: the Half Lemma on full blow-ups of skeletons.

For a D(K) skeleton S (dict {(i,j): d}, i<j, d in Z/2K), build the full blow-up X(S):
each center p becomes the 2^r(p)-point cube on alternate free classes of its gaps
(ROUND5 capacity construction, highest-differing-bit rule).  All triangles of X are
checked directly.  For every junction pair J the largest subset of X compressing
under J is computed exactly (CP-SAT maximum independent set of the bad-triple 3-graph).

Half Lemma for X  <=>  max_J alpha_J(X) >= |X|/2.

Usage (library): from half_blowup import blowup, alpha_all
"""
from itertools import combinations
import sys

from ortools.sat.python import cp_model


def valid(a, b, c, mod, k):
    turns = ((b - a) % mod, (c - b) % mod, (a - c) % mod)
    return all(2 <= x <= k for x in turns) or all(2 <= (-x) % mod <= k for x in turns)


def full_dirs(conf, k):
    n = 1 + max(max(e) for e in conf)
    d = {}
    for (i, j), v in conf.items():
        d[i, j] = v % (2 * k)
        d[j, i] = (v + k) % (2 * k)
    return n, d


def check_all(n, d, k):
    mod = 2 * k
    for i, j, h in combinations(range(n), 3):
        if not valid(d[i, j], d[j, h], d[h, i], mod, k):
            return (i, j, h)
    return None


def levels_of(classes, k):
    """Alternate free classes in each gap of the line-class set (ROUND5)."""
    cl = sorted(set(classes))
    lv = []
    if len(cl) == 1:
        gaps = [(cl[0], k)]
    else:
        gaps = [(cl[i], (cl[(i + 1) % len(cl)] - cl[i]) % k) for i in range(len(cl))]
    for a, g in gaps:
        x = 2
        while x <= g - 2:
            lv.append((a + x) % k)
            x += 2
    return lv


def r_of(classes, k):
    cl = sorted(set(classes))
    if len(cl) == 1:
        gaps = [k]
    else:
        gaps = [(cl[(i + 1) % len(cl)] - cl[i]) % k for i in range(len(cl))]
    return sum(max(0, g // 2 - 1) for g in gaps)


def random_levels(classes, k, rng):
    """A random admissible level set: in each gap (a, a+g) choose floor(g/2)-1 classes in
    [a+2, a+g-2], pairwise at distance >= 2; random order (bit significance)."""
    cl = sorted(set(classes))
    gaps = [(cl[0], k)] if len(cl) == 1 else \
        [(cl[i], (cl[(i + 1) % len(cl)] - cl[i]) % k) for i in range(len(cl))]
    lv = []
    for a, g in gaps:
        need = max(0, g // 2 - 1)
        if need == 0:
            continue
        free = g - 3  # run a+2 .. a+g-2 has g-3 classes; choose `need` with spacing >= 2
        slack = free - (2 * need - 1)  # 0 or 1
        shift_at = rng.randint(0, need) if slack else need  # insert the extra spacing once
        pos, x = [], 2
        for i in range(need):
            if i == shift_at and slack:
                x += 1
            pos.append(x)
            x += 2
        lv.extend((a + y) % k for y in pos)
    rng.shuffle(lv)
    return lv


def blowup(conf, k, sizes=None, rng=None):
    """Return (N, D, owner) for the blow-up; sizes[p] <= 2^r(p) keeps a sub-cube prefix.
    With rng, levels, bit significance and per-level orientation are randomized."""
    n, d = full_dirs(conf, k)
    pts, owner = [], []
    lv = {}
    flip = {}
    for p in range(n):
        cls = [d[p, q] % k for q in range(n) if q != p]
        lv[p] = random_levels(cls, k, rng) if rng else levels_of(cls, k)
        flip[p] = [rng.randint(0, 1) if rng else 0 for _ in lv[p]]
        r = len(lv[p])
        cnt = (1 << r) if sizes is None else sizes[p]
        assert 1 <= cnt <= (1 << r)
        for b in range(cnt):
            pts.append((p, b))
            owner.append(p)
    N = len(pts)
    D = {}
    for x in range(N):
        p, bx = pts[x]
        for y in range(N):
            if x == y:
                continue
            q, by = pts[y]
            if p != q:
                D[x, y] = d[p, q]
            else:
                hb = (bx ^ by).bit_length() - 1
                c = lv[p][hb]
                up = ((bx >> hb) & 1) ^ flip[p][hb]
                D[x, y] = c if not up else (c + k) % (2 * k)
    return N, D, owner


def phi_map(k, js):
    mod = 2 * k
    rot = next(t for t in range(k) if all((j + t) % k != k - 1 for j in js))
    bounds = sorted(((j + rot) % k) for j in js) + sorted(((j + rot) % k) + k for j in js)
    return [((x + rot) % mod) - sum(1 for b in bounds if b < (x + rot) % mod) for x in range(mod)]


def bad_triples(N, D, k, js):
    ph = phi_map(k, js)
    k2 = k - 2
    mod2 = 2 * k2
    out = []
    for i, j, h in combinations(range(N), 3):
        if not valid(ph[D[i, j]], ph[D[j, h]], ph[D[h, i]], mod2, k2):
            out.append((i, j, h))
    return out


def mis3(N, bad, lb=0, seconds=60.0, workers=2):
    """Max subset of range(N) containing no triple of `bad`. Returns (value, status, chosen)."""
    if not bad:
        return N, "TRIVIAL", list(range(N))
    m = cp_model.CpModel()
    x = [m.NewBoolVar(f"x{i}") for i in range(N)]
    for a, b, c in bad:
        m.AddBoolOr([x[a].Not(), x[b].Not(), x[c].Not()])
    m.Maximize(sum(x))
    if lb:
        m.Add(sum(x) >= lb)
    s = cp_model.CpSolver()
    s.parameters.max_time_in_seconds = seconds
    s.parameters.num_workers = workers
    st = s.Solve(m)
    if st == cp_model.INFEASIBLE:
        return None, "INFEASIBLE", []
    if st not in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        return None, s.StatusName(st), []
    ch = [i for i in range(N) if s.Value(x[i])]
    return len(ch), s.StatusName(st), ch


def compressible(T, D, k, js):
    ph = phi_map(k, js)
    k2 = k - 2
    for i, j, h in combinations(sorted(T), 3):
        if not valid(ph[D[i, j]], ph[D[j, h]], ph[D[h, i]], 2 * k2, k2):
            return False
    return True


def alpha_all(N, D, k, seconds=60.0, stop_at_half=False, verbose=False):
    """alpha_J for every junction pair; returns dict J -> (value, status, chosen)."""
    res = {}
    half = (N + 1) // 2
    for js in combinations(range(k), 2):
        bad = bad_triples(N, D, k, js)
        v, st, ch = mis3(N, bad, seconds=seconds)
        if ch:
            assert compressible(ch, D, k, js), (js, ch)
        res[js] = (v, st, ch, len(bad))
        if verbose:
            print("  J", js, "bad", len(bad), "alpha", v, st, flush=True)
        if stop_at_half and v is not None and v >= half and st in ("OPTIMAL", "TRIVIAL"):
            break
    return res


if __name__ == "__main__":
    print("library module; see half_scan.py", file=sys.stderr)
