"""ROUND10: a 9-point gadget with no mixed (J1, J2) partition when J1, J2 are far apart.

W1 = a straddle triangle at class s1 (bad under J1 = {s1-1, s1}); W2 = a straddle triangle at
s2 (bad under J2 = {s2-1, s2}).  X = W1[W2] (W2 substituted into each vertex of W1).
Claim: no partition X = T1 u T2 with T1 compressible under J1 and T2 under J2.
Checked here by brute force over all 2^9 partitions, plus full triangle validity of X.
Also reports the single-subset Half Lemma value of X (it holds, via far junction pairs).

python half_gadget.py [K s1 s2]
"""
import sys
from itertools import combinations, product

from half_blowup import valid, check_all, compressible


def straddle_triangle(k, s):
    """Apex 0 with rays at s-1 (to 1) and s+1+K (to 2); find d(1,2) making the triangle valid."""
    mod = 2 * k
    for e in range(mod):
        d = {(0, 1): (s - 1) % mod, (0, 2): (s + 1 + k) % mod, (1, 2): e}
        D = {}
        for (i, j), v in d.items():
            D[i, j], D[j, i] = v, (v + k) % mod
        if check_all(3, D, k) is None:
            return D
    raise ValueError


def substitute(Douter, Dinner, k, n_out=3, n_in=3):
    pts = list(product(range(n_out), range(n_in)))
    D = {}
    for x, (a, i) in enumerate(pts):
        for y, (b, j) in enumerate(pts):
            if x != y:
                D[x, y] = Douter[a, b] if a != b else Dinner[i, j]
    return len(pts), D


if __name__ == "__main__":
    k, s1, s2 = (int(a) for a in sys.argv[1:4]) if len(sys.argv) > 3 else (21, 3, 12)
    W1, W2 = straddle_triangle(k, s1), straddle_triangle(k, s2)
    J1, J2 = tuple(sorted(((s1 - 1) % k, s1 % k))), tuple(sorted(((s2 - 1) % k, s2 % k)))
    assert not compressible([0, 1, 2], W1, k, J1) and not compressible([0, 1, 2], W2, k, J2)
    N, D = substitute(W1, W2, k)
    assert check_all(N, D, k) is None, "substitution invalid"
    parts = 0
    for mask in range(1 << N):
        T1 = [i for i in range(N) if mask >> i & 1]
        T2 = [i for i in range(N) if not mask >> i & 1]
        if compressible(T1, D, k, J1) and compressible(T2, D, k, J2):
            parts += 1
    print(f"K={k}: 9-point X=W1[W2], J1={J1}, J2={J2}: mixed partitions found = {parts}")
    for J in (J1, J2):
        parts_same = sum(1 for mask in range(1 << N)
                         if compressible([i for i in range(N) if mask >> i & 1], D, k, J)
                         and compressible([i for i in range(N) if not mask >> i & 1], D, k, J))
        print(f"  same-J partitions at {J}: {parts_same}")
    whole = [J for J in combinations(range(k), 2) if compressible(list(range(N)), D, k, J)]
    print(f"  single-subset Half Lemma: all {N} points compress under {len(whole)} of {k*(k-1)//2} junction pairs")
