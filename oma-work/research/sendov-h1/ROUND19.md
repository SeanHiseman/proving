# Round 19 · 2026-12-08 · where the Bucket Half Lemma fails

ROUND18 refuted the Bucket Half Lemma (BHL) with a 7-point K=7 configuration. That size is below the induction threshold. The induction only needs BHL for configurations with N = B(K)+1 points. This round asks whether a **large-N version** is still possible.

**Everything here is a computer check:** SAT (pysat, CaDiCaL), CP-SAT and direct Python enumeration. There is no Lean or LRAT certificate for any of it.

## 1. Exact searches (`bucketsat.py K N`)

SAT means some N-point D(K) configuration fails BHL. UNSAT means every one satisfies it.

| K | N | Result | Time |
|---|---|---|---|
| 7 | 6, 7 | UNSAT, SAT (ROUND18) | |
| 7 | 8, 9, 10 | UNSAT each | 3–7 s |
| 9 | 10 | UNSAT | 74 s |
| 9 | 11 | **SAT**, witness `bucket_cex_9_11.json` | 22 s |
| 9 | 12 | no verdict (900 s cap); **UNSAT** on a 2,700 s rerun (`bucket_9_12_long.log`) | about 33 min |

- **K=7 is settled:** BHL holds for every N ≥ 8. Since L(7) = 10, the only failing size at K=7 is N = 7.
- **The K=9, N=11 witness** was verified independently (`half_bucket.split`, `bad_inside`, `check_all`; see §6):
  - all 165 triangles are valid, and all 9 classes are used;
  - at every class the buckets split 5/6, and the largest subset of either part with no J-bad triple has 5 points, against the 6 required;
  - every J-bad triple inside a part is a 3-flip;
  - at every adjacent J, a mixed subset of 6 to 8 points compresses, so the Half Lemma itself holds there.

## 2. The witnesses do not grow

`bucket_grow.py` keeps a witness fixed in its linear order, inserts one new point at each position, and asks whether the result still fails BHL.

- **The K=9, N=11 witness:** all 12 insertions are UNSAT (each within its 120 s cap). No one-point extension fails BHL.
- **Positive control** (`bucket_grow_control.py`): deleting point 0, 5 or 10 and re-inserting it returns SAT each time.

This is a greedy probe. It does not show that no 12-point counterexample exists.

## 3. Scaling the K=7 witness (`bucket_lift.py 1`)

Lift the witness to D(9) by inverting the contraction at each of the 36 junction pairs, then take the full blow-up (`half_blowup.blowup`).
- **18 lifts gain points**, giving N = 10 or N = 13 against B(9) = 20. **All 18 satisfy BHL**, with a margin of 1 or 2.
- The other 18 lifts add no points, so they were skipped.

## 4. The circulant family fails at every odd K tested

Take points ℤ/K, with i → i+1, …, i+m and direction 2i on each arrow out of i (`bucket_cyclic.py`).
- For K = 5, 7, …, 15 this is a valid D(K) configuration.
- At every class the buckets split (m+1, m), and both maxima are m, one short of ⌈K/2⌉. So **BHL is false at every odd K from 5 to 15.**
- These configurations have only N = K points: 15 against B = 160 at K = 15. (At K = 5, N = 5 = B(5). But the induction starts from L(5), so BHL is never needed at K = 5. The Half Lemma itself fails there, since 5 > 2·L(3).)

## 5. Random subsets of extremal configurations (`bucket_subsample.py`, seed 1)

| Source | Subsets | Sizes | BHL failures |
|---|---|---|---|
| The 19 stored K=9, N=20 configurations | 2,584 | 11–20 | 0 |
| The 4 stored K=11, N=40 configurations | 460 | 21–40 | 0 |

These samples are biased toward extremal structure. Samples misled us before (the split-free search in `HANDOFF_halflemma.md`).

## What this means

- **BHL is false in general,** at every K tested.
- **Every known failure is far below the threshold:**

  | K | Largest known failure | B(K) | Needed at |
  |---|---|---|---|
  | 7 | 7 (exact) | 10 | 11 |
  | 9 | ≥ 11 | 20 | 21 |

- **All known failures miss by exactly one point.** Every class is nearly balanced, and the best part falls one short of ⌈N/2⌉.
- **Large-N BHL** (*BHL holds for every D(K) configuration with N ≥ B(K)*) is consistent with every check so far:
  - exact at K = 7;
  - at K = 9, exact only up to N = 11, with samples above that.

  It would be enough for the induction.
- **Any proof must use the size,** because the statement is false for small N. A local argument about one class cannot work on its own.

## 7. Many failures, none extends (`bucket_enum.py 9 11 30 400`)

This is an addendum from later the same day. All of it is computer checks.

**Method.** The enumerator searches for N=11 failures under random label assumptions on 3 pairs, and blocks each labeling once it is found. Witnesses count as distinct when their symmetry invariants differ: sorted ray multisets, minimized over rotation and reflection of the direction circle. Distinct invariants imply that no rotation, reflection or relabeling maps one witness to another.

**Results:**
- **30 pairwise non-equivalent 11-point failures** turned up in 39 tries. They are in `bucket_cex_9_11_many.json`, with the log in `bucket_enum_9_11.log`.
- **None of the 30 extends to 12 points.** One 12-point solver held each witness fixed by assumptions and tried every insertion position. Every call ended in a definite UNSAT, and the conflict budget was never hit.
- **Independent check** (`half_bucket`, `check_all`, direct subset enumeration). All 30 are valid, use every class and fail BHL. They share the following:
  - all 30 miss by exactly one point;
  - the bucket splits are 5/6 or 4/7;
  - every bad triple inside a part is a 3-flip;
  - at every adjacent J, a mixed subset of at least 6 points compresses, so the Half Lemma holds at every adjacent J.
- **K=7 control:** run exhaustively at K=7, N=7, the encoding has exactly 4 solutions, all with the same invariant. So the circulant witness is the only K=7 failure, up to symmetry, as far as this invariant can tell.
- **Structure of the first witness, `bucket_cex_9_11.json`:**
  - no proper subset fails BHL, so it is minimal;
  - it contains no copy of the 9-point circulant;
  - no rotation or reflection of the direction circle preserves it, other than the identity.

## Open

- K = 9 for N = 13, …, 20, exactly. The current encoding lists all C(N, ⌈N/2⌉) subsets, and N = 12 already took about 33 minutes. Up to N = 12, the only failing size at K = 9 is N = 11. BHL is not monotone in N, so this does not settle larger N.
- A proof of large-N BHL.

## Reproduction (from `s3`)

```text
python bucketsat.py 7 8        # also 7 9, 7 10, 9 10, 9 11, 9 12
python bucket_lift.py 1
python bucket_cyclic.py
python bucket_subsample.py 9 15
python bucket_subsample.py 11 6
python bucket_grow.py bucket_cex_9_11.json 120
python bucket_grow_control.py
python bucket_enum.py 9 11 30 400
python bucket_verify_many.py bucket_cex_9_11_many.json
```

Logs: `bucket_7_8to10.log`, `bucket_9_10to12.log`, `bucket_grow_9.log`, `bucket_enum_9_11.log`, `bucket_9_12_long.log`.

## 6. Independent check of `bucket_cex_9_11.json`

The independent check was run inline, not from a saved script. It used `half_blowup.check_all` for the triangles. For each class it took `half_bucket.split` and enumerated every subset of each part, testing `bad_inside`. It asserted `is_flip` on every bad triple inside a part, and enumerated mixed subsets of all 11 points.
