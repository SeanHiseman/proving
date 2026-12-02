import Mathlib

/-!
Scratch check of the planned reduction `Erdos504.erdos_504.variants.sendov.R1.H1.R1`.

The real file imports `OMAReductions.R_Erdos504_erdos_504_variants_sendov_R1` and targets its `H1`. Here
that target is restated inline as `Target`, so the file compiles against Mathlib alone.

* `H1` (geometric): a planar set with all angles below `(1 - 1/n)π` admits a "discrete direction" labelling
  of its pairs, with labels in `[0, 2n-2]`. The labelling satisfies betweenness, a middle gap of at least 2,
  and the twist condition. It comes from the H2 crossing-graph potential with `M = 2n - 1`.
* `H2` (combinatorial): such a labelling on `N` points forces `N ≤ 2^(n-1) + 2^(n-3)`.
-/

namespace ReductionDraft

open Real

/-- The target: hypothesis `H1` of the merged reduction `Erdos504.erdos_504.variants.sendov.R1`. -/
def Target : Prop :=
  ∀ {n : ℕ}, 3 ≤ n → ∀ (S : Finset ℂ), 2 ^ (n - 1) + 2 ^ (n - 3) < S.card →
    ∃ x ∈ S, ∃ z ∈ S, ∃ y ∈ S, x ≠ z ∧ y ≠ z ∧ x ≠ y ∧
      (1 - 1 / (n : ℝ)) * π ≤ EuclideanGeometry.angle x z y

def H1 : Prop :=
  ∀ {n : ℕ}, 3 ≤ n → ∀ (S : Finset ℂ),
    (∀ x ∈ S, ∀ z ∈ S, ∀ y ∈ S, x ≠ z → y ≠ z → x ≠ y →
      EuclideanGeometry.angle x z y < (1 - 1 / (n : ℝ)) * π) →
    ∃ t : ℕ → ℕ → ℕ,
      (∀ i j, i < j → j < S.card → t i j < 2 * n - 1) ∧
      (∀ i j k, i < j → j < k → k < S.card →
        min (t i j) (t j k) ≤ t i k ∧ t i k ≤ max (t i j) (t j k) ∧
        (t i j + 2 ≤ t j k ∨ t j k + 2 ≤ t i j) ∧
        ¬ (((t i j = 0 ∧ t j k = 2 * n - 2) ∨ (t i j = 2 * n - 2 ∧ t j k = 0)) ∧
           (t i k = 0 ∨ t i k = 2 * n - 2)))

def H2 : Prop :=
  ∀ {n : ℕ}, 3 ≤ n → ∀ (N : ℕ) (t : ℕ → ℕ → ℕ),
    (∀ i j, i < j → j < N → t i j < 2 * n - 1) →
    (∀ i j k, i < j → j < k → k < N →
      min (t i j) (t j k) ≤ t i k ∧ t i k ≤ max (t i j) (t j k) ∧
      (t i j + 2 ≤ t j k ∨ t j k + 2 ≤ t i j) ∧
      ¬ (((t i j = 0 ∧ t j k = 2 * n - 2) ∨ (t i j = 2 * n - 2 ∧ t j k = 0)) ∧
         (t i k = 0 ∨ t i k = 2 * n - 2))) →
    N ≤ 2 ^ (n - 1) + 2 ^ (n - 3)

theorem main : H1 → H2 → Target := by
  intro h1 h2 n hn S hcard
  by_contra hcon
  push_neg at hcon
  have hang : ∀ x ∈ S, ∀ z ∈ S, ∀ y ∈ S, x ≠ z → y ≠ z → x ≠ y →
      EuclideanGeometry.angle x z y < (1 - 1 / (n : ℝ)) * π :=
    fun x hx z hz y hy hxz hyz hxy => hcon x hx z hz y hy hxz hyz hxy
  obtain ⟨t, ht1, ht2⟩ := h1 hn S hang
  have hle := h2 hn S.card t ht1 ht2
  omega

end ReductionDraft
