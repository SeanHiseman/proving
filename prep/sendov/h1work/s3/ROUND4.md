# Sendov H1, round 4: structure of the Half Lemma, and more refuted routes (2026-12-02)

This continues `HALF.md` and uses its notation. D(K) is the circular model with K = 2m+1. H1 follows from L(K) ≤ 5·2^(m−2). The **Half Lemma** says that some junction pair J and some T ⊆ S with |T| ≥ N/2 compress to D(K−2); it gives L(K) ≤ 2L(K−2).

**Status: no general proof.**
- "Proved" means a hand argument, written out below.
- "Checked" means exhaustive SAT/CEGAR for the stated sizes. Every counterexample below was rechecked by an independent Python validity check.
- "Samples" means numerical evidence only.

Scripts run from one folder with python-sat. `mycard.py` is a pure-Python stand-in for `pysat.card` and RC2, for machines where those native libraries cannot load.

## 1. Exact bad-pair rule (proved)

Take adjacent J = {c−1, c}, which merges classes c−1, c, c+1. At an apex q, take an up-ray at offset u from c and a down-ray at offset v from c+K.
- Write jin for the number of contracted junctions strictly inside the angle. For u > v, jin = [u≤−1] + [u≤0] + [v≥0] + [v≥1], and the pair is bad iff (u−v) + jin < 4.
- Hence **a pair is bad iff u, v ∈ [−2, 2] and (u, v) is not a switchback (±2, ∓2)**. Validity already forces |u−v| ≥ 2.

General J, in terms of straddles:
- An angle of exactly K−2 between rays in classes s−1 and s+1, with opposite signs, is a *straddle of s*. Its 2-junction gap is {s−1, s}.
- Under J = {j1, j2}, such a triangle is bad iff s ∈ {j1, j1+1, j2, j2+1}.
- An angle-(K−3) triangle is bad iff its 3-junction gap contains J. This is only possible when |j1 − j2| ≤ 2.

## 2. Order structure (proved)

Let U_c be the relation x ≺ y iff d(x,y) ∈ c + [−2, 2]. By betweenness it is a partial order.
- **Bad triples are exactly the 3-chains of U^L (offsets −2..1) or of U^R (offsets −1..2).**
- Both posets have height ≤ 4. A set whose directions lie in 4 consecutive classes has ≤ 4 points, by Kraft with the class pairs {0,1} and {2,3}.
- So T compresses under J = {c−1, c} iff T has no "flat triple": 3 points whose three connecting directions all lie in {c−2..c+1}, or all lie in {c−1..c+2}.

## 3. Pentagon obstructions

**Samples.** At every class where the partition fails, in 201 configurations at K = 7, 9, 11 (`obstr.py`), the minimal non-2-colourable sub-hypergraph is K₅⁽³⁾: 5 points with all 10 triples bad.

**Proved.** Write labels t = offset + 2 ∈ {0..4}. Such a 5-set is a 5-chain of U_c with no switchback triple. That forces the twist (E), so it is an L(5)-configuration: a pentagon in the 5-window around c.

**(a) "At class c, the bad triples are 2-colourable iff there is no pentagon along c."**
- It agrees on all 1461 sampled (configuration, class) pairs (`k5check.py`).
- It is **FALSE**: `acegar.py` (exhaustive CEGAR) finds K=7, N=7 with a pentagon-free class whose 17 bad triples are not 2-colourable. See `cex_round4.txt`.
- At K=7 it holds for N = 5, 6, 8, 9, 10.

**(b) "Some class has no pentagon along c."**
- Checked (`b5sat.py`) at K=7 for N = 5, 7, 9, 10, and at K=9 for N=9.
- It is not enough on its own, because (a) fails.

**No local colouring rule.** No 2-colouring that depends only on a point's window word on c−2..c+2 (`wordrule.py`), or only on its heights in U^L and U^R (`lrrule.py`), works at every pentagon-free class. Neither does a colouring by height in G_c (`hrule.py`, `learnrule.py`, `levelsat.py`).

## 4. Refuted routes (counterexamples in `cex_round4.txt`)

**DS0: "some class has no double straddler".** False at K=9, N=10, where every class has 1 or 2 (`ds0sat.py`).
- Lemma DS (≤ 1) still holds there, with equality.
- At K=7 DS0 holds for all N.

**Lemma DS at the min-straddler class** (`dsmin.py`). False: there are counterexamples from K=7, N=6, and at K=11, N=40 the min-straddler class has up to 6 double straddlers.

**Pair-Split lemma** (the Szekeres split along adjacent directions {a, a+1}).
- P+ is the set of points with no ray at a+K or a+1+K, and P− the set with no ray at a or a+1. Neither has an edge in classes a, a+1, and P+ ∪ P− = S.
- "For some a, both parts compress" held on all samples (`pairsplit.py`).
- It is **false at K=7 for N = 7 and 9** (`pairsat.py`); it holds for N = 6, 8, 10.
- It fails only through gap-3 flips across the pair: a point with rays in classes a−1 and a+2 of opposite sign.

**Averaging over J** (`avgalpha.py`). The mean over J of α(H_J)/N falls below 1/2 (0.47 at K=7, N=10; 0.43–0.45 at K=9, N=20), while the best J reaches exactly 1/2. So J must be chosen; no averaging over J works.

**Greedy sweep colouring** (`greedy.py`). It fails at K=7, N=10 on 29 of 30 samples.

## 5. Observations (samples)

**Kraft-5 sum** (`kraft5.py`). Fix W = {c−2..c+2} and pair the other classes. Let S_c = Σ_p 2^(number of outer pairs where p has no ray) = Σ_x |F_x|.
- min_c S_c ≤ 5·2^(m−2) on all samples, with equality S_c = N at the extremal sizes.
- Single fibres F_x reach 8 (K=9, N=20: 8+4+4+4). So any proof through S_c must be global across fibres.

**Defect census** (`defstat.py`). Extremal configurations:
- K=9: 9 one-defect points and 11 three-defect points.
- K=11: 11 one-defect, 26 three-defect and 3 five-defect points.

**Maximum 1-D families at K=9** (`fam21.py`). There are 4 families of 21 words, each with 9 one-defect words and 12 three-defect words.

## 6. Where this leaves H1

- Every lemma of the form "some class has few X" (straddlers, double straddlers, large window sets) is equivalent to the bound at the critical size N = 5·2^(m−2) + 1, so none of them is a stepping stone.
- The Half Lemma is the only inductive route found. It holds exhaustively at K=7, for K=9 with N ≤ 12, and on every sample up to K=11, N=40. It is often tight at exactly 1/2, so a proof must be sharp.
- The choice of J and of the half has to use non-local geometry.
