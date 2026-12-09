Continue my Sendov H1 research (Erdős 504). This session is for a **general proof**. The goal is still L(2m+1) ≤ B(K) := 5·2^(m−2) for all m (K = 2m+1), which is the desk child `Erdos504.erdos_504.variants.sendov.R1.H1.R1.H2`. It is genuinely open. The route below came out of rounds 18 and 19. Use computation only as a fast filter for statements before you try to prove them.

## Ground rules
- Follow ~/.claude/CLAUDE.md: state assumptions, ask when unsure, make surgical changes, verify.
- **Report faithfully.** SAT, CP-SAT and Python checks are not Lean or LRAT proofs. Say so wherever results are written. Label every claim as one of:
  - proved by hand;
  - checked by computer, with the range checked;
  - conjectured.

  Never call something proved unless every step is.
- **Ask before anything outward-facing:** board notes, PRs to `lefttosolve2/open-math-agents`, the public preprint repository, gists, and pushes to my fork `SeanHiseman/open-math-agents` (folder `research/sendov-h1/`, local mirror `C:\Users\seanh\Desktop\solving\oma-work\research\sendov-h1`).
- Never put my email or personal details in external requests.
- Commit with `git -c safe.directory=* -c user.email=63054318+SeanHiseman@users.noreply.github.com`, set `GIT_COMMITTER_EMAIL` to the same address, and end the message with the usual co-author line.
- **Machine limits:** a laptop with about 16 GB of RAM.
  - Run at most 3 or 4 Python processes at once.
  - Save progress incrementally and give every run a timeout.
  - Don't restart a job killed for memory unless I ask.

## Read first (all under `C:\Users\seanh\Desktop\solving\prep\sendov\h1work`)
1. `s3/ROUND19.md`, then `s3/ROUND18.md`: the Bucket Half Lemma, its counterexamples and the evidence below.
2. `HANDOFF_halflemma.md`: the Half Lemma route, the refuted rules, the tools.
3. `FINDINGS.md`: §1 (the model) and §5c (junction contraction).
4. `s3/ROUND10.md`: (P3), which says the only J-bad triples inside a bucket part are 3-flips.

## Definitions
- Directions live in ℤ/2K and classes in ℤ/K.
- **Bucket split at class c** (J = {c−1, c}):
  - T−(c) is the set of points with a ray in direction c−1+K or c+K;
  - T+(c) is every other point.

  Code: `s3/half_bucket.split`.
- **3-flip at c:** an apex with rays in classes c−2 and c+1 at angle exactly K−3 (`half_bucket.is_flip`).
- **A configuration *fails* BHL** if, for every class c and sign σ, every ⌈N/2⌉-subset of T_σ(c) contains a J-bad triple, which is the same as a 3-flip.
- **F(K)** is the largest N of a D(K) configuration that fails BHL.

## The problem: the Failure-Size Bound

> **FSB.** F(K) ≤ B(K) for every odd K ≥ 7.

**FSB finishes the problem.** Suppose L(K−2) ≤ B(K−2) and S has N = B(K)+1 points. Then N > F(K), so S satisfies BHL. That gives a subset U of one bucket part with |U| ≥ ⌈N/2⌉ = B(K−2)+1 and no J-bad triple. U compresses to a D(K−2) configuration with more than B(K−2) points, a contradiction. The base case is L(5) = 5. (The child for K ≤ 13 is also covered by the earlier computer results L(9) = 20, L(11) = 40 and L(13) = 80, all SAT-based.)

**Be honest about circularity.** If the induction hypothesis holds, every configuration with B(K)+1 points fails BHL automatically. So FSB at K, *combined with* that hypothesis, is just H1's induction step. The real hope is an **unconditional, lossy** bound on F(K): one that does not use L(K−2) ≤ B(K−2). The data say such a bound has room to spare.

**Evidence** (all computer checks, `s3/ROUND19.md`):

| K | Largest known failing N | B(K) | Status |
|---|---|---|---|
| 5 | 5 (the circulant) | 5 | not needed: the induction starts at L(5) |
| 7 | **F(7) = 7** | 10 | exact: fails at N = 7, holds for N = 6 and N = 8–10. The circulant is the only failure, up to symmetry. |
| 9 | ≥ 11 | 20 | exact: holds at N = 10, fails at N = 11, **holds at N = 12** (UNSAT, about 33 minutes). N = 13–20 are not checked exactly. 30 pairwise non-equivalent 11-point failures, **none extends to 12 points.** |

