import Erdos101Sumset
import OMAReductions.R_Erdos101_erdos_101_R1_H2_R3_H2_R3_H4_R1_H2_R1

/-! # Four-point lines on quartic graphs with structured abscissae

The line count uses the same affine subspaces and exact-incidence predicate
as Erdős 101. The imported OMA reduction supplies quartic normalization and
the injection from four-point lines to ordered ellipsoid triples.
-/

namespace Erdos101QuarticLines

open Finset EuclideanGeometry Erdos101Ellipsoid
open OMA.R_Erdos101_erdos_101_R1
open OMA.R_Erdos101_erdos_101_R1_H2_R3_H2_R3_H4_R1_H2_R1
open scoped Classical

private lemma graph_line_equation {S : Finset ℝ²}
    (inj : Set.InjOn (fun p : ℝ² => p 0) (S : Set ℝ²))
    {L : AffineSubspace ℝ ℝ²} (rich : L ∈ linesWithPointsFor 4 (S : Set ℝ²)) :
    ∃ m t : ℝ, ∀ p ∈ L, p 1 = m*p 0+t := by
  obtain ⟨⟨x,hx,y,hy,ne,rfl⟩,_⟩ := rich
  have dx : y 0 - x 0 ≠ 0 := sub_ne_zero.mpr (fun h => ne (inj hx hy h.symm))
  let m := (y 1 - x 1)/(y 0 - x 0)
  refine ⟨m, x 1-m*x 0, ?_⟩
  intro p hp
  obtain ⟨s,rfl⟩ := mem_affineSpan_pair_iff_exists_lineMap_eq.mp hp
  simp [AffineMap.lineMap_apply_module, m]
  field_simp [dx]
  ring

