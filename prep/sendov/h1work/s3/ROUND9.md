# Sendov H1, round 9 · 2026-12-03

**Eight-center theorem (computer-assisted).** For every odd $K=2m+1\ge5$, every eight-center configuration satisfies $W\le 5\cdot2^{m-2}$. Together with the earlier results this proves the weighted inequality for at most eight centers. The argument also excludes a deletion-minimal nine-center counterexample with three saturated centers. The Deletion Lemma for an unrestricted number of centers remains open.

**A strict sink above the binary bound.** At $K=11$ there is an eight-center strict sink of weight 33 against $2^m=32$ and $B=40$. It extends to every larger odd $K$ at the same ratio. Thus even in the size range of the proposed lemma, the constant 1 in $W/2^m\le1$ fails.

## Reduction to a small enumeration

Write $A=2^{m-2}$, so the budget is $5A$. Use the exact substitution theorem, the narrow-center and four-saturated-center theorems, and the classification in Lemma 5.5 of the preprint. A hypothetical eight-center violation is a strict deletion sink since all seven-center subsets satisfy the bound. After the previously solved cases, all weights are at most $A$, at most three equal $A$, and all others are at most $A/2$. With two saturated centers the sum is at most $2A+6A/2=5A$. With three, a violation requires four of the five other weights to equal $A/2$, with the fifth positive. We use only these lower bounds on the five outside weights.

Mark the three saturated centers. Each signed star is either four consecutive ticks or an adjacent pair plus an isolated ray, with the two intervening gaps even. Every ray in the template must occur. There must be **two distinct original neighbors** along each isolated ray. If there were only one, deleting it would merge the two even gaps and at least double the marked center's weight. This gains at least $A$ and loses at most $A$, contradicting strictness. Counts of original neighbors here are taken before filling the centers.

Fix the three signed stars and their mutually consistent triangle. An outside type $t$ is the triple of signed directions from the marked centers to a point. Keep only types satisfying all triangles with two marks. For types $t,u$, let $D(t,u)$ be the set of directed labels from a point of type $t$ to one of type $u$ consistent with every one-mark triangle. This includes the case $t=u$. For a selection $G$ of types, put

$$U(G)=\bigcup_{t,u\in G} (D(t,u)\bmod K).$$

Expand each outside center to its exact capacity, keeping one representative of each marked center. All points in an expanded cluster still have its type. Every edge among points of types in $G$ has its class in $U(G)$. A cover of $U(G)$ by $b(G)$ adjacent pairs or singletons gives $b(G)$ sign bits and hence at most $2^{b(G)}$ such points. The minimum cover is obtained by pairing successive classes in each run, or uses $\lceil K/2\rceil$ buckets if the whole cycle occurs.

Enumerate the five outside types as a multiset. Check the marked-ray multiplicities against the actual five entries and two marked neighbors, and require a nonempty direction set for each pair of distinct centers, including centers of identical type. Try each choice of which four outside centers have weight $A/2$. For **every subset of occupied types**, compare its sign-bit upper bound to the sum of the designated large weights it contains. If the subset contains the fifth center, its total must strictly exceed that sum. In particular, an upper bound exactly equal to the four designated weights already gives a contradiction when the fifth is included.

## Why the test is uniform in K

The finite reduction only compresses the *marked data*. Let two consecutive marked line classes have cyclic gap $g$. Keep gaps at most five unchanged. Shorten a larger gap to four or five with the same parity. This preserves the signed stars, including the parities and minimum lengths of the gaps at the isolated rays. Let $k$ be the reduced circumference and $h=(K-k)/2$. Each successive star shares a class with an earlier one, along their joining edge. The union of three stars thus has at most ten marks in at most four runs. At most four unmarked classes remain between successive runs. Hence $k\le26$, or $k\le25$ by oddness. A shortened gap retains at least four ticks and there are other marks, so the reduced odd circumference is at least five.

A certificate on the reduced circle gives a bound on the original circle as follows.

