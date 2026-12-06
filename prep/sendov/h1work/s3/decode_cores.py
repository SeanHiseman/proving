"""Decode stored graded cores into sign-change positions. python decode_cores.py K file"""
import sys
from cegar import inner


def side(w, k):
    M = 2*k
    return [1 if (w >> d & 1) or (w >> ((d-1) % M) & 1) else -1 for d in range(M)]


def changes(w, k):
    s = side(w, k)
    return [d for d in range(k) if s[d] != s[d+1]], s[0]


if __name__ == "__main__":
    k = int(sys.argv[1])
    for line in open(sys.argv[2]):
        core = list(map(int, line.split()))
        rows = sorted(changes(w, k) for w in core)
        print(len(core), "  ".join(f"{'+' if s > 0 else '-'}{ch}" for ch, s in rows))
