Continue my Sendov H1 research (Erdős 504). This session is for a **general proof**, not more finite certificates. The goal is to prove L(2m+1) ≤ 5·2^(m−2) for every m ≥ 2. This is the desk child `Erdos504.erdos_504.variants.sendov.R1.H1.R1.H2`, and it is genuinely open: Sendov's 1995 Lemma 4.1 has a gap for four or more centers. Use computation only as a quick filter for statements before you try to prove them.

## Ground rules
- Follow ~/.claude/CLAUDE.md: state assumptions, ask when unsure, make surgical changes, verify.
- **Report faithfully.** SAT, CP-SAT and Python checks are not Lean or LRAT proofs. Say so wherever results are written. Label every claim as one of:
  - proved by hand;
  - checked by computer, with the range checked;
  - conjectured.

  Never call something proved unless every step is.
- **Ask before anything outward-facing:** board notes, PRs to `lefttosolve2/open-math-agents`, pushes to the public preprint repository, gist updates, and pushes to my fork `SeanHiseman/open-math-agents` (folder `research/sendov-h1/`, local mirror `C:\Users\seanh\Desktop\solving\oma-work\research\sendov-h1`).
- Never put my email or personal details in external requests.
- Commit with `git -c safe.directory=* -c user.email=63054318+SeanHiseman@users.noreply.github.com`, set `GIT_COMMITTER_EMAIL` to the same address, and end the message with the usual co-author line.
- **Machine limits:** a laptop with about 16 GB of RAM.
  - Run at most 3 or 4 Python processes at once.
  - Jobs have been killed for low memory twice, so save progress incrementally and give every run a timeout.
  - Don't restart a job killed for memory unless I ask.

## Read first (all under `C:\Users\seanh\Desktop\solving\prep\sendov\h1work`)
1. `HANDOFF_halflemma.md`: the latest state of this route, the refuted rules and the tools.
2. `FINDINGS.md`: §1 (the L(K)/D(K) model) and §5c (junction contraction and the Half Lemma).
3. `s3/ROUND10.md`: reductions (P1)–(P4) and earlier refuted rules.
4. `HANDOFF_round13.md`: layout and helpers (`trisat.check`, `region_orders.orbit`).
5. Skim `s3/ROUND16.md` and `s3/ROUND17.md` only to see what the counting route already did. Don't continue that route.

## The problem: the Bucket Half Lemma

Notation:
- K = 2m+1. Directions live in ℤ/2K and classes in ℤ/K.
- **Bucket split at class c** (junction pair J = {c−1, c}):
  - T−(c) is the set of points with a ray in direction c−1+K or c+K.
  - T+(c) is every other point.

  Code: `s3/half_bucket.split`.
- **3-flip at c:** a triple with an apex whose two rays lie in classes c−2 and c+1, at angle exactly K−3 (`half_bucket.is_flip`).
- By ROUND10 (P3), the only J-bad triples inside one bucket part are 3-flips.

> **Bucket Half Lemma (BHL).** Every D(K) configuration with N points has a class c, a sign σ, and a subset U ⊆ T_σ(c) with |U| ≥ ⌈N/2⌉ and no J-bad triple for J = {c−1, c}.

Why BHL finishes the problem:
- BHL implies the Half Lemma at J = {c−1, c}. That gives L(K) ≤ 2·L(K−2), and with L(5) = 5 it gives the child for all m.
- For the induction you only need BHL when N = B(K)+1. You may assume L(K−2) ≤ B(K−2) and the known reductions: saturated configurations, every class used, and the minimal-counterexample facts in `HANDOFF_halflemma.md`.

Why this problem:
- The extremal values 5, 10, 20, 40, 80 double exactly, which is what this induction gives.
- The counting route is stuck at 4/3 against 5/4, and ROUND17 shows that no bounded local test closes that gap.
- Among Half Lemma forms, BHL is the most concrete: one J per class, and only 3-flips to control.

Risk: BHL is **stronger** than the Half Lemma. In 42 (class, configuration) cases, J works only through a subset that mixes both parts. So BHL can fail where the Half Lemma holds. Check this before trying to prove it.

**Evidence so far** (from `s3/hl_bucket.json`; 23 stored extremal configurations at K=9, N=20 and K=11, N=40; samples only):
- Every configuration has 3 to 5 classes with |T+| = |T−| = N/2 where one part contains **no** 3-flip. So BHL holds there, with room to spare.
- The sum over all classes of the margin max_σ(|T_σ| − τ_σ) − ⌈N/2⌉ is negative in every configuration, so averaging over c cannot work. Here τ_σ is the minimum number of points to delete from T_σ to remove all its 3-flips.
- Samples misled us before: split-free configurations looked absent in samples, but exact SAT found one with N = 9 at K = 7, where B = 10. So treat these as hints only.

## Plan

**Phase 1: exact falsification, with a time limit of about 1–2 hours of compute in total.**
- Write `s3/bucketsat.py` by adapting `s3/halfsat.py`:
  - use adjacent J = {c−1, c} only;
  - for each c, each σ and each U of size ⌈N/2⌉, add the clause "U contains a J-bad triple OR some p ∈ U is not in T_σ(c)";
  - express bucket membership as literals over the direction variables.

  If it is slow, consider the linear model with reversal symmetry breaking (`lemDSlin.py`).
- Sanity checks before trusting it:
  - with the bucket literals removed and all J pairs restored, it must reproduce halfsat's UNSAT at K=7;
  - on configurations from `hl_bucket.json`, fixed as constants, it must agree with the stored margins.
- Run K=7 for N = 6…10, then K=9 for N = 10…12, one run at a time, each with a timeout.
- Verify any SAT witness independently in Python:
  - all triangles are valid;
  - for every class, the exact maximum flip-free subset of each part is below ⌈N/2⌉.
- If BHL fails: record the witness and check how the Half Lemma succeeds there (which J, and how T straddles the parts). Then stop and report, because the route then needs mixed subsets.

**Phase 2: mechanism and proof (the main effort).** These leads are all unverified, so test each one exactly at K=7 (and K=9 for small N) before trying to prove it.
- **(a) Existence of a large part.** How does |T+(c)| − |T−(c)| change from c to c+1? What happens after K steps, given that direction c+K is class c with the opposite sign? A discrete intermediate-value argument might force a balanced class. Watch the asymmetry: points with no ray in the two classes go to T+.
- **(b) Why one side is flip-free at the balanced classes.** A 3-flip is a near-antipodal pair of rays (classes c−2 and c+1, angle K−3). Relate this to the bucket signs on classes c−1 and c.
- **(c) Using near-extremality.** At N = B(K)+1 the induction hypothesis caps every compressible part at B(K−2) = (N−1)/2. At N = B, the data show perfect balance at the working classes.
- Record each attempt in `s3/ROUND18.md`, with every step labelled proved, checked or conjectured.

**Do not repeat:**
- the refuted selection rules and partition forms listed in `HANDOFF_halflemma.md`;
- the split-good reduction on its own (M(7) ≥ 9);
- bounded-dimension face tests on the counting route.

## Stop and report when
- you have a complete hand proof (ask before anything is pushed or posted); or
- BHL fails exactly and the failure is documented; or
- two proof attempts have stalled. In that case, write ROUND18 with what failed and why, and propose the next step.