1. In a reduced gap from $a$ to $b$ of length four or five, an expansion inserts an even number of classes at any chosen seam between $c,c+1$ with $a+1\le c\le b-2$. At least one endpoint of this seam has distance at least two from either mark. Project all inserted classes onto that endpoint, doing the same at antipodes. This weakly preserves cyclic order and commutes with reversal. A valid turn can shorten below two only at an image of distance at most one from a collapsed endpoint. In a triangle with at least two marked edge classes, every pair of successive edges includes a mark, so this cannot happen. The upper limit of a half-turn is preserved by order and antipodality. Equivalently, make the contractions one pair at a time. Thus every actual type is tested, and every original outside direction on a retained class projects into the corresponding reduced $D(t,u)$.
2. Lift a reduced cover of $U(G)$ back across the seams. Cover the $2h$ inserted classes with $h$ further pairs. If a cover pair crosses a seam, retile that pair and the intervening even run with adjacent pairs at the same total cost. A minimum run cover can use disjoint buckets. Thus the upper bound upstairs is at most $2^h\,2^{b(G)}$, while $A$ and every designated weight lower bound also scale by $2^h$. Comparisons, including strict inequalities, transfer. So far, every triangle used in the reduction has at least two marked edge classes.

## The final 16 assignments

For the remaining type multisets, find **five** reduced line classes $R$ with these properties.

- The complement of $R$ tiles by adjacent pairs. In every gap of length four or five there is an allowed expansion seam whose two endpoints do not both belong to $R$.
- There is no triangle of outside points, allowing repeated types from the actual support, with all three edge classes in $R$. Test every ordered triple of types and every choice of its three forward labels in $R$ at the cut at zero. Require each edge to belong to its directed type-pair set and check the triangle itself.

Lift $R$ using the indicated seams. Its complement still tiles by pairs. A triangle using only lifted classes of $R$ remains valid on projection because the only new adjacency between retained classes that could shorten a turn below two is across an expanded seam, and $R$ omits at least one of its endpoints. The lifted type-pair constraints project by the preceding argument. Hence no such triangle exists upstairs either.

Give outside points sign bits on the $(K-5)/2$ complement pairs. Three points with the same bits would have all their mutual edges in $R$, which is impossible. The outside total is at most $2\cdot2^{(K-5)/2}=2A$. Adding the three marked weights gives $5A$. Different actual type supports may use different five-class sets.

| Reduced k | Marked assignments | Excluded by marked-ray support | Excluded by outside profile and subset bounds | Need five-class test | Eight-center multisets reaching that test |
|---:|---:|---:|---:|---:|---:|
| 5 | 395 | 379 | 16 | 0 | 0 |
| 7 | 769 | 696 | 73 | 0 | 0 |
| 9 | 1211 | 1064 | 143 | 4 | 22 |
| 11 | 1168 | 1012 | 148 | 8 | 44 |
| 13 | 786 | 664 | 118 | 4 | 22 |
| 15 | 306 | 252 | 54 | 0 | 0 |
| 17 | 68 | 52 | 16 | 0 | 0 |
| 19, 21, 23, 25 | 0 | 0 | 0 | 0 | 0 |
| Total | 4703 | 4119 | 568 | 16 | 88 |

The enumeration roots a directed adjacent pair at 0,1, enumerates other signed stars meeting at antipodal edge labels, and deduplicates rotations and permutations of the marked templates. It tests each consistent choice of the marked edges for one representative. The counts are assignments in this enumeration. They need not be isomorphism counts for full configurations.

Two implementations give the same marked and final-assignment counts. `eight_centers.py` is standalone and tests angles by their sum and maximum. It enumerates outside multisets directly and checks candidate five-class sets by a triple loop. `three_star_windows.py` uses cyclic turns, maximal compatible type families and recursive extension. Both use integer comparisons.

## What happens at nine centers

