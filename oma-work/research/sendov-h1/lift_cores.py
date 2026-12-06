"""Lift stored graded cores from K to K+2 and keep the unrealizable ones.

Insert two copies of the sign at class j (and its antipode) into every side
vector of a core, for each j. Stretching does not by itself preserve
unrealizability, so each lift is re-tested with lazy_inner and replaced by its
deletion-minimal core.

python lift_cores.py K cores_K.txt existing_K+2.txt out.txt
"""
import sys

from lazy_inner import lazy_inner


def side(w, k):
    return [1 if (w >> d & 1) or (w >> ((d-1) % (2*k)) & 1) else -1 for d in range(2*k)]


def template(s):
    n = len(s)
    return sum(1 << d for d in range(n) if s[d] > 0 and s[(d+1) % n] > 0)


def lift(w, k, j):
    s = side(w, k)
    out = s[:j+1] + [s[j]]*2 + s[j+1:j+1+k] + [s[j+k]]*2 + s[j+1+k:]
    assert len(out) == 2*(k+2) and all(out[d] == -out[d+k+2] for d in range(k+2))
    return template(out)


def canon(core, k):
    m = 2*k
    rays = [[d for d in range(m) if w >> d & 1] for w in core]
    return min(tuple(sorted(sum(1 << ((sg*d+t) % m) for d in r) for r in rays))
               for sg in (1, -1) for t in range(m))


if __name__ == "__main__":
    k = int(sys.argv[1])
    cores = [list(map(int, line.split())) for line in open(sys.argv[2])]
    known = {canon(list(map(int, line.split())), k+2) for line in open(sys.argv[3])}
    found, tested = {}, 0
    for core in cores:
        for j in range(k):
            lifted = [lift(w, k, j) for w in core]
            tested += 1
            sub = lazy_inner(k+2, lifted)
            if sub is None:
                continue
            small = [lifted[i] for i in sub]
            found.setdefault(canon(small, k+2), small)
    new = {c: v for c, v in found.items() if c not in known}
    with open(sys.argv[4], "w") as out:
        for v in new.values():
            print(*v, file=out)
    print("lifts tested", tested, "unrealizable orbits", len(found),
          "already known", len(found) - len(new), "new", len(new))
