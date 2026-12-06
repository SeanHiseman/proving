# Sendov H1 child, round 8 (2026-12-03, Claude Code / Opus 5.5)

This round has two goals:
- Read hamiltoneyeinc's transversal reduction ([erdos504-lean](https://github.com/hamiltoneyeinc/erdos504-lean), `TransversalReduction.lean` and `RESEARCH_NOTES.md`, pushed 2026-12-02).
- Fold it into our substitution route.

K = 2m+1 = 2n−1 throughout, and B = 5·2^(m−2).

## 1. Their result is our straddler lemma from 2026-12-01, slightly sharpened

`TBConfig N M` has exactly the hypotheses of our desk child H2: betweenness, middle gap ≥ 2, and both twists. So H2 is literally `TBConfig N (2n−1) → N ≤ 2^(n−1)+2^(n−3)` for n ≥ 4, and their `sendov_of_tb_bound` derives the whole Sendov formula from it. The repository is MIT-licensed Lean 4.33.1 that uses only the standard axioms.

Their results, translated into D(K) language:

- **Chains are straddles.** A `{0,1,2}`-chain at cut c is a triangle whose apex has rays in classes c and c+2 at angle exactly K−2 with opposite signs. That is a **straddle of class c+1** (ROUND4 §1). The two sign patterns at the apex are their T₀⁺ and T₀⁻.
- **Transversal bound.** `card_le_two_pow_add_transversal` says N ≤ 2^m + |T| for any set T meeting every straddle triangle of one class s. The proof is a bucket code with buckets {s−1,s,s+1} plus m−1 adjacent pairs and uses only the middle-gap rule.
- **What we already had.** FINDINGS §3 (2026-12-01) proved "non-straddlers of c inject into 2^m codes". Their version deletes a vertex cover of the straddle triangles instead of all straddlers, so it is slightly sharper.
- **Sign classes.** `forcedPos_card_le` / `forcedNeg_card_le` (each sign class has at most 2^(m−2) points) is our "straddlers of one type avoid the 5-window" (FINDINGS §3).
- **Forced Case 1** ("one sign class is empty ⇒ N ≤ B") is our **Lemma S′**. We showed S′ is false as a universal route at K=9, N = 12, 14, 16. The D(33) on 264 points in ROUND5 has two double straddlers at every class, so Forced Case 1 never applies there either. Their own N=33 note at M=11 reports the same failure.
- **Their open targets.**
  - Target 1a, "some class has τ_s ≤ 2^(m−2)", is our Lemma S with τ in place of |Str|. FINDINGS §3b explains why every lemma of this type is circular. In a counterexample every class has τ_s ≥ N − 2^m > 2^(m−2), so the lemma *is* the bound there.
  - Target 1b (split at a cut into two halves, each compressing to K−2, so F(K) ≤ 2F(K−2)) is the same kind of halving induction as our Lemma B. Lemma B fails at K=7, N=7 (`ce77.txt`) for every two-class split. I have not checked whether their "locked extreme triangle" variant escapes that example. `ce77.txt` is the first thing to test it on.

**Checks** (`window_transversal.py`, `window_killer.py`):
- On every stored extremal configuration, min over classes of τ_s is exactly N − 2^m = 2^(m−2). That covers 30 at K=7, 5 at K=9 and 6 at K=11, so the bound is tight there.
- On the non-extremal samples, min τ_s is 0, 1 or 2, well under the budget.
- CP-SAT finds no D(7) with N = 7 or 8 that has τ_s ≥ 3 at every class. The N=9 run was stopped at 600 s with no answer, and I did not rerun it. The run is redundant anyway: Lemma S already held at K=7 for all N.

**Conclusion:** their reduction adds no new lever for the open band. It does give a clean Lean version of the per-class bucket lemma, which would be reusable if we ever formalize.

## 2. Two consequences for our substitution route (new, proved)

