import FormalConjectures.ErdosProblems.«101»

/-! A test of the common-neighbour approach to Erdős 101. A prescribed
family of secants of points in general position can each be given two extra
points, with no other three-point lines created. In particular all the lines
between fixed centers and a set of marked points can be completed this way. -/

namespace Erdos101SecantCompletion

open Finset EuclideanGeometry
open scoped Classical

private noncomputable def hits (S : Finset ℝ²) (L : AffineSubspace ℝ ℝ²) :=
  (S.filter fun p => p ∈ L).card

private lemma fresh (S : Finset ℝ²) {a b : ℝ²} (ne : a ≠ b) :
    ∃ p ∈ line[ℝ,a,b], p ∉ S ∧ ∀ x ∈ S, ∀ y ∈ S,
      line[ℝ,x,y] ≠ line[ℝ,a,b] → p ∉ line[ℝ,x,y] := by
  let bad (e : ℝ² × ℝ²) : Set ℝ² := {p | p ∈ line[ℝ,a,b] ∧
    p ∈ line[ℝ,e.1,e.2] ∧ line[ℝ,e.1,e.2] ≠ line[ℝ,a,b]}
  have small (e) : (bad e).Finite := by
    apply Set.Subsingleton.finite
    intro p hp q hq
    by_contra pq
    exact hp.2.2 ((affineSpan_pair_eq_of_mem_of_mem_of_ne hp.2.1 hq.2.1 pq).symm.trans
      (affineSpan_pair_eq_of_mem_of_mem_of_ne hp.1 hq.1 pq))
  have many : ((line[ℝ,a,b] : AffineSubspace ℝ ℝ²) : Set ℝ²).Infinite := by
    apply (Set.infinite_range_of_injective (AffineMap.lineMap_injective ℝ ne)).mono
    rintro _ ⟨t,rfl⟩
    exact mem_affineSpan_pair_iff_exists_lineMap_eq.mpr ⟨t,rfl⟩
  have finite := S.finite_toSet.union
    ((S ×ˢ S).finite_toSet.biUnion (fun e _ => small e))
  obtain ⟨p,hp,avoid⟩ := many.exists_notMem_finite finite
  refine ⟨p,hp,fun h => avoid (Or.inl h),?_⟩
  intro x hx y hy different on
  apply avoid <| Or.inr ?_
  exact Set.mem_iUnion₂.mpr ⟨(x,y),mem_product.mpr ⟨hx,hy⟩,hp,on,different⟩

private lemma extend_one (S : Finset ℝ²) {a b : ℝ²} (ne : a ≠ b) :
    ∃ T : Finset ℝ², S ⊆ T ∧ T.card = S.card + 1 ∧
      hits T line[ℝ,a,b] = hits S line[ℝ,a,b] + 1 ∧
      ∀ x y : ℝ², line[ℝ,x,y] ≠ line[ℝ,a,b] →
        hits T line[ℝ,x,y] ≤ max 2 (hits S line[ℝ,x,y]) := by
  obtain ⟨p,on,unused,avoid⟩ := fresh S ne
  refine ⟨insert p S,subset_insert ..,card_insert_of_notMem unused,?_,?_⟩
  · simp [hits,filter_insert,on,unused]
  intro x y different
  by_cases hp : p ∈ line[ℝ,x,y]
  · have atMost : hits S line[ℝ,x,y] ≤ 1 := by
      by_contra! two
      obtain ⟨u,hu,v,hv,uv⟩ := one_lt_card.mp two
      obtain ⟨us,ul⟩ := mem_filter.mp hu
      obtain ⟨vs,vl⟩ := mem_filter.mp hv
      have same := affineSpan_pair_eq_of_mem_of_mem_of_ne ul vl uv
      exact avoid u us v vs (same ▸ different) (same ▸ hp)
    have step : hits (insert p S) line[ℝ,x,y] = hits S line[ℝ,x,y] + 1 := by
      simp [hits,filter_insert,hp,unused]
    omega
  · simp [hits,filter_insert,hp]

