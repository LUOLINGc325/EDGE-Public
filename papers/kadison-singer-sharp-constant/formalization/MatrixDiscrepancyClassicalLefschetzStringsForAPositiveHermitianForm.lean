import MatrixDiscrepancyBigradedExteriorFormInterface
import MatrixDiscrepancyAnnihilatorExteriorQuotient
import Mathlib.Data.Finset.Sort
import Mathlib.Analysis.Matrix.Order
import Mathlib.Analysis.InnerProductSpace.Adjoint

open scoped BigOperators ComplexOrder MatrixOrder Matrix.Norms.L2Operator
open Matrix

namespace AnisotropicBarriers

noncomputable section

def slotLabels {d : ℕ} (i : Fin d) : Finset (FormLabel d) :=
  {dzLabel i, dbarLabel i}

def labelGenerator {d : ℕ} (i : FormLabel d) : FormAlgebra d :=
  ExteriorAlgebra.ι ℂ (Finsupp.single i 1)

def maskedLabel {d : ℕ} (s : Finset (FormLabel d)) (i : FormLabel d) : FormAlgebra d :=
  if i ∈ s then labelGenerator i else 1

def pairedMask {d : ℕ} (s : Finset (FormLabel d)) (i : Fin d) : FormAlgebra d :=
  maskedLabel s (dzLabel i) * maskedLabel s (dbarLabel i)

private theorem product_mask_eq_filter {A M : Type*} [Monoid M] (l : List A)
    (p : A → Prop) [DecidablePred p] (f : A → M) :
    (l.map fun a => if p a then f a else 1).prod =
      ((l.filter fun a => decide (p a)).map f).prod := by
  induction l with
  | nil => simp
  | cons a l ih =>
    by_cases h : p a <;> simp [h, ih]

private theorem finRange_filter_finset {n : ℕ} (s : Finset (Fin n)) :
    (List.finRange n).filter (fun i => decide (i ∈ s)) = s.sort (· ≤ ·) := by
  let p : Fin n → Bool := fun i => decide (i ∈ s)
  have hperm : ((List.finRange n).filter p).Perm (s.sort (· ≤ ·)) :=
    (List.perm_ext_iff_of_nodup ((List.nodup_finRange n).filter p)
      (s.sort_nodup (· ≤ ·))).mpr (fun i => by simp [p])
  exact hperm.eq_of_pairwise'
    (((List.sortedLT_finRange n).pairwise.imp fun h => h.le).filter _)
    (s.pairwise_sort (· ≤ ·))

theorem maskedLabels_product {d : ℕ} (s : Finset (FormLabel d)) :
    (List.ofFn (maskedLabel s)).prod = exteriorFormBasis d s := by
  rw [List.ofFn_eq_map]
  unfold maskedLabel
  rw [product_mask_eq_filter, finRange_filter_finset]
  symm
  rw [exteriorFormBasis, ExteriorAlgebra.basis_apply_ofCard _ (n := s.card) rfl,
    ExteriorAlgebra.ιMulti_family, ExteriorAlgebra.ιMulti_apply, List.ofFn_eq_map,
    Set.powersetCard.ofFinEmbEquiv_symm_apply]
  rw [← Finset.listMap_orderEmbOfFin_finRange s rfl, List.map_map]
  rfl

theorem pairedMask_product {d : ℕ} (s : Finset (FormLabel d)) :
    (List.ofFn (pairedMask s)).prod = exteriorFormBasis d s := by
  rw [← maskedLabels_product s, List.ofFn_mul' (maskedLabel s),
    List.prod_flatten, List.map_ofFn]
  apply congrArg List.prod
  apply congrArg List.ofFn
  funext i
  simp [pairedMask, List.ofFn_succ, dzLabel, dbarLabel]

private theorem commute_mul_prod_update {M : Type*} [Monoid M] (a : M)
    {n : ℕ} (f : Fin n → M) (i : Fin n) (hc : ∀ j, Commute a (f j)) :
    a * (List.ofFn f).prod = (List.ofFn (Function.update f i (a * f i))).prod := by
  induction n with
  | zero => exact Fin.elim0 i
  | succ n ih =>
    refine Fin.cases ?_ (fun j => ?_) i
    · simp only [List.ofFn_succ, List.prod_cons, Function.update_self]
      have h : (fun j : Fin n => Function.update f 0 (a * f 0) j.succ) =
          fun j => f j.succ := by
        funext j
        rw [Function.update_of_ne j.succ_ne_zero]
      rw [h, mul_assoc]
    · simp only [List.ofFn_succ, List.prod_cons, Function.update_of_ne (Fin.succ_ne_zero j).symm]
      have h : (fun k : Fin n => Function.update f j.succ (a * f j.succ) k.succ) =
          Function.update (fun k : Fin n => f k.succ) j (a * f j.succ) := by
        funext k
        by_cases hkj : k = j
        · simp [hkj]
        · simp [Function.update_of_ne, hkj]
      rw [h, ← ih (fun k : Fin n => f k.succ) j (fun k => hc k.succ),
        ← mul_assoc, (hc 0).eq, mul_assoc]


private theorem pairForm_mem {d : ℕ} (i : Fin d) : dz i * dbar i ∈ forms d 1 1 := by
  simpa only [Nat.add_zero, Nat.zero_add] using wedge_mem_forms (dz_mem_forms i) (dbar_mem_forms i)

private theorem pairCommute_dz {d : ℕ} (i j : Fin d) : Commute (dz i * dbar i) (dz j) := by
  have h := forms_graded_comm (pairForm_mem i) (dz_mem_forms j)
  have hs : (-1 : ℂ) ^ ((1 + 0) * (1 + 1) : ℕ) = 1 := by norm_num
  simpa only [Commute, SemiconjBy, hs, one_smul] using h

private theorem pairCommute_dbar {d : ℕ} (i j : Fin d) : Commute (dz i * dbar i) (dbar j) := by
  have h := forms_graded_comm (pairForm_mem i) (dbar_mem_forms j)
  have hs : (-1 : ℂ) ^ ((0 + 1) * (1 + 1) : ℕ) = 1 := by norm_num
  simpa only [Commute, SemiconjBy, hs, one_smul] using h

private theorem pairCommute_mask {d : ℕ} (s : Finset (FormLabel d)) (i j : Fin d) :
    Commute (dz i * dbar i) (pairedMask s j) := by
  unfold pairedMask
  apply Commute.mul_right
  · unfold maskedLabel
    split_ifs <;> first | exact pairCommute_dz i j | exact Commute.one_right _
  · unfold maskedLabel
    split_ifs <;> first | exact pairCommute_dbar i j | exact Commute.one_right _

private theorem localPairAction {d : ℕ} (s : Finset (FormLabel d)) (i : Fin d) :
    (dz i * dbar i) * pairedMask s i =
      if Disjoint (slotLabels i) s then dz i * dbar i else 0 := by
  have hAnti : dbar i * dz i = -(dz i * dbar i) :=
    eq_neg_of_add_eq_zero_left (ExteriorAlgebra.ι_add_mul_swap _ _)
  have hZ : dz i * dbar i * dz i = 0 := by
    rw [mul_assoc, hAnti, mul_neg, ← mul_assoc, dz_square_zero, zero_mul, neg_zero]
  have hB : dz i * dbar i * dbar i = 0 := by
    rw [mul_assoc, dbar_square_zero, mul_zero]
  change (dz i * dbar i) *
    ((if dzLabel i ∈ s then dz i else 1) * (if dbarLabel i ∈ s then dbar i else 1)) = _
  by_cases h1 : dzLabel i ∈ s <;> by_cases h2 : dbarLabel i ∈ s <;>
    simp [slotLabels, Finset.disjoint_insert_left, h1, h2, ← mul_assoc, hZ, hB]

private theorem otherSlot_dz {d : ℕ} {i j : Fin d} (h : j ≠ i) :
    dzLabel j ∉ slotLabels i := by
  intro he
  rcases (show dzLabel j = dzLabel i ∨ dzLabel j = dbarLabel i from by
    simpa [slotLabels] using he) with he | he
  · apply h
    apply Fin.ext
    have h' := congrArg Fin.val he
    simp only [dzLabel] at h'
    omega
  · have h' := congrArg Fin.val he
    simp only [dzLabel, dbarLabel] at h'
    omega

private theorem otherSlot_dbar {d : ℕ} {i j : Fin d} (h : j ≠ i) :
    dbarLabel j ∉ slotLabels i := by
  intro he
  rcases (show dbarLabel j = dzLabel i ∨ dbarLabel j = dbarLabel i from by
    simpa [slotLabels] using he) with he | he
  · have h' := congrArg Fin.val he
    simp only [dzLabel, dbarLabel] at h'
    omega
  · apply h
    apply Fin.ext
    have h' := congrArg Fin.val he
    simp only [dbarLabel] at h'
    omega

private theorem pairedMask_update {d : ℕ} (s : Finset (FormLabel d)) (i : Fin d) :
    Function.update (pairedMask s) i (dz i * dbar i) = pairedMask (slotLabels i ∪ s) := by
  funext j
  by_cases h : j = i
  · subst j
    simp [pairedMask, maskedLabel, slotLabels, labelGenerator, dz, dbar]
  · rw [Function.update_of_ne h]
    simp [pairedMask, maskedLabel, otherSlot_dz h, otherSlot_dbar h]

theorem wedgePair_basis {d : ℕ} (s : Finset (FormLabel d)) (i : Fin d) :
    (dz i * dbar i) * exteriorFormBasis d s =
      if Disjoint (slotLabels i) s then exteriorFormBasis d (slotLabels i ∪ s) else 0 := by
  rw [← pairedMask_product s, commute_mul_prod_update _ (pairedMask s) i (pairCommute_mask s i),
    localPairAction]
  split_ifs with h
  · rw [pairedMask_update, pairedMask_product]
  · apply List.prod_eq_zero
    rw [List.mem_ofFn]
    exact ⟨i, Function.update_self i 0 (pairedMask s)⟩


private def wedgeLeft {d : ℕ} (θ : FormAlgebra d) : Module.End ℂ (FormAlgebra d) where
  toFun x := θ * x
  map_add' x y := mul_add θ x y
  map_smul' c x := by simp

private def insertSlot {d : ℕ} (i : Fin d) : Module.End ℂ (FormAlgebra d) :=
  wedgeLeft (dz i * dbar i)

def deleteSlot {d : ℕ} (i : Fin d) : Module.End ℂ (FormAlgebra d) :=
  (exteriorFormBasis d).constr ℂ fun s =>
    if slotLabels i ⊆ s then exteriorFormBasis d (s \ slotLabels i) else 0

private theorem insertSlot_basis {d : ℕ} (i : Fin d) (s : Finset (FormLabel d)) :
    insertSlot i (exteriorFormBasis d s) =
      if Disjoint (slotLabels i) s then exteriorFormBasis d (slotLabels i ∪ s) else 0 :=
  wedgePair_basis s i

theorem deleteSlot_basis {d : ℕ} (i : Fin d) (s : Finset (FormLabel d)) :
    deleteSlot i (exteriorFormBasis d s) =
      if slotLabels i ⊆ s then exteriorFormBasis d (s \ slotLabels i) else 0 := by
  rw [deleteSlot, Module.Basis.constr_basis]

