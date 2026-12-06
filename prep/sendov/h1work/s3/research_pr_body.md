This draft records research on the planar-angle statement Erdos504.erdos_504.variants.sendov.R1.H1. The general statement remains open.

The newest milestone is an exhaustive proof that L(13) = 80, giving the n = 7 instance through the merged geometric implication. The sharp grade counts are 13, 50 and 17. The last two use 16 small obstruction representatives. Independent code checks all their triangle labellings and rejects all remaining oversized cliques using a different SAT solver and encoding. The 80-point lower witness passes all 82,160 triangle checks. The finite count has not been formalized in Lean.

For all odd circumferences there is a hand proof of the proposed coefficientwise inequality for filled three-center skeletons, plus matching constructions and two general grade bounds. Ezio99 proposed the coefficientwise conjecture. Earlier commits establish the total-weight inequality through eight centers and document counterexamples to several contraction and deletion rules. The general Half Lemma and the all-center graded inequality remain conjectural.

See research/sendov-h1/ROUND11.md for proofs and commands. The two compressed core lists are sufficient for independent replay with Python and python-sat. The merged geometry reduction is upstream PR 174901. Upstream PR 201083 leaves an interior-endpoint child for n ≥ 6.
