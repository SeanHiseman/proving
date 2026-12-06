"""CEGAR for the pointwise odd-arc lemma on real skeletons, S' = empty, odd k (ROUND12 §6c).

Outer step: the exact pairwise packing over region types (as in cube_pack.py) for
the arc pattern of the class set A. Inner step: are the chosen types realizable
by actual directions? Each center's rays must land in its own regions with its
signs (sign 0 = direction in [0,K)), classes in A, and every triangle valid.
Regions a center does not reach are allowed, so an unrealizable set stays
unrealizable whatever other centers are added. A minimal unrealizable subset
is blocked in the outer step. The loop ends with the outer maximum <= target
(the lemma holds for A), or with a realizable packing above it (a
counterexample, printed).

python real_cegar.py K "A" k [max_rounds]      A as in real_pack.py
"""
import sys
import time
from itertools import product
from math import comb

from ortools.sat.python import cp_model

from cube_pack import weight
from real_pack import parse, regions


def tri_table(K):
    T = 2*K
    ok = []
    for a in range(T):
        for b in range(T):
            for c in range(T):
                t = ((b-a) % T, (c-b) % T, (a-c) % T)
                if all(2 <= x <= K for x in t) or all(K <= x <= T-2 for x in t):
                    ok.append((a, b, c))
    return ok


class Inner:
    def __init__(self, K, A, reg):
        self.K, self.A, self.reg = K, A, reg
        self.table = tri_table(K)

    def allowed(self, tp, tq):
        K, out = self.K, []
        sp, sq = dict(tp), dict(tq)
        for v in self.A:
            r = self.reg[v]
            if r in sp and r in sq and sp[r] != sq[r]:
                out.append(v + K*sp[r])          # d(p,q); its sign at p is sp[r]
        return out

    def realizable(self, types, seconds=60, exact=False):
        N, K = len(types), self.K
        m = cp_model.CpModel()
        D, hit = {}, {}
        for p in range(N):
            for q in range(p+1, N):
                dom = self.allowed(types[p], types[q])
                if not dom:
                    return False
                D[p, q] = m.NewIntVarFromDomain(cp_model.Domain.FromValues(dom), "")
                if exact:
                    bs = {d: m.NewBoolVar("") for d in dom}
                    m.AddExactlyOne(bs.values())
                    m.Add(D[p, q] == sum(d*b for d, b in bs.items()))
                    for d, b in bs.items():
                        r = self.reg[d % K]
                        hit.setdefault((p, r), []).append(b)
                        hit.setdefault((q, r), []).append(b)
        if exact:
            for p in range(N):
                for r, _ in types[p]:
                    if not hit.get((p, r)):
                        return False
                    m.AddBoolOr(hit[p, r])
        for p in range(N):
            for q in range(p+1, N):
                for r in range(q+1, N):
                    back = m.NewIntVar(0, 2*K-1, "")
                    # d(r,p) = d(p,r) + K mod 2K
                    m.AddModuloEquality(back, D[p, r] + K, 2*K)
                    m.AddAllowedAssignments([D[p, q], D[q, r], back], self.table)
        s = cp_model.CpSolver()
        s.parameters.max_time_in_seconds = seconds
        s.parameters.num_workers = 2
        st = s.Solve(m)
        if st == cp_model.UNKNOWN:
            raise RuntimeError("inner timeout")
        if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
            self.last = {k: s.Value(v) for k, v in D.items()}
            return True
        return False

    def core(self, types):
        core = list(types)
        i = 0
        while i < len(core):
            trial = core[:i] + core[i+1:]
            if not self.realizable(trial):
                core = trial
            else:
                i += 1
        return core


def symmetries(K, A, reg):
    """Maps d -> eps*d + s of Z/2K preserving A, acting on types (region, sign)."""
    Aset, T, maps = set(A), 2*K, []
    rev = {}
    for v in A:
        rev.setdefault(reg[v], []).append(v)
    for eps in (1, -1):
        for sh in range(T):
            if {(eps*v + sh) % K for v in A} != Aset:
                continue
            table, ok = {}, True
            for r, vs in rev.items():
                for sign in (0, 1):
                    imgs = {((eps*(v + K*sign) + sh) % T) for v in vs}
                    pairs = {(reg[d % K], int(d >= K)) for d in imgs}
                    if len(pairs) != 1:
                        ok = False
                    table[r, sign] = pairs.pop()
            if ok:
                maps.append(table)
    return maps


