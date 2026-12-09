# Round 13 · 2026-12-06

**The untwisted slot counts of a substitution quotient project to a smaller valid direction model.** This explains both K=11 nine-odd-arc computations from ROUND12, gives a graded theorem for one supporting arc at arbitrary K, and gives a quantitative bound for all nine-odd-arc quotients below. Here arcs are the gaps between successive occupied line classes. A six-center example pinpoints a failure when two different arcs have odd full-slot parity. The dense, unrestricted bound and a Lean proof of H1 remain open.

## 1. Iterated unused-class halving

Let K ≥ q ≥ 5 be odd. If a configuration X in D(K) has at most q odd arcs, then

$$|X| \le 2^{(K-q)/2} L(q).$$

**Proof.** Deleting points cannot increase the number of odd arcs. Removing an occupied class merges two consecutive gaps, and the parity of their sum is at most the number of odd summands. With one occupied class use its single cyclic gap of length K. Zero or one point satisfies the size bound directly.

Induct on (K−q)/2. For K>q there is an unused class since using all K would give K unit gaps. Rotate the unused class to 0. As in ROUND10 Lemma U, split vertices by the sign of their rays in the bucket of classes 1,2, assigning a vertex with no such ray to either part. Two opposite signs in that bucket violate sparsity at their vertex. An edge of either class puts its endpoints in different parts. Each part therefore misses classes 0,1,2.

Delete ticks 1 and 2, and their antipodes. The upper half-turn constraint is preserved by cyclic order and antipodality. Any directed turn that shortens passes both deleted ticks. Its endpoints are retained labels and it has length at least four before contraction because the neighboring class 0 is absent. Thus it still has length at least two. The surviving arcs have the same parities as just before contraction: one gap loses two, including in the single-class case. Apply the induction bound to both parts and add. ∎

Taking q=13 and L(13)=80 gives the sharp target upper bound when X has at most 13 odd arcs and K≥13. Smaller odd K≥5 are covered by the established finite values. This is an ungraded statement about the occupied classes of X. A bound on the number of odd arcs of a quotient alone does not justify applying this induction to its filled configuration. A seeded check of 2,923 splits of archived configurations and their subsets checked every resulting triangle and recounted odd arcs.

**A shorter, stronger bound already covers this application.** For K>q the unused class leaves a path of K−1 classes. Tile it by (K−1)/2 adjacent pairs. Record the consistent sign of each vertex in each pair, filling an empty pair arbitrarily. Opposite ends of an edge are separated in its pair. Hence |X|≤2^((K−1)/2) whenever any class is missing. Every actual counterexample must use *all* K classes. Iterated halving above records how the odd-arc statistic behaves under taking parts; it contributes no improvement to this cardinality bound. The quotient problem in §2 survives because a full filling can occupy classes missing from the original skeleton.

## 2. Projecting the even-per-arc slice of a skeleton

Use the slots of ROUND12. Let q = 2e+1 ≥ 5 be the number of odd global arcs. Suppose the subset S′ of selected full slots contains an **even** number in *each* global arc. This includes the empty subset. For every odd k, the sum of the coefficients N_p(S′,k) is bounded by the maximum number of grade-k points in a D(q) configuration.

**Proof.** Choose the seam inside an odd arc. Map the occupied classes, in order, to q regions: advance the region index by one on crossing an odd arc and by zero on crossing an even arc. Extend to directed labels by mapping antipodes to antipodes. Equivalently this is a nondecreasing map on the lifted line of ticks with a shift of K becoming a shift of q.

For a center p write o for the number of odd global arcs in a local gap and r for the sign reversal across that gap, with the antiperiodic convention at the seam. S′ changes none of these parities. Its polynomial for the remaining changes is the product of the even or odd parts (as r prescribes) of (1+x) raised to floor(o/2). Keep all centers whose product is nonzero. At a kept center every gap with o=0 or o=1 has r=0, since its factor has zero possible transitions. Consequently all old rays in one region agree, and consecutive occupied regions have compatible signs if they are adjacent. Their projected signed ray set is sparse. Zero-length projected gaps have factor 1; the other factors are exactly the grade polynomial for this full projected ray set, including the single-region case.

Restrict the edge labels to kept centers and project them. Every old oriented triangle with turns in [2,K] projects to turns in [0,q] in the same orientation, using the nondecreasing lift. A turn of zero or one would give outgoing rays at the shared vertex separated by q or q−1. The sparse projected ray set excludes both. The retained centers therefore form a genuine D(q) skeleton.

