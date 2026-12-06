"""Test the one-narrow-center bound after dropping all remaining triangle constraints."""
import sys
from itertools import combinations

from pysat.formula import IDPool
from pysat.solvers import Solver
from cliques import color_bound, rot
from maxsets import maximal_sets
from mycard import CardEnc


def separation_graph(k):
    # The ray back to the narrow center is K on the left and K+1 on the right.
    words = maximal_sets(k)
    vertices = [(side, w) for side in (0, 1) for w in words if w >> (k+side) & 1]
    n = len(vertices)
    neighbors = [0]*n
    for i, j in combinations(range(n), 2):
        s, u = vertices[i]
        t, v = vertices[j]
        lo, hi = 2+s, k-2+t
        allowed = (1 << (hi+1)) - (1 << lo)
        forward = u & rot(v, k, 2*k) & allowed
        reverse = v & rot(u, k, 2*k) & allowed
        if forward or (s == t and reverse):
            neighbors[i] |= 1 << j
            neighbors[j] |= 1 << i
    return vertices, neighbors


def check(k):
    vertices, neighbors = separation_graph(k)
    n = len(vertices)
    with Solver(name="cadical195") as solver:
        for i, j in combinations(range(n), 2):
            if not neighbors[i] >> j & 1:
                solver.add_clause([-i-1, -j-1])
        order, colors = color_bound((1 << n)-1, neighbors)
        groups = [[] for _ in range(max(colors))]
        for v, c in zip(order, colors):
            groups[c-1].append(v+1)
        pool = IDPool(start_from=n+1)
        flags = [pool.id(("group", i)) for i in range(len(groups))]
        for flag, group in zip(flags, groups):
            solver.add_clause([-flag, *group])
        target = 3 * 2**((k-5)//2) + 1
        if target <= len(flags):
            for clause in CardEnc.atleast(flags, target, vpool=pool).clauses:
                solver.add_clause(clause)
            sat = solver.solve()
        else:
            sat = False
        print(k, target, "SAT" if sat else "UNSAT", flush=True)
        if sat:
            model = set(solver.get_model())
            print([vertices[i] for i in range(n) if i+1 in model])


if __name__ == "__main__":
    for arg in sys.argv[1:]:
        check(int(arg))
