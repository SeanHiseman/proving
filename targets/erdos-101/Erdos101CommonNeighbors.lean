import OMAReductions.R_Erdos101_erdos_101_R1
import Mathlib.Combinatorics.SimpleGraph.Triangle.Removal
import Mathlib.Combinatorics.SimpleGraph.Triangle.Tripartite

/-! Common neighbors of prescribed pairs on four-point lines. The three
roles in the triangle-removal argument are separate copies of the point set.
Consequently the first side of each counted triangle is one of the chosen
pairs, even when the choice varies from line to line. -/

namespace Erdos101CommonNeighbors

open Finset EuclideanGeometry SimpleGraph TripartiteFromTriangles
open OMA.R_Erdos101_erdos_101_R1
open scoped Classical

/-- Centers off the given line whose two joining lines belong to the
specified family of four-point lines. -/
noncomputable def centers (S : Finset ℝ²) (F : Finset (AffineSubspace ℝ ℝ²))
    (L : AffineSubspace ℝ ℝ²) (a b : ℝ²) : Finset ℝ² :=
  S.filter fun z => z ∉ L ∧ line[ℝ,a,z] ∈ F ∧ line[ℝ,b,z] ∈ F

/-- A triangle-removal bound for the sum over the prescribed pairs.
The term four per line covers all possible collinear triples. -/
theorem center_mass (S : Finset ℝ²) (F : Finset (AffineSubspace ℝ ℝ²))
    (rich : ∀ L ∈ F, L ∈ linesWithPointsFor 4 (S : Set ℝ²))
    (a b : F → S) (ends : ∀ i, (a i : ℝ²) ∈ i.val ∧ (b i : ℝ²) ∈ i.val ∧ a i ≠ b i)
    {δ : ℝ} (hδ : 0 < δ) (dense : δ * (S.card : ℝ)^2 ≤ F.card) :
    triangleRemovalBound (δ / 9) * (S.card : ℝ)^3 ≤
      ∑ i ∈ F.attach, ((centers S F i.val (a i) (b i)).card + 4 : ℝ) := by
  have third (i : F) : ∃ z : S, (z : ℝ²) ∈ i.val ∧ a i ≠ z ∧ b i ≠ z := by
    have four := four_points (rich _ i.property)
    obtain ⟨q,hq,avoid⟩ := exists_mem_notMem_of_card_lt_card
      (s := {(a i : ℝ²),(b i : ℝ²)}) (t := S.filter (· ∈ i.val))
      (by rw [four]; exact lt_of_le_of_lt (Finset.card_le_two) (by decide))
    obtain ⟨hs,hl⟩ := mem_filter.mp hq
    exact ⟨⟨q,hs⟩,hl,fun eq => avoid (mem_insert.mpr (Or.inl (congrArg Subtype.val eq).symm)),
      fun eq => avoid (mem_insert.mpr (Or.inr (mem_singleton.mpr (congrArg Subtype.val eq).symm)))⟩
  choose c hc using third
  let T : Finset (S × S × S) := F.attach.image fun i => (a i,b i,c i)
  have memT {x y z : S} : (x,y,z) ∈ T ↔ ∃ i, a i=x ∧ b i=y ∧ c i=z := by
    simp [T,Prod.ext_iff]
  have ab (i : F) : line[ℝ,(a i : ℝ²),(b i : ℝ²)] = i.val :=
    line_through (rich _ i.property) (ends i).1 (ends i).2.1 (Subtype.coe_ne_coe.mpr (ends i).2.2)
  have ac (i : F) : line[ℝ,(a i : ℝ²),(c i : ℝ²)] = i.val :=
    line_through (rich _ i.property) (ends i).1 (hc i).1 (Subtype.coe_ne_coe.mpr (hc i).2.1)
  have bc (i : F) : line[ℝ,(b i : ℝ²),(c i : ℝ²)] = i.val :=
    line_through (rich _ i.property) (ends i).2.1 (hc i).1 (Subtype.coe_ne_coe.mpr (hc i).2.2)
  have : ExplicitDisjoint T := by
    constructor
    · intro x y z x' h h'
      obtain ⟨i,rfl,rfl,rfl⟩ := memT.mp h
      obtain ⟨j,hx,hy,hz⟩ := memT.mp h'
      have eq : j=i := Subtype.ext (by rw [← bc j,← bc i,hy,hz])
      exact eq ▸ hx
    · intro x y z y' h h'
      obtain ⟨i,rfl,rfl,rfl⟩ := memT.mp h
      obtain ⟨j,hx,hy,hz⟩ := memT.mp h'
      have eq : j=i := Subtype.ext (by rw [← ac j,← ac i,hx,hz])
      exact eq ▸ hy
    · intro x y z z' h h'
      obtain ⟨i,rfl,rfl,rfl⟩ := memT.mp h
      obtain ⟨j,hx,hy,hz⟩ := memT.mp h'
      have eq : j=i := Subtype.ext (by rw [← ab j,← ab i,hx,hy])
      exact eq ▸ hz
  have size : T.card = F.card := by
    dsimp [T]
    rw [card_image_of_injective,card_attach]
    intro i j eq
    have hx := congrArg (fun t : S × S × S => t.1) eq
    have hy := congrArg (fun t : S × S × S => t.2.1) eq
    change a i = a j at hx
    change b i = b j at hy
    apply Subtype.ext
    rw [← ab i,← ab j,hx,hy]
  have removal := (farFromTriangleFree (t := T) (ε := δ/9) (by
    simp only [Fintype.card_coe,size]
    push_cast
    linarith only [dense])).le_card_cliqueFinset
  let allowed (i : F) := S.attach.filter fun z : S =>
    (z : ℝ²) ∈ i.val ∨ (z : ℝ²) ∈ centers S F i.val (a i) (b i)
  let D := F.attach.sigma allowed
  have cover : ((graph T).cliqueFinset 3).card ≤ D.card := by
    apply card_le_card_of_surjOn (fun p : (i : F) × S => toTriangle (a p.1,b p.1,p.2))
    intro s hs
    obtain ⟨u,v,w, huv,huw,hvw,rfl⟩ := SimpleGraph.is3Clique_iff.mp (mem_cliqueFinset_iff.mp hs)
    obtain ⟨x,y,z,he,hxy,hxz,hyz⟩ := graph_triple huv huw hvw
    obtain ⟨_,h⟩ := Graph.in₀₁_iff.mp hxy
    obtain ⟨i,rfl,rfl,_⟩ := memT.mp h
    obtain ⟨_,h⟩ := Graph.in₀₂_iff.mp hxz
    obtain ⟨j,hx,_,hj⟩ := memT.mp h
    obtain ⟨_,h⟩ := Graph.in₁₂_iff.mp hyz
    obtain ⟨k,_,hy,hk⟩ := memT.mp h
    refine ⟨⟨i,z⟩,mem_sigma.mpr ⟨mem_attach ..,mem_filter.mpr ⟨mem_attach ..,?_⟩⟩,?_⟩
    swap
    · convert! he using 1
      ext
      simp
    by_cases on : (z : ℝ²) ∈ i.val
    · exact Or.inl on
    · exact Or.inr (mem_filter.mpr ⟨z.property,on,by rw [← hx,← hj,ac]; exact j.property,
        by rw [← hy,← hk,bc]; exact k.property⟩)
  have bound (i : F) : (allowed i).card ≤ (centers S F i.val (a i) (b i)).card + 4 := by
    calc
      _ ≤ ((centers S F i.val (a i) (b i)) ∪ (S.filter (· ∈ i.val))).card := by
        apply card_le_card_of_injOn Subtype.val _ Subtype.val_injective.injOn
        intro z hz
        rcases (mem_filter.mp hz).2 with on | joins
        · exact mem_union_right _ (mem_filter.mpr ⟨z.property,on⟩)
        · exact mem_union_left _ joins
      _ ≤ _ := (card_union_le _ _).trans (by rw [four_points (rich _ i.property)])
  have total : D.card ≤ ∑ i ∈ F.attach, ((centers S F i.val (a i) (b i)).card + 4) :=
    (card_sigma ..).le.trans (sum_le_sum (fun i _ => bound i))
  have lift : (((graph T).cliqueFinset 3).card : ℝ) ≤
      ∑ i ∈ F.attach, ((centers S F i.val (a i) (b i)).card + 4 : ℝ) := by
    exact_mod_cast cover.trans total
  simp only [Fintype.card_sum,Fintype.card_coe,Nat.cast_add] at removal
  have nonneg := mul_nonneg (triangleRemovalBound_pos (by positivity : 0 < δ/9)).le
    (pow_nonneg (Nat.cast_nonneg S.card) 3)
  linarith only [removal,lift,nonneg]

