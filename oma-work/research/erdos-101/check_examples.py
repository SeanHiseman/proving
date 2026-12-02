"""Exact finite checks for Erdos101MixedTrisecants.tex. Run with python check_examples.py."""

from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, permutations
from math import gcd
from random import Random


def line(p, q):
    x, y = p
    u, v = q
    return y - v, u - x, x * v - u * y


def on_line(coeffs, p):
    a, b, c = coeffs
    return a * p[0] + b * p[1] + c == 0


def intersection(first, second):
    a, b, c = first
    u, v, w = second
    det = a * v - b * u
    if det:
        return F(b * w - c * v, det), F(c * u - a * w, det)
    return None  # Point at infinity or identical lines


def primitive(coords):
    divisor = gcd(*coords)
    if next(entry for entry in coords if entry) < 0:
        divisor = -divisor
    return tuple(entry // divisor for entry in coords)


def check_conic():
    centers = [(x, y) for x in range(4) for y in range(-4, 0)]
    products = defaultdict(list)
    for p, q in permutations(centers, 2):
        u, v = p
        w, z = q
        # Compose the two pencil involutions on the parabola (s, s^2).
        a, b, c, d = w*u-z, z*u-w*v, u-w, w*u-v
        lx, ly, lc = line(p, q)
        assert primitive((c, d-a, -b)) == primitive((ly, lx, lc))
        products[primitive((a, b, c, d))].append(primitive((lx, ly, lc)))
    assert all(len(set(lines)) == 1 for lines in products.values())
    assert max(map(len, products.values())) == 2
    assert len(products) == 236
    for a in [(-2, 4), (3, 9)]:
        b = (2, 8)
        assert a[1] == a[0]**2 and b[1] == b[0]**3
        assert all(on_line(line(a, b), p) for p in [(0, 6), (1, 7)])
    print("Conic pencils: 240 ordered center pairs, 236 products, two mixed-curve witnesses")


def elliptic_add(p, q):
    if p is None:
        return q
    if q is None:
        return p
    x, y = p
    u, v = q
    if x == u and y == -v:
        return None
    slope = 3*x*x/(2*y) if p == q else (v-y)/(u-x)
    new_x = slope*slope-x-u
    return new_x, slope*(x-new_x)-y


def check_cubics():
    points = {0: None}
    for k in range(1, 9):
        points[k] = elliptic_add(points[k-1], (F(3), F(5)))
        x, y = points[k]
        assert y*y == x**3-2
        points[-k] = (x, -y)
    smooth = []
    for i, j, k in combinations([i for i in points if i], 3):
        secant = line(points[i], points[j])
        assert on_line(secant, points[k]) == (i+j+k == 0)
        if i+j+k == 0:
            smooth.append(secant)
            for a, b, c in permutations((i, j, k)):
                x, y = elliptic_add(points[a], points[b])
                assert (x, -y) == points[c]
    exterior_count = 0
    for first, second in combinations(smooth, 2):
        p = intersection(first, second)
        if p is not None and p[1]**2 != p[0]**3-2:
            assert on_line(first, p) and on_line(second, p)
            exterior_count += 1
    assert (len(smooth), exterior_count) == (24, 144)

    cusp = []
    for a, b, c in combinations(range(-12, 13), 3):
        if a+b+c == 0:
            secant = line((a, a**3), (b, b**3))
            assert on_line(secant, (c, c**3))
            cusp.append((secant, (a, b, c)))
    exterior_count = 0
    for (first, triple), (second, other) in combinations(cusp, 2):
        p = intersection(first, second)
        if p is None or p[1] == p[0]**3:
            continue
        for roots in (triple, other):
            for a, b in permutations(roots, 2):
                assert a*b*(a+b) - p[0]*(a*a+a*b+b*b) + p[1] == 0
        exterior_count += 1
    assert (len(cusp), exterior_count) == (72, 1666)

    for sign in (-1, 1):
        def node(t):
            return t*t+sign, t*(t*t+sign)

        for a, b in permutations(range(-13, 14), 2):
            if not (a*a+sign)*(b*b+sign)*(a+b):
                continue
            c = F(sign-a*b, a+b)
            if c in (a, b) or c*c+sign == 0:
                continue
            assert on_line(line(node(a), node(b)), node(c))
            assert (sign-b*c)/(b+c) == a and (sign-c*a)/(c+a) == b
    print("Cubic pencils: 24 smooth and 72 cuspidal trisecants, both real nodal forms")


def check_interpolation():
    for degree in range(1, 8):
        grid = [(a, b) for b in range(degree+1) for a in range(degree-b+1)]
        rows = [[F(x**a * y**b) for a, b in grid] for x, y in grid]
        for col in range(len(rows)):
            pivot = next(i for i in range(col, len(rows)) if rows[i][col])
            rows[col], rows[pivot] = rows[pivot], rows[col]
            for j in range(col+1, len(rows)):
                factor = rows[j][col] / rows[col][col]
                if factor:
                    for k in range(col, len(rows)):
                        rows[j][k] -= factor * rows[col][k]
    print("Triangular-grid interpolation matrices have full rank for degrees 1 to 7")


def check_shared_centers():
    rng = Random(101)
    original = [(x, y) for x in range(4) for y in range(4)]
    points = original.copy()
    old_counts = Counter(primitive(line(a, b)) for a, b in combinations(points, 2))
    old_four = {l for l, hits in old_counts.items() if hits == 6}
    lines = set(old_counts)

    def insert(p):
        lines.update(primitive(line(p, q)) for q in points)
        points.append(p)

    centers = []
    while len(centers) < 3:
        p = (rng.randrange(-200, 201), rng.randrange(-200, 201))
        if p not in points and all(not on_line(l, p) for l in lines):
            centers.append(p)
            insert(p)
    joins = set()
    for a in original:
        for z in centers:
            join = primitive(line(a, z))
            joins.add(join)
            added = 0
            while added < 2:
                t = rng.randrange(2, 10**6)
                p = tuple(x+t*(y-x) for x, y in zip(a, z))
                if p not in points and all(not on_line(l, p) for l in lines if l != join):
                    insert(p)
                    added += 1
    counts = Counter(primitive(line(a, b)) for a, b in combinations(points, 2))
    assert max(counts.values()) == 6  # Four points determine six unordered pairs.
    assert {l for l, hits in counts.items() if hits == 6} == old_four | joins
    assert (len(points), len(old_four), len(joins)) == (115, 10, 48)
    print("Shared centers: 115 points, exactly 10 original and 48 added four-point lines")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O to enable the exact checks.")
    check_conic()
    check_cubics()
    check_interpolation()
    check_shared_centers()
    assert F(1, 3)/(2+F(22, 3)) == F(1, 28)
    assert 2*F(7, 5)+2*F(1, 40) == F(57, 20)
    assert min(F(1, 28)/2, (3-F(57, 20))/2) == F(1, 56)
    assert F(1, 56)-2*F(1, 224) == F(1, 112)
    print("The density exponents 1/28, 1/56, and the deletion arithmetic agree")
