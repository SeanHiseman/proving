"""Independent finite check of Chhoda's cubic restriction using GNU factor."""

import argparse
import json
import os
import subprocess
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from functools import lru_cache
from math import prod


@lru_cache(maxsize=65536)
def prime(p):
    # Sorenson & Webster, Math. Comp. 86 (2017), Theorem 1.1.
    bases = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41)
    if p >= 3317044064679887385961981:
        raise ValueError("outside the proved 13-base range")
    if p <= 41:
        return p in bases
    d = p-1
    shifts = (d & -d).bit_length()-1
    d >>= shifts
    for base in bases:
        v = pow(base, d, p)
        if v in (1, p-1):
            continue
        for _ in range(shifts-1):
            v = (v*v) % p
            if v == p-1:
                break
        else:
            return False
    return True


def factor_batch(moduli):
    if not moduli:
        return []
    result = subprocess.run([os.environ.get("GNU_FACTOR", "factor")],
                            input="".join(f"{m}\n" for m in moduli).encode("ascii"),
                            capture_output=True, check=True)
    factorizations = []
    for m, line in zip(moduli, result.stdout.decode("ascii").splitlines(), strict=True):
        label, factors = line.split(":")
        counts = Counter(map(int, factors.split()))
        powers = [p**e for p, e in counts.items()]
        if int(label) != m or prod(powers) != m or not all(prime(p) for p in counts):
            raise ArithmeticError(f"uncertified factorization of {m}")
        factorizations.append(powers)
    return factorizations


def columns(s, m, powers):
    # Split the complete powers between u and v. For A | u and B | v,
    # write u=A*x; the one congruence left is A*x = s (mod B).
    divisors = [1]
    for power in powers:
        divisors += [a * power for a in divisors]
    for a in divisors:
        b = m // a
        # a multiple of A in (0,s/2) and a positive multiple of B below s
        if 2 * a >= s or b >= s:
            continue
        x = (s * pow(a, -1, b)) % b
        first = a * (x or b)
        yield from range(first, s // 2, m)


def census(level):
    h, eps = level
    s = eps << h
    d1 = []
    both = []
    rows = roots = 0
    coefficients = []
    a = 1
    while 128 * (a * s - 1)**3 < 27 * s**4:
        n = a * s
        c = 3 if n % 9 in (4, 7) else 1
        epsilon_for_n = 3 if n % 9 in (3, 6) else 1
        if eps == epsilon_for_n and 128 * (n-1)**3 < c**3 * s**4:
            coefficients.append((a, (n-1)//c))
        a += 2
    for start in range(0, len(coefficients), 1024):
        batch = coefficients[start:start+1024]
        factors = factor_batch([m for a, m in batch])
        for (a, m), powers in zip(batch, factors, strict=True):
            n = a*s
            rows += 1
            roots += 2**len(powers)
            for u in columns(s, m, powers):
                j = a * u
                if j <= 3:
                    continue
                if j * (j-1) % m:
                    raise ArithmeticError(f"invalid root at {n}, {j}")
                d1.append([a, u])
                # In the original coordinates, use the three consecutive
                # column entries. Q is odd and gcd(a,Q)=1.
                if j * (j-1) * (j-2) % ((n-2)//2) == 0:
                    both.append([n, j])
    return dict(h=h, eps=eps, rows=rows, roots=roots, d1=d1, both=both)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--min-h", type=int, default=2)
    parser.add_argument("--max-h", type=int, default=60)
    parser.add_argument("--workers", type=int, default=1)
    args = parser.parse_args()
    if not 2 <= args.min_h <= args.max_h:
        parser.error("require 2 <= min-h <= max-h")
    levels = [(h, e) for h in range(args.max_h, args.min_h-1, -1) for e in (1, 3)]
    with ProcessPoolExecutor(args.workers) as pool:
        for result in pool.map(census, levels):
            print(json.dumps(result, separators=(",", ":")), flush=True)


if __name__ == "__main__":
    main()
