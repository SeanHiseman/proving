# Round 15 · 2026-12-07

## A cardinality transfer for every choice of slot parities

**Theorem.** Let a skeleton on at least two centers in `D(K)` have `q` odd gaps between its occupied line classes. For any odd `Q≥5` with `q≤Q≤K`, every substitution over this skeleton has at most

\[
2^{(K-Q)/2}L(Q)
\]

points. More precisely, fix any `(K−Q)/2` of its full slots. Every assignment to these slots contributes at most `L(Q)` to the exact substitution capacity. The theorem has no center bound. Its proof below uses no finite search.

**Corollaries.** The sharp Sendov bound holds for every substitution quotient with at most **thirteen odd arcs**, at all circumferences. For `K≥13` use `Q=13` and the independently checked `L(13)=80`. For smaller `K` use the established finite values. The numerical input at 13 is a computer-assisted result outside Lean. If a skeleton has even one unused class and `K≥7`, take `Q=K−2`. This gives `W(S)≤2L(K−2)` even when its fillings use every class. Thus, at the least circumference violating the sharp bound, **every substitution quotient of a violating configuration uses every class**. A prime, fully occupied configuration is still possible. For it `q=K` and this transfer is an identity.

### Proof

Use the slot count of ROUND12 §6. Let global arc `i` have length `aᵢ`. Fix `sᵢ≤⌊aᵢ/2⌋` of its full slots and set `aᵢ′=aᵢ−2sᵢ`. Their sum is `Q`. Put the seam in an odd arc, whose new length stays positive. The map on occupied classes that replaces the cyclic lengths `aᵢ` by `aᵢ′` is order preserving, allows ties, and lifts monotonically to directed ticks with `F(d+K)=F(d)+Q`. **Retain the physical ray sign in this map.**

Fix one assignment to the chosen slots. For a local gap `G` at center `p`, let `h` be the sum of its new lengths and `r` the old reversal parity corrected by the parity of the chosen ones in `G`. In the exact slot count there are `t=⌊h/2⌋` remaining binary transitions, with parity `r`. This follows since each fixed slot reduces the physical length by two. When `t=0`, the factor is one for `r=0` and zero otherwise. When `t≥1`, the factor is `2^(t−1)`. Discard centers with a zero factor. The contribution of a retained center is therefore `2^(Σ R(h))`, where `R(h)=max(0,⌊h/2⌋−1)`, including `R(0)=0`.

At each remaining center reorient its incident signs *for bookkeeping only* by the cumulative parity of the fixed ones from the seam. A local gap of new length zero or one has corrected reversal parity zero. Thus all marks of a center in one image class agree in bookkeeping sign. Marks in two consecutive image classes also agree in a common lift when both are present. Across the seam use the same extension at every center: a half-period changes bookkeeping sign by `1 + (total fixed ones)` modulo two. These statements also follow when several original marks coincide by chaining the intervening zero-length gaps. Antipodal ends of any one edge still have opposite bookkeeping bits when read at the **same** class representative.

It follows that for any two adjacent image classes, the graph of retained edges labeled by either class is bipartite. Color an incident vertex by its bookkeeping bit in this two-class window, using the common seam convention just described. This is well defined, and every edge has opposite endpoint colors.

Now project the actual directed edges by `F`. In any original triangle choose its valid orientation; the three cyclic increments are in `[2,K]` and sum to `2K`. Monotonicity and antipodality make the three projected increments integers in `[0,Q]` with sum `2Q`, including ties (use consecutive lifts). If one increment is zero, the other two are `Q,Q`. If one is one, the other two are `Q−1,Q` in some order. In both cases all three underlying line classes lie in one adjacent pair. That pair's bipartite graph cannot contain the triangle. All increments therefore lie in `[2,Q]` and the retained centers form a genuine `D(Q)` skeleton. No reoriented triangle label was used.

