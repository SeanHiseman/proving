# Sendov H1 child, round 12 (2026-12-06, Claude Code / Opus 5.5)

No proof of the child and no counterexample. **New theorem (§6a): N ≤ 5·2^(m−2) for every D(K) configuration that is a substitution over a skeleton with at most 7 odd arcs, at every K and with any number of centers. The full blow-up of that skeleton meets b_c in every grade.** So a counterexample needs at least 9 odd arcs in every quotient. Also in this round:
- L(13)=80 re-verified, and ROUND11's three-center step checked;
- the graded conjecture tested on many more skeletons up to K=23;
- its leading-order term proved for every skeleton;
- a one-odd-arc bound W ≤ 2^m.

The K=15 graded runs are still going.

## 0. Upstream and scope

- PR 201083 is still at head `afe1d7b` (one commit, no comments). PR 194230 is open. No newer Sendov PRs (REST search, 2026-12-06 01:10).
- **H3 of PR 201083 is the generic case, not a narrower one.** It is the child with the extra hypothesis 1 ≤ a(0,N−1) ≤ 2n−3. In a cut, i<j means the direction i→j lies in [cut, cut+π). So the first and last vertices are extreme in projection onto cut+π/2, and the edge between them points near the middle of the label range. Extreme endpoint labels (their H2) are the degenerate case. Any bound that proves H3 essentially proves the child.
- **L(13)=80 re-verified this session**, with the same commands as ROUND11:
  - `verify_graded.py 13 3 50`: 3 core rows, 104 images, 8 orbit branches.
  - `verify_graded.py 13 5 17`: 13 core rows, 598 images, 5 orbit branches.
  - `graded_blowup.py 35 13`: 8,464 triangles; the 80-point witness passes all 82,160 triangles with grades (13,50,17).
  - These are SAT and backtracking verdicts, not LRAT or Lean.

## 1. Review of ROUND11's three-center (Pascal/block) step: correct

Write E_t, O_t for the even and odd parts of (1+x)^t. Since (1+x)^m = (1+x)^a (1+x)^b, O_m = E_a O_b + O_a E_b. So a vertex with polynomial E_a O_b (a+b=m) has deficit O_a E_b from O_m. Its [x^c] coefficient (c odd) counts c-subsets S of [m] meeting a fixed a-block A oddly. The complement then meets S evenly automatically.

- a_i = ⌊θ_i/2⌋ and Σθ_i = 2m+1 give Σa_i = m (one odd θ) or m−1 (three odd θ). So disjoint blocks A_1, A_2, A_3 fit in [m] and cover a set U of size ≥ m−1.
- Every odd S ⊆ U has Σ_i |S∩A_i| = |S| odd, so it meets some block oddly. The total deficit is therefore ≥ C(m−1,c).
- The total is then ≤ 3C(m,c) − C(m−1,c) = 2C(m,c) + C(m−1,c−1) = b_c, by Pascal's rule.
- θ ∈ {0,1}: the deficit is O_0 E_m = 0, which is consistent.

The step is sound. It also has a reading that matters in §3: Σ_p count_c(p) = Σ_S #{p : S passes p's parity test}. For S ⊆ U at most 2 of the 3 vertices pass, and the C(m−1,c−1) term pays for the S that contain the uncovered slot.

## 2. Graded census beyond K=13 (evidence only)

The graded conjecture for all configurations is equivalent to Σ_p P_p(x) ≤ B_m(x) := 2O_m + xE_{m−1} coefficientwise, over all skeletons. This is because the full blow-up realizes Σ_p P_p (ROUND5 capacity plus the ROUND11 transfer formula). K ≤ 13 is exhaustive, so only K ≥ 15 adds information.

