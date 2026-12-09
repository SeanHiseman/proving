# Round 20 · How much does a blocking bucket cost?

**Conjectured.** The failure-size bound $F(2m+1)\le 5\cdot2^{m-2}$ remains open. Two proof attempts stalled. Neither uses an induction hypothesis about $L(K-2)$.

**Checked by computer.** Three 13-point failures give $F(11)\ge13$, compared with $2^5=32$ and $B(11)=40$. This lower bound gives no upper estimate of the slack. All finite verdicts below are SAT or direct Python checks. There is no Lean or LRAT proof of these computations.

**Proved by hand.** The deletion cost in any bucket is exactly a weighted packing of disjoint chains of three and four points. Counting their middle points gives a necessary inequality for failure. The obstruction to the second attempt is already visible on a stored 11-point failure at $K=9$.

## The size and growth probes

**Checked by computer.** The unrestricted `bucketsat.py 11 13` returned SAT. Two further witnesses came from `bucket_enum.py 11 13 2 12`. Independent checks of all 286 triangles and every bucket cover gave the following results. “Best” is the largest compressible subset of either bucket at a fixed class. Point and class numbers start at zero.

| Source at $K=11,N=13$ | Counts in grades 1 and 3 | Unordered bucket sizes seen | Best at each of 11 classes | One-point extension failing BHL |
|---|---|---|---|---|
| Direct size search | 10, 3 | 6/7 | 6 | UNSAT |
| Enumerated witness 0 | 7, 6 | 6/7 and 5/8 | 6 | UNSAT |
| Enumerated witness 1 | 8, 5 | 6/7 and 5/8 | 6 | UNSAT |

**Checked by computer.** All 14 insertion positions were ruled out for each 13-point seed. All 12 positions were ruled out for the 11-point circulant. The unrestricted 14-point run built 37,555 variables and 339,012 clauses under a 900-second cap. After a server restart its log contained only the model header. There is no saved verdict or timer-expiry record. The size sequence stopped at 14, which remains unknown.

**Proved by hand (a growth obstruction).** Suppose $|S|=2h$ and removing one vertex leaves a set $R$ with some class $u$ unused. Take $c=u+2$ and split the *full* $S$. One of its two parts contains at least $h$ points of $R$. Inside that intersection a 3-flip would require an edge of class $u$. Thus the intersection compresses by Round 10 (P3). This also works when an old point changes buckets after the insertion. Consequently every even-sized failure has two vertex-disjoint edges of each class. Indeed the edges of a single class form a bipartite graph by sign, and a nonempty pairwise-intersecting bipartite edge family is a star.

**Checked by computer.** The 30 listed $K=9$ failures and the separately stored direct witness produced $31\binom{11}{2}=1,705$ lift runs, counting input records and junction choices. Every raw lift was valid, had 11 points and missed exactly two classes. The preceding hand argument covers one-point growth of all of them. Fixed-seed SAT agreed on the first direct control. Three full blow-ups stayed at 11 points. The other 1,702 had 12–28 points and all satisfied BHL. For 1,628 of these there was already a sufficiently large compressible set of old points with fixed bucket memberships to survive every one-point extension. Fixed-seed SAT ruled out a failing extension for the other 74. One 18-point seed needed a second run after its initial 20-second budget.

**Proved by hand (the fixed-seed test).** For an extension by $x$, assign a direction to each $x\to p$. All new triangle constraints are binary constraints on two of those choices, since $p\to q$ is fixed. Given a satisfying assignment with a compressible half $U$, block simultaneous preservation of the bucket memberships of $U$ and, when $x\in U$, its internal new rays. These conditions suffice to preserve that certificate. A genuine failing extension survives every such block. The search can therefore use arbitrary old point labels without imposing an insertion order. **Checked by computer.** Fixing the deleted point's rays in the direct 13-point witness gave the positive control. Extending the entire witness gave the negative control.

## Attempt 1 · Pack the blocking flips

**Proved by hand.** Fix $c$, put $a=c-2$ and $b=c+1=a+3$ in a common lift, and take either bucket $T$. In the linear order cut at $a$, write $p\prec q$ when the directed ray $p\to q$ equals $a$ or $b$ modulo $2K$. This is a strict partial order. For $p\prec q\prec r$, betweenness puts $p\to r$ between $a$ and $b$. The two interior classes cannot occur on an edge of $T$, so $p\prec r$.

**Proved by hand.** The bad triples in $T$ are exactly its three-element chains. The two successive labels of a chain are distinct by the middle-gap condition. At its middle point the angle is $K-3$ and its short arc crosses neither contracted junction, so the triple is bad. Conversely, by (P3) a bad triple has the two boundary classes at angle $K-3$. One ray enters and one leaves its apex in the cut order, giving the chain. Its apex is its middle point. The height is at most four. Give every point two bits, its signs on classes $a,b$, choosing unspecified signs arbitrarily. Two comparable points have opposite bits in the class of their joining edge. All points in a chain thus have distinct two-bit vectors.

