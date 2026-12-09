# Round 18 · A seven-point counterexample to the Bucket Half Lemma

**Proved by hand.** There is a $D(7)$ configuration on seven points for which the largest compressible subset in either bucket has size three at every class. The Bucket Half Lemma requires four. At each adjacent junction pair, five points compress if the subset may meet both buckets.

## The configuration

**Proved by hand.** Label the points by the residues modulo 7. Draw an arrow from $i$ to each of $i+1,i+2,i+3$. This orients every pair once. Give each arrow out of $i$ direction $2i$ modulo 14, and give its reverse direction $2i+7$.

The rays at $i$ have directions $2i+\{0,1,3,5\}$. Indeed, the ray back to $i-h$, for $h=1,2,3$, has offset $7-2h$. Every angle is therefore at most 5. To check the triangle sum, there are two cases.

- In a transitive triangle the source sends both rays in the same direction. Its angle is zero. At the other two points the rays back to the source are parallel and the rays on their common edge are opposite, so their angles sum to 7.
- On a directed triangle the three forward steps $a,b,h$ each belong to $\{1,2,3\}$. Their sum is a multiple of 7 between 3 and 9, hence is 7. The angles are $7-2a,7-2b,7-2h$, again with sum 7.

This verifies the direction reversal, angle bound and triangle sum required for $D(7)$.

## Why every bucket fails

**Proved by hand.** Take $c=0$, so $J=\{6,0\}$ and the negative directions are 6 and 7. The ray sets above give

$$
T_- = \{1,2,3\}, \qquad T_+ = \{0,4,5,6\}.
$$

At point 0 the rays to 4 and 6 have directions 1 and 5. The four unit steps from 1 to 5 cross junctions $1,2,3,4$, all of which survive. Thus the angle remains 4 after contraction, while $D(5)$ permits at most 3. This single triple rules out the entire four-point bucket. The triples $\{1,2,3\}$ and $\{4,5,6\}$ each have contracted angles $(0,3,2)$ in the indicated order, so both bucket maxima are exactly three.

Moving every vertex $i$ to $i+1$ adds 2 to all directions and moves the junction pair from class $c$ to class $c+2$. To account for the sign convention when the representative of a class wraps, observe that every vertex sees at least one of any two consecutive classes. Its missing classes are a translate of $\{2,4,6\}$. It can only see one sign on the pair, since seeing both would give an angle of at least 6. Consequently changing the lift of $c$ by 7 exchanges the buckets. The unordered split and its two maxima are preserved. Addition of 2 visits all seven classes, which proves the claimed failure at every class.

## A mixed subset that compresses

**Proved by hand.** At the same $J=\{6,0\}$, take the five points in the order $(1,2,3,6,5)$. The first three belong to $T_-$ and the last two to $T_+$. Their forward directions lie between 2 and 6. Contracting $J$ preserves all the steps between these directions. After rotating the contracted directions so that 2 maps to 0, the upper triangular array is

```text
       1  2  3  6  5
1      ·  0  0  3  1
2         ·  2  3  2
3            ·  4  4
6               ·  1
5                  ·
```

For each interior point in this order, the incoming forward labels and outgoing forward labels differ by at least two. For each increasing triple its outer label lies between its two successive labels, as read from the array. The only successive extremes 0 and 4 occur on $(1,3,6)$ and $(1,3,5)$, whose outer labels are 3 and 1. This verifies (M), (B) and (E) for $L(5)$, hence gives a $D(5)$ subset. The same rotation argument carries a five-point mixed subset to every adjacent junction pair.

## Search and independent verification

**Proved by hand (encoding).** The search uses the linear order model of `lmodel.encode`, with no additional symmetry restriction. At each class, the minus indicator of a point is equivalent to the disjunction of its negative direction literals. For each half-sized set $U$, each of the two clauses requires an outside-bucket point or a bad triple. The latter has a witness consisting of two selected ray literals whose contracted angle exceeds $K-4$. The witness variables only need the forward implications, since they occur positively as alternatives and any actual witness may be set true. The contraction criterion in FINDINGS §5c gives the converse. The plain control drops the outside-bucket literals and includes every junction pair.

**Checked by computer.** These are SAT, CP-SAT and direct Python checks. They carry no Lean or LRAT certificate. The fixed-data run had a 240-second cap, each plain control 180 seconds, and each bucket search 360 seconds. All completed within their caps.

| Check | Range | Outcome |
|---|---|---|
| Fixed directions from the stored data | 19 configurations at $(K,N)=(9,20)$ and 4 at $(11,40)$ | Both part sizes, bad-triple counts and cover minima agreed in all 215 classes (430 parts), as did every stored margin. |
| All junction pairs, plain control | $K=7, N=6,7,8,9,10$ | Five UNSAT results, reproducing the unrestricted Half Lemma control. |
| Adjacent pairs, one-bucket constraint | $K=7, N=6,7$ | UNSAT at six, SAT at seven. The search stopped at this witness, before the larger bucket cases. |
| Independent enumeration on the SAT witness | All 35 triangles, both buckets at all 7 classes, all 21 junction pairs | The triangles satisfy $D(7)$. Each bucket maximum is 3. Every adjacent pair admits a mixed 5-set, and all 21 pairs admit at least four points. |

The independent verifier uses integer angle sums, counts surviving unit steps around the circle, and enumerates subsets directly. It also checks that the bad triples inside each part are exactly its 3-flips. SAT point IDs $0,1,2,3,4,5,6$ correspond respectively to cyclic labels $0,1,2,3,6,5,4$ above. All 42 directed entries agree under this relabeling (checked by computer).

Run from the directory containing these files, with the existing SAT and OR-Tools environment for the search. The witness verifier uses only the Python standard library.

```text
python verify_bucket_cex.py bucket_cex_7_7.json
python bucketsat.py --check-stored
python bucketsat.py 7 7 --plain
python bucketsat.py 7 7
```

**Conjectured.** The general Half Lemma and the target bound $L(2m+1)\le 5\cdot2^{m-2}$ remain open. This witness has $N=7$, below $B(7)+1=11$. A proof for arbitrary configurations must allow mixed subsets on this example. The restriction of the bucket assertion to the induction threshold is still a separate possibility.
