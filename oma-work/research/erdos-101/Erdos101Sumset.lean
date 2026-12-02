import Erdos101Ellipsoid

namespace Erdos101Ellipsoid

open Finset
open scoped Classical Pointwise

/-- Averaging ranks over translates in X+X gives a short-gap bound that
depends only on the sizes of X and its sumset. -/
theorem ellipsoid_sumset_scale_bound (X : Finset ℝ) {k : ℕ} (hk : 0 < k) :
    (ellipsoidTriples X).card ≤ X.card *
      (2*(X+X).card/k + 1 + (4*k*(X+X).card/X.card)^2) := by
  rcases X.eq_empty_or_nonempty with rfl | nonempty
  · simp [ellipsoidTriples]
  have hn := card_pos.mpr nonempty
  let Y := X+X
  let rank (y : ℝ) := (Y.filter (· < y)).card
  have mono : StrictMonoOn rank (Y : Set ℝ) := by
    intro x hx y _ xy
    apply card_lt_card
    apply (ssubset_iff_of_subset (monotone_filter_right Y (fun z _ zx => zx.trans xy))).mpr
    exact ⟨x, mem_filter.mpr ⟨hx,xy⟩, by simp⟩
  have shift {x z : ℝ} (hx : x ∈ X) (hz : z ∈ X) : x+z ∈ Y := add_mem_add hx hz
  let idx (x : ℝ) := ∑ z ∈ X, rank (x+z)
  have inc : StrictMonoOn idx (X : Set ℝ) := by
    intro x hx y hy xy
    exact sum_lt_sum_of_nonempty nonempty fun z hz =>
      mono (shift hx hz) (shift hy hz) (by linarith)
  have inside (x) (hx : x ∈ X) : idx x < Y.card*X.card := by
    calc
      idx x < ∑ _z ∈ X, Y.card := sum_lt_sum_of_nonempty nonempty fun z hz =>
        (show rank (x+z) < Y.card from
          card_lt_card (filter_ssubset.mpr ⟨x+z, shift hx hz, lt_irrefl _⟩))
      _ = Y.card*X.card := by simp [mul_comm]
  let E := (Y ×ˢ Y).filter fun (p,q) => p ≤ q ∧ rank q - rank p < 2*k
  have edges : E.card ≤ Y.card * (2*k) := by
    rw [← card_range (2*k), ← card_product]
    apply card_le_card_of_injOn (fun p : ℝ × ℝ => (p.1,rank p.2 - rank p.1))
    · rintro ⟨p,q⟩ hp
      obtain ⟨pq,_,short⟩ := mem_filter.mp hp
      exact mem_product.mpr ⟨(mem_product.mp pq).1, mem_range.mpr short⟩
    · rintro ⟨p,q⟩ hp ⟨u,v⟩ hv eq
      obtain ⟨rfl, eq⟩ := Prod.mk.inj eq
      obtain ⟨pq,hpq,_⟩ := mem_filter.mp hp
      obtain ⟨pv,hpv,_⟩ := mem_filter.mp hv
      obtain ⟨pm,qm⟩ := mem_product.mp pq
      have vm := (mem_product.mp pv).2
      have hq : rank p ≤ rank q := mono.monotoneOn pm qm hpq
      have hv' : rank p ≤ rank v := mono.monotoneOn pm vm hpv
      change rank q - rank p = rank v - rank p at eq
      exact Prod.ext rfl (mono.injOn qm vm (show rank q = rank v by omega))
  let diff (p : ℝ × ℝ) := p.2-p.1
  let freq (d : ℝ) := (E.filter fun p => diff p = d).card
  let D := (X-X).filter fun d => X.card ≤ 2*freq d
  have available (x) (hx : x ∈ X) (y) (hy : y ∈ X) (xy : x ≤ y)
      (short : idx y - idx x < k*X.card) : y-x ∈ D := by
    let jump (z : ℝ) := rank (y+z) - rank (x+z)
    have budget : ∑ z ∈ X, jump z < k*X.card := by
      dsimp [jump]
      rw [sum_tsub_distrib X (fun z hz => mono.monotoneOn (shift hx hz) (shift hy hz)
        (by linarith))]
      exact short
    let good := X.filter fun z => jump z < 2*k
    let bad := X.filter fun z => ¬ jump z < 2*k
    have cost : bad.card*(2*k) ≤ ∑ z ∈ X, jump z := calc
      _ = ∑ _z ∈ bad, 2*k := by simp
      _ ≤ ∑ z ∈ bad, jump z := sum_le_sum fun _ hz => le_of_not_gt (mem_filter.mp hz).2
      _ ≤ _ := sum_le_sum_of_subset_of_nonneg (filter_subset _ _) (by intros; positivity)
    have few : 2*bad.card < X.card := Nat.lt_of_mul_lt_mul_right
      (show (2*bad.card)*k < X.card*k by nlinarith only [cost,budget])
    have split : good.card+bad.card = X.card := card_filter_add_card_filter_not _
    have copies : good.card ≤ freq (y-x) := by
      apply card_le_card_of_injOn (fun z : ℝ => (x+z,y+z))
      · intro z hz
        obtain ⟨hz,small⟩ := mem_filter.mp hz
        refine mem_filter.mpr ⟨mem_filter.mpr ⟨mem_product.mpr ⟨shift hx hz,shift hy hz⟩,
          by linarith,small⟩,?_⟩
        dsimp [diff]
        ring
      · exact fun _ _ _ _ eq => add_left_cancel (Prod.mk.inj eq).1
    exact mem_filter.mpr ⟨sub_mem_sub hy hx,by omega⟩
  have mass : X.card*D.card ≤ 4*k*Y.card := calc
    _ = ∑ _d ∈ D, X.card := by simp [mul_comm]
    _ ≤ ∑ d ∈ D, 2*freq d := sum_le_sum fun _ hd => (mem_filter.mp hd).2
    _ = 2 * (E.filter fun p => diff p ∈ D).card := by
      rw [← mul_sum, ← sum_card_fiberwise_eq_card_filter E D diff]
    _ ≤ 2 * (Y.card*(2*k)) := Nat.mul_le_mul_left _ ((card_filter_le _ _).trans edges)
    _ = _ := by ring
  have size : D.card ≤ 4*k*Y.card/X.card :=
    (Nat.le_div_iff_mul_le hn).mpr (by simpa [mul_comm D.card] using mass)
  have count := ellipsoid_short_gap_bound (Nat.mul_pos hk hn) idx inside inc available
  rw [← Nat.mul_assoc, Nat.mul_div_mul_right _ _ hn] at count
  exact count.trans (Nat.mul_le_mul_left _ (Nat.add_le_add_left (Nat.pow_le_pow_left size 2) _))

