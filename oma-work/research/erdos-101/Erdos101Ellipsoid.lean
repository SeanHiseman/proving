import Mathlib

namespace Erdos101Ellipsoid

/-- The midpoint of a chord on the upper half of an ellipse is determined
by the chord's displacement and the radius. Coordinates here are doubled. -/
lemma midpoint_unique {u v x y s t : ℝ} (hu : u ≠ 0) (hy : 0 < y) (ht : 0 < t)
    (hp : u*x + 3*v*y = 0) (hq : u*s + 3*v*t = 0)
    (he : x^2 + 3*y^2 = s^2 + 3*t^2) : x = s ∧ y = t := by
  have h : 3*(u^2 + 3*v^2)*(y-t)*(y+t) = 0 := by
    linear_combination u^2 * he - (u*x - 3*v*y) * hp + (u*s - 3*v*t) * hq
  have hpos : 0 < 3*(u^2 + 3*v^2) := by
    nlinarith [sq_pos_of_ne_zero hu, sq_nonneg v]
  have hdiff := (mul_eq_zero.mp ((mul_eq_zero.mp h).resolve_right (by linarith))).resolve_left hpos.ne'
  have hyt := sub_eq_zero.mp hdiff
  subst t
  refine ⟨?_, rfl⟩
  apply sub_eq_zero.mp
  apply (mul_eq_zero.mp (show u*(x-s) = 0 by linear_combination hp - hq)).resolve_left hu

/-- The ordered patch of the fixed ellipsoid from the quartic-graph reduction,
with the least coordinate fixed at a. Only its last ordering inequality is needed. -/
def OnArc (a b c : ℝ) : Prop :=
  c < -(a+b+c) ∧ a^2 + b^2 + c^2 + (a+b+c)^2 = 2

lemma arc_equation {a b c : ℝ} (h : OnArc a b c) :
    (3*b+a)^2 + 3*(-a-b-2*c)^2 = 12-8*a^2 := by
  linear_combination 6 * h.2