/-- Apart from fewer than ε n² lines, every pair on a line has at least κ n
common centers off the line. Both joins must lie in the original family F.
The bound is uniform over all choices of F and all six pairs per line. -/
theorem few_exceptional_lines (ε : ℝ) (hε : 0 < ε) :
    ∃ κ : ℝ, 0 < κ ∧ ∃ N : ℕ, ∀ (S : Finset ℝ²) (F : Finset (AffineSubspace ℝ ℝ²)),
      N ≤ S.card → (∀ L ∈ F, L ∈ linesWithPointsFor 4 (S : Set ℝ²)) →
      ((F.filter fun L => ∃ a b : S, (a : ℝ²) ∈ L ∧ (b : ℝ²) ∈ L ∧ a ≠ b ∧
        ((centers S F L a b).card : ℝ) < κ*S.card).card : ℝ) < ε*(S.card : ℝ)^2 := by
  let r := triangleRemovalBound (ε/9)
  have hr : 0 < r := triangleRemovalBound_pos (by positivity)
  refine ⟨r/2,by positivity,⌈12/r⌉₊ + 1,?_⟩
  intro S F large rich
  let n : ℝ := S.card
  have threshold : 12/r ≤ n := (Nat.le_ceil _).trans (Nat.cast_le.mpr
    (show ⌈12/r⌉₊ ≤ S.card by omega))
  have room : 12 ≤ n*r := (div_le_iff₀ hr).mp threshold
  have hn : 0 < n := by
    dsimp [n]
    exact_mod_cast (show 0 < S.card by omega)
  let G := F.filter fun L => ∃ a b : S, (a : ℝ²) ∈ L ∧ (b : ℝ²) ∈ L ∧ a ≠ b ∧
    ((centers S F L a b).card : ℝ) < r/2*n
  change (G.card : ℝ) < ε*n^2
  by_contra! dense
  have sub : G ⊆ F := filter_subset _ _
  have hG (L) (hL : L ∈ G) := rich L (sub hL)
  choose a b hab using fun i : G => (mem_filter.mp i.property).2
  have mass := center_mass S G hG a b
    (fun i => ⟨(hab i).1,(hab i).2.1,(hab i).2.2.1⟩) hε dense
  have per (i : G) : ((centers S G i.val (a i) (b i)).card : ℝ) + 4 ≤ r/2*n+4 := by
    have incl : centers S G i.val (a i) (b i) ⊆ centers S F i.val (a i) (b i) := by
      intro z hz
      obtain ⟨mem,off,p,q⟩ := mem_filter.mp hz
      exact mem_filter.mpr ⟨mem,off,sub p,sub q⟩
    gcongr
    exact (Nat.cast_le.mpr (card_le_card incl)).trans (hab i).2.2.2.le
  have gsize : (G.card : ℝ) ≤ n^2 := by
    have pair := pair_bound hG
    have upper := Nat.mul_le_mul_left S.card (Nat.sub_le S.card 1)
    dsimp [n]
    exact_mod_cast (show G.card ≤ S.card^2 by rw [sq]; omega)
  have impossible : r*n^3 ≤ n^2*(r/2*n+4) := calc
    _ ≤ _ := mass
    _ ≤ ∑ _i ∈ G.attach, (r/2*n+4) := sum_le_sum (fun i _ => per i)
    _ = (G.card : ℝ)*(r/2*n+4) := by simp; ring
    _ ≤ _ := mul_le_mul_of_nonneg_right gsize (by positivity)
  have strict : n^2*(r/2*n+4) < n^2*(r*n) :=
    mul_lt_mul_of_pos_left (by linarith only [room]) (by positivity)
  nlinarith only [strict,impossible]

