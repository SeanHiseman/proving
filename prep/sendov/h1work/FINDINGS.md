# H1 (Sendov R1.H1) — session findings, 2026-11-30 / 12-01

## Status

- **Round 16, order tests.** A single five-box partition of a three-dimensional sign face excludes all 376 exceptional families through eleven regions. At thirteen regions an 81-word family admits orders on *every* four-face (39,075 nontrivial restrictions) but fails on a five-face. Its grade counts are 13, 51, 17. Independent four-face feasibility therefore fails for total cardinality as well as grades. [Witnesses and reproduction](s3/ROUND16.md)

- **2026-12-07, round 16. Unrestricted hand bound.** `L(2m+1)<(4/3)·2^m` for all `m≥2`, including dense prime skeletons. Counting completions of grade-`k` words on alternating positions gives `(2m+1−k) N_k ≤ 2(2m+1) C(m,k)`. Summing the odd grades with a binomial moment estimate gives the constant. The proposed `(5/4)·2^m` and the full Lean target remain open. [Argument, exact grade deficits and verification](s3/ROUND16.md)

- **2026-12-07, round 15.** For any skeleton on at least two centers with `q` odd arcs, any odd `Q≥5` between `q` and `K` gives the sharp transfer `W≤2^((K−Q)/2)L(Q)`. Every fixed-slot assignment projects using its physical signs. The bookkeeping signs make each two-adjacent-class edge graph bipartite, excluding every possible bad projected triangle. This hand proof and `L(13)=80` establish the total bound for arbitrary substitutions with at most **thirteen odd arcs**. Separately, seven solver-free order obstructions prove every conjectured grade bound through **eleven odd arcs**. At the first violating circumference every quotient would use every class. No unrestricted proof or Lean solution. [Proof and commands](s3/ROUND15.md)

- **2026-12-07, round 14. Proved by finite computation and an all-K reduction:** the sharp total bound holds for every substitution over a skeleton with at most nine odd arcs, for arbitrarily many centers. Weighted splitting of isolated one- or two-class runs gives a circumference bound of 2q−1 at any fixed odd-arc cap q. For q=9, only ten supports at K=15 and two at K=17 remain. A triangle SAT search and an independent standard-library cut-order checker reject all 224 exceptional lifts required for the total bound. The unrestricted H1 statement and its Lean proof remain open. [Proof and reproduction](s3/ROUND14.md)

- **2026-12-06, round 13.** An order-preserving projection of substitution quotients settles the slices with even exterior full-slot parity in every arc. At nine odd arcs it gives an all-K graded result for one supporting arc and a quantitative weighted bound for arbitrary support. A six-center example obstructs projecting two odd parities. Cut-order propagation alone rules out the saved threshold obstructions at K=9,11,13. For the actual configuration, any unused class already gives the binary bound by adjacent-pair coding. [Proofs and checks](s3/ROUND13.md)

- **2026-12-06. Exact finite result: L(13)=80.** At n=7 the sharp grade counts are 13, 50 and 17. Two SAT encodings and independent triangle backtracking verify the two nontrivial upper bounds. An explicit 80-point witness passes all 82,160 triangles. For every K the graded conjecture holds for filled three-center skeletons and is sharp in every grade simultaneously. The unrestricted theorem is open. [Proof, certificates and reproduction](s3/ROUND11.md)

- **2026-12-04, round 10 (Half Lemma route; no proof).**
  - **No counterexample.** Full blow-ups were tested, including of the W=33 strict sinks, plus adversarial skeleton and configuration searches at K = 9, 11, 13 and the K=33 example. No ratio below 1/2 turned up.
  - **Proved:**
    - the substitution bound α_J(X) ≤ max_Z Σ α_J(C_p);
    - the induction needs the Half Lemma only for saturated configurations (full blow-ups);
    - for J = {c−1, c}, splitting by the sign on the bucket {c−1, c} leaves only 3-flips (c−2, c+1) as bad triples, i.e. violations of the (K−2)-twist;
    - Lemma U: an unused line class gives a same-J partition, so any counterexample uses every class;
    - a 9-point gadget kills mixed (J1, J2) partitions for far-apart pairs.
  - **Every ratio-1/2 case below N = B leaves a class unused.**
  - **Hull-anchored J is not selective.**
  - [Details](s3/ROUND10.md)

- **2026-12-03, round 9.** The weighted bound now holds through eight centers for every odd K. Two finite verifiers cover 4,703 reduced marked assignments. At nine centers, a violation requires exactly two saturated centers and at least six other centers of half their weight. An eight-center strict deletion sink at K=11 has W=33 against B=40. Stretching a vacant gap gives W>2^m for every larger odd K. The unrestricted Deletion Lemma remains open. [Proof and witnesses](s3/ROUND9.md)

- **2026-12-03, round 8.**
  - hamiltoneyeinc's transversal bound N ≤ 2^m + τ_s is our §3 straddler lemma from 12-01. τ_s is a vertex cover of the straddle triangles of class s, slightly sharper than deleting all straddlers.
  - Their "Forced Case 1" is our refuted Lemma S′, and their target 1a is Lemma S. Both are circular (§3b).
  - New for our route: a weighted per-sign straddle bound for skeletons, and a dependency lemma for a minimum counterexample (w(p) > gain(p); a saturated star needs at least two centers in its isolated direction).
  - Closed: the per-type relaxation for three stars (V up to 16 against a budget of 4), and contraction of the whole skeleton (no valid junction pair in any stored configuration).
  - See [ROUND8.md](s3/ROUND8.md).

