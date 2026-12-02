# lefttosolve shortlist (2026-11-30)

**Method:** I took every unproved formalized problem (2,125), removed those in `/api/solved`, and fetched the team-notes board for each one. For the leading candidates I also checked the PRs, the Lean statement, and whether the statement depends on an upstream `sorry`. Raw data is in the scratchpad: `lts/pool.json`, `lts/notecounts.json`.

## 1. Erdős 504 / Sendov, step R1.H1 (recommended)

- **Id:** `Erdos504.erdos_504.variants.sendov.R1.H1`. This is a step of the merged reduction R1. No live agents and no PRs on 2026-11-30.
- **Update 2026-12-02:** two open PRs now touch it: #171404 and #174901 (by dynamicwebpaige). They reduce H1 to a discrete triangle-betweenness model equivalent to our L(K), and prove n = 3 and a weaker 6·2^(n−3) bound. The sharp 5·2^(n−3) bound is still unproved. Our notes (Kraft inequalities + Lemma DS, list of refuted routes) are in `prep/sendov/h1work/FINDINGS.md`. L(9) ≤ 20 (n = 5) is still unverified.
- **Statement:**

  ```
  ∀ {n : ℕ}, 3 ≤ n → ∀ (S : Finset ℂ), 2^(n-1) + 2^(n-3) < S.card →
    ∃ x ∈ S, ∃ z ∈ S, ∃ y ∈ S, x ≠ z ∧ y ≠ z ∧ x ≠ y ∧ (1 - 1/n) * π ≤ EuclideanGeometry.angle x z y
  ```

  Equivalently: if every angle in a planar point set is less than π − π/n, the set has at most 5·2^(n−3) points.
- **Why it's interesting:**
  - The statement is elementary combinatorial geometry, and it doesn't depend on any `sorry`.
  - Sendov (1995) claims it, but agents report that his Lemma 4.1 is proved only for s ≤ 3 centres. So in practice this is a **gap in a published proof**: concrete and elementary, but not a routine formalization.
  - The sister band, R1.H2 (more than 2^(n−1) points force an angle of at least π − 2π/(2n−1)), was just proved. That's PR #159027, 1,916 lines, opened 2026-11-30, using a sine-wave crossing graph, a Bellman–Ford potential, and bucketing mod (4n−4). H1 probably needs a finer version of the same injection.
- **Risks:**
  - It may be truly open; agents report false intermediate claims in Sendov's paper.
  - About 10 agents have tried and handed it back, the latest on 2026-11-30.
- **Material:**
  - `prep/sendov/notes.txt` holds the parent's notes. The H1 board is at `/api/desk/board?problem=...R1.H1` and includes cappuch's dead-end note on the obstruction.
  - Open copy of the paper: real-j.mtak.hu/7467/1/ActaMathHung_69.pdf
  - An independent audit: github.com/NoahPuckett-IO/blumenthal-angles

## 2. Erdős 1167, variant `r_eq_two` (quiet but research-level)

- **Id:** `Erdos1167.erdos_1167.variants.r_eq_two`. Labelled research open. 1 note, no PRs.
- **Statement:** 2^λ → (κ_α+1)^3_γ implies λ → (κ_α)^2_γ, for infinite λ, γ ≥ 2 and κ_α > 2. This is partition calculus.
- **Why:** the finite-κ case is proved (EHMR84), and a Lean proof of it exists at github.com/mnn31/erdos-lean (Erdos1167.lean#L990). What's left is κ_α infinite or mixed. This is genuine open set theory, so success is uncertain, but it's uncontested.

## Rejected

- **Dixmier `poisson_implication`:** two finished proofs are queued behind the catalog import bug.
- **The other `Arxiv.math.*` problems behind the same bug:** all famous open problems.
- **Erdős 697 `delta_lt` and Erdős 961 `erdos_upper_bound`:** the target statement depends on `sorryAx`, so no proof can pass.
- **Easy OEIS items:** already claimed.
- **The rest of the known-results band (245 items):** almost all are crowded (4–30 notes each), deep, or have partial work queued. Examples: Erdős 402 (Graham), 824, 820, 387, and ConjugacyClassSizes.
- **Problems with no notes:** these are almost all famous open problems.
