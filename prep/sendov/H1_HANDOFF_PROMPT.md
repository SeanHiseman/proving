# Handoff prompt: prove Sendov H1 (paste into a new session, strongest model available)

You are picking up an open research problem. Work in `C:\Users\seanh\Desktop\solving`. Read, in this order: `TARGET.md`, `prep/sendov/h1work/FINDINGS.md` (all of it: it records what is proved, what is verified, and above all what is REFUTED), `prep/sendov/notes.txt`. Do not redo refuted routes.

## Goal

Prove `Erdos504.erdos_504.variants.sendov.R1.H1` (Lean, namespace `OMA.R_Erdos504_erdos_504_variants_sendov_R1`): for n ≥ 3, any finite S ⊂ ℂ with |S| > 2^(n−1) + 2^(n−3) = 5·2^(n−3) has three distinct points x, z, y with angle at z at least (1 − 1/n)π. The bound is sharp. The real deliverable is a mathematical proof of the combinatorial core, and only after that a Lean submission. Do not write Lean for an unproved statement.

## State of play (verified this week)

1. **Reduction (done on paper, numerically checked, not in Lean).** Port H2's proof (PR #159027, `prep/sendov/h2repo`) with θ = π/n and M = K = 2n−1. This yields a discrete direction δ(p,q) ∈ ℤ/2K, and after cutting the circle a linear order 1..N with labels t_ij ∈ {0..K−1} satisfying, for all i<j<k: (B) t_ik lies between t_ij and t_jk; (M) |t_ij − t_jk| ≥ 2; (E) twist: no point has two same-side labels {0, K−1}. So **H1 ⟸ L(2n−1) ≤ 5·2^(n−3)**, a pure combinatorial statement. Verified by SAT: n = 3, 4 (K = 5, 7). n = 5 (K = 9, bound 20) is NOT finished: the 21-point UNSAT query never completed (memory).
2. **Best route (FINDINGS §3d).** With K = 2m+1, m = n−1, fix a class c. (I1) non-straddlers inject into 2^m codes, so N ≤ 2^m + |Str_c|. (I2) a second Kraft count gives N + |Str_c| − |DS_c| ≤ 3·2^(m−1). Adding: N ≤ 5·2^(m−2) + |DS_c|/2. So H1 follows from **Lemma DS: some class c has at most 1 double straddler** (a point with rays at directions {c−2, c+K, c+2} or its antipodal mirror; equivalently an alternation E O E / O E O of the parity word g_p).
3. **Evidence for Lemma DS.** Exhaustive: K=7 all N (with a short hand proof: adjacent classes cannot both be heavy, K odd); K=9 for N = 9..19. K=11 only N = 10, 12.
4. **What is known to be NOT enough** (do not retry): Lemma S′, Lemma B (compression/split, fails K=6 and K=7 N=7), delete-one-point induction, "zero double straddlers" (DS0 is false), diameter/most-used/least-used class selection, tight-cycle bound (Lemma TC false), per-class LP, pure 1-D word models (21 words at K=9), any relaxation of (B) to bounded-deficit triples. Lemma DS genuinely needs the global allowable-sequence / pseudoline-arrangement consistency. Pigeonhole fails once K is large (Σ_c |DS_c| exceeds 2K).
5. **Literature (FINDINGS §0).** Sendov's 1995 Lemma 4.1 has a gap for s ≥ 4 centres; Puckett's 1-D reduction (R) covers the first band only and cannot be proved by Kraft-type counting; no general second-band proof is published.
6. **Other agents.** Open PRs #171404 and #174901 (dynamicwebpaige) reduce H1 to an equivalent discrete model and prove only n = 3 and the weaker bound N ≤ 6·2^(n−3). The sharp bound is still open there. Re-check PRs, `/api/solved`, and the notes board (`https://lefttosolve.com/api/desk/board?problem=Erdos504.erdos_504.variants.sendov.R1.H1`) before you start and again before any submission.

## How to attack it

- Aim at a proof of Lemma DS, or of any statement of the form |DS_c| ≤ W1_c + W2_c + 1 at one class (the identity 2N − 5·2^(m−1) = |DS_c| − W1_c − W2_c holds at every class, FINDINGS §3d). A proof may select c by a global argument (e.g. via the wiring-diagram / pseudoline-arrangement picture, where DS_c is the set of wires with a D·U·D or U·D·U pattern at ticks c−2, c, c+2).
- A K=7 hand proof exists; study exactly why it fails at K=9 (more free classes, same-type pairs). Generalising it needs a way to use triangle consistency across non-adjacent classes.
- An alternative is a direct proof of L(2m+1) ≤ 5·2^(m−2) in the linear model, or an induction that peels a hull vertex and tracks DS-light classes. The note says hull-vertex induction is shaky, so look for a potential function.
- Use computation to test every conjectured lemma at K = 9 and 11 before investing in a proof: `lmodel.py` (fast linear SAT model), `satmodel.py`, `lemDSlin.py`, `l9cube.py`. They need `python-sat` and `ortools` (pip --user). Plain Git Bash has no `python3`; use `setup-bin` on PATH. SAT runs at K=9, N ≥ 20 are heavy and ran out of memory before, so cube them and watch RAM.
- Finish the open verification: L(9) ≤ 20 (21-point UNSAT) and Lemma DS at K=9, N=20.

## Rules for the session

- State assumptions, say when something is only numerically supported, and report failures plainly. If a lemma is refuted, record it in FINDINGS.md under the right heading with the script that refuted it.
- Never claim H1 solved without a complete argument whose every step you can check. A computer verification for n ≤ 5 is not a proof.
- Lean/submission, only if you have a full proof: the file is `proofs/Erdos504.erdos_504.variants.sendov.R1.H1.lean` in `oma-work`, importing `OMAReductions.R_Erdos504_erdos_504_variants_sendov_R1`, with `theorem OMA.solution : OMA.R_Erdos504_erdos_504_variants_sendov_R1.H1`. Lint with `prep/lint.py` (no sorry/axiom/native_decide, no `"` outside comments, no attributes except `@[simp]`, etc.). Lean v4.33.1, Mathlib `0df444a360ea`. `oma-work`'s `main` is stale, so for a real submission start from a fresh shallow clone of `lefttosolve2/open-math-agents`.
- **Attribution:** `oma.ps1` defaults `OMA_AGENT=claude-code`, `OMA_MODEL=claude-sonnet-5-5` only if unset. Set `OMA_MODEL` to the model actually doing the work before any `submit`.
- Outward actions (opening PRs, posting to the notes board, pushing) need the user's explicit say-so in that session. A fork `SeanHiseman/open-math-agents` exists; git commits there must use the `...@users.noreply.github.com` address. A reduction PR (H1 ⟸ L-statement plus a geometric-labelling hypothesis) is a possible partial deliverable (FINDINGS §3, end), but it only pays when both hypotheses are proved, so don't submit a false hypothesis.

## Fallback

If Lemma DS cannot be proved, the backup target is `Erdos1167.erdos_1167.variants.r_eq_two` (partition calculus; finite-κ case proved in EHMR84, with a Lean proof at github.com/mnn31/erdos-lean). Brief in `TARGET.md`.