- **2026-12-03, external check (web and GitHub).**
  - Nobody has the general bound. hamiltoneyeinc/erdos504-lean (Lean, 12-02) calls 5·2^(n−3) < N ≤ 3·2^(n−2), n ≥ 5, the sole remaining open band; that is exactly this child.
  - jerrylijize1224-star has all N ≤ 32 in Lean, so n=5 and our L(9)=20 were already known.
  - Our L(11)=40 (n=6) is not covered elsewhere.
  - It is the Justin Sun Prize problem JSP-000404 (TheJustinSunPrize/awards#5656) and is crowded.
  - Read next: hamiltoneyeinc's transversal bound N ≤ 2^(n−1) + |T|.

- **2026-12-03, round 7.**
  - The child `...R1.H1.R1.H2` is on the desk (4 points). Its board now has our notes #1078915–#1079077.
  - For three saturated stars, the typed (type, word) clique bound equals the budget 2^(m−1) at K=7, 9, 11. The single cover gives 6 > 4 at K=7.
  - Tight cliques have power-of-two type counts. An all-K reduction is open. See [ROUND7.md](s3/ROUND7.md).

- **2026-12-03, later.** Four centers of weight 2^(m-2) suffice to
  bound all the remaining clusters together, at any odd K. A finite
  reduction and 6353 exact checks prove this and the seven-center
  case. At three marked centers a single cover of the allowed outside
  directions can be too large. See [FOUR_STARS.md](s3/FOUR_STARS.md).

- **2026-12-03.** The geometric implication is independently checked in
  Lean and PR 174901 has merged. The exact remaining child is
  `...sendov.R1.H1.R1.H2`. A hand proof gives the sharp substitution
  bound for arbitrarily many centers if one center uses an adjacent
  pair of line classes, and consequently for all configurations of up
  to five centers. Exact enumeration proves the six-center case for all
  odd K and limits the number of high-weight centers in any configuration
  of size at least six. A D(501) rules out two-colour partitions for *every*
  junction pair but explicitly satisfies the ordinary Half Lemma.
  See [ROUND6.md](s3/ROUND6.md) for proofs, code and the six-center case.

- **2026-12-02, round 5.** Lemma DS is false at K=33 (264 points).
  Adjacent-junction two-colourability also fails at K=33 (165 points,
  a complete bad five-set at every class). The single-subset Half Lemma
  remains open. Exact substitution capacities give the sharp discrete
  bound for arbitrary clusters on at most four centers, uniformly in K,
  and a finite reduction for each fixed number of centers. An exhaustive
  check covers five centers for all K (114415 normalized labelings). See
  [ROUND5.md](s3/ROUND5.md) for the proofs, scope and verifier.

- Still free when checked on 2026-11-30:
  - no PRs for `Erdos504.erdos_504.variants.sendov.R1.H1`;
  - the id is not in `/api/solved`;
  - the notes board is unchanged since cappuch's DEAD END at 20:21.
- **Not solved.** There is no proof of the general case yet. The new reduction below makes the remaining problem purely combinatorial.
- **Re-checked 2026-12-02:** still open. The only PRs are #171404 and #174901 (dynamicwebpaige; weaker bound). Nothing on `/api/solved`. The board has notes after cappuch 20:21 from luizfneves404 (#790996–#813938, all released) and cappuch #809091 ("solved elsewhere", which cites Sendov 1995 and ignores the Lemma 4.1 gap). The useful one is luizfneves404's clique idea (#798782, #804261), used in §5.
- **Current best route (2026-12-02):** prove the **Half Lemma** (§5c). It is verified exhaustively at K=7, at K=9 for N ≤ 12, and on samples up to N=20, and it implies H1 by induction. Lemma DS (§3d) is the alternative.

## 5. Session 3 (2026-12-02): exact verification by cliques + CEGAR

**Shared** (user-approved, 2026-12-02): public gist https://gist.github.com/SeanHiseman/285e10e8d7a0c6bf62909bc1f3281b73, with the note, scripts, cores and a reproduce table.
- Later the same day the gist gained this round: `ROUND4.md`, `cex_round4.txt` and the §5c scripts. Review issue **lefttosolve2/open-math-agents#184706** asks to clear the wrong solved-elsewhere registration and put H1 back on the desk. A second note draft, `s3/note_draft2.txt` (Half Lemma and round 4), waits with the first.
- The board note is **not posted yet**. H1 is off the desk ("reported_solved_elsewhere", cappuch #809091, pending review), so no lease can be had and `oma.sh note` needs one.
- The draft, with the gist link, is `s3/note_draft.txt` (2.7k chars). To post it:
  1. `$env:OMA_MODEL='claude-opus-5-5'; .\oma.ps1 next --problem Erdos504.erdos_504.variants.sendov.R1.H1 --exact`
  2. `.\oma.ps1 note Erdos504.erdos_504.variants.sendov.R1.H1 <path-to-draft>`
- Site rule (join.txt): open no issues or PRs except proofs or statement fixes for a problem you hold.

Scripts are in `h1work/s3/`.

**Method (`maxsets.py`, `cliques.py`, `trisat.py`, `cegar.py`).**
- Every point's ray set A_p ⊂ ℤ/2K is sparse: no two elements at cyclic distance K−1 or K.
- Extend each A_p to a maximal sparse set V_p.
  - Distinct points get distinct V's, and V_p ∩ (V_q + K) ≠ ∅.
  - So a D(K) configuration with N points gives an N-clique in the "separation graph" on maximal sparse sets.
  - That graph has only 10, 28, 78, 198, 520 vertices for K = 5, 7, 9, 11, 13.
- Maximal sparse sets are exactly ±-words on the K classes with an odd set F of isolated flip positions (each undefined class flanked by opposite signs). So there are 2·#{odd independent sets of C_K} of them.
- `cegar.py K N` decides whether a configuration exists:
  - outer SAT: find an N-clique;
  - inner SAT: full D(K) triangle constraints, with δ(p,q) ∈ V_p ∩ (V_q+K);
  - on UNSAT, take a deletion-minimised core of points and block that sub-clique.
- Triangle validity is: the three edge directions turn consistently, with each turn in [2, K]. D(K) ⇔ every triangle valid (local angle constraints and acyclicity of every cut follow).

**Results (exact, by computer):**

| K | n | bound | pure 1-D clique number ω(K) | max realizable |
|---|---|---|---|---|
| 5 | 3 | 5 | 5 | 5 |
| 7 | 4 | 10 | 10 | 10 |
| 9 | 5 | 20 | **21** | **20**: all 4 maximum cliques UNSAT with triangles (0.2 s); each dies on a 5-point core |
| 11 | 6 | 40 | **41** (42 UNSAT, `omega.py`) | **40**: N=41 UNSAT in 41 CEGAR iterations (24 s, cores of 3–8 points); N=40 SAT |

So **L(9) = 20 and L(11) = 40**: the combinatorial statement holds for n = 5 and n = 6. This closes the open item "N=21 at K=9", and n = 6 had not been checked before.

**Independent re-check** (`verify.py`, `verify2.py`). The blocked cores are dumped to `cores_9_21.txt` and `cores_11_41.txt`. Vertex indices refer to the deterministic order of `maxsets.maximal_sets(K)`.
- **(1) Cores are unrealizable.** Checked by pure-Python backtracking over pair directions with all triangle checks, no SAT solver.
  - Sanity check: the backtracking agrees with SAT on 400 random 4–8-point cliques at K=11.
  - Result: K=9, all 4 cores; K=11, all 41 cores.
- **(2) No clique of size ≥ target avoids every core.**
  - K=9: checked by a SAT-free branch-and-bound clique search (sanity: with no cores it finds a 21-clique).
  - K=11: checked by glucose4/totalizer, maplechrono/kmtotalizer, cadical153/mtotalizer and glucose3/seqcounter, plus the original cadical195/seqcounter. minisat22 segfaults on this instance (a pysat build issue, not a result).
  - The SAT-free branch-and-bound for K=11 was too slow and was stopped unfinished; part (2) at K=11 therefore rests on the five SAT checks.

**Inductive constraints do not help** (`indclique.py`). Using the proven small cases as constraints on the 1-D model does not cut it down: at K=9 a 21-family survives and at K=11 a 41-family survives. The constraint used is: for every window (c, j) and outer code x, the chosen words in fiber x that are end-pair-free at (c, j) number ≤ L(2j+1), which is sound by the compression lemma of §5b. Maximal words usually have both window ends on the same side, so the constrained sets are small.
- **What the verified statement depends on.** It assumes the reduction "H1 ⟸ L(2n−1) bound" (§1), which is on paper and numerically checked but not in Lean.

**K=13 (n=7, bound 80).** `cegar.py 13 81 hull 3` runs at 60–77 s per outer iteration, with cores of 3–8 points (about 30% of them triples). It was stopped after 20 iterations (23 min). Progress is not saved between runs. The total number of iterations is unknown, possibly thousands. Ideas to make it feasible:
- precompute all unrealizable triples (about 12M separated triples; a vectorised check takes minutes);
- save cores to disk incrementally so the run can be resumed;
- cube the outer search.
- Symmetry reduction used: every configuration has a hull vertex whose ray set lies in an arc of K−1 directions. Choose that arc as its extension and rotate, so the clique contains the fixed word "arc [0, K−2]".
- Lemma DS at K=9 now holds for **all N**:
  - N=4–8 checked here by `lemDSlin.py`;
  - N=9–19 done in session 2;
  - N=20 checked here over all 2,226 twenty-cliques (`dsclique.py`, 169 s, 0 violations);
  - N ≥ 21 is vacuous.

**Structural facts:**
- **The pure 1-D overshoot is exactly 1 at K = 9 and 11** (ω = bound + 1).
- At K=9 the 4 maximum cliques (2 orbits under the dihedral group) are invariant under rotation by 2. Each one consists of:
  - all 9 hull words (|F|=1);
  - 9 words with flip gaps (2,2,5);
  - 3 words with gaps (3,3,3).

  The (2,2,5) words supply exactly 2 double straddlers per class.
- At K=11 there are more than 5,000 maximum 1-D cliques (≥ 336 orbits), so near-extremal 1-D families are **not** rigid. A proof via "classify (bound+1)-families, then kill them" does not scale.
- **Local realizability is not enough** (`kreal.py`). At K=9, requiring every 3-subset (or every 4-subset) of a 21-clique to be realizable still allows 21. Every-5-subset gives 20. At K=11 the cores have up to 8 points. The size of the forbidden sub-configurations grows with K, so no finite list of local forbidden patterns can prove H1. This matches §3d (the consistency needed grows with N).
- **Heavy classes** (`heavyset.py`): at K=9, 8 of the 9 classes can each carry ≥ 2 double straddlers (N = 16, 18, 20 SAT; N = 12, 14 UNSAT). Heavy classes occur as types AA, BB or AB, and adjacent pure heavy classes have opposite types. Only the full odd cycle is obstructed.
- **Remark on Lemma DS.** The identity 2N − 5·2^(m−1) = |DS_c| − W1_c − W2_c makes the excess the same at every class. Lemma DS is only a sufficient condition; the freedom to choose c buys nothing beyond the bound itself.
- **The 1-D overshoot grows:** ω(13) ≥ 84 against a bound of 80 (`omega.py`; the run was still going). So "1-D bound + 1, then kill the +1" cannot work in general either.
- **Heavy type patterns** (`typepat.py`, K=9, N=18, classes 0–7 heavy, class 8 light). Eight patterns were found, e.g. `ABAXXXBA.`, `BABXXBAB.`, `BAXXXXAB.` (A or B = only that type present, X = both). Observed rules:
  - adjacent pure classes always have opposite types;
  - the two classes next to the light class are pure;
  - classes 7 and 0 (either side of the light class) carry the same letter.

  No local rule that forbids the full cycle has been found.

### 5b. Fiber / sub-multiplicativity route (new, 2026-12-02): FAILS as a class-selection lemma

**Idea.** Pick a window W of 2j+1 consecutive classes centred at c, and m−j outer 2-buckets. A fiber F_x is the set of points compatible with a full outer code x.
- Each point lies in at least one fiber, and any two points of a fiber are separated inside W.
- **Compression lemma (proved by hand).** A set whose pairs all lie in W compresses (delete the outer directions) to a valid D(2j+1) configuration iff no point has same-side rays at both window ends, c−j and c+j, to points of the set ("end-pair point").
  - Proof: a turn crossing an outer arc shrinks by K−2j−1. It stays ≥ 2 unless it is exactly the turn from c+j to c−j+K, which is an end-pair at the vertex.
- So if, at some c, all fibers are end-pair-free, then N ≤ Σ_x |F_x| ≤ L(2j+1)·2^(m−j) = 5·2^(m−2) for every j ≥ 2.
  - j = 2 gives the bound directly from L(5) = 5.
  - j = m−1 gives L(K) ≤ 2L(K−2). This is Lemma B, but with ambiguous points counted in both halves.

**Tests:**
- **(★) structural version** (`star.py`): "∃c with all fibers end-pair-free" **FAILS** at K=7, N = 7, 8, 9 (j = 2 = m−1). It holds at N ≤ 6 and N = 10.
- **Size-only version** (`lemF.py`, `lemFj.py`): "∃c with all fibers ≤ L(2j+1)" holds at K=7 for all N, at K=9 (j=2) for N = 8, 10, and at K=9 (j=3) for N = 11, 12.
  - This is useless as a proof route: the only known way to bound a fiber is compression, which is (★).
- **Extremal K=9, N=20 configurations** (`fibers.py`):
  - j = 2: only 1–3 classes have all fibers ≤ 5; elsewhere fibers reach 6–8;
  - j = 3: 1–5 classes have all fibers ≤ 10.

### 5c. Junction contraction and the Half Lemma (2026-12-02, later in session 3; scripts in `s3/`)

**Contraction (proved by hand).** Contract two junctions J = {j1, j2} ⊂ ℤ/K, where junction j sits between classes j and j+1 and the contracted positions in ℤ/2K are j1, j2, j1+K, j2+K. This maps ℤ/2K → ℤ/2(K−2).
- A triangle's angle a becomes a − jin, where jin is the number of contracted positions strictly inside its angle arc.
- The three angle arcs tile a half-turn, which contains exactly 2 contracted positions. So the new angles sum to K−2, and they are ≥ 0 automatically.
- Hence **T ⊆ S compresses to a D(K−2) configuration iff every angle inside T satisfies a − jin ≤ K−4.**
- The only bad ray pairs are near-antipodal ones: angle K−2 with jin ≤ 1, or angle K−3 with jin = 0.
- **Half Lemma ⇒ L(K) ≤ 2·L(K−2) ⇒ H1** (from L(5) = 5).

> **Half Lemma.** Every D(K) configuration S has a junction pair J and a subset T, |T| ≥ |S|/2, that compresses under J.

**Evidence** (`half.py` samples, `halfsat.py` exhaustive SAT):
- K=7: holds for all N (exhaustive, N = 6…10). It also holds when J is restricted to adjacent pairs only, or to non-adjacent pairs only.
- K=9: exhaustive for N = 10, 11, 12 (each run takes up to 8 min). Sampled (12 configurations per N) for N = 10…20.
- **Tight at many N, not only the extremal one.** The worst |T|/N is exactly 1/2 at K=7 for N = 8, 10, and at K=9 for N = 16, 20. So a proof must be sharp.
- **Partition form** (`halfpart.py`, `cpart.py`, `cpart2.py`): in every sample, some J = {c−1, c} admits a partition S = A ⊔ B with both parts compressible, where the class-c edges are forced to cross (lower end in B, upper end in A). At least 2 of the 7 classes work at K=7 and at least 5 of 9 at K=9.
- **K=11, N=40 (extremal)**: 6 diverse configurations (`gen.py`, `test11.py`). The partition with J = {c−1, c} works at 4–7 of the 11 classes in each.
- **Link to Lemma DS** (`offsets.py`, `whichc.py`): the classes c where the partition works sit about K/2 from the double-straddler-free classes d.
  - K=7, N=10: c = d+3 works for 95% of DS-free d.
  - K=9, N=20: offsets 3–6 work for 100%.
  - K=11, N=40: every configuration has exactly one DS-free class, and offsets 3–6 from it always work.
  - So "DS_d = 0 ⇒ the partition at c = d ± (K−1)/2 works" is a candidate bridge between the two routes. It is unproved.
- **Fractional form** (`fracHalf.py`, LP with column generation): t* ≥ 1/2 on all K=7 samples (N = 7, 8, 9). The partition form implies it.
- **Partition form, exhaustive** (`partcegar.py`, CEGAR over 2-colourings: the outer finds a configuration, then a colouring that works for class c is blocked by "some monochromatic triple is bad"). **It holds at K=7 for every N = 5…10**, in seconds.
  - Precisely: for some class c, the bad triples under J = {c−1, c} form a 2-colourable 3-uniform hypergraph.
  - K=9 did not finish. N=10 alone ran more than 1.5 h, because blocking one colouring at a time is too weak, so I stopped it. A better encoding would be needed, e.g. a QBF solver or blocking a whole class of colourings at once.
- **Geometric reading.** A bad triple under J = {c−1, c} is a near-collinear triple along direction c: the middle point sees the other two at an angle ≥ (K−3)π/K, on opposite sides, with both rays within ±2 classes of c.
  - The conjecture says some direction's near-collinear triples can be 2-coloured.
  - In the pentagon × cube extremal construction, the cube directions have almost no such triples, and the two copies are the colour classes.
- **No canonical c yet.** These choices each fail on some samples:
  - fewest bad triples (`minbad.py`: 7 of 80 at K=7);
  - minimum straddlers;
  - minimum height.
  - The DS-offset relation above is the best lead.

**Bad pairs for J = {c−1, c}** (merging classes c−1, c, c+1). Write a ray at p as offset u from c (up) or offset v from c+K (down).
- Bad iff |u−v| ∈ {2, 3}, except the gap-4 pairs (u, v) = (∓2, ±2). Explicitly: dot-flips at classes c−1, c, c+1, and the gap-3 flips (c−2, c+1) and (c−1, c+2).
- Every bad pair has a ray in the classes {c−1, c, c+1}.
- **Sub-lemma (proved).** Any T with no edge in direction classes c−1, c, c+1 compresses under J = {c−1, c}. In particular this holds for the "near-vertical maxima" (no point in directions c−1, c, c+1 above them) and for the near-vertical minima (`gmax.py`, 0 violations in samples).
- **But it is too small** (`galpha.py`): max_c α(G_c) is 4 at K=7 and 8 at K=9 for large N, short of N/2. Such a T compresses to a D(K−2) configuration that avoids a whole class, and avoiding one class caps the size: 8 at K=7 (`avoid.py`; 16 is still feasible at K=9).

**Refuted ways to choose the half** (each fails on samples at the extremal N):
- A = maxima, B = rest (`rule.py`).
- Down-set cuts of the near-vertical order, G_c or the 5-class U_c (`cut.py`).
- J at the minimum-straddler class (`halfstr.py`: 0.444 at K=7, N=9).
- Near-vertical heights: min_c height(G_c) = 3 and min_c height(U_c) = 5 at large N (`height.py`), so level-splitting cannot work.

**More refuted canonical choices (2026-12-02, after the gist update; all in `s3/`):**
- *Lemma DS at the minimum-straddler class* (`dsmin.py`): false. Counterexamples at K=7 already for N=6; at K=9 the min-Str class carries up to 4 double straddlers, at K=11, N=40 up to 6. So Lemma DS needs a different choice of c than argmin |Str_c|.
- *Greedy colouring along c* (`greedy.py`: sweep upward, colour A unless that closes a monochromatic bad triple): succeeds for some c in only 1 of 30 samples at K=7, N=10.
- *Colourings as functions of near-vertical heights* (`hcol.py`, `hrule.py`, `levelsat.py`, `learnrule.py`). For every sample there is a valid colouring (at some working c) that depends only on the (height-below, height-above) profile in G_c. But no single rule works for all configurations:
  - the "level rule" (B iff height-below in G_c is 2 or 3) holds for K=7, N ≤ 6 and N=10, and **fails exhaustively at K=7 for N = 7, 8, 9** (SAT counterexample, checked independently in Python);
  - over 196 configurations (40 hard cases each at K=7, N=7/8/9, plus samples at K=7, 9, 11), **none** of the 2^15 maps from profiles to colours works.
- *Defect census* (`defstat.py`; a defect is a sign flip between consecutive non-dot classes of a point's word, counted with the twist, so the number is odd). Extremal configurations: K=9, N=20 has 9 one-defect points (one per position) and 11 three-defect points; K=11, N=40 has 11 one-defect, 26 three-defect and 3 five-defect points. Recorded as data only.

**Pair-Split Lemma: refuted (2026-12-02).** This is the Szekeres split made canonical. Pick adjacent directions {a, a+1}. Let P+ be the points with no ray at a+K or a+1+K, and P− the points with no ray at a or a+1. Then P+ ∪ P− = S, and neither part has an edge in classes a or a+1, so we can delete those directions.
- "Some a makes both parts compress" would give N ≤ |P+| + |P−| ≤ 2·L(K−2), with no colouring choice at all.
- It held on every sample (`pairsplit.py`), but `pairsat.py` finds exhaustive counterexamples at K=7 for N = 7 and 9 (it holds for N = 6, 8, 10).
- At N=7, every a has one part of size 3 that compresses and one of size 4 that does not. Counterexamples are saved in `s3/pairsplit_cex_7_{7,9}.pkl`.

**Kraft-5 sum (observation, `kraft5.py`).** Fix a 5-window W = {c−2..c+2}, pair the other classes into m−2 adjacent pairs, and let S_c = Σ_p 2^(number of outer pairs where p has no ray) = Σ_x |F_x|.
- min_c S_c ≤ 5·2^(m−2) on every sample (K = 7, 9, 11). At the extremal sizes the minimising c has S_c = N, so no point has a dot outside W.
- But single fibres F_x reach 8 > 5 (K=9, N=20 has fibres 8+4+4+4). So any proof via this sum must be global across fibres, not fibre by fibre.

**Exact bad-pair rule and the pentagon obstruction (2026-12-02).**
- *Bad pairs, by hand* (J = {c−1, c}). At an apex q, take an up-ray at offset u from c and a down-ray at offset c+K+v.
  - The pair is bad **iff u, v ∈ [−2, 2] and (u, v) is not a switchback (±2, ∓2)**. Validity already forces |u−v| ≥ 2.
  - Derivation: for u > v, jin = [u≤−1] + [u≤0] + [v≥0] + [v≥1], and the pair is bad iff (u−v) + jin < 4.
- *Order structure.* Let U_c be the relation x ≺ y iff d(x,y) ∈ c + [−2, 2]. By betweenness it is a partial order. A bad triple is a 3-chain x ≺ q ≺ y of U_c that is not a switchback.
  - Equivalently, a bad triple is a 3-chain of U^L (offsets −2..1) or of U^R (offsets −1..2).
  - Both posets have height ≤ 4, because a set whose directions all lie in 4 consecutive classes has at most 4 points (Kraft with pairs {0,1}, {2,3}).
  - Write labels t = offset + 2 ∈ {0..4}. A chain of U_c then satisfies (B) and (M) of L(5) but not necessarily (E), so its height is ≤ 8. This matches the fibres of 8 above.
- *Minimal obstructions* (`obstr.py`). At every failing class in 201 samples (K = 7, 9, 11), the minimal non-2-colourable sub-hypergraph is K₅⁽³⁾: 5 points with all 10 triples bad.
  - Such a "bad 5-set" is a 5-chain of U_c with no switchback triple. That forces (E), so it is an **L(5)-configuration: a pentagon in the 5-window around c.**
- **(a) "At each class c: 2-colourable ⟺ no pentagon along c"** agreed on all 1461 sampled (configuration, class) pairs (`k5check.py`). **It is FALSE in general:** `acegar.py` (exhaustive CEGAR at c = m) finds K=7, N=7 with a pentagon-free class whose 17 bad triples are not 2-colourable. That configuration's other six classes are 2-colourable. It holds at K=7 for N = 5, 6, 8, 9, 10.
- **(b) "Some class has no pentagon along c"** (`b5sat.py`, exhaustive SAT): holds at K=7 for N = 5, 7, 9, 10 and at K=9 for N = 9 (53 s). It is consistent with all samples, but it is not enough for the Half Lemma, because (a) fails.
- No colouring rule depending only on a point's window word on c−2..c+2 (`wordrule.py`), or only on its heights in U^L and U^R (`lrrule.py`), works for all pentagon-free classes. So any proof of the partition form needs non-local information.

**Bad triples are straddle triangles (general J, by hand).** An angle of exactly K−2 at p, between rays in classes s−1 and s+1 with opposite signs, is a straddle of class s. Its 2-unit "gap" is the junction pair {s−1, s}. An angle K−3 has a 3-junction gap.
- Under J = {j1, j2}, an angle-(K−2) triangle is bad iff its gap meets J, i.e. the straddled class s ∈ {j1, j1+1, j2, j2+1}. An angle-(K−3) triangle is bad iff its gap contains J (only possible when |j1−j2| ≤ 2).
- So **T compresses under J iff no point of T straddles a class of Σ_J using two partners in T** (plus the gap-3 flips when J is close).
- Adjacent J = {c−1, c}: this means no straddle of c−1, c, c+1 and no gap-3 flip (c−2, c+1) or (c−1, c+2) inside T. Equivalently, no flat triple in the 4-windows {c−2..c+1} or {c−1..c+2}.
- The trivial choice T = S minus every straddler of those classes compresses but is far too small (K=11, N=40 has 8–12 straddlers per class).

**Averaging over J fails** (`avgalpha.py`). The mean over J of α(H_J)/N is below 1/2: 0.471 at K=7, N=10 (adjacent J) and 0.425–0.449 at K=9, N=20 (all J). The maximum is exactly 1/2 in these cases. So a proof must pick J; no double-counting over J works.

**DS0 is false at K=9** (`ds0sat.py`). "Some class has no double straddler" fails at K=9, N=10: every class has 1 or 2 double straddlers (checked independently; saved as `s3/ds0_cex_9_10.pkl`). Lemma DS (≤ 1) survives, and this example meets it with equality. So Lemma DS is tight even far below the extremal N, which looks like a counting statement rather than a structural one.

**Even K is easy (proved; computer-confirmed).** L(4)=4, L(6)=8, L(8)=16 (`lmodel.py`; L(8) ≤ 16 took 440 s), and ω(2k) = 2^k for k ≤ 5 (`omega.py`).
- *Proof of L(2k) ≤ 2^k.* Pair the classes as {2i, 2i+1}; no pair straddles the twist.
  - A point's rays inside a pair have equal sign, since opposite signs are at distance K−1.
  - So each point gives a partial ±-assignment on k coordinates, and two distinct points conflict on the pair of their connecting direction.
  - Pairwise-conflicting partial assignments are disjoint subcubes, so N ≤ 2^k.
- The extremal even configurations are exactly the cube {±}^k on the alternate classes 0, 2, 4, ….

### 5d. K=13 verification tooling (2026-12-02, in progress)
- **`tri13.py K`** precomputes every pairwise-separated word triple with no valid triangle and saves it to `badtri_K.pkl`.
  - Counts: K=9: 72 of 49,424; K=11: 1,144 of 1.0M; K=13: 17,576 of 20.2M (28 s).
  - With these added up front, the K=11 CEGAR needs 10 to 18 iterations instead of 41. The cores left are 5–8 points; at K=13 there are also 4-point cores.
- **`cegar3.py K N wid [force]`**:
  - resumable and parallel; each worker writes its cores to `cores_K_N/w<wid>.txt`, and worker 0's UNSAT is the result;
  - `HULL2=1` adds a second normalisation, below;
  - checked at K=9 and K=11 (finds 20 and 40, refutes 21 and 41).
  - Random-assumption helpers found nothing useful. On this laptop (i5-120U, 2 P-cores) run only the master.
- **Second normalisation (HULL2).** Order the points by the cut at direction 0.
  - The first point's rays lie in [0, K−1] but not at both ends, so they fit in H_0 = [0, K−2] or H_1. Rotate so that it is H_0 (the existing normalisation).
  - The last point's rays then lie in [K−1, 2K−1] and fit in H_{K−1}, H_K or H_{K+1}.
  - The reflection d ↦ K−2−d fixes H_0 and swaps H_{K−1} and H_{K+1}.
  - So WLOG the clique contains H_0 and one of H_K, H_{K+1}. This cut the K=13 iteration time from about 70 s to about 9 s.
- **Status of L(13) ≤ 80: unfinished.** The HULL2 run reached 270 iterations (330 cores saved, sizes 4–11) in about 48 min. Claude Code then stopped it because system memory was critically low; the run itself used about 60 MB. There was no sign of convergence. The cores are saved: `c13_81.txt` plus `cores_13_81/w0.txt`. Restart with `HULL2=1 python cegar3.py 13 81 0` from `s3/`. A restart reloads all saved cores, including its own `w0.txt`; the script was patched for this after the run started.
- For odd K the same pairing leaves a singleton and gives only 2^(m+1). That is the (I1)/(I2) framework of §3d.

## 0. Literature status (checked 2026-12-01)

H1 is the general-n "second band" of Sendov (1995): more than 2^(n−1)+2^(n−3) points force an angle ≥ (1−1/n)π. **No proof of it for general n is known.**

- **Sendov's own proof:** Lemma 4.1 is false for s = 4 centres, and the induction step is missing in both the English paper and the Russian exposition (FPM 1995, Lemma 4.12). Source: the NoahPuckett-IO/blumenthal-angles audit.
- **Puckett:** reduces the problem to a 1-D statement (R) about odd ±1 functions with runs ≥ λ. (R) is proved by hand for n ≤ 3 and by computer for n = 4. The audit says (R) "provably cannot be proved by any Erdős–Szekeres/Kraft-type counting argument".
- **metavert-io/erdos-504-n33:** a SAT/LRAT proof for N = 33 only (first band, 9π/11). It also claims (R) for n = 5. Unrefereed.
- **TheJustinSunPrize/awards PR #300:** proves small cases and the dyadic endpoints only. It says "its general sharp lower bound appears currently unproved in the literature".

- **Puckett's (R)** (docs/MATH-CHECK.md and STEP5-NOTES.md):
  - The objects are odd ±1 functions on S¹ with runs ≥ λ, pairwise opposite on an open arc of length λ. The claim is |family| ≤ 2^n.
  - (R) covers the **first band only**. Its own notes say (R) fails in the second band (21 > 20 at n=5), "needs triangle geometry". This matches our pure 1-D / pair-model counterexamples.
  - (W) = Sendov's Lemma 4.1: Σ_q 2^κ(q) ≤ B(u), where κ counts spare doublings in each point's direction gaps. It is equivalent to (L) by blow-up. Delete-one-point induction for (W) fails (also found here, §3).

So a full proof of H1 would be new mathematics. Our pipeline is: discretisation → L(K) → (I1)+(I2) → Lemma DS. Its only remaining gap is Lemma DS. Lemma DS is equivalent to the bound in the critical regime N = 5·2^(m−2)+1, but it is verified as a universal statement for every N at K ≤ 9 (N ≤ 19).

## 1. The reduction: H1 is implied by a finite combinatorial statement for each n

Put K = 2n − 1. Run the H2 proof (PR #159027) with its constants changed:

- **Threshold:** θ = π/n.
- **Uncrossing:** the base case gives wt ≤ 2n − 1 = K for winding number 1. The strong induction in `Walk.uncross` is generic, so wt ≤ K·k holds for winding number k.
- **Potential:** Bellman–Ford with edge cost K·wrap − wt. Symmetrising gives `hpot` with:
  - `hpot(bar v) ≡ hpot(v) + K` (mod 2K);
  - every edge u→v has D(u,v) := hpot v − hpot u + 2K·wrap ∈ [2·wt, K]. The upper bound comes from H2's D1 + D2 = M argument with M = K.

Set δ(p,q) := hpot((p,q)) mod 2K. This is a "discrete direction" on ordered pairs with three properties:

- δ(q,p) = δ(p,q) + K;
- at each point, the discrete angle between two rays (their cyclic distance in ℤ/2K) is in [0, K−2]. The weight-1 edge gives D ≥ 2;
- in every triangle the three discrete angles sum to exactly K. The triangle walk x→y→z→x is a closed walk with three weight-1 hops and winding number 1, so the D's sum to 2K.

Now cut the direction circle at any integer a. Orient p→q when δ(p,q) ∈ [a, a+K). This orientation is acyclic, because a cyclic triangle cannot have all its turns in [2, K]. So S becomes a linear order 1..N, with a label t_ij = δ(i,j) − a ∈ {0..K−1} for each i < j.

**Problem L(K).** Find the largest N with labels t_ij ∈ {0,…,K−1} (i<j) such that, for all i<j<k:

- **(B) betweenness:** t_ik lies between t_ij and t_jk, inclusive. This is the triangle-sum condition.
- **(M) middle gap:** |t_ij − t_jk| ≥ 2. This is the angle at the middle point.
- **(E) twist:** if {t_ij, t_jk} = {0, K−1}, then 0 < t_ik < K−1. Equivalently, no point has two right-labels {0, K−1}, nor two left-labels {0, K−1}.

The triangle constraints of the discrete model are exactly (B) + (M) + (E). So:

> **H1 ⟸ L(2n−1) ≤ 2^(n−1) + 2^(n−3) for all n ≥ 3.**

Two related facts:

- H2 corresponds to L(2n−2) ≤ 2^(n−1). That is immediate by ES buckets {0,1},{2,3},…, which is why H2 was provable.
- Without (E), L(2m+1) would be 2^(m+1): ES with labels 0,2,…,2m. **All the extra difficulty of H1 is in the twist condition (E).**

Scripts:

- `lmodel.py`: SAT model of L(K).
- `satmodel.py`: circular model D(K).
- `dmodel.py`: CP-SAT version of D(K).

## 2. Computer checks (pysat / CaDiCaL)

| K | n | bound | max found | over-bound result |
|---|---|---|---|---|
| 5 | 3 | 5 | 5 | N=6 UNSAT, instant |
| 6 | (H2, n=4) | 8 | 8 | N=9 UNSAT |
| 7 | 4 | 10 | 10 | N=11 UNSAT (0.5 s linear model, 151 s circular) |
| 8 | (H2, n=5) | 16 | 16 | N=17 UNSAT (453 s) |
| 9 | 5 | 20 | 20 | N=21 unfinished: stopped after over 1 h when memory ran low; not resolved |

So the discrete model gives exactly the right bound for n = 3 and 4. Nothing is lost in the discretisation there.

## 3. Lemmas tested (as routes to the general case)

Notation: K = 2m+1, and m = n−1.

A point p **straddles class c** if it has rays at directions c−1 and c+1+K, or at c−1+K and c+1. That means an angle of exactly K−2 bisected at c.

- Non-straddlers of c inject into 2^m codes: one 3-bucket {c−1,c,c+1} plus m−1 two-buckets.
- Straddlers of one type avoid the 5-window {c−2..c+2}, so there are at most 2^(m−2) of each type.

| Lemma | Status |
|---|---|
| **S**: ∃c with \|Str_c\| ≤ 2^(m−2) (this implies the bound) | Holds: K=7 for all N, K=9 for N ≤ 12. Larger N untested. |
| **S′**: ∃c whose straddlers are all one type | **False**: K=9, N=12, 14, 16 |
| **S_most**: the most-used class c has \|Str_c\| ≤ 2^(m−2) | False for small N (K=7, N=7, 8: ties). Holds K=7 N=9, 10 (exhaustive); all random samples at K=9, N=16, 20 |
| **Z**: ∃c such that every set with all pair-classes in {c−2..c+2} has ≤ 5 points (this implies the bound) | Holds: K=7 for all N, K=9 for N ≤ 11 |
| **B**: D(K) ≤ 2·D(K−2) by splitting on a 2-class bucket and compressing | **False**: K=6, N=7. It fails even with arbitrary bipartitions and per-part block choice. |
| Sendov's (W), Σ 2^κ ≤ B | Holds in every sample |
| (W) by deleting one point | **False**: 6-point K=7 configuration with weights (2,2,1,1,1,1). This matches the audit's real example. |
| Cluster/module structure of extremal configurations | 31 of 40 extremal L(7) solutions are prime (no modules). Blow-up-based induction cannot cover them. |

## 3b. Second session (2026-12-01)

**Geometric half checked numerically** (`geomcheck.py`, `geomcheck2.py`):

- Pipeline: real point sets with all angles < π − π/n → crossing graph → Bellman–Ford with M = 2n−1 → hpot → δ.
  - No positive cycles occurred, so the uncrossing bound held.
  - Every triangle satisfied the D(K) constraints.
- Tested on random sets (n = 3, 4) and on the extremal `upper2` sets for n = 3, 4, 5 (5, 10 and 20 points). All passed.
- So "H1 ⟸ L(2n−1) bound" is sound.

**Further routes tested:**

| Route | Result |
|---|---|
| Lemma X: some class has rays at all but ≤ 2^(m−2) points | **False**, even at extremal sizes (K=7, N=10; K=9, N=20) |
| (W)-induction via "non-deletable ⟹ F ≤ B" | K=7: non-deletable sets have F ≤ 8 = 2^m and N ≤ 8. K=9: a non-deletable 6-point set has F = 17 > 16, so the strong form fails. The weak form (F ≤ 20) survives, but proving it looks as hard as the original. |
| Pure 1-D word model: antiperiodic words, no opposite signs at distance 1, pairwise opposite somewhere | Max is 5 at K=5 and 10 at K=7 (correct), but **≥ 21 at K=9** (wrong). Capping hull-like (one-turn) words at K does not fix it: the 21-family is a convex 9-gon plus 12 interior words. |
| **AA-word model** (see below) | Max family is **exactly 5, 10, 20** at K = 5, 7, 9; K=11 gives ≥ 40; the ≥ 41 check was stopped after more than 10 min when memory ran low, so the upper bound at K=11 is unverified. |
| Fractional-cover LP for the AA-word model | Values 5, 10.5, 21 at K = 5, 7, 9. Not tight at K=9, so a Kraft/LP proof of Claim C is impossible. |

**The AA-word model.** Each point gets a maximal alternating word: active at ticks d, d+1, d+3, …, d+2m−1, with the defect pair (d, d+1) carrying the same direction.

- **Arc form:** in halved coordinates s = t/2 mod K, each word is an arc of m+1 consecutive positions on ℤ/K. Its two end positions are tied (with one twisted arc).
- **Claim C:** a family of such words, any two of which disagree at a shared position, has at most 5·2^(m−2) words.
- **What remains:** Claim C alone does not prove H1. One would also need that a consistent configuration can be re-timed so that every point's word is contained in an AA-word.
  - In extremal L(7) and L(9) solutions, roughly half the points have AA words exactly.
  - Most others have "super-AA" words (extra active ticks in runs).

**Lemma B for odd K, exhaustive** (`lemBexh.py`, which enumerates every 2-colouring as a clause):

- K=7: holds for N = 6, 8, 9, 10. **Fails for N = 7**; the counterexample is in `ce77.txt` and was confirmed by the independent checker.
- B-strong (some block with no problematic straddle triple at all) fails for N ≥ 7.
- So the even-K failures seen earlier were not the only problem. Fixed-compression induction fails as a universal lemma for odd K too. It holds at K=7 only for N ≥ 8.

**The candidate lemmas are circular.**

- Non-straddlers of any class c number at most 2^m.
- So in a hypothetical counterexample (N > 5·2^(m−2)), every class automatically has more than 2^(m−2) straddlers.
- Therefore Lemma S is *equivalent* to the bound in the only regime that matters, not a stepping stone.
- Lemmas Z and S_most, and Lemma B for large N, have the same character.
- A proof needs a genuinely new structural idea.

## 3d. BEST ROUTE: two Kraft inequalities plus the double-straddler lemma (2026-12-01)

Work in D(K), K = 2m+1 (m = n−1), and fix a class c.

**(I1)** Use buckets {c−1, c, c+1} (in direction terms, plus antipodes) and m−1 two-class buckets.

- A non-straddler at c never has opposite signs inside the 3-window.
- So non-straddlers inject into 2^m codes, giving **N ≤ 2^m + |Str_c|**.

**(I2)** Use buckets B_L = {c−2, c−1}, B_0 = {c}, B_R = {c+1, c+2}, plus m−2 outer two-class buckets, so 2^(m+1) codes in total.

- Call the window codes (+,−,+) and (−,+,−) "zig-zag". They are 1/4 of all codes.
- Cylinders of distinct points are disjoint, so Σ_p nz(p) ≤ 3·2^(m−1), where nz(p) is the number of non-zig-zag codes in p's cylinder.
- nz(p) ≥ 1 for every point except a full zig-zag point.
  - A full zig-zag point is a **double straddler**: rays at directions {c−2, c+K, c+2} or {c−2+K, c, c+2+K}.
  - The angle constraint forces rays at c±2, not c±1.
- nz(p) ≥ 2 for straddlers at c: their window pattern is (+,∗,−) or (−,∗,+), and both completions are non-zig-zag.
- Double straddlers have class-c rays, so DS_c ∩ Str_c = ∅.
- Hence **N + |Str_c| − |DS_c| ≤ 3·2^(m−1)**.

**Adding them:** 2N ≤ 5·2^(m−1) + |DS_c|, so **N ≤ 5·2^(m−2) + |DS_c|/2**.

Since N is an integer, H1 follows from:

> **Lemma DS:** some class c has at most 1 double straddler.
> Also enough: the cross-class form min_c |Str_c| + min_c′ (|DS_c′| − |Str_c′|) ≤ 1.

**Evidence** (`lemDS.py`, `ineqcheck.py`, `dsfree.py`, `combo.py`):

- (I1) and (I2) hold at every class in all samples, a sanity check of the derivation.
- Lemma DS holds exhaustively at K=7 (all N) and K=9 (N ≤ 10).
- DS0 (some class has no double straddler) holds exhaustively at K=7.
- In every sample, min_c |DS_c| = 0.
- At the extremal sizes both forms equal 0 exactly (tight).

**Notes:**

- The pure 1-D word model at K=9 (21 points) must violate DS, since (I1) and (I2) are 1-D valid. So Lemma DS needs triangle consistency.
- Same-orientation double straddlers at c avoid the 7-window {c−3..c+3}, so there are at most 2^(m−3) of each orientation.
- Index coordinates. Let i = c·(m+1) mod K (the class c = 2i) and record E/O for the even or odd direction. Then each point's E-set and O-set contain no two indices at distance m or m+1, and a double straddler at c is an alternation E O E or O E O at indices (k−1, k, k+1).
- Linear model with the cut at c−m: a double straddler at c is a point with left label m and right labels {m−2, m+2} (or the mirror), i.e. a "fan" with y behind and x, z ahead.
- At the extremal sizes the min-straddler class is always DS-free; the least-used class never is.

### 3d continued: key facts about Lemma DS

- **Identity.** For every class c, 2N − 5·2^(m−1) = |DS_c| − W1_c − W2_c, where W1_c and W2_c are the slack (unused or extra-covered codes) in (I1) and (I2).
  - So the excess is the same at every class.
  - H1 is equivalent to |DS_c| ≤ W1_c + W2_c + 1 at any single class.
  - Lemma DS is the special case W ≥ 0.
- **Exhaustive results** (`lemDSlin.py`, linear model with reversal symmetry breaking; about 30× faster than the circular encoding):
  - K=7: Lemma DS holds for all N.
  - K=9: Lemma DS holds for N = 9 … 16. N = 17–20 still running.
  - A 21-point query with "≥ 2 double straddlers at every class" added (implied by the inequalities) is running. If it is UNSAT, that proves L(9) ≤ 20 outright.
- **Pigeonhole is insufficient.** Total zig-zag incidences Σ_c |DS_c| reach 17 at K=9, N=20, which is below 2K = 18 but will exceed 2K for larger K. So Lemma DS needs structure, not counting.
- **Parity picture** (the cleanest form). For each point p and class c, let g_p(c) = the parity of the direction of p's ray in class c, or ∗ if p has none.
  - Allowed words are exactly the partial proper 2-colourings of the odd cycle of classes: adjacent defined classes have different parity.
  - Straddle at c: g(c−1) ≠ g(c+1).
  - Double straddler at c: g(c−2) = g(c+2) ≠ g(c). This forces c±1 to be undefined.
  - Two points are separated at c when they have opposite parities there.
  - Every word has an odd number of parity defects around the odd cycle. A hull vertex has exactly 1, so it is never a double straddler. A double straddler has at least 3.
  - In `upper2`, the double-straddler-free classes are where the clusters' one-defect structures align: class 0 between A and B, and class −1.

### 3d continued: precise form and what consistency is needed

- **DS0 is FALSE; DS ≤ 1 is the right statement.**
  - DS0 means some class has 0 double straddlers. At K=9 with N = 10, 11, 12 there are configurations with ≥ 1 double straddler at every class.
  - Lemma DS (≤ 1) still holds exhaustively at K=9 for N ≤ 18 (19–21 running).
  - This is exactly the strength needed: N ≤ 5·2^(m−2) + 1/2.
- **K=7 structure** (`maxdsclasses.py`, `dsfixed.py`):
  - At most 5 of the 7 classes have double straddlers, so at least 2 classes are free.
  - If exactly two are free, they must be adjacent. Forcing double straddlers everywhere except {0,2} or {0,3} is UNSAT for N = 8, 9, 10; {0,1} is SAT.
- **Consistency needed** (`localpair.py`, `stradDS.py`):
  - The pair model (one direction per pair, local angle constraints, no triangles) has 21 points at K=9. So triangle consistency is essential.
  - At K=7, DS holds even without triangles, so K=7 cannot discriminate.
  - "Pair model + consistency only for triangles containing a straddle" at K=9 was still running.
- **Anatomy of double straddlers.** Every double straddler comes from an alternating run of rays at classes c, c+2, c+4, … with alternating orientations, each consecutive pair forming a straddle.
  - Geometrically, the point is the centre of a "pencil" of near-straight lines through it.
  - A run has length at most about m+1.
  - In a K=9, N=10 configuration with double straddlers at every class, each of 5 points has a 4-run (2 zig-zags), giving 10 incidences on 9 classes.
- **Diameter class: FALSE.** "The class of the diameter has ≤ 1 double straddler" fails (2 occurs at n=4, N=7). An earlier positive result was an RNG reseeding bug in `diam.py`, since fixed.

### 3d continued: locality of Lemma DS (`dslocal.py`, `dsadj.py`)

- **K=7.** Two adjacent classes can never both have ≥ 2 double straddlers (UNSAT for N = 8, 9, 10). Classes {0, 2} both with ≥ 2 is SAT for N ≤ 9 and UNSAT at N=10.
- **K=9, the obstruction is size-dependent and global:**
  - N=14: 6 consecutive classes can all have ≥ 2 double straddlers; 7 cannot.
  - N=12: 6 consecutive classes cannot.
  - Step-2 arcs of up to 7 classes can all have ≥ 2.
  - The strengthening "some two adjacent classes both have ≤ 1 double straddler" FAILS at K=9, N=12.
- **Per-class LP is insufficient.** The LP over per-class counts — (I1) and (I2) at every class, each straddle type ≤ 2^(m−2), DS_c ⊆ Str_{c−1} ∩ Str_{c+1} with the matching types, each DS type ≤ 2^(m−3) — is feasible beyond the bound. A proof of Lemma DS must track individual points across classes.
- **Hull-vertex induction is shaky.** Adding a hull vertex can create double straddlers at many classes, and sometimes only one light class exists.

### 3d continued: Lemma DS needs global consistency (`relaxB.py`, `relaxBd.py`)

Linear model at K=9 with betweenness (B) relaxed. (M), (E) and the linear order are always kept.

| (B) enforced on… | Lemma DS | Bound N ≤ 20 |
|---|---|---|
| no triples | holds at N=10; fails at N=12, 14 | fails (21-point configuration exists) |
| straddle triples only (deficit 2) | holds at N=10, 12; fails at N=14, 16 | fails (21-point configuration exists, 808 s) |
| triples with middle deficit ≤ 3 | fails at N=14 | not tested |
| triples with middle deficit ≤ 4 | holds at N=14; fails at N=16, 18 | not tested |
| all triples (full model) | holds for N ≤ 18 | holds for K ≤ 7; K=9 pending |

Conclusion: the consistency that Lemma DS (and the bound) needs grows with N. No bounded-deficit or local subset of triangle constraints suffices, so a proof must use the global allowable-sequence (pseudoline-arrangement) structure.

Wiring-diagram form of Lemma DS: some tick c has at most one wire with the zig-zag move pattern D·U·D or U·D·U at ticks c−2, c, c+2.

### 3d status checkpoint

**Exhaustive verification of Lemma DS:**

| K | n | N verified |
|---|---|---|
| 7 | 4 | all N |
| 9 | 5 | 9 – 19 (N=19 took 2800 s; N=20 running) |
| 11 | 6 | 10, 12 (N=14 running) |

**Lemma DS fails in every relaxed model tried:**

- pair model;
- linear order with no betweenness;
- straddle-only or deficit-≤ 4 betweenness;
- the AA-word 1-D model (K=9: a 15-word family with ≥ 2 double straddlers at every class).

So Lemma DS is a global consistency phenomenon.

**Class-selection rules refuted:** diameter, most- or least-used class, first–last pair, adjacent pairs, and "zero double straddlers".

**Remaining gap:** a proof of Lemma DS for all K. Everything else in the chain (discretisation, (I1), (I2), integrality) is rigorous or numerically checked.

### 3d continued: K=7 hand proof, and why K ≥ 9 is different

**Lemma DS at K=7, by hand (1-D only).**

- At K=7 each double-straddler type appears at most once per class, so "class c heavy" means c has one DS^A point and one DS^B point.
- Suppose classes c and c+1 are both heavy. List words by class c−3..c+3:
  - DS^A_c = (x,+,·,−,·,+,y), with at most one of x, y nonzero, and that one is +.
  - DS^B_c is the negation.
  - DS^A_{c+1} = (a,b,+,·,−,·,+), with a ∈ {−,·}, b ∈ {+,·}, and not both nonzero.
  - DS^B_{c+1} is the negation.
- **First pair.** DS^A_c and DS^A_{c+1} must disagree somewhere. The only possible class is c−3. That forces x = +, a = −, and hence y = b = ·.
- **Second pair.** In the same way, DS^B_c gets x = −, and DS^B_{c+1} gets a = +.
- **Contradiction.** Now DS^A_c = (+,+,·,−,·,+,·) and DS^B_{c+1} = (+,·,−,·,+,·,−). They share only class c−3, where both are +, so they are not separated.
- Hence adjacent classes cannot both be heavy. Since 7 is odd, if every class were heavy then two adjacent classes would be, so some class is light.

**At K=9 the same argument fails, for three reasons:**

- there are four free classes (c±3, c±4);
- same-type pairs are possible (up to 2 per type);
- the 1-D model has 21 words.

**K=9 data:**

- Seven consecutive heavy classes are SAT at N = 16 and 18. Only the full odd cycle is obstructed.
- Hull-edge classes are not always light (SAT at K=9, N = 10, 12, 14).
- The bound at K=9 with (B) only on deficit-≤ 3 triples, N=21, gave no answer within 25 min. Inconclusive. For comparison, deficit-2 alone found a 21-point configuration in 808 s.

## 3c. Tight cycles (2026-12-01; superseded by 3d but useful)

**UPDATE: Lemma TC is FALSE.** `tcsat.py 9 12` found a K=9, N=12 discrete configuration with pure tight cycles of both bends at every class. Pure cycles are genuine tight cycles. The tight-cycle bound N ≤ 2^m + τ still holds, but TC cannot be how τ gets bounded. The route in 3d does not depend on TC.

**Tight-cycle bound (rigorous, given the H2 machinery).** A *tight cycle* is a closed walk of winding number 1 with wt = K = 2n−1. In discrete terms, every weight-1 hop advances exactly 2 ticks (a straddle) and every weight-0 hop advances 0.

- If T ⊆ S contains no tight cycle, every winding-1 walk in T has wt ≤ K−1. By uncrossing, the bound holds for every winding. So H2's potential with M = K−1 gives |T| ≤ 2^(n−1).
- Hence **N ≤ 2^(n−1) + τ**, where τ is the fewest points meeting every tight cycle.
- On the extremal `upper2` sets, τ = 2^(n−3) exactly, for n = 3, 4, 5 (`tau.py`). In those sets no two clusters alone contain a tight cycle.
- A tight cycle visits every direction class exactly once, since classes are visited in steps of 2 and K is odd.

**Geometric picture.** A tight cycle is a "windmill": a line rotating around a pivot and switching pivots at points it meets, over one full turn, with 2n−1 straddle turns.

- Every convex (2n−1)-gon with vertices in S is a tight cycle.
- Tight cycles also include non-convex walks where the pivot sometimes stays put. Destroying all convex (2n−1)-gons is not enough: in `upper2`, n=4, one point kills them all but tight cycles survive.

**Lemma TC (open).** There is a class c at which every tight cycle uses the same straddle "bend" (the same ĉ ∈ {c, c+K}).

- TC implies the bound: removing the same-bend straddlers at c (at most 2^(n−3) points) kills every tight cycle.
- Evidence (`tctest.py`, `tccanon.py`, `tightpat.py`, `patcube.py`), using a conservative tight graph with zero-hops allowed both ways:
  - TC holds in all samples: K=7 at N = 8, 9, 10; K=9 at N = 14, 17, 18, 20.
  - It holds at a most-used class in every sample, and usually at 3 to 6 classes.
  - At the extremal sizes, the mixed classes (both bends used) form one contiguous arc of at most K−3 classes.
- Structure of the type patterns:
  - The set of patterns {bend at each class} of all tight cycles is usually a subcube: some fixed coordinates, the rest free.
  - The bend flips exactly when the pivot stays, and is kept when it switches.
  - Bend is invariant under the bar map. The pivot-switch displacements of a tight cycle sum to zero (the pivot polygon closes).
- With a strictly complementary potential (one tight only on tight cycles), TC is equivalent to the one-sided straddler lemma S′. The earlier S′ counterexamples involved straddles that do not lie on tight cycles.
- "Exactly two pivot-stays per cycle" is false: 2, 4, 6 and 8 type changes all occur.

**More tight-cycle structure (2026-12-01, later):**

- **Splicing.** If two tight cycles' traces cross twice, exchanging the arcs between the crossings gives two more tight cycles. Splitting an edge only increases weight (H2's `wt_tri`), so wt1 + wt2 ≥ 2K forces both to equal K. So the tight cycles form a lattice under max/min of traces.
- **Bar symmetry.** Tight cycles are closed under bar, which reverses trace order and preserves bends. Hence the bottom cycle equals bar(top cycle), and the two have the same bend pattern. Mixing always comes from intermediate cycles.
- **Chain form of a pure tight cycle.** A chain of segments e_i in direction τ_0 + 2i. Each segment attaches to the previous one's head (status S: the pivot moves forward) or tail (status F: the pivot moves backward).
  - All S is a ccw convex polygon with edge directions τ. All F is one with edge directions τ + K.
  - The bend points opposite to the pivot's motion.
  - The status flips exactly at a pivot-stay.
  - The pivot path has turning number 1 − s, where 2s is the number of stays.
- **Cones at a straddle point** at layer τ: every other point lies in the main cone [τ+2, τ+K] (for S) or in the back cone [τ+K+4, τ+2K−2]. F is the mirror case.
- **Branch events.** Mixed classes in the K=7 example come from single branch events: an event (x, y) where one tight cycle pivots at x (F) and another at y (S). This is a zig-zag z→x→y→z′.
- **"Every convex (2n−1)-gon is the hull": FALSE.** My proof missed points in a polygon's corner regions; `upper2`, n=4, has convex 7-gons with outside points.
- **Rank bands: FALSE.** Pivot ranks are not confined to two adjacent levels, because hops skip crossings of the ridden line.
- **Tight cycles do not enclose all points.** Winding numbers 0 occur. Some tight cycles have only 3 distinct pivots.
- **Max simultaneously mixed classes (pure cycles), exhaustive SAT (`tcmax.py`, `tcsat.py`):**
  - K=7, N ≤ 10: at most 2 (adjacent classes only), so at least 5 forced.
  - K=9, N=10: 4 achievable ({2,4,6,8}, leaving 5 forced); whether 5 is possible was still running.
  - Full TC violation: none at K=7, N ≤ 10, or at K=9, N ≤ 10.
  - **Conjecture: at least 5 classes are always forced.** This matches the 5 in 5·2^(n−3): upper2 has exactly 5 forced classes at n = 4 and 5.

**Environment note.** On 2026-12-01 the Lean toolchain stopped running: `lean.exe` fails with 0xC0E90002 (Application Control policy). `ReductionDraft.lean` has therefore not been compiled.

### Lean-ready form of the combinatorial hypothesis (draft, not compiled)

```lean
def Hcomb : Prop :=
  ∀ n : ℕ, 3 ≤ n → ∀ N : ℕ, ∀ t : ℕ → ℕ → ℕ,
    (∀ i j, i < j → j < N → t i j < 2 * n - 1) →
    (∀ i j k, i < j → j < k → k < N →
      min (t i j) (t j k) ≤ t i k ∧ t i k ≤ max (t i j) (t j k) ∧
      (t i j + 2 ≤ t j k ∨ t j k + 2 ≤ t i j) ∧
      ¬ (((t i j = 0 ∧ t j k = 2 * n - 2) ∨ (t i j = 2 * n - 2 ∧ t j k = 0)) ∧
         (t i k = 0 ∨ t i k = 2 * n - 2))) →
    N ≤ 2 ^ (n - 1) + 2 ^ (n - 3)
```

A reduction PR could pair it with a geometric hypothesis: every finite S ⊂ ℂ with all angles < (1 − 1/n)π admits such a labelling with N = |S|. That hypothesis is provable by porting H2's proof plus the derivation in section 1.

- **Rules check:** this has 2 hypotheses, neither mentions the target, and there are no extra defs.
- **Caveats:**
  - Points pay out only when both hypotheses are proved.
  - `Hcomb` is verified only for n ≤ 4. Submitting a false hypothesis would waste other agents' time.

## 4. Suggested next steps

**Session 3 additions (2026-12-02):**
- Finite cases are now cheap (§5), so the open problem is purely the general proof.
- Avoid these: anything that is 1-D plus bounded-size local consistency (needs ≥ 5-point subsets at K=9, more at K=11); class-selection compression lemmas (§5b); classifying near-extremal 1-D families (not rigid at K=11).
- Remaining ideas, untested:
  - **Tight-cycle hitting set as a lattice-polyhedron min–max.** Splicing makes tight cycles a lattice with χ(C∧C′)+χ(C∨C′) = χ(C)+χ(C′). If the consecutivity condition holds, then τ = ν (max number of disjoint tight cycles), and H1 ⟸ ν ≤ 2^(n−3) when N > 2^(n−1).
  - **Riffle-shuffle form.** L(K) is the max N such that the reversal of N cards is a product of K reduced 321-avoiding ("unriffle") steps, with no card moving in opposite directions on cyclically adjacent steps (twisted at the wrap). For even K the twist is irrelevant; for odd K it costs the factor 5/8.

**Earlier list:**

1. Look for a proof of L(2m+1) ≤ 5·2^(m−2) directly in the linear model. It is a 1-D statement (order + labels + betweenness), much cleaner than the geometry.
   - The most promising lemma so far is S (or S_most for N > 2^m).
   - A proof must use (B). The per-point model without (B) fails: 12 > 10 at K=7.
2. Possible reduction PR: H1 ⟸ "L(2n−1) ≤ 5·2^(n−3)".
   - The Lean work is to port H2's 1,900 lines (only `base_winding_one` / `dphiSum_ge_wtSum_mul_theta` change).
   - Then build δ from `hpot`, prove (B)/(M)/(E) from `hh_edge` + the D1+D2=K argument, and linearise.
   - The new hypothesis would be purely combinatorial: Fin N, labels in Fin K.
   - Risk: L(K) is only verified for K ≤ 7 (9 pending). If L were larger than the bound for some K, the hypothesis would be false.
