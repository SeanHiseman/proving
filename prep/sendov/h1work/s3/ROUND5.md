# Sendov H1 research, 2026-12-02

## Two universal conjectures fail

In the discrete model there is a D(33) on 264 points with at least two
double straddlers at **every** class. There is also a D(33) on 165 points
in which **no adjacent junction pair** admits a partition into two
compressible sets. Each of the 33 pairs has five points of which no
three survive contraction. This disproves Lemma DS of FINDINGS §3d and
the adjacent partition and pentagon-free conjectures of ROUND4.
Both examples are well below the H1 bound of 81920 at K=33.
The ordinary Half Lemma asks for just one large subset and still stands.

Here is the construction. Directions are integers modulo 66. Order
three groups by index 0,1,2 and give all forward cross edges 01,02,12
the constant directions 22,11,0 respectively. In group g use base
b=11g and eleven blocks u=0,...,10. Between different blocks u<v use
b plus the entry indexed by the highest differing bit of u,v in
(13,15,17,19), least significant bit indexed 0. The center of block u
is c=b+u-5. These centers cover the entire class circle modulo 33.
Reverse every ordered edge by adding 33.

* For DS, put the eight three-bit strings in each block. For increasing
  strings use the same highest-differing-bit rule with directions
  (c-2,c,c+2). Every sign pattern occurs at one vertex, in particular
  the two opposite alternating patterns. These are distinct double
  straddlers at c.
* For the partition, put five ordered vertices in each block. The rows of
  forward labels, as offsets from c, are (-1,2,0,-1), (2,1,1), (0,-1),
  (-2). This local pattern comes from the earlier stored K=7 obstruction.
  In every increasing triple the short-edge offsets differ by 2 or 3,
  and the long-edge offset lies between them. After contraction at c-1,c
  the four possible consecutive gaps inside the window become 1,0,0,1.
  The two short-edge labels are then at distance at most one. The
  middle angle is too large, so every triple in the block is bad.

For validity under substitution, a triangle meeting three children
inherits the parent triangle. If exactly two points belong to one
child, the angle at the outside point is zero. The two inside angles
are supplementary in tick units and each is at most K-2 provided the
internal line class is at cyclic distance at least two from the cross
class. This condition holds at every level: in a group the internal
window is b+[-7,7], the four branching offsets are 13,15,17,19 and
the incident outer offsets are ±11. The triangle on the three groups
has angles 11,11,11.

Run `python substitution_obstructions.py` in this directory (standard
library, assertions enabled). It independently checks the three angles
of every triangle of each complete configuration, counts DS directly
from all rays, and contracts the actual junctions for every five-set.
Output:

    D(33), 165 points, complete bad five-set at all 33 adjacent contractions
    D(33), 264 points, minimum double straddlers = 2

## Exact capacities of substitutions

Fix a D(K) on s≥2 vertices, called centers, K=2m+1≥5. Replace each
center p by a nonempty set, keeping all directions between different
sets constant as prescribed by the centers. Let A_p be the distinct
incident **line** classes at p. List the positive gaps g between
successive members of A_p around the K-cycle (a singleton has gap K).
The largest possible resulting cardinality is exactly

    W = sum_p 2^r(p),    r(p) = sum_g max(0, floor(g/2)-1).

Indeed each internal line must avoid the radius-one neighborhood of
every incident class: one of its two orientations would otherwise make
an angle ≥K-1 with the cross ray. What remains in a gap of length g is
a run of max(0,g-3) free classes. Cover each run by disjoint adjacent
pairs and a possible singleton. Within a bucket all rays at a point
have the same sign relative to a consistent lift of that bucket,
since opposite signs give angle K or K-1. Distinct points conflict
in the bucket of their edge. Completing the signs gives an injection
into r(p) bits. Conversely select alternate classes in each run and
take all bit strings with the highest-differing-bit rule on these
classes. In a triangle the highest branching bit separates one point
from two. The lower bit is at line distance at least two, so the
mixed-triangle argument above applies. All centers may be filled at
once. Thus H1's **discrete** bound for all center configurations is
equivalent to the weighted inequality W ≤ 5·2^(m-2). W dominates the
center count, and its value is itself achieved by a D(K).

**Two narrow centers.** Call a center narrow if its line classes fit
in an adjacent pair. All its actual rays then fit in a directed adjacent
pair by the angle restriction. Any center has weight at most 2^(m-1)
by excluding one radius-one neighborhood. A non-narrow center has
weight at most 2^(m-2): choose two incident classes at circular distance
at least two (possible since K≥5). Their gaps d,K-d are both at least
two. Their contributions sum to floor(d/2)+floor((K-d)/2)-2=m-2.

