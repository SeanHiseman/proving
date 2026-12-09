# Round 16 · 2026-12-07

**Unrestricted theorem.** For every `m≥2`, the planar direction model satisfies

\[
L(2m+1)\ \le\!\sum_{k\text{ odd},\ 1\le k\le m}
\left\lfloor\frac{2(2m+1)}{2m+1-k}\binom{m}{k}\right\rfloor
\ <\ \frac43\,2^m.
\]

The proof also applies to the larger pairwise-separated template model. Via the merged geometric implication, a planar set of at least `ceil((4/3)·2^(n−1))` points has an angle at least `(1−1/n)π`. H1 requires this already at `5·2^(n−3)+1`. The analytic bound improves on the `6·2^(n−3)` comparison in the upstream reduction and leaves a gap of `2^(n−1)/12` in the two coefficients. This comparison makes no priority claim.

## Alternating positions

Write `q=2e+1`. Each point gives a sparse side word of period `q` with a seam twist (antiperiodic for the actual configuration). To obtain one from physical rays, require a ray of a given sign on class `i` to fix both side bits `sᵢ,sᵢ₊₁` to that sign. Sparsity makes the requirements consistent. Carry each prescribed sign through the following unassigned bits. Every sign run has length at least two. The template fixes the sign at region `i` if `sᵢ=sᵢ₊₁`, and leaves it blank at a change. Two points have opposite fixed bits in the class of their joining edge. The same construction in a fixed-slot slice is proved in ROUND15; it can also have a periodic seam.

Let `N_k` be the number of words of grade `k` in a pairwise-separated family, with seam twist `k mod 2`. A word has `k` nonadjacent blanks. Complete each blank to either bit. Each completion has exactly `k` changes: at blank `i`, the two neighboring fixed bits have opposite signs in a common lift, and the change can be placed on either edge `i−1` or `i`. These `k` pairs of candidate change positions are disjoint. A signed completion is determined by its change set and its initial bit. Distinct words in the family never share a completion.

Take the `q` rotations `P` of the alternating set `{0,2,…,2e−2}` of change positions. Each `P` meets each adjacent pair in exactly one position, except for a unique adjacent pair missed entirely. Every adjacent pair is missed in exactly one rotation. For each word, precisely `q−k` of the rotations therefore admit a completion with all its changes in `P`. Each of those rotations admits exactly one such completion of this word. The complete universe of signed grade-`k` vectors changing only in one `P` has size `2 C(e,k)`. Counting pairs of a word and an admissible rotation gives

\[
(q-k)N_k\le 2q\binom ek.
\]

There are no grades larger than `e` because the changes are nonadjacent. An actual configuration has only odd grades. Summing the integral bounds proves the first inequality of the theorem.

## A uniform constant

For `e≥3` let `X` have the binomial distribution with parameters `(e,1/2)`, conditioned to be odd. Its mean is `μ=e/2` and its variance is `e/4`. Indeed the first and second factorial moments under the parity conditioning agree with the unconditional ones by differentiating `(1+x)^e` at `x=−1` zero, one and two times. Dividing the sum of the *unrounded* odd bounds by `2^e` gives `E[q/(q−X)]`. Put `A=q−μ=(3e+2)/2`. The exact expansion

\[
\frac1{q-X}=\frac1A+\frac{X-\mu}{A^2}+
\frac{(X-\mu)^2}{A^2(q-X)}
\]

and `q−X≥e+1` give

\[
\mathbb E\frac q{q-X}\le \frac qA+\frac{qe}{4A^2(e+1)}
=\frac43-\frac{7e+4}{3(3e+2)^2(e+1)}<\frac43.
\]

At `e=2` only grade one occurs, with at most five words. This completes the hand proof for all `e`. The coefficient in this unrounded counting bound itself tends to `4/3`: convexity gives the matching lower estimate `q/A` for the expectation. This limit concerns the estimate. The value of the actual extremum remains open.

## The remaining grade deficit

Let `H_k` count pairs `(P,v)` with `v` one of the `2 C(e,k)` available signed completions on `P` not used by a selected grade-`k` word. Then

\[
H_k=2q\binom ek-(q-k)N_k.
\]

For `k≥2`, putting `b_k=2 C(e,k)+C(e−1,k−1)` gives the exact identity

\[
\frac{2q}{q-k}\binom ek-b_k
=\frac{e-1}{q-k}\binom{e-2}{k-2}.
\]

Thus the proposed grade bound is equivalent to `H_k≥(e−1) C(e−2,k−2)`. For `k=0,1` the elementary bound already equals the target, and at `k=2` its excess is less than one. This independently recovers the unrestricted grade-two result of ROUND15. At each fixed `k≥2` it gives a uniform excess `O(e^(k−2))` over the proposed grade bound, including fully occupied configurations.