/-- In a fixed slice, two ordered chords with the same displacement and
nonzero horizontal component have the same starting point. -/
theorem chord_unique {a b c s t u v : ℝ} (hu : u ≠ 0)
    (p : OnArc a b c) (p' : OnArc a (b+u) (c+v))
    (q : OnArc a s t) (q' : OnArc a (s+u) (t+v)) : b = s ∧ c = t := by
  let X (k : ℝ) := 3*k+a
  let Y (k l : ℝ) := -a-k-2*l
  let U := 3*u
  let V := -u-2*v
  have chord {k l : ℝ} (e : OnArc a k l) (f : OnArc a (k+u) (l+v)) :
      U*(2*X k+U) + 3*V*(2*Y k l+V) = 0 ∧
      (2*X k+U)^2 + 3*(2*Y k l+V)^2 = 4*(12-8*a^2)-U^2-3*V^2 ∧
      0 < 2*Y k l+V := by
    dsimp [U,V,X,Y]
    refine ⟨?_, ?_, ?_⟩
    · linear_combination arc_equation f - arc_equation e
    · linear_combination 2 * arc_equation f + 2 * arc_equation e
    · linarith only [e.1, f.1]
  obtain ⟨ep, np, yp⟩ := chord p p'
  obtain ⟨eq, nq, yq⟩ := chord q q'
  obtain ⟨hx, hy⟩ := midpoint_unique (u := U) (by dsimp [U]; exact mul_ne_zero (by norm_num) hu)
    yp yq ep eq (np.trans nq.symm)
  dsimp [X,Y,U,V] at hx hy
  exact ⟨by linarith, by linarith⟩

/-- A finite list of allowed displacements bounds the number of chords in a
slice, independently of how many points lie in the underlying coordinate set. -/
theorem chord_count {a : ℝ} (E : Finset ((ℝ × ℝ) × (ℝ × ℝ))) (D : Finset (ℝ × ℝ))
    (hE : ∀ e ∈ E, OnArc a e.1.1 e.1.2 ∧ OnArc a e.2.1 e.2.2 ∧
      e.2.1 ≠ e.1.1 ∧ (e.2.1-e.1.1, e.2.2-e.1.2) ∈ D) : E.card ≤ D.card := by
  classical
  apply Finset.card_le_card_of_injOn
    (fun e : (ℝ × ℝ) × (ℝ × ℝ) => (e.2.1-e.1.1, e.2.2-e.1.2))
  · exact fun e he => (hE e he).2.2.2
  · rintro ⟨⟨b,c⟩,⟨b',c'⟩⟩ hp ⟨⟨s,t⟩,⟨s',t'⟩⟩ hq hd
    obtain ⟨p,p',ne,_⟩ := hE _ hp
    obtain ⟨q,q',_,_⟩ := hE _ hq
    change (b'-b,c'-c) = (s'-s,t'-t) at hd
    obtain ⟨hu,hv⟩ := Prod.mk.inj hd
    obtain ⟨hb,hc⟩ := chord_unique (u := b'-b) (v := c'-c) (sub_ne_zero.mpr ne)
      p (by convert p' using 1 <;> ring) q
      (by rw [hu,hv]; convert q' using 1 <;> ring)
    exact Prod.ext (Prod.ext hb hc) (Prod.ext (by dsimp; linarith) (by dsimp; linarith))

def quartic (x : ℝ) : ℝ := x^4 - x^2

/-- For three increasing abscissae on the normalized quartic, equality of
the two secant slopes is exactly the ellipsoid equation. -/
theorem quartic_secants_iff {a b c : ℝ} (ab : a < b) (bc : b < c) :
    (b-a) * (quartic c-quartic a) = (c-a) * (quartic b-quartic a) ↔
      a^2 + b^2 + c^2 + (a+b+c)^2 = 2 := by
  have factor :
      2 * ((b-a) * (quartic c-quartic a) - (c-a) * (quartic b-quartic a)) =
        (b-a)*(c-a)*(c-b) * (a^2+b^2+c^2+(a+b+c)^2-2) := by
    unfold quartic
    ring
  have nonzero : (b-a)*(c-a)*(c-b) ≠ 0 := by
    exact mul_ne_zero (mul_ne_zero (sub_ne_zero.mpr ab.ne') (sub_ne_zero.mpr (ab.trans bc).ne'))
      (sub_ne_zero.mpr bc.ne')
  constructor
  · intro h
    rw [h, sub_self, mul_zero] at factor
    exact sub_eq_zero.mp ((mul_eq_zero.mp factor.symm).resolve_left nonzero)
  · intro h
    rw [h, sub_self, mul_zero] at factor
    linarith only [factor]

open scoped Classical

/-- Increasing triples of distinct graph points on one line. The
x-coordinates identify the graph points uniquely. -/
noncomputable def quarticTriples (X : Finset ℝ) :=
  ((X ×ˢ X) ×ˢ X).filter fun ((a,b),c) =>
    a < b ∧ b < c ∧ (b-a)*(quartic c-quartic a) = (c-a)*(quartic b-quartic a)

/-- The triples counted by the quartic-graph reduction. -/
noncomputable def ellipsoidTriples (X : Finset ℝ) :=
  ((X ×ˢ X) ×ˢ X).filter fun z =>
    let a := z.1.1
    let b := z.1.2
    let c := z.2
    a < b ∧ b < c ∧ c < -(a+b+c) ∧ -(a+b+c) ∈ X ∧
      a^2 + b^2 + c^2 + (a+b+c)^2 = 2

/-- Corollary 6.2 of Raz, Sharir and de Zeeuw, *Polynomials vanishing on
Cartesian products*, applies to the complex curve y = x⁴ − x². Its defining
polynomial is monic linear in y and its quotient ring is ℂ[x], so the curve
is irreducible of degree four. The corollary bounds its proper collinear
triples by O(|X|^(11/6)). Here that published estimate is an explicit premise.
The conclusion is H1 of the quartic-graph reduction of Erdős 101.

https://arxiv.org/pdf/1504.05012#page=30 -/
theorem ellipsoid_bound_of_quartic_triples
    (incidence : ∃ K : ℝ, 0 ≤ K ∧ ∀ X : Finset ℝ,
      ((quarticTriples X).card : ℝ) ≤ K * (X.card : ℝ) ^ (11/6 : ℝ)) :
    ∀ ε : ℝ, 0 < ε → ∃ N : ℕ, ∀ n ≥ N, ∀ X : Finset ℝ, X.card ≤ n →
      ((ellipsoidTriples X).card : ℝ) ≤ ε * (n : ℝ)^2 := by
  obtain ⟨K, hK, bound⟩ := incidence
  intro ε hε
  have grows := (tendsto_rpow_atTop (by norm_num : 0 < (1/6 : ℝ))).comp
    (tendsto_natCast_atTop_atTop (R := ℝ))
  obtain ⟨N, threshold⟩ := Filter.eventually_atTop.mp (grows.eventually_ge_atTop (K/ε))
  refine ⟨N, ?_⟩
  intro n hn X hX
  have hscale : K ≤ ε * (n : ℝ)^(1/6 : ℝ) := by
    simpa [mul_comm] using (div_le_iff₀ hε).mp (threshold n hn)
  calc
    _ ≤ ((quarticTriples X).card : ℝ) := by
      apply Nat.cast_le.mpr
      apply Finset.card_le_card
      apply Finset.monotone_filter_right
      rintro ⟨⟨a,b⟩,c⟩ _ ⟨ab, bc, _, _, eqn⟩
      exact ⟨ab, bc, (quartic_secants_iff ab bc).mpr eqn⟩
    _ ≤ K * (X.card : ℝ)^(11/6 : ℝ) := bound X
    _ ≤ K * (n : ℝ)^(11/6 : ℝ) := mul_le_mul_of_nonneg_left
      (Real.rpow_le_rpow (by positivity) (Nat.cast_le.mpr hX) (by norm_num)) hK
    _ ≤ (ε * (n : ℝ)^(1/6 : ℝ)) * (n : ℝ)^(11/6 : ℝ) :=
      mul_le_mul_of_nonneg_right hscale (by positivity)
    _ = _ := by
      rw [mul_assoc, ← Real.rpow_add_of_nonneg (by positivity) (by norm_num) (by norm_num)]
      norm_num

private lemma arc_order {a b c s t : ℝ} (p : OnArc a b c) (q : OnArc a s t)
    (bc : b < c) (st : s < t) (bs : b ≤ s) : t ≤ c := by
  let d := -(a+b+c)
  let e := -(a+s+t)
  have cd : c < d := p.1
  have te : t < e := q.1
  have balance : (s-b)*(d+e-b-s) + (t-c)*(d+e-c-t) = 0 := by
    dsimp [d,e]
    linear_combination p.2 - q.2
  by_contra! ct
  exact (ne_of_gt (add_pos_of_nonneg_of_pos
    (mul_nonneg (sub_nonneg.mpr bs) (by linarith only [bc,st,cd,te]))
    (mul_pos (sub_pos.mpr ct) (by linarith only [cd,te])))) balance

open Finset

/-- Partition a slice by the difference of coordinate indices, in blocks of
width k. Each block has at most one leftmost point. Every other point ends
a chord whose two coordinate changes have indices less than k apart. -/
private theorem slice_short_gap_bound {a : ℝ} {X D : Finset ℝ} {n k : ℕ}
    (hk : 0 < k) (idx : ℝ → ℕ) (hin : ∀ x ∈ X, idx x < n)
    (mono : StrictMonoOn idx (X : Set ℝ))
    (gap : ∀ x ∈ X, ∀ y ∈ X, x ≤ y → idx y - idx x < k → y-x ∈ D)
    (S : Finset (ℝ × ℝ))
    (on : ∀ p ∈ S, p.1 ∈ X ∧ p.2 ∈ X ∧ p.1 < p.2 ∧ OnArc a p.1 p.2) :
    S.card ≤ 2*n/k + 1 + D.card^2 := by
  let score (p : ℝ × ℝ) := idx p.1 + (n - idx p.2)
  let block (p : ℝ × ℝ) := score p / k
  let earlier (p : ℝ × ℝ) := ∃ q ∈ S, block q = block p ∧ q.1 < p.1
  have order {p q} (hp : p ∈ S) (hq : q ∈ S) (h : p.1 ≤ q.1) : q.2 ≤ p.2 :=
    arc_order (on _ hp).2.2.2 (on _ hq).2.2.2 (on _ hp).2.2.1 (on _ hq).2.2.1 h
  have first : (S.filter fun p => ¬ earlier p).card ≤ 2*n/k + 1 := by
    rw [← card_range (2*n/k+1)]
    apply card_le_card_of_injOn block
    · intro p hp
      have hb := hin _ (on _ (mem_filter.mp hp).1).1
      have hs : score p ≤ 2*n := by dsimp [score]; omega
      exact mem_range.mpr (Nat.lt_succ_of_le (Nat.div_le_div_right hs))
    · intro p hp q hq eqb
      obtain ⟨ps, pmin⟩ := mem_filter.mp hp
      obtain ⟨qs, qmin⟩ := mem_filter.mp hq
      rcases lt_trichotomy p.1 q.1 with lt | eq | gt
      · exact (qmin ⟨p, ps, eqb, lt⟩).elim
      · exact Prod.ext eq (le_antisymm (order qs ps eq.ge) (order ps qs eq.le))
      · exact (pmin ⟨q, qs, eqb.symm, gt⟩).elim
  let E := (S ×ˢ S).filter fun (p,q) => block p = block q ∧ p.1 < q.1
  have ends : (S.filter earlier).card ≤ E.card := by
    have witness (p : ↥(S.filter earlier)) : ∃ e ∈ E, e.2 = p.val := by
      obtain ⟨hp, q, hq, hb, lt⟩ := mem_filter.mp p.prop
      exact ⟨(q,p.val), mem_filter.mpr ⟨mem_product.mpr ⟨hq,hp⟩,hb,lt⟩, rfl⟩
    choose edge he last using witness
    apply card_le_card_of_injective (f := fun p => ⟨edge p, he p⟩)
    intro p q eq
    exact Subtype.ext ((last p).symm.trans ((congrArg Prod.snd (Subtype.mk.inj eq)).trans (last q)))
  have chords := chord_count (a := a) E (D ×ˢ D.image Neg.neg) (by
    rintro ⟨p,q⟩ he
    obtain ⟨pair, same, lt⟩ := mem_filter.mp he
    obtain ⟨hp,hq⟩ := mem_product.mp pair
    obtain ⟨pb,pc,_,pa⟩ := on p hp
    obtain ⟨qb,qc,_,qa⟩ := on q hq
    have rev := order hp hq lt.le
    have ib : idx p.1 ≤ idx q.1 := mono.monotoneOn pb qb lt.le
    have ic : idx q.2 ≤ idx p.2 := mono.monotoneOn qc pc rev
    have close := Nat.lt_div_mul_add (a := score q) hk
    change score p / k = score q / k at same
    rw [← same] at close
    have low := Nat.div_mul_le_self (score p) k
    have pc' := hin _ pc
    have qc' := hin _ qc
    dsimp only [score] at close low
    refine ⟨pa,qa,lt.ne',mem_product.mpr ⟨gap p.1 pb q.1 qb lt.le (by omega),?_⟩⟩
    exact mem_image.mpr ⟨p.2-q.2, gap q.2 qc p.2 pc rev (by omega), neg_sub _ _⟩)
  rw [card_product] at chords
  have total := card_filter_add_card_filter_not (s := S) earlier
  have bound := ends.trans (chords.trans (Nat.mul_le_mul_left D.card card_image_le))
  rw [← sq] at bound
  omega

/-- A uniform estimate for arbitrary coordinate sets whose short index gaps
take values in D. Indices may skip positions in the ambient ordered set. -/
theorem ellipsoid_short_gap_bound {X D : Finset ℝ} {n k : ℕ} (hk : 0 < k)
    (idx : ℝ → ℕ) (hin : ∀ x ∈ X, idx x < n) (mono : StrictMonoOn idx (X : Set ℝ))
    (gap : ∀ x ∈ X, ∀ y ∈ X, x ≤ y → idx y - idx x < k → y-x ∈ D) :
    (ellipsoidTriples X).card ≤ X.card * (2*n/k + 1 + D.card^2) := by
  rw [mul_comm]
  apply card_le_mul_card_image_of_maps_to (f := fun p : (ℝ × ℝ) × ℝ => p.1.1)
  · intro p hp
    exact (mem_product.mp (mem_product.mp (mem_filter.mp hp).1).1).1
  intro a _
  let S := (X ×ˢ X).filter fun p => p.1 < p.2 ∧ OnArc a p.1 p.2
  apply le_trans _ (slice_short_gap_bound hk idx hin mono gap S (by
    intro p hp
    obtain ⟨pair,bc,arc⟩ := mem_filter.mp hp
    exact ⟨(mem_product.mp pair).1,(mem_product.mp pair).2,bc,arc⟩))
  apply card_le_card_of_injOn (fun p : (ℝ × ℝ) × ℝ => (p.1.2,p.2))
  · rintro ⟨⟨b,c⟩,d⟩ hp
    have triple : ((b,c),d) ∈ ellipsoidTriples X := (mem_filter.mp hp).1
    have hb : b = a := (mem_filter.mp hp).2
    subst a
    obtain ⟨pair,_,cd,de,_,eqn⟩ := mem_filter.mp triple
    exact mem_filter.mpr ⟨mem_product.mpr ⟨(mem_product.mp (mem_product.mp pair).1).2,
      (mem_product.mp pair).2⟩,cd,de,eqn⟩
  · rintro ⟨⟨b,c⟩,d⟩ hp ⟨⟨u,v⟩,w⟩ hq eq
    have hb : b = a := (mem_filter.mp hp).2
    have hu : u = a := (mem_filter.mp hq).2
    obtain ⟨rfl,rfl⟩ := Prod.mk.inj eq
    simp [hb,hu]

/-- Distinct nonnegative differences between entries less than k positions
apart in the increasing enumeration of X. -/
noncomputable def shortGaps (X : Finset ℝ) (k : ℕ) : Finset ℝ :=
  let rank (x : ℝ) := (X.filter (· < x)).card
  ((X ×ˢ X).filter fun (x,y) => x ≤ y ∧ rank y - rank x < k).image fun (x,y) => y-x

/-- A set producing at least |X|²/m ellipsoid triples must already exhibit
at least √(|X|/(4m)) distinct differences at index distance below 4m. -/
theorem many_short_gaps {X : Finset ℝ} {m : ℕ} (hm : 0 < m) (large : 4*m ≤ X.card)
    (dense : X.card^2 ≤ m*(ellipsoidTriples X).card) :
    X.card ≤ 4*m*(shortGaps X (4*m)).card^2 := by
  let rank (x : ℝ) := (X.filter (· < x)).card
  have inside (x) (hx : x ∈ X) : rank x < X.card :=
    card_lt_card (filter_ssubset.mpr ⟨x,hx,lt_irrefl x⟩)
  have mono : StrictMonoOn rank (X : Set ℝ) := by
    intro x hx y _ xy
    apply card_lt_card
    apply (ssubset_iff_of_subset (monotone_filter_right X (fun z _ zx => zx.trans xy))).mpr
    exact ⟨x, mem_filter.mpr ⟨hx,xy⟩, by simp⟩
  let D := shortGaps X (4*m)
  have count := ellipsoid_short_gap_bound (D := D) (by omega : 0 < 4*m) rank inside mono
    (fun x hx y hy le near => mem_image.mpr
      ⟨(x,y),mem_filter.mpr ⟨mem_product.mpr ⟨hx,hy⟩,le,near⟩,rfl⟩)
  let bins := 2*X.card/(4*m)
  have scaled : X.card ≤ m*(bins+1+D.card^2) := by
    apply Nat.le_of_mul_le_mul_left (c := X.card) _ (by omega)
    calc
      X.card * X.card = X.card^2 := by ring
      _ ≤ m*(ellipsoidTriples X).card := dense
      _ ≤ _ := (Nat.mul_le_mul_left m count).trans_eq (by dsimp [bins]; ring)
  have budget : bins*(4*m) ≤ 2*X.card := Nat.div_mul_le_self _ _
  change X.card ≤ 4*m*D.card^2
  nlinarith only [scaled, budget, large]

/-- If each consecutive gap in an increasing sequence lies in G, a short
difference is determined by how many times each gap occurs. Each count is
less than k, giving at most k^|G| distinct short differences. -/
theorem ellipsoid_few_gap_bound {X G : Finset ℝ} {n k : ℕ} (hk : 0 < k)
    (g : ℕ → ℝ) (inc : StrictMono g) (cover : X ⊆ (range n).image g)
    (step_mem : ∀ i, i+1 < n → g (i+1) - g i ∈ G) :
    (ellipsoidTriples X).card ≤ X.card * (2*n/k + 1 + (k^G.card)^2) := by
  let idx := Function.invFun g
  have index (i : ℕ) : idx (g i) = i := Function.leftInverse_invFun inc.injective i
  have label {x : ℝ} (hx : x ∈ X) : idx x < n ∧ g (idx x) = x := by
    obtain ⟨i,hi,rfl⟩ := mem_image.mp (cover hx)
    rw [index]
    exact ⟨mem_range.mp hi, rfl⟩
  have mono : StrictMonoOn idx (X : Set ℝ) := by
    intro x hx y hy lt
    exact inc.lt_iff_lt.mp (by rwa [(label hx).2, (label hy).2])
  let value (f : G → Fin k) : ℝ := ∑ z : G, (f z).val * z.val
  let D := univ.image value
  have gaps {x y : ℝ} (hx : x ∈ X) (hy : y ∈ X) (xy : x ≤ y)
      (short : idx y - idx x < k) : y-x ∈ D := by
    let I := Ico (idx x) (idx y)
    let gap (i : ℕ) := g (i+1) - g i
    have included (i) (hi : i ∈ I) : gap i ∈ G :=
      step_mem i (lt_of_le_of_lt (Nat.succ_le_of_lt (mem_Ico.mp hi).2) (label hy).1)
    let times (z : ℝ) := (I.filter fun i => gap i = z).card
    have small (z : ℝ) : times z < k :=
      (card_filter_le _ _).trans_lt ((Nat.card_Ico _ _).symm ▸ short)
    let f (z : G) : Fin k := ⟨times z, small z⟩
    refine mem_image.mpr ⟨f,mem_univ _,?_⟩
    calc
      value f = ∑ z ∈ G, (times z : ℝ) * z := G.sum_coe_sort fun z => (times z : ℝ) * z
      _ = ∑ i ∈ I, gap i := by
        simpa [times, nsmul_eq_mul] using sum_fiberwise_of_maps_to' included id
      _ = y-x := by
        rw [sum_Ico_eq_sub _ (mono.monotoneOn hx hy xy)]
        simp only [gap, sum_range_sub, (label hx).2, (label hy).2]
        abel
  have bound := ellipsoid_short_gap_bound hk idx (fun _ hx => (label hx).1) mono
    (fun _ hx _ hy => gaps hx hy)
  have size : D.card ≤ k^G.card := by
    calc
      D.card ≤ (univ : Finset (G → Fin k)).card := card_image_le
      _ = _ := by simp
  exact bound.trans (Nat.mul_le_mul_left X.card (Nat.add_le_add_left (Nat.pow_le_pow_left size 2) _))

/-- With r consecutive gap lengths the count is O(n^(2 - 1/(2r+1))).
The estimate also retains the size of the subset X of the n coordinates. -/
theorem ellipsoid_few_gap_power_bound {X G : Finset ℝ} {n : ℕ} (g : ℕ → ℝ)
    (inc : StrictMono g) (cover : X ⊆ (range n).image g)
    (step_mem : ∀ i, i+1 < n → g (i+1) - g i ∈ G) :
    ((ellipsoidTriples X).card : ℝ) ≤
      6 * X.card * (n : ℝ)^((2*G.card : ℝ)/(2*G.card+1)) := by
  rcases Nat.eq_zero_or_pos n with rfl | hn
  · have : X = ∅ := by simpa using cover
    simp [this, ellipsoidTriples]
  let d := G.card*2
  let u := (n : ℝ)^(((d+1 : ℕ) : ℝ)⁻¹)
  have hu : 1 ≤ u := Real.one_le_rpow (by exact_mod_cast hn) (by positivity)
  have hu0 : 0 < u := by linarith
  have recover : u^(d+1) = n := Real.rpow_inv_natCast_pow (by positivity) (by omega)
  let k := ⌊u⌋₊
  have hk : 1 ≤ k := (Nat.one_le_floor_iff u).mpr hu
  have lower : (k : ℝ) ≤ u := Nat.floor_le hu0.le
  have upper : u ≤ 2*(k : ℝ) := by
    have h : u < (k : ℝ) + 1 := Nat.lt_floor_add_one u
    have h' : (1 : ℝ) ≤ k := by exact_mod_cast hk
    linarith
  have bins : ((2*n/k : ℕ) : ℝ) ≤ 4*u^d := by
    have budget : ((2*n/k : ℕ) : ℝ)*k ≤ 2*n := by exact_mod_cast Nat.div_mul_le_self (2*n) k
    apply le_of_mul_le_mul_right (a := u) _ hu0
    calc
      _ ≤ ((2*n/k : ℕ) : ℝ) * (2*k) := mul_le_mul_of_nonneg_left upper (by positivity)
      _ ≤ 4*n := by linarith only [budget]
      _ = 4*u^d*u := by rw [← recover, pow_succ]; ring
  have power : u^d = (n : ℝ)^((2*G.card : ℝ)/(2*G.card+1)) := by
    dsimp only [u]
    rw [← Real.rpow_mul_natCast (by positivity)]
    congr 1
    dsimp [d]
    push_cast
    ring
  have count := ellipsoid_few_gap_bound hk g inc cover step_mem
  rw [← pow_mul] at count
  have total : ((ellipsoidTriples X).card : ℝ) ≤
      X.card * (((2*n/k : ℕ) : ℝ) + 1 + (k : ℝ)^d) := by exact_mod_cast count
  calc
    _ ≤ _ := total
    _ ≤ X.card * (6*u^d) := by
      apply mul_le_mul_of_nonneg_left _ (by positivity)
      linarith only [bins, one_le_pow₀ hu (n := d), pow_le_pow_left₀ (by positivity) lower d]
    _ = _ := by rw [power]; ring

/-- On any subset of an n-term arithmetic progression the count is at most
6 |X| n^(2/3), uniformly in the origin and the positive step. -/
theorem ellipsoid_progression_bound (X : Finset ℝ) (n : ℕ) (origin step : ℝ)
    (hs : 0 < step)
    (cover : X ⊆ (range n).image (fun i : ℕ => origin + step*i)) :
    ((ellipsoidTriples X).card : ℝ) ≤ 6 * X.card * (n : ℝ)^(2/3 : ℝ) := by
  have count := ellipsoid_few_gap_power_bound (G := {step}) _ (by
    intro i j hij
    change origin + step*i < origin + step*j
    gcongr) cover (by intro i _; simp [mul_add])
  norm_num at count ⊢
  exact count

/-- The epsilon bound is uniform over all n-term progressions and their subsets. -/
theorem ellipsoid_progression_little_o (ε : ℝ) (hε : 0 < ε) :
    ∃ N : ℕ, ∀ n ≥ N, ∀ (X : Finset ℝ) (origin step : ℝ), 0 < step →
      X ⊆ (range n).image (fun i : ℕ => origin + step*i) →
      ((ellipsoidTriples X).card : ℝ) ≤ ε * (n : ℝ)^2 := by
  have grows := (tendsto_rpow_atTop (by norm_num : 0 < (1/3 : ℝ))).comp
    (tendsto_natCast_atTop_atTop (R := ℝ))
  obtain ⟨N,threshold⟩ := Filter.eventually_atTop.mp (grows.eventually_ge_atTop (6/ε))
  refine ⟨N, ?_⟩
  intro n hn X origin step hs cover
  have size : X.card ≤ n := (card_le_card cover).trans (card_image_le.trans_eq (card_range n))
  have scale : 6 ≤ ε * (n : ℝ)^(1/3 : ℝ) := by
    simpa [mul_comm] using (div_le_iff₀ hε).mp (threshold n hn)
  have powers : (n : ℝ)^(1/3 : ℝ) * (n : ℝ)^(2/3 : ℝ) = n := by
    rw [← Real.rpow_add_of_nonneg (by positivity) (by norm_num) (by norm_num)]
    norm_num
  calc
    _ ≤ _ := ellipsoid_progression_bound X n origin step hs cover
    _ ≤ (ε * (n : ℝ)^(1/3 : ℝ)) * n * (n : ℝ)^(2/3 : ℝ) :=
      mul_le_mul_of_nonneg_right (mul_le_mul scale (Nat.cast_le.mpr size)
        (by positivity) (by positivity)) (by positivity)
    _ = _ := by linear_combination (ε * (n : ℝ)) * powers

end Erdos101Ellipsoid