If p,q are narrow, every third center r makes angles exactly 1,1,K-2
at p,q,r: the first two are at most one, the third at most K-2 and the
sum is K. Write d for the line pq. All rays from p to other centers
besides q have the same direction (the unique other tick in p's pair),
and likewise at q. The two resulting line classes are d-1 and d+1:
they cannot coincide since the angle at r is K-2. Thus the union of
**all** remaining clusters has constant cross rays to p and q.
Its internal line classes avoid the five consecutive classes d-2,...,d+2.
Pairing the remaining K-5 classes bounds its total size by 2^(m-2).
Including the clusters at p and q proves the desired bound for any
number of centers if two are narrow. When s=2 the two individual
capacities suffice directly.

In particular the bound holds for **all substitutions on two, three
or four centers**, at every odd K≥5. With at most one narrow center
the four weights sum to at most (2+1+1+1)·2^(m-2). This proof pertains
to the discrete model and assumes uniform directions between clusters.
General configurations need not admit a four-center decomposition.

**Finite reduction for any fixed s.** If K>5 and a gap between successive
globally occupied line classes has length at least four, delete two
ticks in that gap and their antipodes, keeping the endpoint classes
at least two apart. Directions preserve their order and reversal.
Every directed exterior turn of a triangle lies in [2,K], with its
three turns summing to 2K in the proper orientation. Contraction
preserves the winding and the half-turn upper bound. Any shortened
turn contains a full copy of the affected gap (its endpoints are
occupied), hence is still at least two. For each center exactly one
local gap contains this global gap and drops by two, decreasing r(p)
by exactly one. The target bound also halves. Iterating gives
K ≤ max(5,3·binom(s,2)), since at most binom(s,2) line classes occur.
This reduces the weighted conjecture for bounded s to a finite check.
It supplies no uniform bound on the size of a minimal violating skeleton.

## Five centers, uniformly in K (exhaustive computation plus the gap reduction)

With no narrow center the five weights are each at most 2^(m-2).
Two narrow centers were handled above. If a narrow center uses only
one ray direction, all remaining clusters together avoid three
consecutive classes, hence have size at most 2^(m-1); the narrow
cluster has this same upper bound. Otherwise rotate its two ray
directions to 0,1 and cut there, making it vertex 0 in the induced
linear order. All the other labels are ≥2 by the middle gap. All
0-neighbors precede all 1-neighbors: a transition from 1 to 0 would
force the third label to be 0 by betweenness and violate the middle gap.

Choose the split after 1, 2 or 3 neighbors and enumerate the weak
orders of the six remaining edge labels. For each order enumerate the
gaps after class 1, including the wrap gap, from 1,2,3. The gap after
class 0 is fixed at one. The finite reduction above preserves the two
rays at vertex 0. Even when it stops at K=5 all gaps have size at most
three since at least three distinct line classes occur. Retain odd K≥5,
enforce betweenness, the middle gap and the same-side endpoint twist,
then evaluate W. This enumerates representatives and does not claim
uniqueness up to isomorphism.

Run `python five_centers.py`. Of 114415 valid normalized labelings,
126 attain the proposed bound and zero exceed it. Counts by K are
403, 5606, 21265, 35888, 31855, 15348, 3714, 336 for K=7,9,...,21.
An independent direct K=7 loop over all 3·5^6 label tuples, using
angle sums in Z/14 and enumerating independent sets of free classes,
reproduced 403 valid instances and 52 equalities. Thus every substitution
on five centers obeys the sharp discrete bound at all odd K≥5.

For a possible extension, consider any number of centers with one
narrow center having both rays 0,1. In the order above, edges internal
to the 0-group use [2,K-2] (twist rules out K-1), and those internal
to the 1-group use [3,K-1]. Cross edges use [2,K-1]. These restrictions
also hold after fully expanding the other clusters, by keeping one
representative of the narrow cluster. It suffices to bound this ordered
two-group configuration by 3·2^(m-2), leaving 2^(m-2)·2 points for
the narrow center. Individual group estimates give only 2^(m-1) each.

## Sources and outstanding work

The R1 declaration uses a strict cardinal threshold and a weak angle
inequality. The two summands in its threshold equal 5·2^(n-3) for n≥3.
Sendov, pp. 39–40, asserts the optimizing profiles in cases c.1/c.2
and s.1/s.2. The induction hypothesis bounds the total for s-1 centers;
the text supplies no implication forcing those profiles at s. His
Theorem 4.1 uses Lemma 4.2, which uses this step. The reported failure
of an intermediate maximum concerns a stronger assertion than H1.
[Original paper, pp. 27–46](https://real-j.mtak.hu/7467/1/ActaMathHung_69.pdf)
and [Puckett's research notes](https://github.com/NoahPuckett-IO/blumenthal-angles/blob/main/docs/STEP5-NOTES.md).

The exact ID was absent from the solved registry. The board was disabled,
its latest note was 813938, and review issue 184706 was open. The H1 PR
search returned the two open reductions in FINDINGS. No complete proof
of the exact declaration was identified. The geometric discretization
still has paper status in this workspace. There is no new Lean proof.
[Registry](https://lefttosolve.com/api/solved),
[review issue](https://github.com/lefttosolve2/open-math-agents/issues/184706),
[reduction](https://github.com/lefttosolve2/open-math-agents/pull/171404),
[batch PR](https://github.com/lefttosolve2/open-math-agents/pull/174901).