Some projected rays may lose their last neighbor when centers are discarded. This can only increase the full grade polynomial coefficientwise. To see it, merge consecutive gaps of lengths a,b and endpoint parities u,v. Subsets of floor(a/2) and floor(b/2) positions obeying the two prescribed parities inject, without changing size, into subsets of floor((a+b)/2) positions of parity u+v modulo two. Use consecutive disjoint blocks and leave any spare position empty. A length-one gap with matching signs contributes 1. Apply this at each lost ray. With at least two centers left, the full binary blow-up of the retained D(q) skeleton realizes the dominating polynomial by ROUND11, finishing the proof. With a single center, its coefficient is at most C(e,k), since the sum of its floor(o/2) is at most e. The binary cube on the e separated levels 0,2,...,2e−2 has 2C(e,k) vertices of odd grade k: choose k reversing gaps and an initial sign. The case of zero centers is immediate. ∎

**Corollary for nine odd arcs.** For arbitrary K the untwisted grade-three sum is at most 11 by the K=9 grade certificate. In particular this proves the difficult empty-slice cases at K=11 for both the 2-arc and 3-arc patterns. No enumeration at K=11 is needed for this deduction. The previously running 2-arc computation independently printed PROVED after 1,655 rounds and 3,743 seconds; that run did not save its cores.

**Keeping some full slots free.** Choose any t full slots to leave variable, and fix a subset D of the other full slots, even in each global arc. If arc i contains tᵢ variable positions, give it projected length 2tᵢ+(λᵢ mod 2). The new circumference is Q=q+2t. In each center gap G the remaining transition count is exactly the floor of half the projected length: it is the number of variable slots in G plus floor(o_G/2). Summing over all their choices is binomial convolution with the original half-slot choices. The prescribed parity is unchanged because D is even on each arc. The same projection proof bounds the residual grade c−|D| by the grade maximum in D(Q), and the total on this face by L(Q). In particular at q=9, allowing two specified slots to vary gives a total of at most 80 whenever the fixed exterior choices are even in every arc.

**Quantitative bound for every nine-odd-arc quotient.** Let f=m−4 be the number of full slots and d the number of arcs on which they occur. For d≥2,

$$W \le 2^f\bigl(20.5-2^{1-d}\bigr).$$

For d=0 or 1 the sharp bound is 20 times 2^f. To prove the displayed estimate, group full-slot subsets by their d arc parities u. Each pattern occurs 2^(f−d) times and has the same total remaining count T(u) each time. When |u| is even, only half-slot grades 1 and 3 contribute, with respective pairwise caps 9 and 12. When |u| is odd, the contributing grades 0,2,4 have caps 2,15,3. Thus the sum of all caps is 20.5 times 2^d. Projection gives T(0)≤20, saving at least one. If this were the only unit saved, all other caps would be attained. For any distinct arc indices i,j, the totals at 0,i,j,ij would then be 20+20+20+21=81. Keep one slot in arc i and one in arc j free, fixing all others to zero. The four totals sum to at most L(13)=80 by the preceding theorem. Integrality therefore saves at least two units in the parity sum, proving the inequality. At d=2 this gives the sharp total; for d≥3 the estimate still permits an excess above 20 times 2^f.

**A graded family at every K.** If a nine-odd-arc skeleton has full slots in at most one global arc, its full blow-up satisfies every conjectured grade bound. For half-slot counts k=0,1,2,4, the rational covers in `cover_cert_e4.json` give twice their total weights 2, 9, 108/7, 18/5. Their floors give the required pointwise bounds for any S′. At k=3 the cover gives 12 against 11, but only even |S′| can contribute to an odd total grade. The single supporting arc then has even parity and the projection applies. Summing by Vandermonde as in ROUND12 proves the assertion. The scalar bound for this particular family also follows by shortening its long gap and using finite values.

**The same graded bounds hold for arbitrary module fillings.** More generally, the ROUND11 full-cube polynomial is the exact coefficientwise capacity of a fixed skeleton for intrinsic grades. Indeed, in a module at p every internal edge class has line-class distance at least two from each external class: the two endpoints see identical rays to an outside neighbor and opposite rays along their internal edge. In a local gap of length g the available positions thus run from 2 through g−2. Cover them successively by adjacent pairs, with a final singleton if needed. This gives max(0,floor(g/2)−1) buckets. At a point the occupied rays in one bucket all have the same sign in a consistent lift. Record that sign and fill each empty bucket using the preceding sign, starting from the external ray at the gap's left endpoint. This preserves the actual number of reversals, including the antiperiodic seam. Every pair of distinct module points gets different records because the bucket containing their joining edge has opposite signs at the two points. Counting these binary records by intrinsic grade gives precisely the full-cube polynomial as an upper bound. Its simultaneous attainability is ROUND11. This also extends ROUND12's grade bounds through seven odd arcs to arbitrary module fillings.

