"""Exhaust the remaining one-narrow-center case for five centers, all odd K."""
from itertools import combinations, product
from collections import Counter

EDGES = list(combinations(range(5), 2))
TRIPLES = [(EDGES.index((i, j)), EDGES.index((i, k)), EDGES.index((j, k)))
           for i, j, k in combinations(range(5), 3)]
STARS = [[e for e, edge in enumerate(EDGES) if p in edge] for p in range(5)]


def order_types():
    # All surjections from six named edges onto an ordered set of ranks.
    for size in range(1, 7):
        for ranks in product(range(size), repeat=6):
            if len(set(ranks)) == size:
                yield size, ranks


def weight(classes, k):
    marks = sorted(classes)
    gaps = [b-a for a, b in zip(marks, marks[1:] + [marks[0]+k])]
    return 2 ** sum(max(0, gap//2-1) for gap in gaps)


def check():
    counts = Counter()
    equality = Counter()
    for size, ranks in order_types():
        # 0,1 are the two rays at vertex 0. All remaining labels are >=2.
        for split in range(1, 4):
            labels = (0,)*split + (1,)*(4-split) + tuple(r+2 for r in ranks)
            if any(not min(labels[a], labels[b]) <= labels[h] <= max(labels[a], labels[b])
                   or labels[a] == labels[b] for a, h, b in TRIPLES):
                continue
            # Only adjacent ranks need an explicit test of middle gap >=2.
            need_two = {min(labels[a], labels[b]) for a, _, b in TRIPLES
                        if abs(labels[a]-labels[b]) == 1}
            # Twist is equivalent to no two same-side extreme labels.
            # If a triple would violate twist when the wrap gap is 1,
            # exclude 1 from the possibilities for that final gap.
            wrap_two = any({labels[a], labels[b]} == {0, size+1}
                           and labels[h] in (0, size+1) for a, h, b in TRIPLES)
            if 0 in need_two:
                continue
            domains = [range(2 if i in need_two or (i == size+1 and wrap_two) else 1, 4)
                       for i in range(1, size+2)]
            stars = [{labels[e] for e in star} for star in STARS]
            for gaps in product(*domains):
                k = 1 + sum(gaps)
                if k < 5 or k % 2 == 0:
                    continue
                ticks = [0, 1]
                for gap in gaps[:-1]:
                    ticks.append(ticks[-1] + gap)
                total = sum(weight({ticks[v] for v in star}, k) for star in stars)
                target = 5 << ((k-5)//2)
                if total > target:
                    raise ValueError((k, [ticks[v] for v in labels], total, target))
                counts[k] += 1
                equality[k] += total == target
    print("K  valid normalized labelings  attain bound")
    for k in sorted(counts):
        print(k, counts[k], equality[k])
    print("total", sum(counts.values()), sum(equality.values()))


if __name__ == "__main__":
    check()
