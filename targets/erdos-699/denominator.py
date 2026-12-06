"""Check the reduced denominator after Chhoda's row restriction."""

import argparse
import json
from concurrent.futures import ProcessPoolExecutor
from itertools import count
from math import gcd

from replay import columns, factor_batch


def check(level):
    beta, eps = level
    b = eps << beta
    step = 1 << (61-beta)
    coefficients = []
    for g in count(step, step):
        n = g*b
        if 16*(n-1)**3 >= 27*b**4:
            break
        if eps == 3 and g % 3 == 0:
            continue
        c = 3 if n % 9 in (4, 7) else 1
        # b is divisible by 16; z and b-z are odd. The positive
        # integer H in the proof is congruent to this odd residue.
        least_h = (c**3 * (g*g - 1)) % 16
        if 16*least_h*(n-1)**3 < c**3*b**4:
            coefficients.append((g, (n-1)//c))
    candidates = []
    survivors = []
    for start in range(0, len(coefficients), 1024):
        batch = coefficients[start:start+1024]
        factors = factor_batch([m for g, m in batch])
        for (g, m), powers in zip(batch, factors, strict=True):
            n = g*b
            for z in columns(b, m, powers):
                if g*z < 4 or gcd(z, b) != 1:
                    continue
                candidates.append([g, z])
                if z*(b-z)*(b-2*z) % ((n-2)//2) == 0:
                    survivors.append([n, g*z])
    return dict(beta=beta, eps=eps, rows=len(coefficients), d1=candidates, both=survivors)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workers", type=int, default=1)
    args = parser.parse_args()
    levels = [(beta, eps) for beta in range(60, 3, -1) for eps in (1, 3)]
    with ProcessPoolExecutor(args.workers) as pool:
        for result in pool.map(check, levels):
            print(json.dumps(result, separators=(",", ":")), flush=True)
