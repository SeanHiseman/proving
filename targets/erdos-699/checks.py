"""Cross-check the arithmetic, the saved outputs and (optionally) the author's counts."""

import argparse
import json
from math import comb, gcd, isqrt
from pathlib import Path

from replay import columns, prime


def factors(m):
    result = []
    for p in range(2, isqrt(m)+1):
        q = 1
        while m % p == 0:
            m //= p
            q *= p
        if q > 1:
            result.append((p, q))
    if m > 1:
        result.append((m, m))
    return result


def lucas(n, j, p):
    while j:
        if j % p > n % p:
            return False
        n //= p
        j //= p
    return True


def controls():
    for p in range(2, 10001):
        assert prime(p) == all(p % d for d in range(2, isqrt(p)+1))
    assert not prime(318665857834031151167461)  # passes the first 12 prime bases
    for s in range(4, 100, 2):
        for m in range(1, 85, 2):
            if gcd(m, s) == 1:
                powers = [q for p, q in factors(m)]
                assert sorted(columns(s, m, powers)) == [
                    u for u in range(1, s//2) if u*(s-u) % m == 0]
    pairs = 0
    for n in range(8, 257):
        for j in range(4, n//2+1):
            active = [(t, p, q) for t in range(3) for p, q in factors(n-t)
                      if p > 2 and (p, q) != (3, 3)]
            witnesses = {p for t, p, q in active if not lucas(n, j, p)}
            common = gcd(comb(n, 3), comb(n, j))
            assert witnesses == {p for p, q in factors(common) if p > 2}
            for t, p, q in active:
                assert not lucas(n, j, p) or j % q <= t
            if n % 4 == 0:
                c = 3 if n % 9 in (4, 7) else 1
                g = gcd(n, j)
                b, z = n//g, j//g
                row0 = all(j % q == 0 for t,p,q in active if t == 0)
                assert row0 == ((3 if n % 9 in (3, 6) else 1) % (b//(b & -b)) == 0)
                assert all(j % q <= t for t,p,q in active if t) == (
                    z*(b-z) % ((n-1)//c) == 0 and
                    z*(b-z)*(b-2*z) % ((n-2)//2) == 0)
            pairs += 1
    assert gcd(comb(10, 3), comb(10, 5)) == 12
    assert gcd(comb(16, 3), comb(16, 5)) == 112
    assert 10 % 5 <= 2 and not lucas(32, 10, 5)
    for n, j in [(76672, 26775), (175492, 60606)]:
        g = gcd(n, j)
        b, z = n//g, j//g
        c = 3 if n % 9 in (4, 7) else 1
        m = (n-1)//c
        assert z in columns(b, m, [q for p, q in factors(m)])
        assert z*(b-z)*(b-2*z) % ((n-2)//2) == 0
        assert b//(b & -b) > 3
    for b in range(16, 257, 16):
        for g in range(2, 50, 2):
            n = g*b
            c = 3 if n % 9 in (4, 7) else 1
            m, q = (n-1)//c, (n-2)//2
            for z in range(1, b//2, 2):
                v = b-z
                num = (z*v)**2 * (g*z-1) * (g*v-1)
                assert (num - c**3*(g*g-1)*m**3*q**2) % 16 == 0
    print(f"Direct gcd, Lucas and prime-power checks: {pairs} admissible pairs.")


def records(name, key, levels):
    path = Path(__file__).with_name(name)
    rows = [json.loads(line) for line in path.read_text(encoding="ascii").splitlines()]
    table = {(r[key], r["eps"]): r for r in rows}
    assert len(rows) == len(table) and set(table) == {(h,e) for h in levels for e in (1,3)}
    for (h, e), row in table.items():
        assert len(set(map(tuple, row["d1"]))) == len(row["d1"])
        assert not row["both"]
        s = e << h
        for a, u in row["d1"]:
            n, j = a*s, a*u
            c = 3 if n % 9 in (4, 7) else 1
            assert 3 < j and 2*j < n and j*(j-1) % ((n-1)//c) == 0
            assert j*(j-1)*(j-2) % ((n-2)//2) != 0
            if key == "beta":
                assert gcd(n, j) == a and n % 2**61 == 0
    return table


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--certificate", type=Path)
    args = parser.parse_args()
    if not __debug__:
        raise RuntimeError("run without -O to enable checks")
    controls()
    replay = records("replay.jsonl", "h", range(2, 61))
    archive_levels = [r for (h, e), r in replay.items() if h >= 4]
    print("Replay (4..60), rows / residue classes / D1 / both:",
          sum(r["rows"] for r in archive_levels), sum(r["roots"] for r in archive_levels),
          sum(len(r["d1"]) for r in archive_levels), 0)
    if args.certificate:
        original = json.loads(args.certificate.read_text())["rows"]
        assert len(original) == 114 and {(r["alpha"], r["epsilon"]) for r in original} == {
            (h, e) for h in range(4, 61) for e in (1, 3)}
        for r in original:
            new = replay[r["alpha"], r["epsilon"]]
            assert (r["factorizations"], r["crt_roots"], r["d1_candidates"], r["survivors"]) == (
                new["rows"], new["roots"], len(new["d1"]), new["both"])
        print("Matched all 114 entries in the author's certificate.")
    reduced = records("denominator.jsonl", "beta", range(4, 61))
    print("Reduced denominators, rows / primitive D1 / both:",
          sum(r["rows"] for r in reduced.values()), sum(len(r["d1"]) for r in reduced.values()), 0)