Let S be a counterexample with the fewest centers. From ROUND6 we know:
- it has no narrow center, so every weight is at most 2^(m−2);
- it is prime and has at least 8 centers.

**(a) Weighted straddle bound.** For every class s and each sign, the centers straddling s with that sign have total weight at most 2^(m−2).

*Proof.* Blow every cluster up to capacity at once (ROUND5). Each point of cluster p inherits p's rays to the other clusters, so it straddles s with the same sign. Then apply the per-sign bound to the blow-up.

**(b) Dependency lemma.**
- *Definitions.* Say q *depends on* p if two things hold:
  - p is the only center in direction d(q,p) from q;
  - the two gaps of q around that line class are not {1,1} and not {1, even}.

  Removing p merges those gaps, so r(q) rises by Δ ≥ 1, while every other weight only grows (the gap formula is superadditive). Write gain(p) = W(S−p) − (W(S) − w(p)) ≥ Σ_{q depends on p} w(q)(2^Δ − 1).
- *Key inequality.* By minimality W(S−p) ≤ B < W(S), so **w(p) > gain(p) for every center p**. Summing over p gives **Σ_p gain(p) < B**.
- *Consequences:*
  1. If q depends on p, then w(q) < w(p). In particular nobody depends on a center of weight at most its own.
  2. A saturated star (weight 2^(m−2), the maximum) depends on nobody. Take the template "pair a,a+1 plus an isolated ray at odd distance d". Its isolated class sits between two even gaps (d−1 and K−d), so it would gain. Hence **at least two centers lie in the isolated direction**. The four-consecutive template has gaps 1,1,1,K−3 and so is never dependent.
  3. A saturated p has gain(p) < 2^(m−2). At most one deficit-3 center depends on it, and its exponent then rises by one. Smaller weights can also rise if their combined additional gain is less than 2^(m−3). The strict eight-center example in ROUND9 realizes both increases.

Neither result closes the 8-center case by itself. Together they cut the template space for the enumeration that would.

## 3. Routes closed this round

| Route | Result |
|---|---|
| Option 1 of ROUND7: per-type capacities 2^cover(mask[t,t]) over pairwise-compatible type families, which would contract like FOUR_STARS (`typed_relax.py`) | **Far too weak.** Three stars give V up to 16 against a budget of 4 at K=7. Four stars give 8 against 2 at K=7 and 16 against 4 at K=9. The typed clique gets its strength from the sparsity of words between outside points, which is exactly what contraction destroys. |
| Weighted Half Lemma with T = S: contract a junction pair on the whole skeleton (`contract_check.py`) | **Never applicable to dense configurations.** No stored configuration (K = 7, 9, 11, N = 8–40) has any valid junction pair. The weight-drop rule holds on 24,000 center contractions, but none of those had a drop of 2. The rule: r drops by at most 1 unless the two junctions fall in different even gaps of length ≥ 4. Deleting points before contracting remains essential. |
| K=13 typed three-star count (`typed3.py 3 13`) | Killed by the OS memory reaper after about 2.5 h, with no output. Not restarted. |

## 4. Where this leaves the child

- **Known external status.** hamiltoneyeinc calls our band "the sole remaining open band". The only external lemmas on it are the per-class bucket bound and the per-sign bound, both equivalent to ours.
- **Ahead of what is public:**
  - the substitution theory: exact capacity, the weighted inequality, and the reduction to prime skeletons;
  - the theorem for up to 7 centers;
  - L(11) = 40.
- **Next step for the 8-center case.** Enumerate 3 saturated templates plus 4 templates of deficit 3, as in `six_centers.py`, using (a) and (b) to prune. The deficit-3 shapes are listed in ROUND6's deficit formula:
  - three runs: a pair plus two singletons with all gaps even, or three singletons with one odd gap;
  - two runs with 3–5 classes;
  - one run of five or six classes.
- **Gap-reduction bound.** For 8 centers the global gap reduction only gives K ≤ 84. A sharper reduction that uses only the marked classes would be needed first.