/-- Complete exactly the chosen secants of a finite set with no three
collinear. The size formula counts two fresh witnesses per chosen line. -/
theorem complete_secants (S : Finset ℝ²)
    (ordinary : ∀ x y : ℝ², (S.filter fun p => p ∈ line[ℝ,x,y]).card ≤ 2)
    (F : Finset (AffineSubspace ℝ ℝ²))
    (secants : ∀ L ∈ F, ∃ a ∈ S, ∃ b ∈ S, a ≠ b ∧ L = line[ℝ,a,b]) :
    ∃ T : Finset ℝ², S ⊆ T ∧ T.card = S.card + 2 * F.card ∧
      NonCollinearFor 5 (T : Set ℝ²) ∧ linesWithPointsFor 4 (T : Set ℝ²) = F ∧
      ∀ x y : ℝ², line[ℝ,x,y] ∉ F → (T.filter fun p => p ∈ line[ℝ,x,y]).card ≤ 2 := by
  have build (A : Finset (AffineSubspace ℝ ℝ²)) (sub : A ⊆ F) :
      ∃ T : Finset ℝ², S ⊆ T ∧ T.card = S.card + 2*A.card ∧
        (∀ L ∈ A, hits T L = 4) ∧
        ∀ x y : ℝ², line[ℝ,x,y] ∉ A → hits T line[ℝ,x,y] ≤ 2 := by
    induction A using Finset.induction_on with
    | empty => exact ⟨S,by simp,by simp,by simp,fun x y _ => ordinary x y⟩
    | @insert L A new ih =>
      obtain ⟨U,su,size,done,other⟩ := ih ((subset_insert ..).trans sub)
      obtain ⟨a,ha,b,hb,ne,rfl⟩ := secants L (sub (mem_insert_self ..))
      have pair : ({a,b} : Finset ℝ²) ⊆ U.filter (fun p => p ∈ line[ℝ,a,b]) := by
        simp [insert_subset_iff,su ha,su hb,left_mem_affineSpan_pair,right_mem_affineSpan_pair]
      have two : hits U line[ℝ,a,b] = 2 := le_antisymm (other a b new) (by
        simpa [hits,ne] using card_le_card pair)
      obtain ⟨V,uv,vsize,vhits,vother⟩ := extend_one U ne
      obtain ⟨T,vt,tsize,thits,tother⟩ := extend_one V ne
      refine ⟨T,(su.trans uv).trans vt,?_,?_,?_⟩
      · rw [tsize,vsize,size,card_insert_of_notMem new]
        omega
      · intro M hm
        rcases mem_insert.mp hm with rfl | old
        · omega
        obtain ⟨c,_,d,_,_,rfl⟩ := secants M (sub (mem_insert_of_mem old))
        have diff : line[ℝ,c,d] ≠ line[ℝ,a,b] := fun eq => new (eq ▸ old)
        have low : hits U line[ℝ,c,d] ≤ hits T line[ℝ,c,d] :=
          card_le_card (filter_subset_filter _ (uv.trans vt))
        have := vother c d diff
        have := tother c d diff
        have := done _ old
        omega
      · intro x y outside
        have diff : line[ℝ,x,y] ≠ line[ℝ,a,b] := fun eq => outside (mem_insert.mpr (Or.inl eq))
        have := other x y (fun h => outside (mem_insert_of_mem h))
        have := vother x y diff
        have := tother x y diff
        omega
  obtain ⟨T,sub,size,done,other⟩ := build F (by rfl)
  have count (L : AffineSubspace ℝ ℝ²) :
      hits T L = ((L : Set ℝ²) ∩ (T : Set ℝ²)).ncard := by
    rw [hits,← Set.ncard_coe_finset]
    congr 1
    ext p
    simp [and_comm]
  refine ⟨T,sub,size,?_,?_,other⟩
  · intro U ut uf five col
    have card : uf.toFinset.card = 5 := (Set.ncard_eq_toFinset_card U uf).symm.trans five
    obtain ⟨a,ha,b,hb,ne⟩ := one_lt_card.mp (show 1 < uf.toFinset.card by omega)
    have inside : uf.toFinset ⊆ T.filter (fun p => p ∈ line[ℝ,a,b]) := by
      intro p hp
      exact mem_filter.mpr ⟨ut (uf.mem_toFinset.mp hp),col.mem_affineSpan_of_mem_of_ne
        (uf.mem_toFinset.mp ha) (uf.mem_toFinset.mp hb) (uf.mem_toFinset.mp hp) ne⟩
    have low : 5 ≤ hits T line[ℝ,a,b] := card ▸ card_le_card inside
    by_cases h : line[ℝ,a,b] ∈ F
    · have := done _ h
      omega
    · have := other a b h
      omega
  · ext L
    constructor
    · rintro ⟨⟨a,_,b,_,_,rfl⟩,four⟩
      by_contra h
      have := other a b h
      rw [count] at this
      omega
    · intro h
      obtain ⟨a,ha,b,hb,ne,rfl⟩ := secants L h
      exact ⟨⟨a,sub ha,b,sub hb,ne,rfl⟩,(count _).symm.trans (done _ h)⟩