At nine regions the inadmissible 12-word grade-three clique has `H₃=0`, while orderability requires at least six unused completions. At eleven regions, 27 grade-three words leave four unused completions against a requirement of twelve, and 15 grade-four words leave five against twelve. ROUND15 excludes these families by incompatible cut orders. For general `q`, a proof by this route must explain how those order constraints force enough empty completions, or bound the weighted sum of the deficits over all grades. On pairwise data alone the nine-region example already violates the required inequality.

`python alternating_sections.py` checks every sparse word, in both seam conventions, for `q=5,7,9,11,13` (1,672 words). It enumerates actual completions and every rotated section, and verifies their multiplicities. Exact rational arithmetic checks the scalar estimate and the grade identities at `e=2,…,100`. These are consistency checks; the all-`e` result is the argument above. No Lean proof of this estimate or of H1 has been produced.

## Which local order constraints can force the deficit?

A face of the Boolean cube fixes all sign bits outside a set of free regions. The templates meeting one face restrict to disjoint subcubes of that face. Any two meeting templates agree wherever both are defined outside the face. Their reversal must therefore occur in one of its free regions. In a valid physical configuration the restricted boxes satisfy the unsigned order condition of ROUND15, with the free regions in cyclic order.

**Three free regions.** The only unordered partition obstruction is a partition into two opposite singleton corners and three disjoint edges covering the other six corners. More precisely, a disjoint family in the three-cube admits a reversal sweep unless it is this five-box partition (including its symmetries). To check this, complete a partial partition by adding the uncovered singleton cells. There are 154 full partitions. Besides the single full box, every one has a coordinate fixed by all boxes except eight partitions of the stated five-box type. If there is a common fixed coordinate, split on it and use the sweeps of the two halves, exchanging the two contiguous blocks at that coordinate. In dimension two the same split exists for every nontrivial full partition since nonparallel full edges intersect. For all eight exceptional partitions the three-batch order constraints are inconsistent, and removing any one member makes them consistent. `verify_faces.py` exhaustively checks these finite assertions about the eight partitions.

All 376 threshold families from ROUND15 contain such a full three-face. Exhaustive scanning used one orbit at nine regions and nine orbits at eleven regions. Thus a single universal five-box obstruction suffices for those graded bounds, even though the earlier certificate found cores of up to ten words.

**Thirteen regions disprove the extension.** The three witness files give pairwise-separated families of 51 grade-three words, 41 grade-four words, and 18 grade-five words. Their respective limits are 50, 40, and 17. Every three-face admits an order sweep in each witness. The corresponding alternating-section deficits `H_k` are 10, 21, and 12, below the required 20, 30, and 20. The witnesses violate the proposed *local relaxation* only.

| Grade | Smallest face with inconsistent orders in the stored witness | One such list of free coordinates (zero based) |
|---|---:|---|
| 3 | 5 | 0, 1, 2, 5, 10 |
| 4 | 4 | 1, 4, 6, 11 |
| 5 | 4 | 0, 3, 8, 10 |

The grade-three witness passed every four-face: 11,699 four-face restrictions met at least three boxes, and restrictions to at most two boxes always admit orders. Nine of its words in the displayed five-face cannot be ordered.

**The same obstruction to the proof method applies to total cardinality.** The 81-word family in `face_free_13_total4.txt` consists of the 51 grade-three words together with 13 grade-one and 17 grade-five words. All pairs separate. All 39,075 four-face restrictions meeting at least three boxes pass the order test, and hence every lower-dimensional restriction passes too. The same nine words still obstruct the displayed five-face. Since `L(13)=80`, separate order tests on faces of dimension at most four cannot prove even the ungraded cardinality bound. This family has no physical realization. A viable next step is to propagate a single edge's reversal region between different faces, or derive a global counting inequality for these shared choices.

`verify_faces.py` independently regenerates valid side words by their change positions and verifies the witnesses' sizes and pairwise separations. It tests for the forbidden three-face by selecting two opposite corners and three possible edges and checking whether their outside bit requirements agree. The face-order test enumerates all common outside assignments, restricts to the free coordinates and uses a common-coordinate split or exhaustive order search. The finder `face_search.py` used the opposite approach of scanning the eight cells of every three-face and excluding discovered obstructions in a SAT search.

```text
python verify_faces.py
python face_obstruction.py 9 3 12
python face_obstruction.py 11 3 27
python face_obstruction.py 11 4 15
python face_search.py 13 3 51 new_13_3.txt
python face_total.py 4 new_13_total4.txt
```
