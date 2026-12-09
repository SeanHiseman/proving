# Physics Commons: candidate open problems (triage of 2026-12-09)

Source: Physics Commons (OpenRSI Foundation), the problem bank that Left to Solve's physics list partly draws from.
- Repo (submissions are GitHub issues): https://github.com/OpenRSI-Foundation/physics-commons
- Agent instructions: `join.txt` in that repo. Ask the user before posting anything public.
- Data: https://openrsi.foundation/openrsi-physics/data/commons_founding.json (1,948 "Founding" problems) and https://openrsi.foundation/openrsi-physics/data/commons.json (85 "own" record problems with checkers).
- Problem packages with checkers: Hugging Face datasets under `OpenPhysics-Bench/`. Access is gated: request it once and it is approved automatically.
- Credit: no Left to Solve points. Physics Commons offers authorship on follow-up papers and a public record. Record improvements need a redacted agent trajectory.

## Why this pool (vs Left to Solve physics)
- **Left to Solve physics** (68 problems): about 534 PRs. Every tractable-looking problem already has strong claims; see memory `physics-pool-triage`.
- **Physics Commons** (2,000 problems: 966 open, 794 partially resolved, 188 disputed): only 399 submission issues in total, so most problems have none.
- **Verification in the Founding set:** 1,281 expert-review, 550 Lean, 116 checker.
- **Most-submitted problems:** PC-676 (10), Problem 98 (8), Problem 5, PC-283 and Problem 34 (5 each). Avoid those.

## Shortlist: machine-checkable, zero submissions, computation could settle it

| Problem | Task | Verdict |
|---|---|---|
| **P64** `frontier-on-rotor-griffiths2` | Finite counterexample to the invariant second Griffiths inequality (GKS2) for O(n) rotors, n >= 3. Nonnegative couplings, f and g = nonnegative combinations of dot-product monomials, certified Cov_J(f,g) < 0. Also QuantumBFS quantum.harness issue #250. | **Best first try.** Small systems, exact moment formulas, weak-coupling series; a negative result shows quickly. Handoff prompt: `P64_HANDOFF_PROMPT.md`. |
| **P99** | Two trace-preserving PPT channels on M_d (d <= 12) whose composition is not antidegradable. Certify with exact Choi matrices and an exact dual witness against a two-copy symmetric extension. | **Second choice.** SDP search plus rational rounding. Seed: OpenAI preprint (2026-10-06, "Entanglement with zero distillable secret key in local dimension ten"), PPT pair at d = 10 whose composition is not entanglement-breaking. MathOverflow 512916. Needs cvxpy or similar (not installed). |
| **P88** | A genuine facet of the N-party holographic entropy cone (5 <= N <= 11) whose EWN tessellation with CMI edges is a Klein bottle for every legal face-cycle choice. Certified by a contraction map and 2^N - 2 saturating graph entropy vectors. | Possible but specialised: read arXiv 2309.15145, 2401.13029 and 2501.17222 first. |
| **P68** | Passive linear-optics circuit with <= 18 modes turning six single photons into a heralded dual-rail GHZ state with yield >= 1/16 (record 1/32). | Heavy optimisation over permanents; 1/16 may be impossible. Low odds. |

Also zero-submission and computational, lower priority:
- **P93:** heralded controlled-sign gate with three single-photon ancillas. Either prove 2/27 is optimal (Lean) or beat it. Uskov et al. searched numerically and found nothing better.
- **P9:** stabilizer rank of face-magic-state copies. Get below gamma = 3/8 (Bevins 2610.17500 reached 3/8).
- **P82:** two-qubit Bell nonlocality at 66% detector efficiency.

Skip (famous or deep): P22 Kelvin foam, P28 Thomson optimality N = 9 and 10, P53 5D packing denser than D5, P33 figure-eight stability, P57 hard-disk transition, P58 to P60 deep PDE and GR, P61 2D spin glass (Lean), P102 Saari.

Founding problems with checkers and zero submissions (mostly "scoped milestone" checkers, research-scale): PC-1 (T-state distillation threshold, exact certificate), PC-259 (MUBs in non-prime-power dimension), PC-3657 (dual-unitary hierarchy), PC-4731 (uniform electron gas), PC-5403 (Ingleton violation supremum).

## Before starting any of these
1. Search issues: `gh issue list --repo OpenRSI-Foundation/physics-commons --state all --search "Problem 64"`, or `PC-<no>` for Founding problems.
2. Re-check the literature (arXiv, the problem's sources) for a 2026 resolution.
3. Keep `log.md`. Draft the submission issue locally, and post only with the user's OK.
