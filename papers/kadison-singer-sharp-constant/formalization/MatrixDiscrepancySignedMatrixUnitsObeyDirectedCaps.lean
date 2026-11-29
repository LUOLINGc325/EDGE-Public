import MatrixDiscrepancyFloorDegreesAndParentSubtraction
import MatrixDiscrepancyDirectedProfileAndFeasibleInstances
import Mathlib.Data.Matrix.Basis

open Matrix
open scoped BigOperators NNReal ComplexOrder

namespace AnisotropicBarriers

/-- The number of incident edges to a type, including the parent when present. -/
noncomputable def floorIncidentCount {L R : Type} [Fintype L] [Fintype R]
    (s : ProfileCaps L R) (N : ℕ) {h : ℕ}
    (v : FloorState (L ⊕ R) h) (w : L ⊕ R) : ℕ :=
  floorChildCount s N v w + floorParentSlot v.1 w

/-- A parent is a real edge only if the corresponding type pair is active. -/
theorem floorIncidentCount_le_floor {L R : Type} [Fintype L] [Fintype R]
    (s : ProfileCaps L R) (N h : ℕ) (v : FloorState (L ⊕ R) h) (w : L ⊕ R)
    (hparent : v.1 = some w → s.active v.2.1 w)
    (hlarge : s.active v.2.1 w → 2 ≤ finiteProfileFloor s N v.2.1 w) :
    floorIncidentCount s N v w ≤ finiteProfileFloor s N v.2.1 w := by
  classical
  have hslot : floorParentSlot v.1 w ≤ finiteProfileFloor s N v.2.1 w := by
    by_cases hp : v.1 = some w
    · have hh := hlarge (hparent hp)
      simp [floorParentSlot, hp]
      omega
    · simp [floorParentSlot, hp]
  by_cases hl : v.2.2.val = 0
  · simpa [floorIncidentCount, floorChildCount, hl] using hslot
  · simp only [floorIncidentCount, floorChildCount, hl, ↓reduceIte]
    omega

theorem floorIncidentCount_cap {L R : Type} [Fintype L] [Fintype R]
    (s : ProfileCaps L R) (N h : ℕ) (v : FloorState (L ⊕ R) h) (w : L ⊕ R)
    (hN : 0 < N) (hparent : v.1 = some w → s.active v.2.1 w)
    (hlarge : s.active v.2.1 w → 2 ≤ finiteProfileFloor s N v.2.1 w) :
    (floorIncidentCount s N v w : ℝ) / N ≤ (s.prune.cap v.2.1 w : ℝ) := by
  have hcount := floorIncidentCount_le_floor s N h v w hparent hlarge
  have hcount' : (floorIncidentCount s N v w : ℝ) ≤ (finiteProfileFloor s N v.2.1 w : ℝ) := by exact_mod_cast hcount
  have hn : (0 : ℝ) < N := by exact_mod_cast hN
  apply (div_le_iff₀ hn).2
  exact hcount'.trans (by simpa [mul_comm] using finiteProfileFloor_le s N v.2.1 w)

theorem floorIncidentCount_root {L R : Type} [Fintype L] [Fintype R]
    (s : ProfileCaps L R) (N h : ℕ) (root w : L ⊕ R) (hh : 0 < h) :
    floorIncidentCount s N (floorRootState root h) w = finiteProfileFloor s N root w := by
  rw [floorIncidentCount, floorTree_childCount_root s N h root w hh]
  simp [floorRootState, floorParentSlot]

theorem floorIncidentCount_leaf {L R : Type} [Fintype L] [Fintype R]
    (s : ProfileCaps L R) (N h : ℕ) (v : FloorState (L ⊕ R) h) (w : L ⊕ R)
    (hv : v.2.2.val = 0) : floorIncidentCount s N v w = floorParentSlot v.1 w := by
  simp [floorIncidentCount, floorChildCount, hv]

theorem floorIncidentCount_leaf_le_one {L R : Type} [Fintype L] [Fintype R]
    (s : ProfileCaps L R) (N h : ℕ) (v : FloorState (L ⊕ R) h) (w : L ⊕ R)
    (hv : v.2.2.val = 0) : floorIncidentCount s N v w ≤ 1 := by
  classical
  rw [floorIncidentCount_leaf s N h v w hv]
  by_cases hp : v.1 = some w <;> simp [floorParentSlot, hp]

end AnisotropicBarriers

namespace AnisotropicBarriers
structure FloorProfileData (L R : Type) where
  caps : ProfileCaps L R
  N : ℕ
  height : ℕ
  root : L ⊕ R

namespace FloorProfileData
noncomputable section
variable {L R : Type} [Fintype L] [Fintype R] (D : FloorProfileData L R)
local instance (α : Type*) : DecidableEq α := Classical.decEq _
set_option backward.isDefEq.respectTransparency false
set_option maxHeartbeats 600000

abbrev tree := floorTree D.caps D.N D.height D.root
abbrev rootState := floorRootState D.root D.height
abbrev Vertex := D.tree.Word D.rootState
abbrev Edge := Σ x : D.Vertex, D.tree.Child (D.tree.vertexType x)