At a retained center its positive new gaps are precisely the gaps of its distinct image classes before deleting rays to discarded neighbors. A single image class has one positive cyclic gap `Q`. Losing further incident classes merges gaps. Since `R(a+b)≥R(a)+R(b)`, the resulting star has capacity at least the center's contribution. With two or more retained centers, ROUND5's attainable full blow-up in `D(Q)` consequently has size at least the slice sum. With one retained center the exponent is at most `⌊Q/2⌋`, and a binary cube on `⌊Q/2⌋` separated levels in `D(Q)` supplies that many binary choices. The empty slice is immediate. Summing over the `2^((K−Q)/2)` assignments proves the theorem.

The six-center example of ROUND13 still refutes projecting *reoriented* rays with prescribed signed templates. Here signs certify bipartiteness, while the projected labels keep their original physical orientation. Total capacity ignores gap signs once the slice factor is nonzero. This last assertion is specific to total capacity.

The same example shows that even the valid physical projection can lose individual grades. Choosing the two full slots in the length-three arcs retains centers `0,1,2,4,5` and gives the slice polynomial `6x+6x³`. The projected forward labels, in lexicographic order on these five centers, are `17,0,1,3,7,5,6,5,5,7` at `Q=9`. Their full blow-up has polynomial `8x+4x³`. Both capacities are twelve. Thus coefficientwise domination by this projected skeleton already fails for even total fixed parity.

### Reproduction

`python slot_transfer.py` tested 606 choices of fixed slots on archived and induced skeletons and the ROUND13 six-center example. It checked all 1,714 assignments, including 857 with changed seam convention and 194 with odd choices in more than one arc. For every assignment it checked all projected triangles (10,458 in total) and every surviving center's credit. For each choice of slots, it summed the slice contributions and recovered the original capacity. These checks exercise the hand proof.

## Every grade through eleven odd arcs

**Theorem (computer-assisted).** For any substitution over a skeleton with at most eleven odd arcs, the number of points of intrinsic odd grade `c` is at most `2 C(m,c)+C(m−1,c−1)`, where `K=2m+1`. This proves the pointwise odd-arc lemma `POL₄` and `POL₅` of ROUND12.

Fix all full slots and write `q=2e+1`. A surviving center has virtual levels in each gap of projected length `h` at offsets `2,4,…≤h−2`. In a positive gap there are `R(h)` freely chosen internal signs. These, together with the two fixed endpoint signs, supply `⌊h/2⌋` comparisons for `h≥2`. The map from choices of signs to subsets of reversing comparisons is bijective onto the subsets of the prescribed parity. For `h=0,1` the factor is one at a surviving center. Thus its virtual points of grade `k` count exactly the residual degree-`k` coefficient. The seam is antiperiodic for odd `k` and periodic for even `k`. Complete each virtual point's list to a side word by fixing the sign at both endpoints of every marked unit interval and carrying the preceding sign through empty positions. The number of changes in one period stays `k`. Neighboring changes cannot occur, since each run includes the endpoints of a marked interval; constant words are allowed. Its template has the sign on each constant interval and is blank at each change. Every pair of virtual points has opposite marks in at least one region.

**A uniform necessary order condition.** Each pair must admit a common choice of a conflict region in which its comparison reverses during a sweep through `q` total orders. In detail, use the physical construction of ROUND14 §3, which works for any `q≥5` and arbitrary arc lengths. Between distinct centers use the original edge. Within a center choose one occupied physical representative for each virtual level, undo its bookkeeping sign at that representative, and use the highest differing level for the joining edge. Internal levels are at region distance at least two from every exterior mark and from one another. Physical line distance is at least that region distance, because counting odd arcs advances at most one region per physical tick in either direction. Triangles involving a repeated center have two identical outgoing directions to the third cluster and two complementary angles of size at most `K−2`. Inside a single cube the two largest-level edges go to its common other half and the remaining edge uses a lower level. Thus the virtual points have a physical realization with each edge in a region where its endpoint words have opposite fixed signs.

Read its physical half-circle orders just before the first occupied class of each region. After `q` regions the order is reversed. Each pair reverses exactly once at its edge's region. This leaves the initial order and all physical signs free. Failure of this unsigned order condition certifies impossibility for all physical circumferences at once, including every placement and parity of full slots. This is a necessary test; its sufficiency for the graded bound in general is open.

