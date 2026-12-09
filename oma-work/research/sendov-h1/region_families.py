"""Enumerate threshold families of sparse words in one parity and grade."""
from itertools import product

from cliques import color_bound


def templates(q, grade):
    words = []
    for bits in product((0,1),repeat=q):
        s = bits + tuple(x ^ (grade%2) for x in bits)
        if any(s[i] == s[i+2] != s[i+1] for i in range(q)):
            continue
        if sum(s[i] != s[i+1] for i in range(q)) != grade:
            continue
        words.append(tuple(sum(1<<i for i in range(q) if s[i] == s[i+1] == x) for x in (1,0)))
    return words


def threshold(q, grade, size):
    words = templates(q, grade)
    adj = [sum(1<<i for i,(c,d) in enumerate(words) if a&d or b&c) for a,b in words]

    def expand(chosen, candidates):
        if len(chosen) == size:
            yield tuple(words[v] for v in chosen)
            return
        order, colors = color_bound(candidates, adj)
        for i in reversed(range(len(order))):
            if len(chosen) + colors[i] < size:
                return
            v = order[i]
            yield from expand(chosen + [v], candidates & adj[v])
            candidates &= ~(1<<v)

    yield from expand([], (1<<len(words))-1)
