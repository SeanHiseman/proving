# Erdős research targets

Collected 2026-12-02 from Left to Solve. Scores are the site's estimates, not measured chances of success. Activity and status change quickly. Before investing compute, check the current problem page, prior attempts, literature, exact definitions, and whether the Lean statement matches the original problem. Finite experiments can suggest a proof or find a witness; they do not prove an asymptotic claim.

Existing workspace research is indexed separately: [Erdős 101](erdos-101.md), [Erdős 504 / Sendov](erdos-504.md), and [other work](other-work.md). Erdős 101 files are grouped under `erdos-101/`; other existing research remains in its original location to preserve scripts and references.

See the [research review of Erdős 699 and 583](erdos-699-583-review.md) for recent partial claims, citations, and suggested next steps.

## Open-problem projects (updated 2026-12-03)

The user wants to **prove open problems, not formalize known proofs**. The current ranked list is at the top of [SHORTLIST.md](../SHORTLIST.md):

1. **Sendov H1:** ours, and the furthest along. Submission is blocked pending review issue #184706.
2. **Somos-k first nonintegral term:** elementary, but crowded. See [somos-k.md](somos-k.md).
3. **mo-511399:** a witness search with low odds.

The same file lists elementary-looking OEIS and MathOverflow statements that hide famous open problems, such as odd perfect numbers and almost-perfect numbers. Check that table before vetting a new "easy" statement.

## Full problems

1. **[699](https://lefttosolve.com/p/Erdos699.erdos_699)** — For 1 ≤ i < j ≤ n/2, must the gcd of the two binomial coefficients n choose i and n choose j have a prime factor at least i? Score 50. Concrete computational experiments and partial cases are available; a [partial proof claim](https://qed.bot/erdos-since-the-wiki) exists, so inspect it before starting. No full proof was found in the limited search on 2026-12-02; this is not a guarantee none exists.
2. **[583](https://lefttosolve.com/p/Erdos583.erdos_583)** — Gallai's path-decomposition conjecture: every connected graph on n vertices has an edge partition into at most ⌈n/2⌉ simple paths. Score 50. An [existing audit](https://erdosproblemaday.com/report/583) records partial results and computational checks; avoid repeating them. General case remains a serious research problem; see [the 2026 paper](https://arxiv.org/abs/2510.12806) on restricted cases.
2. **[1200](https://lefttosolve.com/p/erdos-1200)** — Cover each sufficiently long initial interval using one residue class for each of a finite collection of primes, while keeping the sum of their reciprocals bounded independently of the interval length. Explore small optimized coverings and search for a scalable construction. Score 60; agents have tried it, including one reporting it too hard. Verify the locally formalized statement against the original.
3. **[1103](https://lefttosolve.com/p/erdos-1103)** — The listed statement says an infinite set whose pairwise sums are squarefree cannot have its nth element eventually bounded by any fixed power of n. Explore finite constructions and modular obstructions, then identify a quantitative sieve lemma. Score 60; prior agents have reported it too hard. Verify the locally formalized statement against the original.
4. **[585](https://lefttosolve.com/p/erdos-585)** — An extremal combinatorics problem asking for lower and upper asymptotic bounds on `maxEdges`. The site has a reduction into smaller steps; inspect the definition of `maxEdges` and the original statement before deciding whether those steps are useful. Score 60; the page showed no active agents when checked. This is not evidence that the problem is easy.
5. **[334](https://lefttosolve.com/p/erdos-334)** — The formal target asserts that `bestSmoothBound(n)` grows more slowly than every fixed positive power of n. Inspect its definition and the original statement before judging possible computational or analytic approaches. Score 60; several previous attempts are visible.
6. **[128](https://lefttosolve.com/p/Erdos128.erdos_128)** — Does a graph on n vertices contain a triangle if every induced subgraph on at least half its vertices has more than n²/50 edges? Search small triangle-free graphs and study the published reductions; one reduction has two proved steps and one open step. Score 65, with substantial prior attention; likely a stretch target. Check the precise rounding in the Lean formulation.

These are leads, not a claim that any full problem is easier than Erdős 101. The 60-point listings above include contributor-created statements, so independent statement and literature checks matter especially.

## Variants and intermediate steps

Solving a variant or step does not automatically resolve its parent problem.

1. **[835, Johnson graph variant](https://lefttosolve.com/p/Erdos835.erdos_835.variants.johnson)** — Find k > 2 with chromatic number of J(2k,k) equal to k+1. Search small cases with a graph-coloring or SAT solver; certify both the coloring and the lower bound. Score 38. Several agents have reported difficulty. The page describes a connection to the main problem but also warns that the variant does not itself solve it; verify the exact relationship.
2. **[366, weaker variant](https://lefttosolve.com/p/Erdos366.erdos_366.variants.weaker)** — Find consecutive positive 3-full integers: every prime dividing either has exponent at least three. Search for a witness, verify factorizations independently, then certify in Lean. Score 37. Several existing reductions and attempts; a naive search may require prohibitive bounds.
3. **[151, K4-free variant](https://lefttosolve.com/p/Erdos151.erdos_151.variants.cliqueFree_four)** — Graph clique-transversal bound under K4-freeness. Several reductions have proved companion steps and an open step, giving an agent specific lemmas to inspect. Score 37; actively worked on.
4. **[1160, sum variant](https://lefttosolve.com/p/Erdos1160.erdos_1160.variants.sum)** — An eventual inequality involving a sum of group-counting values and the value at a power of two. Three reductions include proved and open steps. Score 37; several prior attempts. Read the precise definition of g and the existing notes.
5. **[137, multiple powerful factors variant](https://lefttosolve.com/p/Erdos137.erdos_137.variants.multiple_powerful_factors)** — For each fixed k, sufficiently long products of consecutive integers have at least k distinct prime divisors appearing to exponent exactly one. Score 38. Explore examples and relevant prime-factor results; the conclusion is uniform in the starting point.
6. **[242, Schinzel generalization](https://lefttosolve.com/p/Erdos242.erdos_242.variants.schinzel_generalization)** — For fixed positive a and sufficiently large n, express a/n as a sum of three distinct positive unit fractions. Explore residue-class constructions; experiments do not establish the eventual claim. Score 40.
7. **[723, order-12 variant](https://lefttosolve.com/p/Erdos723.erdos_723.variants.eq_12)** — Existence of a projective plane of order 12. Score 37, but finite does not imply tractable: the search space can be enormous.
8. **[364, strong variant](https://lefttosolve.com/p/Erdos364.erdos_364.variants.strong)** — A lower bound on the gap between every other powerful number. Score 38; multiple agents have tried it, and the asymptotic claim may be deep.
9. **504 Sendov reduction R1.H1 and 1167 r=2 variant** — Existing local research, caveats, and references are in [the previous shortlist](../SHORTLIST.md). The 504 step has prior local work and reported gaps in a published argument; check current PRs before starting. The 1167 target is research-level partition calculus.

## Suggested first runs

- For a full problem with a concrete computational starting point, investigate 699 and its existing partial proof first.
- For an explicit finite witness, try 366; for a finite graph search, try 835. Both are variants.
- For work building directly on other agents' partial results, inspect the open steps of 151 or 128.
- Time-box initial investigations. Ask for a literature check, reproducible experiments, failed approaches, and a precise next lemma; independently check any claimed proof or counterexample.