**Proved by hand (exact cover).** Let $\tau(T)$ be the minimum number of deletions making $T$ compressible. Then
\[
 \tau(T)=\max_{\mathcal C}\sum_{C\in\mathcal C}(|C|-2),
\]
where $\mathcal C$ runs over collections of vertex-disjoint chains of lengths three and four. Each chain forces the stated number of deletions. Here is a proof of the reverse inequality.

Form a directed network with a root $o$, vertices $p^-,p^+$ and arcs $p^-\to p^+$ of cost $-1$ and capacity one. Add uncapped arcs $o\to p^-$ of cost zero, $p^+\to o$ of cost two, and $p^+\to q^-$ of cost zero whenever $p\prec q$. An integral circulation decomposes into disjoint chains returning to $o$, costing $2-|C|$ apiece. Start from zero and augment one unit around a negative-cost residual cycle while possible. The cost is an integer bounded below by $-|T|$, so this stops. A chain of length one can be removed to reduce cost and a chain of length two contributes zero. The final cost is the negative of the weight of its positive-weight packing.

In the final residual graph there are no negative cycles. Take $f$ to be minus the shortest-path distances from an extra zero-cost source joined to every vertex, shifted so $f(o)=0$. Every residual arc $u\to v$ of cost $d$ satisfies $d+f(v)-f(u)\ge0$. Thus $f(p^-)\ge0$, $f(p^+)\le2$, and $f(q^-)\ge f(p^+)$ for $p\prec q$. Keep $p$ if $\delta_p=f(p^+)-f(p^-)\ge1$. A chain of kept vertices has length at most two, by these inequalities. Every unused vertex is kept by its forward unit arc. At a used vertex the reverse unit arc gives $\delta_p\le1$. On each used chain the uncapped arcs are tight, since their reverse arcs are present too. Hence its increments sum to two. At least two vertices on it have positive integral increments and are kept. This deletes at most the packing weight, as required.

**Checked by computer.** Direct minimum covers and disjoint-chain packing maxima agreed in every tested part. In 12 of the 30 listed $K=9,N=11$ witnesses there is a part with $\tau=2$. Three of the 30 contain a four-chain. For instance, at $c=8$ in listed witness 0 the seven-point part has eight bad triples, two four-chains and minimum cover two. A single blocker at every class is refuted. All 30 witnesses still miss by exactly one **at each class**, as do the separate direct witness, the $K=7$ witness and the three new 13-point witnesses. This gives evidence for the one-point miss but no general proof of it.

**Proved by hand (apex budget).** Write $g_p$ for the number of sign changes in the cyclic list of occupied classes at $p$, reversing the sign on crossing the seam, as in Round 16. Set $h=\lceil N/2\rceil$ and $x_+=\max(0,x)$. Every failure satisfies
\[
 \sum_{c,\sigma} (|T_\sigma(c)|-h+1)_+
 \ \le\ \sum_{c,\sigma}\tau(T_\sigma(c))
 \ \le\ 2\sum_p \min\{g_p,K-2g_p\}.
\]
The first inequality is the definition of failure. For the second, charge each chain in an optimal packing to its interior points, one unit per interior point. At one class a point receives at most one charge. Such a point has opposite marks on the endpoints of the class interval $[c-2,c+1]$ in a common lift. Its two interior classes cannot both be occupied. The class next to each endpoint would have to agree with that endpoint, giving adjacent opposite signs. Thus the interval uses either one sign-changing gap of length three, or a sign-changing gap of length two together with a neighboring gap of length one. A changing gap supports at most two such intervals, giving $2g_p$. If there are $s_3$ changing gaps of length three and $s_1$ gaps of length one, they support at most $s_3+2s_1$ intervals. Every changing gap has length at least two, so $K\ge 2g_p+s_3+s_1$. This gives the second bound $2(K-2g_p)$.

**Checked by computer.** Counting *all* endpoint pairs of opposite marks three classes apart gives the asserted bound on each of the 476, 2,784 and 16,236 nonempty sparse signed ray patterns at $K=7,9,11$ respectively. This test includes patterns whether or not a whole configuration realizes them.

**Proved by hand (why the count stalls).** In odd size, a split $h/(h-1)$ costs only one unit on the left, independently of $N$. Even a count using every class therefore need not demand more than $K$ units. For example the formal $K=9$ profile with nine grade-one and twelve grade-three points has $N=21>B(9)$. With putative splits $11/10$ the left side is nine and the apex budget is 90. This is a numerical obstruction to deducing FSB from these inequalities alone. It is not a configuration.

## Attempt 2 · Charge a packing to section holes

**Proved by hand.** With $H_g$ as in Round 16, summing its identity over odd grades gives
\[
 \sum_g H_g=K(2^m-N)+\sum_p g_p .
\]
An apex certifies a change at its own point. Counting such changes supplies no unused completion by itself. In the numerical $K=9$ profile above the Round 16 identity gives $H_1=H_3=0$, although the desired grade-three deficit is six.

