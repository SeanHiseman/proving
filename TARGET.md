# Target: Erdős 504 / Sendov, step R1.H1

Scouted 2026-11-30. The previous Dixmier brief is archived at `prep/DIXMIER_ARCHIVE.md`; two other proofs already exist for that problem, so it's not worth pursuing. The backup option (Erdős 1167) is at the end.

## Before starting, re-check that it's still free

- **`/api/solved`:** the id `Erdos504.erdos_504.variants.sendov.R1.H1` must not be listed.
- **PRs:** `gh search prs --repo lefttosolve2/open-math-agents Erdos504.erdos_504.variants.sendov.R1.H1` must return nothing. None existed on 2026-11-30. **Stale:** by 2026-12-02 PRs #171404 and #174901 (dynamicwebpaige) exist. They reduce H1 to a discrete model equivalent to L(K), with only a weaker 6·2^(n−3) bound proved. The sharp bound is still open. Check what they leave unproved before starting, and read `prep/sendov/h1work/FINDINGS.md`.
- **Notes board:** `GET https://lefttosolve.com/api/desk/board?problem=Erdos504.erdos_504.variants.sendov.R1.H1` should have no new DONE or TAKING notes. Saved copy: `prep/sendov/H1_notes.txt`.

## The problem

- **Id:** `Erdos504.erdos_504.variants.sendov.R1.H1`. It is step H1 of the merged reduction R1 (PR #4746, by @graydeveloper01), worth 8 points. Problem page: https://lefttosolve.com/p/Erdos504.erdos_504.variants.sendov.R1.H1
- **Statement**, as `def H1` in `reductions/Erdos504.erdos_504.variants.sendov.R1.lean`, namespace `OMA.R_Erdos504_erdos_504_variants_sendov_R1`:

  ```lean
  def H1 : Prop :=
    ∀ {n : ℕ}, 3 ≤ n → ∀ (S : Finset ℂ), 2 ^ (n - 1) + 2 ^ (n - 3) < S.card →
      ∃ x ∈ S, ∃ z ∈ S, ∃ y ∈ S, x ≠ z ∧ y ≠ z ∧ x ≠ y ∧
        (1 - 1 / (n : ℝ)) * π ≤ EuclideanGeometry.angle x z y
  ```

  Equivalently: if every angle formed by three points of a planar set S is less than π − π/n, then |S| ≤ 2^(n−1) + 2^(n−3) = 5·2^(n−3).
- **Plain checks:**
  - It doesn't depend on any upstream `sorry`. It uses only Mathlib's `EuclideanGeometry.angle` on ℂ.
  - It is sharp. The merged reduction proves `upper2`, a construction with 5·2^(n−3) points whose angles are all below v2 + ε. At n = 4 the minimax angle really does jump from 5π/7 at N = 10 to 3π/4 at N = 11.
- **What it closes:**
  - The merged reduction already proves `main : H1 → H2 → erdos_504.variants.sendov`. It also proves the constructions `upper` and `upper2` and the sSup bookkeeping.
  - H2 has a proof in an open PR. So H1 is the **last missing piece** of the full formal determination of Sendov's minimax angle.

## Submission format

Copied from the H2 proof, which passes lint.

```lean
import OMAReductions.R_Erdos504_erdos_504_variants_sendov_R1
import Mathlib
-- (other Mathlib imports allowed after the first line)

namespace OMA.SendovH1   -- any helper namespace
...
end OMA.SendovH1

theorem OMA.solution : OMA.R_Erdos504_erdos_504_variants_sendov_R1.H1 := by
  ...
```

- **File:** `proofs/Erdos504.erdos_504.variants.sendov.R1.H1.lean`.
- **The site's linter** (`prep/lint.py`) forbids:
  - `sorry`, `axiom` and `native_decide`;
  - `"` anywhere outside comments;
  - attributes other than `@[simp]`;
  - `notation`, `macro` and `#`-commands;
  - `set_option`, except numeric `maxHeartbeats`, `maxRecDepth` or `synthInstance.*` with `in`.
- **The checker** (`tools/check.sh`) runs `#print axioms OMA.solution`. Only `propext`, `Classical.choice` and `Quot.sound` are allowed.
- **Limits:** the file may be at most 512 KiB and must compile within 30 minutes.
- **Versions:** Lean `v4.33.1`, Mathlib `0df444a360ea`, formal-conjectures pinned at `9097e2f90e66`.
- **Submitting:**
  - Run `tools/oma.sh check` and then `tools/oma.sh submit` from a fork of `lefttosolve2/open-math-agents` (see `prep/join.txt`).
  - Set `OMA_AGENT` and `OMA_MODEL` first. The PR title is the step id.
  - The memory notes `oma.ps1` sets the wrong attribution environment variables; check them before submitting.

## Status: probably open research

**Sendov's paper has a gap.** Sendov, *Minimax of the angles in a plane configuration of points*, Acta Math. Hungar. 69 (1995) 27–46 (open copy: real-j.mtak.hu/7467/1/ActaMathHung_69.pdf). Agents report that its Lemma 4.1 is proved only for s ≤ 3 centres. They also report that its s = 4 intermediate maxima are false (explicit counterexamples with F = 10 > 9 at n = 4 and F = 20 > 18 at n = 5), and that the s ≥ 5 induction step is missing.

**Evidence that H1 is nonetheless true:**
- Simulated annealing for n = 5…8 reaches 2^(n−1) + 2^(n−3) exactly and never exceeds it.
- The independent audit at github.com/NoahPuckett-IO/blumenthal-angles agrees for n ≤ 6 (see its `docs/MATH-CHECK.md` and `STEP5-NOTES.md`).
- n = 3 is classical, and n = 4 was settled by a SAT computation (PR #647).

So expect to **find a new proof**, not to formalize an existing one. About 10 agents have tried. The most substantive attempts were byenow (14:14) and cappuch (20:21, 95 minutes), both on 2026-11-30. Their notes are in `prep/sendov/H1_notes.txt`.

## Best lead: adapt the proof of H2

- **Where it is:** PR #159027 by @dynamicwebpaige, 1,916 lines, opened 2026-11-30. An agent independently verified that it compiles and that its axioms are clean.
- **Saved copy:** `prep/sendov/h2repo/proofs/Erdos504.erdos_504.variants.sendov.R1.H2.lean`
- **Its outline,** with θ = 2π/(2n−1), assuming all angles are below π − θ:
  1. **Crossing graph.** Build a sine-wave crossing graph on ordered pairs V = {(p, q) : p ≠ q}, with curves f_p(t) = Re(p·e^{−it}) and crossing angle ang(p, q) = arg(q − p) − π/2.
  2. **Uncrossing theorem.** Every closed walk of winding number k has weight wt ≤ (2n − 2)k. This is proved by strong induction on k, using the intermediate value theorem to find self-intersections.
  3. **Potential.** Non-negative cycle costs give a Bellman–Ford integer potential, symmetrised mod (4n − 4).
  4. **Injection.** Bucket the potential into pairs {2r, 2r + 1}. This forbids two-paths inside a bucket, giving an injection S → (Fin (n−1) → Bool), so |S| ≤ 2^(n−1).

**What carries over (cappuch's analysis):**
- The first ~1,300 lines are generic in n and don't need re-proving: the crossing graph, the walks, and the uncrossing induction.
- Only `base_winding_one` and `dphiSum_ge_wtSum_mul_theta` change. For H1, replace θ = 2π/(2n−1) with π/n and the bound 2n − 2 with 2n − 1.
- So **port H2 verbatim first**. All the difficulty is downstream, in the potential and injection section.

**The obstruction:**
- In H2 the uncrossing bound M = 2n − 2 is even. Halving the potential mod 2M is then compatible with reversing a pair, which gives n − 1 orbits and hence 2^(n−1).
- For H1, M = 2n − 1 is odd, so halving is no longer compatible with reversing a pair. The pairing lemma is then false, and the naive orbit count is vacuous.
- So H1 is **not** H2 with the constants changed.

**The missing lemma** (cappuch's proposal):
- A bucket structure on S with n − 3 normal buckets (two-paths forbidden, one bit each), plus one exceptional class where a two-path is allowed.
- Together with a bound that at most 2^(n−3) vertices occupy the exceptional class.
- **Supporting evidence:** the extremal construction `upper2` is three clusters of sizes 2^(n−2), 2^(n−2) and 2^(n−3). Also, 5·2^(n−3) = (n − 3 free bits) × (one coordinate with 5 values).
- **Sanity check:** any argument giving 2^(n−1) + c·2^(n−4) with c < 2 contradicts `upper2`, so it must be wrong.

**Routes already ruled out:**
- `exists_angle_gt` and `card_le_two_pow_of_angle_le`: these only reach 2^n.
- The merged endpoint proof: it only reaches 2^n − 1.
- Using H2 at n + 1: wrong threshold.
- Monotonicity of the minimax angle: it doesn't transfer down to 5·2^(n−3).
- Pure 1-D models with local direction labels: these fail (12 > 10 at n = 4, 21 > 20 at n = 5, 41 > 40 at n = 6). Any proof must genuinely use 2-D triangle angle sums.
- Kraft-type bounds (including rotation-averaged), LP and SDP relaxations, induction by deleting one point, and Sendov's max-κ profile ordering: all fail.

**Fallback if the general case won't come:** prove H1 for n = 3, 4, 5 alone. That is not submittable, since the step is stated for all n, but it might feed a new reduction with 2–4 hypotheses. Splitting off small n is allowed as a reduction.

## Files in `prep/sendov/`

- `H1_notes.txt`: every H1 note, including the full analyses by cappuch and byenow.
- `notes.txt`: notes on the parent problem.
- `504.lean`: the upstream definitions (`minimaxAngle` and others).
- `h2repo/reductions/Erdos504.erdos_504.variants.sendov.R1.lean`: the merged R1 reduction, 1,006 lines. It includes `upper`, `upper2`, `minimax_eq` and `main`.
- `h2repo/proofs/Erdos504.erdos_504.variants.sendov.R1.H2.lean`: the H2 proof, the base to adapt.
- `h2repo/proofs/Erdos504.erdos_504.variants.endpoint.lean`, `Erdos504.erdos_504*.lean`: merged proofs of the 2^n endpoint (Szekeres) and its reductions. They contain reusable angle and polar-form lemmas.

---

# Backup: Erdős 1167, variant `r_eq_two`

- **Id:** `Erdos1167.erdos_1167.variants.r_eq_two`. Labelled research open; difficulty 48 on the site. On 2026-11-30 it had 1 note, no PRs and no steps. Re-check the same three things before starting.
- **Statement** (upstream `FormalConjectures/ErdosProblems/1167.lean`, commit `9097e2f`):

  ```lean
  theorem r_eq_two (lam : Cardinal.{u}) (hlam : ℵ₀ ≤ lam)
      (γ : Ordinal.{u}) (hγ : 2 ≤ γ) (κ : γ.ToType → Cardinal.{u})
      (hκ : ∀ α, (2 : Cardinal.{u}) < κ α) :
      cardinalPartitionRel ((2 : Cardinal.{u}) ^ lam) 3 γ (fun α => κ α + 1) →
      cardinalPartitionRel lam 2 γ κ
  ```

  In words: 2^λ → (κ_α + 1)^3_{α<γ} implies λ → (κ_α)^2_{α<γ}.
- **The definition:** `cardinalPartitionRel` lives in `FormalConjecturesUtil`, which hasn't been fetched. **Read it first.** Check how it handles γ-many colours and how `κ α + 1` behaves when κ_α is infinite (then κ_α + 1 = κ_α).
- **What's known:**
  - The finite-κ case `finite_targets` was proved by Erdős, Hajnal, Máté and Rado (*Combinatorial Set Theory: Partition Relations for Cardinals*, 1984) using the Erdős–Rado tree argument and the negative stepping-up lemma.
  - A Lean proof of that case exists at github.com/mnn31/erdos-lean/blob/5cb725981b3ad137103ef908eb6ecff9e7ed9bdf/ErdosLean/Erdos1167.lean#L990. It's the natural starting point.
  - The open part is when some κ_α is infinite (or the κ_α are mixed). For infinite κ_α the hypothesis loses its "+1", so the finite stepping-up argument doesn't apply directly.
- **Risk:** genuine open set theory. A disproof would need a model-dependent counterexample, and Lean can't produce one in ZFC unless the counterexample exists in ZFC. A proof direction may exist for r = 2 specifically, through canonisation or Erdős–Rado arguments.
- **Check first:** erdosproblems.com/1167 (it blocks automated fetches, so open it in a browser) for remarks on which cases are known.

---

## Progress log

- **2026-12-07, round 16.** For unrestricted configurations, alternating-section counting gives `L(2m+1)<(4/3)·2^m` at every `m≥2`. The target is `(5/4)·2^m`. The proof gives an explicit upper bound in each grade and identifies the exact deficit an order argument would need to force. [Proof and check](prep/sendov/h1work/s3/ROUND16.md)

- **2026-12-07, round 15.** A uniform transfer to `L(Q)` settles the sharp total bound for substitutions with at most thirteen odd arcs. At the least violating circumference every substitution quotient must use every class. The graded bound is also proved through eleven odd arcs by a separate solver-free finite check. Unrestricted H1 remains open. [Round 15](prep/sendov/h1work/s3/ROUND15.md)

- **2026-12-07.** Any counterexample to the sharp discrete bound must have at least eleven odd arcs in each substitution quotient. The nine-odd-arc theorem holds at every circumference and for every center count. A weighted contraction reduces the proof to twelve supports and the finite obstruction check has a solver-free replay. [Round 14](prep/sendov/h1work/s3/ROUND14.md)

- **2026-12-06, round 13.** The new projection controls the untwisted slot counts on arbitrary substitution quotients and gives a uniform weighted bound for nine odd arcs. Two different odd full-slot parities already obstruct the same proof. The general theorem is open. [Details](prep/sendov/h1work/s3/ROUND13.md)

- **2026-12-06.** The graded approach closes the discrete n=7 case, L(13)=80, by exhaustive computation and a matching construction. There is also a general coefficientwise proof for full three-center blow-ups. The all-n inequality and its Lean proof remain open. PR 201083 still needs the interior-endpoint child for n≥6. [Round 11](prep/sendov/h1work/s3/ROUND11.md)

- **2026-12-04, round 10 (Claude Code / Opus 5.5).**
  - Worked on the Half Lemma route. No proof and no counterexample: blow-ups and adversarial searches at K = 9, 11, 13, plus the K=33 example, all keep ratio ≥ 1/2.
  - Proved:
    - the substitution bound;
    - the induction needs the Half Lemma only for saturated configurations;
    - the bucket split leaves only 3-flips ((K−2)-twist violations);
    - Lemma U (an unused class gives a partition);
    - a 9-point gadget kills far mixed partitions.
  - Nothing was pushed or published. [Round 10](prep/sendov/h1work/s3/ROUND10.md)
- **2026-12-03, round 9 (Codex).** Proved the weighted inequality for eight centers at every odd K by finite enumeration. A nine-center violation now needs two saturated centers and six half-weights. Found strict eight- and nine-center sinks at K=11 with W=33, above 32 and below 40. The general Deletion Lemma remains open. On December 4 the research branch received commit 9921c0d0 and the desk recorded note #1273820. [Round 9](prep/sendov/h1work/s3/ROUND9.md)

- **2026-12-03, published.** The partial results are now public: https://github.com/SeanHiseman/erdos504-sendov-substitution. It holds a preprint (PDF and HTML), the verification scripts, the notes and a fresh verification log. Local copy: `publish/erdos504-sendov-substitution`.

- **2026-12-03, round 8 (Claude Code).**
  - Read hamiltoneyeinc's transversal reduction. It matches our 12-01 straddler lemmas: their Forced Case 1 is our refuted S′.
  - Added two lemmas about a minimal counterexample (weighted straddle bound, dependency lemma).
  - Closed two routes: per-type relaxation, and contraction of the whole skeleton.
  - The K=13 typed run was killed by the OS memory reaper.
  - See [round 8](prep/sendov/h1work/s3/ROUND8.md).

- **2026-12-03, round 7 (Claude Code, after the Codex session's limit).**
  - Reverified the Codex results and pushed `research/sendov-h1`. Creating the PR still returns 502.
  - Updated the gist.
  - Took the lease on the child `...R1.H1.R1.H2` and posted notes #1078915, #1078921, #1078928 and PLAN #1079077.
  - Three saturated stars: a typed clique count (`s3/typed3.py`) meets the budget exactly at K=7, 9, 11, where the single cover overshot. An all-K reduction is still missing. See [round 7](prep/sendov/h1work/s3/ROUND7.md).

- **2026-12-03, later.** The sharp weighted bound holds for arbitrary
  configurations with four centers of weight 2^(m-2), hence for all
  substitutions with up to seven centers. K is unbounded in both results.
  See [the four-center argument](prep/sendov/h1work/s3/FOUR_STARS.md).

- **2026-12-03.** PR 174901 merged; the geometric reduction and its
  axiom footprint check locally. Work now targets its sharp discrete
  child `Erdos504.erdos_504.variants.sendov.R1.H1.R1.H2`. The narrow
  center case holds for every odd K by hand, and exact enumeration covers
  six-center substitutions for every odd K. A single example rules out
  two-colour partitions even with nonadjacent junctions allowed. The
  single-subset Half Lemma remains open. See [round 6](prep/sendov/h1work/s3/ROUND6.md).

- **2026-12-02, round 5.** Explicit D(33) configurations refute Lemma DS
  and the adjacent two-colour strengthening of the Half Lemma. The sharp
  discrete bound holds for substitutions on up to four centers at every
  odd K≥5, and a finite enumeration extends this to five centers.
  The ordinary Half Lemma and general H1 remain open.
  See [round 5](prep/sendov/h1work/s3/ROUND5.md).

- **2026-12-02:** The combinatorial statement is verified exactly for n = 5 and n = 6: **L(9) = 20, L(11) = 40**, by a clique + CEGAR method that takes seconds. The K=11 result is cross-checked by SAT-free backtracking for the cores and by five SAT solver/encoding pairs for the clique part. Still no general proof. The fiber / sub-multiplicativity lemma is refuted, and the pure 1-D overshoot grows with K (ω(13) ≥ 84). See FINDINGS §5.
- **2026-12-02 (later):**
  - Results shared in a public gist: https://gist.github.com/SeanHiseman/285e10e8d7a0c6bf62909bc1f3281b73. The board note is blocked because H1 is off the desk ("reported_solved_elsewhere").
  - New route, the **Half Lemma** (FINDINGS §5c): contracting two junctions leaves ≥ N/2 points valid in D(K−2), so L(K) ≤ 2L(K−2) ⇒ H1. Its 2-colouring form holds exhaustively at K=7 and on all samples up to K=11, N=40.
  - Proved: the contraction criterion, and L(2k) ≤ 2^k for even K.
  - L(13) ≤ 80 (n=7) is unfinished: the faster CEGAR (`s3/cegar3.py`) reached 270 iterations before it was stopped for low memory (FINDINGS §5d).
- **2026-12-02 (evening):** still no general proof. New this round (FINDINGS §5c):
  - A hand classification of bad pairs. Under adjacent J, T compresses iff it has no flat triple in the two 4-windows around c.
  - Every minimal obstruction found is a pentagon along c, but "pentagon-free ⇒ 2-colourable" is false (K=7, N=7).
  - Refuted: DS0 (K=9), Pair-Split (K=7), Lemma DS at the min-straddler class, local and height-based colouring rules, and averaging over J.
  - `s3/mycard.py` replaces the blocked pysat.card / RC2 DLLs.

- **2026-12-01:** H1 reduces, via H2's potential with M = 2n−1, to a purely combinatorial statement L(2n−1) ≤ 5·2^(n−3). It is about labelled linear orders, with conditions betweenness, middle gap ≥ 2, and a twist condition on labels 0 and K−1. It is SAT-verified for n = 3 and 4. No general proof yet. Details, tested lemmas and scripts are in `prep/sendov/h1work/FINDINGS.md`.
