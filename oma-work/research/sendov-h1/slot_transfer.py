"""Replay physical (unsigned-class) projection for all assignments on selected slots."""
from collections import Counter
from itertools import combinations, product
from random import Random

from graded_skeletons import load, valid
from slot_bound import structure
from weighted_run import weights


def check(conf, k, deleted, stats):
    # deleted[i] counts the fixed slots in global arc i. Each removes two ticks.
    arcs, _ = structure(conf, k)
    lengths = [a - 2*x for a, x in zip(arcs, deleted)]
    q = sum(lengths)
    if q < 5 or k == q:
        return
    occupied = sorted({d % k for d in conf.values()})
    seam = (next(i for i, a in enumerate(lengths) if a%2) + 1) % len(arcs)
    offset = occupied[seam]
    conf = {edge: (d-offset) % (2*k) for edge, d in conf.items()}
    occupied = sorted({d % k for d in conf.values()})
    lengths = lengths[seam:] + lengths[:seam]
    deleted = deleted[seam:] + deleted[:seam]
    arcs, stars = structure(conf, k)
    assert lengths == [a-2*x for a, x in zip(arcs, deleted)]
    image = {}
    at = 0
    for d, length in zip(occupied, lengths):
        image[d] = at
        at += length
    assert at == q and lengths[-1] > 0
    total = 0
    slots = [i for i, x in enumerate(deleted) for _ in range(x)]
    for bits in product((0,1), repeat=len(slots)):
        picked = Counter(i for i, v in zip(slots,bits) if v)
        contributions = []
        for star in stars:
            count = 1
            for span, parity in star:
                t = sum(lengths[i] for i in span)//2
                parity ^= sum(picked[i] for i in span)%2
                count *= (1 << (t-1)) if t else int(parity == 0)
            contributions.append(count)
        total += sum(contributions)
        keep = [i for i, x in enumerate(contributions) if x]
        out = {(i,j): image[d%k] + (d//k)*q for i,j in combinations(range(len(keep)),2)
               for d in [conf[keep[i],keep[j]]]}
        assert valid(out,len(keep),q)
        credit = weights(out,len(keep),q)
        assert all(contributions[i] <= w for i,w in zip(keep,credit))
        stats['slices'] += 1
        stats['changed seam parity'] += sum(bits)%2
        stats['multiple odd arc parities'] += sum(v%2 for v in picked.values()) > 1
        stats['centers discarded'] += len(keep) < len(stars)
        stats['triangles tested'] += len(keep)*(len(keep)-1)*(len(keep)-2)//6
    assert total == sum(weights(conf,len(stars),k))
    stats['slot selections'] += 1


if __name__ == '__main__':
    stats = Counter()
    rng = Random(50415)
    twist = dict(zip(combinations(range(6),2), [25,0,6,1,5,11,10,9,10,9,9,9,1,4,11]))
    for k,n,conf in [(13,6,twist), *load()]:
        assert valid(conf,n,k)
        for rep in range(12):
            keep = list(range(n)) if rep == 0 else sorted(rng.sample(range(n),rng.randint(2,n)))
            sub = {(i,j): conf[keep[i],keep[j]] for i,j in combinations(range(len(keep)),2)}
            arcs, _ = structure(sub,k)
            choices = tuple(a//2 for a in arcs)
            selections = {choices, tuple(rng.randint(0,x) for x in choices)}
            selections.update(tuple(int(i==j) for i in range(len(arcs)))
                              for j,x in enumerate(choices) if x)
            for deleted in sorted(selections):
                check(sub,k,deleted,stats)
    print(dict(stats))