def standardRaise (d : ℕ) : Module.End ℂ (FormAlgebra d) :=
  Complex.I • ∑ i : Fin d, insertSlot i

def standardLower (d : ℕ) : Module.End ℂ (FormAlgebra d) :=
  (-Complex.I) • ∑ i : Fin d, deleteSlot i

private theorem matrixForm_identity (d : ℕ) :
    matrixForm (1 : Matrix (Fin d) (Fin d) ℂ) = Complex.I • ∑ i, dz i * dbar i := by
  simp [matrixForm, Matrix.one_apply, Finset.sum_ite_eq, ite_smul]

theorem standardRaise_apply (d : ℕ) (x : FormAlgebra d) :
    standardRaise d x = matrixForm (1 : Matrix (Fin d) (Fin d) ℂ) * x := by
  rw [matrixForm_identity, smul_mul_assoc, Finset.sum_mul]
  simp [standardRaise, insertSlot, wedgeLeft]

private theorem slots_disjoint {d : ℕ} {i j : Fin d} (h : i ≠ j) :
    Disjoint (slotLabels i) (slotLabels j) := by
  apply Finset.disjoint_left.mpr
  intro x hi hj
  rcases (show x = dzLabel i ∨ x = dbarLabel i from by simpa [slotLabels] using hi) with hZ | hB
  · exact otherSlot_dz h (hZ ▸ hj)
  · exact otherSlot_dbar h (hB ▸ hj)

private theorem delete_insert_comm_basis {d : ℕ} {i j : Fin d} (h : i ≠ j)
    (s : Finset (FormLabel d)) :
    deleteSlot i (insertSlot j (exteriorFormBasis d s)) =
      insertSlot j (deleteSlot i (exteriorFormBasis d s)) := by
  have hd := Finset.disjoint_left.mp (slots_disjoint h)
  have hs : slotLabels i ⊆ slotLabels j ∪ s ↔ slotLabels i ⊆ s := by
    constructor
    · intro hsub a ha
      rcases Finset.mem_union.mp (hsub ha) with hj | hS
      · exact False.elim (hd ha hj)
      · exact hS
    · intro hsub a ha
      exact Finset.mem_union_right _ (hsub ha)
  have hf : Disjoint (slotLabels j) (s \ slotLabels i) ↔ Disjoint (slotLabels j) s := by
    simp only [Finset.disjoint_left, Finset.mem_sdiff]
    constructor
    · intro hfree a haj has
      exact hfree haj ⟨has, fun hai => hd hai haj⟩
    · intro hfree a haj has
      exact hfree haj has.1
  have hu : (slotLabels j ∪ s) \ slotLabels i = slotLabels j ∪ (s \ slotLabels i) := by
    ext a
    by_cases ha : a ∈ slotLabels j
    · have hn : a ∉ slotLabels i := fun hai => hd hai ha
      simp [ha, hn]
    · simp [ha]
  by_cases hsub : slotLabels i ⊆ s <;> by_cases hfree : Disjoint (slotLabels j) s <;>
    simp [insertSlot_basis, deleteSlot_basis, hs, hf, hu, hsub, hfree]

private theorem delete_insert_basis_self {d : ℕ} (i : Fin d) (s : Finset (FormLabel d)) :
    deleteSlot i (insertSlot i (exteriorFormBasis d s)) =
      if Disjoint (slotLabels i) s then exteriorFormBasis d s else 0 := by
  by_cases hd : Disjoint (slotLabels i) s
  · have hu : (slotLabels i ∪ s) \ slotLabels i = s := by
      ext a
      by_cases ha : a ∈ slotLabels i
      · have hn : a ∉ s := Finset.disjoint_left.mp hd ha
        simp [ha, hn]
      · simp [ha]
    simp [insertSlot_basis, deleteSlot_basis, hd, hu]
  · simp [insertSlot_basis, hd]

private theorem insert_delete_basis_self {d : ℕ} (i : Fin d) (s : Finset (FormLabel d)) :
    insertSlot i (deleteSlot i (exteriorFormBasis d s)) =
      if slotLabels i ⊆ s then exteriorFormBasis d s else 0 := by
  by_cases hsub : slotLabels i ⊆ s
  · have hdis : Disjoint (slotLabels i) (s \ slotLabels i) :=
      Finset.disjoint_left.mpr fun _ ha hs => (Finset.mem_sdiff.mp hs).2 ha
    have hu : slotLabels i ∪ (s \ slotLabels i) = s := by
      ext a
      by_cases ha : a ∈ slotLabels i
      · simp [ha, hsub ha]
      · simp [ha]
    simp [insertSlot_basis, deleteSlot_basis, hsub, hdis, hu]
  · simp [deleteSlot_basis, hsub]

private def lefschetzParity (d : ℕ) : Fin d ⊕ Fin d ≃ FormLabel d :=
  Equiv.ofBijective (Sum.elim dzLabel dbarLabel) ⟨by
    rintro (i | i) (j | j) h
    all_goals
      have hv := congrArg Fin.val h
      simp only [Sum.elim_inl, Sum.elim_inr, dzLabel, dbarLabel] at hv
      first | congr 1; ext; omega | omega
    , by
      intro i
      let j : Fin d := ⟨i.val / 2, by omega⟩
      rcases Nat.mod_two_eq_zero_or_one i.val with h | h
      · use Sum.inl j
        ext
        simp only [Sum.elim_inl, dzLabel, j]
        omega
      · use Sum.inr j
        ext
        simp only [Sum.elim_inr, dbarLabel, j]
        omega⟩

private theorem slot_delta {d : ℕ} (s : Finset (FormLabel d)) (i : Fin d) :
    (if Disjoint (slotLabels i) s then (1 : ℂ) else 0) -
      (if slotLabels i ⊆ s then 1 else 0) =
    1 - ((if dzLabel i ∈ s then 1 else 0) + (if dbarLabel i ∈ s then 1 else 0)) := by
  have hSub : slotLabels i ⊆ s ↔ dzLabel i ∈ s ∧ dbarLabel i ∈ s := by
    constructor
    · intro h
      exact ⟨h (by simp [slotLabels]), h (by simp [slotLabels])⟩
    · rintro ⟨hz, hb⟩ a ha
      rcases (show a = dzLabel i ∨ a = dbarLabel i from by simpa [slotLabels] using ha) with he | he
      · simpa [he] using hz
      · simpa [he] using hb
  have hDis : Disjoint (slotLabels i) s ↔ dzLabel i ∉ s ∧ dbarLabel i ∉ s := by
    simp [slotLabels, Finset.disjoint_insert_left]
  simp only [hSub, hDis]
  by_cases hZ : dzLabel i ∈ s <;> by_cases hB : dbarLabel i ∈ s <;> simp [hZ, hB]

private theorem slot_delta_sum {d : ℕ} (s : Finset (FormLabel d)) :
    (∑ i : Fin d, ((if Disjoint (slotLabels i) s then (1 : ℂ) else 0) -
      (if slotLabels i ⊆ s then 1 else 0))) = (d : ℂ) - (s.card : ℂ) := by
  simp only [slot_delta, Finset.sum_sub_distrib, Finset.sum_const, Finset.card_univ,
    Fintype.card_fin, nsmul_eq_mul, mul_one]
  congr 1
  let f (i : FormLabel d) : ℂ := if i ∈ s then 1 else 0
  have he : (∑ i : Fin d ⊕ Fin d, f (lefschetzParity d i)) = ∑ i, f i :=
    Fintype.sum_equiv (lefschetzParity d) _ _ fun i => rfl
  rw [Finset.sum_add_distrib, ← (show (∑ i : FormLabel d, f i) = (s.card : ℂ) by simp [f])]
  rw [← he, Fintype.sum_sum_type]
  rfl


