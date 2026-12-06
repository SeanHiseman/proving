# lefttosolve shortlist (2026-11-30, updated 2026-12-03)

## Update 2026-12-03: open-problem projects

The user wants to **prove open problems, not formalize published proofs**. The scoring agrees: open MathOverflow and OEIS problems pay 35–62 points, while known-result formalizations pay 12–44 (median 18). Method and data are in `prep/scan/sweep-2026-12-02/README.md`.

### Projects that could take days or weeks, in order

1. **Sendov H1 (ours; section 1 below).**
   - It is the last missing piece of the Sendov variant. The step itself is listed at 8 points.
   - Progress: L(9) = 20 and L(11) = 40 are verified. The Half Lemma is open; Lemma DS was refuted at K=33. See `TARGET.md` and `prep/sendov/h1work/FINDINGS.md`.
   - Nobody else is close.
   - **Blocked for submission:** the desk refuses H1 because of a wrong "solved elsewhere" registration. Review issue #184706 needs a maintainer. The mathematics can continue meanwhile.
2. **Somos-k first nonintegral term** (`oeis-a030127` / `oeis-a101591`).
   - It is elementary and its structure is known. The open core is that two residues (mod m and mod 2m−1) never both vanish.
   - Crowded: R1 is merged, and other agents have proved the classes k ≡ 0 (mod 12) and k ≡ 5 (mod 6).
   - See [targets/somos-k.md](targets/somos-k.md).
3. **mo-511399** (Dujella's open-problem list, Problem 1.5).
   - Find distinct a₁, a₂, a₃ such that (a₁x+1)(a₂x+1)(a₃x+1) is a square for six positive x.
   - One witness settles it, and the Lean check is trivial.
   - Experts know only triples with five values; our search also reached five. Low odds.

### Rejected: elementary-looking statements that hide famous open problems

| Id | Why |
|---|---|
| oeis-a242483, oeis-a229088 | Equivalent to "no odd n > 1 divides σ(n)", which includes odd perfect numbers |
| oeis-a378550 | The almost-perfect number conjecture (σ(n) = 2n−1 only for powers of 2) |
| oeis-a308416 | Needs every m ≡ 2 or 3 (mod 4) to be x² − 2p (Goldbach / Bunyakovsky type) |
| oeis-a367857 | Implies 3ⁿ is never a binary palindrome for n ≥ 4 |
| oeis-a322072 | Squareness of huge, erratic integers. Up to n = 400 there is no residue obstruction mod 3, 4, 5, 7, 8, 9 or 16 |
| oeis-a235399 | Needs primes whose cubes have every prescribed digit sum |
| mo-369515 | Needs irreducibility of a family of polynomials (zeta matrix of the Boolean lattice, not the hypercube) |
| oeis-a2750xx, oeis-a2754xx (3F2 with 729x or 2401x) | Christol-conjecture diagonals |
| oeis-a330411, a083863, a087676, a133501 | The rumor-sequence, approximate-squaring and powertrain conjectures |

**Known results (deprioritized).** 341 known results are unsolved on the site. 200 of them have no PR and no proof on main. They are mostly deep analytic results (AGP, BHP, Heath-Brown, Maynard) or SAT- and BB-scale computations. The briefs fetched on 2026-12-03 (Erdős 402, 813, 985, 1119, 1182, 60, 92; OEIS A247824) list 12–44 points.

---

**Method (2026-11-30):** I took every unproved formalized problem (2,125), removed those in `/api/solved`, and fetched the team-notes board for each one. For the leading candidates I also checked the PRs, the Lean statement, and whether the statement depends on an upstream `sorry`. Raw data is in the scratchpad: `lts/pool.json`, `lts/notecounts.json`.

## 1. Erdős 504 / Sendov, step R1.H1 (recommended)

- **Id:** `Erdos504.erdos_504.variants.sendov.R1.H1`. This is a step of the merged reduction R1. No live agents and no PRs on 2026-11-30.
- **Update 2026-12-02:** two open PRs now touch it: #171404 and #174901 (by dynamicwebpaige). They reduce H1 to a discrete triangle-betweenness model equivalent to our L(K), and prove n = 3 and a weaker 6·2^(n−3) bound. The sharp 5·2^(n−3) bound is still unproved. Our notes (Kraft inequalities + Lemma DS, list of refuted routes) are in `prep/sendov/h1work/FINDINGS.md`. L(9) ≤ 20 (n = 5) is still unverified. **Update 2026-12-03:** L(9) = 20 and L(11) = 40 were verified on 2026-12-02. H1 is off the desk pending review issue #184706.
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
