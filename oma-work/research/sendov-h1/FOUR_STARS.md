# Four centers of weight 2^(m-2), 2026-12-03

**Result in D(K).** Let K=2m+1≥5. If four centers each have substitution
weight 2^(m-2), then the total substitution capacity is at most
5·2^(m-2), regardless of how many other centers there are. Together
with the narrow-center theorem in ROUND6 this proves the weighted
bound for **up to seven centers at every odd K≥5**. The proof uses a
finite integer enumeration after a reduction in K.

The cases with a narrow center, a center with only two ray directions,
or a center whose directed rays fit in three consecutive ticks were
proved in ROUND6. Otherwise each of the four marked centers has one
of the two saturated ray sets classified there. Call these four sets
stars. Each contains at most four ticks, and its line classes consist
of at most two runs. Fix all edge directions among the four centers.

Retain one representative from each marked cluster and all points from
every other cluster, even if those other clusters have been expanded
to capacity. Each star still contains all the directions from its
center to these points. An outside point has a type (a₁,a₂,a₃,a₄),
the directions from the respective marked centers to it. Enumerate all
tuples in the product of the four stars satisfying every triangle with
two marked centers. For two types a,b, allow a directed edge d between
their points only if the triangles with each marked center are valid:
the cycle has successive directions aᵢ,d,bᵢ+K. Include a=b. Let U be
the union of the possible **line classes** of d. Every pair of outside
points separates in U, so if U can be covered with r adjacent pairs
or singletons there are at most 2^r such points. This bound uses only
triangles incident to marked centers. Each marked cluster adds at most
2^(m-2) points. It suffices to prove r≤m-2 for the minimum cover.

## Why only K≤33 needs checking

Mark the line classes used in the four stars. Their union has at most
13 classes in at most five runs. Indeed, start with at most four
classes and two runs. Each subsequent star shares a class with a
previous one, witnessed by the edge between their centers. It adds
at most three classes and at most one run.

If a cyclic gap between consecutive marks is at least six, choose
five consecutive unmarked classes and contract the two junctions
either side of their middle class. This removes two ticks per half-turn.
The stars and their pairwise directions remain distinct as before;
the changed local gap at each center decreases by two, preserving its
deficit m-r(p) by the gap formula. All assigned anchor triangles,
one-point extensions, and each allowed direction d for two types
map to valid data of the same kind at K-2. In each such triangle at
least two edges have marked line classes. A bad triple at an adjacent
contraction would have **all three** lines in the five-class window
(ROUND4 §2), which contains no marks. Thus the new union U' contains
the image of U. This argument makes no assertion about contracting
triangles of three outside points.

The minimum cover of a proper subset U of a cycle equals the maximum
number of its pairwise nonadjacent classes: each run of length t
contributes ceil(t/2) to both numbers. Under contraction of three
consecutive classes to one, an independent set loses at most one
member. If it contains at most one in the three, discard that member.
If it contains two, they are the endpoints, neither outside neighbor
is selected, and the merged class replaces both. Consequently the
minimum cover of U' is at least r-1. If U is the entire cycle, its
image is the whole smaller cycle and its cover also falls by one.
Hence a counterexample to the cover estimate persists at K-2. When
all gaps are at most five, K≤13+4·5=33. At K=5 the window reduction
is unnecessary. This proves the stated finite reduction independently
of the number of outside points.

## Enumeration

Run `python four_stars.py 4` alongside `six_centers.py`. Both use
only the standard library. Enumerate pairwise separated stars, rotating
one directed adjacent pair to 0,1 and deduplicating rotations. Skip
tuples with five consecutive unmarked classes. For each remaining
tuple enumerate all assignments of the six edges and check the four
triangles. For every valid assignment enumerate the one-point types
and compute U by the test above. A cycle of three directed edges is
valid exactly when its three successive turns in one cyclic orientation
all belong to [2,K]. Their sum is then 2K.

| K | Normalized assignments | Largest minimum cover of U | m-2 |
|---|---:|---:|---:|
| 5 | 1439 | 0 | 0 |
| 7 | 1230 | 1 | 1 |
| 9 | 1456 | 2 | 2 |
| 11 | 1117 | 3 | 3 |
| 13 | 718 | 4 | 4 |
| 15 | 304 | 5 | 5 |
| 17 | 81 | 6 | 6 |
| 19 | 8 | 6 | 7 |
| 21 through 33, odd | 0 | — | — |

All 6353 assignments meet r≤m-2 with one cover of U. For seven centers,
if there is no narrow center and at most three have weight 2^(m-2),
the sum is at most (3+4/2)·2^(m-2). Otherwise the four-center result
applies. A minimum-center weighted counterexample therefore requires
at least eight centers. At eight it requires exactly three saturated
centers and at least four further centers with half their weight.

## Limitation at three marked centers

The outside labels need a more selective counting argument when only
three stars are marked. At K=7 take stars with bit masks 11,140,832
(bit d represents direction d), and forward center edges 01,02,12
labeled 0,1,2. The allowed outside line classes are {1,4,5,6}.
They need three buckets, whereas the residual budget is four points.
Even splitting off individual types and excluding mutually incompatible
pairs of types gives only six in this instance (`python four_stars.py 3`).
This is a counterexample to that counting estimate, not an oversized
configuration. The possible line classes are a union over different
type pairs. Keeping their separate direction masks when counting
outside points is the next step.
