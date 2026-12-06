# Addendum (2026-12-02): the Half Lemma route, even K, faster K=13 tooling

Not a proof of H1. These are findings and tools; claims are labelled proved or computer-checked.

## Contraction (proved)
Contract two junctions J = {j1, j2} (junction j sits between classes j and j+1; contracted positions in Z/2K are j1, j2, j1+K, j2+K). This maps D(K) directions to D(K-2) directions.
- A triangle angle a becomes a - jin, where jin = number of contracted positions inside the angle arc.
- The three angle arcs tile a half-turn, which holds exactly 2 contracted positions, so the new angles sum to K-2.
- Hence a subset T compresses to a D(K-2) configuration iff every angle inside T satisfies a - jin <= K-4.
- For J = {c-1, c} the only bad ray pairs are near-antipodal ones around direction c (gap 2 with the dot in c-1..c+1, or gap 3 across c). Every bad pair contains a ray in classes c-1, c, c+1.
- So any set with no edge in classes c-1, c, c+1 compresses (proved), but such sets are too small (max_c alpha = 4 at K=7, 8 at K=9).

## Half Lemma (conjecture)
Every D(K) configuration S (K >= 5) has J and T, |T| >= |S|/2, with T compressible.
This implies L(K) <= 2 L(K-2), hence H1 from L(5) = 5. It is false at K=3 (L(3) = 3 > 2 L(1) = 2).
- Exhaustive: K=7 for all N (`halfsat.py 7 N`); K=9 for N = 10, 11, 12 (up to 8 min each).
- Samples: K=9 up to N=20 (`half.py`), worst ratio exactly 1/2 (tight also at non-extremal N).
- Partition form, J = {c-1, c}: for some class c the bad triples form a 2-colourable 3-uniform hypergraph.
  - Exhaustive at K=7 for all N (`partcegar.py 7 N`, seconds).
  - Holds on all samples: K=9 up to N=20; K=11, N=40 (6 extremal configurations, `gen.py` + `test11.py`).
  - The working classes sit about K/2 away from the double-straddler-free class.
- Choosing the half as the near-vertical maxima, a down-set cut, the min-straddler class or the fewest-bad-triples class each fails on some samples.

## Even K (proved)
L(2k) <= 2^k:
- Pair the classes {2i, 2i+1}; a point's rays inside a pair have one sign (opposite signs are at distance K-1).
- Distinct points conflict on the pair of their connecting direction, so the points give disjoint subcubes of {+,-}^k.
- Computer: L(4)=4, L(6)=8, L(8)=16, and the pure word bound is omega(2k) = 2^k for k <= 5.
For odd K the same pairing leaves a singleton and gives only 2^(m+1).

## K=13 tooling (L(13) <= 80 is NOT yet verified)
- `tri13.py K`: precompute all word triples with no valid triangle (K=13: 17,576 of 20.2M, 28 s).
- `cegar3.py K N 0`, resumable; with `HULL2=1` it adds a second normalisation. WLOG the clique contains H_0 = [0, K-2] and one of H_K, H_{K+1}: the first and last points of the sweep order are hull points, and the reflection d -> K-2-d fixes H_0.
- Checked at K=9 and K=11, where it reproduces 20 and 40.
- At K=13 it reached 270 iterations (330 cores, sizes 4-11, about 9 s per iteration) before being stopped; it is unfinished.