instance vertexFintype : Fintype D.Vertex := by
  letI : Finite (D.tree.Ball D.rootState D.height) := D.tree.ballFinite _ _
  let hf : Finite D.Vertex := Finite.of_injective (β := D.tree.Ball D.rootState D.height)
    (fun x : D.Vertex => (⟨x,floorTree_valid_length D.caps D.N D.height D.root D.rootState x.val x.property⟩ :
      D.tree.Ball D.rootState D.height)) (fun _ _ he => congrArg Subtype.val he)
  exact Fintype.ofFinite _

def colour (x : D.Vertex) : L ⊕ R := (D.tree.vertexType x).2.1
def tip (e : D.Edge) : D.Vertex := D.tree.child e.1 e.2
@[simp] theorem tip_colour (e : D.Edge) : D.colour (D.tip e) = e.2.1 := by
  unfold colour tip
  rw [D.tree.vertexType_child]
  rfl
@[simp] theorem tip_parentColour (e : D.Edge) : (D.tree.vertexType (D.tip e)).1 = some (D.colour e.1) := by
  unfold tip
  rw [D.tree.vertexType_child]
  rfl

theorem tip_injective : Function.Injective D.tip := by
  rintro ⟨x,e⟩ ⟨y,f⟩ h
  have hp := congrArg D.tree.parent h
  change D.tree.parent (D.tree.child x e) = D.tree.parent (D.tree.child y f) at hp
  rw [D.tree.parent_child,D.tree.parent_child] at hp
  obtain rfl := Option.some.inj hp
  have he := D.tree.child_injective x h
  change e=f at he
  cases he
  rfl

theorem tip_ne_root (e : D.Edge) : D.tip e ≠ D.tree.root D.rootState := by
  intro he
  have hh := congrArg D.tree.level he
  change D.tree.level (D.tree.child e.1 e.2) = D.tree.level (D.tree.root D.rootState) at hh
  simp at hh

theorem root_or_tip (x : D.Vertex) : x = D.tree.root D.rootState ∨ ∃ e, D.tip e = x := by
  rcases List.eq_nil_or_concat' x.val with hn | ⟨l,⟨v,e⟩,hl⟩
  · exact Or.inl (Subtype.ext hn)
  · obtain ⟨hv,he⟩ := (D.tree.valid_append D.rootState l [⟨v,e⟩]).mp (hl ▸ x.property)
    have hve : v = D.tree.endpoint D.rootState l := he.1
    subst v
    exact Or.inr ⟨⟨⟨l,hv⟩,e⟩,Subtype.ext hl.symm⟩

theorem tip_active (e : D.Edge) : D.caps.active (D.colour e.1) (D.colour (D.tip e)) := by
  rw [D.tip_colour]
  exact floorTree_child_active D.caps D.N D.height D.root _ e.2

theorem parent_active (x : D.Vertex) (w : L ⊕ R) (hw : (D.tree.vertexType x).1 = some w) :
    D.caps.active (D.colour x) w := by
  rcases D.root_or_tip x with rfl | ⟨e,rfl⟩
  · change (none : Option (L ⊕ R)) = some w at hw
    contradiction
  · rw [D.tip_parentColour] at hw
    obtain rfl := Option.some.inj hw
    exact (D.caps.active_symm _ _).mp (D.tip_active e)

