# Handoff: the Half Lemma route for Sendov H1 (prepared 2026-12-07)

This note prepares a fresh session to attack the Half Lemma. Read it before anything else. Then read `HANDOFF_round13.md` (ground rules, layout) and `s3/ROUND10.md` (the main Half Lemma round).

## Ground rules (from the user)

- Follow `~/.claude/CLAUDE.md`: state assumptions, ask when unsure, make surgical changes, verify.
- **Report faithfully.** The finite results are SAT, CP-SAT or Python searches, not Lean or LRAT proofs. Say so wherever results are written or published.
- **Confirm before anything outward-facing:** board notes, PRs to the upstream repository `lefttosolve2/open-math-agents`, pushes to the public preprint repository, gist updates.
  - Pushing research notes to the fork's main branch (`SeanHiseman/open-math-agents`, folder `research/sendov-h1/`) has been approved each time it was asked. Still ask.
  - Commit with `-c user.email=63054318+SeanHiseman@users.noreply.github.com`, the same `GIT_COMMITTER_EMAIL`, and `git -c safe.directory=*`.
- **Machine limits.** Laptop with about 16 GB of RAM. Run at most 3 or 4 Python processes at once. Background jobs have been killed for low memory twice, so save progress incrementally.
- **The user wants genuinely open problems proved.** H1 is open: Sendov's 1995 Lemma 4.1 has a gap for four or more centers.

## The target and why the Half Lemma would finish it

The desk child `Erdos504.erdos_504.variants.sendov.R1.H1.R1.H2` asks for L(2m+1) ≤ B = 5·2^(m−2) in the discrete direction model D(K), K = 2m+1. See FINDINGS.md §1 for the model.

**Junction contraction** (FINDINGS §5c, proved). A junction j sits between classes j and j+1. Contracting a pair J = {j1, j2} maps Z/2K to Z/2(K−2). A subset T compresses to a D(K−2) configuration if and only if no triple of T becomes invalid. The invalid triples are the *J-bad* triples, all near-antipodal ray pairs.

> **Half Lemma (HL).** Every D(K) configuration S has a junction pair J and a subset T with |T| ≥ |S|/2 that compresses under J.

HL gives L(K) ≤ 2·L(K−2). With L(5) = 5 that is exactly H1.

## What is already known

**Reductions** (ROUND10 §2 and later rounds):
1. HL is needed only for **saturated** configurations, meaning full blow-ups (ROUND10 (P1), (P2)).
2. **Lemma U.** If some line class is unused, HL holds, even as a partition. So a counterexample uses every class.
3. **(P3) bucket split.** For J = {c−1, c}, split S by each point's sign on the classes {c−1, c}. Points with no ray there go to T+. Inside each part the only bad triples are *3-flips*: an apex with rays in classes c−2 and c+1 at angle exactly K−3. So HL at J holds as soon as one part T_σ loses at most |T_σ| − N/2 points to a cover of its 3-flips.
4. Through the induction, only configurations of size B+1 matter. By ROUND9, ROUND14 and ROUND15, a minimal counterexample has a prime substitution quotient that uses every class, with at least 9 centers, more than 13 odd arcs, and K ≥ 15.

**Evidence.**
- No counterexample has been found anywhere: exhaustive at K=7; exhaustive at K=9 for N ≤ 12; samples up to K=13; ROUND5's K=33 example with 165 points.
- The worst ratio is exactly 1/2, at N = B and in some unused-class cases. So a proof must be sharp.

**Refuted** (each fails somewhere, see FINDINGS §5c and ROUND10 §3):
- **Partition forms:** same-J partitions fail at K=33. Mixed partitions can be killed pair by pair (ROUND10 (P4)). Only the *single-subset* form survives.
- **Rules for choosing J or the half:**
  - fewest bad triples;
  - minimum straddlers;
  - near-vertical heights and level rules;
  - greedy colouring;
  - the Pair-Split Lemma;
  - maxima/rest splits;
  - all 2^15 maps from height profiles to colours.
- **Hull-anchored J** always contains a working choice, but it is not selective (about K candidates).
- **The DS-offset lead** (classes about K/2 from a class with no double straddlers) fits K=7, 9, 11 samples. But Lemma DS itself fails at K=33, so it cannot be the whole rule.

## New tools and data (this session)

- `s3/hl_data.py` builds `s3/hl_data.json`. For each configuration and **every** junction pair it records:
  - the number of J-bad triples;
  - whether a compressible half exists (CP-SAT);
  - the exact maximum α_J when N ≤ 40;
  - one compressible half.

  Sources:
  - all 14 rotation orbits of realizable 20-point configurations at K=9;
  - the stored extremal configurations at K=9 and K=11;
  - fully occupied blow-ups at K=11 and K=13 from the ROUND10 cover searches;
  - the 80-point three-cluster witness at K=13.

  It is resumable: rerun to continue.
- `s3/hl_bucket.py` builds `s3/hl_bucket.json`. For adjacent J = {c−1, c} it computes the bucket parts, their 3-flip covers τ± (exact) and the margin max_σ(|T_σ| − τ_σ) − ⌈N/2⌉. A margin ≥ 0 proves HL at that J.

