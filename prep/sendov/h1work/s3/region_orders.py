"""Allowable order sequences for unsigned region domains of exceptional templates."""
from itertools import combinations
import sys

from pysat.formula import IDPool
from pysat.solvers import Solver

from region_families import threshold


def orbit(words, q, twist):
    """Permute region masks by cyclic relabeling/reflection and global sign."""
    images = set()
    for step in (-1, 1):
        for offset in range(q):
            moved = []
            for w in words:
                masks = [0, 0]
                for r in range(q):
                    wrap, h = divmod(offset + step*r, q)
                    for s in (0, 1):
                        if w[s] >> r & 1:
                            masks[s ^ ((wrap & 1)*twist)] |= 1 << h
                moved.append(tuple(masks))
            images.add(tuple(sorted(moved)))
            images.add(tuple(sorted(w[::-1] for w in moved)))
    return images


def orders_for(words, q=9):
    n = len(words)
    ids = IDPool()
    clauses = []
    def order(i, j, t):
        return ids.id((i, j, t))

    for i, j in combinations(range(n), 2):
        pos, neg = words[i]
        other_pos, other_neg = words[j]
        conflicts = (pos & other_neg) | (neg & other_pos)
        choices = []
        for h in range(q):
            if conflicts >> h & 1:
                choice = ids.id(('region', i, j, h))
                choices.append(choice)
                for t in range(1, q):
                    a = order(i, j, 0)
                    b = order(i, j, t) if t <= h else -order(i, j, t)
                    clauses.extend(([-choice, -a, b], [-choice, a, -b]))
        clauses.append(choices)
    for t in range(q):
        for i, j, k in combinations(range(n), 3):
            a, b, c = order(i, j, t), order(j, k, t), order(i, k, t)
            clauses.extend(([-a, -b, c], [a, b, -c]))
    clauses.append([order(0, 1, 0)])
    with Solver(name='cadical195', bootstrap_with=clauses) as solver:
        if not solver.solve():
            return None
        model = set(solver.get_model())
    result = []
    for t in range(q):
        rank = [0] * n
        for i, j in combinations(range(n), 2):
            rank[j if order(i, j, t) in model else i] += 1
        assert sorted(rank) == list(range(n))
        result.append(sorted(range(n), key=rank.__getitem__))
    return result + [result[0][::-1]]


if __name__ == '__main__':
    q, grade, size = map(int, sys.argv[1:])
    families = threshold(q, grade, size)
    remaining = {tuple(sorted(w)) for w in families}
    print('families', len(remaining), flush=True)
    while remaining:
        words = min(remaining)
        images = orbit(words, q, grade%2)
        print('orbit size', len(images), flush=True)
        assert images <= remaining
        remaining -= images
        if orders_for(words, q):
            print('ORDERABLE', words, flush=True)
        else:
            core = list(words)
            for w in words:
                smaller = [v for v in core if v != w]
                if orders_for(smaller, q) is None:
                    core = smaller
            print('impossible core', len(core), core, flush=True)
