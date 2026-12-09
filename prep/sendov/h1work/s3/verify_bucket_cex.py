"""Exhaustive, standard-library check of a saved Bucket Half Lemma counterexample."""
from itertools import combinations
import json
from pathlib import Path
import sys


def distance(a, b, k):
    return min((a - b) % (2 * k), (b - a) % (2 * k))


def angles(triple, rays, k):
    a, b, c = triple
    return [distance(rays[p, q], rays[p, r], k)
            for p, q, r in ((a, b, c), (b, c, a), (c, a, b))]


def valid(triple, rays, k):
    values = angles(triple, rays, k)
    return sum(values) == k and max(values) <= k - 2


def largest(side, forbidden):
    for size in range(len(side), -1, -1):
        for u in combinations(sorted(side), size):
            if all(t not in forbidden for t in combinations(u, 3)):
                return u


def verify(path):
    data = json.loads(Path(path).read_text())
    k, n = data['K'], data['N']
    points = set(range(n))
    rays = {}
    for p, q, d in data['edges']:
        assert 0 <= p < q < n and 0 <= d < 2 * k and (p, q) not in rays
        rays[p, q], rays[q, p] = d, (d + k) % (2 * k)
    assert len(rays) == n * (n - 1)
    triples = list(combinations(range(n), 3))
    assert all(valid(t, rays, k) for t in triples)
    print(f'D({k}), {n} points, {len(triples)} valid triangles')
    need = (n + 1) // 2
    working = []
    for js in combinations(range(k), 2):
        # Count surviving unit steps from direction 0 to d on the direction circle.
        phi = [sum(j % k not in js for j in range(d)) % (2 * (k - 2))
               for d in range(2 * k)]
        contracted = {edge: phi[d] for edge, d in rays.items()}
        bad = {t for t in triples if not valid(t, contracted, k - 2)}
        mixed = largest(points, bad)
        if len(mixed) >= need:
            working.append(js)
        c = next((i for i in js if (i - 1) % k in js), None)
        if c is None:
            continue
        negative = {k + c - 1, k + c}
        minus = {p for p, q in rays if rays[p, q] in negative}
        sides = [points - minus, minus]
        for side in sides:
            flips = set()
            for t in combinations(sorted(side), 3):
                for p in t:
                    a, b = (rays[p, q] for q in t if q != p)
                    if (distance(a, b, k) == k - 3 and
                            {a % k, b % k} == {(c - 2) % k, (c + 1) % k}):
                        flips.add(t)
            assert flips == {t for t in bad if side.issuperset(t)}
            best = largest(side, flips)
            assert len(best) < need
            print(f'c={c} side={sorted(side)} alpha={len(best)} best={best} flips={sorted(flips)}')
        print(f'  J={js} unrestricted={mixed} contracted angles='
              f'{[angles(t, contracted, k - 2) for t in combinations(mixed, 3)]}')
    print(f'junction pairs admitting a half: {working}')


if __name__ == '__main__':
    verify(sys.argv[1])
