"""Signed (physical-direction) tests on the 81-word K=13 family of ROUND16.

ROUND16's face tests ignore which way a pair swaps. In an actual configuration
the template signs are physical, so a subfamily must be realizable in D(13) with
each edge on a class where its endpoints have opposite fixed signs (trisat.check).
"""
from ast import literal_eval
from itertools import combinations
from pathlib import Path
import sys
import time

from trisat import check

K = 13


def rays(word):
    p, n = word
    return p | (n << K)


def sparse(mask):
    ds = [d for d in range(2*K) if mask >> d & 1]
    return all((b-a) % (2*K) not in (K-1, K, K+1) for a, b in combinations(ds, 2))


def core(sets):
    """Deletion-minimal unrealizable subfamily (indices into sets)."""
    keep = list(range(len(sets)))
    i = 0
    while i < len(keep):
        trial = keep[:i] + keep[i+1:]
        if check(K, [sets[j] for j in trial]) is None:
            keep = trial
        else:
            i += 1
    return keep


if __name__ == "__main__":
    words = literal_eval(Path(sys.argv[1]).read_text())
    sets = [rays(w) for w in words]
    assert all(sparse(s) for s in sets)
    t = time.time()
    print(len(sets), "words; full family realizable:", check(K, sets) is not None,
          f"{time.time()-t:.1f}s", flush=True)
    if len(sys.argv) > 2:
        sub = [int(x) for x in sys.argv[2].split(",")]
        print("subset", sub, "realizable:", check(K, [sets[j] for j in sub]) is not None, flush=True)
        c = core([sets[j] for j in sub])
        print("core within subset:", [sub[j] for j in c], flush=True)
    c = core(sets)
    print("deletion-minimal core of full family:", len(c), c, f"{time.time()-t:.1f}s", flush=True)


def face_tests(words, sets, d):
    """Signed realizability of every maximal subfamily meeting a common d-face.

    Words meet a common face with free regions F iff no two have opposite fixed
    bits outside F, so the maximal restrictions are maximal cliques of that graph.
    Returns (number of restrictions with >= 3 words tested, failing restrictions).
    """
    n = len(words)
    full = (1 << K) - 1
    tested, failing = 0, []
    for F in combinations(range(K), d):
        out = full ^ sum(1 << i for i in F)
        nbr = [0]*n
        for i, j in combinations(range(n), 2):
            (a, b), (c, e) = words[i], words[j]
            if not ((a & e) | (b & c)) & out:
                nbr[i] |= 1 << j
                nbr[j] |= 1 << i

        def bk(R, P, X):
            nonlocal tested
            if not P and not X:
                members = [i for i in range(n) if R >> i & 1]
                if len(members) >= 3:
                    tested += 1
                    if check(K, [sets[i] for i in members]) is None:
                        failing.append((F, members))
                return
            pivot = max((P | X).bit_length()-1, 0)
            for v in range(n):
                if P >> v & 1 and not nbr[pivot] >> v & 1:
                    bk(R | 1 << v, P & nbr[v], X & nbr[v])
                    P &= ~(1 << v)
                    X |= 1 << v

        bk(0, (1 << n)-1, 0)
    return tested, failing
