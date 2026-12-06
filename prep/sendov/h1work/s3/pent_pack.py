"""cube_pack at e=4 with the K=9 pentagon core forbidden (ROUND12 §6c).

The core graded_9_3.txt (one 5-point core) is read in region language at K=9:
regions = classes, sign 0 for directions < K. Its images are taken under the
model's symmetries: rotation (the class leaving K-1 flips sign), reflection
(every class except 0 flips sign) and the global sign flip. Weights are
checked to be invariant. Then the packing is re-solved with "at most 4 of each
image" and the optimum is printed. With "iterate", each new optimum above the
target is printed and blocked, to list the other obstructions.

python pent_pack.py k [iterate]
"""
import sys
from itertools import product
from math import comb

from ortools.sat.python import cp_model

from cube_pack import weight

n, K = 9, 9


def decode(w):
    typ = {}
    for d in range(2*K):
        if w >> d & 1:
            typ.setdefault(d % K, set()).add(0 if d < K else 1)
    return tuple(sorted((c, s.pop()) for c, s in typ.items()))


def rot(t):
    return tuple(sorted(((c+1) % n, s ^ (c == n-1)) for c, s in t))


def refl(t):
    return tuple(sorted(((-c) % n, s ^ (c != 0)) for c, s in t))


def flip(t):
    return tuple((c, s ^ 1) for c, s in t)


def images(core):
    seen, todo = set(), [tuple(sorted(core))]
    while todo:
        c = todo.pop()
        if c in seen:
            continue
        seen.add(c)
        for g in (rot, refl, flip):
            todo.append(tuple(sorted(g(t) for t in c)))
    return seen


def w(t, k):
    return weight(n, [c for c, _ in t], [s for _, s in t], k)


def main(k, iterate):
    core = [decode(int(x)) for x in open("graded_9_3.txt").read().split()]
    ims = images(core)
    for im in ims:
        assert [w(t, 3) for t in im] == [1]*5, im
    print(f"pentagon images: {len(ims)}")
    types = []
    for mask in range(1, 1 << n):
        cuts = [i for i in range(n) if mask >> i & 1]
        for signs in product((0, 1), repeat=len(cuts)):
            t = tuple(zip(cuts, signs))
            if w(t, k):
                types.append(t)
                assert w(rot(t), k) == w(t, k) and w(refl(t), k) == w(t, k) and w(flip(t), k) == w(t, k)
    index = {t: i for i, t in enumerate(types)}
    target = 2*comb(4, k) + comb(3, k-1)
    model = cp_model.CpModel()
    x = [model.NewBoolVar("") for _ in types]
    members = [[] for _ in range(1 << n)]
    for i, t in enumerate(types):
        fixed = sum(1 << c for c, _ in t)
        val = sum(1 << c for c, s in t if s)
        free = [c for c in range(n) if not fixed >> c & 1]
        for bits in product((0, 1), repeat=len(free)):
            members[val | sum(1 << c for c, b in zip(free, bits) if b)].append(i)
    for lst in members:
        if len(lst) > 1:
            model.AddAtMostOne(x[i] for i in lst)
    for im in ims:
        if all(t in index for t in im):
            model.Add(sum(x[index[t]] for t in im) <= 4)
    model.Maximize(sum(w(t, k)*x[i] for i, t in enumerate(types)))
    rounds = 0
    while True:
        solver = cp_model.CpSolver()
        solver.parameters.max_time_in_seconds = 600
        solver.parameters.num_workers = 2
        st = solver.Solve(model)
        val = solver.ObjectiveValue()
        print(f"k={k}: {solver.StatusName(st)} max {val:.0f} bound {solver.BestObjectiveBound():.0f} target {target}", flush=True)
        if val <= target or not iterate or rounds >= 20:
            break
        chosen = [i for i in range(len(types)) if solver.Value(x[i])]
        for i in chosen:
            print("   ", types[i], w(types[i], k))
        for im in images([types[i] for i in chosen]):
            if all(t in index for t in im):
                model.Add(sum(x[index[t]] for t in im) <= len(im) - 1)
        rounds += 1


if __name__ == "__main__":
    main(int(sys.argv[1]), len(sys.argv) > 2)