abbrev At (c : L ⊕ R) := {x : D.Vertex // D.colour x = c}
def dimAt (c : L ⊕ R) := Fintype.card (D.At c)
abbrev dimL (l : L) := D.dimAt (.inl l)
abbrev dimR (r : R) := D.dimAt (.inr r)
abbrev Row := profileFiberIndex D.dimL
abbrev Col := profileFiberIndex D.dimR

def enumerateAt (c : L ⊕ R) : D.At c ≃ Fin (D.dimAt c) := Fintype.equivFin _
def leftWord (i : D.Row) : D.Vertex := ((D.enumerateAt (.inl i.1)).symm i.2).val
def rightWord (j : D.Col) : D.Vertex := ((D.enumerateAt (.inr j.1)).symm j.2).val
@[simp] theorem colour_leftWord (i : D.Row) : D.colour (D.leftWord i) = .inl i.1 :=
  ((D.enumerateAt (.inl i.1)).symm i.2).property
@[simp] theorem colour_rightWord (i : D.Col) : D.colour (D.rightWord i) = .inr i.1 :=
  ((D.enumerateAt (.inr i.1)).symm i.2).property

theorem leftWord_injective : Function.Injective D.leftWord := by
  rintro ⟨u,i⟩ ⟨v,j⟩ hh
  have hcol := congrArg D.colour hh
  simp only [D.colour_leftWord,Sum.inl.injEq] at hcol
  subst v
  have h := (D.enumerateAt (.inl u)).symm.injective (Subtype.ext hh)
  exact congrArg (Sigma.mk u) h
theorem rightWord_injective : Function.Injective D.rightWord := by
  rintro ⟨u,i⟩ ⟨v,j⟩ hh
  have hcol := congrArg D.colour hh
  simp only [D.colour_rightWord,Sum.inr.injEq] at hcol
  subst v
  have h := (D.enumerateAt (.inr u)).symm.injective (Subtype.ext hh)
  exact congrArg (Sigma.mk u) h

@[simp] theorem leftWord_ne_rightWord (i : D.Row) (j : D.Col) : D.leftWord i ≠ D.rightWord j := by
  intro h
  have hh := congrArg D.colour h
  simp at hh
@[simp] theorem rightWord_ne_leftWord (i : D.Col) (j : D.Row) : D.rightWord i ≠ D.leftWord j :=
  (D.leftWord_ne_rightWord _ _).symm

theorem leftWord_of {x : D.Vertex} {l : L} (hx : D.colour x = .inl l) : ∃ i, D.leftWord i = x := by
  refine ⟨⟨l,D.enumerateAt _ ⟨x,hx⟩⟩,?_⟩
  simp [leftWord]
theorem rightWord_of {x : D.Vertex} {r : R} (hx : D.colour x = .inr r) : ∃ i, D.rightWord i = x := by
  refine ⟨⟨r,D.enumerateAt _ ⟨x,hx⟩⟩,?_⟩
  simp [rightWord]

/-- The two coordinate sets together enumerate every valid word exactly once. -/
def wordEquiv : D.Row ⊕ D.Col ≃ D.Vertex := by
  refine Equiv.ofBijective (Sum.elim D.leftWord D.rightWord) ⟨?_,?_⟩
  · rintro (i | j) (k | l) h
    · exact congrArg Sum.inl (D.leftWord_injective h)
    · exact False.elim (D.leftWord_ne_rightWord i l h)
    · exact False.elim (D.rightWord_ne_leftWord j k h)
    · exact congrArg Sum.inr (D.rightWord_injective h)
  · intro x
    cases hx : D.colour x with
    | inl l =>
      obtain ⟨i,hi⟩ := D.leftWord_of hx
      exact ⟨.inl i,hi⟩
    | inr r =>
      obtain ⟨j,hj⟩ := D.rightWord_of hx
      exact ⟨.inr j,hj⟩

def Orients (e : D.Edge) (ij : D.Row × D.Col) : Prop :=
  (D.leftWord ij.1 = e.1 ∧ D.rightWord ij.2 = D.tip e) ∨
  (D.leftWord ij.1 = D.tip e ∧ D.rightWord ij.2 = e.1)

theorem endpoints_exist (e : D.Edge) : ∃ ij, D.Orients e ij := by
  have act := D.tip_active e
  cases hs : D.colour e.1 with
  | inl l =>
    cases ht : D.colour (D.tip e) with
    | inl k => simp [hs,ht,ProfileCaps.active,ProfileCaps.cap] at act
    | inr r =>
      obtain ⟨i,hi⟩ := D.leftWord_of hs
      obtain ⟨j,hj⟩ := D.rightWord_of ht
      exact ⟨(i,j),Or.inl ⟨hi,hj⟩⟩
  | inr r =>
    cases ht : D.colour (D.tip e) with
    | inl l =>
      obtain ⟨j,hj⟩ := D.rightWord_of hs
      obtain ⟨i,hi⟩ := D.leftWord_of ht
      exact ⟨(i,j),Or.inr ⟨hi,hj⟩⟩
    | inr k => simp [hs,ht,ProfileCaps.active,ProfileCaps.cap] at act

def ends (e : D.Edge) : D.Row × D.Col := (D.endpoints_exist e).choose
theorem ends_orient (e : D.Edge) : D.Orients e (D.ends e) := (D.endpoints_exist e).choose_spec

private theorem no_reverse (e f : D.Edge) (h : e.1 = D.tip f) (k : D.tip e = f.1) : False := by
  have h₁ := congrArg D.tree.level h
  have h₂ := congrArg D.tree.level k
  simp only [tip,treeModel.level_child] at h₁ h₂
  omega

/-- Distinct actual child edges occupy distinct rectangular coordinate pairs. -/
theorem ends_injective : Function.Injective D.ends := by
  intro e f h
  have he := D.ends_orient e
  have hf := D.ends_orient f
  rw [← h] at hf
  rcases he with ⟨ep,et⟩ | ⟨et,ep⟩ <;> rcases hf with ⟨fp,ft⟩ | ⟨ft,fp⟩
  · exact D.tip_injective (et.symm.trans ft)
  · exact (D.no_reverse e f (ep.symm.trans ft) (et.symm.trans fp)).elim
  · exact (D.no_reverse e f (ep.symm.trans ft) (et.symm.trans fp)).elim
  · exact D.tip_injective (et.symm.trans ft)

theorem row_inc (e : D.Edge) (i : D.Row) (v : R) :
    ((D.ends e).1 = i ∧ (D.ends e).2.1 = v) ↔
      (e.1 = D.leftWord i ∧ D.colour (D.tip e) = .inr v) ∨
      (D.tip e = D.leftWord i ∧ D.colour e.1 = .inr v) := by
  rcases D.ends_orient e with ⟨hl,hr⟩ | ⟨hl,hr⟩ <;>
    simp [← hl, ← hr,D.leftWord_injective.eq_iff]
theorem col_inc (e : D.Edge) (j : D.Col) (u : L) :
    ((D.ends e).2 = j ∧ (D.ends e).1.1 = u) ↔
      (e.1 = D.rightWord j ∧ D.colour (D.tip e) = .inl u) ∨
      (D.tip e = D.rightWord j ∧ D.colour e.1 = .inl u) := by
  rcases D.ends_orient e with ⟨hl,hr⟩ | ⟨hl,hr⟩ <;>
    simp [← hl, ← hr,D.rightWord_injective.eq_iff]

end
end FloorProfileData
end AnisotropicBarriers

namespace AnisotropicBarriers
noncomputable section
local instance (α : Type*) : DecidableEq α := Classical.decEq _
set_option backward.isDefEq.respectTransparency false
set_option maxHeartbeats 600000

def floorFairSignLaw : finiteLaw ℂ := Convexity.StdSimplex.duple 1 (-1)
  (s := 1/2) (t := 1/2) (by norm_num) (by norm_num) (by norm_num)

theorem floorFairSign_support : finiteLawSupport floorFairSignLaw = {1,-1} :=
  finiteLawDuple_support (by norm_num) (by norm_num) (by norm_num) (by norm_num)
theorem floorFairSign_weight (z : ℂ) : floorFairSignLaw.weights z =
    if z=1 ∨ z= -1 then 1/2 else 0 := by
  change (Finsupp.single (1:ℂ) (1/2:ℝ) + Finsupp.single (-1:ℂ) (1/2:ℝ)) z = _
  by_cases h : z=1
  · subst z; norm_num [Finsupp.single_apply]
  by_cases k : z= -1
  · subst z; norm_num [Finsupp.single_apply]
  · simp [h,k]

def floorUnitWeight (N : ℕ) : ℂ := (((Real.sqrt N)⁻¹ : ℝ) : ℂ)
@[simp] theorem floorUnitWeight_star (N : ℕ) : star (floorUnitWeight N) = floorUnitWeight N := by
  simp [floorUnitWeight]
@[simp] theorem floorUnitWeight_sq (N : ℕ) : floorUnitWeight N * floorUnitWeight N = (N:ℂ)⁻¹ := by
  have h := Real.mul_self_sqrt (Nat.cast_nonneg N : (0:ℝ) ≤ N)
  rw [floorUnitWeight,← Complex.ofReal_mul,← _root_.mul_inv_rev,h]
  simp

def signedFloorUnits {I X Y : Type*} (N : ℕ) (p : I → X × Y) : rectangleModel I X Y where
  left e i := if (p e).1 = i then floorUnitWeight N else 0
  right e j := if (p e).2 = j then 1 else 0
  law _ := floorFairSignLaw

theorem signedFloorCoefficient {I X Y : Type*} (N : ℕ) (p : I → X × Y) (e : I) :
    rectangleCoefficient (signedFloorUnits N p) e = Matrix.single (p e).1 (p e).2 (floorUnitWeight N) := by
  ext i j
  by_cases hi : (p e).1 = i <;> by_cases hj : (p e).2 = j <;>
    simp [rectangleCoefficient,signedFloorUnits,hi,hj]

theorem signedFloorMean {I X Y : Type*} (N : ℕ) (p : I → X × Y) (e : I) :
    rectangleMean (signedFloorUnits N p) e = 0 := by
  change finiteLawExpect floorFairSignLaw id = 0
  rw [finiteLawExpect,floorFairSign_support]
  norm_num [floorFairSign_weight]
theorem signedFloorVariance {I X Y : Type*} (N : ℕ) (p : I → X × Y) (e : I) :
    rectangleVariance (signedFloorUnits N p) e = 1 := by
  rw [rectangleVariance,signedFloorMean]
  change finiteLawExpect floorFairSignLaw _ = _
  rw [finiteLawExpect,floorFairSign_support]
  norm_num [floorFairSign_weight]

private theorem floorUnitSlice {I X K : Type*} [Fintype I] [Fintype X] [Fintype K]
    (N : ℕ) (n : K → ℕ) (a : I → X) (b : I → profileFiberIndex n) (k : K) :
    (∑ e, @Matrix.single X (profileFiberIndex n) ℂ (Classical.decEq _) (Classical.decEq _) _
        (a e) (b e) (floorUnitWeight N) * profileTypeProjection n k *
      @Matrix.single (profileFiberIndex n) X ℂ (Classical.decEq _) (Classical.decEq _) _
        (b e) (a e) (floorUnitWeight N)) =
    Matrix.diagonal (fun i => ((∑ e, if a e=i ∧ (b e).1=k then 1 else 0 : ℕ) : ℂ) / N) := by
  simp only [Matrix.single_mul_mul_single,profileTypeProjection_apply]
  ext i j
  rw [Matrix.sum_apply]
  by_cases hij : i=j
  · subst j
    rw [Matrix.diagonal_apply_eq,Nat.cast_sum,Finset.sum_div]
    apply Finset.sum_congr rfl
    intro e _
    by_cases ha : a e=i <;> by_cases hb : (b e).1=k <;>
      simp [ha,hb,div_eq_mul_inv]
  · rw [Matrix.diagonal_apply_ne _ hij]
    apply Finset.sum_eq_zero
    intro e _
    by_cases ha : a e=i
    · simp [ha,hij]
    · simp [ha]

theorem signedFloorPhi {I X K : Type*} [Fintype I] [Fintype X] [Fintype K]
    (N : ℕ) (n : K → ℕ) (p : I → X × profileFiberIndex n) (k : K) :
    rectanglePhi (signedFloorUnits N p) (profileTypeProjection n k) = Matrix.diagonal
      (fun i => ((∑ e, if (p e).1=i ∧ (p e).2.1=k then 1 else 0 : ℕ) : ℂ) / N) := by
  simp only [rectanglePhi,signedFloorVariance,one_smul,signedFloorCoefficient,Matrix.conjTranspose_single,floorUnitWeight_star]
  exact floorUnitSlice N n (fun e : I => (p e).1) (fun e : I => (p e).2) k

theorem signedFloorPhiAdjoint {I X K : Type*} [Fintype I] [Fintype X] [Fintype K]
    (N : ℕ) (n : K → ℕ) (p : I → profileFiberIndex n × X) (k : K) :
    rectanglePhiAdjoint (signedFloorUnits N p) (profileTypeProjection n k) = Matrix.diagonal
      (fun j => ((∑ e, if (p e).2=j ∧ (p e).1.1=k then 1 else 0 : ℕ) : ℂ) / N) := by
  simp only [rectanglePhiAdjoint,signedFloorVariance,one_smul,signedFloorCoefficient,Matrix.conjTranspose_single,floorUnitWeight_star]
  exact floorUnitSlice N n (fun e : I => (p e).2) (fun e : I => (p e).1) k

theorem floorCapSum {K : Type*} [Fintype K] (n : K → ℕ) (g : K → ℝ≥0) :
    (∑ k, (g k : ℝ) • profileTypeProjection n k) =
      Matrix.diagonal (fun i : profileFiberIndex n => ((g i.1 : ℝ) : ℂ)) := by
  ext i j
  simp only [Matrix.sum_apply,Matrix.smul_apply,profileTypeProjection_apply]
  by_cases h : i=j
  · subst j
    rw [Finset.sum_eq_single i.1]
    · simp [Complex.real_smul]
    · intro k _ hk
      simp [Ne.symm hk]
    · simp
  · simp [h]

end
end AnisotropicBarriers

namespace AnisotropicBarriers.FloorProfileData
noncomputable section
variable {L R : Type} [Fintype L] [Fintype R] (D : FloorProfileData L R)
local instance (α : Type*) : DecidableEq α := Classical.decEq _
set_option backward.isDefEq.respectTransparency false
set_option maxHeartbeats 600000

private theorem sum_out (x : D.Vertex) (w : L ⊕ R) :
    (∑ e : D.Edge, if e.1 = x ∧ D.colour (D.tip e) = w then 1 else 0 : ℕ) =
      floorChildCount D.caps D.N (D.tree.vertexType x) w := by
  simp only [D.tip_colour, Fintype.sum_sigma]
  change (∑ a : D.Vertex, ∑ e : (Σ c : L ⊕ R, Fin (floorChildCount D.caps D.N (D.tree.vertexType a) c)),
      if a=x ∧ e.1=w then 1 else 0) = _
  rw [Finset.sum_eq_single x]
  · simp only [true_and, Fintype.sum_sigma,eq_self]
    rw [Finset.sum_eq_single w]
    · simp
    · intro z _ hz
      simp [hz]
    · simp
  · intro a _ ha
    simp [ha]
  · simp

private theorem sum_in (x : D.Vertex) (w : L ⊕ R) :
    (∑ e : D.Edge, if D.tip e = x ∧ D.colour e.1 = w then 1 else 0 : ℕ) =
      floorParentSlot (D.tree.vertexType x).1 w := by
  rcases D.root_or_tip x with rfl | ⟨e,rfl⟩
  · change _ = floorParentSlot none w
    simp [D.tip_ne_root, floorParentSlot]
  · rw [D.tip_parentColour]
    simp only [D.tip_injective.eq_iff]
    rw [Finset.sum_eq_single e]
    · simp [floorParentSlot]
    · intro f _ hf
      simp [hf]
    · simp

private theorem tip_ne_source (e : D.Edge) : D.tip e ≠ e.1 := by
  intro he
  have hl := congrArg D.tree.level he
  change D.tree.level (D.tree.child _ _) = D.tree.level _ at hl
  simp at hl
private theorem sum_incident (x : D.Vertex) (w : L ⊕ R) :
    (∑ e : D.Edge, if (e.1=x ∧ D.colour (D.tip e)=w) ∨ (D.tip e=x ∧ D.colour e.1=w)
      then 1 else 0 : ℕ) = floorIncidentCount D.caps D.N (D.tree.vertexType x) w := by
  rw [floorIncidentCount, ← D.sum_out, ← D.sum_in, ← Finset.sum_add_distrib]
  apply Finset.sum_congr rfl
  intro e _
  by_cases ho : e.1=x ∧ D.colour (D.tip e)=w
  · have hi : ¬ (D.tip e=x ∧ D.colour e.1=w) := fun hi => D.tip_ne_source e (hi.1.trans ho.1.symm)
    rw [ite_eq_left (Or.inl ho),ite_eq_left ho,ite_eq_right hi,Nat.add_zero]
  · simp only [ho,false_or,ite_false,Nat.zero_add]

theorem row_count (i : D.Row) (v : R) :
    (∑ e : D.Edge, if (D.ends e).1=i ∧ (D.ends e).2.1=v then 1 else 0 : ℕ) =
      floorIncidentCount D.caps D.N (D.tree.vertexType (D.leftWord i)) (.inr v) := by
  rw [← D.sum_incident]
  exact Finset.sum_congr rfl (fun e _ => if_congr (D.row_inc e i v) rfl rfl)
theorem col_count (j : D.Col) (u : L) :
    (∑ e : D.Edge, if (D.ends e).2=j ∧ (D.ends e).1.1=u then 1 else 0 : ℕ) =
      floorIncidentCount D.caps D.N (D.tree.vertexType (D.rightWord j)) (.inl u) := by
  rw [← D.sum_incident]
  exact Finset.sum_congr rfl (fun e _ => if_congr (D.col_inc e j u) rfl rfl)

theorem incident_cap (x : D.Vertex) (w : L ⊕ R) (hN : 0 < D.N)
    (hlarge : ∀ c d, D.caps.active c d → 2 ≤ finiteProfileFloor D.caps D.N c d) :
    (floorIncidentCount D.caps D.N (D.tree.vertexType x) w : ℝ)/D.N ≤ (D.caps.cap (D.colour x) w : ℝ) := by
  refine (floorIncidentCount_cap _ _ _ _ _ hN (D.parent_active x w) (hlarge _ _)).trans ?_
  have h (c d : L ⊕ R) : D.caps.prune.cap c d ≤ D.caps.cap c d := by
    cases c <;> cases d <;> simp [ProfileCaps.cap,ProfileCaps.prune] <;> split <;> simp
  exact_mod_cast h (D.colour x) w

/-- At each nonboundary word the parent and children exhaust the directed floor degree. -/
theorem incident_interior (x : D.Vertex) (w : L ⊕ R)
    (hx : (D.tree.vertexType x).2.2.val ≠ 0)
    (hlarge : ∀ c d, D.caps.active c d → 2 ≤ finiteProfileFloor D.caps D.N c d) :
    floorIncidentCount D.caps D.N (D.tree.vertexType x) w =
      finiteProfileFloor D.caps D.N (D.colour x) w := by
  have hb := floorIncidentCount_le_floor _ _ _ _ w (D.parent_active x w) (hlarge _ _)
  change _ ≤ finiteProfileFloor D.caps D.N (D.colour x) w at hb
  have hs : floorParentSlot (D.tree.vertexType x).1 w ≤ finiteProfileFloor D.caps D.N (D.colour x) w :=
    (Nat.le_add_left _ _).trans hb
  unfold floorIncidentCount
  simp only [floorChildCount,hx,ite_false]
  exact Nat.sub_add_cancel hs

end
end AnisotropicBarriers.FloorProfileData

namespace AnisotropicBarriers
noncomputable section
variable {L R : Type} [Fintype L] [Fintype R]
local instance (α : Type*) : DecidableEq α := Classical.decEq _
set_option backward.isDefEq.respectTransparency false
set_option maxHeartbeats 600000

namespace FloorProfileData
variable (D : FloorProfileData L R)

instance edgeFintype : Fintype D.Edge := inferInstance

def matrixData : rectangleModel D.Edge D.Row D.Col := signedFloorUnits D.N D.ends

/-- The row coordinate always belongs to the left part, even when the child is on the left. -/
def matrixUnit (e : D.Edge) : Matrix D.Row D.Col ℂ :=
  @Matrix.single D.Row D.Col ℂ (Classical.decEq _) (Classical.decEq _) _
    (D.ends e).1 (D.ends e).2 (floorUnitWeight D.N)

theorem signed_draw (z : rectangleChoices D.matrixData) :
    rectangleZ D.matrixData z = ∑ e, (z e).val • D.matrixUnit e := by
  unfold rectangleZ
  apply Finset.sum_congr rfl
  intro e _
  change ((z e).val - rectangleMean (signedFloorUnits D.N D.ends) e) •
    rectangleCoefficient (signedFloorUnits D.N D.ends) e = _
  rw [signedFloorMean,sub_zero,signedFloorCoefficient]
  rfl

theorem left_covariance (v : R) :
    rectanglePhi D.matrixData (profileTypeProjection D.dimR v) = Matrix.diagonal
      (fun i : D.Row => (floorIncidentCount D.caps D.N (D.tree.vertexType (D.leftWord i)) (.inr v) : ℂ)/D.N) := by
  rw [matrixData,signedFloorPhi]
  ext i j
  by_cases h : i=j
  · subst j
    simp only [Matrix.diagonal_apply_eq]
    apply congrArg (fun t : ℕ => (t : ℂ)/D.N)
    refine Eq.trans ?_ (D.row_count i v)
    apply Finset.sum_congr rfl
    intro e _
    by_cases hc : (D.ends e).1=i ∧ (D.ends e).2.1=v <;>
      simp only [hc,ite_false]
  · simp [Matrix.diagonal,h]

theorem right_covariance (u : L) :
    rectanglePhiAdjoint D.matrixData (profileTypeProjection D.dimL u) = Matrix.diagonal
      (fun j : D.Col => (floorIncidentCount D.caps D.N (D.tree.vertexType (D.rightWord j)) (.inl u) : ℂ)/D.N) := by
  rw [matrixData,signedFloorPhiAdjoint]
  ext j j'
  by_cases h : j=j'
  · subst j'
    simp only [Matrix.diagonal_apply_eq]
    apply congrArg (fun t : ℕ => (t : ℂ)/D.N)
    refine Eq.trans ?_ (D.col_count j u)
    apply Finset.sum_congr rfl
    intro e _
    by_cases hc : (D.ends e).2=j ∧ (D.ends e).1.1=u <;>
      simp only [hc,ite_false]
  · simp [Matrix.diagonal,h]

theorem feasible (hN : 0 < D.N)
    (hlarge : ∀ c d, D.caps.active c d → 2 ≤ finiteProfileFloor D.caps D.N c d) :
    profileFeasible D.caps D.matrixData := by
  constructor
  · intro v
    rw [D.left_covariance,floorCapSum,Matrix.diagonal_sub]
    apply Matrix.PosSemidef.diagonal
    intro i
    have hb := D.incident_cap (D.leftWord i) (.inr v) hN hlarge
    rw [D.colour_leftWord] at hb
    change _ ≤ (D.caps.lr i.1 v : ℝ) at hb
    apply sub_nonneg.mpr
    simpa only [Complex.ofReal_div,Complex.ofReal_natCast] using Complex.real_le_real.mpr hb
  · intro u
    rw [D.right_covariance,floorCapSum,Matrix.diagonal_sub]
    apply Matrix.PosSemidef.diagonal
    intro j
    have hb := D.incident_cap (D.rightWord j) (.inl u) hN hlarge
    rw [D.colour_rightWord] at hb
    change _ ≤ (D.caps.rl j.1 u : ℝ) at hb
    apply sub_nonneg.mpr
    simpa only [Complex.ofReal_div,Complex.ofReal_natCast] using Complex.real_le_real.mpr hb

def model (hN : 0 < D.N)
    (hlarge : ∀ c d, D.caps.active c d → 2 ≤ finiteProfileFloor D.caps D.N c d) :
    profileModel D.Edge D.dimL D.dimR D.caps := ⟨D.matrixData,D.feasible hN hlarge⟩

/-- The type-slice, sign law and feasible model use the same directed matrix units. -/
structure Realizes (M : profileModel D.Edge D.dimL D.dimR D.caps) : Prop where
  matrix : M.val = D.matrixData
  unit_edge : ∀ e : D.Edge, D.Orients e (D.ends e) ∧ rectangleCoefficient M.val e =
    D.matrixUnit e
  law : ∀ e, M.val.law e = floorFairSignLaw
  signed_sum : ∀ z : rectangleChoices M.val, rectangleZ M.val z = ∑ e, (z e).val • D.matrixUnit e
  product : ∀ z : D.Edge → ℂ, (rectangleProductLaw M.val).weights z =
    ∏ e, (if z e = 1 ∨ z e = -1 then (1/2 : ℝ) else 0)
  left_slice : ∀ v : R, rectanglePhi M.val (profileTypeProjection D.dimR v) = Matrix.diagonal
    (fun i : D.Row => (floorIncidentCount D.caps D.N (D.tree.vertexType (D.leftWord i)) (.inr v) : ℂ)/D.N)
  right_slice : ∀ u : L, rectanglePhiAdjoint M.val (profileTypeProjection D.dimL u) = Matrix.diagonal
    (fun j : D.Col => (floorIncidentCount D.caps D.N (D.tree.vertexType (D.rightWord j)) (.inl u) : ℂ)/D.N)

theorem realizes (hN : 0 < D.N)
    (hlarge : ∀ c d, D.caps.active c d → 2 ≤ finiteProfileFloor D.caps D.N c d) :
    D.Realizes (D.model hN hlarge) where
  matrix := rfl
  unit_edge := fun e => ⟨D.ends_orient e,signedFloorCoefficient D.N D.ends e⟩
  law := fun _ => rfl
  signed_sum := D.signed_draw
  product := fun z => by
    rw [rectangleProductLaw_weights]
    exact Finset.prod_congr rfl (fun e _ => floorFairSign_weight (z e))
  left_slice := D.left_covariance
  right_slice := D.right_covariance

end FloorProfileData

/-- For every sufficiently large denominator the valid-word tree realizes both directed caps
with an independent fair sign on each actual child edge. -/
theorem treeProfileCaps (s : ProfileCaps L R) (h : ℕ) (root : L ⊕ R) :
    ∃ N₀ : ℕ, 0 < N₀ ∧ ∀ N ≥ N₀,
      let D : FloorProfileData L R := ⟨s,N,h,root⟩
      letI : Fintype D.Edge := D.edgeFintype
      ∃ M : profileModel D.Edge D.dimL D.dimR s, D.Realizes M := by
  obtain ⟨N₀,hpos,he⟩ := floorDegrees s h root
  refine ⟨N₀,hpos,fun N hN => ?_⟩
  let D : FloorProfileData L R := ⟨s,N,h,root⟩
  have hN' : 0 < D.N := hpos.trans_le hN
  exact ⟨D.model hN' (he N hN).1,D.realizes hN' (he N hN).1⟩

end
end AnisotropicBarriers

namespace AnisotropicBarriers
noncomputable section
local instance (α : Type*) : DecidableEq α := Classical.decEq _
set_option backward.isDefEq.respectTransparency false
set_option maxHeartbeats 600000

def floorProfileExample (root : Unit ⊕ Unit) : FloorProfileData Unit Unit :=
  ⟨exampleProfileCaps,2,1,root⟩

private theorem example_large (c d : Unit ⊕ Unit) (ha : exampleProfileCaps.active c d) :
    2 ≤ finiteProfileFloor exampleProfileCaps 2 c d := by
  rcases c with ⟨⟩ | ⟨⟩ <;> rcases d with ⟨⟩ | ⟨⟩ <;>
    simp only [ProfileCaps.active,ProfileCaps.cap,lt_self_iff_false] at ha
  · simp only [finiteProfileFloor,ProfileCaps.cap,exampleProfileCaps_survives.1]
    norm_num
  · simp only [finiteProfileFloor,ProfileCaps.cap,exampleProfileCaps_survives.2]
    norm_num

/-- At denominator two both directed root slices attain the unequal caps, and an actual
leaf across a left-root edge contributes exactly one half to the reverse slice. -/
theorem treeProfileCaps_asymmetric_example :
    let A := floorProfileExample (Sum.inl ())
    let B := floorProfileExample (Sum.inr ())
    letI : Fintype A.Edge := A.edgeFintype
    letI : Fintype B.Edge := B.edgeFintype
    ∃ (MA : profileModel A.Edge A.dimL A.dimR exampleProfileCaps)
      (MB : profileModel B.Edge B.dimL B.dimR exampleProfileCaps)
      (i : A.Row) (e : A.Edge) (j : B.Col),
      A.Realizes MA ∧ B.Realizes MB ∧
      A.leftWord i = A.tree.root A.rootState ∧ A.leftWord (A.ends e).1 = A.leftWord i ∧
      A.rightWord (A.ends e).2 = A.tip e ∧ B.rightWord j = B.tree.root B.rootState ∧
      rectanglePhi MA.val (profileTypeProjection A.dimR ()) i i = 2 ∧
      rectanglePhiAdjoint MA.val (profileTypeProjection A.dimL ()) (A.ends e).2 (A.ends e).2 = 1/2 ∧
      rectanglePhiAdjoint MB.val (profileTypeProjection B.dimL ()) j j = 3 := by
  let A := floorProfileExample (Sum.inl ())
  let B := floorProfileExample (Sum.inr ())
  let : Fintype A.Edge := A.edgeFintype
  let : Fintype B.Edge := B.edgeFintype
  obtain ⟨i,hi⟩ := A.leftWord_of (x := A.tree.root A.rootState) (l := ()) rfl
  obtain ⟨j,hj⟩ := B.rightWord_of (x := B.tree.root B.rootState) (r := ()) rfl
  have na : floorChildCount A.caps A.N A.rootState (Sum.inr ()) = 4 := by
    change floorChildCount exampleProfileCaps 2 (floorRootState (.inl ()) 1) (.inr ()) = 4
    rw [floorTree_childCount_root _ _ _ _ _ (by decide)]
    simp only [finiteProfileFloor,ProfileCaps.cap,exampleProfileCaps_survives.1]
    norm_num
  let e : A.Edge := ⟨A.tree.root A.rootState,Sum.inr (),⟨0, by
    change 0 < floorChildCount A.caps A.N A.rootState (.inr ())
    omega⟩⟩
  have hle : A.leftWord (A.ends e).1 = A.leftWord i ∧ A.rightWord (A.ends e).2 = A.tip e := by
    rcases A.ends_orient e with ⟨hl,hr⟩ | ⟨hl,hr⟩
    · exact ⟨hl.trans hi.symm,hr⟩
    · exact False.elim (A.rightWord_ne_leftWord _ _ (hr.trans hi.symm))
  let MA := A.model (by decide) example_large
  let MB := B.model (by decide) example_large
  refine ⟨MA,MB,i,e,j,A.realizes _ _,B.realizes _ _,hi,hle.1,hle.2,hj,?_,?_,?_⟩
  · change rectanglePhi A.matrixData _ i i = 2
    rw [A.left_covariance]
    simp only [Matrix.diagonal,Matrix.of_apply,eq_self,ite_true]
    rw [hi]
    change (floorIncidentCount exampleProfileCaps 2 (floorRootState (.inl ()) 1) (.inr ()) : ℂ)/2 = 2
    rw [floorIncidentCount_root _ _ _ _ _ (by decide)]
    simp only [finiteProfileFloor,ProfileCaps.cap,exampleProfileCaps_survives.1]
    norm_num
  · change rectanglePhiAdjoint A.matrixData _ _ _ = _
    rw [A.right_covariance]
    simp only [Matrix.diagonal,Matrix.of_apply,eq_self,ite_true]
    rw [hle.2]
    have hleaf : (A.tree.vertexType (A.tip e)).2.2.val = 0 := by
      change (A.tree.vertexType (A.tree.child e.1 e.2)).2.2.val = 0
      rw [A.tree.vertexType_child]
      rfl
    rw [floorIncidentCount_leaf A.caps A.N A.height _ _ hleaf,A.tip_parentColour]
    change (floorParentSlot (some (Sum.inl () : Unit ⊕ Unit)) (Sum.inl ()) : ℂ)/2 = 1/2
    simp [floorParentSlot]
  · change rectanglePhiAdjoint B.matrixData _ j j = 3
    rw [B.right_covariance]
    simp only [Matrix.diagonal,Matrix.of_apply,eq_self,ite_true]
    rw [hj]
    change (floorIncidentCount exampleProfileCaps 2 (floorRootState (.inr ()) 1) (.inl ()) : ℂ)/2 = 3
    rw [floorIncidentCount_root _ _ _ _ _ (by decide)]
    simp only [finiteProfileFloor,ProfileCaps.cap,exampleProfileCaps_survives.2]
    norm_num

end
end AnisotropicBarriers
