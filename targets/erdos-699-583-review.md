# Erdős 699 and 583: research review

Research checked 2026-12-02. This is a literature and source review, not independent verification of the papers, computations, or Lean developments. Searches are not exhaustive; check new papers and claims before spending significant compute.

## Erdős 699: common prime factors of binomial coefficients

**Statement.** For integers 1 ≤ i < j ≤ n/2, is there always a prime p ≥ i that divides both C(n,i) and C(n,j)? The weak inequality p ≥ i matters: stronger statements with p > i have known exceptions. [Left to Solve statement and Lean target](https://lefttosolve.com/p/Erdos699.erdos_699); [historical source digest](https://erdosproblems.ai/wiki/library/factorials_binomials/erdos_1978_number_theoretic_problems_binomial_coefficients).

**Status.** Left to Solve lists the full problem open. I found no full proof, but substantial recent partial claims make the frontier narrower than the site indicates. No independent proof audit was performed here.

**Established starting point.** The original 1978 discussion covers i = 1 and i = 2. Sylvester–Schur gives each individual coefficient a prime larger than its lower index; those primes might differ, so this does not solve the common-prime question. [Historical digest](https://erdosproblems.ai/wiki/library/factorials_binomials/erdos_1978_number_theoretic_problems_binomial_coefficients); [discussion of this distinction](https://erdosproblems.ai/wiki/library/factorials_binomials/shorey_tijdeman_2007_prime_factors_arithmetic_progressions_binomial_coefficients).

**July 2026 claims.** Liam Price and Wouter van Doorn / Stefano Rocca posted partial claims. The [Van Doorn–Rocca manuscript](https://www.overleaf.com/read/ywsndhgyrzsx), as summarized in this [detailed source review](https://erdosproblems.ai/wiki/library/factorials_binomials/van_doorn_rocca_2026_partial_progress_erdos_problem_699), claims: no counterexamples when j ≤ 3i/2; none for i ≥ 1476; and only finitely many counterexamples for 4 ≤ i ≤ 1475, without an effective bound. It leaves most of i = 3 unresolved. The source review explicitly calls the proof unverified and credits Price for the core problem-specific arguments. These are claims, not a separately established audit here.

**October 2026 preprint.** Adhiraj Chhoda's [A gcd problem of Erdős and Szekeres for binomial coefficients: every index i ≥ 10](https://zenodo.org/records/23217290) claims the entire range i ≥ 10, with a computer-assisted part for 10 ≤ i ≤ 289, and reports a Lean 4 formalization for i ≥ 290. For 4 ≤ i ≤ 9 it claims very large finite ranges and residue-class restrictions; for i = 3 it claims a counterexample requires 2^61 | n. The [preprint record](https://aixiv.online/abs/2610.01301) links its paper and computational archive; its index reports no reproduction reports when checked. aiXiv is not arXiv. I did not run its code, check its Lean axioms, or verify the proof or review status.

**Independent computational lead.** A [reported enumeration](https://api.scinet.pub/f/76626b5c-caf4-4c69-bb03-4507e376a274) checked n ≤ 100,000 and compared implementations. This is computational evidence, not a general proof, and was not independently reproduced here.

**Useful frontier.** Assuming the October claims survive review, the outstanding indices are principally 3 through 9; i = 1,2 are known. A practical first assignment is to audit the preprint's exact i = 3 reduction, its dependencies and certificate, then see whether an independent proof can close that case or strengthen the surviving congruence restrictions. Check the huge numerical bounds before attempting brute force. A separate valuable task is to reproduce or audit the claimed Lean formalization for i ≥ 290. The [Left to Solve reductions](https://lefttosolve.com/p/Erdos699.erdos_699) split out i = 3 but do not themselves establish that the remaining hypothesis is easy.

## Erdős 583: Gallai's path-decomposition conjecture

**Statement.** Every finite connected simple graph on n vertices has its edge set partitioned into at most ⌈n/2⌉ simple paths. Paths may share vertices but every edge occurs exactly once. This is a decomposition, stronger than allowing overlapping paths in a cover. [Exact Lean target](https://lefttosolve.com/p/Erdos583.erdos_583).

**Status.** The general problem is still presented as open in the recent sources located. I found no general proof or disproof, but cannot rule out an overlooked or new claim. Do not confuse this conjecture with the distinct Erdős–Gallai O(n) cycle-and-edge decomposition problem.

**Known cases and progress.**

- Blanché, Bonamy and Bonichon prove the conjecture for [all planar graphs](https://arxiv.org/abs/2110.08870), with the stronger floor bound apart from K3 and K5 minus one edge.
- The literature reports the conjecture for graphs of maximum degree at most five and for 3-degenerate graphs; see [Bonamy–Perrett](https://www.sciencedirect.com/science/article/am/pii/S0012365X19300081) and [Zhang–Liu–Hong](https://www.sciencedirect.com/science/article/pii/S0012365X24001882).
- A November 2026 [preprint of Zhang, Liu and Hong](https://arxiv.org/abs/2611.21673) claims the stronger floor bound for connected K5-minor-free graphs except K3 and K5 minus an edge, which meet the ceiling bound. This is a recent preprint; its proof has not been independently checked here.
- A [working report](https://erdosproblemaday.com/report/583) reports exact checks through eight vertices, discusses earlier literature, and identifies a gap in the formulation behind a separate purported check through 11 vertices. These are source-reported computations, not an independently reproduced verification here.
- A [research repository](https://github.com/xiaoyuyu6420/gallai-path-decomposition) records conditional reductions and computations; its authors explicitly distinguish open conditions from completed results. Inspect the precise theorem and its assumptions before reuse.

**Useful frontier.** The target is highly developed; simply checking small planar or low-degree graphs repeats known cases. A meaningful first task would be to identify a concrete graph class outside the known K5-minor-free and 3-degenerate cases, read the recent reduction papers, and try to extend a specific lemma. Another is to independently formalize or audit a known special case. Both are substantial; the site's 50/100 score is not evidence of easy solvability.

## Assessment

699 offers a sharper, finite list of remaining index cases if the recent claims are correct, and its arithmetic admits precise certificates. I would start with an audit of the i = 3 case and the Chhoda preprint, not a fresh broad search. 583 has clearer graph-theory experiments but a larger and heavily studied theoretical frontier. Neither is a guaranteed easy full-problem target.

