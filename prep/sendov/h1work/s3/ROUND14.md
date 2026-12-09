# Round 14 · 2026-12-06 to 2026-12-07

**Theorem (computer-assisted).** Let K=2m+1≥5. If the occupied line classes of a D(K) skeleton S have at most **nine odd arcs**, then every substitution over S has at most 5·2^(m−2) points. This holds for any number of centers and arbitrary module fillings. The exact reduction to twelve supports and the finite checks are given below. The unrestricted Sendov H1 statement remains open. These checks run outside Lean.

An arc is the cyclic gap between two consecutive occupied line classes. For a center p, its local gaps are defined using only its incident classes. Write R(g)=max(0,floor(g/2)−1), w(p)=2 raised to the sum of R(g) over its gaps, and W(S)=Σw(p). The exact substitution-capacity theorem in ROUND5 reduces the cardinality statement to W(S)≤B(K), where B(K)=5·2^(m−2). Singletons may be treated separately.

## 1. Weighted contraction at an isolated run

Suppose the occupied classes contain a maximal run of one or two consecutive classes, with the adjacent class on either side vacant. Rotate the run to {1} or {1,2}, so 0 is vacant and, for a singleton run, 2 is vacant. Consider the positive and negative signs on the run. Sparsity gives each center with an incident ray there a unique sign. Put it in its sign part. **Put every neutral center in both parts.** A run edge has endpoints of opposite signs. Thus classes 0,1,2 are all absent in both parts.

Delete ticks 1,2 and their antipodes. Directed triangle turns that shorten lose two ticks and had length at least four, since the endpoints also avoid class 0. The projected triangles are valid in D(K−2). Removing points merges global gaps and cannot increase the number of odd arcs. The two deleted ticks are in the same surviving gap, which loses two and preserves its parity.

The **sum of the two projected capacities is at least W(S)**. Compare the credits center by center, first keeping all its incident classes outside the run as constraints. Any subsequent loss of an outside ray only helps, since R(a+b)≥R(a)+R(b).

- A neutral center has a single gap crossing the two deleted ticks. Losing two ticks costs at most one in its exponent. Its two appearances pay the original weight.
- Suppose an active center uses one class in the run and has an outside class. The two gaps from its run class to its nearest outside rays have lengths a,b≥2. After deleting the run labels the merged gap has length a+b−2. The inequality R(a+b−2)≥R(a)+R(b) follows by adding floors. One appearance pays its weight.
- If the center uses both classes, the intervening gap contributes R(1)=0. The outside gaps again have a,b≥2; now the resulting length is a+b−1, giving the same inequality.
- A center without an outside ray can only be alone in its part. More generally credit any singleton part by 2^((K−3)/2), the size of a binary cube in D(K−2). This covers the old weight of any one center, since ΣR(g)≤m−1 for a nonempty star. The singleton credit lies within B(K−2) for K≥7.

Consequently a violation W(S)>B(K) gives a violation in one part at K−2, with at most the original number of odd arcs. This lemma concerns weighted skeletons and includes centers whose fillings can use line classes absent from S. The adjacent-pair binary bound for an actual point configuration with an unused class does not supply this comparison.

## 2. A finite circumference bound for any fixed number of odd arcs

Fix an odd-arc upper bound q and take a violating skeleton of least circumference. The known small cases allow us to assume K≥15. Every global gap has length at most three: shortening a gap of length ≥4 by two preserves triangle validity, halves every center weight, and preserves the odd-arc count (ROUND5). If all gaps are one then K≤q. Otherwise §1 implies that every maximal run of occupied classes has length at least three.

Let d be the number of nonunit gaps. There are d runs, with at least two unit gaps per run. If q₀≤q is the actual odd-arc count then q₀ is the number of unit gaps plus the number of length-three gaps, and K=q₀+2d. Hence d≤floor(q₀/2) and **K≤2q₀−1≤2q−1**. This reduction uses no bound on the number of centers.

In particular q≤7 reduces to the established L(K) for K≤13. At q=9 the only remaining circumferences are 15 and 17, with exactly nine odd arcs. Up to rotation and reversal the gap strings are:

| K | Cyclic gap strings |
|---|---|
| 15 | `111112112112`, `111121112112`, `11112112113`, `11112113112`, `111211121112`, `11121112113`, `11121121113`, `1112113113`, `1113112113`, `113113113` |
| 17 | `1112112112112`, `112112112113` |

One enumeration scans all subsets of the K classes. An independent enumeration chooses d gaps of length two or three and distributes the remaining unit gaps in runs of at least two. These give the same list.

## 3. A lift from an oversized parity slice

Use the full/half-slot count from ROUND12. For these reduced supports each nonunit arc carries one full slot, so there are d=(K−9)/2 slots. Fix their selection u. The occupied line classes map cyclically to nine regions by advancing one across each odd arc and zero across each even arc. Put the half-period seam in an odd wrap arc. At a class a, reorient its original sign by the parity of the selected full slots preceding a from the seam. A reverse edge still maps to the opposite sign in the same region. The resulting signs are antiperiodic at the seam for |u| even and periodic for |u| odd.

For a center p and a local gap G, let o be the number of odd arcs in G. There are floor(o/2) remaining transition positions, with prescribed parity equal to the change of the reoriented endpoint signs across G. The number of choices at p is the product of these parity counts. Denote the sum over centers by T(u). Counting all choices recovers W(S)=Σᵤ T(u). This counts the same binary assignments as the full blow-up. The physical position used to bookkeep a transition in ROUND12 plays no role in the lifting argument.

