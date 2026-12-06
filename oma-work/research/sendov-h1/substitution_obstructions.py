"""Two explicit D(33) configurations. Run with standard Python, without -O."""
from itertools import combinations, product

K = 33
# Order the three clusters by their opposite edge class (0, 11, 22).
# Choose oriented edges 0->1 at 22, 1->2 at 0, 0->2 at 11.
OUTER = {(0, 1): 22, (0, 2): 11, (1, 2): 0}
# Forward offsets read off the K=7 five-point obstruction in obstr_ex.pkl.
PENTAGON = ((-1, 2, 0, -1), (2, 1, 1), (0, -1), (-2,), ())


def first_bit_label(i, j, labels):
    bit = (i ^ j).bit_length() - 1
    return labels[bit]


def build(kind):
    size = 5 if kind == "pentagon" else 8
    points = list(product(range(3), range(11), range(size)))
    directions = [[None] * len(points) for _ in points]
    for i, j in combinations(range(len(points)), 2):
        g, u, a = points[i]
        h, v, b = points[j]
        base = 11 * g
        if g != h:
            d = OUTER[g, h]
        elif u != v:
            # Offsets 13,15,17,19 avoid the window [-7,7] and
            # both incident outer classes (+11 and -11).
            d = base + first_bit_label(u, v, (13, 15, 17, 19))
        else:
            center = base + u - 5
            if kind == "pentagon":
                d = center + PENTAGON[a][b - a - 1]
            else:
                d = center + first_bit_label(a, b, (-2, 0, 2))
        directions[i][j] = d % (2 * K)
        directions[j][i] = (d + K) % (2 * K)
    return directions


def angle(d, e, modulus):
    return min((d - e) % modulus, (e - d) % modulus)


def triangle_angles(directions, i, j, k, modulus):
    return tuple(angle(directions[p][q], directions[p][r], modulus)
                 for p, q, r in ((i, j, k), (j, k, i), (k, i, j)))


def verify(kind):
    directions = build(kind)
    n = len(directions)
    for i, j, k in combinations(range(n), 3):
        angles = triangle_angles(directions, i, j, k, 2 * K)
        assert sum(angles) == K and max(angles) <= K - 2, (i, j, k, angles)
    if kind == "cube":
        rays = [set(row) for row in directions]
        counts = [sum(any({(e - 2) % (2*K), (e + 2) % (2*K), (e + K) % (2*K)} <= ray
                          for e in (c, c + K)) for ray in rays) for c in range(K)]
        assert min(counts) >= 2
        print(f"D({K}), {n} points, minimum double straddlers = {min(counts)}")
    else:
        for block in range(K):
            c = (block - 5) % K
            # Map every tick to its image by actually deleting junctions.
            image = [0]
            for tick in range(2*K - 1):
                image.append(image[-1] + (tick % K not in ((c-1) % K, c)))
            pts = range(5*block, 5*block + 5)
            for triple in combinations(pts, 3):
                assert any(angle(image[directions[p][q]], image[directions[p][r]], 2*(K-2)) > K-4
                           for p, q, r in (triple, triple[1:]+triple[:1], triple[2:]+triple[:2]))
        print(f"D({K}), {n} points, complete bad five-set at all {K} adjacent contractions")


if __name__ == "__main__":
    verify("pentagon")
    verify("cube")
