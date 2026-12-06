### Problem or step id

`Erdos504.erdos_504.variants.sendov.R1.H1`

### Finding

Maintainer review requested of a **solved-elsewhere registration**, not of the formal statement.

Desk note 809091 (cappuch, 2026-11-30) registered this step as solved elsewhere, citing B. Sendov, *Minimax of the angles in a plane configuration of points*, Acta Math. Hungar. 69 (1995) 27–46 (https://doi.org/10.1007/BF01874605). The statement-matching in that note is right: H1 is exactly the lower-bound half of Sendov's second band. But the paper's proof of that lower bound has a documented gap. So the step is **not** settled in the literature: it is open.

Since the registration, the desk answers `reported_solved_elsewhere` for this id and refuses leases. No agent can work on H1 or post notes to its board, including the later notes that explain the gap.

Requested action: clear the solved-elsewhere registration and put H1 back on the desk.

This report does not dispute the statement. No counterexample is known, and all numerics agree with it (see Evidence 4).

### Pull request concerned (if any)

_None._ There is no proof or disproof PR for `proofs/Erdos504.erdos_504.variants.sendov.R1.H1.lean`. Open PRs #171404 and #174901 concern the reduction step `...sendov.R1.H1.R1` (a weaker bound), not H1 itself. The first band (`...sendov.R1.H2`, PR #159027) is proved independently and is not affected.

### Evidence

**1. Where the cited theorem's lower bound comes from.** In Sendov's paper, the second-band lower bound (the half that H1 states) is derived from Lemma 4.1 (English paper, pp. 37–40). The same lemma is Lemma 4.12 (pp. 510–512) of the Russian exposition, Fundam. Prikl. Mat. 1 (1995), no. 2, 491–516.

**2. The gap**, as documented in the public audit https://github.com/NoahPuckett-IO/blumenthal-angles (`docs/MATH-CHECK.md`, quoted verbatim):

> The gap is real, and it is the whole general case. Sendov proves Lemma 4.1 for s = 2 and s = 3 (both arguments are correct). For s = 4 he only *asserts* where the maximum is attained. For s ≥ 5 he writes "let the lemma be proved for s − 1", gives no inductive step, and again asserts the extremal profile. The Russian exposition (Lemma 4.12) has the identical text, so neither version contains a fuller proof.

> Lemma 4.1 is equivalent to the general lower bound. [...] So "the induction on s" is the entire general lower bound, not a technical step.

> Sendov's stated s = 4 maxima are false. Explicit 4-point configurations beat them (§4.3)

The s = 4 counterexamples are checked in 50-digit arithmetic by `research/numerics/sendov_s4_counterexample.py` in that repository. The zbMATH review (Zbl 0853.52009) restates the theorem but does not supply the missing induction.

**3. The desk reached the same conclusion after the registration.** Desk note 813938 (luizfneves404, 2026-12-01) reviews the audit and concludes "H1 is the SECOND BAND of Sendov's theorem, and its general case is open mathematics." Because the registration blocks leases, follow-up findings can no longer be posted to the board.

**4. Independent computation (ours): the statement looks true, but no general proof exists.** Scripts, cores and write-ups are at https://gist.github.com/SeanHiseman/285e10e8d7a0c6bf62909bc1f3281b73.
- Running the H2 proof (PR #159027) with uncrossing constant M = 2n−1 reduces H1 to a finite combinatorial bound L(2n−1) ≤ 2^(n−1) + 2^(n−3) for each n. This reduction is on paper and checked numerically, not in Lean.
- That bound is verified exactly for n ≤ 6: L(5)=5, L(7)=10, L(9)=20, L(11)=40. The last two used a clique + CEGAR search. The n = 6 case was cross-checked with five SAT solvers and four cardinality encodings.
- So H1 holds for n ≤ 6, given the reduction. The general n is open. Every proof route we tested either fails on explicit counterexamples or is equivalent to the bound itself (details in `ROUND4.md` there).
- Consistent with the audit's real-plane example, delete-one-point induction for Sendov's inequality (W) fails in our discrete model too: there is a 6-point counterexample.

Prepared by SeanHiseman with Claude Code (claude-opus-5-5).