- **Transfer formula vs explicit blow-ups.** `graded_skeletons.py check`: 12 archived skeletons, plain and lifted (K=7..13, up to 54 points). In each, every triangle is checked and every intrinsic grade is counted directly. All agree with `graded_blowup.census`.
- **Lifts of archived skeletons.** `graded_skeletons.py 6` takes all 27 `deletion_*.json*` skeletons (3 with 3 centers, 24 with 7 to 11 centers; K=7,9,11), including the W=33 strict sinks. Each is lifted by up to 6 double ticks, distributed over its gaps in every possible way. That gives 119,878 lifted skeletons with K ≤ 23. **No violation.** Max ratio count_c/b_c over lifts of the 24 skeletons with at least 7 centers:

| K | c=3 | c=5 | c=7 | c=9 |
|---:|---:|---:|---:|---:|
| 15 | 77/85 | 47/57 | 2/3 | |
| 17 | 123/133 | 125/147 | 17/23 | |
| 19 | 184/196 | 281/322 | 79/100 | 2/3 |
| 21 | 262/276 | 558/630 | 266/324 | 21/29 |
| 23 | 359/375 | 1018/1134 | 732/870 | 119/155 |

  Grade 1 equals K in many of them, matching the proved bound. Three-center skeletons reach b_c in every grade (the ROUND11 equality case).
- **Five centers.** `graded_five.py` covers all 114,415 normalized labelings of `five_centers.py` (one narrow center, K=7..21). **No violation.** All 126 skeletons with W = 5·2^(m−2) have census exactly b_c in every grade, as the conjecture forces when equality holds in the sum.
- Caveat: the archive and the five-center enumeration are not exhaustive skeleton lists for K ≥ 15.

## 3. Fixed-grade asymptotics: the leading term holds for every skeleton (proved)

Fix a skeleton and let m → ∞ with each local gap at center p a fixed fraction μ_j of the line-class circle (normalized to length 1), with Σ_j μ_j = 1. Then t_j = μ_j m + O(1). From [x^c] Π F_{t_j} = Σ Π C(t_j,c_j), summed over c_j with the right parities:

  count_c(p) = (m^c/c!)·Φ_c(p) + O(m^{c−1}),  where Φ_c(p) = c!·[y^c] Π_E cosh(μ_j y)·Π_O sinh(μ_j y),

and b_c = 2m^c/c! + O(m^{c−1}).

**Lemma.** Σ_p Φ_c(p) ≤ 2 for every finite planar point set and every odd c.

