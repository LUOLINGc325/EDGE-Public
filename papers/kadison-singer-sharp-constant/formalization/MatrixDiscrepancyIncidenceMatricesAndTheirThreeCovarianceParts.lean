import MatrixDiscrepancyFiniteGroupedRootedTreeForPSDWitnesses
import MatrixDiscrepancyHermitianSpacesAndLoewnerOrder
import Mathlib.Analysis.Matrix.Order
import Mathlib.LinearAlgebra.Matrix.Rank

open Matrix
open scoped BigOperators

namespace AnisotropicBarriers
noncomputable section
local instance (α : Type*) : DecidableEq α := Classical.decEq α

noncomputable instance endpointVerticesFintype (m k h : ℕ) : Fintype (endpointVertices m k h) :=
  Fintype.ofFinite _

/-- A group is specified by its actual parent vertex and its child-group index. -/
abbrev EndpointGroupIndex (m k h : ℕ) :=
  {w : endpointVertices m k h // (endpointTree m k).level w.val < h} × Fin m

 
def endpointIndicator {m k h : ℕ} (g : EndpointGroupIndex m k h) :
    endpointVertices m k h → ℝ :=
  fun x => if x ∈ endpointGroup g.1.val g.1.property g.2 then 1 else 0

/-- Each genuine group contributes one real rank-one matrix. -/
def endpointIncidenceMatrix {m k h : ℕ} (g : EndpointGroupIndex m k h) :
    Matrix (endpointVertices m k h) (endpointVertices m k h) ℝ :=
  Matrix.vecMulVec (endpointIndicator g) (endpointIndicator g)

/-- The full incidence covariance. -/
def endpointIncidenceSum (m k h : ℕ) :
    Matrix (endpointVertices m k h) (endpointVertices m k h) ℝ :=
  ∑ g : EndpointGroupIndex m k h, endpointIncidenceMatrix g

theorem endpointIncidenceMatrix_psd {m k h : ℕ} (g : EndpointGroupIndex m k h) :
    (endpointIncidenceMatrix g).PosSemidef := by
  simpa [endpointIncidenceMatrix] using
    (Matrix.posSemidef_vecMulVec_self_star (endpointIndicator g))

theorem endpointIndicator_dot {m k h : ℕ} (g : EndpointGroupIndex m k h) (hk : 2 ≤ k) :
    endpointIndicator g ⬝ᵥ endpointIndicator g = (k : ℝ) := by
  rw [dotProduct]
  calc
    _ = ∑ x : endpointVertices m k h,
        if x ∈ endpointGroup g.1.val g.1.property g.2 then (1 : ℝ) else 0 := by
      apply Finset.sum_congr rfl
      intro x hx
      by_cases hm : x ∈ endpointGroup g.1.val g.1.property g.2 <;>
        simp [endpointIndicator, hm]
    _ = ((endpointGroup g.1.val g.1.property g.2).card : ℝ) := by
      simp
    _ = (k : ℝ) := by rw [endpointGroup_card _ _ _ hk]

theorem endpointIncidenceMatrix_square {m k h : ℕ} (g : EndpointGroupIndex m k h)
    (hk : 2 ≤ k) : endpointIncidenceMatrix g * endpointIncidenceMatrix g =
      (k : ℝ) • endpointIncidenceMatrix g := by
  simp [endpointIncidenceMatrix, Matrix.vecMulVec_mul_vecMulVec, endpointIndicator_dot g hk]

theorem endpointIncidenceSum_psd (m k h : ℕ) : (endpointIncidenceSum m k h).PosSemidef := by
  apply Matrix.posSemidef_sum
  intro g hg
  exact endpointIncidenceMatrix_psd g

/-- The actual child operator sends each vertex column to its finite children. -/
def endpointChildrenMatrix (m k h : ℕ) :
    Matrix (endpointVertices m k h) (endpointVertices m k h) ℝ :=
  fun x y => if ∃ (hy : (endpointTree m k).level y.val < h)
      (a : Fin m × Fin (k-1)), endpointChild y hy a = x then 1 else 0

/-- Distinct vertices are siblings exactly when they occur below one group parent. -/
def endpointSiblingMatrix (m k h : ℕ) :
    Matrix (endpointVertices m k h) (endpointVertices m k h) ℝ :=
  fun x y => if x ≠ y ∧ ∃ g : EndpointGroupIndex m k h,
      x ≠ g.1.val ∧ y ≠ g.1.val ∧
      x ∈ endpointGroup g.1.val g.1.property g.2 ∧
      y ∈ endpointGroup g.1.val g.1.property g.2 then 1 else 0

/-- Every entry of the incidence sum is the exact number of common groups. -/
theorem endpointIncidenceSum_apply {m k h : ℕ} (x y : endpointVertices m k h) :
    endpointIncidenceSum m k h x y =
      (((Finset.univ : Finset (EndpointGroupIndex m k h)).filter fun g =>
        x ∈ endpointGroup g.1.val g.1.property g.2 ∧
        y ∈ endpointGroup g.1.val g.1.property g.2).card : ℝ) := by
  classical
  simp only [endpointIncidenceSum, Matrix.sum_apply, endpointIncidenceMatrix,
    Matrix.vecMulVec_apply, endpointIndicator]
  rw [Finset.natCast_card_filter]
  apply Finset.sum_congr rfl
  intro g hg
  by_cases hx : x ∈ endpointGroup g.1.val g.1.property g.2 <;>
    by_cases hy : y ∈ endpointGroup g.1.val g.1.property g.2 <;> simp [hx, hy]

variable {m k h : ℕ}

private abbrev groupSet (g : EndpointGroupIndex m k h) := endpointGroup g.1.val g.1.property g.2

private abbrev IsEndpointChild (x y : endpointVertices m k h) :=
  ∃ (hy : (endpointTree m k).level y.val < h) (a : Fin m × Fin (k-1)), endpointChild y hy a = x

private abbrev IsEndpointSibling (x y : endpointVertices m k h) :=
  x ≠ y ∧ ∃ g : EndpointGroupIndex m k h,
    x ≠ g.1.val ∧ y ≠ g.1.val ∧ x ∈ groupSet g ∧ y ∈ groupSet g

private theorem group_parent_mem (g : EndpointGroupIndex m k h) : g.1.val ∈ groupSet g := by
  simp [groupSet, endpointGroup]

private theorem member_child {x : endpointVertices m k h} {g : EndpointGroupIndex m k h}
    (hne : x ≠ g.1.val) (hx : x ∈ groupSet g) :
    ∃ j : Fin (k-1), endpointChild g.1.val g.1.property (g.2,j) = x := by
  simpa [groupSet, endpointGroup, hne] using hx

private theorem child_level {x y : endpointVertices m k h} (hx : IsEndpointChild x y) :
    (endpointTree m k).level x.val = (endpointTree m k).level y.val + 1 := by
  obtain ⟨hy,a,rfl⟩ := hx
  exact treeModel.level_child _ _ _

private theorem member_level {x : endpointVertices m k h} {g : EndpointGroupIndex m k h}
    (hn : x ≠ g.1.val) (hx : x ∈ groupSet g) :
    (endpointTree m k).level x.val = (endpointTree m k).level g.1.val.val + 1 := by
  obtain ⟨j,hj⟩ := member_child hn hx
  exact child_level ⟨g.1.property, (g.2,j), hj⟩

private theorem member_ne_root {x : endpointVertices m k h} {g : EndpointGroupIndex m k h}
    (hn : x ≠ g.1.val) (hx : x ∈ groupSet g) : x ≠ endpointRoot m k h := by
  intro e
  have hl := member_level hn hx
  rw [e] at hl
  change 0 = _+1 at hl
  omega

private theorem deeper_not_parent {x y : endpointVertices m k h}
    (hxy : x ≠ y) (hl : (endpointTree m k).level x.val ≤ (endpointTree m k).level y.val)
    (g : EndpointGroupIndex m k h) (hx : x ∈ groupSet g) : y ≠ g.1.val := by
  intro he
  have hxne : x ≠ g.1.val := he ▸ hxy
  have hh := member_level hxne hx
  rw [← he] at hh
  omega

private theorem common_group_unique {x y : endpointVertices m k h} (hne : x ≠ y)
    (g t : EndpointGroupIndex m k h) (hg : x ∈ groupSet g ∧ y ∈ groupSet g)
    (ht : x ∈ groupSet t ∧ y ∈ groupSet t) : g = t := by
  have ordered (u v : endpointVertices m k h) (huv : u ≠ v)
      (hl : (endpointTree m k).level u.val ≤ (endpointTree m k).level v.val)
      (ha : u ∈ groupSet g ∧ v ∈ groupSet g) (hb : u ∈ groupSet t ∧ v ∈ groupSet t) :
      g = t := by
    have hag := deeper_not_parent huv hl g ha.1
    have hbt := deeper_not_parent huv hl t hb.1
    obtain ⟨_, _, huniq⟩ := endpointParentGroup_unique v (member_ne_root hag ha.2)
    exact (huniq g ⟨hag,ha.2⟩).trans (huniq t ⟨hbt,hb.2⟩).symm
  rcases le_total ((endpointTree m k).level x.val) ((endpointTree m k).level y.val) with hl | hl
  · exact ordered x y hne hl hg ht
  · exact ordered y x hne.symm hl hg.symm ht.symm

private theorem child_has_group {x y : endpointVertices m k h} (hc : IsEndpointChild x y) :
    ∃ g : EndpointGroupIndex m k h, x ∈ groupSet g ∧ y ∈ groupSet g := by
  obtain ⟨hy,⟨i,j⟩,rfl⟩ := hc
  let g : EndpointGroupIndex m k h := (⟨y,hy⟩,i)
  refine ⟨g,?_,group_parent_mem g⟩
  exact Finset.mem_insert_of_mem (Finset.mem_image.mpr ⟨j,Finset.mem_univ _,rfl⟩)

private theorem common_group_iff {x y : endpointVertices m k h} (hne : x ≠ y) :
    (∃ g : EndpointGroupIndex m k h, x ∈ groupSet g ∧ y ∈ groupSet g) ↔
      IsEndpointChild x y ∨ IsEndpointChild y x ∨ IsEndpointSibling x y := by
  constructor
  · rintro ⟨g,hx,hy⟩
    by_cases hxg : x = g.1.val
    · obtain ⟨j,hj⟩ := member_child (show y ≠ g.1.val from hxg ▸ hne.symm) hy
      exact Or.inr (Or.inl (hxg ▸ ⟨g.1.property,(g.2,j),hj⟩))
    by_cases hyg : y = g.1.val
    · obtain ⟨j,hj⟩ := member_child hxg hx
      exact Or.inl (hyg ▸ ⟨g.1.property,(g.2,j),hj⟩)
    exact Or.inr (Or.inr ⟨hne,g,hxg,hyg,hx,hy⟩)
  · rintro (hc | hc | ⟨_,g,_,_,hx,hy⟩)
    · exact child_has_group hc
    · obtain ⟨g,hy,hx⟩ := child_has_group hc
      exact ⟨g,hx,hy⟩
    · exact ⟨g,hx,hy⟩

private theorem sibling_level {x y : endpointVertices m k h} (hyp : IsEndpointSibling x y) :
    (endpointTree m k).level x.val = (endpointTree m k).level y.val := by
  obtain ⟨_,g,hxg,hyg,hx,hy⟩ := hyp
  exact (member_level hxg hx).trans (member_level hyg hy).symm

private theorem card_filter_one {α : Type*} [Fintype α] (P : α → Prop) [DecidablePred P]
    (hp : ∃! i,P i) : (Finset.univ.filter P).card = 1 := by
  apply Finset.card_eq_one_iff_existsUnique.mpr
  simpa only [Finset.mem_filter,Finset.mem_univ,true_and] using hp

private theorem card_filter_zero {α : Type*} [Fintype α] (P : α → Prop) [DecidablePred P]
    (hp : ¬ ∃ i,P i) : (Finset.univ.filter P).card = 0 := by
  apply Finset.card_eq_zero.mpr
  exact Finset.filter_eq_empty_iff.mpr fun i _ hi => hp ⟨i,hi⟩

/-- An off-diagonal entry is exactly one or zero according to the existence of a common group. -/
theorem endpointIncidenceSum_distinct {x y : endpointVertices m k h} (hne : x ≠ y) :
    endpointIncidenceSum m k h x y =
      if ∃ g : EndpointGroupIndex m k h, x ∈ endpointGroup g.1.val g.1.property g.2 ∧
        y ∈ endpointGroup g.1.val g.1.property g.2 then 1 else 0 := by
  let P (g : EndpointGroupIndex m k h) := x ∈ groupSet g ∧ y ∈ groupSet g
  rw [endpointIncidenceSum_apply]
  change ((Finset.univ.filter P).card : ℝ) = _
  by_cases hex : ∃ g,P g
  · obtain ⟨g,hg⟩ := hex
    have hcard := card_filter_one P ⟨g,hg,fun t ht => common_group_unique hne t g ht hg⟩
    rw [ite_eq_left ⟨g,hg⟩,hcard, Nat.cast_one]
  · rw [ite_eq_right hex,card_filter_zero P hex,Nat.cast_zero]

private theorem endpoint_offdiag {x y : endpointVertices m k h} (hne : x ≠ y) :
    endpointIncidenceSum m k h x y = endpointChildrenMatrix m k h x y +
      endpointChildrenMatrix m k h y x + endpointSiblingMatrix m k h x y := by
  let P (g : EndpointGroupIndex m k h) := x ∈ groupSet g ∧ y ∈ groupSet g
  have hh := endpointIncidenceSum_distinct hne
  rw [hh]
  change (if ∃ g,P g then (1:ℝ) else 0) =
    (if IsEndpointChild x y then 1 else 0) + (if IsEndpointChild y x then 1 else 0) +
    (if IsEndpointSibling x y then 1 else 0)
  have hiff := common_group_iff hne
  by_cases hxy : IsEndpointChild x y
  · have hl := child_level hxy
    have hn : ¬ IsEndpointChild y x := fun hh => by have := child_level hh; omega
    have hs : ¬ IsEndpointSibling x y := fun hh => by have := sibling_level hh; omega
    have hex : ∃ g,P g := hiff.mpr (Or.inl hxy)
    simp [hex,hxy,hn,hs]
  by_cases hyx : IsEndpointChild y x
  · have hl := child_level hyx
    have hs : ¬ IsEndpointSibling x y := fun hh => by have := sibling_level hh; omega
    have hex : ∃ g,P g := hiff.mpr (Or.inr (Or.inl hyx))
    simp [hex,hxy,hyx,hs]
  by_cases hs : IsEndpointSibling x y
  · have hex : ∃ g,P g := hiff.mpr (Or.inr (Or.inr hs))
    simp [hex,hxy,hyx,hs]
  · have hex : ¬ ∃ g,P g := fun he => (hiff.mp he).elim hxy (fun h => h.elim hyx hs)
    simp [hex,hxy,hyx,hs]

/-- The number of original groups incident with a vertex. -/
def endpointIncidenceCount (x : endpointVertices m k h) : ℕ :=
  (Finset.univ.filter (fun g : EndpointGroupIndex m k h => x ∈ groupSet g)).card

theorem endpointIncidenceCount_eq (x : endpointVertices m k h) :
    endpointIncidenceCount x = (if (endpointTree m k).level x.val < h then m else 0) +
      (if x = endpointRoot m k h then 0 else 1) := by
  let G := (Finset.univ : Finset (EndpointGroupIndex m k h)).filter (fun g => x ∈ groupSet g)
  have hown : (G.filter (fun g => x = g.1.val)).card =
      if (endpointTree m k).level x.val < h then m else 0 := by
    by_cases hlevel : (endpointTree m k).level x.val < h
    · let f (i : Fin m) : EndpointGroupIndex m k h := (⟨x,hlevel⟩,i)
      have hinj : Function.Injective f := fun _ _ he => congrArg Prod.snd he
      have heq : G.filter (fun g => x = g.1.val) = Finset.univ.image f := by
        ext g
        simp only [G,Finset.mem_filter,Finset.mem_univ,true_and,Finset.mem_image]
        constructor
        · rintro ⟨_,hx⟩
          exact ⟨g.2,Prod.ext (Subtype.ext hx) rfl⟩
        · rintro ⟨i,rfl⟩
          exact ⟨group_parent_mem (f i),rfl⟩
      rw [heq,Finset.card_image_of_injective _ hinj]
      simp [hlevel]
    · have hem : G.filter (fun g => x = g.1.val) = ∅ :=
        Finset.filter_eq_empty_iff.mpr fun g _ he => hlevel (he ▸ g.1.property)
      simp [hem,hlevel]
  have hother : (G.filter (fun g => ¬ x = g.1.val)).card = if x = endpointRoot m k h then 0 else 1 := by
    let P (g : EndpointGroupIndex m k h) := x ≠ g.1.val ∧ x ∈ groupSet g
    have heq : G.filter (fun g => ¬ x = g.1.val) = Finset.univ.filter P := by
      ext g
      simp [G,P,and_comm]
    rw [heq]
    by_cases hx : x = endpointRoot m k h
    · have hn : ¬ ∃g,P g := fun ⟨g,hn,hm⟩ => member_ne_root hn hm hx
      simp [hx,card_filter_zero P hn]
    · have hu : ∃! g,P g := endpointParentGroup_unique x hx
      simp [hx,card_filter_one P hu]
  have he := G.card_filter_add_card_filter_not (fun g => x = g.1.val)
  rw [hown,hother] at he
  exact he.symm

theorem endpointIncidenceCount_le (x : endpointVertices m k h) : endpointIncidenceCount x ≤ m+1 := by
  rw [endpointIncidenceCount_eq]
  split_ifs <;> omega

theorem endpointIncidenceCount_root (m k h : ℕ) (hh : 0 < h) :
    endpointIncidenceCount (endpointRoot m k h) = m := by
  have hl : (endpointTree m k).level (endpointRoot m k h).val < h := hh
  rw [endpointIncidenceCount_eq,ite_eq_left hl,ite_eq_left rfl,Nat.add_zero]

theorem endpointIncidenceCount_leaf (x : endpointVertices m k h) (hh : 0 < h)
    (hl : (endpointTree m k).level x.val = h) : endpointIncidenceCount x = 1 := by
  have hn : x ≠ endpointRoot m k h := by
    intro hroot
    rw [hroot] at hl
    change 0 = h at hl
    omega
  rw [endpointIncidenceCount_eq]
  simp [hl,hn]

theorem endpointIncidenceSum_diagonal (x : endpointVertices m k h) :
    endpointIncidenceSum m k h x x = (endpointIncidenceCount x : ℝ) := by
  rw [endpointIncidenceSum_apply]
  simp [endpointIncidenceCount,groupSet]

theorem endpointIncidence_decomposition (m k h : ℕ) :
    endpointIncidenceSum m k h =
      Matrix.diagonal (fun x => (endpointIncidenceCount x : ℝ)) +
      endpointChildrenMatrix m k h + (endpointChildrenMatrix m k h)ᵀ + endpointSiblingMatrix m k h := by
  ext x y
  by_cases hxy : x = y
  · subst y
    have hn : ¬ IsEndpointChild x x := fun he => by have := child_level he; omega
    have hs : ¬ IsEndpointSibling x x := fun he => he.1 rfl
    change _ = (Matrix.diagonal (fun z => (endpointIncidenceCount z : ℝ)) x x +
      (if IsEndpointChild x x then 1 else 0) + (if IsEndpointChild x x then 1 else 0)) +
      (if IsEndpointSibling x x then 1 else 0)
    simp [endpointIncidenceSum_diagonal,hn,hs]
  · simpa only [Matrix.add_apply,Matrix.transpose_apply,Matrix.diagonal_apply_ne _ hxy,zero_add]
      using endpoint_offdiag hxy

theorem endpointIncidenceMatrix_rank {m k h : ℕ} (g : EndpointGroupIndex m k h) :
    (endpointIncidenceMatrix g).rank = 1 := by
  have hu : (endpointIncidenceMatrix g).rank ≤ 1 := Matrix.rank_vecMulVec_le _ _
  let f (_ : Fin 1) := g.1.val
  have h1 : (endpointIncidenceMatrix g).submatrix f f = 1 := by
    ext i j
    fin_cases i
    fin_cases j
    simp [Matrix.submatrix,endpointIncidenceMatrix,Matrix.vecMulVec_apply,endpointIndicator,
      f,show g.1.val ∈ endpointGroup g.1.val g.1.property g.2 from group_parent_mem g]
  have hl := Matrix.rank_submatrix_le (endpointIncidenceMatrix g) f f
  rw [h1,Matrix.rank_one,Fintype.card_fin] at hl
  omega

 
def endpointIncidenceModel (m k h : ℕ) : matrixModel (endpointVertices m k h) := by
  refine ⟨(endpointIncidenceSum m k h).map Complex.ofReal, Matrix.IsHermitian.ext ?_⟩
  intro x y
  have he := (endpointIncidenceSum_psd m k h).isHermitian.apply x y
  simpa [Matrix.map_apply] using congrArg Complex.ofReal he

/-- The column on a vertex basis vector is the indicator of its actual children in the ball. -/
theorem endpointChildrenMatrix_basis (y : endpointVertices m k h) :
    endpointChildrenMatrix m k h *ᵥ Pi.single y 1 =
      fun x => if ∃ (hy : (endpointTree m k).level y.val < h) (a : Fin m × Fin (k-1)),
        endpointChild y hy a = x then 1 else 0 := by
  exact Matrix.mulVec_single_one _ _

/-- The real indicator matrices, their sum, its complete adjacency decomposition, and exact counts. -/
theorem endpointIncidence (m k h : ℕ) (hk : 2 ≤ k) (hh : 0 < h) :
    (∀ g : EndpointGroupIndex m k h, (endpointIncidenceMatrix g).rank = 1 ∧
      (endpointIncidenceMatrix g).PosSemidef ∧ endpointIncidenceMatrix g * endpointIncidenceMatrix g =
        (k : ℝ) • endpointIncidenceMatrix g) ∧
    (endpointIncidenceSum m k h).PosSemidef ∧
    endpointIncidenceSum m k h = Matrix.diagonal (fun x => (endpointIncidenceCount x : ℝ)) +
      endpointChildrenMatrix m k h + (endpointChildrenMatrix m k h)ᵀ + endpointSiblingMatrix m k h ∧
    (∀ x : endpointVertices m k h, endpointIncidenceCount x =
      (if (endpointTree m k).level x.val < h then m else 0) + (if x = endpointRoot m k h then 0 else 1)) ∧
    (∀ x : endpointVertices m k h, endpointIncidenceCount x ≤ m+1) ∧
    endpointIncidenceCount (endpointRoot m k h) = m ∧
    (∀ x : endpointVertices m k h, (endpointTree m k).level x.val = h → endpointIncidenceCount x = 1) ∧
    (endpointIncidenceModel m k h).val = (endpointIncidenceSum m k h).map Complex.ofReal :=
  ⟨fun g => ⟨endpointIncidenceMatrix_rank g,endpointIncidenceMatrix_psd g,endpointIncidenceMatrix_square g hk⟩,
    endpointIncidenceSum_psd m k h,endpointIncidence_decomposition m k h,endpointIncidenceCount_eq,endpointIncidenceCount_le,
    endpointIncidenceCount_root m k h hh,fun x => endpointIncidenceCount_leaf x hh,rfl⟩

/-- Distinct children of a single parent have incidence one exactly when their group labels agree. -/
theorem endpointIncidenceSum_children (w : endpointVertices m k h)
    (hw : (endpointTree m k).level w.val < h) (a b : Fin m × Fin (k-1)) (hab : a ≠ b) :
    endpointIncidenceSum m k h (endpointChild w hw a) (endpointChild w hw b) =
      if a.1 = b.1 then 1 else 0 := by
  let x := endpointChild w hw a
  let y := endpointChild w hw b
  have hxy : x ≠ y := fun he => hab (endpointChild_injective w hw he)
  have hl : (endpointTree m k).level x.val = (endpointTree m k).level y.val :=
    (child_level (show IsEndpointChild x w from ⟨hw,a,rfl⟩)).trans
      (child_level (show IsEndpointChild y w from ⟨hw,b,rfl⟩)).symm
  have heq : (∃ g : EndpointGroupIndex m k h, x ∈ groupSet g ∧ y ∈ groupSet g) ↔ a.1 = b.1 := by
    constructor
    · rintro ⟨g,hx,hy⟩
      obtain ⟨i,hi⟩ := member_child (deeper_not_parent hxy.symm hl.symm.le g hy) hx
      obtain ⟨j,hj⟩ := member_child (deeper_not_parent hxy hl.le g hx) hy
      have ha := (endpointChild_unique g.1.val w g.1.property hw (g.2,i) a hi).2
      have hb := (endpointChild_unique g.1.val w g.1.property hw (g.2,j) b hj).2
      have hga : g.2 = a.1 := congrArg Prod.fst ha
      have hgb : g.2 = b.1 := congrArg Prod.fst hb
      exact hga.symm.trans hgb
    · intro he
      refine ⟨(⟨w,hw⟩,a.1),?_,?_⟩
      · exact Finset.mem_insert_of_mem (Finset.mem_image.mpr ⟨a.2,Finset.mem_univ _,rfl⟩)
      · change y ∈ endpointGroup w hw a.1
        rw [he]
        exact Finset.mem_insert_of_mem (Finset.mem_image.mpr ⟨b.2,Finset.mem_univ _,rfl⟩)
  rw [endpointIncidenceSum_distinct hxy]
  by_cases he : a.1 = b.1
  · rw [ite_eq_left (heq.mpr he), ite_eq_left he]
  · rw [ite_eq_right (fun hg => he (heq.mp hg)), ite_eq_right he]

/-- A two-group tree distinguishes the parent, same-group siblings, and different-group siblings. -/
theorem endpointIncidence_witness :
    let r := endpointRoot 2 3 1
    let hr : (endpointTree 2 3).level r.val < 1 := by decide
    let x := endpointChild r hr (0,0)
    let y := endpointChild r hr (0,1)
    let z := endpointChild r hr (1,0)
    endpointIncidenceSum 2 3 1 r r = 2 ∧ endpointIncidenceSum 2 3 1 x x = 1 ∧
    endpointIncidenceSum 2 3 1 x r = 1 ∧ endpointIncidenceSum 2 3 1 x y = 1 ∧
    endpointIncidenceSum 2 3 1 x z = 0 := by
  let r := endpointRoot 2 3 1
  have hr : (endpointTree 2 3).level r.val < 1 := by decide
  let x := endpointChild r hr (0,0)
  have hc : IsEndpointChild x r := ⟨hr,(0,0),rfl⟩
  have hxr : x ≠ r := fun e => by have hl := child_level hc; rw [e] at hl; omega
  refine ⟨?_,?_,?_,?_,?_⟩
  · rw [endpointIncidenceSum_diagonal, endpointIncidenceCount_root 2 3 1 (by decide)]
    norm_num
  · change endpointIncidenceSum 2 3 1 x x = 1
    rw [endpointIncidenceSum_diagonal,endpointIncidenceCount_leaf x (by decide) (child_level hc)]
    norm_num
  · change endpointIncidenceSum 2 3 1 x r = 1
    rw [endpointIncidenceSum_distinct hxr,ite_eq_left (child_has_group hc)]
  · exact endpointIncidenceSum_children r hr (0,0) (0,1) (by decide)
  · exact endpointIncidenceSum_children r hr (0,0) (1,0) (by decide)

end
end AnisotropicBarriers