At nine centers, zero or one saturated center gives at most $A+8A/2=5A$. With three saturated centers, a violation needs either four half-weights and two further positive weights, or three half-weights, two quarter-weights and one further positive weight. With at most two half-weights the outside total is at most $2A$. With three half-weights and at most one quarter-weight it is again at most $2A$. The same type-multiset and five-class tests exclude both profiles, with 312 six-entry multisets reaching the last check across the same 16 marked assignments. Eight centers are now settled, so any nine-center violation would be a strict sink.

**Remaining nine-center case.** Exactly two centers are saturated, six others have weight $A/2$, and the ninth has positive weight. Five half-weights and two quarter-weights alongside two saturated centers give exactly $5A$. The two-mark version of the subset and three/five-class tests leaves 187 reduced assignments uncovered. The tests give no conclusion for those assignments. At larger sizes even the need for two saturated centers disappears. Adding seven-class tests still leaves four assignments at reduced circumference 7 and 28 at reduced circumference 9. The supplementary run at larger circumferences was stopped without a complete count.

There is an additional equality constraint in the remaining nine-center case. Write the last weight as $x>0$. Then $W=5A+x$, and the eight-center theorem gives $\operatorname{gain}(p)\le w(p)-x$ for every $p$. Deleting the last center gives an eight-center equality configuration of weight exactly $5A$, with **every surviving weight unchanged**. Deleting any half-weight center also preserves every other half-weight and saturated weight, since increasing any of them would already cost at least $A/2$. Thus a nine-center counterexample must extend an eight-center equality configuration with profile $(A,A,A/2,A/2,A/2,A/2,A/2,A/2)$ without reducing any of those weights.

This gives an explicit test for the ninth ray at each old center. It may reuse an occupied class. If it splits a gap into positive parts $a,b$, the gap formula leaves the weight unchanged exactly when both parts are one, or one part is one and the other even. Thus the only new classes allowed are midpoints of gaps of length two and classes just inside the endpoints of odd gaps of length at least three. All eight such tests must hold at once, along with the triangle constraints.

## Search results and witnesses

`deletion_sample.py` validated all triangles of 201 stored inputs and 234 new SAT inputs at $K=7,9,11$. From full configurations and random induced subsets it followed greedy, random and depth-three branching paths, allowing zero-gain deletions. This untargeted sample found **no strict sink with at least eight centers**, so it has no maximum in the requested range. Among smaller sinks it found $W=35$ on seven centers at $K=11$.

**December 4 follow-up at $K=9$.** The maximal-sparse-word separation graph has 2,226 cliques of size 20, in 125 rotation orbits. The full triangle SAT test admits 14 of those orbits. For each feasible orbit we made five realizations using different vertex orders (70 solver outputs, with possible repetitions). In each output we tested **all 1,048,576 subsets** by computing their weights and comparing every single deletion. None of the 63,741,720 subset occurrences of size at least eight was a strict sink, of any weight. The sampled prime quotients had sizes 9 through 20. Other choices of directions within a feasible word clique may still contain strict sinks.

`deletion_opt.py` uses one-hot directions in cut order with triangle-support clauses. Full and singly deleted star occupancies feed the same exact weight lookup. For each weight threshold the lookup is compiled into its maximal true and minimal false masks. The optimization enforces every strict deletion inequality. Its cap $W\le B$ at the three tested $K$ comes from the previously established $L(K)$ and exact substitution. A returned upper bound of 20 or 40 can therefore reflect this input theorem.

| K | Centers | CP-SAT result | Witness W | Solver upper bound |
|---:|---:|---|---:|---:|
| 7 | 8 | OPTIMAL | 8 | 8 |
| 9 | 8 | FEASIBLE | 16 | 20 |
| 9 | 9 | FEASIBLE | 14 | 20 |
| 9 | 10 | UNKNOWN | — | 20 |
| 11 | 8 | FEASIBLE | 33 | 40 |
| 11 | 9 | FEASIBLE | 33 | 40 |
| 11 | 10 | UNKNOWN | — | 40 |