For `q=9,11` the finite proof enumerates all grade-`k` templates by their first `q` sign bits. Extend by the seam rule and keep exactly `k` changes, with no adjacent changes. Form the graph in which two words have a region of opposite fixed bits. Enumerate its cliques at size `b_k(e)+1`, where `b_k(e)=2 C(e,k)+C(e−1,k−1)`. Each threshold clique contains an excluded core up to rotation, reversal of the cyclic order, or simultaneous complementation. These symmetries preserve the unsigned order condition: moving the seam changes the initial order, and reversing the sweep reverses the order of all batches. A common swap of the signs in any region preserves its conflict pairs.

| Regions | Limits in grades `0,…,e` | Numbers of threshold cliques in those grades |
|---|---|---|
| 9 | 2, 9, 15, 11, 3 | 0, 0, 0, 2, 0 |
| 11 | 2, 11, 24, 26, 14, 3 | 0, 0, 0, 66, 308, 0 |

`region_cores.txt` has seven rows of 5 to 10 words. For each pair of words, `verify_region_grades.py` allows both initial orders and every eligible reversal region. In every triple it discards assignments giving a cyclic comparison at any cut. It propagates supported assignments and exhaustively branches on the smallest remaining domain. All seven cores are impossible. The outer enumeration uses an independent-set coloring to bound clique size, and explicitly checks core containment in every threshold clique. The verifier and its imports use the Python standard library. `region_orders.py` uses a separate SAT encoding to find the cores.

This establishes `POL_e` for `e=4,5`. For smaller `e` use ROUND12 §6a (including the one-odd-arc case separately). Sum over the full slots by Vandermonde to obtain the graded bounds for the full blow-up. ROUND13 §2 proves coefficientwise domination of arbitrary module fillings by this blow-up. These finite checks have not been ported to Lean.

```text
python verify_region_grades.py 9 11
python region_orders.py 9 3 12
python region_orders.py 11 3 27
python region_orders.py 11 4 15
```

## A hand proof of residual grade two for every number of regions

**Theorem.** For `q=2e+1≥5` the grade-two part of `POL_e` holds even for pairwise-separated templates. Its upper bound is `e²−1 = 2 C(e,2)+C(e−1,1)`.

A periodic grade-two side word has a single positive run and a single negative run. Each run has length at least two. Its template has exactly two blank regions, one at each change. Fill those two bits arbitrarily. The four completed vectors all have one nonempty proper cyclic positive interval. Encode each by the pair `(x,y)` of its first positive index and its first subsequent negative index. Each blank slides one of these endpoints by one step independently. Consequently the four pairs form a `2×2` square on the toroidal `q×q` grid and avoid the diagonal. Pairwise separation makes the squares of distinct words disjoint, since a completed vector would have to agree with both words on every fixed bit.

Call row `x` full when all `q−1=2e` cells outside its diagonal cell are covered. Its horizontal dominoes must then be the unique tiling of the path from `x+1` to `x−1`. Their start columns have offsets `1,3,…,2e−1` from `x`. In a full row `x+1` the corresponding starts have offsets `2,4,…,2e` from `x`. Thus two consecutive full rows could not share a square. But the square covering `(x,x−1)` in a full row must also touch row `x+1`: touching row `x−1` would cover its forbidden diagonal cell. This contradiction makes the full rows an independent set on the odd `q`-cycle, of size at most `e`.

At least `e+1` rows are deficient. Each misses at least two off-diagonal cells since dominoes cover an even number. For `N` words this gives `4N≤q(q−1)−2(e+1)=4e²−2` and hence `N≤e²−1`. The virtual-word construction above carries this bound to each fixed-slot assignment. This concerns the residual grade after fixing full slots. The physical intrinsic grades are odd.

**Remaining problem.** At the least possible violating circumference every substitution quotient has full support. An inductive step must address this case, where there is no full slot to fix. In higher grades the same encoding gives boxes of possible reversal positions. Already at grade three the packing without order constraints exceeds the bound at nine regions. The next test is whether orderability forbids simultaneous full or nearly full slices in this higher-dimensional packing, as row adjacency does above. This would require an estimate uniform in `q`. The separate unrestricted `K=15` grade-five search has no verdict. The resumed instance was stopped without a new core in accordance with the earlier handoff.