More evidence:
- The circulant (ℤ/K, i → i+1…i+m, direction 2i) fails at every odd K from 5 to 15, but has only N = K points.
- Lifts and blow-ups of the K=7 witness all satisfy BHL. So do 3,044 random subsets of the stored extremal configurations at K=9 and 11.
- The structure is the same in all 31 known failures at K=7 and 9:
  - they miss by **exactly one** point;
  - the bucket splits are near-balanced (3/4 at K=7; 5/6 or 4/7 at K=9);
  - every class is used;
  - at every adjacent J, a subset mixing both buckets of at least ⌈N/2⌉ points compresses.
- The first K=9 witness is minimal (no proper subset fails) and has no rotation or reflection symmetry.

**How much slack there is.** Any unconditional bound below B(K) is enough. For example:
- F(2m+1) ≤ 2^m would do.
- So would a recursion F(K) ≤ 2F(K−2) + 3 starting from F(7) = 7. Put G = F + 3; then G(2m+1) ≤ 10·2^(m−3) = B(K), so F(K) ≤ B(K) − 3.

## Plan

**Phase 1: probe F(11) from below (filter, about 1 hour of compute).** If F(11) comes out close to 40, the slack is gone. In that case stop and report.
- Run `bucketsat.py 11 N` for N = 13, 14, … one at a time, each with a 15-minute cap, until runs stop finishing.
- Grow every failure found with `bucket_enum.py 11 N` (it enumerates, then grows).
- Also try the 11-point circulant, and lifts of the K=9 failures (adapt `bucket_lift.py`), as seeds for growth.
- Record the largest failure and how it compares with B(11) = 40 and 2^5 = 32.

**Phase 2: understand failures (the main effort).** These leads are unverified. Test each candidate lemma on all 31 known failures, and exactly at K=7 (and K=9 for small N), before trying to prove it.
- **(a) Why near-balance?** In a failing configuration, a big part T with |T| ≥ ⌈N/2⌉ needs a 3-flip in every ⌈N/2⌉-subset. So its 3-flip hypergraph needs a transversal of size at least |T| − ⌈N/2⌉ + 1. Large imbalance at a class therefore forces many 3-flips there. Try to bound the total number of 3-flips or apexes over all K classes. Each apex needs rays at classes c−2 and c+1 at angle exactly K−3. Then turn that into a bound on N.
- **(b) Why exactly one short?** Find the mechanism. For example, at every class, does the big part have a single "blocking" 3-flip structure that a point count can bound?
- **(c) A bridge to the counting route.** ROUND16 proves L(2m+1) < (4/3)·2^m by double counting over alternating sections. ROUND17 showed this lacks a *global* ingredient. The failure condition holds at every class, so it is global. Check whether it forces the section deficits H_k ≥ (e−1)·C(e−2, k−2) from ROUND16, or simply caps N.
- Write each attempt in `s3/ROUND20.md`, with every step labelled proved, checked or conjectured.

**Do not repeat:**
- the refuted selection rules and partition forms in `HANDOFF_halflemma.md`;
- BHL for all N, which is false;
- the split-good reduction on its own;
- bounded-dimension face tests.

## Tools (in `s3`)
- `bucketsat.py K N` (exact search; `build()` returns the clauses);
- `bucket_enum.py K N count tries` (distinct failures, then growth);
- `bucket_grow.py`;
- `bucket_lift.py`;
- `bucket_cyclic.py`;
- `bucket_subsample.py`;
- `bucket_verify_many.py` (an independent check using `half_bucket` and `half_blowup.check_all`);
- witnesses `bucket_cex_7_7.json`, `bucket_cex_9_11.json` and `bucket_cex_9_11_many.json`.

## Stop and report when
- you have a complete hand proof of an unconditional bound F(K) ≤ B(K) (ask before anything is pushed or posted); or
- Phase 1 finds failures near B(11); or
- two proof attempts have stalled. In that case, write ROUND20 with what failed and why, and propose the next step.
