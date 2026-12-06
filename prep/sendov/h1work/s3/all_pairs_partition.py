"""Check the finite pieces and routing in the D(501) partition counterexample."""
from itertools import combinations
from math import comb

K = 501
NEAR = ((-1, 2, 0, -1), (2, 1, 1), (0, -1), (-2,), ())
TWO = ((1, 3, 4, 4, 3), (3, 4, 4, 3), (5, 5, 5), (0, 0), (2,), ())


def small_block(rows, deleted):
    n = len(rows)
    good = []
    for i, j, k in combinations(range(n), 3):
        a, b, h = rows[i][j-i-1], rows[j][k-j-1], rows[i][k-i-1]
        assert min(a, b) <= h <= max(a, b) and abs(a-b) >= 2
        image = lambda x: x - sum(t < x for t in deleted)
        if abs(image(a)-image(b)) >= 2:
            good.append((i, j, k))
    bad = [tr for tr in combinations(range(n), 3) if tr not in good]
    for mask in range(1 << n):
        assert any(len({(mask >> v) & 1 for v in tr}) == 1 for tr in bad)
    return len(bad)


def distance(a, b):
    return min((a-b) % K, (b-a) % K)


def check():
    assert small_block(NEAR, (-1, 0)) == 10
    assert small_block(TWO, (1, 3)) == 13
    pairs = sorted(combinations(range(5), 2), key=lambda e: sum(2**i for i in e))
    outer = {e: 50*r for r, e in enumerate(pairs)}
    for i, j, k in combinations(range(5), 3):
        assert outer[i, j] < outer[i, k] < outer[j, k]
    allowed = []
    for p in range(5):
        incident = [d for e, d in outer.items() if p in e]
        branch = [min(incident) + 2*i for i in range(1, 18)]
        forbidden = incident + branch
        assert all(distance(a, b) >= 2 for a, b in combinations(forbidden, 2))
        allowed.append({c for c in range(K) if all(distance(c, d) >= 5 for d in forbidden)})
    hosts = [0]*5
    total = 0
    retained = 0
    window = set(range(41, 46))
    assert all(window.isdisjoint({e + t for t in range(35)}) for e in outer.values())
    for a, b in combinations(range(K), 2):
        p = next(p for p in range(5) if {a,b} <= allowed[p])
        hosts[p] += 1
        d = distance(a,b)
        start = a if (b-a) % K == d else b
        if d >= 3:
            # Orient the shorter arc as [0,d]. The two specified pairs
            # of cube levels both become adjacent under contraction.
            levels = (-1, 1, d, d+2)
            assert all(distance(x,y) >= 2 for x,y in combinations(levels,2))
            assert all(y-x-sum(x <= t < y for t in (0,d)) == 1
                       for x,y in ((-1,1),(d,d+2)))
            offsets = levels
            size = 16
        else:
            offsets = range(-1, 4 if d == 1 else 5)
            size = 5 if d == 1 else 6
        total += size
        if window.isdisjoint((start+x) % K for x in offsets):
            retained += size
    assert sum(hosts) == comb(K, 2) and max(hosts) <= 2**17
    assert 2*retained > total
    print(f"D({K}), {total} points; all {sum(hosts)} junction pairs obstructed")
    print("blocks per top vertex:", hosts)
    print("points retained at J={42,43} by omitting window 41..45:", retained)


if __name__ == "__main__":
    check()