/-- Cubing clears the fractional powers in the estimate
21 |X|^(1/3) |X+X|^(4/3). -/
theorem ellipsoid_sumset_bound (X : Finset ℝ) :
    (ellipsoidTriples X).card^3 ≤ 21^3 * X.card * (X+X).card^4 := by
  rcases X.eq_empty_or_nonempty with rfl | nonempty
  · simp [ellipsoidTriples]
  let n : ℝ := X.card
  let s : ℝ := (X+X).card
  have hn : 0 < n := by dsimp [n]; exact_mod_cast card_pos.mpr nonempty
  have ns : n ≤ s := by dsimp [n,s]; exact_mod_cast card_le_card_add_right (s := X) nonempty
  have hs := hn.trans_le ns
  have upper : s ≤ n^2 := by
    dsimp [s,n]
    exact_mod_cast (show (X+X).card ≤ X.card^2 by simpa [sq] using (card_add_le (s := X) (t := X)))
  let u := (n^2/s)^(((3 : ℕ) : ℝ)⁻¹)
  have hu : 1 ≤ u := Real.one_le_rpow ((one_le_div hs).mpr upper) (by positivity)
  have hu0 : 0 < u := by linarith
  have root : u^3*s = n^2 := by
    rw [show u^3 = n^2/s from Real.rpow_inv_natCast_pow (by positivity) (by decide)]
    exact div_mul_cancel₀ _ hs.ne'
  have us : u ≤ s := by
    have h : u^3 ≤ n := le_of_mul_le_mul_right (a := s)
      (by rw [root, sq]; exact mul_le_mul_of_nonneg_left ns hn.le) hs
    calc
      u = u^1 := (pow_one _).symm
      _ ≤ u^3 := pow_le_pow_right₀ hu (by decide)
      _ ≤ s := h.trans ns
  let k := ⌊u⌋₊
  have hk : 1 ≤ k := (Nat.one_le_floor_iff u).mpr hu
  have ku : (k : ℝ) ≤ u := Nat.floor_le hu0.le
  have uk : u ≤ 2*(k : ℝ) := by
    have := Nat.lt_floor_add_one u
    have : (1 : ℝ) ≤ k := by exact_mod_cast hk
    dsimp [k] at *
    linarith
  let bins : ℝ := (2*(X+X).card/k : ℕ)
  let gaps : ℝ := (4*k*(X+X).card/X.card : ℕ)
  have b : bins * u ≤ 4*s := by
    have h : bins*k ≤ 2*s := by
      dsimp only [bins,s]
      exact_mod_cast Nat.div_mul_le_self (2*(X+X).card) k
    calc
      _ ≤ bins*(2*k) := mul_le_mul_of_nonneg_left uk (by positivity)
      _ ≤ _ := by linarith only [h]
  have g : gaps^2*u ≤ 16*s := by
    have h : gaps*n ≤ 4*(k : ℝ)*s := by
      dsimp only [gaps,n,s]
      exact_mod_cast Nat.div_mul_le_self (4*k*(X+X).card) X.card
    have enlarged : gaps*n ≤ 4*u*s :=
      h.trans (mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_left ku (by norm_num)) hs.le)
    apply le_of_mul_le_mul_right (a := u^2*s) _ (by positivity)
    calc
      _ = (gaps*n)^2 := by rw [mul_pow, ← root]; ring
      _ ≤ (4*u*s)^2 := pow_le_pow_left₀ (by positivity) enlarged _
      _ = _ := by ring
  let T : ℝ := (ellipsoidTriples X).card
  have count : T ≤ n*(bins+1+gaps^2) := by
    dsimp only [T,n,bins,gaps]
    exact_mod_cast ellipsoid_sumset_scale_bound X hk
  have scaled : T*u ≤ n*(21*s) := calc
    _ ≤ (n*(bins+1+gaps^2))*u := mul_le_mul_of_nonneg_right count hu0.le
    _ = n*(bins*u+u+gaps^2*u) := by ring
    _ ≤ _ := mul_le_mul_of_nonneg_left (by linarith only [b,us,g]) hn.le
  have cube : T^3 ≤ 21^3*n*s^4 := by
    apply le_of_mul_le_mul_right (a := n^2) _ (by positivity)
    calc
      _ = (T*u)^3*s := by rw [← root]; ring
      _ ≤ (n*(21*s))^3*s := mul_le_mul_of_nonneg_right (pow_le_pow_left₀ (by positivity) scaled _) hs.le
      _ = _ := by ring
  dsimp only [T,n,s] at cube
  exact_mod_cast cube

end Erdos101Ellipsoid
