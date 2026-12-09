"""ROUND10: checks of the bucket-split lemma (proved by hand in ROUND10.md).

For J = {c-1, c} split S by the sign on the bucket {c-1, c}: T+ = points with a ray in direction
c-1 or c (lifted consistently: directions c-1, c mod 2K) or no ray in the bucket; T- = rest.  Claims:
 (R) every J-bad triple inside T+ or inside T- is a 3-flip: its apex has its two rays in
     line classes c-2 and c+1, at angle exactly K-3.
 (U) if S has no edge in line class u, then with c = u+2 both parts compress (so S has a
     same-J partition and the Half Lemma holds).
Checked on all stored configurations and on random sub-configurations.
"""
import pickle
import random
from itertools import combinations

from half_blowup import full_dirs, phi_map, valid


def split(n, D, k, c):
    mod = 2 * k
    plus, minus = [], []
    for p in range(n):
        s = {(+1 if (D[p, q] - (c - 1)) % mod in (0, 1) else -1)
             for q in range(n) if q != p and (D[p, q] - (c - 1)) % k in (0, 1)}
        assert len(s) <= 1  # opposite signs in one bucket are impossible
        (minus if s == {-1} else plus).append(p)
    return plus, minus


def bad_inside(T, D, k, js):
    ph = phi_map(k, js)
    return [t for t in combinations(T, 3)
            if not valid(ph[D[t[0], t[1]]], ph[D[t[1], t[2]]], ph[D[t[2], t[0]]], 2 * (k - 2), k - 2)]


def is_flip(t, D, k, c):
    mod = 2 * k
    for p in t:
        q, r = [x for x in t if x != p]
        a, b = D[p, q], D[p, r]
        ang = min((a - b) % mod, (b - a) % mod)
        if ang == k - 3 and {a % k, b % k} == {(c - 2) % k, (c + 1) % k}:
            return True
    return False


if __name__ == "__main__":
    srcs = [("samp_7_8.pkl", 7), ("samp_7_10.pkl", 7), ("hard_7_7.pkl", 7), ("hard_7_8.pkl", 7),
            ("hard_7_9.pkl", 7), ("samp_9_16.pkl", 9), ("ds0_cex_9_10.pkl", 9), ("confs_9_20.pkl", 9),
            ("confs_11_40.pkl", 11)]
    rng = random.Random(3)
    nconf = nbad = nflip = nU = 0
    for f, k in srcs:
        for conf in pickle.load(open(f, "rb")):
            n0, D0 = full_dirs(conf, k)
            for rep in range(4):
                keep = list(range(n0)) if rep == 0 else sorted(rng.sample(range(n0), rng.randint(5, n0)))
                idx = {p: i for i, p in enumerate(keep)}
                n = len(keep)
                D = {(idx[a], idx[b]): v for (a, b), v in D0.items() if a in idx and b in idx}
                nconf += 1
                for c in range(k):
                    js = tuple(sorted(((c - 1) % k, c % k)))
                    for part in split(n, D, k, c):
                        for t in bad_inside(part, D, k, js):
                            nbad += 1
                            assert is_flip(t, D, k, c), (f, keep, c, t)
                            nflip += 1
                used = {v % k for v in D.values()}
                for u in set(range(k)) - used:
                    c = (u + 2) % k
                    js = tuple(sorted(((c - 1) % k, c % k)))
                    for part in split(n, D, k, c):
                        assert not bad_inside(part, D, k, js)
                    nU += 1
    print(f"configurations {nconf}: bad triples inside bucket-split parts {nbad}, all 3-flips: {nflip == nbad}; "
          f"unused-class cases {nU}, all split into two compressible parts")