/-- Marked points can be chosen on y = x^(d+1). Even allowing the
degree-d test curve to depend on the points, it captures at most d(d+1)
of them. The substitution sends different monomials to different powers. -/
theorem marked_curve_bound (d : ℕ) (X : Finset ℝ) (F : MvPolynomial (Fin 2) ℝ)
    (nonzero : F ≠ 0) (degree : F.totalDegree ≤ d) :
    (X.filter fun x => MvPolynomial.eval ![x,x^(d+1)] F = 0).card ≤ d*(d+1) := by
  let weight (m : Fin 2 →₀ ℕ) := m 0 + (d+1)*m 1
  let P : Polynomial ℝ := ∑ m ∈ F.support, Polynomial.monomial (weight m) (F.coeff m)
  have bound {m : Fin 2 →₀ ℕ} (hm : m ∈ F.support) : m 0 + m 1 ≤ d := by
    have := (MvPolynomial.le_totalDegree hm).trans degree
    simpa [Finsupp.sum_fintype,Fin.sum_univ_two] using this
  have inj : Set.InjOn weight (F.support : Set (Fin 2 →₀ ℕ)) := by
    intro m hm n hn eq
    have m0 : m 0 < d+1 := by have := bound hm; omega
    have n0 : n 0 < d+1 := by have := bound hn; omega
    have low := congrArg (fun i => i % (d+1)) eq
    have high := congrArg (fun i => i / (d+1)) eq
    simp [weight,Nat.add_mod,m0,n0,Nat.mod_eq_of_lt] at low
    simp [weight,Nat.add_mul_div_left,Nat.div_eq_of_lt,m0,n0] at high
    ext i
    fin_cases i
    · exact low
    · exact high
  have pn : P ≠ 0 := by
    obtain ⟨m,hm⟩ := Finset.nonempty_iff_ne_empty.mpr (show F.support ≠ ∅ by simpa using nonzero)
    intro z
    have cf := congrArg (fun p : Polynomial ℝ => p.coeff (weight m)) z
    change P.coeff (weight m) = 0 at cf
    rw [show P.coeff (weight m) = F.coeff m by
      dsimp only [P]
      rw [Polynomial.finsetSum_coeff,sum_eq_single_of_mem m hm,Polynomial.coeff_monomial_same]
      intro n hn ne
      exact Polynomial.coeff_monomial_of_ne _ (fun h => ne (inj hn hm h.symm))] at cf
    exact MvPolynomial.mem_support_iff.mp hm cf
  have eval (x : ℝ) : P.eval x = MvPolynomial.eval ![x,x^(d+1)] F := by
    simp [P,weight,Polynomial.eval_finsetSum,MvPolynomial.eval_eq',Fin.prod_univ_two,
      pow_add,pow_mul]
  have roots : (X.filter fun x => MvPolynomial.eval ![x,x^(d+1)] F = 0) ⊆ P.roots.toFinset := by
    intro x hx
    exact Multiset.mem_toFinset.mpr ((Polynomial.mem_roots pn).mpr ((eval x).trans (mem_filter.mp hx).2))
  refine (card_le_card roots).trans (Multiset.toFinset_card_le _ |>.trans
    ((Polynomial.card_roots' P).trans ?_))
  apply Polynomial.natDegree_sum_le_of_forall_le
  intro m hm
  apply (Polynomial.natDegree_monomial_le _).trans
  dsimp [weight]
  have h := Nat.mul_le_mul_right (d+1) (bound hm)
  nlinarith

private def graphPoint (d : ℕ) (x : ℝ) : ℝ² := WithLp.toLp 2 ![x,x^(d+1)]

private lemma graph_injective (d : ℕ) : Function.Injective (graphPoint d) :=
  fun _ _ eq => congrArg (fun p : ℝ² => p 0) eq

private lemma ordinary_graph {d : ℕ} (hd : 0 < d) {X : Finset ℝ}
    (pos : ∀ x ∈ X, 0 ≤ x) (u v : ℝ²) :
    ((X.image (graphPoint d)).filter fun p => p ∈ line[ℝ,u,v]).card ≤ 2 := by
  rw [filter_image,card_image_of_injective _ (graph_injective d)]
  let U := X.filter fun x => graphPoint d x ∈ line[ℝ,u,v]
  change U.card ≤ 2
  by_contra! large
  let e := U.orderEmbOfFin rfl
  let j (i : Fin 3) : Fin U.card := ⟨i.val,by have := i.isLt; omega⟩
  let x := e (j 0)
  let y := e (j 1)
  let z := e (j 2)
  have xy : x < y := e.strictMono (Fin.mk_lt_mk.mpr (by decide : (0:ℕ) < 1))
  have yz : y < z := e.strictMono (Fin.mk_lt_mk.mpr (by decide : (1:ℕ) < 2))
  have mem (i) : e (j i) ∈ U := U.orderEmbOfFin_mem _ _
  obtain ⟨hx,lx⟩ := mem_filter.mp (mem 0)
  obtain ⟨_,ly⟩ := mem_filter.mp (mem 1)
  obtain ⟨hz,lz⟩ := mem_filter.mp (mem 2)
  have ne : graphPoint d x ≠ graphPoint d z := (graph_injective d).ne (xy.trans yz).ne
  have same := affineSpan_pair_eq_of_mem_of_mem_of_ne lx lz ne
  obtain ⟨t,ht⟩ := mem_affineSpan_pair_iff_exists_lineMap_eq.mp (same ▸ ly)
  have h₀ := congrArg (fun p : ℝ² => p 0) ht
  have h₁ := congrArg (fun p : ℝ² => p 1) ht
  simp only [AffineMap.lineMap_apply_module,PiLp.add_apply,PiLp.smul_apply,smul_eq_mul] at h₀ h₁
  change (1-t)*x + t*z = y at h₀
  change (1-t)*x^(d+1) + t*z^(d+1) = y^(d+1) at h₁
  have interval : 0 < z-x := sub_pos.mpr (xy.trans yz)
  have ht₀ : 0 < t := pos_of_mul_pos_left (b := z-x) (by linarith only [h₀,xy]) interval.le
  have ht₁ : 0 < 1-t := pos_of_mul_pos_left (b := z-x) (by linarith only [h₀,yz]) interval.le
  have strict := (strictConvexOn_pow (n := d+1) (by omega)).2
    (pos _ hx) (pos _ hz) (xy.trans yz).ne ht₁ ht₀ (sub_add_cancel 1 t)
  change ((1-t)*x + t*z)^(d+1) < (1-t)*x^(d+1) + t*z^(d+1) at strict
  rw [h₀,h₁] at strict
  exact lt_irrefl _ strict

/-- For any disjoint positive abscissae of centers and marks, there is a
no-five-collinear configuration whose four-point lines are exactly the
center-mark joins. A degree-d curve captures at most d(d+1) marks. -/
theorem common_centers (d : ℕ) (hd : 0 < d) (A B : Finset ℝ) (disjoint : Disjoint A B)
    (pos : ∀ x ∈ A ∪ B, 0 ≤ x) :
    let g := fun x : ℝ => (WithLp.toLp 2 ![x,x^(d+1)] : ℝ²)
    ∃ T : Finset ℝ², (A ∪ B).image g ⊆ T ∧
      T.card ≤ A.card + B.card + 2*(A.card*B.card) ∧ NonCollinearFor 5 (T : Set ℝ²) ∧
      linesWithPointsFor 4 (T : Set ℝ²) =
        ((A ×ˢ B).image (fun p => line[ℝ,g p.1,g p.2]) : Finset (AffineSubspace ℝ ℝ²)) ∧
      ∀ F : MvPolynomial (Fin 2) ℝ, F ≠ 0 → F.totalDegree ≤ d →
        (B.filter fun x => MvPolynomial.eval (fun i => g x i) F = 0).card ≤ d*(d+1) := by
  intro g
  let S := (A ∪ B).image g
  let lines := (A ×ˢ B).image fun p => line[ℝ,g p.1,g p.2]
  have secants (L) (hL : L ∈ lines) : ∃ a ∈ S, ∃ b ∈ S, a ≠ b ∧ L = line[ℝ,a,b] := by
    obtain ⟨⟨x,y⟩,h,rfl⟩ := mem_image.mp hL
    obtain ⟨hx,hy⟩ := mem_product.mp h
    refine ⟨g x,mem_image_of_mem _ (mem_union_left _ hx),g y,mem_image_of_mem _ (mem_union_right _ hy),
      (graph_injective d).ne (fun eq => disjoint_left.mp disjoint hx (eq ▸ hy)),rfl⟩
  obtain ⟨T,sub,size,cap,rich,_⟩ := complete_secants S (ordinary_graph hd pos) lines secants
  refine ⟨T,sub,?_,cap,rich,fun F nz deg => marked_curve_bound d B F nz deg⟩
  rw [size,show S.card = A.card+B.card from
    (card_image_of_injective _ (graph_injective d)).trans (card_union_of_disjoint disjoint)]
  exact Nat.add_le_add_left (Nat.mul_le_mul_left 2 (card_image_le.trans_eq (card_product ..))) _

end Erdos101SecantCompletion