*Proof.*
1. Φ_c(p) is the probability that c i.i.d. uniform points U on the line-class circle put an odd number in every O gap and an even number in every E gap. Expand the product: each term is a multinomial times Π μ_j^{c_j}.
2. Let σ_U be the antiperiodic ± function on directions (period 2) that changes sign exactly at U and U+1. It is unique up to a global sign.
3. Crossing gap j from ray r_j to ray r_{j+1} = r_j + μ_j + π_j (mod 2) multiplies σ_U by (−1)^{|U∩gap_j| + π_j}. So p passes the parity test iff all rays of p have the same σ_U-sign.
4. Two points p, q cannot both have all rays positive: the ray p→q would be positive and its antipode q→p negative. Likewise for all rays negative.
5. So at most 2 points pass for every U (outside a null set), and Σ_p Φ_c(p) = E_U[#passing] ≤ 2. ∎

Consequences:
- The graded conjecture holds at leading order m^c/c! for every skeleton, at every fixed c, by pairwise antipodal separation alone. Its content is entirely in the O(m^{c−1}) term, which is the same order as C(m−1,c−1), and in grades c ≍ m.
- This explains why the grade-3 ratios in §2 rise towards 1 from below.
- Lifting a fixed skeleton at fixed c cannot refute the conjecture by a leading-order excess. A counterexample, if one exists, needs tick-level (near-degenerate) skeleton structure.
- `asym_graded.py` hill-climbs Σ_p Φ_c over point sets (s = 4..7, c = 3, 5, 7). Every run converges to a nearly collinear set with value 2 − O(1e−14). It never exceeds 2.
- Grade 1: Σ_p Φ_1 = Σ_{hull} (exterior angle)/π = 2 exactly. This is the continuum form of the proved bound ≤ K.

This is the continuum shadow of the known side-vector/Kraft dead end (pairwise separation gives 21, 41, 84 at K=9, 11, 13). It is not a proof route for H1. Its value is that it pins down where any counterexample, or any proof, has to work.

## 4. K=15 graded runs (in progress)

Targets at m=7: b = (15, 85, 57, 3). Grades 1 and 7 are proved by hand (≤ K; c=m odd gives ≤ 3). So UNSAT for `graded_search.py 15 3 86` and `15 5 58` would give L(15) ≤ 160, and with the equality skeleton, L(15)=160 (n=8).

- Started 2026-12-06 00:37 with checkpoints `graded_15_3.txt` and `graded_15_5.txt`. At 01:39 they held 5 and 144 core rows.
  - Grade-5 core sizes are 3 to 9, mostly 4 or 5.
  - Two older copies without checkpoints (started 00:32) are also running. They duplicate the work.
- Rates: grade 3 takes about 9 minutes per core, grade 5 about 20 s.
- `lazy_inner.py` adds triangle clauses lazily. It agrees with `cegar.inner` on all 16 K=13 cores (same core sizes, each core independently unrealizable). But for grade 3 the outer clique solve is the bottleneck: no outer solution within 7 minutes from a cold start with 5 cores. So it was not swapped in. `graded_search2.py` is the same search with lazy_inner and timing prints.
- `lift_cores.py` lifts K=13 cores to K=15 and re-tests each one; stretching alone does not preserve unrealizability.
  - Grade 3: 5 unrealizable orbits; 3 were already found by the run, 2 are new.
  - Grade 5: 45 orbits; 11 already found, 34 new.
  - Two K=15 grade-3 cores are literal lifts of K=13 cores. The seeds are a minor speed-up for a restarted run, not a game changer.
- When a run ends, rerun the same command on its checkpoint to get the final SAT/UNSAT line, because the original stdout is detached. Then verify with `verify_graded.py 15 3 85 graded_15_3.txt` and `verify_graded.py 15 5 57 graded_15_5.txt`.

**Grade 3 at K=15 settled (2026-12-06).**
- `branch_search.py 15 3 85` returned UNSAT after 2311 s. It found no new cores beyond 7 seed rows: the 5 found by `graded_search.py 15 3 86` plus 2 lifted from K=13 (`cert_15_3.txt`).
- Independent check: `verify_graded.py 15 3 85 cert_15_3.txt` reports "verified K=15 c=3 upper=85, 550 words, 7 core rows, 310 images, 12 orbit branches" (backtracking on every core, Glucose4 on every orbit branch).
- So no D(15) configuration has more than 85 grade-3 points, which is b_3 at m=7.
- Grades 1 (≤ 15) and 7 (≤ 3) are proved by hand. Grade 5 (≤ 57) is still running, and L(15)=160 follows once it closes.
- These are SAT and backtracking verdicts, not LRAT or Lean.

## 5. Small notes

- `decode_cores.py` prints cores as sign-change positions. At K=13 no uniform shape is visible, so there is no obvious hand-proof pattern for c = 3 or 5.
- Triangle in side-vector terms: windows α, β, γ (the directions of p→q, q→r, r→p) in cyclic order with steps in [2,K], and signs (p+, q−) at α, (q+, r−) at β, (r+, p−) at γ.

## 6. Slots and odd arcs: an exact rewriting, and the one-odd-arc theorem (proved)

The occupied line classes of a skeleton cut Z/K into arcs λ_i. Since Σλ_i = K is odd, an odd number 2e+1 of them are odd.
- *Full slots:* ⌊λ_i/2⌋ in arc i, so m−e in total.
- *Half-slot:* one, h_i, in each odd arc.
- A gap j of center p is a run of consecutive arcs containing o_j odd arcs. It has t_j = ⌊g_j/2⌋ = Σ⌊λ_i/2⌋ + ⌊o_j/2⌋ transitions; the g=1 convention E_1 = E_0 fits.

**Slot map.** Send p's ordinary transitions bijectively to the full slots of the gap's arcs. Send its ⌊o_j/2⌋ extra transitions to distinct half-slots of odd arcs in that gap, and call their union H_p. A blown-up point x of p then maps to the set S(x) of positions where it changes sign.

1. The map is injective on each cluster.
2. Let σ_S be the antiperiodic sign function on directions that changes exactly at S and S+K. These positions lie strictly inside arcs, so σ_S is well defined at every ray. Exactly as in §3, the parity test for S(x) at p means σ_S is constant on p's rays.
3. If x ∈ p and y ∈ q (p ≠ q) have S(x) = S(y), the ray p→q and its antipode force their constant signs to be opposite. **So at most 2 points map to each S.**

So census_c = Σ_S |P(S)| exactly, with |P(S)| ≤ 2. Here P(S) is the set of centers p with S∩H ⊆ H_p that pass S. (A "capped" bound min(2,|P(S)|) adds nothing, because the cap never binds. A test of it in this session was vacuous and has been discarded.)

**Theorem (one odd arc).** If e = 0, every S lies in the m full slots, so census_c ≤ 2·C(m,c) in every grade and W ≤ 2^m < 5·2^(m−2).

Checks: 762 skeletons with e=0 (five-center labelings and lifted archive skeletons) all satisfy census_c ≤ 2C(m,c), and max W/2^m is exactly 1. By contrast, e=1 and e=2 reach W/2^m = 1.25. The K=11 strict sink with W=33 has e=4.

Consequences and limits:
- Any skeleton above 2^m, in particular any counterexample, has at least three odd arcs.
- Double-tick lifts and the ROUND5 contraction preserve e.
- Without parity information the rewriting only gives census_c ≤ 2Σ_{A∈D} C(m−e, c−|A|), where D is the down-closure of {H_p}. That is far too weak for e ≥ 1 (W ≤ |D|·2^(m−e)).
- The parity refinement is what settles e ≤ 3 below.

**Odd-arc contraction (weighted bound only).** Remove one tick (and its antipode) from an odd arc of length ≥ 3. Every turn through it still contains the rest of the arc, so it stays ≥ 2. For each center, the gap containing that arc has g_j ≡ o_j (mod 2), so t_j drops by one exactly when o_j is even. The gap still has g ≥ 2, and F_t(1) halves.

Do this for two odd arcs a and b. Then K drops to K−2, e drops to e−1, and the budget halves. A center loses 2 transitions only if a and b lie in two different gaps of it, both containing an even number of odd arcs. If no center does, W(K−2) ≥ W(K)/2.

Hence a counterexample that minimizes e first and K second has:
- every global arc of length ≤ 3, by the two-tick contraction of ROUND5, which preserves e;
- e ≥ 4, by the theorem below;
- for every two odd arcs of length 3, some center that separates them into two different gaps, each containing an even number of odd arcs.

These are constraints only, not a proof. They are not graded statements, because contraction does not halve each grade separately.

### 6a. The pointwise odd-arc lemma, and the graded bound for e ≤ 3 (proved)

**Reduction.** Every arc lies in some gap of p, so p's transitions are F ⊔ E_p, where E_p holds the ⌊o_G/2⌋ extra transitions of each gap G.
- A point of p is a pair (S', Y) with S' ⊆ F and Y ⊆ E_p, satisfying the parity test.
- Fix S'. The test says |Y ∩ E_G| ≡ r_G := π_G − |S'∩G| (mod 2) in every gap G of p.
- So p has N_p(S',k) = [x^k] Π_G F^{r_G}_{⌊o_G/2⌋}(x) points with |Y| = k.
- Vandermonde gives b_c = Σ_k C(m−e, c−k)·[2C(e,k) + C(e−1,k−1)].

The graded bound for a skeleton therefore follows from the

**Pointwise odd-arc lemma (POL_e).** For every S' ⊆ F and every k: Σ_p N_p(S',k) ≤ 2C(e,k) + C(e−1,k−1).

**Abstract form.** Let H be the 2e+1 odd arcs in cyclic order. Center p's gaps cut H into cyclic intervals (blocks) B with parities r_B. A set Z ⊆ H is *valid* for p if |Z∩B| ≡ r_B for every block. In that case σ_{S'∪Z} (half-slot changes placed inside the odd arcs of Z) is constant on p's rays. **So every Z is valid for at most two centers**, by the antipodal argument. Any weights λ_Z ≥ 0 with Σ_{Z valid for (B,r)} λ_Z ≥ N_{(B,r)}(k) for every cyclic system then give

  Σ_p N_p(S',k) ≤ Σ_Z λ_Z·#{p : Z valid} ≤ 2Σ_Z λ_Z,

and, since the left side is an integer, ≤ ⌊2Σλ⌋.

**e = 1 by hand.** Here k=0 gives ≤ 2. For k=1, every counted center has an extra gap containing at least 2 of the 3 odd arcs, and it is valid for {h_x} for each of them. Each singleton is valid for ≤ 2 centers, so 2T ≤ 6 and T ≤ 3 = 2C(1,1) + C(0,0).

**e ≤ 3 by exact LP certificates** (`cover_cert.py`, checked independently by `verify_cover.py` over all cut sets and parities, without symmetry reduction):

| e | k=0 | k=1 | k=2 | k=3 | targets 2C(e,k)+C(e−1,k−1) |
|---|---|---|---|---|---|
| 1 | 2 | 3 | | | 2, 3 |
| 2 | 2 | 5 | 10/3 | | 2, 5, 3 |
| 3 | 2 | 7 | 42/5 | 7/2 | 2, 7, 8, 3 |

Every value is below target+1, so its floor is the target.

**Theorem.** Suppose a skeleton's occupied line classes cut the K-cycle into at most 7 odd arcs. Then its full blow-up has at most 2C(m,c) + C(m−1,c−1) points of each grade c, so W ≤ 5·2^(m−2). By ROUND5's exact capacity theorem, any configuration that is a substitution over such a skeleton (in particular the skeleton itself) has at most 5·2^(m−2) points. This holds for every odd K and any number of centers.

**So a counterexample to the child needs at least 9 odd arcs in every substitution quotient.**

Consistency with data: POL holds with worst excess ≤ 0 on all 114,415 five-center labelings (e ≤ 3, `e_lemma.py five`) and on all 247 archive skeletons and one-step lifts (e = 1..5, including the W=33 sink with e=4).

**Where the method stops.** At e=4, k=3 the cyclic cover LP is exactly 12 against a target of 11 (`cover_cert.py 4`). The other e=4 entries are 2, 9, 108/7 and 18/5, all below target+1. The dual (`cover_dual.py 4 3`) is supported on centers whose blocks are three consecutive pairs with parity 1 plus three singletons, in two rotation classes. Each has N(3) = 1, and its 8 valid Z are the transversals of its pairs. Packing 12 such systems is consistent with "≤ 2 per Z". Real skeletons add sign relations: for p, q valid for Z, Z', the signs satisfy ε_q(Z') = −ε_p(Z)·ρ_{ZΔZ'}(region of ℓ_pq). A proof for e ≥ 4 must use these, which is where betweenness enters. Whether POL_e holds for every e is open. POL_e implies the graded conjecture for skeletons with that e; the converse is not known.

### 6b. The exact pairwise model, and why e ≤ 3 is the limit of pairwise methods

**Model.** Fix (S', k). Center p becomes a partial sign function a_p on the 2e+1 regions (the stretches between consecutive odd arcs) that hold its classes. Within one region all its rays must agree, or N_p = 0. The parity of a block between cuts R_i → R_j is [a_i ≠ a_j], plus k for the block containing arc 0 (the twist |Z| ≡ k).

Every edge pq lies in a region where a_p and a_q differ. So the subcubes {g ∈ {±}^(2e+1) : g ⊇ a_p} are **pairwise disjoint**. "≤ 2 valid centers per Z" is the fractional shadow of this, which makes the LP of §6a its relaxation.

`cube_pack.py` computes the exact maximum of Σ_p N(a_p, k) over disjoint families with CP-SAT. All runs are OPTIMAL.

| e | k=0 | k=1 | k=2 | k=3 | k=4 | k=5 | targets |
|---|---|---|---|---|---|---|---|
| 1 | 2 | 3 | | | | | 2, 3 |
| 2 | 2 | 5 | 3 | | | | 2, 5, 3 |
| 3 | 2 | 7 | 8 | 3 | | | 2, 7, 8, 3 |
| 4 | 2 | 9 | 15 | **12** | 3 | | 2, 9, 15, **11**, 3 |
| 5 | 2 | 11 | 24 | **27** | **15** | 3 | 2, 11, 24, **26**, **14**, 3 |

This agrees with §6a for e ≤ 3. For e ≥ 4 the pairwise model exceeds POL by exactly 1 at the middle values 3 ≤ k ≤ e−1.

- The e=4, k=3 optimum uses 12 centers. Each has classes in 6 of the 9 regions, and its blocks are three consecutive pairs with parity 1 plus three singletons.
- **Consistency check.** At K=9 with all 9 classes occupied, e=4 and F = ∅. The model then allows 9 + 12 = 21 points. That is exactly the known pairwise (side-vector) maximum ω = 21 at K=9 (FINDINGS §5), against L(9)=20.

**Conclusion.** Pairwise antipodal structure proves the bound for every skeleton with at most 7 odd arcs, and provably no further: at 9 odd arcs the pairwise model already allows 21 > 20. Betweenness (triangle validity) must enter exactly for skeletons with at least 9 odd arcs.

**An averaging remark.** Moving S' twists every a_p by the same ±-function on regions. Averaged uniformly over twists, each center contributes 2^{−|C_p|}·2·C(Σ_B⌊|B|/2⌋, k). Kraft (disjoint subcubes) then gives Σ ≤ 2C(e,k) ≤ target. So the pointwise excess must be offset by other S' whenever the slot counts make the twist distribution close to uniform. This is a possible route for e ≥ 4 with many full slots. The obstruction sits in short arcs, which is the K=9 situation above.

### 6c. Nine odd arcs with triangle constraints (experiments, 2026-12-06 afternoon)

**K=9: the lemma holds, and one pentagon is responsible.** At K=9 with all classes occupied, e=4 and F=∅. So POL_4 at k=3 says exactly that a D(9) configuration has at most 11 points of grade 3; k=1 is the grade-1 bound.
- `graded_search.py 9 3 12` returns UNSAT with **one core of 5 points** (6 dihedral images). `verify_graded.py 9 3 11 graded_9_3.txt` checks it independently, and `graded_search.py 9 3 11` finds 11.
- So POL_4 holds at K=9, and the whole gap 12 → 11 between the pairwise model and reality is one pentagon. Its five templates are 5 of the 12 types of the pairwise optimum of §6b.

**Forbidding the pentagon among centers is not enough.** `pent_pack.py 3` forbids all 6 images in the abstract packing, and the optimum is still 12. `pent_pack.py 3 iterate` lists 21 further 12-packings. They use centers with 4 or 5 regions, i.e. long gaps. Their blow-up points are distinct templates, which at K=9 must again contain a pentagon, but the region model of centers cannot see this. A finite list of center patterns therefore does not capture the obstruction. It has to be stated for blow-up points, i.e. for the side vectors themselves.

**Real skeletons at K=11.** `real_pack.py` is the same count on actual D(K) skeletons: the H2 linear form with forward labels in A, betweenness, gap ≥ 2 and the twist, plus region types and weights from `cube_pack.weight`.
- Checks: at K=7 (e=3, k=1) it gives OPTIMAL 7 = target. At K=9 (k=3, 12 points, 600 s) CP-SAT finds 11 but cannot prove optimality; the bound above does that.
- At K=11 there is one full slot. k=3 forces S'=∅, which is the only case with pairwise excess. The two arc patterns with e=4 are A = Z/11∖{5} (one 2-arc) and Z/11∖{5,6} (one 3-arc).
- `real_pack.py 11 all-5 13 3 900 12` and `real_pack.py 11 all-5,6 13 3 900 12` (13 points, weight ≥ 12 required) both end UNKNOWN after 900 s. No counterexample was found, but this is weak evidence: plain CP-SAT also cannot prove the K=9 case.
- A template filter ("templates contain class 5") is **not** equivalent to S'=∅. Which slot a change uses is bookkeeping in the slot map, not a physical position, so the template machinery of `graded_search.py` does not apply directly.
- `real_cegar.py` replaces this with a CEGAR loop:
  - outer: the exact pairwise packing of region types with weight ≥ target+1;
  - inner: CP-SAT realizability of the chosen types by directions with all triangles valid. Each center's rays stay in its regions with its signs, but not every region has to be reached, so the test stays sound for any number of extra centers;
  - learning: a deletion-minimal unrealizable set is blocked.

  If the relaxed test succeeds, an exact test (every region reached, no extra centers) decides whether it is a counterexample. Otherwise it is reported as unresolved.

  Cores are blocked with all their images under the maps d ↦ ±d + s that preserve A: 36 at K=9, 4 at K=11.
- **Sanity check:** `real_cegar.py 9 all 3` prints PROVED (no realizable packing above 11, no unresolved cases) after 229 rounds in 718 s. There are 229 cores, of sizes 3, 4, 5, 6, 7 in counts 24, 54, 114, 32, 5. The 24 of size 3 are single-triangle obstructions that the pairwise model misses. This agrees with the template certificate above. Without symmetry the loop had not converged after 400 rounds.
- K=11 runs: `real_cegar.py 11 all-5 3` (2-arc) and `real_cegar.py 11 all-5,6 3` (3-arc).
  - **3-arc, A = Z/11∖{5,6}: PROVED** (no realizable packing above 11, no unresolved cases; 1330 rounds, 3093 s). There are 1330 cores, of sizes 3, 4, 5, 6, 7 in counts 125, 274, 634, 194, 103. So POL_4 at k=3 holds for this arc pattern, the only S' with pairwise excess at K=11.
  - Caveat: the outer and inner verdicts are CP-SAT INFEASIBLE results with no exported certificate, and the cores were not saved. An independent check would need the cores dumped and rechecked.
  - **2-arc, A = Z/11∖{5}: PROVED** (1655 rounds, 3743 s, nothing unresolved). There are 1655 cores, of sizes 3, 4, 5, 6, 7 in counts 167, 308, 795, 296, 89.
  - So **POL_4 holds at K=11 for both e=4 arc patterns**. k=3 with S'=∅ is the only case where the pairwise model exceeds the target; the other (S', k) already meet it pairwise. The same CP-SAT caveat applies.
  - The obstruction grows: 229 cores at K=9 against 1330 and 1655 at K=11.

## 7. Reproduction (from `prep/sendov/h1work/s3`, python-sat)

```text
python verify_graded.py 13 3 50 graded_13_3.txt
python verify_graded.py 13 5 17 graded_13_5.txt
python graded_blowup.py 35 13
python graded_skeletons.py check
python graded_skeletons.py 6        # ~40 s
python graded_five.py               # ~15 s
python asym_graded.py 6 5 30 1
python bench_lazy.py
python lift_cores.py 13 graded_13_5.txt graded_15_5.txt seeds_15_5.txt
python e_lemma.py five              # POL on all five-center labelings, ~4 min
python e_lemma.py archive 1
python cover_cert.py 3              # LP certificates -> cover_cert_e3.json
python verify_cover.py 3            # independent exact check (also e=1,2)
python cover_cert.py 4              # shows the e=4, k=3 gap (12 vs 11)
python cover_dual.py 4 3
python branch_search.py 15 5 57 branch_15_5.txt graded_15_5.txt seeds_15_5.txt
```

The saved `seeds_15_3.txt` (2 rows) and `seeds_15_5.txt` (34 rows) were computed against the 01:39 snapshots (5 and 144 rows). Rerunning against the growing checkpoints will report fewer new orbits.
