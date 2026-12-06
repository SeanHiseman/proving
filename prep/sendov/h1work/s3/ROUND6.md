# Sendov H1, 2026-12-03

## The geometric reduction now has a checked Lean proof

PR 174901 merged at 04:53 UTC, merge commit
`252535ca1f71d74645d419baa00a17b98bc7ceda`. Its checked head was
`5572518a18fa8e629e44cead2dafc21a162f064b`. The open mathematical
child is **Erdos504.erdos_504.variants.sendov.R1.H1.R1.H2**. It says
that for n≥4 an ordered labeling by Fin (2*n-1) satisfying betweenness,
middle gap ≥2, and the two same-side endpoint exclusions has
N≤2^(n-1)+2^(n-3). The reduction handles n=3. The exact-child PR search
returned no matches and the child board had no notes when checked this
morning. [Upstream PR](https://github.com/lefttosolve2/open-math-agents/pull/174901).

Independent local kernel check: Lean 4.33.1, formal-conjectures
`9097e2f90e66d2f6244209cb1c07f7120d17ec53`, Mathlib
`0df444a360eaa60ab8c11dca51a86af692955474`. Compile
FormalConjectures/ErdosProblems/504.lean, the parent Sendov R1, the
new R1.H1.R1, then the child proof R1.H1.R1.H1 from the PR head,
in that order. Use the OMAReductions library names in their imports.
The first three files were compiled with both autoImplicit and
relaxedAutoImplicit disabled. Locally name the last module Geometric.
The following audit then compiled:

```lean
import Geometric
open OMA
example : R_Erdos504_erdos_504_variants_sendov_R1_H1_R1.H2 →
    R_Erdos504_erdos_504_variants_sendov_R1.H1 :=
  R_Erdos504_erdos_504_variants_sendov_R1_H1_R1.main OMA.solution
```

With the example named `checked_reduction`, `#print axioms` on both
it and `OMA.solution` returned exactly `propext, Classical.choice,
Quot.sound`. The pinned problem catalogue contains placeholder
declarations, but neither audited theorem depends on sorryAx. This
checks the implication from the combinatorial child, not its antecedent.
Reproduce with `python check_discretization.py OMA_REPO FORMAL_REPO LEAN_EXE`.
The first checkout must contain the PR head, and the second must contain
the pinned revision and its compiled Mathlib and FormalConjecturesUtil.

## No pair of junctions need admit a two-colour partition

There exists a D(501) with **1,993,479 points** for which *every* pair
of distinct junctions has a bad-triple hypergraph that cannot be
2-coloured. Round 5 covered adjacent junctions. The strengthened result
rules out allowing arbitrary junctions in the partition conjecture.
The unweighted, single-subset Half Lemma and the target bound remain open.

**Local witnesses.** Orient a shortest arc from junction j to t, with
length d. Write forward labels in an ordered block, and add K on reversal.
In any window opened to a linear interval, the angle at the middle
vertex after contraction is K-2 minus the difference in absolute value
of the images of its two forward short-edge labels. A difference ≤1
therefore makes that triple bad.

* For d=1, use the five-point block of ROUND5 at c=j+1. All ten triples
  are bad. A colour appears at least three times.
* For d=2, use six ordered vertices with the following rows, translated
  by j-1: (1,3,4,4,3), (3,4,4,3), (5,5,5), (0,0), (2).
  The contracted junctions have local indices 1 and 3. The only good
  triples (writing 034 for {0,3,4}) are 034,035,134,135,234,235,245.
  No four-set has all triples good and no two of the listed triples are
  complementary. Hence every two-colouring has a monochromatic bad
  triple. These rows were extracted from a D(7) sample and are
  checked directly. As a weighted witness, weights (2,2,2,1,1,1)
  give total 9 and maximum admissible weight 4, since every good
  triple contains at most one of the first three vertices.
* For d≥3, use all 16 strings of four bits, with forward direction
  given by the highest differing bit at the four levels j-1,j+1,t,t+2.
  The line classes are pairwise separated by at least two (the reverse
  arc has length at least 251). After contraction the first two levels
  form one adjacent pair and the last two another. Each valid subset
  injects into two sign bits, hence has at most four points.

**Combining the witnesses.** Use five outer vertices indexed 0 to 4.
Sort their ten pairs (i,h) by increasing 2^i+2^h, and give i→h for
i<h the label 50 times its zero-based rank. For i<j<h the outer
label ih is strictly between ij and jh. All gaps between occupied
classes are at least 50, including across the cut. This gives a D(501).

Assign each junction pair a single block at a safe outer vertex p.
The incident lines at p are its four outer edge classes. Let s be
their minimum and reserve the 17 additional levels s+2,s+4,...,s+34.
These and the incident classes are pairwise at circular distance ≥2.
A vertex is safe if both junctions have line distance ≥5 from all its
incident and reserved classes. To see it exists, associate a band
[e-4,e+38] to each of the ten outer edge classes e, cyclically.
The bands are disjoint. A junction can rule out only endpoints of a
single edge. Two junctions rule out at most four vertices. Take the
least safe vertex. Index its blocks by distinct integers beginning at
zero; the total number of blocks is binom(501,2)=125250 < 2^17.
Between different blocks at p, use its highest-differing-bit direction
on the reserved 17 levels. Within each block use the local witness.

Each local level is at distance ≤3 from at least one of its two
junctions. It is therefore separated by at least two from every
incident and reserved class. The mixed-triangle substitution proof in
ROUND5 now verifies *all* triangles, including those involving different
blocks. For the designated pair, restricting a two-colouring to its
block is impossible. This argument uses restrictions of a colouring;
obstructions in different small subsets do not by themselves bound
the maximum size of a single compressible subset.

Run `python all_pairs_partition.py` (standard library). It checks all
64 colourings of the six-point block and all 32 of the five-point block,
every top-level triangle, and all 125250 assignments and separation
conditions. It constructs the large example by specification; it does
not materialize its quadratic edge table.
In fact **1,937,918** points of this same configuration compress at
J={42,43}. Discard all blocks that use any class in 41 through 45;
all outer and branching classes already avoid that window. By the
adjacent-contraction criterion no surviving triple is bad. This also
distinguishes the local weighted witnesses from the fractional question
in fracHalf.py, which requires one weight vector to work against all J.

## The weighted bound with one narrow center

For a narrow center using directions 0,1, ROUND5 splits the remaining
points into ordered groups R,B with internal forward labels [2,K-2]
and [3,K-1] respectively, and R→B labels [2,K-1]. This continues to
hold on expanding every other center and retaining one point of the
narrow cluster. Within the expanded R-group each point has the same
ray of direction K to that representative, and within B it has K+1.

There is a useful relaxation: extend every ray set to a maximal sparse
word containing the compulsory ray. Join candidate words within a group
if a permissible internal label separates them in either order; across
groups require a *forward* permissible label from R to B. Actual
points form a clique. The relaxed graph ignores the triangles of the
remaining points. `python narrow_words.py 7 9 11 13 15` gives UNSAT at
targets 7,13,25,49,97 respectively. These are exhaustive solver
verdicts for this necessary condition; they prove the one-narrow-center
substitution bound at those K, with any number of other centers. At
K=5 the previously known full discrete bound applies. Dependencies:
python-sat and the s3 helpers maxsets.py, cliques.py and mycard.py.

The general conjecture for this graph is clique number ≤3·2^((K-5)/2).
The following hand proof establishes it. Shift the labels back to the
original interval [2,K-1]. Let P consist of the vertices in R with a
positive ray at label 2 (a positive entry of the extending word also
works in the relaxation).

1. Every pair in P separates internally at a label in [4,K-2].
   In fact both words have a positive 2, so neither has a negative
   2 or 3. The R internal range already excludes K-1.
   Pairing this interval gives |P| ≤ 2^((K-5)/2).
2. Every pair in (R minus P) union B separates in [3,K-1].
   Within B this is its internal range. Within R minus P neither
   endpoint can supply a positive 2. Across the two groups a
   positive entry must come from R and again cannot be 2.
   Pairing gives |(R minus P) union B| ≤ 2^((K-3)/2).

These disjoint counts sum to 3·2^((K-5)/2). The capacity of the
narrow cluster adds at most 2^((K-3)/2), giving exactly the H1
bound for **any number of centers if one center is narrow**. For K=5
the first interval is empty and its capacity is one. A center with
only one ray is covered directly by the argument in ROUND5. The
three-center configuration with angles 1,1,K-2, filled to capacity,
attains equality. Together with the earlier per-center estimate, this
also gives a **hand proof for every configuration on at most five
centers**, since five non-narrow centers each have weight ≤2^((K-5)/2).

Two further cases need no enumeration. A non-narrow center with only
two ray directions has capacity at most 2^((K-5)/2). Each of the two
neighbor groups sees a constant ray to the center, excludes three
consecutive internal classes, and has size ≤2^((K-3)/2). Finally,
suppose every ray at a non-narrow center lies in a *directed* window
of three ticks. Retain one point at that center, rotate its rays to
[0,2] and cut at zero. It comes first. Every other forward label
differs by at least two from the ray to its lower endpoint, hence can
never be 1. The remaining points inject into (K-1)/2 bits, using
adjacent pairs covering the complement of class 1. Adding back the
center capacity gives the same bound.

A useful further reduction is to
prime skeletons: if a proper nontrivial subset has constant directions
to each outside point, contract it to one center. Every filled
configuration on the original skeleton is also a filling on this
smaller quotient. Thus the maximum substitution capacity cannot
decrease upon such a contraction. A minimum-center weighted
counterexample must be prime and have at least six centers.

**Next structural case.** At six centers a counterexample must have
at least five weights equal to 2^((K-5)/2); four such weights and two
half as large already sum to the target. For a star with s distinct
occupied classes, o odd gaps and u gaps of length one, its deficit
m-r equals (o-1)/2+s-u. This is just the gap formula in ROUND5.
Consequently a remaining star of deficit two has four consecutive
classes, or an adjacent pair plus one singleton with both other gaps
even. To see this, s-u counts runs unless the entire circle is
occupied. For deficit two there can be at most two runs. Two runs
force o=1 and u≤1, hence at most three marks. One run forces o=3,
hence at most four marks. The fully occupied case has deficit m
and occurs at deficit two only for K=5, already settled. A star on
at most two classes or on three consecutive classes is covered above
(consecutive occupied classes have a consistent directed lift).
**Six centers (proved by finite enumeration for all K).** Apply the
global gap reduction to a hypothetical six-center violation; it still
violates at odd K≤45. If any of the cases proved above occurs, the
violation is impossible. Otherwise five centers have one of the
following signed ray sets modulo 2K:

* four consecutive directed ticks;
* a directed pair a,a+1 and an isolated ray at a+d or a+d+K,
  for odd d between 3 and K-2 inclusive (the other two gaps are even).

Distinct templates at two centers must meet after taking the antipode
of one: their joining edge witnesses this requirement. Enumerate
5-cliques in this separation graph after rotating one pair to 0,1.
For each template in the clique choose a ray towards the sixth center.
The five chosen rays, after a common half-turn, occur at the sixth
center and so must avoid pairwise distances K-1 and K. Repetitions
are allowed. `python six_centers.py` exhausts all 51295 rooted
5-cliques at odd K=5,...,45. **None admits even this sparse choice of
five rays.** A separate backtrack assigning actual pair directions and
checking triangle angle sums gave the same 51295 candidates; each
five-set was realizable and none extended to six. The archived checker
uses only the simpler sparsity obstruction and the standard library.

Consequently W≤5·2^(m-2) on all six-center substitutions, uniformly in
K. More generally, **any configuration of at least six centers has
at most four centers of weight ≥2^(m-2)**: otherwise keep five such
centers and one more. Removing centers only enlarges the allowable
internal line set, so the six retained weights already exceed the
six-center bound. This is a restriction on arbitrarily large
configurations. It does not cap the sum of all their smaller weights.
At seven centers a violation now requires exactly four weights
2^(m-2) and at least two further weights 2^(m-3), once configurations
with a narrow center have been disposed of. One next step is to
classify which smaller stars can coexist with four saturated stars.

**Other checks.** K=13, N=81 remains unresolved. `orbit_cegar.py`
adds all rotations and reflections of saved unrealizable word cores
and counts occupied colors in a greedy graph coloring. With the
existing stored data it reproduced UNSAT at (9,21) and (11,41) and
SAT at (11,40). At (13,81) it loaded 15548 orbit clauses and 101
color classes. The first outer query still had no answer after over
three CPU hours and was stopped. No K=13 core or upper bound resulted.
Reproduce in s3 with `python orbit_cegar.py 13 81 orbit_13_81.txt`.
The reusable helper files for this probe and narrow_words.py are in
the [previous research archive](https://gist.github.com/SeanHiseman/285e10e8d7a0c6bf62909bc1f3281b73).