**A limitation with two odd parities.** Take K=13 and six centers, with forward labels in lexicographic order of unordered pairs

```text
25 0 6 1 5  11 10 9 10  9 9 9  1 4  11
```

The global arcs, starting at class 0, have lengths (1,3,1,1,3,1,1,1,1). Select the full slot in each length-three arc. Reorient each region by the cumulative selected-slot parity before it, so that its local parity tests have no remaining twist from S′. The grade-three contributions are (1,1,2,0,1,1). The signed sets of centers 0,1,5 allow respectively labels {17}, {12}, {5,6,7} for edges 01,05,15 on the 18-tick directed circle. None of these three choices for 15 yields a valid triangle. Even changing the projected edge labels within the retained signed sets cannot repair this triple. Its count is below the POL bound. The example refutes this projection rule only.

## 3. Dense template families and shared edge directions

A necessary relaxation for a family of maximal sparse templates keeps a *single domain per edge* throughout. Start with D_ij = W_i intersect (W_j + K). For every half-turn cut H, add the forced precedence i<j if D_ij lies in H. Close under transitivity. A cycle refutes the family; a forced comparison restricts the edge domain to the appropriate half-turn. Repeat until a domain empties or nothing changes. Real configurations survive every step because their true direction survives and each actual cut order is transitive. Rejection on a subset rejects any larger family containing it.

| Saved obstructions | Rejected by cut propagation | Rejected by propagating allowed triangle labels |
|---|---:|---:|
| K=9, threshold 21 | 4/4 | 4/4 |
| K=11, threshold 41 | 41/41 | 41/41 |
| K=13, grade 3 and grade 5 | 16/16 | 16/16 |
| K=15, grade 3 | 7/7 | 7/7 |
| K=15, grade 5, fixed 262-row seed | 246/262 | 260/262 |

Together with the existing outer clique certificates this gives exact cardinalities 20, 40, 80 at K=9,11,13 even for the cut-propagation relaxation on selected integral templates. No edge labels have to be guessed in those inner obstructions. The older test that treated each small subset independently did not propagate facts about a shared edge.

At K=15 the propagation test is incomplete. Rows 156 and 183 of `all_15_5.txt` are six-template examples. Independent exhaustive direction backtracking rejects both. Nevertheless both support a probability distribution on the valid labels of *each triangle*, with all shared edge marginals agreeing. This remains feasible if one simultaneously demands a distribution on *whole linear orders at every cut*, agreeing with the same edge probabilities. Explicit feasible points from the LP are checked by exact integer substitution in every constraint (common denominators 120 and 24 in the last test). The order distributions are allowed to differ between cuts. These six-vertex examples separate relaxations of realizability. Neither gives a cardinality counterexample.

## Checks and next step

```text
python odd_arc_halving.py
python odd_projection.py
python verify_cover.py 4
python cut_closure.py cores_9_21.txt cores_11_41.txt graded_13_3.txt graded_13_5.txt cert_15_3.txt all_15_5.txt
python cut_marginals.py all_15_5.txt orders 156 183
```

`odd_projection.py` checks 638 archived or induced instances with q≥5. In 338, projection discards centers; 356 have merged global classes, and 74 retained center comparisons are strict. It checks the explicit twisted example separately. The cover verifier reports FAILS at k=3 as expected. The proof uses that cover only at the other four k.

The same script checks 414 projections keeping one variable slot and 262 keeping two. A separate test of the simplest pairwise substitute for a twisted face fails: at circumference 11, signed partial stars supported on nine consecutive classes admit a disjoint sign-cube packing of total weight 41, with weight defined by the usual gap formula. The same witness works for either seam convention because classes 9 and 10 are absent. Run `python joint_slot.py 11 2 1 41` to construct and check it. Thus the one-variable-slot target 40 cannot be obtained from pairwise constraints on this support.

Any actual counterexample is fully occupied by the adjacent-pair bound. For quotient methods, the first open phenomenon in the projection is interaction between *different* arcs with odd full-slot parity. The two-slot estimate leaves faces whose fixed exterior choices have odd parity in some arc. For dense families, cut propagation is a uniform necessary condition tight through K=13; a general estimate for its maximum remains open. The K=15 grade-five job from ROUND12 is separate and was left running.
