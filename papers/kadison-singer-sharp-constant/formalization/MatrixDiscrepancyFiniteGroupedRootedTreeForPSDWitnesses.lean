import MatrixDiscrepancyTypedLocallyFiniteWordTree
import Mathlib.Data.Fintype.Prod
import Mathlib.Algebra.BigOperators.Fin

open scoped BigOperators

namespace AnisotropicBarriers

abbrev endpointTree (m k : ℕ) : treeModel where
  TypeLabel := Unit
  typeFintype := inferInstance
  typeDecidableEq := inferInstance
  typeNonempty := inferInstance
  Child := fun _ => Fin m × Fin (k - 1)
  childFintype := fun _ => inferInstance
  childDecidableEq := fun _ => inferInstance
  target := fun _ _ => ()
  dim := fun _ => 1
  dim_pos := fun _ => by decide
  edge := fun _ _ => 1

abbrev endpointVertices (m k h : ℕ) : Type :=
  (endpointTree m k).Ball () h

def endpointRoot (m k h : ℕ) : endpointVertices m k h :=
  ⟨(endpointTree m k).root (), by simp⟩

def endpointChild {m k h : ℕ} (w : endpointVertices m k h)
    (hw : (endpointTree m k).level w.val < h)
    (a : Fin m × Fin (k - 1)) : endpointVertices m k h :=
  ⟨(endpointTree m k).child w.val a, by
    rw [treeModel.level_child]
    exact Nat.succ_le_of_lt hw
  ⟩

theorem endpointChild_injective {m k h : ℕ} (w : endpointVertices m k h)
    (hw : (endpointTree m k).level w.val < h) :
    Function.Injective (endpointChild w hw) := by
  intro a b hab
  have hval : (endpointTree m k).child w.val a =
      (endpointTree m k).child w.val b := by
    simpa [endpointChild] using congrArg Subtype.val hab
  exact (endpointTree m k).child_injective w.val hval

theorem endpointChild_count (m k : ℕ) :
    Fintype.card ((endpointTree m k).Child ()) = m * (k-1) := by
  change Fintype.card (Fin m × Fin (k-1)) = _
  rw [Fintype.card_prod, Fintype.card_fin, Fintype.card_fin]

noncomputable def endpointGroup {m k h : ℕ} (w : endpointVertices m k h)
    (hw : (endpointTree m k).level w.val < h) (i : Fin m) :
    Finset (endpointVertices m k h) := by
  classical
  exact insert w
    (Finset.univ.image (fun j : Fin (k - 1) => endpointChild w hw (i, j)))

theorem endpointGroup_card {m k h : ℕ} (w : endpointVertices m k h)
    (hw : (endpointTree m k).level w.val < h) (i : Fin m) (hk : 2 ≤ k) :
    (endpointGroup w hw i).card = k := by
  classical
  rw [endpointGroup]
  have hnot : w ∉ Finset.univ.image
      (fun j : Fin (k - 1) => endpointChild w hw (i, j)) := by
    intro hmem
    rcases Finset.mem_image.mp hmem with ⟨j, _hj, hj⟩
    have levels := congrArg
      (fun v : endpointVertices m k h => (endpointTree m k).level v.val) hj
    simp only [endpointChild, treeModel.level_child] at levels
    omega
  rw [Finset.card_insert_of_notMem hnot]
  have hinj : Function.Injective
      (fun j : Fin (k - 1) => endpointChild w hw (i, j)) := by
    intro a b hab
    have hpair : (i, a) = (i, b) := endpointChild_injective w hw hab
    simpa using congrArg Prod.snd hpair
  have hcardImage :
      (Finset.univ.image (fun j : Fin (k - 1) => endpointChild w hw (i, j))).card =
        (Finset.univ : Finset (Fin (k - 1))).card :=
    Finset.card_image_of_injective
      (s := Finset.univ)
      (f := fun j : Fin (k - 1) => endpointChild w hw (i, j)) hinj
  rw [hcardImage]
  rw [Finset.card_univ, Fintype.card_fin]
  omega

