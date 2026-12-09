# Round 17 · 2026-12-07 · signed local tests and section holes

These are experiments, not theorems. They test two possible routes from the ROUND16 counting bound to the sharp bound. All checks are SAT or Python searches outside Lean.

## 1. Holes in alternating sections do not identify realizable families

`section_census.py` lists, for each rotated alternating section of ROUND16, the signed completions that no point uses ("holes"). An extremal family has exactly `(e−1)·C(e−2,k−2)` holes in grade `k`.

- **The ROUND11 three-cluster witnesses (K = 7, 9, 11).** The holes lie in `e−1` sections. In each such section they are exactly the odd-size supersets of one pair of levels with one fixed sign: a codimension-two face of the section cube.
- **Other extremal families at K = 9.** There are 14 rotation orbits of realizable 20-word families. Their holes are spread over sections in four different patterns: `{1:2, 2:2}`, `{1:4, 2:1}`, `{1:6}` and `{2:3}` (holes per section : number of sections).
- **Unrealizable families look the same.** Pairwise-separated 20-word families with the same grades (9, 11) show all four patterns too.

So hole counts and shapes alone do not separate realizable from unrealizable families. A deficit lemma must use the order constraints across sections, not the shape of the holes. (The K=9 comparison was run from a scratch script that imports `section_census`.)

## 2. Signed face tests

ROUND15/16 used the **unsigned** order condition: a pair may reverse in any conflict region, and the initial order is free. In an actual configuration the template signs are physical. So a subfamily meeting a common face must be realizable in D(q), with each edge on a class where its endpoints have opposite fixed signs. This is `trisat.check` on the template ray sets. It is a valid necessary test for the unrestricted problem, which is where the ROUND16 bound lives. It is not valid in fixed-slot slices, whose signs are bookkeeping.

`signed_faces.py`, `signed_face_search.py` (one grade) and `mixed_face_search.py` (all odd grades together) implement it. The searches ban each deletion-minimal failing restriction together with all its D(q) symmetry images (rotation with twist, reflection, global sign).

**The ROUND16 81-word family.**
- **3-faces:** it fails signed tests on 3-faces. On free regions (1,2,5) four restrictions fail, each a **3-word triangle mixing grades**, for example words 47, 72, 78.
- **Global core:** its whole-family signed core has 7 words, all of grade 5, with conflicts spread over the circle.
- **The unsigned five-face set:** within the 9 words that fail the unsigned five-face, the signed core has 8 words.

So the ROUND16 statement holds as written, for unsigned tests, but this witness does not survive signs.

**One grade at a time:**

| K | grade, target | signed d=3 | signed d=4 | first failing face |
|---|---|---|---|---|
| 9 | 3, 12 | closed by one 5-word core | – | – |
| 11 | 3, 27 | closed by one 5-word core | – | – |
| 13 | 5, 18 | 18-word family passes (`sf3_13_5.txt`) | 18-word family passes (`sf4_13_5.txt`) | d=5, 4-word core on (0,2,5,8,11) |
| 13 | 3, 51 | 51-word family passes (`sf3_13_3.txt`) | 51-word family passes (`sf4_13_3.txt`) | d=5, 8-word core on (0,1,2,5,10) |

All four K=13 witnesses are unrealizable as whole families, as the certified L(13)=80 requires. **With signs, separate graded tests on faces of dimension ≤ 4 still cannot prove the K=13 graded bounds.** The required face dimension grows from 3 at K ≤ 11 to 5 at K = 13, as in the unsigned case.

**Mixed grades.** The union of the 51 grade-3 and 18 grade-5 witnesses above with a 13-word grade-1 family has 82 words. It passes every signed 3-face test, so signed 3-face tests cannot prove L(13) ≤ 80. It fails 18 signed 4-face restrictions, all involving words of different grades.

**An 81-word family passes every signed ≤4-face test.** `mixed_face_search.py 13 81 4` banned 30+ cores (mostly 3-word triangles) and found `mixed4_13_81.txt` in 293 s. Its grades are 13, **52** and 16, so grade 3 reaches the ROUND16 counting bound and exceeds the graded bound 50.

An independent recheck enumerates every maximal face restriction with `signed_faces.face_tests` and confirms:
- 81 distinct words, pairwise separated;
- no failure among the 5,710 restrictions on 3-faces or the 21,325 on 4-faces;
- 19 failures on 5-faces, for example free regions (0,1,2,4,9) with 7 grade-3 words and 1 grade-5 word;
- the whole family is unrealizable.

## What this means for a proof

- **Signed tests on faces of dimension ≤ 4 cannot prove L(13) = 80, for the total or for any grade.** Adding physical signs does not remove the ROUND16 barrier. It only kills that particular witness.
- **The required face dimension grows:** 3 suffices through K = 11, and K = 13 needs 5. So neither signed nor unsigned tests on faces of one fixed dimension are a uniform route.
- **Obstructions stay small in word count** (3 to 8 words at K = 13) but spread over more regions. A uniform proof needs a way to combine constraints on edges shared between faces, as ROUND16 already suggested. It cannot be a list of local forbidden patterns of bounded dimension.
- **Cross-grade 3-word triangles are common** (most cores in the mixed search). But they do not stop a family exceeding the total once grade 3 is allowed to reach 52. They are not enough to separate the total bound from the graded one.

## Reproduction

```text
python section_census.py 7 9 11
python signed_faces.py face_free_13_total4.txt 3,7,31,33,34,40,41,43,46
python signed_face_search.py 9 3 12 3 sf_9_3.txt
python signed_face_search.py 11 3 27 3 sf_11_3.txt
python signed_face_search.py 13 5 18 4 sf4_13_5.txt
python signed_face_search.py 13 3 51 4 sf4_13_3.txt
python mixed_face_search.py 13 81 4 mixed4_13_81.txt
```