private theorem quartic_line_normalization (S : Finset ℝ²)
    (A B C D E : ℝ) (hA : A ≠ 0)
    (curve : ∀ p ∈ S, p 1 = A*(p 0)^4 + B*(p 0)^3 + C*(p 0)^2 + D*p 0 + E) :
    ∃ c h : ℝ, 0 < h ∧ (linesWithPointsFor 4 (S : Set ℝ²)).ncard ≤
      (ellipsoidTriples (S.image (fun p => (p 0+c)/h))).card := by
  have finite := four_lines_finite S
  let lines := finite.toFinset
  rw [Set.ncard_eq_toFinset_card _ finite]
  rcases lines.eq_empty_or_nonempty with empty | ⟨L,hL⟩
  · refine ⟨0,1,zero_lt_one,?_⟩
    change lines.card ≤ _
    simp [empty]
  have inj : Set.InjOn (fun p : ℝ² => p 0) (S : Set ℝ²) := by
    intro p hp q hq eq
    change p 0 = q 0 at eq
    ext i
    fin_cases i
    · exact eq
    · change p 1 = q 1
      rw [curve p hp, curve q hq, eq]
  let u := B/A
  let v := C/A
  have chart (M : AffineSubspace ℝ ℝ²) (hM : M ∈ lines) :
      ∃ m t : ℝ, ∀ p ∈ S, p ∈ M → (p 0)^4+u*(p 0)^3+v*(p 0)^2 = m*p 0+t := by
    obtain ⟨m,t,law⟩ := graph_line_equation inj (finite.mem_toFinset.mp hM)
    refine ⟨(m-D)/A,(t-E)/A,?_⟩
    intro p hp pl
    have eq := (curve p hp).symm.trans (law p pl)
    dsimp [u,v]
    field_simp [hA]
    linarith only [eq]
  let Z := S.filter fun p => p ∈ L
  let x (p : ℝ²) := p 0
  have sub : (Z : Set ℝ²) ⊆ S := fun _ hp => (mem_filter.mp hp).1
  have sz : 4 ≤ (Z.image x).card := by
    rw [card_image_of_injOn (inj.mono sub)]
    exact (four_points (finite.mem_toFinset.mp hL)).ge
  obtain ⟨a,ha,b,hb,c,hc,d,hd,ab,bc,cd⟩ := select_four _ sz
  obtain ⟨m,t,law⟩ := chart L hL
  have roots {z : ℝ} (hz : z ∈ Z.image x) : z^4+u*z^3+v*z^2 = m*z+t := by
    obtain ⟨p,hp,rfl⟩ := mem_image.mp hz
    exact law p (mem_filter.mp hp).1 (mem_filter.mp hp).2
  have four : ({a,b,c,d} : Finset ℝ) ⊆ Z.image x :=
    insert_subset ha (insert_subset hb (insert_subset hc (singleton_subset_iff.mpr hd)))
  obtain ⟨h,hpos,shift⟩ := normalise_quartic (u := u) (v := v) (m := m) (t := t) ab bc cd
    (fun z hz => roots (four hz))
  let f (z : ℝ) := (z+u/4)/h
  have fm : StrictMono f := by intro z w zw; dsimp [f]; gcongr
  have fi : Set.InjOn (fun p => f (x p)) (S : Set ℝ²) :=
    fun _ hp _ hq eq => inj hp hq (fm.injective eq)
  refine ⟨u/4,h,hpos,?_⟩
  exact component_lines S S lines _ fi
    (fun _ hM => finite.mem_toFinset.mp hM) (fun _ _ _ hp _ => hp) (by
      intro M hM
      obtain ⟨s,b,eq⟩ := chart M hM
      obtain ⟨s',b',eq'⟩ := shift s b
      exact ⟨s',b',fun p hp pl => eq' _ (eq p hp pl)⟩)

/-- Any real quartic graph has at most 6 |S| n^(2r/(2r+1)) four-point
lines when its abscissae come from n ordered coordinates with r gap lengths. -/
theorem four_point_lines_bound (S : Finset ℝ²) {G : Finset ℝ} {n : ℕ}
    (g : ℕ → ℝ) (inc : StrictMono g)
    (cover : ∀ p ∈ S, p 0 ∈ (range n).image g)
    (gap : ∀ i, i+1 < n → g (i+1) - g i ∈ G)
    (A B C D E : ℝ) (hA : A ≠ 0)
    (curve : ∀ p ∈ S, p 1 = A*(p 0)^4 + B*(p 0)^3 + C*(p 0)^2 + D*p 0 + E) :
    ((linesWithPointsFor 4 (S : Set ℝ²)).ncard : ℝ) ≤
      6 * S.card * (n : ℝ)^((2*G.card : ℝ)/(2*G.card+1)) := by
  obtain ⟨c,h,hpos,cut⟩ := quartic_line_normalization S A B C D E hA curve
  let f (z : ℝ) := (z+c)/h
  have fm : StrictMono f := by intro z w zw; dsimp [f]; gcongr
  let X := S.image (fun p => f (p 0))
  let G' := G.image (fun z => z/h)
  have count := ellipsoid_few_gap_power_bound (X := X) (G := G') (n := n) (f ∘ g)
    (fm.comp inc) (by
      intro y hy
      obtain ⟨p,hp,rfl⟩ := mem_image.mp hy
      obtain ⟨i,hi,eq⟩ := mem_image.mp (cover p hp)
      exact mem_image.mpr ⟨i,hi,congrArg f eq⟩) (by
      intro i hi
      exact mem_image.mpr ⟨_,gap i hi,by dsimp [f]; ring⟩)
  have same : G'.card = G.card := card_image_of_injective _ (fun _ _ eq => (div_left_inj' hpos.ne').mp eq)
  rw [same] at count
  have size : X.card ≤ S.card := card_image_le
  exact ((Nat.cast_le.mpr cut).trans count).trans (by gcongr)

/-- In particular the number of four-point lines is O(n^(5/3)) for
abscissae in an n-term arithmetic progression on any quartic graph. -/
theorem four_point_lines_progression (S : Finset ℝ²) (n : ℕ) (origin step : ℝ)
    (hs : 0 < step) (cover : ∀ p ∈ S, p 0 ∈ (range n).image (fun i : ℕ => origin+step*i))
    (A B C D E : ℝ) (hA : A ≠ 0)
    (curve : ∀ p ∈ S, p 1 = A*(p 0)^4 + B*(p 0)^3 + C*(p 0)^2 + D*p 0 + E) :
    ((linesWithPointsFor 4 (S : Set ℝ²)).ncard : ℝ) ≤ 6*S.card*(n : ℝ)^(2/3 : ℝ) := by
  have bound := four_point_lines_bound S (G := {step}) _ (by
    intro i j hij
    change origin + step*i < origin + step*j
    gcongr) cover (by intro i _; simp [mul_add]) A B C D E hA curve
  norm_num at bound ⊢
  exact bound

open scoped Pointwise in
/-- For any quartic graph, the horizontal sumset alone controls the
four-point lines. In particular bounded additive doubling gives O(|S|^(5/3)). -/
theorem four_point_lines_sumset (S : Finset ℝ²) (A B C D E : ℝ) (hA : A ≠ 0)
    (curve : ∀ p ∈ S, p 1 = A*(p 0)^4 + B*(p 0)^3 + C*(p 0)^2 + D*p 0 + E) :
    let X := S.image (fun p => p 0)
    (linesWithPointsFor 4 (S : Set ℝ²)).ncard^3 ≤ 21^3 * X.card * (X+X).card^4 := by
  intro X
  obtain ⟨c,h,_,cut⟩ := quartic_line_normalization S A B C D E hA curve
  let f (z : ℝ) := (z+c)/h
  let Y := X.image f
  have lines : (linesWithPointsFor 4 (S : Set ℝ²)).ncard ≤ (ellipsoidTriples Y).card := by
    simpa only [Y,X,image_image,Function.comp_def,f] using cut
  have sub : Y+Y ⊆ (X+X).image (fun z => (z+2*c)/h) := by
    intro z hz
    obtain ⟨p,hp,q,hq,rfl⟩ := mem_add.mp hz
    obtain ⟨x,hx,rfl⟩ := mem_image.mp hp
    obtain ⟨y,hy,rfl⟩ := mem_image.mp hq
    exact mem_image.mpr ⟨x+y,add_mem_add hx hy,by dsimp [f]; ring⟩
  have sums : (Y+Y).card ≤ (X+X).card := (card_le_card sub).trans card_image_le
  have size : Y.card ≤ X.card := card_image_le
  exact ((Nat.pow_le_pow_left lines 3).trans (ellipsoid_sumset_bound Y)).trans (by gcongr)

private lemma cube_of_cube_root {y : ℝ} (hy : 0 ≤ y) : (y^((3 : ℝ)⁻¹))^3 = y :=
  Real.rpow_inv_natCast_pow (n := 3) hy (by decide)

open scoped Pointwise in
/-- Points outside the quartic subset T may be placed arbitrarily. Each
deleted point destroys at most (|S|-1)/3 of the original four-point lines. -/
theorem four_point_lines_near_quartic {S T : Finset ℝ²} (sub : T ⊆ S)
    (A B C D E : ℝ) (hA : A ≠ 0)
    (curve : ∀ p ∈ T, p 1 = A*(p 0)^4 + B*(p 0)^3 + C*(p 0)^2 + D*p 0 + E) :
    let X := T.image (fun p => p 0)
    ((linesWithPointsFor 4 (S : Set ℝ²)).ncard : ℝ) ≤
      21 * ((X.card : ℝ) * (X+X).card^4)^((3 : ℝ)⁻¹) +
      ((S \ T).card : ℝ) * ((S.card - 1 : ℕ) : ℝ) / 3 := by
  intro X
  have core : ((linesWithPointsFor 4 (T : Set ℝ²)).ncard : ℝ) ≤
      21 * ((X.card : ℝ) * (X+X).card^4)^((3 : ℝ)⁻¹) := by
    apply le_of_pow_le_pow_left₀ (n := 3) (by decide) (by positivity)
    rw [mul_pow, cube_of_cube_root (y := (X.card : ℝ)*(X+X).card^4) (by positivity), ← mul_assoc]
    exact_mod_cast four_point_lines_sumset T A B C D E hA curve
  have lost : 3 * ((linesWithPointsFor 4 (S : Set ℝ²)).ncard : ℝ) ≤
      3 * ((linesWithPointsFor 4 (T : Set ℝ²)).ncard : ℝ) +
      ((S \ T).card : ℝ) * ((S.card - 1 : ℕ) : ℝ) := by
    exact_mod_cast delete_points_bound sub
  linarith only [core,lost]

open scoped Pointwise in
/-- A finite threshold for the Erdős bound with a small exceptional set.
Both the quartic coefficients and the locations of the exceptional points
can vary with the configuration. -/
theorem four_point_lines_sparse_of_near_quartic {S T : Finset ℝ²} (sub : T ⊆ S)
    (A B C D E : ℝ) (hA : A ≠ 0)
    (curve : ∀ p ∈ T, p 1 = A*(p 0)^4 + B*(p 0)^3 + C*(p 0)^2 + D*p 0 + E)
    {K ε : ℝ} (hε : 0 < ε)
    (large : 42^3*K^4 ≤ ε^3*S.card)
    (few : ((S \ T).card : ℝ) ≤ ε*S.card)
    (small : let X := T.image (fun p => p 0); ((X+X).card : ℝ) ≤ K*S.card) :
    ((linesWithPointsFor 4 (S : Set ℝ²)).ncard : ℝ) ≤ ε*(S.card : ℝ)^2 := by
  let X := T.image (fun p => p 0)
  let n : ℝ := S.card
  have hn : 0 ≤ n := by positivity
  have size : (X.card : ℝ) ≤ n := Nat.cast_le.mpr (card_image_le.trans (card_le_card sub))
  have small' : ((X+X).card : ℝ) ≤ K*n := small
  have root : ((X.card : ℝ)*(X+X).card^4)^((3 : ℝ)⁻¹) ≤ ε*n^2/42 := by
    apply le_of_pow_le_pow_left₀ (n := 3) (by decide) (by positivity)
    rw [cube_of_cube_root (y := (X.card : ℝ)*(X+X).card^4) (by positivity)]
    calc
      _ ≤ n*(K*n)^4 := mul_le_mul size (pow_le_pow_left₀ (by positivity) small' 4)
        (by positivity) hn
      _ = (n^5/42^3)*(42^3*K^4) := by ring
      _ ≤ (n^5/42^3)*(ε^3*n) := mul_le_mul_of_nonneg_left large (by positivity)
      _ = _ := by ring
  have missed : ((S \ T).card : ℝ) * ((S.card - 1 : ℕ) : ℝ) ≤ ε*n^2 := by
    rw [sq, ← mul_assoc]
    exact mul_le_mul few (Nat.cast_le.mpr (Nat.sub_le _ _)) (by positivity) (by positivity)
  have bound := four_point_lines_near_quartic sub A B C D E hA curve
  change ((linesWithPointsFor 4 (S : Set ℝ²)).ncard : ℝ) ≤
    21*((X.card : ℝ)*(X+X).card^4)^((3 : ℝ)⁻¹) +
    ((S \ T).card : ℝ) * ((S.card - 1 : ℕ) : ℝ) / 3 at bound
  change _ ≤ ε*n^2
  linarith only [bound, root, missed, show 0 ≤ ε*n^2 by positivity]

end Erdos101QuarticLines
