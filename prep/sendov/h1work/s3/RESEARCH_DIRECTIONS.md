# Sendov H1 · directions for concurrent sessions

The target is the unrestricted weighted inequality for odd K=2m+1. Write A=2^(m−2). A minimal violation is prime and every one-center deletion lowers W. Round 9 proves W≤5A through eight centers. The following directions can be pursued independently. Record the exact hypotheses and any witnesses when taking one up.

| Direction | First check | What would settle it |
|---|---|---|
| Nine centers, two saturated stars (active in this session) | Two weights A, six A/2 and a remaining x>0. Deleting x gives an eight-center equality configuration and changes none of its weights. Use its weight-preserving ray extensions, or mark one or more of the six half-weight stars as additional anchors. | Certify that every admissible extension violates a triangle, loses an old weight, or falls under a previously proved bound. Transfer every finite check to all odd K. |
| Unbounded size, induction on K | The single-subset Half Lemma in HALF.md concerns an induced subset of at least half the points that admits a two-class contraction. The old whole-skeleton and two-colour partition variants have counterexamples. | A selection argument or a fractional certificate that yields the sharp factor two with the correct starting value. |
| Unbounded size, sweep orders | At each cyclic cut the half-circle directions order the vertices. Rotating the cut moves a pair past each other exactly once in a half-turn. Track compatibility across successive orders, beyond the sparse-word graph, which already exceeds the target at K=9. | An inequality using transitivity of these orders that bounds the number of trajectories by 5A for every K. |
| First open circumference K=13 | L(13)≤80 remains open in the round-9 archive. Check any newer exact PR first. Reuse the word-clique cores or a symmetry decomposition and a verifiable certificate. | An 81-point labeling with all triangles validated, or an exhaustive certificate excluding it. An upper bound here alone would leave the general statement open. |

Primary local references are ROUND9.md, ROUND8.md, HALF.md, FOUR_STARS.md, and the progress log in TARGET.md. The research branch at the start of this continuation is 9921c0d0. A time-limited search without a verdict leaves its case open.
