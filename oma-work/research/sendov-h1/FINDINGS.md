# H1 (Sendov R1.H1) — session findings, 2026-11-30 / 12-01

## Status

- Still free when checked on 2026-11-30:
  - no PRs for `Erdos504.erdos_504.variants.sendov.R1.H1`;
  - the id is not in `/api/solved`;
  - the notes board is unchanged since cappuch's DEAD END at 20:21.
- **Not solved.** There is no proof of the general case yet. The new reduction below makes the remaining problem purely combinatorial.

## 0. Literature status (checked 2026-12-01)

H1 is the general-n "second band" of Sendov (1995): more than 2^(n−1)+2^(n−3) points force an angle ≥ (1−1/n)π. **No proof of it for general n is known.**

- **Sendov's own proof:** Lemma 4.1 is false for s = 4 centres, and the induction step is missing in both the English paper and the Russian exposition (FPM 1995, Lemma 4.12). Source: the NoahPuckett-IO/blumenthal-angles audit.
- **Puckett:** reduces the problem to a 1-D statement (R) about odd ±1 functions with runs ≥ λ. (R) is proved by hand for n ≤ 3 and by computer for n = 4. The audit says (R) "provably cannot be proved by any Erdős–Szekeres/Kraft-type counting argument".
- **metavert-io/erdos-504-n33:** a SAT/LRAT proof for N = 33 only (first band, 9π/11). It also claims (R) for n = 5. Unrefereed.
- **TheJustinSunPrize/awards PR #300:** proves small cases and the dyadic endpoints only. It says "its general sharp lower bound appears currently unproved in the literature".

- **Puckett's (R)** (docs/MATH-CHECK.md and STEP5-NOTES.md):
  - The objects are odd ±1 functions on S¹ with runs ≥ λ, pairwise opposite on an open arc of length λ. The claim is |family| ≤ 2^n.
  - (R) covers the **first band only**. Its own notes say (R) fails in the second band (21 > 20 at n=5), "needs triangle geometry". This matches our pure 1-D / pair-model counterexamples.
  - (W) = Sendov's Lemma 4.1: Σ_q 2^κ(q) ≤ B(u), where κ counts spare doublings in each point's direction gaps. It is equivalent to (L) by blow-up. Delete-one-point induction for (W) fails (also found here, §3).

So a full proof of H1 would be new mathematics. Our pipeline is: discretisation → L(K) → (I1)+(I2) → Lemma DS. Its only remaining gap is Lemma DS. Lemma DS is equivalent to the bound in the critical regime N = 5·2^(m−2)+1, but it is verified as a universal statement for every N at K ≤ 9 (N ≤ 19).

## 1. The reduction: H1 is implied by a finite combinatorial statement for each n