Discard centers giving no choices. If o=0 or o=1, a change would give zero choices. Thus at every contributing center marks projecting to the same region agree in reoriented sign, and marks in adjacent regions are compatible across their common boundary. In a projected local gap of length o choose internal levels at offsets 2,4,... up to o−2. There are R(o) such levels for o≥1. There is a virtual point for each binary assignment to the levels over all gaps of this center. This counts its contribution exactly: for t=floor(o/2)≥1 the number of parity-constrained transition subsets is 2^(t−1); a gap with t=0 contributes one. The signs of the internal levels, together with the inherited signs, form a sparse partial list on nine regions in the appropriate seam convention.

Extend each such list to a maximal template by requiring a ray's sign at both ends of its unit interval and carrying the preceding forced sign through empty positions. Two virtual points in a cluster have opposite signs at a level where their bits differ. Points over different centers have opposite signs in the region of their inherited joining edge. **All T(u) templates therefore form a separating clique.**

For periodic templates the separation graph admits no 21-clique. For antiperiodic templates it admits exactly four 21-cliques and no larger clique. These are finite *pairwise* facts checked below. It remains to rule out those four when |u| is even.

**Necessary physical realization.** If a 21-clique occurs at u in a real skeleton, it admits a D(K) edge labeling in which every physical edge uses an occupied class and its reoriented region direction belongs to the endpoint template. Construct such a labeling directly on the virtual points:

1. Between different centers use the original edge.
2. Choose one physical occupied class in each region. Inside one center use the physical representative of the highest differing binary level, reversing its sign by the cumulative parity at that representative. This chooses the corresponding virtual sign at each endpoint.
3. Every internal level has region distance at least two from each incident external region and from every other internal level of that center. Physical class distance is at least region distance: a unit step between physical ticks can cross at most one region boundary. For two points in one cluster and one outside, the two nonzero interior angles are therefore complementary and at most K−2. The same argument applies inside a cube using its highest differing level and the lower level on the internal pair. A triangle in three clusters inherits an original valid triangle. This proves physical validity regardless of how the reorientation changes the cyclic order of virtual signs.

This construction lifts to the physical circle. Projecting the original triangles *down* after arbitrary reorientation is generally invalid, as the six-center example in ROUND13 shows.

For each of the twelve supports, every even u and each of the four possible cliques, form the allowed physical directions at each endpoint by taking the preimage of its template among the occupied physical classes. The finite test below rules out an edge labeling in every case. Thus T(u)≤20 in both seam conventions. There are 2^d choices of u and 20·2^d=B(K), proving the theorem.

## 4. Independent verification

From this directory:

```text
python weighted_run.py
python phase_lift.py 15 17
python verify_nine_arcs.py
```

- The weighted partition check tests 1,017 single-class and 250 two-class runs on archived and induced skeletons. It checks both parts triangle by triangle, compares odd-arc counts and verifies **every vertex's** total credit. These samples supplement the general proof of §1.
- `phase_lift.py` uses a coloring-bounded clique search and the triangle SAT encoding. It returns no realizations for all 224 cardinality cases: 10·4·4=160 at K=15 and 2·8·4=64 at K=17.
- `verify_nine_arcs.py` uses only the Python standard library. It builds templates from the 512 first-half sign vectors, checks both seam conventions, enumerates cliques by a pivoted maximal-clique recursion, and enumerates the supports by gap compositions. For each physical edge it intersects the two endpoint domains. Each physical half-circle cut gives a true linear order in D(K), so if an edge domain lies entirely on one side the corresponding comparison is forced. The checker follows forced comparison paths and removes inconsistent edge labels. Every case ends in a directed cycle or an empty domain. This proof of the finite step requires no SAT verdict.
- The standalone check additionally excludes the two possible exceptional grade-three 12-cliques for every even u on the twelve supports, using the same lifting construction restricted to grade three and the sign-carry completion. Its summary including these supplementary cases is `K 15 supports 10 inconsistent lifts 240` and `K 17 supports 2 inconsistent lifts 96`. The grade-specific calculation on these supports does not prove an all-K graded theorem for nine arcs, since the contraction in §1 preserves total weight credit.

**A failed shortcut.** Averaging a star's guaranteed credit over contractions of even intervals did not reach one on any of the twelve supports. Even allowing simultaneous disjoint adjacent-pair deletions which create no new adjacency between surviving occupied classes gives optimal minimum ratios strictly below one on every support. `python run_matchings.py 15 17` checks the finite LP bounds after converting primal and dual weights to rationals, with the worst-star and best-matching comparisons exact. This concerns fixed mixtures of the specified contractions and the projected pre-deletion star weights. It does not rule out using correlations among centers or extra weight gained when neighbors disappear.

## Remaining problem

A counterexample must have at least **eleven odd arcs in every substitution quotient**. For any fixed odd-arc cap, a minimal counterexample has circumference at most twice that cap minus one. The cap can still grow: if every class is occupied, the number of odd arcs is K. A proof of H1 still needs an argument for such dense quotients at unbounded K. The physical lift gives a test for a proposed uniform obstruction: any oversized antiperiodic virtual family must support a consistent system of physical cut orders. That condition suffices in the finite calculation here; its general cardinality bound is open. The independent K=15 grade-five search concerns unrestricted configurations; it is not a dependency of this theorem.
