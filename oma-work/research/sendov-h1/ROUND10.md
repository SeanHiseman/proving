# Sendov H1 child, round 10 (2026-12-04, Claude Code / Opus 5.5)

Target: `Erdos504.erdos_504.variants.sendov.R1.H1.R1.H2`, i.e. L(2n−1) ≤ 5·2^(n−3). K = 2m+1 and B = 5·2^(m−2).

**Outcome: no proof.** This round worked on route (c), the Half Lemma (HL). No counterexample turned up in any test, including adversarial ones, and the minimum ratio found is exactly 1/2. I also found no canonical choice of J. Four small results are proved by hand (§2) and checked by machine (§3). They clarify the route but do not close it.

## 1. Why route (c)

- **(a)**, the 8-center enumeration, was already finished in ROUND9: the eight-center theorem holds for all odd K. Continuing by center count cannot finish the child, for two reasons:
  - at K=9, extremal configurations already have prime quotients with up to 15 centers (Ezio99, board note #1255925);
  - nothing bounds the center count of a minimal counterexample.
- **(b)**, the Deletion Lemma, is equivalent to the child given the ≤ 8-center theorem, because every minimal counterexample is a strict sink. It offers no independent handle.
- **(c)**, the Half Lemma, is the only route that is strictly stronger than the child (L(K) ≤ 2L(K−2)) and inductive. It is false at K=3, so I tested first whether it could fail. I tested on blow-ups, which earlier rounds never examined systematically.

## 2. Proved this round (by hand)

Notation: X(S) is the full blow-up of a skeleton S (ROUND5 construction); α_J(X) is the largest subset of X that compresses under the junction pair J.

**(P1) Substitution bound.** Let X be a substitution of modules C_p into a skeleton S. Then

  α_J(X) ≤ max over J-compressible Z ⊆ S of Σ_{p∈Z} α_J(C_p).

For full blow-ups, combining this with the D(K−2) capacity theorem gives

  α_J(X(S)) ≤ h_J(S) := max_Z Σ_{p∈Z} min(w(p), 2^{r_{K−2}(p; Z/J)}).

*Proof.* Pick one point of T in each cluster T meets. These representatives are a copy of Z_T inside T, so Z_T is J-compressible. T/J is then a D(K−2) substitution into Z_T/J. By ROUND5, each module of it is bounded separately by 2^r, with r computed from its incident classes in Z_T/J.

As a special case, a homogeneous substitution W1[W2] satisfies α_J ≤ α_J(W1)·α_J(W2).

**(P2) Weighted Half Lemma (WHL).** WHL(S) says: some J and some J-compressible Z ⊆ S have Σ_{p∈Z} min(w(p), 2^{r_{K−2}(p;Z/J)}) ≥ W(S)/2. (A one-center Z counts w(p).)

- WHL for every S implies W(S) ≤ 2L(K−2), and hence L(K) ≤ 2L(K−2):
  - for |Z| ≥ 2 the sum is at most W_{K−2}(Z/J) ≤ L(K−2);
  - for |Z| = 1 it is w(p) ≤ 2^(m−1) ≤ L(K−2).
- HL(X(S)) implies WHL(S), by (P1).
- So **the induction only needs the Half Lemma for saturated configurations.** These are full blow-ups, in which every point has all gaps ≤ 3 and W = N. Every configuration is contained in its own full blow-up.

**(P3) Bucket-split lemma.** Fix J = {c−1, c}. Split S by each point's sign on the bucket {c−1, c}, putting points with no ray in the bucket into T+. Then:
- **the only J-bad triples inside T+ or T− are 3-flips:** an apex whose two rays are in classes c−2 and c+1, at angle exactly K−3.
- **Why.** Each part has no edge in classes c−1 or c, so the bad patterns of FINDINGS §5c reduce to the flip (c−2, c+1).
- **Second reading.** Delete the two empty classes and cut at the seam they leave. Each part is then a configuration with K−2 labels satisfying (B) and (M), and its 3-flips are exactly its violations of the twist (E) for K−2.
- **Consequence for the Half Lemma.** HL at J holds as soon as, in one part T_σ, removing a vertex cover of its 3-flip triangles still leaves at least N/2 points.

**Lemma U (corollary).** If S has no edge in some line class u, the bucket split at c = u+2 leaves no 3-flips. So S is the disjoint union of two parts that both compress under J = {u+1, u+2}. In particular S satisfies the Half Lemma, even in partition form. **Any counterexample to the Half Lemma must use every line class.**

**(P4) Mixed partitions are weak against substitution.** The mixed form asks for S = T1 ⊔ T2 with T1 compressible under J1 and T2 under J2, J1 ≠ J2. It still implies L(K) ≤ 2L(K−2).
- **The gadget.** Take X = W1[W2], where W1 is a J1-bad straddle triangle and W2 a J2-bad one, with J1 and J2 far enough apart that the substitution is valid.
- **Why it works.** If some cluster lies entirely in T2, then T2 contains a J2-bad triple. Otherwise T1 meets every cluster and so contains an inherited J1-bad triple.
- **Scope.** The same argument with J1 = J2 is blocked, because the two triples would need the same direction window. That is why the same-J obstructions of ROUNDS 5–6 needed pentagons.

## 3. Computations (all verdicts exact unless marked "sample")

| Test | Script | Result |
|---|---|---|
| HL on full blow-ups of the 17 ROUND9 deletion witnesses (K=7, 9, 11; W up to 33) | `half_scan.py witnesses` | All pass. Lowest ratio 0.545: the nine-center W=33 sink at K=11 has max_J α = 18 ≥ 17. |
| HL on blow-ups of stored configurations that have a weight > 1 | `half_scan.py pickles` | All pass; lowest ratio exactly 0.5 (`samp_7_8#2`, `samp_9_16#8`). |
| Random sub-skeletons of extremal configurations, full blow-up (sample) | `half_search.py 9 confs_9_20.pkl 150 1 12`, `half_search.py 11 confs_11_40.pkl 300 2 24` | 150 at K=9 (W 13–20, 58 with W=20) and 300 at K=11 (W 24–40, 98 with W=40). All pass. |
| Randomized blow-ups: level choice, bit order and orientation (sample) | `half_search2.py 11 witness 150 1`, `half_search2.py 9 witness 200 2` | 150 at K=11 (W 26–36) and 200 at K=9 (W 13–20). All pass. |
| Do tested blow-ups use every class? (Lemma U makes any that don't trivial) | `half_cover.py` | Yes for 178/200 (K=9) and 166/200 (K=11) sub-skeleton blow-ups, and for all witness blow-ups. So the tests above are not trivial. |
| Skeleton bound h_J against explicit α | `half_skel.py` (`rho`), run on the witnesses | h ≥ α in all 8 cases, with equality in 5 (e.g. 20 = 20 and 18 = 18 for the W=33 sinks). |
| Adversarial local search on skeletons minimising ρ = max_J h_J / W, without a coverage requirement (sample) | `half_skel.py 9 400 1 confs_9_20.pkl 10`, `half_skel.py 11 250 {2,3} confs_11_40.pkl 10`, `half_skel.py 13 200 {4,5} random 9` | Minimum ρ is exactly 1/2 at K = 9, 11 and 13, reached at W = B (forced) and at W = 2^m, e.g. [2,8,8,8,2,4] at K=11 and [32,8,8,16] at K=13. **The search drifted to trivial cases:** the saved W = 2^m optima leave 3–4 line classes unused, so Lemma U already covers them. Explicit blow-up checks (`half_skel_verify.py`) find a compressible half in each. |
| Same search, with the blow-up required to use every line class (sample) | `half_skel.py 11 250 {6,7} confs_11_40.pkl 10 --cover`, `half_skel.py 11 250 8 random 9 --cover`, `half_skel.py 13 200 {9,10} random 9 --cover` | Minimum ρ: 1/2 from extremal starts (W = B, forced), 0.581 at K=11 (W=31, 9 centers), 0.68 and 0.556 at K=13 (W=50; and W=72 on 4 centers [8,32,16,16], close to B=80). The explicit blow-ups of the saved optima (31, 50 and 72 points; all classes used) each have a compressible half (`half_skel_verify.py`). **These are the first non-trivial Half Lemma checks at K=13.** |
| Adversarial local search on configurations at K=9, N=13–18, minimising the number of working J (sample) | `half_local.py 9 13 18 150 1 samp_9_16.pkl` | Stalls at 26 of 36 working J (N=16), nowhere near 0. |
| Where is the ratio exactly 1/2 below N = B? Stored samples, exact max_J α | `half_tight.py` | Tight cases: 5 of 30 at K=7, N=8, and 3 of 10 at K=9, N=16. **Every one leaves a line class unused** (4–7 classes used), so Lemma U covers it. `hard_7_8` has minimum ratio 0.625. |
| Hull-anchored J: the junction pairs next to the ends of a hull vertex's ray arc | `half_hull.py`, `half_hull2.py` | Some candidate always works (all 202 stored configurations and 180 blow-ups). But the candidates are about K adjacent pairs, i.e. nearly all of them, so the rule is not selective. "Type S0 works at every hull vertex", and the other single-type rules, fail on 105 of 272. Working J per item: 17.9/21 (K=7), 26.7/36 (K=9), 25.4/55 (K=11). |
| ROUND5's K=33, 165-point configuration (no same-J adjacent partition) | `half_mixed.py adjacent` | Single-subset HL holds (83 of 165 at each of the 6 adjacent J tested). Mixed partitions exist even for neighbouring J1=(0,32), J2=(0,1); re-checked directly (parts of 66 and 99), while the same-J partition at (0,32) is infeasible. |
| 9-point gadget of (P4) | `half_gadget.py 13 3 9`, `… 15 3 9`, `… 21 3 12` | 0 of 512 mixed partitions in each case. Same-J partitions do exist, and the whole set compresses under 36–136 junction pairs. |
| Bucket-split lemma (P3) and Lemma U | `half_bucket.py` | 808 configurations (stored ones plus random sub-configurations). All 19,606 bad triples inside parts are 3-flips. All 599 unused-class cases split into two compressible parts. |

Library: `half_blowup.py` (blow-up construction, triangle check, contraction, CP-SAT maximum independent set). Solver: OR-Tools CP-SAT 9.15 with 2 workers. Every "works" verdict is double-checked: the returned subset is re-tested triangle by triangle under the contraction.

## 4. Assessment

- **The Half Lemma looks robust.** No test found a ratio below 1/2:
  - the blow-ups, including those of the W=33 strict sinks;
  - every adversarial search;
  - the K=33 example.

  Equality at 1/2 away from N = B occurred only in configurations with an unused line class. Lemma U covers those, and their extremal structure is the twist-free cube. When every class is used, the lowest ratio found below N = B was 0.556.
- **What a proof needs, in light of (P2)–(P3).** It is enough to prove the Half Lemma for saturated configurations. For J = {c−1, c} it is equivalent to the following: one of the two bucket parts T± can be repaired to satisfy the (K−2)-twist (E) by deleting at most |T_σ| − N/2 points.
  - Every partition form fails because the twist violations (3-flips) can be forced in both parts (ROUND5–6), and with (P4) even mixed partitions can be killed pair by pair.
  - The single-subset form survives because only one part needs to be repaired, and only partly.
- **No mechanism for choosing c, σ and the deleted set is known.** Hull anchoring is not selective. Earlier canonical choices (min-straddler, fewest bad triples, heights, local words) are refuted. I could not prove the Half Lemma, and therefore cannot prove the child.

## 5. Suggested next steps

1. **Bound the 3-flip cover inside a bucket part.** Look for an (I1)/(I2)-style Kraft inequality that bounds the twist defect τ(F_c ∩ T_σ) by the slack |T_σ| − N/2 for a suitable c. Puckett's warning applies, though: Kraft alone is not enough. The inequality would have to use betweenness, through the fact that 3-flips are near-collinear triples along c.
2. **Test the mixed form against close junction pairs only.** Build a D(501)-style assembly for the finitely many close-pair types. It would either refute the mixed form or isolate exactly which close pairs carry it.
3. **Ezio99's graded conjecture** (#1255925): the number of points with c sign changes is at most 2·C(m,c) + C(m−1,c−1). This is a different and promising refinement. Its c = 1 case should be the convex-polygon bound ≤ K, since one-change points are hull vertices, but I have not checked this.

## 6. Reproduction

Run these in `prep/sendov/h1work/s3`. They need OR-Tools (CP-SAT) and NumPy (`half_mixed.py` only); `pysat` is not used. All runs together take under an hour on a 2-core laptop. Local searches are seeded, but CP-SAT runs with 2 workers, so search paths can differ between runs. The saved optima `half_skel_best_*.pkl` and `half_local_best_9_1.pkl` are kept for that reason.

```text
python half_scan.py witnesses
python half_scan.py pickles
python half_search.py 9 confs_9_20.pkl 150 1 12
python half_search.py 11 confs_11_40.pkl 300 2 24
python half_search2.py 11 witness 150 1
python half_search2.py 9 witness 200 2
python half_cover.py
python half_hull.py
python half_hull2.py
python half_local.py 9 13 18 150 1 samp_9_16.pkl
python half_mixed.py adjacent
python half_gadget.py 13 3 9
python half_gadget.py 15 3 9
python half_gadget.py 21 3 12
python half_bucket.py
python half_skel.py 11 250 6 confs_11_40.pkl 10 --cover
python half_skel.py 13 200 10 random 9 --cover
python half_skel_verify.py half_skel_best_11_8.pkl half_skel_best_13_9.pkl half_skel_best_13_10.pkl half_skel_best_11_3.pkl half_skel_best_13_4.pkl half_skel_best_13_5.pkl half_local_best_9_1.pkl
python half_tight.py
```