theorem endpointChild_exists {m k h : ℕ} (x : endpointVertices m k h)
    (hx : x ≠ endpointRoot m k h) :
    ∃ (w : endpointVertices m k h) (hw : (endpointTree m k).level w.val < h)
      (a : Fin m × Fin (k-1)), endpointChild w hw a = x := by
  rcases List.eq_nil_or_concat' x.val.val with hnil | ⟨ys,e,he⟩
  · apply (hx (Subtype.ext (Subtype.ext hnil))).elim
  have hv := x.val.property
  rw [he, treeModel.valid_append] at hv
  have hlen := x.property
  change x.val.val.length ≤ h at hlen
  rw [he, List.length_append, List.length_singleton] at hlen
  let w : endpointVertices m k h := ⟨⟨ys, hv.1⟩, by
    change ys.length ≤ h
    omega⟩
  have hw : (endpointTree m k).level w.val < h := by
    change ys.length < h
    omega
  refine ⟨w,hw,e.2,Subtype.ext (Subtype.ext ?_)⟩
  rw [he]
  change ys ++ [⟨(endpointTree m k).vertexType w.val,e.2⟩] = ys ++ [e]
  congr 2

theorem endpointChild_unique {m k h : ℕ} (w v : endpointVertices m k h)
    (hw : (endpointTree m k).level w.val < h)
    (hv : (endpointTree m k).level v.val < h)
    (a b : Fin m × Fin (k - 1))
    (hEq : endpointChild w hw a = endpointChild v hv b) :
    w = v ∧ a = b := by
  have hwv : w.val = v.val := by
    have h := congrArg
      (fun x : endpointVertices m k h => (endpointTree m k).parent x.val) hEq
    simpa [endpointChild, treeModel.parent_child] using h
  have hwv' : w = v := Subtype.ext hwv
  constructor
  · exact hwv'
  · subst v
    have hEq' : endpointChild w hw a = endpointChild w hw b := by
      apply Subtype.ext
      simpa [endpointChild] using congrArg Subtype.val hEq
    exact endpointChild_injective w hw hEq'