private theorem standardCommutator_basis {d : ℕ} (s : Finset (FormLabel d)) :
    standardLower d (standardRaise d (exteriorFormBasis d s)) -
      standardRaise d (standardLower d (exteriorFormBasis d s)) =
      ((d : ℂ) - (s.card : ℂ)) • exteriorFormBasis d s := by
  let x := exteriorFormBasis d s
  have hI : (-Complex.I) * Complex.I = 1 := by rw [neg_mul, ← pow_two, Complex.I_sq, neg_neg]
  have hI' : Complex.I * (-Complex.I) = 1 := by rw [mul_neg, ← pow_two, Complex.I_sq, neg_neg]
  have h₁ : standardLower d (standardRaise d x) =
      ∑ i : Fin d, ∑ j : Fin d, deleteSlot i (insertSlot j x) := by
    simp only [standardLower, standardRaise, LinearMap.smul_apply]
    rw [map_smul, smul_smul, hI, one_smul]
    simp only [LinearMap.sum_apply, map_sum]
    exact Finset.sum_comm
  have h₂ : standardRaise d (standardLower d x) =
      ∑ i : Fin d, ∑ j : Fin d, insertSlot j (deleteSlot i x) := by
    simp only [standardLower, standardRaise, LinearMap.smul_apply]
    rw [map_smul, smul_smul, hI', one_smul]
    simp only [LinearMap.sum_apply, map_sum]
  change standardLower d (standardRaise d x) - standardRaise d (standardLower d x) = _
  rw [h₁, h₂, ← Finset.sum_sub_distrib]
  simp_rw [← Finset.sum_sub_distrib]
  calc
    (∑ i : Fin d, ∑ j : Fin d, (deleteSlot i (insertSlot j x) -
        insertSlot j (deleteSlot i x))) =
        ∑ i : Fin d, ((if Disjoint (slotLabels i) s then (1 : ℂ) else 0) -
          (if slotLabels i ⊆ s then 1 else 0)) • x := by
      apply Finset.sum_congr rfl
      intro i _
      have hterm (j : Fin d) :
          deleteSlot i (insertSlot j x) - insertSlot j (deleteSlot i x) =
          if j = i then ((if Disjoint (slotLabels i) s then (1 : ℂ) else 0) -
            (if slotLabels i ⊆ s then 1 else 0)) • x else 0 := by
        by_cases he : j = i
        · subst j
          rw [ite_eq_left rfl]
          change deleteSlot i (insertSlot i (exteriorFormBasis d s)) -
            insertSlot i (deleteSlot i (exteriorFormBasis d s)) = _
          rw [delete_insert_basis_self, insert_delete_basis_self, sub_smul]
          split_ifs <;> simp [x]
        · change deleteSlot i (insertSlot j (exteriorFormBasis d s)) -
            insertSlot j (deleteSlot i (exteriorFormBasis d s)) = _
          rw [delete_insert_comm_basis (Ne.symm he), sub_self, ite_eq_right he]
      simp_rw [hterm]
      simp
    _ = _ := by rw [← Finset.sum_smul, slot_delta_sum]


private theorem labelCount_eq {d : ℕ} (s : Finset (FormLabel d)) :
    s.card = formHolomorphicDegree s + formAntiholomorphicDegree s := by
  have h (i : FormLabel d) : i.val % 2 = 1 ↔ i.val % 2 ≠ 0 := by
    have hlt := Nat.mod_lt i.val (by decide : 0 < 2)
    omega
  simpa only [formHolomorphicDegree, formAntiholomorphicDegree, h] using
    (s.card_filter_add_card_filter_not (fun i => i.val % 2 = 0)).symm

private theorem standardCommutator {d p q : ℕ} {x : FormAlgebra d} (hx : x ∈ forms d p q) :
    standardLower d (standardRaise d x) - standardRaise d (standardLower d x) =
      ((d : ℂ) - (p : ℂ) - (q : ℂ)) • x := by
  induction hx using Submodule.span_induction with
  | mem x hx =>
    obtain ⟨⟨s, hp, hq⟩, rfl⟩ := hx
    change _ - _ = ((d : ℂ) - (p : ℂ) - (q : ℂ)) • exteriorFormBasis d s
    have hs : s.card = p + q := (labelCount_eq s).trans (congrArg₂ (· + ·) hp hq)
    rw [standardCommutator_basis, hs, Nat.cast_add, sub_sub]
  | zero => simp
  | add x y hx hy ihx ihy =>
    simp only [map_add, smul_add, ← ihx, ← ihy]
    abel
  | smul c x hx ih =>
    simp only [map_smul, ← smul_sub, ih, smul_smul, mul_comm c]

private theorem standardRaise_mem {d p q : ℕ} {x : FormAlgebra d} (hx : x ∈ forms d p q) :
    standardRaise d x ∈ forms d (p + 1) (q + 1) := by
  rw [standardRaise_apply]
  simpa [Nat.add_comm] using wedge_mem_forms
    (matrixForm_mem_forms (1 : Matrix (Fin d) (Fin d) ℂ)) hx

def standardExteriorCoords (d : ℕ) :
    FormAlgebra d ≃ₗ[ℂ] EuclideanSpace ℂ (Finset (FormLabel d)) :=
  ((exteriorFormBasis d).repr.trans (Finsupp.linearEquivFunOnFinite ℂ ℂ _)).trans
    (EuclideanSpace.equiv (Finset (FormLabel d)) ℂ).symm.toLinearEquiv

private theorem standardExteriorCoords_basis {d : ℕ} (s : Finset (FormLabel d)) :
    standardExteriorCoords d (exteriorFormBasis d s) = EuclideanSpace.single s 1 := by
  ext t
  simp [standardExteriorCoords, Module.Basis.repr_self, PiLp.single_apply]

def standardExteriorInner {d : ℕ} (x y : FormAlgebra d) : ℂ :=
  inner ℂ (standardExteriorCoords d x) (standardExteriorCoords d y)

private theorem standardExteriorInner_basis {d : ℕ} (s t : Finset (FormLabel d)) :
    standardExteriorInner (exteriorFormBasis d s) (exteriorFormBasis d t) =
      if s = t then 1 else 0 := by
  simp [standardExteriorInner, standardExteriorCoords_basis, EuclideanSpace.inner_single_left,
    PiLp.single_apply]

private theorem slotBasis_match {d : ℕ} (i : Fin d) (s t : Finset (FormLabel d)) :
    (Disjoint (slotLabels i) s ∧ slotLabels i ∪ s = t) ↔
    (slotLabels i ⊆ t ∧ s = t \ slotLabels i) := by
  constructor
  · rintro ⟨h, rfl⟩
    refine ⟨Finset.subset_union_left, ?_⟩
    ext a
    by_cases ha : a ∈ slotLabels i
    · have hn : a ∉ s := Finset.disjoint_left.mp h ha
      simp [ha, hn]
    · simp [ha]
  · rintro ⟨h, rfl⟩
    refine ⟨Finset.disjoint_left.mpr (fun _ ha hb => (Finset.mem_sdiff.mp hb).2 ha), ?_⟩
    ext a
    by_cases ha : a ∈ slotLabels i
    · simp [ha, h ha]
    · simp [ha]

private theorem slotAdjoint_basis {d : ℕ} (i : Fin d) (s t : Finset (FormLabel d)) :
    standardExteriorInner (insertSlot i (exteriorFormBasis d s)) (exteriorFormBasis d t) =
      standardExteriorInner (exteriorFormBasis d s) (deleteSlot i (exteriorFormBasis d t)) := by
  rw [insertSlot_basis, deleteSlot_basis]
  have h := slotBasis_match i s t
  have hzeroL (z : FormAlgebra d) : standardExteriorInner 0 z = 0 := by simp [standardExteriorInner]
  have hzeroR (z : FormAlgebra d) : standardExteriorInner z 0 = 0 := by simp [standardExteriorInner]
  by_cases hf : Disjoint (slotLabels i) s <;> by_cases hs : slotLabels i ⊆ t
  · have he : slotLabels i ∪ s = t ↔ s = t \ slotLabels i := by simpa [hf, hs] using h
    simp only [ite_eq_left hf, ite_eq_left hs, standardExteriorInner_basis, he]
  · have he : slotLabels i ∪ s ≠ t := fun he => hs (h.mp ⟨hf, he⟩).1
    simp only [ite_eq_left hf, ite_eq_right hs, standardExteriorInner_basis, ite_eq_right he, hzeroR]
  · have he : s ≠ t \ slotLabels i := fun he => hf (h.mpr ⟨hs, he⟩).1
    simp only [ite_eq_right hf, ite_eq_left hs, standardExteriorInner_basis, ite_eq_right he, hzeroL]
  · simp only [ite_eq_right hf, ite_eq_right hs, hzeroL, hzeroR]

private theorem slotAdjoint {d : ℕ} (i : Fin d) (x y : FormAlgebra d) :
    standardExteriorInner (insertSlot i x) y = standardExteriorInner x (deleteSlot i y) := by
  have hx : x ∈ Submodule.span ℂ (Set.range (exteriorFormBasis d)) := by
    rw [(exteriorFormBasis d).span_eq]
    trivial
  induction hx using Submodule.span_induction generalizing y with
  | mem x hx =>
    obtain ⟨s, rfl⟩ := hx
    have hy : y ∈ Submodule.span ℂ (Set.range (exteriorFormBasis d)) := by
      rw [(exteriorFormBasis d).span_eq]
      trivial
    induction hy using Submodule.span_induction with
    | mem y hy =>
      obtain ⟨t, rfl⟩ := hy
      exact slotAdjoint_basis i s t
    | zero => simp [standardExteriorInner]
    | add y z hy hz ihy ihz =>
      simp only [standardExteriorInner, map_add, inner_add_right] at ihy ihz ⊢
      rw [ihy, ihz]
    | smul c y hy ih =>
      simp only [standardExteriorInner, map_smul, inner_smul_right] at ih ⊢
      rw [ih]
  | zero => simp [standardExteriorInner]
  | add u v hu hv ihu ihv =>
    simp only [standardExteriorInner, map_add, inner_add_left] at ihu ihv ⊢
    rw [ihu y, ihv y]
  | smul c u hu ih =>
    simp only [standardExteriorInner, map_smul, inner_smul_left] at ih ⊢
    rw [ih y]

private theorem standardAdjoint {d : ℕ} (x y : FormAlgebra d) :
    standardExteriorInner (standardRaise d x) y = standardExteriorInner x (standardLower d y) := by
  simp only [standardRaise, standardLower, standardExteriorInner, LinearMap.smul_apply,
    LinearMap.sum_apply, map_smul, map_sum, inner_smul_left, inner_smul_right, sum_inner, inner_sum]
  have hh : (starRingEnd ℂ) Complex.I = -Complex.I := by simp
  rw [hh]
  apply congrArg (fun t : ℂ => (-Complex.I) * t)
  exact Finset.sum_congr rfl (fun i _ => slotAdjoint i x y)

private theorem eraseSlot_degree {d : ℕ} (s : Finset (FormLabel d)) (i : Fin d)
    (hi : slotLabels i ⊆ s) :
    formHolomorphicDegree (s \ slotLabels i) = formHolomorphicDegree s - 1 ∧
    formAntiholomorphicDegree (s \ slotLabels i) = formAntiholomorphicDegree s - 1 := by
  have he : (dzLabel i).val % 2 = 0 := by simp [dzLabel]
  have ho : (dbarLabel i).val % 2 = 1 := by simp [dbarLabel, Nat.add_mod]
  have hZ : dzLabel i ∈ s.filter (fun x => x.val % 2 = 0) :=
    Finset.mem_filter.mpr ⟨hi (by simp [slotLabels]), he⟩
  have hB : dbarLabel i ∈ s.filter (fun x => x.val % 2 = 1) :=
    Finset.mem_filter.mpr ⟨hi (by simp [slotLabels]), ho⟩
  have hFZ : (s \ slotLabels i).filter (fun x => x.val % 2 = 0) =
      (s.filter (fun x => x.val % 2 = 0)).erase (dzLabel i) := by
    ext x
    by_cases hx : x.val % 2 = 0
    · have hn : x ≠ dbarLabel i := fun hn => by subst x; omega
      simp [slotLabels, hx, hn, and_comm]
    · simp [hx]
  have hFB : (s \ slotLabels i).filter (fun x => x.val % 2 = 1) =
      (s.filter (fun x => x.val % 2 = 1)).erase (dbarLabel i) := by
    ext x
    by_cases hx : x.val % 2 = 1
    · have hn : x ≠ dzLabel i := fun hn => by subst x; omega
      simp [slotLabels, hx, hn, and_comm]
    · simp [hx]
  constructor
  · rw [formHolomorphicDegree, hFZ, Finset.card_erase_of_mem hZ]
    rfl
  · rw [formAntiholomorphicDegree, hFB, Finset.card_erase_of_mem hB]
    rfl

private theorem deleteSlot_mem {d p q : ℕ} (i : Fin d) {x : FormAlgebra d}
    (hx : x ∈ forms d p q) : deleteSlot i x ∈ forms d (p - 1) (q - 1) := by
  induction hx using Submodule.span_induction with
  | mem x hx =>
    obtain ⟨⟨s, hp, hq⟩, rfl⟩ := hx
    change deleteSlot i (exteriorFormBasis d s) ∈ _
    rw [deleteSlot_basis]
    by_cases h : slotLabels i ⊆ s
    · rw [ite_eq_left h]
      obtain ⟨hz, hb⟩ := eraseSlot_degree s i h
      simpa only [hz, hb, hp, hq] using exteriorFormBasis_mem_forms (s \ slotLabels i)
    · simp [h]
  | zero => simp
  | add x y hx hy ihx ihy =>
    rw [map_add]
    exact Submodule.add_mem _ ihx ihy
  | smul c x hx ih =>
    rw [map_smul]
    exact Submodule.smul_mem _ c ih

private theorem standardLower_mem {d p q : ℕ} {x : FormAlgebra d} (hx : x ∈ forms d p q) :
    standardLower d x ∈ forms d (p - 1) (q - 1) := by
  simp only [standardLower, LinearMap.smul_apply, LinearMap.sum_apply]
  exact Submodule.smul_mem _ _ (Submodule.sum_mem _ fun i _ => deleteSlot_mem i hx)

private theorem raisePow_mem {d p q : ℕ} {x : FormAlgebra d} (hx : x ∈ forms d p q) (n : ℕ) :
    (standardRaise d ^ n) x ∈ forms d (p + n) (q + n) := by
  induction n with
  | zero => simpa using hx
  | succ n ih =>
    rw [pow_succ', Module.End.mul_apply]
    exact standardRaise_mem ih

private theorem lower_raise_primitive {d p q : ℕ} {x : FormAlgebra d}
    (hx : x ∈ forms d p q) (hDx : standardLower d x = 0) (n : ℕ) :
    standardLower d ((standardRaise d ^ (n + 1)) x) =
      (((n + 1 : ℕ) : ℂ) * ((d : ℂ) - (p : ℂ) - (q : ℂ) - (n : ℂ))) •
      ((standardRaise d ^ n) x) := by
  induction n with
  | zero =>
    simpa [hDx] using standardCommutator hx
  | succ n ih =>
    let L := standardRaise d
    let Λ := standardLower d
    let y := (L ^ (n+1)) x
    have hY : y ∈ forms d (p + (n+1)) (q + (n+1)) := raisePow_mem hx (n+1)
    have hcomm := sub_eq_iff_eq_add.mp (standardCommutator hY)
    have hy : L ((L ^ n) x) = y := by rw [← Module.End.mul_apply, ← pow_succ']
    change Λ ((L ^ (n + 1 + 1)) x) = _
    rw [pow_succ' L (n+1), Module.End.mul_apply]
    change Λ (L y) = _
    rw [hcomm]
    change _ • y + L (Λ y) = _
    change Λ y = _ at ih
    rw [ih, map_smul, hy, ← add_smul]
    push_cast
    congr 1
    ring

private theorem exteriorInner_self_eq_zero {d : ℕ} {x : FormAlgebra d}
    (h : standardExteriorInner x x = 0) : x = 0 := by
  apply (standardExteriorCoords d).injective
  rw [map_zero]
  exact inner_self_eq_zero.mp h

private theorem primitive_string_end {d p q : ℕ} {x : FormAlgebra d}
    (hx : x ∈ forms d p q) (hDx : standardLower d x = 0) (hdegree : p + q ≤ d) :
    (standardRaise d ^ (d - (p + q) + 1)) x = 0 := by
  let n := d - (p + q)
  have hmu : (d : ℂ) - (p : ℂ) - (q : ℂ) - (n : ℂ) = 0 := by
    rw [show (n : ℂ) = (d : ℂ) - ((p+q : ℕ) : ℂ) from Nat.cast_sub hdegree, Nat.cast_add]
    ring
  have hD := lower_raise_primitive hx hDx n
  rw [hmu, mul_zero, zero_smul] at hD
  apply exteriorInner_self_eq_zero
  have ha := standardAdjoint ((standardRaise d ^ n) x) ((standardRaise d ^ (n+1)) x)
  rw [hD] at ha
  rw [show standardRaise d ((standardRaise d ^ n) x) = (standardRaise d ^ (n+1)) x by
    rw [pow_succ', Module.End.mul_apply]] at ha
  simpa [standardExteriorInner] using ha


private theorem standardGrade_split {d p q : ℕ} {x : FormAlgebra d}
    (hx : x ∈ forms d (p+1) (q+1)) :
    ∃ y ∈ forms d p q, ∃ z ∈ forms d (p+1) (q+1),
      standardLower d z = 0 ∧ x = standardRaise d y + z := by
  let e := standardExteriorCoords d
  let K := (forms d p q).map (e.toLinearMap.comp (standardRaise d))
  have hS : e x ∈ K ⊔ Kᗮ := by
    rw [K.isCompl_orthogonal.sup_eq_top]
    trivial
  obtain ⟨a, ha, b, hb, hab⟩ := Submodule.mem_sup.mp hS
  obtain ⟨y, hy, hya⟩ := ha
  let z := e.symm b
  have hsplit : x = standardRaise d y + z := by
    apply e.injective
    rw [map_add, LinearEquiv.apply_symm_apply]
    exact (hya ▸ hab).symm
  have hz : z ∈ forms d (p+1) (q+1) := by
    have he : z = x - standardRaise d y := by rw [hsplit]; abel
    rw [he]
    exact Submodule.sub_mem _ hx (standardRaise_mem hy)
  have hD : standardLower d z ∈ forms d p q := by
    simpa using standardLower_mem hz
  have hK : e (standardRaise d (standardLower d z)) ∈ K :=
    ⟨standardLower d z, hD, rfl⟩
  have hz0 : standardLower d z = 0 := by
    apply exteriorInner_self_eq_zero
    rw [← standardAdjoint]
    change inner ℂ (e (standardRaise d (standardLower d z))) (e z) = 0
    rw [LinearEquiv.apply_symm_apply]
    exact (K.mem_orthogonal b).mp hb _ hK
  exact ⟨y, hy, z, hz, hz0, hsplit⟩

private theorem standardLower_axis {d p q : ℕ} {x : FormAlgebra d}
    (hx : x ∈ forms d p q) (haxis : p = 0 ∨ q = 0) : standardLower d x = 0 := by
  have hDel (i : Fin d) : deleteSlot i x = 0 := by
    induction hx using Submodule.span_induction with
    | mem x hx =>
      obtain ⟨⟨s, hp, hq⟩, rfl⟩ := hx
      change deleteSlot i (exteriorFormBasis d s) = 0
      rw [deleteSlot_basis]
      apply ite_eq_right
      intro hs
      rcases haxis with h | h
      · have hm : dzLabel i ∈ s.filter (fun a => a.val % 2 = 0) :=
          Finset.mem_filter.mpr ⟨hs (by simp [slotLabels]), by simp [dzLabel]⟩
        have hpos := Finset.card_pos.mpr ⟨_, hm⟩
        change 0 < formHolomorphicDegree s at hpos
        omega
      · have hm : dbarLabel i ∈ s.filter (fun a => a.val % 2 = 1) :=
          Finset.mem_filter.mpr ⟨hs (by simp [slotLabels]), by simp [dbarLabel, Nat.add_mod]⟩
        have hpos := Finset.card_pos.mpr ⟨_, hm⟩
        change 0 < formAntiholomorphicDegree s at hpos
        omega
    | zero => simp
    | add x y hx hy ihx ihy => simp [map_add, ihx, ihy]
    | smul c x hx ih => simp [map_smul, ih]
  simp [standardLower, LinearMap.sum_apply, hDel]

private theorem primitive_above_middle {d p q : ℕ} {x : FormAlgebra d}
    (hx : x ∈ forms d p q) (hDx : standardLower d x = 0) (hd : d < p + q) :
    x = 0 := by
  by_contra hn
  have h := standardAdjoint x (standardRaise d x)
  have hD : standardLower d (standardRaise d x) = ((d : ℂ) - p - q) • x := by
    simpa using lower_raise_primitive hx hDx 0
  rw [hD] at h
  simp only [standardExteriorInner, map_smul, inner_smul_right] at h
  have hreal := congrArg Complex.re h
  simp only [Complex.mul_re, Complex.sub_re, Complex.sub_im, Complex.natCast_re,
    Complex.natCast_im, sub_zero, zero_mul, sub_zero] at hreal
  have hn' : standardExteriorCoords d x ≠ 0 := by
    intro he
    apply hn
    exact (standardExteriorCoords d).injective (by simpa using he)
  have hpos := (re_inner_self_pos (𝕜 := ℂ)).mpr hn'
  have hnon := inner_self_nonneg (𝕜 := ℂ)
    (x := standardExteriorCoords d (standardRaise d x))
  have hneg : (d : ℝ) - p - q < 0 := by exact_mod_cast (show (d : ℤ) - p - q < 0 by omega)
  change 0 < (inner ℂ (standardExteriorCoords d x) (standardExteriorCoords d x)).re at hpos
  change 0 ≤ (inner ℂ (standardExteriorCoords d (standardRaise d x))
    (standardExteriorCoords d (standardRaise d x))).re at hnon
  linarith [mul_neg_of_neg_of_pos hneg hpos]

private theorem primitive_power_injective {d p q : ℕ} {x : FormAlgebra d}
    (hx : x ∈ forms d p q) (hDx : standardLower d x = 0) {k : ℕ} (hk : p + q + k ≤ d)
    (hz : (standardRaise d ^ k) x = 0) : x = 0 := by
  induction k with
  | zero => simpa using hz
  | succ k ih =>
    have h := lower_raise_primitive hx hDx k
    rw [hz, map_zero] at h
    have hn : ((k + 1 : ℕ) : ℂ) ≠ 0 := by exact_mod_cast (Nat.succ_ne_zero k)
    have hc : (d : ℂ) - (p : ℂ) - (q : ℂ) - (k : ℂ) ≠ 0 := by
      intro he
      have hr := congrArg Complex.re he
      simp only [Complex.sub_re, Complex.natCast_re, Complex.zero_re] at hr
      have hlt : ((p + q + k : ℕ) : ℝ) < d := by exact_mod_cast (show p + q + k < d by omega)
      push_cast at hlt
      linarith
    exact ih (by omega) ((smul_eq_zero.mp h.symm).resolve_left (mul_ne_zero hn hc))

private theorem primitive_power_vanishes {d p q : ℕ} {x : FormAlgebra d}
    (hx : x ∈ forms d p q) (hDx : standardLower d x = 0) {k : ℕ} (hk : d < p+q+k) :
    (standardRaise d ^ k) x = 0 := by
  by_cases hd : p+q ≤ d
  · obtain ⟨r, hr⟩ := Nat.exists_eq_add_of_le (show d-(p+q)+1 ≤ k by omega)
    rw [hr, Nat.add_comm (d-(p+q)+1) r, pow_add, Module.End.mul_apply,
      primitive_string_end hx hDx hd, map_zero]
  · rw [primitive_above_middle hx hDx (by omega), map_zero]

private theorem standardStrings_span {d p q : ℕ} {x : FormAlgebra d}
    (hx : x ∈ forms d p q) :
    ∃ f : ℕ → FormAlgebra d, (∀ k ≤ min p q,
      f k ∈ forms d (p-k) (q-k) ∧ standardLower d (f k) = 0) ∧
      x = ∑ k ∈ Finset.range (min p q + 1), (standardRaise d ^ k) (f k) := by
  let axis (a b : ℕ) (y : FormAlgebra d) (hy : y ∈ forms d a b) (ha : a = 0 ∨ b = 0) :
      ∃ f : ℕ → FormAlgebra d, (∀ k ≤ min a b,
        f k ∈ forms d (a-k) (b-k) ∧ standardLower d (f k) = 0) ∧
        y = ∑ k ∈ Finset.range (min a b + 1), (standardRaise d ^ k) (f k) := by
    have hm : min a b = 0 := by omega
    refine ⟨fun _ => y, ?_, ?_⟩
    · intro k hk
      obtain rfl : k = 0 := by omega
      exact ⟨by simpa using hy, standardLower_axis hy ha⟩
    · simp [hm]
  induction p generalizing q x with
  | zero => exact axis 0 q x hx (Or.inl rfl)
  | succ p ih =>
    cases q with
    | zero => exact axis (p+1) 0 x hx (Or.inr rfl)
    | succ q =>
      obtain ⟨y, hy, z, hz, hDz, rfl⟩ := standardGrade_split hx
      obtain ⟨f, hf, hsum⟩ := ih hy
      let g : ℕ → FormAlgebra d := fun k => k.casesOn z f
      have hm : min (p+1) (q+1) = min p q + 1 := by omega
      refine ⟨g, ?_, ?_⟩
      · intro k hk
        cases k with
        | zero => exact ⟨by simpa [g] using hz, hDz⟩
        | succ k =>
          have hk' : k ≤ min p q := by omega
          simpa only [g, Nat.succ_sub_succ_eq_sub] using hf k hk'
      · rw [hm, Finset.sum_range_succ']
        simp only [g, pow_zero, Module.End.one_apply]
        rw [hsum, map_sum]
        congr 1
        exact Finset.sum_congr rfl fun k _ => by
          rw [pow_succ', Module.End.mul_apply]

private theorem standardAdjointPow {d : ℕ} (k : ℕ) (x y : FormAlgebra d) :
    standardExteriorInner ((standardRaise d ^ k) x) y =
      standardExteriorInner x ((standardLower d ^ k) y) := by
  induction k generalizing y with
  | zero => simp
  | succ k ih =>
    rw [pow_succ' (standardRaise d), pow_succ (standardLower d), Module.End.mul_apply,
      Module.End.mul_apply, standardAdjoint, ih]

private theorem standardExteriorInner_zero_symm {d : ℕ} {x y : FormAlgebra d} :
    standardExteriorInner x y = 0 ↔ standardExteriorInner y x = 0 :=
  inner_eq_zero_symm

private theorem lowerPow_raisePow_primitive {d p q : ℕ} {x : FormAlgebra d}
    (hx : x ∈ forms d p q) (hDx : standardLower d x = 0) {a b : ℕ} (hab : a ≤ b) :
    ∃ c : ℂ, (standardLower d ^ a) ((standardRaise d ^ b) x) =
      c • ((standardRaise d ^ (b-a)) x) := by
  induction a generalizing b with
  | zero => exact ⟨1, by simp⟩
  | succ a ih =>
    cases b with
    | zero => omega
    | succ b =>
      obtain ⟨c, hc⟩ := ih (show a ≤ b by omega)
      rw [pow_succ (standardLower d), Module.End.mul_apply,
        lower_raise_primitive hx hDx b, map_smul, hc, smul_smul, Nat.succ_sub_succ_eq_sub]
      exact ⟨_, rfl⟩

private theorem standardOrthogonal_strings {d p q : ℕ} {x y : FormAlgebra d}
    (hy : y ∈ forms d p q) (hDx : standardLower d x = 0) (hDy : standardLower d y = 0)
    {a b : ℕ} (hab : a < b) :
    standardExteriorInner ((standardRaise d ^ a) x) ((standardRaise d ^ b) y) = 0 := by
  obtain ⟨c, hc⟩ := lowerPow_raisePow_primitive hy hDy hab.le
  rw [standardAdjointPow, hc]
  simp only [standardExteriorInner, map_smul, inner_smul_right]
  apply mul_eq_zero_of_right
  obtain ⟨k, hk⟩ := Nat.exists_eq_succ_of_ne_zero (show b-a ≠ 0 by omega)
  change standardExteriorInner x ((standardRaise d ^ (b-a)) y) = 0
  rw [hk, pow_succ', Module.End.mul_apply, standardExteriorInner_zero_symm, standardAdjoint, hDx]
  simp [standardExteriorInner]

private theorem standardOrthogonal_sum_zero {d : ℕ} (s : Finset ℕ)
    (f : ℕ → FormAlgebra d)
    (hpair : ∀ i ∈ s, ∀ j ∈ s, i < j → standardExteriorInner (f i) (f j) = 0)
    (hsum : ∑ i ∈ s, f i = 0) :
    ∀ i ∈ s, f i = 0 := by
  intro i hi
  apply exteriorInner_self_eq_zero
  have h : ∑ j ∈ s, standardExteriorInner (f j) (f i) = 0 := by
    change ∑ j ∈ s, inner ℂ (standardExteriorCoords d (f j)) (standardExteriorCoords d (f i)) = 0
    rw [← sum_inner, ← map_sum, hsum, map_zero, inner_zero_left]
  rw [Finset.sum_eq_single i] at h
  · exact h
  · intro j hj hji
    rcases lt_or_gt_of_ne hji with hjlt | hilt
    · exact hpair _ hj _ hi hjlt
    · exact standardExteriorInner_zero_symm.mp (hpair _ hi _ hj hilt)
  · intro hin
    exact False.elim (hin hi)

private theorem standardStrings_terms_zero {d p q : ℕ} (m : ℕ) (f : ℕ → FormAlgebra d)
    (hf : ∀ k ≤ min p q, f k ∈ forms d (p-k) (q-k) ∧ standardLower d (f k) = 0)
    (hsum : ∑ k ∈ Finset.range (min p q + 1), (standardRaise d ^ (m+k)) (f k) = 0) :
    ∀ k ≤ min p q, (standardRaise d ^ (m+k)) (f k) = 0 := by
  have h := standardOrthogonal_sum_zero (Finset.range (min p q + 1))
    (fun k => (standardRaise d ^ (m+k)) (f k)) ?_ hsum
  · intro k hk
    exact h k (Finset.mem_range.mpr (by omega))
  · intro i hi j hj hij
    have hi' := hf i (by have := Finset.mem_range.mp hi; omega)
    have hj' := hf j (by have := Finset.mem_range.mp hj; omega)
    exact standardOrthogonal_strings hj'.1 hi'.2 hj'.2 (by omega)

private theorem standardRaise_shift_sum {d : ℕ} (m : ℕ) (s : Finset ℕ)
    (f : ℕ → FormAlgebra d) :
    (standardRaise d ^ m) (∑ k ∈ s, (standardRaise d ^ k) (f k)) =
      ∑ k ∈ s, (standardRaise d ^ (m+k)) (f k) := by
  rw [map_sum]
  exact Finset.sum_congr rfl fun k _ => by rw [pow_add, Module.End.mul_apply]

private theorem standardLefschetz_injective {d p q m : ℕ} {x : FormAlgebra d}
    (hx : x ∈ forms d p q) (hm : p+q+m ≤ d) (hw : (standardRaise d ^ m) x = 0) :
    x = 0 := by
  obtain ⟨f, hf, hsum⟩ := standardStrings_span hx
  have hshift := hw
  rw [hsum, standardRaise_shift_sum] at hshift
  have hzero := standardStrings_terms_zero m f hf hshift
  rw [hsum]
  apply Finset.sum_eq_zero
  intro k hk
  have hpq : k ≤ min p q := by have := Finset.mem_range.mp hk; omega
  have hbound : p-k+(q-k)+(m+k) ≤ d := by omega
  rw [primitive_power_injective (hf k hpq).1 (hf k hpq).2 hbound (hzero k hpq), map_zero]

private theorem standardLefschetz_surjective {d p q m : ℕ} {x : FormAlgebra d}
    (hm : d = p+q+m) (hx : x ∈ forms d (p+m) (q+m)) :
    ∃ y ∈ forms d p q, (standardRaise d ^ m) y = x := by
  obtain ⟨f, hf, hsum⟩ := standardStrings_span hx
  let s := Finset.range (min (p+m) (q+m) + 1)
  let g : ℕ → FormAlgebra d := fun k =>
    if m ≤ k then (standardRaise d ^ (k-m)) (f k) else 0
  refine ⟨∑ k ∈ s, g k, Submodule.sum_mem _ ?_, ?_⟩
  · intro k hk
    have hk' : k ≤ min (p+m) (q+m) := by
      have := Finset.mem_range.mp hk
      omega
    by_cases hmk : m ≤ k
    · simp only [g, ite_eq_left hmk]
      have ha : p+m-k+(k-m) = p := by omega
      have hb : q+m-k+(k-m) = q := by omega
      simpa only [ha, hb] using raisePow_mem (hf k hk').1 (k-m)
    · simp [g, hmk]
  · rw [map_sum, hsum]
    apply Finset.sum_congr rfl
    intro k hk
    have hk' : k ≤ min (p+m) (q+m) := by
      have := Finset.mem_range.mp hk
      omega
    by_cases hmk : m ≤ k
    · rw [show g k = _ from ite_eq_left hmk, ← Module.End.mul_apply, ← pow_add,
        Nat.add_sub_of_le hmk]
    · rw [show g k = 0 from ite_eq_right hmk, map_zero]
      exact (primitive_power_vanishes (hf k hk').1 (hf k hk').2 (by omega)).symm

theorem standardPrimitive_iff {d p q : ℕ} {x : FormAlgebra d}
    (hx : x ∈ forms d p q) (hd : p+q ≤ d) :
    standardLower d x = 0 ↔ (standardRaise d ^ (d-(p+q)+1)) x = 0 := by
  refine ⟨fun h => primitive_string_end hx h hd, ?_⟩
  intro hvanish
  obtain ⟨f, hf, heq⟩ := standardStrings_span hx
  rw [heq, standardRaise_shift_sum] at hvanish
  have hzero := standardStrings_terms_zero (d-(p+q)+1) f hf hvanish
  have hpos : ∀ k ≤ min p q, k ≠ 0 → f k = 0 := by
    intro k hk hn
    exact primitive_power_injective (hf k hk).1 (hf k hk).2 (by omega) (hzero k hk)
  have hxf : x = f 0 := by
    rw [heq, Finset.sum_eq_single 0]
    · simp
    · intro k hk hn
      have hk' := Finset.mem_range.mp hk
      rw [hpos k (by omega) hn, map_zero]
    · exact fun h => False.elim (h (by simp))
  rw [hxf]
  exact (hf 0 (Nat.zero_le _)).2

/-- The primitive string indices reaching bidegree (p,q) in dimension d.
The index is the number of raises from the primitive bidegree. -/
def lefschetzStringIndices (d p q : ℕ) : Finset ℕ :=
  (Finset.range (min p q + 1)).filter fun k => p+q ≤ d+k

@[simp] theorem mem_lefschetzStringIndices {d p q k : ℕ} :
    k ∈ lefschetzStringIndices d p q ↔ k ≤ min p q ∧ p+q ≤ d+k := by
  simp [lefschetzStringIndices]

private theorem standardStrings_direct {d p q : ℕ} {x : FormAlgebra d} (hx : x ∈ forms d p q) :
    ∃! f : ℕ → FormAlgebra d,
      (∀ k ∈ lefschetzStringIndices d p q,
        f k ∈ forms d (p-k) (q-k) ∧ standardLower d (f k) = 0) ∧
      (∀ k ∉ lefschetzStringIndices d p q, f k = 0) ∧
      x = ∑ k ∈ lefschetzStringIndices d p q, (standardRaise d ^ k) (f k) := by
  obtain ⟨f, hf, hsum⟩ := standardStrings_span hx
  let s := lefschetzStringIndices d p q
  let g : ℕ → FormAlgebra d := fun k => if k ∈ s then f k else 0
  have hg : ∀ k ∈ s, g k ∈ forms d (p-k) (q-k) ∧ standardLower d (g k) = 0 := by
    intro k hk
    simpa [g, hk] using hf k (mem_lefschetzStringIndices.mp hk).1
  have hsumg : x = ∑ k ∈ s, (standardRaise d ^ k) (g k) := by
    rw [hsum]
    change _ = ∑ k ∈ (Finset.range (min p q+1)).filter (fun k => p+q ≤ d+k), _
    rw [Finset.sum_filter]
    apply Finset.sum_congr rfl
    intro k hk
    have hkle : k ≤ min p q := Nat.lt_succ_iff.mp (Finset.mem_range.mp hk)
    by_cases hl : p+q ≤ d+k
    · have hks : k ∈ s := mem_lefschetzStringIndices.mpr ⟨hkle, hl⟩
      simp [hl, g, hks]
    · rw [ite_eq_right hl]
      exact primitive_power_vanishes (hf k hkle).1 (hf k hkle).2 (by omega)
  refine ⟨g, ⟨hg, fun k hk => ite_eq_right hk, hsumg⟩, ?_⟩
  rintro v ⟨hv, hvzero, hsumv⟩
  have hpair : ∀ i ∈ s, ∀ j ∈ s, i < j →
      standardExteriorInner ((standardRaise d ^ i) (v i - g i))
        ((standardRaise d ^ j) (v j - g j)) = 0 := by
    intro i hi j hj hij
    exact standardOrthogonal_strings (Submodule.sub_mem _ (hv j hj).1 (hg j hj).1)
      (by rw [map_sub, (hv i hi).2, (hg i hi).2, sub_zero])
      (by rw [map_sub, (hv j hj).2, (hg j hj).2, sub_zero]) hij
  have hs : ∑ k ∈ s, (standardRaise d ^ k) (v k - g k) = 0 := by
    simp only [map_sub, Finset.sum_sub_distrib]
    rw [← hsumv, ← hsumg, sub_self]
  have hz := standardOrthogonal_sum_zero s _ hpair hs
  funext k
  by_cases hk : k ∈ s
  · rw [← sub_eq_zero]
    have hmem := mem_lefschetzStringIndices.mp hk
    exact primitive_power_injective (Submodule.sub_mem _ (hv k hk).1 (hg k hk).1)
      (by rw [map_sub, (hv k hk).2, (hg k hk).2, sub_zero]) (by omega) (hz k hk)
  · rw [hvzero k hk, show g k = 0 from ite_eq_right hk]

private def formLabelSplit (d : ℕ) : FormLabel d ≃ Fin d ⊕ Fin d where
  toFun a :=
    if a.val % 2 = 0 then Sum.inl ⟨a.val/2, by omega⟩
    else Sum.inr ⟨a.val/2, by omega⟩
  invFun := Sum.elim dzLabel dbarLabel
  left_inv a := by
    by_cases ha : a.val % 2 = 0 <;> simp only [ha, ite_true, ite_false, Sum.elim_inl, Sum.elim_inr]
    all_goals apply Fin.ext; simp only [dzLabel, dbarLabel]; omega
  right_inv a := by
    cases a with
    | inl i =>
      have h : (2*i.val)%2 = 0 := by omega
      simp only [Sum.elim_inl, dzLabel, h, ite_true, Sum.inl.injEq]
      apply Fin.ext
      simp only
      omega
    | inr i =>
      have h : ¬ (2*i.val+1)%2 = 0 := by omega
      simp only [Sum.elim_inr, dbarLabel, h, ite_false, Sum.inr.injEq]
      apply Fin.ext
      simp only
      omega

private theorem formLabelSplit_dz {d : ℕ} (i : Fin d) : formLabelSplit d (dzLabel i) = Sum.inl i :=
  (formLabelSplit d).apply_symm_apply (Sum.inl i)

private theorem formLabelSplit_dbar {d : ℕ} (i : Fin d) : formLabelSplit d (dbarLabel i) = Sum.inr i :=
  (formLabelSplit d).apply_symm_apply (Sum.inr i)

private def holVector {d : ℕ} (i : Fin d) : FormVectors d := Finsupp.single (dzLabel i) 1
private def antiVector {d : ℕ} (i : Fin d) : FormVectors d := Finsupp.single (dbarLabel i) 1

private def coframeVectors {d : ℕ} (C : Matrix (Fin d) (Fin d) ℂ) :
    FormVectors d →ₗ[ℂ] FormVectors d :=
  (Finsupp.basisSingleOne : Module.Basis (FormLabel d) ℂ (FormVectors d)).constr ℂ fun j =>
    Sum.elim (fun i => ∑ a, C a i • holVector a)
      (fun i => ∑ a, star (C a i) • antiVector a) (formLabelSplit d j)

private theorem coframeVectors_hol {d : ℕ} (C : Matrix (Fin d) (Fin d) ℂ) (i : Fin d) :
    coframeVectors C (holVector i) = ∑ a, C a i • holVector a := by
  change coframeVectors C ((Finsupp.basisSingleOne : Module.Basis (FormLabel d) ℂ
    (FormVectors d)) (dzLabel i)) = _
  simp only [coframeVectors, Module.Basis.constr_basis, formLabelSplit_dz, Sum.elim_inl]

private theorem coframeVectors_anti {d : ℕ} (C : Matrix (Fin d) (Fin d) ℂ) (i : Fin d) :
    coframeVectors C (antiVector i) = ∑ a, star (C a i) • antiVector a := by
  change coframeVectors C ((Finsupp.basisSingleOne : Module.Basis (FormLabel d) ℂ
    (FormVectors d)) (dbarLabel i)) = _
  simp only [coframeVectors, Module.Basis.constr_basis, formLabelSplit_dbar, Sum.elim_inr]

private theorem coframeVectors_ext {d : ℕ} {F G : FormVectors d →ₗ[ℂ] FormVectors d}
    (hH : ∀ i, F (holVector i) = G (holVector i))
    (hA : ∀ i, F (antiVector i) = G (antiVector i)) : F = G := by
  apply (Finsupp.basisSingleOne : Module.Basis (FormLabel d) ℂ (FormVectors d)).ext
  intro j
  obtain ⟨s, rfl⟩ := (formLabelSplit d).symm.surjective j
  cases s with
  | inl i => exact hH i
  | inr i => exact hA i

private theorem coframeVectors_one (d : ℕ) :
    coframeVectors (1 : Matrix (Fin d) (Fin d) ℂ) = LinearMap.id := by
  apply coframeVectors_ext
  · intro i
    rw [coframeVectors_hol]
    simp [Matrix.one_apply]
  · intro i
    rw [coframeVectors_anti]
    simp [Matrix.one_apply, apply_ite]

private theorem coframeVectors_comp {d : ℕ} (C D : Matrix (Fin d) (Fin d) ℂ) :
    (coframeVectors C).comp (coframeVectors D) = coframeVectors (C*D) := by
  apply coframeVectors_ext
  · intro i
    simp only [LinearMap.comp_apply, coframeVectors_hol, map_sum, map_smul, Finset.smul_sum,
      smul_smul, Matrix.mul_apply, Finset.sum_smul]
    rw [Finset.sum_comm]
    exact Finset.sum_congr rfl fun a _ =>
      Finset.sum_congr rfl fun b _ => by rw [mul_comm]
  · intro i
    simp only [LinearMap.comp_apply, coframeVectors_anti, map_sum, map_smul, Finset.smul_sum,
      smul_smul, Matrix.mul_apply, star_sum, star_mul, Finset.sum_smul]
    rw [Finset.sum_comm]

/-- The algebra map for the complex coframe change and its conjugate. -/
def coframeMap {d : ℕ} (C : Matrix (Fin d) (Fin d) ℂ) :
    FormAlgebra d →ₐ[ℂ] FormAlgebra d := ExteriorAlgebra.map (coframeVectors C)

theorem coframeMap_dz {d : ℕ} (C : Matrix (Fin d) (Fin d) ℂ) (i : Fin d) :
    coframeMap C (dz i) = ∑ a, C a i • dz a := by
  change ExteriorAlgebra.map _ (ExteriorAlgebra.ι ℂ (holVector i)) = _
  rw [ExteriorAlgebra.map_apply_ι, coframeVectors_hol, map_sum]
  simp only [map_smul, holVector, dz]

theorem coframeMap_dbar {d : ℕ} (C : Matrix (Fin d) (Fin d) ℂ) (i : Fin d) :
    coframeMap C (dbar i) = ∑ a, star (C a i) • dbar a := by
  change ExteriorAlgebra.map _ (ExteriorAlgebra.ι ℂ (antiVector i)) = _
  rw [ExteriorAlgebra.map_apply_ι, coframeVectors_anti, map_sum]
  simp only [map_smul, antiVector, dbar]

theorem coframeMap_leftInverse {d : ℕ} {C D : Matrix (Fin d) (Fin d) ℂ}
    (h : D*C = 1) : Function.LeftInverse (coframeMap D) (coframeMap C) := by
  apply ExteriorAlgebra.leftInverse_map_iff.mpr
  have he : (coframeVectors D).comp (coframeVectors C) = LinearMap.id := by
    rw [coframeVectors_comp, h, coframeVectors_one]
  exact DFunLike.congr_fun he

private theorem coframeMap_label_mem {d : ℕ} (C : Matrix (Fin d) (Fin d) ℂ) (j : FormLabel d) :
    coframeMap C (labelGenerator j) ∈
      forms d (if j.val % 2 = 0 then 1 else 0) (if j.val % 2 = 1 then 1 else 0) := by
  obtain ⟨s, rfl⟩ := (formLabelSplit d).symm.surjective j
  cases s with
  | inl i =>
    change coframeMap C (dz i) ∈
      forms d (if (dzLabel i).val % 2 = 0 then 1 else 0)
        (if (dzLabel i).val % 2 = 1 then 1 else 0)
    rw [coframeMap_dz]
    have h : (dzLabel i).val % 2 = 0 := by simp [dzLabel]
    simp only [h, ite_true, Nat.zero_ne_one, ite_false]
    exact Submodule.sum_mem _ fun a _ => Submodule.smul_mem _ _ (dz_mem_forms a)
  | inr i =>
    change coframeMap C (dbar i) ∈
      forms d (if (dbarLabel i).val % 2 = 0 then 1 else 0)
        (if (dbarLabel i).val % 2 = 1 then 1 else 0)
    rw [coframeMap_dbar]
    have h : (dbarLabel i).val % 2 = 1 := by simp [dbarLabel, Nat.add_mod]
    simp only [h, Nat.one_ne_zero, ite_false, ite_true]
    exact Submodule.sum_mem _ fun a _ => Submodule.smul_mem _ _ (dbar_mem_forms a)

private theorem coframeMap_prod_mem {d : ℕ} (C : Matrix (Fin d) (Fin d) ℂ)
    (s : List (FormLabel d)) :
    (s.map fun i => coframeMap C (labelGenerator i)).prod ∈
      forms d (s.countP fun i => decide (i.val % 2 = 0))
        (s.countP fun i => decide (i.val % 2 = 1)) := by
  induction s with
  | nil =>
    let ω : forms d 1 1 := ⟨matrixForm C, matrixForm_mem_forms C⟩
    simpa using formPower11_mem ω 0
  | cons i s ih =>
    have h := wedge_mem_forms (coframeMap_label_mem C i) ih
    simp only [List.map_cons, List.prod_cons, List.countP_cons]
    by_cases h0 : i.val % 2 = 0 <;> by_cases h1 : i.val % 2 = 1 <;>
      simpa [h0, h1, Nat.add_comm] using h

private theorem countP_sort {d : ℕ} (s : Finset (FormLabel d))
    (f : FormLabel d → Prop) [DecidablePred f] :
    (s.sort (· ≤ ·)).countP (fun j => decide (f j)) = (s.filter f).card := by
  rw [List.countP_eq_length_filter, ← Finset.length_sort (r := (· ≤ ·))]
  apply List.Perm.length_eq
  apply (List.perm_ext_iff_of_nodup ((s.sort_nodup (· ≤ ·)).filter _)
    ((s.filter f).sort_nodup (· ≤ ·))).mpr
  simp

private theorem coframeMap_basis {d : ℕ} (C : Matrix (Fin d) (Fin d) ℂ)
    (s : Finset (FormLabel d)) :
    coframeMap C (exteriorFormBasis d s) ∈
      forms d (formHolomorphicDegree s) (formAntiholomorphicDegree s) := by
  have he : exteriorFormBasis d s = ((s.sort (· ≤ ·)).map labelGenerator).prod := by
    rw [← maskedLabels_product, List.ofFn_eq_map]
    unfold maskedLabel
    rw [product_mask_eq_filter, finRange_filter_finset]
  rw [he, map_list_prod, List.map_map]
  simpa only [Function.comp_def, countP_sort, formHolomorphicDegree, formAntiholomorphicDegree]
    using coframeMap_prod_mem C (s.sort (· ≤ ·))

theorem coframeMap_mem {d p q : ℕ} (C : Matrix (Fin d) (Fin d) ℂ) {x : FormAlgebra d}
    (hx : x ∈ forms d p q) : coframeMap C x ∈ forms d p q := by
  induction hx using Submodule.span_induction with
  | mem x hx =>
    obtain ⟨⟨s, hs, ht⟩, rfl⟩ := hx
    simpa only [hs, ht] using coframeMap_basis C s
  | zero => simp
  | add u v hu hv ihu ihv => rw [map_add]; exact Submodule.add_mem _ ihu ihv
  | smul a u hu ih => rw [map_smul]; exact Submodule.smul_mem _ a ih

theorem coframeMap_identityForm {d : ℕ} (C : Matrix (Fin d) (Fin d) ℂ) :
    coframeMap C (matrixForm (1 : Matrix (Fin d) (Fin d) ℂ)) = matrixForm (C*Cᴴ) := by
  rw [matrixForm_identity, matrixForm]
  simp only [map_smul, map_sum, map_mul, coframeMap_dz, coframeMap_dbar,
    Finset.sum_mul, Finset.mul_sum, smul_mul_smul_comm, Matrix.mul_apply,
    Matrix.conjTranspose_apply, Finset.sum_smul]
  apply congrArg (fun x : FormAlgebra d => Complex.I • x)
  let G (i a b : Fin d) := (C a i * star (C b i)) • (dz a * dbar b)
  change (∑ i, ∑ b, ∑ a, G i a b) = ∑ a, ∑ b, ∑ i, G i a b
  calc
    _ = ∑ i, ∑ a, ∑ b, G i a b := Finset.sum_congr rfl fun i _ => Finset.sum_comm
    _ = ∑ a, ∑ i, ∑ b, G i a b := Finset.sum_comm
    _ = _ := Finset.sum_congr rfl fun a _ => Finset.sum_comm

/-- Exterior multiplication by the positive Hermitian form, on the full exterior algebra. -/
def lefschetzWedge {d : ℕ} (H : Matrix (Fin d) (Fin d) ℂ) : Module.End ℂ (FormAlgebra d) :=
  wedgeLeft (matrixForm H)

theorem lefschetzWedge_pow_apply {d : ℕ} (H : Matrix (Fin d) (Fin d) ℂ)
    (k : ℕ) (x : FormAlgebra d) : (lefschetzWedge H ^ k) x = matrixForm H ^ k * x := by
  induction k with
  | zero => simp
  | succ k ih => rw [pow_succ' (lefschetzWedge H), Module.End.mul_apply, ih, pow_succ', mul_assoc]; rfl

theorem positiveCoframe {d : ℕ} {H : Matrix (Fin d) (Fin d) ℂ} (hH : H.PosDef) :
    let C := CFC.sqrt H
    C * Cᴴ = H ∧ C⁻¹ * C = 1 ∧ C * C⁻¹ = 1 := by
  let C := CFC.sqrt H
  have hs : C * C = H := CFC.sqrt_mul_sqrt_self H hH.posSemidef.nonneg
  have hc : C.IsHermitian := (Matrix.nonneg_iff_posSemidef.mp (CFC.sqrt_nonneg H)).isHermitian
  have hu : IsUnit C := isUnit_of_mul_isUnit_left (hs ▸ hH.isUnit)
  have hd : IsUnit C.det := (Matrix.isUnit_iff_isUnit_det C).mp hu
  exact ⟨hc.eq ▸ hs, C.nonsing_inv_mul hd, C.mul_nonsing_inv hd⟩

/-- Contraction in the coframe obtained from the positive square root. -/
def lefschetzContraction {d : ℕ} (H : Matrix (Fin d) (Fin d) ℂ) :
    Module.End ℂ (FormAlgebra d) :=
  let C := CFC.sqrt H
  (coframeMap C).toLinearMap.comp ((standardLower d).comp (coframeMap C⁻¹).toLinearMap)

/-- The exterior inner product of the coframe obtained from the positive square root. -/
def lefschetzInner {d : ℕ} (H : Matrix (Fin d) (Fin d) ℂ) (x y : FormAlgebra d) : ℂ :=
  standardExteriorInner (coframeMap (CFC.sqrt H)⁻¹ x) (coframeMap (CFC.sqrt H)⁻¹ y)

private theorem coframeMap_raise {d : ℕ} {C H : Matrix (Fin d) (Fin d) ℂ} (hC : C*Cᴴ = H)
    (x : FormAlgebra d) :
    coframeMap C (standardRaise d x) = lefschetzWedge H (coframeMap C x) := by
  rw [standardRaise_apply, map_mul, coframeMap_identityForm, hC]
  rfl

theorem coframeMap_raisePow {d : ℕ} {C H : Matrix (Fin d) (Fin d) ℂ} (hC : C*Cᴴ = H)
    (k : ℕ) (x : FormAlgebra d) :
    coframeMap C ((standardRaise d ^ k) x) = (lefschetzWedge H ^ k) (coframeMap C x) := by
  induction k with
  | zero => simp
  | succ k ih => rw [pow_succ' (standardRaise d), pow_succ' (lefschetzWedge H),
      Module.End.mul_apply, Module.End.mul_apply, coframeMap_raise hC, ih]

private theorem coframeMap_inverse_raisePow {d : ℕ} {C H : Matrix (Fin d) (Fin d) ℂ}
    (hC : C*Cᴴ = H) (hl : C⁻¹*C = 1) (hr : C*C⁻¹ = 1) (k : ℕ) (x : FormAlgebra d) :
    coframeMap C⁻¹ ((lefschetzWedge H ^ k) x) = (standardRaise d ^ k) (coframeMap C⁻¹ x) := by
  rw [← coframeMap_leftInverse hr x, ← coframeMap_raisePow hC, coframeMap_leftInverse hl]
  rw [coframeMap_leftInverse hr]

theorem lefschetzWedge_adjunction {d : ℕ} {H : Matrix (Fin d) (Fin d) ℂ} (hH : H.PosDef)
    (x y : FormAlgebra d) :
    lefschetzInner H (lefschetzWedge H x) y =
      lefschetzInner H x (lefschetzContraction H y) := by
  obtain ⟨hC, hl, hr⟩ := positiveCoframe hH
  change standardExteriorInner (coframeMap (CFC.sqrt H)⁻¹ (lefschetzWedge H x)) _ = _
  rw [← pow_one (lefschetzWedge H), coframeMap_inverse_raisePow hC hl hr, pow_one, standardAdjoint]
  change _ = standardExteriorInner _ (coframeMap (CFC.sqrt H)⁻¹
    (coframeMap (CFC.sqrt H) (standardLower d (coframeMap (CFC.sqrt H)⁻¹ y))))
  rw [coframeMap_leftInverse hl]

/-- Membership in the primitive kernel, in degrees at or below the middle degree. -/
def lefschetzPrimitive {d : ℕ} (H : Matrix (Fin d) (Fin d) ℂ) (p q : ℕ) (x : FormAlgebra d) :
    Prop :=
  (lefschetzWedge H ^ (d-(p+q)+1)) x = 0

theorem lefschetzPrimitive_iff_contraction {d p q : ℕ} {H : Matrix (Fin d) (Fin d) ℂ}
    (hH : H.PosDef) {x : FormAlgebra d} (hx : x ∈ forms d p q) (hd : p+q ≤ d) :
    lefschetzPrimitive H p q x ↔ lefschetzContraction H x = 0 := by
  obtain ⟨hC, hl, hr⟩ := positiveCoframe hH
  let C := CFC.sqrt H
  have hEq : ∀ y : FormAlgebra d, coframeMap C⁻¹ y = 0 ↔ y = 0 := by
    intro y
    exact ⟨fun e => (coframeMap_leftInverse hr).injective (e.trans (map_zero _).symm),
      fun e => by rw [e, map_zero]⟩
  have hCon : ∀ y : FormAlgebra d, coframeMap C y = 0 ↔ y = 0 := by
    intro y
    exact ⟨fun e => (coframeMap_leftInverse hl).injective (e.trans (map_zero _).symm),
      fun e => by rw [e, map_zero]⟩
  change (lefschetzWedge H ^ _) x = 0 ↔ coframeMap C (standardLower d (coframeMap C⁻¹ x)) = 0
  rw [hCon, ← hEq ((lefschetzWedge H ^ _) x), coframeMap_inverse_raisePow hC hl hr]
  exact (standardPrimitive_iff (coframeMap_mem C⁻¹ hx) hd).symm

private theorem lefschetzWedge_mem {d p q : ℕ} (H : Matrix (Fin d) (Fin d) ℂ) (k : ℕ)
    {x : FormAlgebra d} (hx : x ∈ forms d p q) :
    (lefschetzWedge H ^ k) x ∈ forms d (p+k) (q+k) := by
  rw [lefschetzWedge_pow_apply]
  let ω : forms d 1 1 := ⟨matrixForm H, matrixForm_mem_forms H⟩
  simpa only [Nat.add_comm] using wedge_mem_forms (formPower11_mem ω k) hx

theorem lefschetzWedge_injOn {d p q : ℕ} {H : Matrix (Fin d) (Fin d) ℂ} (hH : H.PosDef)
    (k : ℕ) (hk : p+q+k ≤ d) :
    Set.InjOn (lefschetzWedge H ^ k) (forms d p q : Set (FormAlgebra d)) := by
  intro x hx y hy he
  obtain ⟨hC, hl, hr⟩ := positiveCoframe hH
  have hz : (lefschetzWedge H ^ k) (x-y) = 0 := by rw [map_sub, he, sub_self]
  apply sub_eq_zero.mp
  apply (coframeMap_leftInverse hr).injective
  rw [map_zero]
  apply standardLefschetz_injective (coframeMap_mem _ (Submodule.sub_mem _ hx hy)) hk
  rw [← coframeMap_inverse_raisePow hC hl hr, hz, map_zero]

theorem classicalHardLefschetz {d p q : ℕ} {H : Matrix (Fin d) (Fin d) ℂ}
    (hH : H.PosDef) (hd : p+q ≤ d) :
    Set.BijOn (lefschetzWedge H ^ (d-(p+q))) (forms d p q : Set (FormAlgebra d))
      (forms d (d-q) (d-p) : Set (FormAlgebra d)) := by
  let k := d-(p+q)
  have hpk : p+k = d-q := by omega
  have hqk : q+k = d-p := by omega
  refine ⟨fun x hx => ?_, lefschetzWedge_injOn hH k (by omega), ?_⟩
  · change (lefschetzWedge H ^ k) x ∈ forms d (d-q) (d-p)
    simpa only [hpk, hqk] using lefschetzWedge_mem H k hx
  · intro x hx
    change x ∈ forms d (d-q) (d-p) at hx
    rw [← hpk, ← hqk] at hx
    obtain ⟨hC, hl, hr⟩ := positiveCoframe hH
    let C := CFC.sqrt H
    obtain ⟨y, hy, he⟩ := standardLefschetz_surjective (m := k) (by omega)
      (coframeMap_mem C⁻¹ hx)
    refine ⟨coframeMap C y, coframeMap_mem C hy, ?_⟩
    rw [← coframeMap_raisePow hC, he, coframeMap_leftInverse hr]

/-- The coefficients of the primitive strings reaching one exterior bidegree. -/
def LefschetzDecomposition {d : ℕ} (H : Matrix (Fin d) (Fin d) ℂ) (p q : ℕ)
    (x : FormAlgebra d) (f : ℕ → FormAlgebra d) : Prop :=
  (∀ k ∈ lefschetzStringIndices d p q,
    f k ∈ forms d (p-k) (q-k) ∧ lefschetzPrimitive H (p-k) (q-k) (f k)) ∧
  (∀ k ∉ lefschetzStringIndices d p q, f k = 0) ∧
  x = ∑ k ∈ lefschetzStringIndices d p q, (lefschetzWedge H ^ k) (f k)

private theorem lefschetzDecompose {d p q : ℕ} {H : Matrix (Fin d) (Fin d) ℂ} (hH : H.PosDef)
    {x : FormAlgebra d} (hx : x ∈ forms d p q) :
    ∃! f, LefschetzDecomposition H p q x f := by
  obtain ⟨hC, hl, hr⟩ := positiveCoframe hH
  let C := CFC.sqrt H
  change C*Cᴴ = H at hC
  change C⁻¹*C = 1 at hl
  change C*C⁻¹ = 1 at hr
  obtain ⟨f, ⟨hf, hfzero, hsum⟩, huniq⟩ := standardStrings_direct (coframeMap_mem C⁻¹ hx)
  let g : ℕ → FormAlgebra d := fun k => coframeMap C (f k)
  refine ⟨g, ⟨?_, ?_, ?_⟩, ?_⟩
  · intro k hk
    have hm := mem_lefschetzStringIndices.mp hk
    refine ⟨coframeMap_mem C (hf k hk).1, ?_⟩
    rw [lefschetzPrimitive_iff_contraction hH (coframeMap_mem C (hf k hk).1)
      (show p-k+(q-k) ≤ d by omega)]
    change coframeMap C (standardLower d (coframeMap C⁻¹ (coframeMap C (f k)))) = 0
    rw [coframeMap_leftInverse hl, (hf k hk).2, map_zero]
  · intro k hk
    change coframeMap C (f k) = 0
    rw [hfzero k hk, map_zero]
  · have he := congrArg (coframeMap C) hsum
    change coframeMap C (coframeMap C⁻¹ x) = _ at he
    rw [coframeMap_leftInverse hr, map_sum] at he
    refine he.trans (Finset.sum_congr rfl ?_)
    intro k _
    exact coframeMap_raisePow hC k (f k)
  · intro v hv
    obtain ⟨hv, hvzero, hsumv⟩ := hv
    let w : ℕ → FormAlgebra d := fun k => coframeMap C⁻¹ (v k)
    have hw : w = f := by
      apply huniq w
      refine ⟨?_, ?_, ?_⟩
      · intro k hk
        have hm := mem_lefschetzStringIndices.mp hk
        refine ⟨coframeMap_mem C⁻¹ (hv k hk).1, ?_⟩
        have hker := (lefschetzPrimitive_iff_contraction hH (hv k hk).1
          (show p-k+(q-k) ≤ d by omega)).mp (hv k hk).2
        change coframeMap C (standardLower d (w k)) = 0 at hker
        exact (coframeMap_leftInverse hl).injective (hker.trans (map_zero _).symm)
      · intro k hk
        change coframeMap C⁻¹ (v k) = 0
        rw [hvzero k hk, map_zero]
      · have he := congrArg (coframeMap C⁻¹) hsumv
        change coframeMap C⁻¹ x = coframeMap C⁻¹ (∑ k ∈ lefschetzStringIndices d p q,
          (lefschetzWedge H ^ k) (v k)) at he
        rw [map_sum] at he
        refine he.trans (Finset.sum_congr rfl ?_)
        intro k _
        exact coframeMap_inverse_raisePow hC hl hr k (v k)
    funext k
    have he := congrFun hw k
    change coframeMap C⁻¹ (v k) = f k at he
    change v k = coframeMap C (f k)
    rw [← he, coframeMap_leftInverse hr]

theorem lefschetzStrings_orthogonal {d p q : ℕ} {H : Matrix (Fin d) (Fin d) ℂ} (hH : H.PosDef)
    {x : FormAlgebra d} {f : ℕ → FormAlgebra d} (hf : LefschetzDecomposition H p q x f)
    {i j : ℕ} (hi : i ∈ lefschetzStringIndices d p q) (hj : j ∈ lefschetzStringIndices d p q)
    (hij : i < j) :
    lefschetzInner H ((lefschetzWedge H ^ i) (f i)) ((lefschetzWedge H ^ j) (f j)) = 0 := by
  obtain ⟨hC, hl, hr⟩ := positiveCoframe hH
  let C := CFC.sqrt H
  have hker (k : ℕ) (hk : k ∈ lefschetzStringIndices d p q) :
      standardLower d (coframeMap C⁻¹ (f k)) = 0 := by
    have hm := mem_lefschetzStringIndices.mp hk
    have he := (lefschetzPrimitive_iff_contraction hH (hf.1 k hk).1
      (show p-k+(q-k) ≤ d by omega)).mp (hf.1 k hk).2
    change coframeMap C (standardLower d (coframeMap C⁻¹ (f k))) = 0 at he
    exact (coframeMap_leftInverse hl).injective (he.trans (map_zero _).symm)
  unfold lefschetzInner
  rw [coframeMap_inverse_raisePow hC hl hr, coframeMap_inverse_raisePow hC hl hr]
  exact standardOrthogonal_strings (coframeMap_mem C⁻¹ (hf.1 j hj).1)
    (hker i hi) (hker j hj) hij

/-- The primitive kernel in the exterior algebra is the Li quotient primitive kernel
for the identity annihilator, repeated continuation, and the same positive reference. -/
theorem lefschetzPrimitive_quotient {d p q : ℕ} (H : Matrix (Fin d) (Fin d) ℂ)
    (x : forms d p q) :
    let ω : forms d 1 1 := ⟨matrixForm H, matrixForm_mem_forms H⟩
    let C : forms d (d-(p+q)) (d-(p+q)) := ⟨ω.val ^ (d-(p+q)), formPower11_mem ω _⟩
    (Submodule.Quotient.mk x : quotientHR d p q (1 : FormAlgebra d)) ∈
      quotientMixedPrimitive (1 : FormAlgebra d) C ω ↔ lefschetzPrimitive H p q x.val := by
  dsimp only
  rw [quotientMixedPrimitive_mk, one_mul, lefschetzPrimitive, lefschetzWedge_pow_apply, pow_succ]

/-- The positive Hermitian hard Lefschetz theorem and the direct primitive strings.
The primitive vectors are the exact power kernel and the adjoint contraction kernel. -/
theorem classicalLefschetzStrings {d : ℕ} {H : Matrix (Fin d) (Fin d) ℂ}
    (hH : H.PosDef) (p q : ℕ) :
    (∀ x ∈ forms d p q, ∃! f, LefschetzDecomposition H p q x f) ∧
    (p+q ≤ d → Set.BijOn (lefschetzWedge H ^ (d-(p+q))) (forms d p q : Set (FormAlgebra d))
      (forms d (d-q) (d-p) : Set (FormAlgebra d))) ∧
    (p+q < d → Set.InjOn (lefschetzWedge H) (forms d p q : Set (FormAlgebra d))) ∧
    (p+q ≤ d → ∀ x ∈ forms d p q, lefschetzPrimitive H p q x ↔ lefschetzContraction H x = 0) ∧
    (∀ x y, lefschetzInner H (lefschetzWedge H x) y =
      lefschetzInner H x (lefschetzContraction H y)) ∧
    (∀ {x f}, LefschetzDecomposition H p q x f →
      ∀ {i j}, i ∈ lefschetzStringIndices d p q → j ∈ lefschetzStringIndices d p q →
      i < j →
      lefschetzInner H ((lefschetzWedge H ^ i) (f i)) ((lefschetzWedge H ^ j) (f j)) = 0) := by
  refine ⟨fun _ hx => lefschetzDecompose hH hx, classicalHardLefschetz hH, ?_,
    fun hd _ hx => lefschetzPrimitive_iff_contraction hH hx hd,
    lefschetzWedge_adjunction hH, fun {_ _} hf {_ _} hi hj hij => lefschetzStrings_orthogonal hH hf hi hj hij⟩
  intro h
  simpa only [pow_one] using lefschetzWedge_injOn hH (p := p) (q := q) 1 (by omega)

theorem lefschetz_dimension_zero :
    Set.BijOn (lefschetzWedge (1 : Matrix (Fin 0) (Fin 0) ℂ) ^ (0 : ℕ))
      (forms 0 0 0 : Set (FormAlgebra 0)) (forms 0 0 0 : Set (FormAlgebra 0)) := by
  exact classicalHardLefschetz Matrix.PosDef.one (by decide)

theorem lefschetz_middle_nonzero :
    ∃ x ∈ forms 1 1 0, x ≠ 0 ∧
      lefschetzPrimitive (1 : Matrix (Fin 1) (Fin 1) ℂ) 1 0 x := by
  let i : Fin 1 := 0
  refine ⟨dz i, dz_mem_forms i, ?_, ?_⟩
  · rw [dz, ← exteriorFormBasis_singleton]
    exact (exteriorFormBasis 1).ne_zero {dzLabel i}
  · change (lefschetzWedge (1 : Matrix (Fin 1) (Fin 1) ℂ) ^ 1) (dz i) = 0
    rw [pow_one]
    change matrixForm (1 : Matrix (Fin 1) (Fin 1) ℂ) * dz i = 0
    rw [← standardRaise_apply]
    simpa using primitive_string_end (dz_mem_forms i) (standardLower_axis (dz_mem_forms i) (Or.inr rfl))
      (show 1+0 ≤ 1 by decide)

end

end AnisotropicBarriers