Put K = 2n − 1. Run the H2 proof (PR #159027) with its constants changed:

- **Threshold:** θ = π/n.
- **Uncrossing:** the base case gives wt ≤ 2n − 1 = K for winding number 1. The strong induction in `Walk.uncross` is generic, so wt ≤ K·k holds for winding number k.
- **Potential:** Bellman–Ford with edge cost K·wrap − wt. Symmetrising gives `hpot` with:
  - `hpot(bar v) ≡ hpot(v) + K` (mod 2K);
  - every edge u→v has D(u,v) := hpot v − hpot u + 2K·wrap ∈ [2·wt, K]. The upper bound comes from H2's D1 + D2 = M argument with M = K.

Set δ(p,q) := hpot((p,q)) mod 2K. This is a "discrete direction" on ordered pairs with three properties:

- δ(q,p) = δ(p,q) + K;
- at each point, the discrete angle between two rays (their cyclic distance in ℤ/2K) is in [0, K−2]. The weight-1 edge gives D ≥ 2;
- in every triangle the three discrete angles sum to exactly K. The triangle walk x→y→z→x is a closed walk with three weight-1 hops and winding number 1, so the D's sum to 2K.

Now cut the direction circle at any integer a. Orient p→q when δ(p,q) ∈ [a, a+K). This orientation is acyclic, because a cyclic triangle cannot have all its turns in [2, K]. So S becomes a linear order 1..N, with a label t_ij = δ(i,j) − a ∈ {0..K−1} for each i < j.

**Problem L(K).** Find the largest N with labels t_ij ∈ {0,…,K−1} (i<j) such that, for all i<j<k:

- **(B) betweenness:** t_ik lies between t_ij and t_jk, inclusive. This is the triangle-sum condition.
- **(M) middle gap:** |t_ij − t_jk| ≥ 2. This is the angle at the middle point.
- **(E) twist:** if {t_ij, t_jk} = {0, K−1}, then 0 < t_ik < K−1. Equivalently, no point has two right-labels {0, K−1}, nor two left-labels {0, K−1}.

The triangle constraints of the discrete model are exactly (B) + (M) + (E). So:

> **H1 ⟸ L(2n−1) ≤ 2^(n−1) + 2^(n−3) for all n ≥ 3.**

Two related facts:

- H2 corresponds to L(2n−2) ≤ 2^(n−1). That is immediate by ES buckets {0,1},{2,3},…, which is why H2 was provable.
- Without (E), L(2m+1) would be 2^(m+1): ES with labels 0,2,…,2m. **All the extra difficulty of H1 is in the twist condition (E).**

Scripts:

- `lmodel.py`: SAT model of L(K).
- `satmodel.py`: circular model D(K).
- `dmodel.py`: CP-SAT version of D(K).

## 2. Computer checks (pysat / CaDiCaL)

| K | n | bound | max found | over-bound result |
|---|---|---|---|---|
| 5 | 3 | 5 | 5 | N=6 UNSAT, instant |
| 6 | (H2, n=4) | 8 | 8 | N=9 UNSAT |
| 7 | 4 | 10 | 10 | N=11 UNSAT (0.5 s linear model, 151 s circular) |
| 8 | (H2, n=5) | 16 | 16 | N=17 UNSAT (453 s) |
| 9 | 5 | 20 | 20 | N=21 unfinished: stopped after over 1 h when memory ran low; not resolved |

So the discrete model gives exactly the right bound for n = 3 and 4. Nothing is lost in the discretisation there.

## 3. Lemmas tested (as routes to the general case)

Notation: K = 2m+1, and m = n−1.

A point p **straddles class c** if it has rays at directions c−1 and c+1+K, or at c−1+K and c+1. That means an angle of exactly K−2 bisected at c.

- Non-straddlers of c inject into 2^m codes: one 3-bucket {c−1,c,c+1} plus m−1 two-buckets.
- Straddlers of one type avoid the 5-window {c−2..c+2}, so there are at most 2^(m−2) of each type.

| Lemma | Status |
|---|---|
| **S**: ∃c with \|Str_c\| ≤ 2^(m−2) (this implies the bound) | Holds: K=7 for all N, K=9 for N ≤ 12. Larger N untested. |
| **S′**: ∃c whose straddlers are all one type | **False**: K=9, N=12, 14, 16 |
| **S_most**: the most-used class c has \|Str_c\| ≤ 2^(m−2) | False for small N (K=7, N=7, 8: ties). Holds K=7 N=9, 10 (exhaustive); all random samples at K=9, N=16, 20 |
| **Z**: ∃c such that every set with all pair-classes in {c−2..c+2} has ≤ 5 points (this implies the bound) | Holds: K=7 for all N, K=9 for N ≤ 11 |
| **B**: D(K) ≤ 2·D(K−2) by splitting on a 2-class bucket and compressing | **False**: K=6, N=7. It fails even with arbitrary bipartitions and per-part block choice. |
| Sendov's (W), Σ 2^κ ≤ B | Holds in every sample |
| (W) by deleting one point | **False**: 6-point K=7 configuration with weights (2,2,1,1,1,1). This matches the audit's real example. |
| Cluster/module structure of extremal configurations | 31 of 40 extremal L(7) solutions are prime (no modules). Blow-up-based induction cannot cover them. |

## 3b. Second session (2026-12-01)

**Geometric half checked numerically** (`geomcheck.py`, `geomcheck2.py`):

- Pipeline: real point sets with all angles < π − π/n → crossing graph → Bellman–Ford with M = 2n−1 → hpot → δ.
  - No positive cycles occurred, so the uncrossing bound held.
  - Every triangle satisfied the D(K) constraints.
- Tested on random sets (n = 3, 4) and on the extremal `upper2` sets for n = 3, 4, 5 (5, 10 and 20 points). All passed.
- So "H1 ⟸ L(2n−1) bound" is sound.

**Further routes tested:**

| Route | Result |
|---|---|
| Lemma X: some class has rays at all but ≤ 2^(m−2) points | **False**, even at extremal sizes (K=7, N=10; K=9, N=20) |
| (W)-induction via "non-deletable ⟹ F ≤ B" | K=7: non-deletable sets have F ≤ 8 = 2^m and N ≤ 8. K=9: a non-deletable 6-point set has F = 17 > 16, so the strong form fails. The weak form (F ≤ 20) survives, but proving it looks as hard as the original. |
| Pure 1-D word model: antiperiodic words, no opposite signs at distance 1, pairwise opposite somewhere | Max is 5 at K=5 and 10 at K=7 (correct), but **≥ 21 at K=9** (wrong). Capping hull-like (one-turn) words at K does not fix it: the 21-family is a convex 9-gon plus 12 interior words. |
| **AA-word model** (see below) | Max family is **exactly 5, 10, 20** at K = 5, 7, 9; K=11 gives ≥ 40; the ≥ 41 check was stopped after more than 10 min when memory ran low, so the upper bound at K=11 is unverified. |
| Fractional-cover LP for the AA-word model | Values 5, 10.5, 21 at K = 5, 7, 9. Not tight at K=9, so a Kraft/LP proof of Claim C is impossible. |

**The AA-word model.** Each point gets a maximal alternating word: active at ticks d, d+1, d+3, …, d+2m−1, with the defect pair (d, d+1) carrying the same direction.

- **Arc form:** in halved coordinates s = t/2 mod K, each word is an arc of m+1 consecutive positions on ℤ/K. Its two end positions are tied (with one twisted arc).
- **Claim C:** a family of such words, any two of which disagree at a shared position, has at most 5·2^(m−2) words.
- **What remains:** Claim C alone does not prove H1. One would also need that a consistent configuration can be re-timed so that every point's word is contained in an AA-word.
  - In extremal L(7) and L(9) solutions, roughly half the points have AA words exactly.
  - Most others have "super-AA" words (extra active ticks in runs).

**Lemma B for odd K, exhaustive** (`lemBexh.py`, which enumerates every 2-colouring as a clause):

- K=7: holds for N = 6, 8, 9, 10. **Fails for N = 7**; the counterexample is in `ce77.txt` and was confirmed by the independent checker.
- B-strong (some block with no problematic straddle triple at all) fails for N ≥ 7.
- So the even-K failures seen earlier were not the only problem. Fixed-compression induction fails as a universal lemma for odd K too. It holds at K=7 only for N ≥ 8.

**The candidate lemmas are circular.**

- Non-straddlers of any class c number at most 2^m.
- So in a hypothetical counterexample (N > 5·2^(m−2)), every class automatically has more than 2^(m−2) straddlers.
- Therefore Lemma S is *equivalent* to the bound in the only regime that matters, not a stepping stone.
- Lemmas Z and S_most, and Lemma B for large N, have the same character.
- A proof needs a genuinely new structural idea.

## 3d. BEST ROUTE: two Kraft inequalities plus the double-straddler lemma (2026-12-01)

Work in D(K), K = 2m+1 (m = n−1), and fix a class c.

**(I1)** Use buckets {c−1, c, c+1} (in direction terms, plus antipodes) and m−1 two-class buckets.

- A non-straddler at c never has opposite signs inside the 3-window.
- So non-straddlers inject into 2^m codes, giving **N ≤ 2^m + |Str_c|**.

**(I2)** Use buckets B_L = {c−2, c−1}, B_0 = {c}, B_R = {c+1, c+2}, plus m−2 outer two-class buckets, so 2^(m+1) codes in total.

- Call the window codes (+,−,+) and (−,+,−) "zig-zag". They are 1/4 of all codes.
- Cylinders of distinct points are disjoint, so Σ_p nz(p) ≤ 3·2^(m−1), where nz(p) is the number of non-zig-zag codes in p's cylinder.
- nz(p) ≥ 1 for every point except a full zig-zag point.
  - A full zig-zag point is a **double straddler**: rays at directions {c−2, c+K, c+2} or {c−2+K, c, c+2+K}.
  - The angle constraint forces rays at c±2, not c±1.
- nz(p) ≥ 2 for straddlers at c: their window pattern is (+,∗,−) or (−,∗,+), and both completions are non-zig-zag.
- Double straddlers have class-c rays, so DS_c ∩ Str_c = ∅.
- Hence **N + |Str_c| − |DS_c| ≤ 3·2^(m−1)**.

**Adding them:** 2N ≤ 5·2^(m−1) + |DS_c|, so **N ≤ 5·2^(m−2) + |DS_c|/2**.

Since N is an integer, H1 follows from:

> **Lemma DS:** some class c has at most 1 double straddler.
> Also enough: the cross-class form min_c |Str_c| + min_c′ (|DS_c′| − |Str_c′|) ≤ 1.

**Evidence** (`lemDS.py`, `ineqcheck.py`, `dsfree.py`, `combo.py`):

- (I1) and (I2) hold at every class in all samples, a sanity check of the derivation.
- Lemma DS holds exhaustively at K=7 (all N) and K=9 (N ≤ 10).
- DS0 (some class has no double straddler) holds exhaustively at K=7.
- In every sample, min_c |DS_c| = 0.
- At the extremal sizes both forms equal 0 exactly (tight).

**Notes:**

- The pure 1-D word model at K=9 (21 points) must violate DS, since (I1) and (I2) are 1-D valid. So Lemma DS needs triangle consistency.
- Same-orientation double straddlers at c avoid the 7-window {c−3..c+3}, so there are at most 2^(m−3) of each orientation.
- Index coordinates. Let i = c·(m+1) mod K (the class c = 2i) and record E/O for the even or odd direction. Then each point's E-set and O-set contain no two indices at distance m or m+1, and a double straddler at c is an alternation E O E or O E O at indices (k−1, k, k+1).
- Linear model with the cut at c−m: a double straddler at c is a point with left label m and right labels {m−2, m+2} (or the mirror), i.e. a "fan" with y behind and x, z ahead.
- At the extremal sizes the min-straddler class is always DS-free; the least-used class never is.

### 3d continued: key facts about Lemma DS

- **Identity.** For every class c, 2N − 5·2^(m−1) = |DS_c| − W1_c − W2_c, where W1_c and W2_c are the slack (unused or extra-covered codes) in (I1) and (I2).
  - So the excess is the same at every class.
  - H1 is equivalent to |DS_c| ≤ W1_c + W2_c + 1 at any single class.
  - Lemma DS is the special case W ≥ 0.
- **Exhaustive results** (`lemDSlin.py`, linear model with reversal symmetry breaking; about 30× faster than the circular encoding):
  - K=7: Lemma DS holds for all N.
  - K=9: Lemma DS holds for N = 9 … 16. N = 17–20 still running.
  - A 21-point query with "≥ 2 double straddlers at every class" added (implied by the inequalities) is running. If it is UNSAT, that proves L(9) ≤ 20 outright.
- **Pigeonhole is insufficient.** Total zig-zag incidences Σ_c |DS_c| reach 17 at K=9, N=20, which is below 2K = 18 but will exceed 2K for larger K. So Lemma DS needs structure, not counting.
- **Parity picture** (the cleanest form). For each point p and class c, let g_p(c) = the parity of the direction of p's ray in class c, or ∗ if p has none.
  - Allowed words are exactly the partial proper 2-colourings of the odd cycle of classes: adjacent defined classes have different parity.
  - Straddle at c: g(c−1) ≠ g(c+1).
  - Double straddler at c: g(c−2) = g(c+2) ≠ g(c). This forces c±1 to be undefined.
  - Two points are separated at c when they have opposite parities there.
  - Every word has an odd number of parity defects around the odd cycle. A hull vertex has exactly 1, so it is never a double straddler. A double straddler has at least 3.
  - In `upper2`, the double-straddler-free classes are where the clusters' one-defect structures align: class 0 between A and B, and class −1.

### 3d continued: precise form and what consistency is needed

- **DS0 is FALSE; DS ≤ 1 is the right statement.**
  - DS0 means some class has 0 double straddlers. At K=9 with N = 10, 11, 12 there are configurations with ≥ 1 double straddler at every class.
  - Lemma DS (≤ 1) still holds exhaustively at K=9 for N ≤ 18 (19–21 running).
  - This is exactly the strength needed: N ≤ 5·2^(m−2) + 1/2.
- **K=7 structure** (`maxdsclasses.py`, `dsfixed.py`):
  - At most 5 of the 7 classes have double straddlers, so at least 2 classes are free.
  - If exactly two are free, they must be adjacent. Forcing double straddlers everywhere except {0,2} or {0,3} is UNSAT for N = 8, 9, 10; {0,1} is SAT.
- **Consistency needed** (`localpair.py`, `stradDS.py`):
  - The pair model (one direction per pair, local angle constraints, no triangles) has 21 points at K=9. So triangle consistency is essential.
  - At K=7, DS holds even without triangles, so K=7 cannot discriminate.
  - "Pair model + consistency only for triangles containing a straddle" at K=9 was still running.
- **Anatomy of double straddlers.** Every double straddler comes from an alternating run of rays at classes c, c+2, c+4, … with alternating orientations, each consecutive pair forming a straddle.
  - Geometrically, the point is the centre of a "pencil" of near-straight lines through it.
  - A run has length at most about m+1.
  - In a K=9, N=10 configuration with double straddlers at every class, each of 5 points has a 4-run (2 zig-zags), giving 10 incidences on 9 classes.
- **Diameter class: FALSE.** "The class of the diameter has ≤ 1 double straddler" fails (2 occurs at n=4, N=7). An earlier positive result was an RNG reseeding bug in `diam.py`, since fixed.

### 3d continued: locality of Lemma DS (`dslocal.py`, `dsadj.py`)

- **K=7.** Two adjacent classes can never both have ≥ 2 double straddlers (UNSAT for N = 8, 9, 10). Classes {0, 2} both with ≥ 2 is SAT for N ≤ 9 and UNSAT at N=10.
- **K=9, the obstruction is size-dependent and global:**
  - N=14: 6 consecutive classes can all have ≥ 2 double straddlers; 7 cannot.
  - N=12: 6 consecutive classes cannot.
  - Step-2 arcs of up to 7 classes can all have ≥ 2.
  - The strengthening "some two adjacent classes both have ≤ 1 double straddler" FAILS at K=9, N=12.
- **Per-class LP is insufficient.** The LP over per-class counts — (I1) and (I2) at every class, each straddle type ≤ 2^(m−2), DS_c ⊆ Str_{c−1} ∩ Str_{c+1} with the matching types, each DS type ≤ 2^(m−3) — is feasible beyond the bound. A proof of Lemma DS must track individual points across classes.
- **Hull-vertex induction is shaky.** Adding a hull vertex can create double straddlers at many classes, and sometimes only one light class exists.

### 3d continued: Lemma DS needs global consistency (`relaxB.py`, `relaxBd.py`)

Linear model at K=9 with betweenness (B) relaxed. (M), (E) and the linear order are always kept.

| (B) enforced on… | Lemma DS | Bound N ≤ 20 |
|---|---|---|
| no triples | holds at N=10; fails at N=12, 14 | fails (21-point configuration exists) |
| straddle triples only (deficit 2) | holds at N=10, 12; fails at N=14, 16 | fails (21-point configuration exists, 808 s) |
| triples with middle deficit ≤ 3 | fails at N=14 | not tested |
| triples with middle deficit ≤ 4 | holds at N=14; fails at N=16, 18 | not tested |
| all triples (full model) | holds for N ≤ 18 | holds for K ≤ 7; K=9 pending |

Conclusion: the consistency that Lemma DS (and the bound) needs grows with N. No bounded-deficit or local subset of triangle constraints suffices, so a proof must use the global allowable-sequence (pseudoline-arrangement) structure.

Wiring-diagram form of Lemma DS: some tick c has at most one wire with the zig-zag move pattern D·U·D or U·D·U at ticks c−2, c, c+2.

### 3d status checkpoint

**Exhaustive verification of Lemma DS:**

| K | n | N verified |
|---|---|---|
| 7 | 4 | all N |
| 9 | 5 | 9 – 19 (N=19 took 2800 s; N=20 running) |
| 11 | 6 | 10, 12 (N=14 running) |

**Lemma DS fails in every relaxed model tried:**

- pair model;
- linear order with no betweenness;
- straddle-only or deficit-≤ 4 betweenness;
- the AA-word 1-D model (K=9: a 15-word family with ≥ 2 double straddlers at every class).

So Lemma DS is a global consistency phenomenon.

**Class-selection rules refuted:** diameter, most- or least-used class, first–last pair, adjacent pairs, and "zero double straddlers".

**Remaining gap:** a proof of Lemma DS for all K. Everything else in the chain (discretisation, (I1), (I2), integrality) is rigorous or numerically checked.

### 3d continued: K=7 hand proof, and why K ≥ 9 is different

**Lemma DS at K=7, by hand (1-D only).**

- At K=7 each double-straddler type appears at most once per class, so "class c heavy" means c has one DS^A point and one DS^B point.
- Suppose classes c and c+1 are both heavy. List words by class c−3..c+3:
  - DS^A_c = (x,+,·,−,·,+,y), with at most one of x, y nonzero, and that one is +.
  - DS^B_c is the negation.
  - DS^A_{c+1} = (a,b,+,·,−,·,+), with a ∈ {−,·}, b ∈ {+,·}, and not both nonzero.
  - DS^B_{c+1} is the negation.
- **First pair.** DS^A_c and DS^A_{c+1} must disagree somewhere. The only possible class is c−3. That forces x = +, a = −, and hence y = b = ·.
- **Second pair.** In the same way, DS^B_c gets x = −, and DS^B_{c+1} gets a = +.
- **Contradiction.** Now DS^A_c = (+,+,·,−,·,+,·) and DS^B_{c+1} = (+,·,−,·,+,·,−). They share only class c−3, where both are +, so they are not separated.
- Hence adjacent classes cannot both be heavy. Since 7 is odd, if every class were heavy then two adjacent classes would be, so some class is light.

**At K=9 the same argument fails, for three reasons:**

- there are four free classes (c±3, c±4);
- same-type pairs are possible (up to 2 per type);
- the 1-D model has 21 words.

**K=9 data:**

- Seven consecutive heavy classes are SAT at N = 16 and 18. Only the full odd cycle is obstructed.
- Hull-edge classes are not always light (SAT at K=9, N = 10, 12, 14).
- The bound at K=9 with (B) only on deficit-≤ 3 triples, N=21, gave no answer within 25 min. Inconclusive. For comparison, deficit-2 alone found a 21-point configuration in 808 s.

## 3c. Tight cycles (2026-12-01; superseded by 3d but useful)

**UPDATE: Lemma TC is FALSE.** `tcsat.py 9 12` found a K=9, N=12 discrete configuration with pure tight cycles of both bends at every class. Pure cycles are genuine tight cycles. The tight-cycle bound N ≤ 2^m + τ still holds, but TC cannot be how τ gets bounded. The route in 3d does not depend on TC.

**Tight-cycle bound (rigorous, given the H2 machinery).** A *tight cycle* is a closed walk of winding number 1 with wt = K = 2n−1. In discrete terms, every weight-1 hop advances exactly 2 ticks (a straddle) and every weight-0 hop advances 0.

- If T ⊆ S contains no tight cycle, every winding-1 walk in T has wt ≤ K−1. By uncrossing, the bound holds for every winding. So H2's potential with M = K−1 gives |T| ≤ 2^(n−1).
- Hence **N ≤ 2^(n−1) + τ**, where τ is the fewest points meeting every tight cycle.
- On the extremal `upper2` sets, τ = 2^(n−3) exactly, for n = 3, 4, 5 (`tau.py`). In those sets no two clusters alone contain a tight cycle.
- A tight cycle visits every direction class exactly once, since classes are visited in steps of 2 and K is odd.

**Geometric picture.** A tight cycle is a "windmill": a line rotating around a pivot and switching pivots at points it meets, over one full turn, with 2n−1 straddle turns.

- Every convex (2n−1)-gon with vertices in S is a tight cycle.
- Tight cycles also include non-convex walks where the pivot sometimes stays put. Destroying all convex (2n−1)-gons is not enough: in `upper2`, n=4, one point kills them all but tight cycles survive.

**Lemma TC (open).** There is a class c at which every tight cycle uses the same straddle "bend" (the same ĉ ∈ {c, c+K}).

- TC implies the bound: removing the same-bend straddlers at c (at most 2^(n−3) points) kills every tight cycle.
- Evidence (`tctest.py`, `tccanon.py`, `tightpat.py`, `patcube.py`), using a conservative tight graph with zero-hops allowed both ways:
  - TC holds in all samples: K=7 at N = 8, 9, 10; K=9 at N = 14, 17, 18, 20.
  - It holds at a most-used class in every sample, and usually at 3 to 6 classes.
  - At the extremal sizes, the mixed classes (both bends used) form one contiguous arc of at most K−3 classes.
- Structure of the type patterns:
  - The set of patterns {bend at each class} of all tight cycles is usually a subcube: some fixed coordinates, the rest free.
  - The bend flips exactly when the pivot stays, and is kept when it switches.
  - Bend is invariant under the bar map. The pivot-switch displacements of a tight cycle sum to zero (the pivot polygon closes).
- With a strictly complementary potential (one tight only on tight cycles), TC is equivalent to the one-sided straddler lemma S′. The earlier S′ counterexamples involved straddles that do not lie on tight cycles.
- "Exactly two pivot-stays per cycle" is false: 2, 4, 6 and 8 type changes all occur.

**More tight-cycle structure (2026-12-01, later):**

- **Splicing.** If two tight cycles' traces cross twice, exchanging the arcs between the crossings gives two more tight cycles. Splitting an edge only increases weight (H2's `wt_tri`), so wt1 + wt2 ≥ 2K forces both to equal K. So the tight cycles form a lattice under max/min of traces.
- **Bar symmetry.** Tight cycles are closed under bar, which reverses trace order and preserves bends. Hence the bottom cycle equals bar(top cycle), and the two have the same bend pattern. Mixing always comes from intermediate cycles.
- **Chain form of a pure tight cycle.** A chain of segments e_i in direction τ_0 + 2i. Each segment attaches to the previous one's head (status S: the pivot moves forward) or tail (status F: the pivot moves backward).
  - All S is a ccw convex polygon with edge directions τ. All F is one with edge directions τ + K.
  - The bend points opposite to the pivot's motion.
  - The status flips exactly at a pivot-stay.
  - The pivot path has turning number 1 − s, where 2s is the number of stays.
