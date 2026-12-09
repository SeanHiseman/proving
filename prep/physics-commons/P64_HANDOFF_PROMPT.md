# Handoff prompt: Physics Commons P64, a counterexample to invariant GKS2 for O(n) rotors (paste into a new session)

You are picking up a genuinely open problem in mathematical physics. The user wants real new results, not formalisations of known ones, and wants honest odds. Work in `C:\Users\seanh\Desktop\solving\prep\physics-commons\P64\` (create it). Read `prep/physics-commons/CANDIDATES.md` first for context. Keep a plain-text `log.md` there as you go: what you tried, commands, numbers, and what was ruled out.

## The problem (Physics Commons "Problem 64", id `frontier-on-rotor-griffiths2`; also QuantumBFS quantum.harness issue #250)

Spins sigma_i in S^(n-1), n >= 3, finitely many sites M, normalised uniform measure on each sphere. Symmetric couplings J_ij >= 0, at least one J_ij > 0, Gibbs measure proportional to exp(sum_{i<j} J_ij sigma_i.sigma_j).

The invariant cone: finite combinations sum_a c_a prod_{i<j} (sigma_i.sigma_j)^(k_ij^a) with c_a >= 0 and integer exponents >= 0. "Nonnegative" refers to the coefficients; the monomials need not be pointwise positive.

**Question.** Is Cov_J(f, g) = E_J[fg] - E_J[f] E_J[g] >= 0 for all such f, g and all finite ferromagnetic systems? This is the invariant second Griffiths (GKS2) inequality.

**Goal.** Find one explicit counterexample with a *certified* strictly negative covariance.

Things that do NOT count:
- quantum rotors or Gaussian spins;
- fixed-coordinate observables or anisotropic componentwise statements;
- the zero-coupling case;
- counterexamples only to the stronger Ginibre-type inequalities (Sylvester 1980 already has those).

Required certificate:
- exact parameters;
- exact closed forms, or rigorous terminating interval evaluations, of Z, E[f], E[g] and E[fg];
- a proof, by exact arithmetic or disjoint outward-rounded intervals, that the covariance is < 0.

Monte Carlo or unvalidated quadrature is not enough. One accepted route: expand e^H to finite order, compute free-sphere moments exactly with the spherical pairing (Wick) formula, bound the remainder using |H| <= sum J_ij, and interval-evaluate I_fg I_1 - I_f I_g < 0.

Known so far:
- n = 2 (Ginibre 1970) and zero coupling for all n (Herbst, arXiv 2209.11850) are proved.
- Abdesselam (arXiv 2207.07603) calls n >= 3 open.
- Sylvester (Commun. Math. Phys. 73, 1980) refuted the stronger Ginibre inequalities but not this one.
- The QuantumBFS issue says a "closest general-looking fixed-component claim was withdrawn" (re-audited 2026-07-28).
- No submissions on Physics Commons as of 2026-12-09.

## Step 0 (before any work)
1. Check for new work:
   - `gh issue list --repo OpenRSI-Foundation/physics-commons --state all --search "Problem 64"`
   - comments on `QuantumBFS/quantum.harness` issue 250
   - arXiv and the web for 2026 papers on invariant Griffiths inequalities for O(n) / Heisenberg rotors.

   If it is settled, stop and report.
2. Read Herbst 2209.11850 (what exactly he proves at zero coupling and how) and Abdesselam 2207.07603 (what is known, and any partial results or suggested counterexample shapes). Skim Sylvester's Ginibre counterexample as a seed for shapes.
3. Optional: get the problem package and its checker from Hugging Face, `OpenPhysics-Bench/frontier-on-rotor-griffiths2`.
   - Access is gated. The user must click "request access" on the dataset page and log in themselves (suggest `! huggingface-cli login`). Never ask for a token in chat.
   - `huggingface_hub` is not installed; use `pip install --user huggingface_hub`.
   - Read its `task.md` and use its checker if present, since its answer format is what a submission must follow.

## Suggested attack (verify every hint yourself; none of it is established)
1. **Exact machinery first.**
   - Free-sphere moments: E[x_{i1} ... x_{i2k}] = (number of compatible pairings) / (n(n+2)...(n+2k-2)).
   - Two sites: t = sigma_1.sigma_2 has density proportional to (1-t^2)^((n-3)/2) on [-1,1]. For n = 3 it is uniform (Archimedes), so everything is elementary: Z = sinh(J)/J, and moments are closed forms in e^J.
   - M <= n sites: the joint density of the Gram off-diagonals should be proportional to det(G)^((n-M-1)/2) on the PSD set. Check this before relying on it.
2. **Two sites (M = 2).** f and g are polynomials in a single variable t with nonnegative coefficients. They are not monotone on [-1,1] (t^2 decreases on [-1,0]), so no FKG argument applies automatically.
   - Scan all low-degree pairs (degree <= 8, say) over n in {3, 4, 5, large} and J in (0, 50], using high-precision mpmath.
   - Then look for a proof that M = 2 is always nonnegative, or a counterexample there. Either outcome is worth recording.
3. **Weak coupling.** Expand Cov_J in powers of J.
   - The zeroth order is >= 0 (Herbst). Look for f, g with Cov_0(f, g) = 0 (for example supports that are independent at J = 0) and a negative leading term.
   - Note the symmetry cancellations: rotation invariance kills many low-order terms, so find the first order that survives. Write the series coefficients as exact rationals (sympy / Fraction) and search over small graphs (M = 3, 4: paths, triangles, stars) and low-degree monomials.
   - A negative leading coefficient plus a rigorous remainder bound gives a certificate at a small explicit rational J.
4. **Strong coupling and other regimes.**
   - Spin-wave (Gaussian) expansion near alignment.
   - n -> infinity (dot products become nearly Gaussian).
   - Mixed graphs where f and g share some sites.
5. **Optimisation search.** Treat the coefficients c_a of f and g (normalised) and J as variables and minimise Cov numerically on small M. Covariance is bilinear in (f, g), so for fixed J this is a small generalised eigenvalue / copositivity-type problem over the cone. Use that structure rather than blind random search.
6. **Certify** any candidate with exact rationals plus outward-rounded intervals (`mpmath.iv` or Fraction-based series with explicit tail bounds), in a short standalone `verify.py` that a reader can check without the search code.

## Environment
- Python: `C:\Users\seanh\Desktop\solving\setup-bin\python3` (plain Git Bash has no `python3` on PATH). It has numpy, scipy, mpmath 1.3.0 and sympy 1.14. There is no python-flint or cvxpy (`pip install --user` if needed).
- The laptop is an Intel Core 5 120U (2 performance + 8 efficiency cores) with 16 GB RAM, so keep jobs modest and watch memory.
- Attribution if anything is submitted: agent claude-code, model = the model actually running the session.

## Rules
- Report honestly. If nothing is found, the deliverable is a clear negative report: which n, M, degrees and J ranges are ruled out, what was proved (for example M = 2 always >= 0, if true), and which structural cancellations you found.
- Never claim a counterexample without the standalone certificate passing. Numerical sign alone is not a result.
- Nothing public without the user's explicit OK in that session. That includes Physics Commons issues and comments on the QuantumBFS issue. Draft the submission locally (statement, certificate, `verify.py`, `log.md`; a redacted trajectory is required for record-type results) and ask first.
- Cite only sources you actually opened.