Each search used two workers, with limits of 40, 90 and 75 seconds per size at $K=7,9,11$ respectively. A separate equal-weight SAT model finds a ten-center sink at $K=9$, with ten unit weights. It uses the fact that when all weights equal $w$, strictness is equivalent to every surviving weight remaining $w$ after each deletion. Additional constructions and single-center insertions or replacements are recorded in the JSON files. No optimality at $K=9,11$ follows from the timed optimization. Across all searches, the largest verified values at eight or more centers were 8, 16 and 33 for $K=7,9,11$ respectively. These compare with binary thresholds 8, 16, 32 and proposed bounds 10, 20, 40. For ten centers specifically the insertion search also gives $W=11$ at $K=9$ and $W=20$ at $K=11$.

For the eight-center $K=11$ witness the forward rows in cut order are

```
7 0 1 7 7 7 7
  0 1 1 1 3 3
   10 9 8 9 8
      8 8 8 8
        3 3 3
         10 5
            5
```

The weights in order are $(8,4,8,4,2,1,2,4)$. The eight single-deletion totals are $(29,32,31,29,32,32,32,32)$. The first saturated center has rays $0,1,7$, with five neighbors on the isolated direction 7. The other saturated center has four consecutive rays $8,9,10,11$. The separately saved nine-center $W=33$ sink has a narrow center of weight 16.

This example also corrects an inference in ROUND8 §2(b)(3). Deleting center 2 (numbering from zero) increases center 3 from 4 to 8 and center 4 from 2 to 4. Their combined gain is 6, strictly below the deleted weight 8. A saturated center can therefore support both a half-weight dependency and a smaller dependency. The proof here uses the strict gain inequality in Proposition 6.2 of the preprint.

Classes 2, 4 and 6 are globally unused in the displayed witness. Insert $2h$ ticks into the gap from 1 to 3 and repeat at the antipode. The embedding preserves validity by cyclic order, antipodality and nondecreasing short-turn lengths. At every center, and also at every surviving center after any one deletion, the affected local gap has length at least two. Its contribution $\max(0,\lfloor g/2\rfloor-1)$ increases by $h$. Every weight and every deletion total is multiplied by $2^h$. Hence $W=33\cdot2^h$ at $K=11+2h$, against $2^m=32\cdot2^h$ and $B=40\cdot2^h$.

## Reproduction

Run the following in this directory. The two proof verifiers and the witness audit use the standard library. The searches additionally use OR-Tools and python-sat. The optimized and sampled witnesses are archived, since timed solver runs can take different search paths. The extremal-subset follow-up additionally uses NumPy.

```text
python eight_centers.py 8
python eight_centers.py 9
python three_star_windows.py 5 7 9 11 13 15 17 19 21 23 25 --scattered --widths 3 5 7 --centers 8
python three_star_windows.py 5 7 9 11 13 15 17 19 21 23 25 --scattered --widths 3 5 7 --centers 9
python three_star_windows.py 5 7 9 11 13 15 17 19 --scattered --widths 3 5 --stars 2 --centers 9
python deletion_sample.py --output deletion_samples.json
python deletion_opt.py 7 8 --seconds 40 --output deletion_opt7.jsonl
python deletion_opt.py 9 8 9 10 --seconds 90 --output deletion_opt9.jsonl
python deletion_examples.py
python deletion_opt.py 11 8 9 10 --seconds 75 --hints deletion_examples.json --output deletion_opt11.jsonl
python deletion_equal.py
python deletion_examples.py
python deletion_extend.py
python deletion_extremal9.py
python verify_deletion_witnesses.py
python narrow15_coloring.py
```

The supplementary narrow-center check verifies a 96-coloring directly on all 988 vertices of the published $K=15$ graph. Each color consists of one of the two groups in the narrow-center proof and the positive sign bits of its adjacent class pairs. Each color class is checked against the graph adjacency masks. This gives a short independent certificate for the target 97. The unmodified `python narrow_words.py 15` rerun was stopped after more than 2,400 CPU seconds without a verdict. The local preprint verification log records the distinct outcomes.