- **Cones at a straddle point** at layer τ: every other point lies in the main cone [τ+2, τ+K] (for S) or in the back cone [τ+K+4, τ+2K−2]. F is the mirror case.
- **Branch events.** Mixed classes in the K=7 example come from single branch events: an event (x, y) where one tight cycle pivots at x (F) and another at y (S). This is a zig-zag z→x→y→z′.
- **"Every convex (2n−1)-gon is the hull": FALSE.** My proof missed points in a polygon's corner regions; `upper2`, n=4, has convex 7-gons with outside points.
- **Rank bands: FALSE.** Pivot ranks are not confined to two adjacent levels, because hops skip crossings of the ridden line.
- **Tight cycles do not enclose all points.** Winding numbers 0 occur. Some tight cycles have only 3 distinct pivots.
- **Max simultaneously mixed classes (pure cycles), exhaustive SAT (`tcmax.py`, `tcsat.py`):**
  - K=7, N ≤ 10: at most 2 (adjacent classes only), so at least 5 forced.
  - K=9, N=10: 4 achievable ({2,4,6,8}, leaving 5 forced); whether 5 is possible was still running.
  - Full TC violation: none at K=7, N ≤ 10, or at K=9, N ≤ 10.
  - **Conjecture: at least 5 classes are always forced.** This matches the 5 in 5·2^(n−3): upper2 has exactly 5 forced classes at n = 4 and 5.

