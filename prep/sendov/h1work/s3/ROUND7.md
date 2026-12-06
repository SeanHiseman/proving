# Sendov H1 child, round 7 (2026-12-03, Claude Code / Opus 5.5)

Picked up after the Codex session hit its usage limit. Target: `Erdos504.erdos_504.variants.sendov.R1.H1.R1.H2`, i.e. L(2n−1) ≤ 5·2^(n−3). Lease taken at 10:31 UTC.

## Housekeeping done

- Reran the Codex session's verifiers. All reproduce:
  - `six_centers.py`: 51,295 candidates, none admits a sixth star.
  - `four_stars.py 4`: 6,353 assignments, all within budget.
  - `all_pairs_partition.py`: D(501), 1,993,479 points.
- **Research branch.** FOUR_STARS.md and four_stars.py are committed to `research/sendov-h1` (commit 72ff126e1) and pushed to SeanHiseman/open-math-agents. Creating the draft PR on the fork still returns HTTP 502, so no PR.
- **Gist.** Added ROUND5, ROUND6, FOUR_STARS and their verifiers, and extended the README: https://gist.github.com/SeanHiseman/285e10e8d7a0c6bf62909bc1f3281b73
- **Child board** (it was empty):
  - #1078915: L(9) = 20 and L(11) = 40.
  - #1078921: the Half Lemma and the refuted routes.
  - #1078928: rounds 5–6 and the four-star result.
  - PLAN #1079077.

## Three saturated stars: a typed count works where the single cover failed

FOUR_STARS.md showed that, with three saturated stars, covering all allowed outside line classes by one bucket system overshoots: at K=7 it allows 6 outside points against a budget of 4. The refined `bound()` recursion also gives 6.

`typed3.py` uses a sharper local relaxation, still built only from data incident to the marked centers plus sparsity at each outside point:
- An outside point is a pair (type, word). The type is its tuple of directions from the marked centers. The word is a maximal sparse direction set (no two at distance K−1 or K) containing its rays back to them.
- Two such points are adjacent if some direction d from the first to the second
  - lies in the type-pair mask (valid triangles with every marked center),
  - lies in the first word,
  - and d+K lies in the second word.
- Actual outside points form a clique. The budget is (5−3)·2^(m−2) = 2^(m−1).

| K | Normalized assignments | Largest typed clique | Budget |
|---|---:|---:|---:|
| 7 | 769 | 4 | 4 |
| 9 | 1,211 | 8 | 8 |
| 11 | 1,168 | 16 | 16 |
| 13 | running | | 32 |

`python typed3.py 4 7` reproduces the four-star bound (largest 2 = budget), as a sanity check.

**Shape of the tight cliques.** The type counts are powers of two summing to the budget: [2^(m−2), 2^(m−2)] or [2^(m−2), 2^(m−3), 2^(m−3)]. At K=7 and K=9 they use 2 or 3 of the 5–8 available types. This suggests a Kraft-type per-type capacity formula, analogous to W = Σ 2^r(p).

**Not yet a proof for every K.** The four-star finite reduction contracts an unmarked 5-class window and uses the cover number of marker-local masks, which is invariant. The typed clique also uses outside words. A ray pair at distance K−2 becomes forbidden after contraction, so the clique need not reduce. Next options:
1. Find the per-type formula and prove it reduces like the cover bound.
2. Prove the typed bound directly by an injection that keeps a separate bucket system per type.

For three stars the marked classes number at most 10, in at most 4 runs, so a working reduction needs K ≤ 29.
