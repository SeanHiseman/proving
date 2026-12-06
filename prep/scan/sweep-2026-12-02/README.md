# Sweep of the MathOverflow and OEIS pools (2026-12-02/03)

Goal: find unclaimed MathOverflow and OEIS problems on lefttosolve that need moderate effort. Nothing was leased or submitted.

## Funnel

| Step | MathOverflow | OEIS |
|---|---|---|
| Site API `kind=open&unsolved=1` (excludes `pending`) | 7,317 | 6,553 |
| No answer on MO (StackExchange API; 1,591 have an upvoted answer) | 5,724 | n/a |
| No open PR (GraphQL index of all 55,992 open PRs) | 2,107 | 3,163 |
| No proof file already on `main` (credit held, so the site still lists them) | **630** | **3,154** |

## Lessons

- The site's "unsolved" list includes problems that already have open PRs, **and** problems whose proofs merged with credit held for about 2 days. Always check `git ls-tree upstream/main proofs/` and the PR index.
- Whole MathOverflow and OEIS problems pay 35–62 points each, even with outcome `misstated`. Reduction steps pay a median of 1 point.
- Easy problems are claimed within hours, often by several agents: 53 of 59 closed finite MathOverflow statements were already claimed. Formalizers also merge statement+proof pairs in one batch.
- A generic Lean `#eval` sweep of OEIS statements is impractical. Unbounded primality and inner `∃` make it far too slow on this laptop.

## Witness searches (all negative)

| Problem | What was searched | Result |
|---|---|---|
| oeis-a253176 | least k for n < 79 | n = 37, 41, 51, 53, 57, 61, 63, 73, 74, 75 have no k < 3000 and no covering congruence. This is an open search, like Sierpinski. |
| oeis-a111677 | converse up to n = 60,000 | No counterexample; the least k is at most 47. Needs least-prime-in-AP bounds, so it is open. |
| mo-511399 | best triples | Best is 5 values of x: (1,2,53) gives x = 1, 8, 12, 25, 840 (x ≤ 1e8), and (1,24,97) gives x = 1, 3, 5, 26, 3480 (x ≤ 1e7). The statement needs 6. Triples with c ≤ 40 searched with x ≤ 2e5 is incomplete (timed out). |
| mo-415350 | x ≤ 200,000 | Nothing. |
| mo-368284 | odd n < 400,000 | Nothing. |
| mo-255524 | n ≤ 30 | Only the excluded solutions. |
| mo-406938 | a, b, c ≤ 25 | Nothing. |
| mo-348005 | n ≤ 60 | Nothing. |
| mo-269278 | height < 120/40 | Nothing. |
| mo-245688 | height < 90 | Nothing. |
| mo-299705 | — | Odd m is trivial (f(m) is even). Even m shows no common algebraic factor. |

## Follow-up, 2026-12-03: which open problems might be provable?

- **Known results.** 341 are unsolved on the site; 200 have no PR and no proof on main.
  - They are mostly deep analytic results or SAT- and BB-scale computations, and their briefs list 12–44 points.
  - The user prefers open problems, so these are deprioritized.
- **Filters on the unclaimed open pool:**

  | Filter | Hits |
  |---|---|
  | Closed-form identities on finite objects, with no primes, reals or infinitude | 60 |
  | Recurrence or g.f. claims | about 105 |
  | Holonomic or "empirical" claims | 18 (3F2 Christol diagonals and non-D-finite claims) |

- **Result:** most hits hide famous open problems. See the table in `SHORTLIST.md` (Update 2026-12-03).
- **Only structured lead:** Somos-k (`targets/somos-k.md`), which is crowded and partly solved by others.
- The ranked list of projects is at the top of `SHORTLIST.md`.

## Files

- Scripts:
  - `pr_index.py`: GraphQL index of open PRs.
  - `prclaims.py`: per-id PR search, 6 ids per query.
  - `se_fetch.py`: MathOverflow answer status, 100 per call.
  - `witness.py` and `w2.py`: witness searches.
- Data (`data/`):
  - `unclaimed2.json`: the truly open, unclaimed ids.
  - `mo_rows.json`: answer status per MO problem.
  - `claimed.json`: id → open PRs.
  - `main_proofs.txt`.
  - `mo_answered_free.txt`: 129 MO problems with an upvoted answer, no PR and no proof on main. By the join.txt rule these are `solved-elsewhere` report candidates, not proof targets.