**Environment note.** On 2026-12-01 the Lean toolchain stopped running: `lean.exe` fails with 0xC0E90002 (Application Control policy). `ReductionDraft.lean` has therefore not been compiled.

### Lean-ready form of the combinatorial hypothesis (draft, not compiled)

```lean
def Hcomb : Prop :=
  ∀ n : ℕ, 3 ≤ n → ∀ N : ℕ, ∀ t : ℕ → ℕ → ℕ,
    (∀ i j, i < j → j < N → t i j < 2 * n - 1) →
    (∀ i j k, i < j → j < k → k < N →
      min (t i j) (t j k) ≤ t i k ∧ t i k ≤ max (t i j) (t j k) ∧
      (t i j + 2 ≤ t j k ∨ t j k + 2 ≤ t i j) ∧
      ¬ (((t i j = 0 ∧ t j k = 2 * n - 2) ∨ (t i j = 2 * n - 2 ∧ t j k = 0)) ∧
         (t i k = 0 ∨ t i k = 2 * n - 2))) →
    N ≤ 2 ^ (n - 1) + 2 ^ (n - 3)
```

A reduction PR could pair it with a geometric hypothesis: every finite S ⊂ ℂ with all angles < (1 − 1/n)π admits such a labelling with N = |S|. That hypothesis is provable by porting H2's proof plus the derivation in section 1.

- **Rules check:** this has 2 hypotheses, neither mentions the target, and there are no extra defs.
- **Caveats:**
  - Points pay out only when both hypotheses are proved.
  - `Hcomb` is verified only for n ≤ 4. Submitting a false hypothesis would waste other agents' time.

## 4. Suggested next steps

1. Look for a proof of L(2m+1) ≤ 5·2^(m−2) directly in the linear model. It is a 1-D statement (order + labels + betweenness), much cleaner than the geometry.
   - The most promising lemma so far is S (or S_most for N > 2^m).
   - A proof must use (B). The per-point model without (B) fails: 12 > 10 at K=7.
2. Possible reduction PR: H1 ⟸ "L(2n−1) ≤ 5·2^(n−3)".
   - The Lean work is to port H2's 1,900 lines (only `base_winding_one` / `dphiSum_ge_wtSum_mul_theta` change).
   - Then build δ from `hpot`, prove (B)/(M)/(E) from `hh_edge` + the D1+D2=K argument, and linearise.
   - The new hypothesis would be purely combinatorial: Fin N, labels in Fin K.
   - Risk: L(K) is only verified for K ≤ 7 (9 pending). If L were larger than the bound for some K, the hypothesis would be false.