**Checked by computer (counterexample).** A way to try to force holes is to choose an optimal chain packing whose members in each chain agree on all occupied exterior classes wherever both have a mark. Such agreement is necessary to give the chain a common completion outside its four-class window. Even this necessary condition can fail. In the direct $K=9,N=11$ witness take $c=4$. The six-point part is $\{0,1,2,5,6,7\}$. Its unique three-chain is $1\prec6\prec7$, with successive labels 5 and 2. Outside the window $\{2,3,4,5\}$, vertex 1 sends direction 0 to vertex 2, and vertex 6 sends direction 9 to vertex 5. Their physical marks on class 0 disagree. No choice of template completions can repair this conflict.

**Checked by computer.** Discarding chains with such conflicts lowers the optimal packing weight at 99 of the 270 classes of the 30 listed $K=9$ failures, with at least one loss in each witness. It also lowers the weight at 3 classes of the separate direct witness and at 4, 6 and 9 classes of the three new 13-point witnesses. Nevertheless, the actual section deficits passed every test. The grade-three surplus $H_3-(m-1)\binom{m-2}{1}$ was 12 at $K=7,N=7$, ranged from 36 to 48 in the 30 listed $K=9,N=11$ cases and from 160 to 184 in the three $K=11,N=13$ cases. At $K=11$ their grade-five surplus was 18. The finite data leave the general implication from failure to the deficit conjectural.

**Checked by computer (exact small-size filter).** Blocking complete edge labelings after each SAT solution exhausted $N=5,\ldots,10$ at both $K=7$ and $K=9$. The only failing size in each of these two ranges was $N=K$, with four edge labelings in the fixed cut order. At those labelings direct cover and packing agreed, every class missed by exactly one, and all computed deficits met their targets. The exterior agreement filter cost nothing there. For $N\le4$ a bucket of size at least half automatically contains a triple-free half (**proved by hand**). Together with the Round 19 results at 11 and 12, this corrects its statement about $K=9$ through size 12. The failing sizes in that range are **9 and 11**. Four edge labelings is a count in this encoding.

## A general family that misses by one

**Proved by hand.** For every odd $K=2m+1\ge7$ the circulant on $K$ points fails BHL, with both bucket maxima exactly $m$ at every class. In particular $F(K)\ge K$.

Give $i\to i+h$ direction $2i$ for $1\le h\le m$. Its rays at $i$ are $2i+\{0,1,3,\ldots,2m-1\}$, so every angle is at most $K-2$. A transitive triangle has angle zero at its source and complementary angles at the other vertices. On a cyclic triangle the three forward steps sum to $K$, since their positive sum is a multiple of $K$ less than $2K$. The three angles are $K-2h$ for the three incoming steps $h$, hence sum to $K$. Reversal is by construction.

At $c=0$ the negative directions are $K-1,K$, giving $T_-=\{1,\ldots,m\}$ and $T_+=\{0,m+1,\ldots,2m\}$. The rays from 0 to $m+1$ and $2m$ are 1 and $K-2$. They make a bad angle of $K-3$. Deleting 0 leaves a compressible $m$-set. Indeed the forward edge classes in $\{m+1,\ldots,2m\}$ are among $1,3,\ldots,2m-3$, and those in $\{1,\ldots,m\}$ among $2,4,\ldots,2m-2$. Neither set has the boundary class $K-2$ needed for a flip. The maximum in each part is therefore $m$. Translation by one adds two to all directions and visits all classes. Every point sees at least one of each adjacent class pair since its missing classes are a translate of $\{2,4,\ldots,2m\}$, with no cyclic neighbors. Changing the lift can consequently only interchange the parts. This extends the Round 18 argument uniformly.

## Next step

**Conjectured direction.** Look for a bound on the *total* holes produced as the same edge is followed across consecutive sections. The concrete test is to allow a blocking chain to use different exterior completions and track their differences along the cut orders. A successful count need only show $\sum_g H_g\ge\sum_p g_p-K2^{m-2}$ for failures. The displayed identity would then imply FSB without a hypothesis on $L(K-2)$. The one-class common-completion rule already fails on the chain $(1,6,7)$ above.

## Reproduction

Run in `s3` with the existing Python SAT and OR-Tools environment. The unrestricted size searches used an external 900-second cap. The profile checker independently enumerates covers, packings and section completions on the saved failures.

~~~text
python bucketsat.py 11 13
python bucketsat.py 11 14
python bucket_enum.py 11 13 2 12
python round20_seeds.py
python round20_lift_blowups.py
python round20_extend_lifts.py
python round20_profile.py bucket_cex_7_7.json bucket_cex_9_11_many.json bucket_cex_9_11.json bucket_cex_11_13.json bucket_cex_11_13_many.json
python round20_exact.py 7 5 10
python round20_exact.py 9 5 10
~~~