/-- Choose distinct centers for a list of requirements by averaging one
column at a time. Removing the earlier centers costs at most k choices. -/
private theorem share {P I : Type*} [DecidableEq P] (S : Finset P) (rows : Finset I)
    (hs : S.Nonempty) (hi : rows.Nonempty) {κ : ℝ} (hκ : 0 < κ) (k : ℕ)
    (D : Fin k → I → Finset P) (sub : ∀ j i, i ∈ rows → D j i ⊆ S)
    (many : ∀ j i, i ∈ rows → κ*S.card ≤ (D j i).card)
    (room : 2*(k : ℝ) ≤ κ*S.card) :
    ∃ z : Fin k ↪ P, ∃ H ⊆ rows, (κ/2)^k * rows.card ≤ H.card ∧
      ∀ i ∈ H, ∀ j, z j ∈ D j i := by
  induction k with
  | zero =>
    exact ⟨⟨Fin.elim0,fun i => i.elim0⟩,rows,by rfl,by simp,fun _ _ j => j.elim0⟩
  | succ k ih =>
    have smaller : 2*(k : ℝ) ≤ κ*S.card := by push_cast at room; linarith
    obtain ⟨z,H,inH,size,keep⟩ := ih (fun j => D j.castSucc)
      (fun j => sub j.castSucc) (fun j => many j.castSucc) smaller
    let used := univ.map z
    have countUsed : used.card = k := by simp [used]
    let r (i : I) (p : P) := p ∈ D (Fin.last k) i \ used
    have budget (i) (mem : i ∈ H) : κ/2*S.card ≤ (S.bipartiteAbove r i).card := by
      have eq : S.bipartiteAbove r i = D (Fin.last k) i \ used := by
        ext p
        exact ⟨fun h => (mem_filter.mp h).2,fun h =>
          mem_filter.mpr ⟨sub _ _ (inH mem) (mem_sdiff.mp h).1,h⟩⟩
      rw [eq]
      have card : ((D (Fin.last k) i).card : ℝ) ≤
          (D (Fin.last k) i \ used).card + (k : ℝ) := by
        exact_mod_cast (show (D (Fin.last k) i).card ≤ _ by
          simpa only [← countUsed] using
            (card_le_card_sdiff_add_card (s := D (Fin.last k) i) (t := used)))
      linarith only [many (Fin.last k) i (inH mem),smaller,card]
    have doubleCount : (∑ i ∈ H, ((S.bipartiteAbove r i).card : ℝ)) =
        ∑ p ∈ S, ((H.bipartiteBelow r p).card : ℝ) := by
      exact_mod_cast sum_card_bipartiteAbove_eq_sum_card_bipartiteBelow r
    have avg : ∑ _p ∈ S, (κ/2*H.card) ≤ ∑ p ∈ S, ((H.bipartiteBelow r p).card : ℝ) := calc
      _ = ∑ _i ∈ H, (κ/2*S.card) := by simp; ring
      _ ≤ _ := (sum_le_sum budget).trans_eq doubleCount
    obtain ⟨p,_,enough⟩ := exists_le_of_sum_le hs avg
    let H' := H.bipartiteBelow r p
    have pos : (0 : ℝ) < H.card :=
      (mul_pos (pow_pos (by positivity : 0 < κ/2) _) (by exact_mod_cast card_pos.mpr hi)).trans_le size
    have fresh : p ∉ Set.range z := by
      obtain ⟨i,hi'⟩ := card_pos.mp (show 0 < H'.card by
        exact_mod_cast (mul_pos (by positivity : 0 < κ/2) pos).trans_le enough)
      exact fun ⟨j,eq⟩ => (mem_sdiff.mp ((mem_filter.mp hi').2)).2
        (mem_map.mpr ⟨j,mem_univ _,eq⟩)
    refine ⟨Fin.Embedding.snoc z fresh,H',(filter_subset _ _).trans inH,?_,?_⟩
    · rw [pow_succ]
      calc
        _ = κ/2*((κ/2)^k*rows.card) := by ring
        _ ≤ _ := (mul_le_mul_of_nonneg_left size (by positivity)).trans enough
    · intro i hit j
      induction j using Fin.lastCases with
      | last => rw [Fin.Embedding.snoc_last]; exact (mem_sdiff.mp (mem_filter.mp hit).2).1
      | cast j => simpa only [Fin.Embedding.snoc_castSucc] using keep i (mem_filter.mp hit).1 j

/-- Prescribe k pairs on every four-point line, in any order, allowing the
choice to vary from line to line. The same k distinct centers serve these
respective pairs on a subfamily of quadratic size. -/
theorem shared_centers (k : ℕ) (δ : ℝ) (hδ : 0 < δ) :
    ∃ η : ℝ, 0 < η ∧ ∃ N : ℕ, ∀ (S : Finset ℝ²) (F : Finset (AffineSubspace ℝ ℝ²)),
      N ≤ S.card → (∀ L ∈ F, L ∈ linesWithPointsFor 4 (S : Set ℝ²)) →
      δ*(S.card : ℝ)^2 ≤ F.card → ∀ a b : Fin k → F → S,
      (∀ j i, (a j i : ℝ²) ∈ i.val ∧ (b j i : ℝ²) ∈ i.val ∧ a j i ≠ b j i) →
      ∃ z : Fin k ↪ ℝ², ∃ H : Finset F, η*(S.card : ℝ)^2 ≤ H.card ∧
        ∀ i ∈ H, ∀ j, z j ∈ centers S F i.val (a j i) (b j i) := by
  obtain ⟨κ,hκ,M,exceptional⟩ := few_exceptional_lines (δ/2) (by positivity)
  refine ⟨(κ/2)^k*(δ/2),by positivity,max M (⌈2*(k : ℝ)/κ⌉₊+1),?_⟩
  intro S F large rich dense a b ends
  let bad (L : AffineSubspace ℝ ℝ²) := ∃ x y : S, (x : ℝ²) ∈ L ∧ (y : ℝ²) ∈ L ∧ x ≠ y ∧
    ((centers S F L x y).card : ℝ) < κ*S.card
  let G := F.attach.filter fun i => ¬ bad i.val
  have split : (F.filter bad).card + G.card = F.card := by
    dsimp [G]
    rw [filter_attach (fun L => ¬bad L) F,card_map,card_attach,card_filter_add_card_filter_not]
  have small := exceptional S F ((le_max_left ..).trans large) rich
  change ((F.filter bad).card : ℝ) < δ/2*(S.card : ℝ)^2 at small
  have eq : ((F.filter bad).card : ℝ) + G.card = F.card := by exact_mod_cast split
  have good : δ/2*(S.card : ℝ)^2 < G.card := by linarith only [small,eq,dense]
  have hn : 0 < S.card := by have := (le_max_right ..).trans large; omega
  have positive : (0 : ℝ) < G.card :=
    (mul_nonneg (by positivity) (sq_nonneg _)).trans_lt good
  let D (j : Fin k) (i : F) := centers S F i.val (a j i) (b j i)
  have choices (j) (i) (hi : i ∈ G) : κ*S.card ≤ (D j i).card := by
    apply le_of_not_gt
    intro low
    exact (mem_filter.mp hi).2 ⟨a j i,b j i,(ends j i).1,(ends j i).2.1,(ends j i).2.2,low⟩
  have room : 2*(k : ℝ) ≤ κ*S.card := by
    rw [mul_comm κ]
    apply (div_le_iff₀ hκ).mp
    exact (Nat.le_ceil _).trans (by exact_mod_cast
      (show ⌈2*(k : ℝ)/κ⌉₊ ≤ S.card by have := (le_max_right ..).trans large; omega))
  obtain ⟨z,H,_,size,kept⟩ := share S G (card_pos.mp hn)
    (card_pos.mp (by exact_mod_cast positive)) hκ k D
    (fun _ _ _ => filter_subset _ _) choices room
  exact ⟨z,H,by rw [mul_assoc]; exact (mul_le_mul_of_nonneg_left good.le (by positivity)).trans size,kept⟩

end Erdos101CommonNeighbors