def main(K, A, k, max_rounds):
    n, reg = regions(K, A)
    e = (n-1)//2
    target = 2*comb(e, k) + (comb(e-1, k-1) if k else 0)
    types = []
    for mask in range(1, 1 << n):
        cuts = [i for i in range(n) if mask >> i & 1]
        for signs in product((0, 1), repeat=len(cuts)):
            w = weight(n, cuts, signs, k)
            if w:
                types.append((tuple(zip(cuts, signs)), w))
    model = cp_model.CpModel()
    x = [model.NewBoolVar("") for _ in types]
    members = [[] for _ in range(1 << n)]
    for i, (t, _) in enumerate(types):
        fixed = sum(1 << c for c, _ in t)
        val = sum(1 << c for c, s in t if s)
        free = [c for c in range(n) if not fixed >> c & 1]
        for bits in product((0, 1), repeat=len(free)):
            members[val | sum(1 << c for c, b in zip(free, bits) if b)].append(i)
    for lst in members:
        if len(lst) > 1:
            model.AddAtMostOne(x[i] for i in lst)
    model.Add(sum(w*x[i] for i, (_, w) in enumerate(types)) >= target + 1)
    inner = Inner(K, A, reg)
    index = {t: i for i, (t, _) in enumerate(types)}
    maps = symmetries(K, A, reg)
    act = lambda g, t: tuple(sorted(g[c] for c in t))
    for g in maps:
        for t, w in types[:50]:
            assert types[index[act(g, t)]][1] == w
    print(f"{len(maps)} symmetries", flush=True)
    sizes, unresolved = [], 0
    start = time.time()
    print(f"K={K} A={A} n={n} e={e} k={k} target {target}, {len(types)} types", flush=True)
    for rnd in range(max_rounds):
        s = cp_model.CpSolver()
        s.parameters.max_time_in_seconds = 1800
        s.parameters.num_workers = 2
        st = s.Solve(model)
        if st == cp_model.INFEASIBLE:
            print(f"{'PROVED' if not unresolved else f'PROVED MODULO {unresolved} UNRESOLVED'}:"
                  f" no realizable packing above {target} for A (after {rnd} rounds, {time.time()-start:.0f} s);"
                  f" core sizes {sorted(sizes)}", flush=True)
            return
        if st not in (cp_model.OPTIMAL, cp_model.FEASIBLE):
            print("outer timeout", flush=True)
            return
        chosen = [types[i][0] for i in range(len(types)) if s.Value(x[i])]
        if inner.realizable(chosen):
            if inner.realizable(chosen, exact=True):
                print("COUNTEREXAMPLE: realizable packing with weight",
                      sum(types[index[t]][1] for t in chosen), flush=True)
                for t in chosen:
                    print("   ", t, types[index[t]][1])
                print(inner.last)
                return
            print("UNRESOLVED: relaxed-realizable, not exactly without fillers:", chosen, flush=True)
            unresolved += 1
            model.Add(sum(x[index[t]] for t in chosen) <= len(chosen) - 1)
            continue
        c = inner.core(chosen)
        sizes.append(len(c))
        for im in {tuple(sorted(act(g, t) for t in c)) for g in maps}:
            if all(t in index for t in im):
                model.Add(sum(x[index[t]] for t in im) <= len(im) - 1)
        if rnd % 10 == 0:
            print(f"round {rnd}: core size {len(c)} {time.time()-start:.0f} s", flush=True)
    print(f"stopped after {max_rounds} rounds; core sizes {sorted(sizes)}")


if __name__ == "__main__":
    K = int(sys.argv[1])
    main(K, parse(K, sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]) if len(sys.argv) > 4 else 2000)
