## Sendov H1 research milestone, 7 December 2026

For unrestricted configurations, a double count over alternating positions proves `L(2m+1)<(4/3)·2^m` for every `m≥2`. This implies the claimed planar angle bound at that larger threshold, via the merged reduction. The sharp H1 threshold corresponds to `(5/4)·2^m`. `research/sendov-h1/ROUND16.md` includes the hand proof and the exact grade deficits that remain. Run `python alternating_sections.py` for an independent finite consistency check.

At thirteen regions an 81-word family exceeds the total bound by one and passes the order test on every four-dimensional sign face. A five-dimensional face rules it out. This witnesses the need for stronger constraints in a proof by separate face tests. `python verify_faces.py` checks all 39,075 nontrivial four-face restrictions and the individual grade examples.

The sharp bound `5 · 2^(m−2)` holds for every substitution over a direction skeleton of circumference `2m+1` with at most **thirteen odd gaps** between successive occupied line classes. The skeleton may have any number of centers ≥2, with arbitrary valid module fillings. General H1 and its Lean proof remain open.

Round 15 proves a general transfer to `2^((K−Q)/2) L(Q)` for any odd `Q≥5` between the odd-gap count and the circumference `K`. The proof projects the retained centers in each slot assignment and excludes every possible bad projected triangle by bipartiteness. The thirteen-gap consequence uses the earlier computational result `L(13)=80`. At the first violating circumference, every substitution quotient must therefore use every class.

Every conjectured grade bound also holds through eleven odd gaps. Seven finite obstructions to a simultaneous sequence of cut orders cover all 376 exceptional template families at nine and eleven regions. A standard-library checker verifies every obstruction and checks containment. For residual grade two the same upper bound has a hand proof at every circumference by packing squares of interval endpoints. All new results are outside Lean.

Read `research/sendov-h1/ROUND15.md` for the general argument. From that directory run `python verify_region_grades.py 9 11` for the graded certificates and `python slot_transfer.py` for the sampled projection check. Rounds 13 and 14 give the earlier signed-projection obstruction and an independent finite proof of total cardinality through nine odd gaps.