theorem endpointParentGroup_unique {m k h : ℕ} (x : endpointVertices m k h)
    (hx : x ≠ endpointRoot m k h) :
    ∃! g : {w : endpointVertices m k h // (endpointTree m k).level w.val < h} × Fin m,
      x ≠ g.1.val ∧ x ∈ endpointGroup g.1.val g.1.property g.2 := by
  classical
  rcases endpointChild_exists x hx with ⟨w, hw, ⟨i, j⟩, hxchild⟩
  refine ⟨(⟨⟨w, hw⟩, i⟩ :
    {w : endpointVertices m k h // (endpointTree m k).level w.val < h} × Fin m), ?_, ?_⟩
  · change x ≠ w ∧ x ∈ endpointGroup w hw i
    constructor
    · intro hxw
      have h := congrArg
        (fun y : endpointVertices m k h => (endpointTree m k).level y.val) hxchild
      simp [endpointChild, treeModel.level_child] at h
      rw [hxw] at h
      omega
    · rw [endpointGroup]
      have hxmem : x ∈ Finset.univ.image
          (fun j' : Fin (k - 1) => endpointChild w hw (i, j')) := by
        refine Finset.mem_image.mpr ⟨j, Finset.mem_univ _, ?_⟩
        exact hxchild
      exact Finset.mem_insert_of_mem hxmem
  · intro g' hg'
    rcases g' with ⟨⟨v, hv⟩, i'⟩
    change x ≠ v ∧ x ∈ endpointGroup v hv i' at hg'
    rcases hg' with ⟨hxv, hxmem⟩
    rw [endpointGroup] at hxmem
    rcases Finset.mem_insert.mp hxmem with hxv' | hxmem'
    · exact False.elim (hxv hxv')
    · rcases Finset.mem_image.mp hxmem' with ⟨j', _hj', hxj'⟩
      have hEq : endpointChild w hw (i, j) = endpointChild v hv (i', j') := by
        rw [hxchild, hxj']
      have hwu := endpointChild_unique w v hw hv (i, j) (i', j') hEq
      apply Prod.ext
      · apply Subtype.ext
        exact hwu.1.symm
      · exact (congrArg Prod.fst hwu.2).symm

theorem endpointOwnGroup_injective {m k h : ℕ} (w : endpointVertices m k h)
    (hw : (endpointTree m k).level w.val < h) (hk : 2 ≤ k) :
    Function.Injective (endpointGroup w hw) := by
  classical
  intro i i' hEq
  let j : Fin (k - 1) := ⟨0, by omega⟩
  let x : endpointVertices m k h := endpointChild w hw (i, j)
  have hxmem : x ∈ endpointGroup w hw i := by
    rw [endpointGroup]
    exact Finset.mem_insert_of_mem
      (Finset.mem_image.mpr ⟨j, Finset.mem_univ _, rfl⟩)
  have hxne : x ≠ w := by
    intro hxw
    have hlevel := congrArg
      (fun v : endpointVertices m k h => (endpointTree m k).level v.val) hxw
    simp [x, endpointChild, treeModel.level_child] at hlevel
  have hxmem' : x ∈ endpointGroup w hw i' := by
    rw [← hEq]
    exact hxmem
  rw [endpointGroup] at hxmem'
  rcases Finset.mem_insert.mp hxmem' with hxw | hxmem''
  · exact False.elim (hxne hxw)
  · rcases Finset.mem_image.mp hxmem'' with ⟨j', _hj', hxj'⟩
    have hEqChild : endpointChild w hw (i, j) = endpointChild w hw (i', j') := by
      simpa [x] using hxj'.symm
    have hpair : (i, j) = (i', j') := endpointChild_injective w hw hEqChild
    exact congrArg Prod.fst hpair

theorem endpointOwnGroups_count {m k h : ℕ} (w : endpointVertices m k h)
    (hw : (endpointTree m k).level w.val < h) (hk : 2 ≤ k) :
    (by
      classical
      exact (Finset.univ.image (endpointGroup w hw)).card = m) := by
  classical
  have hinj : Function.Injective (endpointGroup w hw) :=
    endpointOwnGroup_injective w hw hk
  have hcard :
      (Finset.univ.image (endpointGroup w hw)).card =
        (Finset.univ : Finset (Fin m)).card :=
    Finset.card_image_of_injective
      (s := Finset.univ)
      (f := endpointGroup w hw) hinj
  rw [hcard]
  simp

theorem endpointTree_minimal_witness :
    let w : endpointVertices 1 2 1 := endpointRoot 1 2 1
    let hw : (endpointTree 1 2).level w.val < 1 := by
      change 0 < 1
      decide
    let x : endpointVertices 1 2 1 := endpointChild w hw (0, 0)
    x ≠ w ∧ x ∈ endpointGroup w hw 0 ∧ (endpointGroup w hw 0).card = 2 := by
  classical
  let w : endpointVertices 1 2 1 := endpointRoot 1 2 1
  let hw : (endpointTree 1 2).level w.val < 1 := by
    change 0 < 1
    decide
  let x : endpointVertices 1 2 1 := endpointChild w hw (0, 0)
  change x ≠ w ∧ x ∈ endpointGroup w hw 0 ∧ (endpointGroup w hw 0).card = 2
  constructor
  · intro hxw
    have hlevel := congrArg
      (fun v : endpointVertices 1 2 1 => (endpointTree 1 2).level v.val) hxw
    simp [x, endpointChild, treeModel.level_child] at hlevel
  · constructor
    · rw [endpointGroup]
      exact Finset.mem_insert_of_mem
        (Finset.mem_image.mpr ⟨0, Finset.mem_univ _, by rfl⟩)
    · exact endpointGroup_card w hw 0 (by decide : 2 ≤ 2)

end AnisotropicBarriers