- `s3/split_free.py K N` (exact SAT, free direction model) asks whether some N-point D(K) configuration has **no split-good class**. Definitions are in the next section.

## First results (2026-12-07/08)

The `hl_data.py` run was killed by the harness for low memory after 23 configurations. It covered all 14 K=9 clique orbits, the 5 stored K=9 configurations and 4 of the 6 stored K=11 configurations. The K=11 blow-up and the K=13 sources were not reached. Rerunning the same command resumes from the next source; mind memory.

On those 23 extremal configurations (N = B, all classes used):

1. **Adjacent J work at 7 to 10 of the K classes.** Failing adjacent J form one or two neighbouring classes. Non-adjacent J also work, at 6 to 12 pairs. No configuration needs a non-adjacent J.
2. **ROUND10's (P3) equivalence claim is false.** The bucket margin ≥ 0 is sufficient but not necessary: in 42 (class, configuration) cases J works while the bucket margin is negative. At N = B the margin is never positive, because each part compresses to at most L(K−2) = N/2.
3. **The key pattern: every configuration has at least two *split-good* classes.** At such a class c, the bucket split at J = {c−1, c} has |T+| = |T−| = N/2 and **no 3-flip in either part**. Both parts compress, a perfect same-J partition. There are 2 to 4 such classes per configuration.

**Split-good reduction.** Call class c *split-good* when both bucket parts at J = {c−1, c} contain no J-bad triple. Then N ≤ 2·L(K−2). So H1 follows by induction if
> every D(K) configuration with N > B(K) has a split-good class,

equivalently M(K) ≤ B(K), where M(K) is the largest configuration with no split-good class.

- ROUND5's 165-point configuration at K=33 has no same-J partition at all, so M(33) ≥ 165. But B(33) = 81,920, so this does not contradict the reduction.
- **K=7, exact SAT** (`split_free.py`):
  - **N=6 is UNSAT:** every 6-point configuration has a split-good class.
  - **N=7:** configurations without one exist (`hard_7_7.pkl`, `pairsplit_cex_7_7.pkl`).
  - **N=9 is SAT in 2 s.** `split_free_7_9.txt` holds the configuration. It was rechecked independently: all triangles are valid, and every class has a bad triple in one bucket part (parts 5/4, 4/5, 6/3, 4/5, 5/4, 4/5, 6/3).
  - **N=8:** no verdict within 15 minutes.
  - **N=10:** no verdict within one hour (the 3600 s cap expired; `split_free_7_10.txt` holds only the header line, 711,078 clauses and 1,540 variables). Still open whether M(7) = 10.
- **Conclusion: M(7) ≥ 9 against B(7) = 10.** Configurations with no split-good class get within one point of the extremal size. So "no split-good class ⇒ N ≤ B" is essentially as hard as H1, and **the split-good reduction is not an easier target by itself.** The stored samples at N = 8, 9, 10 all had split-good classes, but SAT finds exceptions, so samples are misleading here.
- **What stays useful:** at N = B (K = 9, 11), every extremal configuration has 2 to 4 split-good classes. A proof could still try "N = B+1 ⇒ split-good class" by a *stability* argument that uses the size near-extremality, rather than a size bound for split-free configurations. That would need structure of near-extremal configurations, which nobody has yet.

## Plan for the next session

0. **Settle the open runs if useful.**
   - `split_free.py 7 10` timed out after one hour with no verdict. Only rerun it with a stronger encoding (for example symmetry breaking on the point order) or a better solver. A SAT there would mean an extremal K=7 configuration with no split-good class.
   - Finish `hl_data.py` (resumable) for the K=11 blow-up and the K=13 sources. Run it alone; it was killed for memory once.
1. **Look for a selection rule in the data.** Work from `hl_bucket.json` and `hl_data.json`.
   - For which classes c is the bucket margin ≥ 0?
   - Is it always the larger part, or does the smaller part sometimes win?
   - Is there an inequality summed over c? For example, Σ_c (imbalance_c − 2τ_big,c) ≥ 0 would force some c to work.
   - Do non-adjacent J ever work where no adjacent J does? If never, restrict to adjacent J.
2. **Scale the evidence where the proof will live:** fully occupied, saturated configurations with N = B at K = 11 and 13 (use `half_skel.py ... --cover`, `half_search.py`). Try adversarial searches that minimise the best bucket margin, not just the ratio.
3. **If a candidate rule survives,** try to prove it for saturated configurations. Use (P3): a 3-flip is a near-collinear triple along direction c, and the sizes |T±| relate to the counts of points by sign at classes c−1, c.
4. **If no rule survives,** record what fails it in a round note (next free number: ROUND18) and stop. Do not repeat the refuted rules above.

## Read first

`s3/ROUND10.md` (the whole round), FINDINGS.md §5c, `s3/half_blowup.py` (bad_triples, mis3, compressible), `s3/half_bucket.py` (split, 3-flips), `s3/hl_data.py`, `s3/hl_bucket.py`. Also `s3/ROUND17.md`, for why local face tests are not a route.
