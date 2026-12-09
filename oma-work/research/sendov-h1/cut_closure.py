"""Necessary closure tests on shared direction domains of a template family."""
from itertools import combinations
from pathlib import Path
import sys

from cliques import rot
from maxsets import maximal_sets
from trisat import tri_ok


def directions(mask):
    while mask:
        bit = mask & -mask
        yield bit.bit_length()-1
        mask ^= bit


def close(words, k, rule="cut"):
    n = len(words)
    domains = [[a & rot(b,k,2*k) for b in words] for a in words]
    edges = list(combinations(range(n),2))
    cuts = [rot((1<<k)-1,s,2*k) for s in range(k)]
    rounds = 0
    while True:
        if any(not domains[i][j] for i,j in edges):
            return False, rounds
        old = [row[:] for row in domains]
        if rule == "cut":
            for cut in cuts:
                reach = [sum(1<<j for j in range(n) if i != j and not (old[i][j] & ~cut))
                         for i in range(n)]
                for t in range(n):
                    for i in range(n):
                        if reach[i] >> t & 1:
                            reach[i] |= reach[t]
                if any(reach[i] >> i & 1 for i in range(n)):
                    return False, rounds
                for i,j in edges:
                    if reach[i] >> j & 1:
                        domains[i][j] &= cut
                    if reach[j] >> i & 1:
                        domains[i][j] &= ~cut
        elif rule == "triangle":
            for i,j,h in combinations(range(n),3):
                supported = [0,0,0]
                for a in directions(old[i][j]):
                    for b in directions(old[j][h]):
                        for c in directions(old[i][h]):
                            if tri_ok(a,b,(c+k)%(2*k),k):
                                for t,d in enumerate((a,b,c)):
                                    supported[t] |= 1 << d
                domains[i][j] &= supported[0]
                domains[j][h] &= supported[1]
                domains[i][h] &= supported[2]
        else:
            raise ValueError(rule)
        for i,j in edges:
            domains[j][i] = rot(domains[i][j],k,2*k)
        if domains == old:
            return True, rounds
        rounds += 1


if __name__ == "__main__":
    for filename in sys.argv[1:]:
        path = Path(filename)
        k = int(path.stem.split("_")[1])
        vertices = maximal_sets(k)
        families = [list(map(int,line.split())) for line in path.read_text().splitlines()]
        if path.name.startswith("cores_"):
            families = [[vertices[i] for i in row] for row in families]
        for rule in ("cut","triangle"):
            runs = [close(row,k,rule) for row in families]
            print(path.name,rule,"refuted",sum(not ok for ok,_ in runs),"of",len(runs),
                  "surviving row numbers",[i for i,(ok,_) in enumerate(runs,1) if ok],
                  "max rounds",max(r for _,r in runs))
