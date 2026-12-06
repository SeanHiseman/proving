"""Fixed-grade asymptotics of the graded conjecture (K -> infinity, c fixed).

A center whose line classes cut the projective circle (length 1) into gaps mu_j,
agreeing (E) or reversing (O), has grade-c count ~ m^c/c! * Phi_c, where
Phi_c = c! [y^c] prod_E cosh(mu_j y) prod_O sinh(mu_j y).
The budget b_c ~ 2 m^c/c!. So the graded conjecture needs sum_p Phi_c(p) <= 2
for every finite planar point set in general position.

python asym_graded.py s c restarts seed   hill-climb sum_p Phi_c over s points
"""
import math
import random
import sys


def gaps(points, p):
    x0, y0 = points[p]
    rays = sorted(((math.atan2(y-y0, x-x0) % (2*math.pi)) for q, (x, y) in enumerate(points)
                   if q != p), key=lambda t: t % math.pi)
    out = []
    for a, b in zip(rays, rays[1:] + rays[:1]):
        g = ((b % math.pi) - (a % math.pi)) % math.pi
        if len(rays) == 1:
            g = math.pi
        turn = (b - a) % (2*math.pi)
        out.append((g/math.pi, abs(turn - g) > 1e-9 and abs(turn - g - 2*math.pi) > 1e-9))
    return out


def phi(gs, c):
    """c! [y^c] of the product, by truncated series."""
    series = [1.0] + [0.0]*c
    for mu, odd in gs:
        f = [0.0]*(c+1)
        for k in range(1 if odd else 0, c+1, 2):
            f[k] = mu**k / math.factorial(k)
        series = [sum(series[i]*f[k-i] for i in range(k+1)) for k in range(c+1)]
    return series[c] * math.factorial(c)


def total(points, c):
    return sum(phi(gaps(points, p), c) for p in range(len(points)))


def climb(s, c, restarts, seed):
    rng = random.Random(seed)
    best = (0, None)
    for _ in range(restarts):
        pts = [(rng.random(), rng.random()) for _ in range(s)]
        val, step = total(pts, c), 0.3
        while step > 1e-6:
            improved = False
            for _ in range(40):
                i = rng.randrange(s)
                cand = list(pts)
                cand[i] = (pts[i][0] + rng.gauss(0, step), pts[i][1] + rng.gauss(0, step))
                v = total(cand, c)
                if v > val:
                    pts, val, improved = cand, v, True
            if not improved:
                step /= 2
        if val > best[0]:
            best = (val, pts)
    return best


if __name__ == "__main__":
    s, c, restarts, seed = map(int, sys.argv[1:5])
    val, pts = climb(s, c, restarts, seed)
    print("s", s, "c", c, "best sum Phi_c = %.6f (budget 2)" % val)
    print("points", [(round(x, 5), round(y, 5)) for x, y in pts])
    for p in range(s):
        print(" ", p, "%.5f" % phi(gaps(pts, p), c),
              [(round(m, 4), "O" if o else "E") for m, o in gaps(pts, p)])
