import MatrixDiscrepancyAnnihilatorExteriorQuotient
import MatrixDiscrepancyClassicalLefschetzStringsForAPositiveHermitianForm
import MatrixDiscrepancyWedgePowerAndDeterminant
import Mathlib.Data.Nat.Choose.Sum

open Matrix
open scoped BigOperators ComplexOrder MatrixOrder Matrix.Norms.L2Operator

namespace AnisotropicBarriers

noncomputable section

private def wedgeSliceSum {α : Type*} [DecidableEq α] (U : Finset α) (r : ℕ)
    (f : Finset α → ℂ) (A : Finset α) : ℂ :=
  ∑ S ∈ (U.powersetCard r).filter (A ⊆ ·), f S

private theorem wedgeSliceSum_extend {α : Type*} [DecidableEq α] (U A : Finset α)
    (r : ℕ) (f : Finset α → ℂ) :
    (∑ i ∈ U \ A, wedgeSliceSum U r f (insert i A)) =
      ((r - A.card : ℕ) : ℂ) * wedgeSliceSum U r f A := by
  simp only [wedgeSliceSum, Finset.sum_filter, Finset.mul_sum]
  rw [Finset.sum_comm]
  apply Finset.sum_congr rfl
  intro S hS
  obtain ⟨hSU, hScard⟩ := Finset.mem_powersetCard.mp hS
  by_cases hAS : A ⊆ S
  · simp only [Finset.insert_subset_iff, hAS, and_true, ite_true]
    rw [← Finset.sum_filter]
    have he : (U \ A).filter (· ∈ S) = S \ A := by
      ext i
      simp only [Finset.mem_filter, Finset.mem_sdiff]
      exact ⟨fun h => ⟨h.2, h.1.2⟩, fun h => ⟨⟨hSU h.1, h.2⟩, h.1⟩⟩
    simp [he, Finset.card_sdiff_of_subset hAS, hScard, nsmul_eq_mul]
  · simp [Finset.insert_subset_iff, hAS]

private theorem wedgeSliceSum_vanish {α : Type*} [DecidableEq α] (U : Finset α) (r : ℕ)
    (f : Finset α → ℂ)
    (h : ∀ A ⊆ U, A.card + 1 = r → wedgeSliceSum U r f A = 0)
    (A : Finset α) (hAU : A ⊆ U) (hAr : A.card < r) :
    wedgeSliceSum U r f A = 0 := by
  by_cases ha : A.card + 1 = r
  · exact h A hAU ha
  have hz : ∑ i ∈ U \ A, wedgeSliceSum U r f (insert i A) = 0 := by
    apply Finset.sum_eq_zero
    intro i hi
    obtain ⟨hiU, hiA⟩ := Finset.mem_sdiff.mp hi
    have his : insert i A ⊆ U := Finset.insert_subset_iff.mpr ⟨hiU, hAU⟩
    have hic : (insert i A).card = A.card + 1 := Finset.card_insert_of_notMem hiA
    exact wedgeSliceSum_vanish U r f h (insert i A) his (by omega)
  rw [wedgeSliceSum_extend] at hz
  exact (mul_eq_zero.mp hz).resolve_left (by
    exact_mod_cast (show r-A.card ≠ 0 by omega))
termination_by r - A.card
decreasing_by omega

/-- A homogeneous harmonic family on r-subsets changes by (-1)^r
when summed over the complement of an r-subset. -/
private theorem harmonicSubsetComplement {α : Type*} [DecidableEq α]
    (U B : Finset α) (r : ℕ) (f : Finset α → ℂ)
    (hBU : B ⊆ U) (hBr : B.card = r)
    (h : ∀ A ⊆ U, A.card + 1 = r → wedgeSliceSum U r f A = 0) :
    (∑ S ∈ ((U \ B).powersetCard r), f S) = (-1 : ℂ)^r * f B := by
  have hf : wedgeSliceSum U r f B = f B := by
    unfold wedgeSliceSum
    have he : (U.powersetCard r).filter (B ⊆ ·) = {B} := by
      ext S
      simp only [Finset.mem_filter, Finset.mem_powersetCard, Finset.mem_singleton]
      refine ⟨fun hS => (Finset.eq_of_subset_of_card_le hS.2 (by omega)).symm, ?_⟩
      rintro rfl
      exact ⟨⟨hBU, hBr⟩, fun _ h => h⟩
    rw [he, Finset.sum_singleton]
  have hleft : (∑ A ∈ B.powerset, (-1 : ℂ)^A.card * wedgeSliceSum U r f A) =
      (-1 : ℂ)^r * f B := by
    rw [Finset.sum_eq_single B]
    · rw [hBr, hf]
    · intro A hA hne
      have hAB := Finset.mem_powerset.mp hA
      have hc := Finset.card_lt_card (Finset.ssubset_iff_subset_ne.mpr ⟨hAB, hne⟩)
      rw [wedgeSliceSum_vanish U r f h A (hAB.trans hBU) (by omega), mul_zero]
    · exact fun hn => False.elim (hn (Finset.mem_powerset.mpr fun _ h => h))
  rw [← hleft]
  simp only [wedgeSliceSum, Finset.sum_filter, Finset.mul_sum]
  rw [Finset.sum_comm]
  symm
  have hfilter : (U \ B).powersetCard r =
      (U.powersetCard r).filter (fun S => Disjoint B S) := by
    ext S
    simp only [Finset.mem_powersetCard, Finset.mem_filter, Finset.subset_sdiff]
    rw [disjoint_comm]
    tauto
  rw [hfilter, Finset.sum_filter]
  apply Finset.sum_congr rfl
  intro S hS
  simp only [mul_ite, mul_zero, ← Finset.sum_filter, ← Finset.sum_mul]
  have he : B.powerset.filter (· ⊆ S) = (B ∩ S).powerset := by
    ext A
    simp only [Finset.mem_filter, Finset.mem_powerset, Finset.subset_inter_iff]
  rw [he]
  by_cases hd : Disjoint B S
  · rw [ite_eq_left hd, Finset.disjoint_iff_inter_eq_empty.mp hd]
    simp
  · rw [ite_eq_right hd]
    have hn : (B ∩ S).Nonempty := Finset.nonempty_iff_ne_empty.mpr
      (fun he => hd (Finset.disjoint_iff_inter_eq_empty.mpr he))
    have hz := congrArg (fun z : ℤ => (z : ℂ))
      (Finset.sum_powerset_neg_one_pow_card_of_nonempty hn)
    push_cast at hz
    rw [hz, zero_mul]

private def holSlots {d : ℕ} (s : Finset (FormLabel d)) : Finset (Fin d) :=
  Finset.univ.filter fun i => dzLabel i ∈ s

private def antiSlots {d : ℕ} (s : Finset (FormLabel d)) : Finset (Fin d) :=
  Finset.univ.filter fun i => dbarLabel i ∈ s

private def slottedLabels {d : ℕ} (Z B : Finset (Fin d)) : Finset (FormLabel d) :=
  Z.image dzLabel ∪ B.image dbarLabel

private theorem dzLabel_inj {d : ℕ} : Function.Injective (@dzLabel d) := by
  intro i j h
  have hv := congrArg Fin.val h
  simp only [dzLabel] at hv
  exact Fin.ext (by omega)

private theorem dbarLabel_inj {d : ℕ} : Function.Injective (@dbarLabel d) := by
  intro i j h
  have hv := congrArg Fin.val h
  simp only [dbarLabel] at hv
  exact Fin.ext (by omega)

private theorem dzLabel_ne_dbarLabel {d : ℕ} (i j : Fin d) : dzLabel i ≠ dbarLabel j := by
  intro h
  have hv := congrArg Fin.val h
  simp only [dzLabel, dbarLabel] at hv
  omega

private theorem label_cases {d : ℕ} (i : FormLabel d) :
    (∃ j, i = dzLabel j) ∨ (∃ j, i = dbarLabel j) := by
  let j : Fin d := ⟨i.val / 2, by have := i.isLt; omega⟩
  by_cases h : i.val % 2 = 0
  · exact Or.inl ⟨j, Fin.ext (by simp [j, dzLabel]; omega)⟩
  · exact Or.inr ⟨j, Fin.ext (by simp [j, dbarLabel]; omega)⟩

@[simp] private theorem dzLabel_mem_slottedLabels {d : ℕ} (Z B : Finset (Fin d)) (i : Fin d) :
    dzLabel i ∈ slottedLabels Z B ↔ i ∈ Z := by
  simp only [slottedLabels, Finset.mem_union, Finset.mem_image]
  constructor
  · rintro (⟨j, hj, he⟩ | ⟨j, hj, he⟩)
    · exact (dzLabel_inj he) ▸ hj
    · exact False.elim (dzLabel_ne_dbarLabel i j he.symm)
  · intro hi
    exact Or.inl ⟨i, hi, rfl⟩

@[simp] private theorem dbarLabel_mem_slottedLabels {d : ℕ} (Z B : Finset (Fin d)) (i : Fin d) :
    dbarLabel i ∈ slottedLabels Z B ↔ i ∈ B := by
  simp only [slottedLabels, Finset.mem_union, Finset.mem_image]
  constructor
  · rintro (⟨j, hj, he⟩ | ⟨j, hj, he⟩)
    · exact False.elim (dzLabel_ne_dbarLabel j i he)
    · exact (dbarLabel_inj he) ▸ hj
  · intro hi
    exact Or.inr ⟨i, hi, rfl⟩

@[simp] private theorem mem_holSlots {d : ℕ} {i : Fin d} {s : Finset (FormLabel d)} :
    i ∈ holSlots s ↔ dzLabel i ∈ s := by simp [holSlots]

@[simp] private theorem mem_antiSlots {d : ℕ} {i : Fin d} {s : Finset (FormLabel d)} :
    i ∈ antiSlots s ↔ dbarLabel i ∈ s := by simp [antiSlots]

@[simp] private theorem slottedLabels_hol_anti {d : ℕ} (s : Finset (FormLabel d)) :
    slottedLabels (holSlots s) (antiSlots s) = s := by
  ext j
  rcases label_cases j with ⟨i,rfl⟩ | ⟨i,rfl⟩ <;> simp

@[simp] private theorem holSlots_slottedLabels {d : ℕ} (Z B : Finset (Fin d)) :
    holSlots (slottedLabels Z B) = Z := by ext i; simp

@[simp] private theorem antiSlots_slottedLabels {d : ℕ} (Z B : Finset (Fin d)) :
    antiSlots (slottedLabels Z B) = B := by ext i; simp

private theorem holSlots_card {d : ℕ} (s : Finset (FormLabel d)) :
    (holSlots s).card = formHolomorphicDegree s := by
  unfold formHolomorphicDegree
  have he : (holSlots s).image dzLabel = s.filter (fun a => a.val % 2 = 0) := by
    ext j
    rcases label_cases j with ⟨i,rfl⟩ | ⟨i,rfl⟩
    · have hm : (dzLabel i).val % 2 = 0 := by simp [dzLabel]
      simp [Finset.mem_image, hm, dzLabel_inj.eq_iff]
    · have h : (dbarLabel i).val % 2 ≠ 0 := by simp [dbarLabel, Nat.add_mod]
      simp [h, Finset.mem_image, dzLabel_ne_dbarLabel]
  rw [← he, Finset.card_image_of_injective _ dzLabel_inj]

private theorem antiSlots_card {d : ℕ} (s : Finset (FormLabel d)) :
    (antiSlots s).card = formAntiholomorphicDegree s := by
  unfold formAntiholomorphicDegree
  have he : (antiSlots s).image dbarLabel = s.filter (fun a => a.val % 2 = 1) := by
    ext j
    rcases label_cases j with ⟨i,rfl⟩ | ⟨i,rfl⟩
    · have h : (dzLabel i).val % 2 ≠ 1 := by simp [dzLabel]
      have hn : ∀ a, dbarLabel a ≠ dzLabel i := fun a => (dzLabel_ne_dbarLabel i a).symm
      simp [h, Finset.mem_image, hn]
    · have hm : (dbarLabel i).val % 2 = 1 := by simp [dbarLabel, Nat.add_mod]
      simp [Finset.mem_image, hm, dbarLabel_inj.eq_iff]
  rw [← he, Finset.card_image_of_injective _ dbarLabel_inj]

private theorem slotLabels_disjoint_slotted {d : ℕ} (Z B : Finset (Fin d)) (i : Fin d) :
    Disjoint (slotLabels i) (slottedLabels Z B) ↔ i ∉ Z ∧ i ∉ B := by
  simp [slotLabels, Finset.disjoint_insert_left]

private theorem slotLabels_subset_slotted {d : ℕ} (Z B : Finset (Fin d)) (i : Fin d) :
    slotLabels i ⊆ slottedLabels Z B ↔ i ∈ Z ∧ i ∈ B := by
  simp [slotLabels, Finset.insert_subset_iff]

private theorem insertSlot_slottedLabels {d : ℕ} (Z B : Finset (Fin d)) (i : Fin d) :
    slotLabels i ∪ slottedLabels Z B = slottedLabels (insert i Z) (insert i B) := by
  ext j
  rcases label_cases j with ⟨a,rfl⟩ | ⟨a,rfl⟩
  · simp [slotLabels, dzLabel_inj.eq_iff, dzLabel_ne_dbarLabel]
  · simp [slotLabels, dbarLabel_inj.eq_iff, (dzLabel_ne_dbarLabel i a).symm]

private theorem eraseSlot_slottedLabels {d : ℕ} (Z B : Finset (Fin d)) (i : Fin d) :
    slottedLabels Z B \ slotLabels i = slottedLabels (Z.erase i) (B.erase i) := by
  ext j
  rcases label_cases j with ⟨a,rfl⟩ | ⟨a,rfl⟩
  · simp [slotLabels, dzLabel_inj.eq_iff, dzLabel_ne_dbarLabel, and_comm]
  · simp [slotLabels, dbarLabel_inj.eq_iff, (dzLabel_ne_dbarLabel i a).symm, and_comm]

private def formCoeff {d : ℕ} (s : Finset (FormLabel d)) : FormAlgebra d →ₗ[ℂ] ℂ :=
  (Finsupp.lapply s).comp (exteriorFormBasis d).repr.toLinearMap

@[simp] private theorem formCoeff_basis {d : ℕ} (s t : Finset (FormLabel d)) :
    formCoeff s (exteriorFormBasis d t) = if t = s then 1 else 0 :=
  (exteriorFormBasis d).repr_self_apply t s

private theorem insert_delete_match {α : Type*} [DecidableEq α] (P s t : Finset α) :
    (Disjoint P s ∧ P ∪ s = t) ↔ (P ⊆ t ∧ s = t \ P) := by
  constructor
  · rintro ⟨h, rfl⟩
    refine ⟨Finset.subset_union_left, ?_⟩
    ext a
    by_cases ha : a ∈ P
    · have hn : a ∉ s := Finset.disjoint_left.mp h ha
      simp [ha, hn]
    · simp [ha]
  · rintro ⟨h, rfl⟩
    refine ⟨Finset.disjoint_left.mpr (fun _ ha hb => (Finset.mem_sdiff.mp hb).2 ha), ?_⟩
    ext a
    by_cases ha : a ∈ P
    · simp [ha, h ha]
    · simp [ha]

private theorem deleteSlot_coeff {d : ℕ} (i : Fin d) (s : Finset (FormLabel d)) (x : FormAlgebra d) :
    formCoeff s (deleteSlot i x) =
      if Disjoint (slotLabels i) s then formCoeff (slotLabels i ∪ s) x else 0 := by
  let P := slotLabels i
  suffices h : (formCoeff s).comp (deleteSlot i) =
      if Disjoint P s then formCoeff (P ∪ s) else 0 by
    have e := DFunLike.congr_fun h x
    by_cases he : Disjoint (slotLabels i) s <;> simpa [P, he] using e
  apply (exteriorFormBasis d).ext
  intro t
  rw [LinearMap.comp_apply, deleteSlot_basis]
  have h := insert_delete_match (slotLabels i) s t
  by_cases hPt : slotLabels i ⊆ t <;> by_cases hPs : Disjoint (slotLabels i) s
  · have he : t \ slotLabels i = s ↔ t = slotLabels i ∪ s :=
      ⟨fun e => (h.mpr ⟨hPt, e.symm⟩).2.symm, fun e => (h.mp ⟨hPs, e.symm⟩).2.symm⟩
    simp [P, hPt, hPs, he]
  · have hne : t \ slotLabels i ≠ s := fun e => hPs (h.mpr ⟨hPt, e.symm⟩).1
    simp [P, hPt, hPs, hne]
  · have hne : t ≠ slotLabels i ∪ s := fun e => hPt (h.mp ⟨hPs, e.symm⟩).1
    simp [P, hPt, hPs, hne]
  · simp [P, hPt, hPs]

private def pairWedge {d : ℕ} (i : Fin d) : FormAlgebra d →ₗ[ℂ] FormAlgebra d where
  toFun x := (dz i * dbar i) * x
  map_add' x y := mul_add _ x y
  map_smul' c x := by simp

private theorem pairWedge_coeff {d : ℕ} (i : Fin d) (t : Finset (FormLabel d)) (x : FormAlgebra d) :
    formCoeff t (pairWedge i x) =
      if slotLabels i ⊆ t then formCoeff (t \ slotLabels i) x else 0 := by
  let P := slotLabels i
  suffices h : (formCoeff t).comp (pairWedge i) =
      if P ⊆ t then formCoeff (t \ P) else 0 by
    have e := DFunLike.congr_fun h x
    by_cases he : slotLabels i ⊆ t <;> simpa [P, he] using e
  apply (exteriorFormBasis d).ext
  intro s
  change formCoeff t (((dz i * dbar i) * exteriorFormBasis d s)) = _
  rw [wedgePair_basis]
  have h := insert_delete_match (slotLabels i) s t
  by_cases hPt : slotLabels i ⊆ t <;> by_cases hPs : Disjoint (slotLabels i) s <;>
    by_cases he : s = t \ slotLabels i <;> by_cases hf : slotLabels i ∪ s = t <;>
    simp_all [P]

private theorem standardLower_coeff {d : ℕ} (s : Finset (FormLabel d)) (x : FormAlgebra d) :
    formCoeff s (standardLower d x) =
      -Complex.I * ∑ i ∈ Finset.univ.filter (fun i => Disjoint (slotLabels i) s),
        formCoeff (slotLabels i ∪ s) x := by
  simp [standardLower, LinearMap.sum_apply, deleteSlot_coeff, Finset.sum_filter]

private theorem standardRaise_coeff {d : ℕ} (t : Finset (FormLabel d)) (x : FormAlgebra d) :
    formCoeff t (standardRaise d x) =
      Complex.I * ∑ i ∈ Finset.univ.filter (fun i => slotLabels i ⊆ t),
        formCoeff (t \ slotLabels i) x := by
  simp only [standardRaise, LinearMap.smul_apply, LinearMap.sum_apply]
  change formCoeff t (Complex.I • ∑ i : Fin d, pairWedge i x) = _
  simp [pairWedge_coeff, Finset.sum_filter]

private theorem wedgeSliceSum_insert {α : Type*} [DecidableEq α] (U A : Finset α)
    (r : ℕ) (f : Finset α → ℂ) (hAU : A ⊆ U) (hr : A.card+1 = r) :
    wedgeSliceSum U r f A = ∑ i ∈ U \ A, f (insert i A) := by
  symm
  unfold wedgeSliceSum
  refine Finset.sum_bij (fun i _ => insert i A) ?_ ?_ ?_ (fun _ _ => rfl)
  · intro i hi
    obtain ⟨hiU, hiA⟩ := Finset.mem_sdiff.mp hi
    exact Finset.mem_filter.mpr ⟨Finset.mem_powersetCard.mpr
      ⟨Finset.insert_subset_iff.mpr ⟨hiU, hAU⟩, (Finset.card_insert_of_notMem hiA).trans hr⟩,
      Finset.subset_insert _ _⟩
  · intro i hi j hj he
    have hm : i ∈ insert j A := he ▸ Finset.mem_insert_self i A
    exact (Finset.mem_insert.mp hm).resolve_right (Finset.mem_sdiff.mp hi).2
  · intro S hS
    obtain ⟨hm, hAS⟩ := Finset.mem_filter.mp hS
    obtain ⟨hSU, hSr⟩ := Finset.mem_powersetCard.mp hm
    have hlt : A.card < S.card := by omega
    have hne : (S \ A).Nonempty := Finset.sdiff_nonempty.mpr
      (fun hSA => (not_lt_of_ge (Finset.card_le_card hSA)) hlt)
    obtain ⟨i, hi⟩ := hne
    obtain ⟨hiS, hiA⟩ := Finset.mem_sdiff.mp hi
    refine ⟨i, Finset.mem_sdiff.mpr ⟨hSU hiS, hiA⟩, ?_⟩
    apply Finset.eq_of_subset_of_card_le (Finset.insert_subset_iff.mpr ⟨hiS,hAS⟩)
    rw [Finset.card_insert_of_notMem hiA, hr, hSr]

private theorem wedgeSliceSum_one_erase {α : Type*} [DecidableEq α] (B : Finset α)
    (r : ℕ) (f : Finset α → ℂ) :
    (∑ j ∈ B, ∑ F ∈ (B.erase j).powersetCard r, f F) =
      ((B.card-r : ℕ) : ℂ) * (∑ F ∈ B.powersetCard r, f F) := by
  have rewriteSet (j : α) : (B.erase j).powersetCard r =
      (B.powersetCard r).filter (fun F => j ∉ F) := by
    ext F
    simp only [Finset.mem_powersetCard, Finset.mem_filter, Finset.subset_erase]
    tauto
  simp only [rewriteSet, Finset.sum_filter, Finset.mul_sum]
  rw [Finset.sum_comm]
  apply Finset.sum_congr rfl
  intro F hF
  obtain ⟨hFB, hFr⟩ := Finset.mem_powersetCard.mp hF
  rw [← Finset.sum_filter]
  have hfilter : B.filter (· ∉ F) = B \ F := by ext j; simp
  simp [hfilter, Finset.card_sdiff_of_subset hFB, hFr, nsmul_eq_mul]

private def freeSlots {d : ℕ} (Z B : Finset (Fin d)) : Finset (Fin d) :=
  Finset.univ \ (Z ∪ B)

private theorem slice_labels_add_one {d : ℕ} (Z B F : Finset (Fin d)) (i : Fin d) :
    slotLabels i ∪ slottedLabels (Z ∪ F) (B ∪ F) =
      slottedLabels (Z ∪ insert i F) (B ∪ insert i F) := by
  rw [insertSlot_slottedLabels]
  congr 1 <;> ext j <;> simp

private theorem standardLower_slice {d : ℕ} {Z B F : Finset (Fin d)} (x : FormAlgebra d) :
    formCoeff (slottedLabels (Z ∪ F) (B ∪ F)) (standardLower d x) =
      -Complex.I * ∑ i ∈ freeSlots Z B \ F,
        formCoeff (slottedLabels (Z ∪ insert i F) (B ∪ insert i F)) x := by
  rw [standardLower_coeff]
  have h : Finset.univ.filter (fun i : Fin d =>
      Disjoint (slotLabels i) (slottedLabels (Z ∪ F) (B ∪ F))) = freeSlots Z B \ F := by
    ext i
    simp only [Finset.mem_filter, Finset.mem_univ, true_and, slotLabels_disjoint_slotted,
      Finset.mem_union, not_or, freeSlots, Finset.mem_sdiff]
    tauto
  rw [h]
  simp only [slice_labels_add_one]

private theorem standardLower_harmonic {d : ℕ} {Z B : Finset (Fin d)} (r : ℕ)
    {x : FormAlgebra d} (hx : standardLower d x = 0) :
    ∀ A ⊆ freeSlots Z B, A.card+1 = r →
      wedgeSliceSum (freeSlots Z B) r
        (fun F => formCoeff (slottedLabels (Z ∪ F) (B ∪ F)) x) A = 0 := by
  intro A hA hr
  rw [wedgeSliceSum_insert _ _ _ _ hA hr]
  have hc := standardLower_slice (Z := Z) (B := B) (F := A) x
  rw [hx, map_zero] at hc
  exact (mul_eq_zero.mp hc.symm).resolve_left (neg_ne_zero.mpr Complex.I_ne_zero)

private theorem standardRaise_slice {d : ℕ} {Z B F : Finset (Fin d)}
    (hZB : Disjoint Z B) (hF : F ⊆ freeSlots Z B) (x : FormAlgebra d) :
    formCoeff (slottedLabels (Z ∪ F) (B ∪ F)) (standardRaise d x) =
      Complex.I * ∑ i ∈ F, formCoeff (slottedLabels (Z ∪ F.erase i) (B ∪ F.erase i)) x := by
  rw [standardRaise_coeff]
  have hfilt : Finset.univ.filter (fun i : Fin d =>
      slotLabels i ⊆ slottedLabels (Z ∪ F) (B ∪ F)) = F := by
    ext i
    simp only [Finset.mem_filter, Finset.mem_univ, true_and, slotLabels_subset_slotted, Finset.mem_union]
    constructor
    · rintro ⟨hz | h, hb | h'⟩
      · exact False.elim (Finset.disjoint_left.mp hZB hz hb)
      · exact h'
      · exact h
      · exact h
    · intro h
      exact ⟨Or.inr h, Or.inr h⟩
  rw [hfilt]
  apply congrArg (fun a : ℂ => Complex.I * a)
  apply Finset.sum_congr rfl
  intro i hi
  rw [eraseSlot_slottedLabels]
  have hnot : i ∉ Z ∪ B := (Finset.mem_sdiff.mp (hF hi)).2
  have hZ : i ∉ Z := fun h => hnot (Finset.mem_union_left _ h)
  have hB : i ∉ B := fun h => hnot (Finset.mem_union_right _ h)
  have he (S : Finset (Fin d)) (hS : i ∉ S) : (S ∪ F).erase i = S ∪ F.erase i := by
    ext j
    by_cases hj : j = i <;> simp [hj, hS]
  rw [he Z hZ, he B hB]

private theorem standardRaise_pow_slice {d : ℕ} {Z B : Finset (Fin d)}
    (hZB : Disjoint Z B) (r m : ℕ) (x : FormAlgebra d) (F : Finset (Fin d))
    (hF : F ⊆ freeSlots Z B) (hc : F.card = r+m) :
    formCoeff (slottedLabels (Z ∪ F) (B ∪ F)) ((standardRaise d ^ m) x) =
      (Complex.I ^ m * (m.factorial : ℂ)) *
        ∑ T ∈ F.powersetCard r, formCoeff (slottedLabels (Z ∪ T) (B ∪ T)) x := by
  induction m generalizing F with
  | zero =>
    have hcard : F.card = r := by simpa using hc
    rw [pow_zero, Module.End.one_apply, ← hcard, Finset.powersetCard_self]
    simp
  | succ m ih =>
    rw [pow_succ' (standardRaise d), Module.End.mul_apply, standardRaise_slice hZB hF]
    let f : Finset (Fin d) → ℂ := fun T => formCoeff (slottedLabels (Z ∪ T) (B ∪ T)) x
    have hinner : ∀ i ∈ F,
        formCoeff (slottedLabels (Z ∪ F.erase i) (B ∪ F.erase i)) ((standardRaise d ^ m) x) =
          (Complex.I ^ m * (m.factorial : ℂ)) * ∑ T ∈ (F.erase i).powersetCard r, f T := by
      intro i hi
      exact ih (F.erase i) ((Finset.erase_subset i F).trans hF) (by
        rw [Finset.card_erase_of_mem hi]
        omega)
    rw [Finset.sum_congr rfl hinner, ← Finset.mul_sum, wedgeSliceSum_one_erase]
    have hc' : F.card-r = m+1 := by omega
    rw [hc', pow_succ, Nat.factorial_succ]
    push_cast
    ring

private theorem signedProd_move {d : ℕ} {α : Type*} (u v : α → FormAlgebra d)
    (odd : α → ℕ)
    (comm : ∀ i j, u j * v i = (-1 : ℂ) ^ (odd i * odd j) • (v i * u j))
    (i : α) (w : List α) :
    (w.map u).prod * v i = (-1 : ℂ) ^ (odd i * (w.map odd).sum) • (v i * (w.map u).prod) := by
  induction w with
  | nil => simp
  | cons j w ih =>
    simp only [List.map_cons, List.prod_cons, List.sum_cons, mul_add, pow_add]
    rw [mul_assoc, ih, mul_smul_comm, ← mul_assoc, comm, smul_mul_assoc, smul_smul,
      mul_comm ((-1 : ℂ) ^ (odd i * (w.map odd).sum)), mul_assoc]

private theorem signedProd_interleave {d : ℕ} {α : Type*} (u v : α → FormAlgebra d)
    (odd : α → ℕ) (ho : ∀ i, odd i = 0 ∨ odd i = 1)
    (comm : ∀ i j, u j * v i = (-1 : ℂ) ^ (odd i * odd j) • (v i * u j))
    (w : List α) :
    (w.map u).prod * (w.map v).prod =
      (-1 : ℂ) ^ ((w.map odd).sum.choose 2) • (w.map fun i => u i * v i).prod := by
  induction w with
  | nil => simp
  | cons j w ih =>
    let a := (w.map u).prod
    let b := (w.map v).prod
    let n := (w.map odd).sum
    have hmove : a * v j = (-1 : ℂ) ^ (odd j * n) • (v j * a) :=
      signedProd_move u v odd comm j w
    have he : (odd j+n).choose 2 = odd j*n + n.choose 2 := by
      rcases ho j with z | o
      · simp [z]
      · rw [o, one_mul, add_comm 1 n, Nat.choose_succ_succ']
        simp
    change (u j * a) * (v j * b) =
      (-1 : ℂ) ^ ((odd j+n).choose 2) • ((u j * v j) * (w.map fun i => u i * v i).prod)
    calc
      _ = u j * ((a * v j) * b) := by simp only [mul_assoc]
      _ = (-1 : ℂ) ^ (odd j*n) • ((u j * v j) * (a*b)) := by
        rw [hmove, smul_mul_assoc, mul_smul_comm]
        simp only [mul_assoc]
      _ = _ := by
        change a*b = _ at ih
        rw [ih, mul_smul_comm, smul_smul, he, pow_add]

private theorem scaledWord_prod {d : ℕ} {α : Type*} (c : α → ℂ) (u : α → FormAlgebra d)
    (w : List α) :
    (w.map fun i => c i • u i).prod = (w.map c).prod • (w.map u).prod := by
  induction w with
  | nil => simp
  | cons i w ih =>
    simp only [List.map_cons, List.prod_cons, ih, smul_mul_smul_comm]

private theorem negOne_pow_mod (n : ℕ) : (-1 : ℂ)^n = (-1 : ℂ)^(n % 2) := by
  calc
    _ = (-1 : ℂ) ^ (n % 2 + 2 * (n / 2)) := by rw [Nat.mod_add_div]
    _ = _ := by rw [pow_add, pow_mul]; norm_num

private def slotWord {d : ℕ} (Z B : Finset (Fin d)) (i : Fin d) : FormAlgebra d :=
  (if i ∈ Z then dz i else 1) * (if i ∈ B then dbar i else 1)

private theorem slotWord_basis {d : ℕ} (Z B : Finset (Fin d)) :
    exteriorFormBasis d (slottedLabels Z B) = ((List.finRange d).map (slotWord Z B)).prod := by
  rw [← pairedMask_product, List.ofFn_eq_map]
  apply congrArg (fun f : Fin d → FormAlgebra d => ((List.finRange d).map f).prod)
  funext i
  simp [pairedMask, maskedLabel, labelGenerator, slotWord, dz, dbar]

private def slotOdd {d : ℕ} (Z B : Finset (Fin d)) (i : Fin d) : ℕ :=
  ((if i ∈ Z then 1 else 0) + (if i ∈ B then 1 else 0)) % 2

private theorem slotOdd_zero_or_one {d : ℕ} (Z B : Finset (Fin d)) (i : Fin d) :
    slotOdd Z B i = 0 ∨ slotOdd Z B i = 1 := by
  unfold slotOdd
  omega

private theorem slotWord_mem {d : ℕ} (Z B : Finset (Fin d)) (i : Fin d) :
    slotWord Z B i ∈ forms d (if i ∈ Z then 1 else 0) (if i ∈ B then 1 else 0) := by
  have ho : (1 : FormAlgebra d) ∈ forms d 0 0 := by
    simpa using formPower11_mem (⟨matrixForm (1 : Matrix (Fin d) (Fin d) ℂ),
      matrixForm_mem_forms _⟩ : forms d 1 1) 0
  by_cases hz : i ∈ Z <;> by_cases hb : i ∈ B
  · simpa [slotWord, hz, hb] using wedge_mem_forms (dz_mem_forms i) (dbar_mem_forms i)
  · simpa [slotWord, hz, hb] using dz_mem_forms i
  · simpa [slotWord, hz, hb] using dbar_mem_forms i
  · simpa [slotWord, hz, hb] using ho

private theorem slotOdd_complement {d : ℕ} (Z B : Finset (Fin d)) (i : Fin d) :
    slotOdd (Finset.univ \ B) (Finset.univ \ Z) i = slotOdd Z B i := by
  by_cases hz : i ∈ Z <;> by_cases hb : i ∈ B <;> simp [slotOdd, hz, hb]

private theorem complementarySlot_comm {d : ℕ} (Z B : Finset (Fin d)) (i j : Fin d) :
    slotWord (Finset.univ \ B) (Finset.univ \ Z) j * formConj d (slotWord Z B i) =
      (-1 : ℂ) ^ (slotOdd Z B i * slotOdd Z B j) •
        (formConj d (slotWord Z B i) * slotWord (Finset.univ \ B) (Finset.univ \ Z) j) := by
  have h := forms_graded_comm (slotWord_mem (Finset.univ \ B) (Finset.univ \ Z) j)
    (formConj_mem_forms (slotWord_mem Z B i))
  rw [negOne_pow_mod, Nat.mul_mod (n := 2)] at h
  change _ = (-1 : ℂ) ^ ((slotOdd B Z i *
    slotOdd (Finset.univ \ B) (Finset.univ \ Z) j) % 2) • (formConj d (slotWord Z B i) *
      slotWord (Finset.univ \ B) (Finset.univ \ Z) j) at h
  rw [slotOdd_complement, show slotOdd B Z i = slotOdd Z B i by simp [slotOdd, add_comm],
] at h
  rw [negOne_pow_mod]
  exact h

private theorem complementarySlot_mul {d : ℕ} (Z B : Finset (Fin d)) (i : Fin d) :
    slotWord (Finset.univ \ B) (Finset.univ \ Z) i * formConj d (slotWord Z B i) =
      (if i ∈ B then (-1 : ℂ) else 1) • (dz i * dbar i) := by
  have hs : dbar i * dz i = -(dz i * dbar i) := by
    exact eq_neg_of_add_eq_zero_left (ExteriorAlgebra.ι_add_mul_swap _ _)
  by_cases hz : i ∈ Z <;> by_cases hb : i ∈ B <;>
    simp [slotWord, hz, hb, formConj_dz, formConj_dbar, hs]

private theorem finRange_toFinset_univ (d : ℕ) :
    (List.finRange d).toFinset = Finset.univ := by
  ext i
  simp

private theorem slotSign_prod {d : ℕ} (S : Finset (Fin d)) :
    ((List.finRange d).map fun i => if i ∈ S then (-1 : ℂ) else 1).prod = (-1 : ℂ)^S.card := by
  rw [← List.prod_toFinset _ (List.nodup_finRange d), finRange_toFinset_univ,
    ← Finset.prod_filter]
  simp

private theorem slotOdd_count {d : ℕ} (Z B : Finset (Fin d)) :
    ((List.finRange d).map (slotOdd Z B)).sum = ((Z \ B) ∪ (B \ Z)).card := by
  rw [← List.sum_toFinset _ (List.nodup_finRange d), finRange_toFinset_univ]
  have h (i : Fin d) : slotOdd Z B i = if i ∈ (Z \ B) ∪ (B \ Z) then 1 else 0 := by
    by_cases hz : i ∈ Z <;> by_cases hb : i ∈ B <;> simp [slotOdd, hz, hb]
  simp_rw [h]
  rw [← Finset.sum_filter]
  have he : Finset.univ.filter (· ∈ (Z \ B) ∪ (B \ Z)) = (Z \ B) ∪ (B \ Z) := by
    ext i; simp
  rw [he]
  simp

private theorem formConj_slotWord {d : ℕ} (Z B : Finset (Fin d)) (i : Fin d) :
    formConj d (slotWord Z B i) =
      (if i ∈ Z ∩ B then (-1 : ℂ) else 1) • slotWord B Z i := by
  have hs : dbar i * dz i = -(dz i * dbar i) := by
    exact eq_neg_of_add_eq_zero_left (ExteriorAlgebra.ι_add_mul_swap _ _)
  by_cases hz : i ∈ Z <;> by_cases hb : i ∈ B <;>
    simp [slotWord, hz, hb, formConj_dz, formConj_dbar, hs]

private theorem formConj_slottedBasis {d : ℕ} (Z B : Finset (Fin d)) :
    formConj d (exteriorFormBasis d (slottedLabels Z B)) =
      (-1 : ℂ)^((Z ∩ B).card) • exteriorFormBasis d (slottedLabels B Z) := by
  rw [slotWord_basis, slotWord_basis B Z, map_list_prod, List.map_map]
  simp_rw [Function.comp_def, formConj_slotWord]
  rw [scaledWord_prod, slotSign_prod]

private theorem slotComplement {d : ℕ} (Z B : Finset (Fin d)) :
    formComplement (slottedLabels (Finset.univ \ B) (Finset.univ \ Z)) = slottedLabels B Z := by
  ext j
  rcases label_cases j with ⟨i,rfl⟩ | ⟨i,rfl⟩ <;> simp [formComplement]

private theorem complementary_wedge_sign {d : ℕ} (Z B : Finset (Fin d)) :
    exteriorFormBasis d (slottedLabels (Finset.univ \ B) (Finset.univ \ Z)) *
      formConj d (exteriorFormBasis d (slottedLabels Z B)) =
      (-1 : ℂ)^(((Z \ B) ∪ (B \ Z)).card.choose 2 + B.card) •
        exteriorFormBasis d Finset.univ := by
  rw [slotWord_basis, slotWord_basis Z B, map_list_prod, List.map_map]
  change ((List.finRange d).map (slotWord (Finset.univ \ B) (Finset.univ \ Z))).prod *
    ((List.finRange d).map fun i => formConj d (slotWord Z B i)).prod = _
  rw [signedProd_interleave _ _ (slotOdd Z B) (slotOdd_zero_or_one Z B) (complementarySlot_comm Z B),
    slotOdd_count]
  simp_rw [complementarySlot_mul]
  rw [scaledWord_prod, slotSign_prod, smul_smul, ← pow_add]
  congr 1
  simpa only [List.ofFn_eq_map] using ordered_volume_basis d

private theorem complementary_top_sign {d : ℕ} (Z B : Finset (Fin d)) :
    formTopCoefficient d (exteriorFormBasis d
      (slottedLabels (Finset.univ \ B) (Finset.univ \ Z)) *
        formConj d (exteriorFormBasis d (slottedLabels Z B))) =
      (-1 : ℂ)^(((Z \ B) ∪ (B \ Z)).card.choose 2 + B.card) * (Complex.I ^ d)⁻¹ := by
  rw [complementary_wedge_sign, map_smul, smul_eq_mul]
  simp [formTopCoefficient, formTopVolume_coordinate]

private theorem topCoeff_conj_read {d : ℕ} (x : FormAlgebra d) (Z B : Finset (Fin d)) :
    formTopCoefficient d (x * formConj d (exteriorFormBasis d (slottedLabels Z B))) =
      formCoeff (slottedLabels (Finset.univ \ B) (Finset.univ \ Z)) x *
        ((-1 : ℂ)^(((Z \ B) ∪ (B \ Z)).card.choose 2 + B.card) * (Complex.I ^ d)⁻¹) := by
  let s := slottedLabels (Finset.univ \ B) (Finset.univ \ Z)
  have he : formTopCoefficient d (x * formConj d (exteriorFormBasis d (slottedLabels Z B))) =
      formCoeff s x *
        formTopCoefficient d (exteriorFormBasis d s * formConj d (exteriorFormBasis d (slottedLabels Z B))) := by
    simp only [formConj_slottedBasis, mul_smul_comm, map_smul, smul_eq_mul]
    have hcomp : formComplement s = slottedLabels B Z := slotComplement Z B
    rw [← hcomp, formTopCoefficient_read, formTopCoefficient_read]
    simp [formCoeff]
    ring
  rw [he, complementary_top_sign]

private theorem singleton_pair_card {d : ℕ} (Z B : Finset (Fin d)) :
    ((Z \ B) ∪ (B \ Z)).card + 2 * (Z ∩ B).card = Z.card + B.card := by
  have hd : Disjoint (Z \ B) (B \ Z) := by
    refine Finset.disjoint_left.mpr ?_
    intro i hi hj
    exact (Finset.mem_sdiff.mp hi).2 (Finset.mem_sdiff.mp hj).1
  have hZ := Finset.card_sdiff_add_card_inter Z B
  have hB := Finset.card_sdiff_add_card_inter B Z
  rw [Finset.inter_comm B Z] at hB
  rw [Finset.card_union_of_disjoint hd]
  omega

private theorem standardRaise_primitive_complement {d : ℕ} (Z B : Finset (Fin d)) (m : ℕ)
    {x : FormAlgebra d} (hx : standardLower d x = 0) (hd : Z.card + B.card + m = d) :
    formCoeff (slottedLabels (Finset.univ \ B) (Finset.univ \ Z)) ((standardRaise d ^ m) x) =
      (Complex.I ^ m * (m.factorial : ℂ)) * (-1 : ℂ)^((Z ∩ B).card) *
        formCoeff (slottedLabels Z B) x := by
  let Z₀ := Z \ B
  let B₀ := B \ Z
  let F := Z ∩ B
  let U := freeSlots Z₀ B₀
  let V := U \ F
  have hZB : Disjoint Z₀ B₀ := by
    refine Finset.disjoint_left.mpr ?_
    intro i hi hj
    exact (Finset.mem_sdiff.mp hi).2 (Finset.mem_sdiff.mp hj).1
  have hFU : F ⊆ U := by
    intro i hi
    change i ∈ Finset.univ \ (Z₀ ∪ B₀)
    have h := Finset.mem_inter.mp hi
    simp [Z₀, B₀, h.1, h.2]
  have hVU : V ⊆ U := Finset.sdiff_subset
  have hv : V.card = F.card + m := by
    have h := singleton_pair_card Z B
    change (Z₀ ∪ B₀).card + 2 * F.card = _ at h
    have hU : U.card = d - (Z₀∪B₀).card := by
      change (Finset.univ \ (Z₀∪B₀)).card = _
      rw [Finset.card_sdiff_of_subset (Finset.subset_univ _), Finset.card_univ, Fintype.card_fin]
    change (U \ F).card = _
    rw [Finset.card_sdiff_of_subset hFU, hU]
    omega
  have hVZ : Z₀ ∪ V = Finset.univ \ B := by
    ext i
    simp [V, U, freeSlots, Z₀, B₀, F]
    tauto
  have hVB : B₀ ∪ V = Finset.univ \ Z := by
    ext i
    simp [V, U, freeSlots, Z₀, B₀, F]
    tauto
  rw [← hVZ, ← hVB, standardRaise_pow_slice hZB F.card m x V hVU hv]
  rw [show (∑ T ∈ V.powersetCard F.card, formCoeff
      (slottedLabels (Z₀ ∪ T) (B₀ ∪ T)) x) =
      (-1 : ℂ)^F.card * formCoeff (slottedLabels (Z₀∪F) (B₀∪F)) x from
    harmonicSubsetComplement U F F.card _ hFU rfl (standardLower_harmonic _ hx)]
  rw [show Z₀ ∪ F = Z from Finset.sdiff_union_inter Z B,
    show B₀ ∪ F = B from by
      dsimp [B₀, F]
      rw [Finset.inter_comm Z B, Finset.sdiff_union_inter]]
  ring

private theorem choose_two_even_shift (ℓ r : ℕ) :
    ((ℓ + 2*r).choose 2) % 2 = (ℓ.choose 2 + r) % 2 := by
  induction r with
  | zero => simp
  | succ r ih =>
    have hc (n : ℕ) : (n+2).choose 2 = n.choose 2 + (2*n + 1) := by
      have hn : (n+1).choose 2 = n + n.choose 2 := by
        rw [Nat.choose_succ_succ']
        simp
      change (n+1+1).choose 2 = _
      rw [Nat.choose_succ_succ', Nat.choose_one_right, hn]
      omega
    rw [show ℓ+2*(r+1) = (ℓ+2*r)+2 by omega, hc]
    omega

private theorem complexI_middle_phase {d p q m : ℕ} (h : p+q+m = d) :
    Complex.I ^ ((p : ℤ)-q) * Complex.I ^ m * (Complex.I ^ d)⁻¹ = (-1 : ℂ)^q := by
  have hm : Complex.I ^ m = Complex.I ^ (m : ℤ) := (zpow_natCast _ _).symm
  have hd : (Complex.I ^ d)⁻¹ = Complex.I ^ (-(d : ℤ)) := by
    rw [_root_.zpow_neg, zpow_natCast]
  rw [hm, hd, ← zpow_add₀ Complex.I_ne_zero, ← zpow_add₀ Complex.I_ne_zero]
  have he : (p : ℤ) - q + m + -d = 2 * (-(q : ℤ)) := by omega
  rw [he, _root_.zpow_mul, show Complex.I ^ (2 : ℤ) = -1 from Complex.I_sq, _root_.zpow_neg,
    zpow_natCast, ← inv_pow, inv_neg_one]

private theorem ordinaryScalar_phase {d p q m ℓ r : ℕ} (hd : p+q+m = d)
    (hl : ℓ + 2*r = p+q) :
    liHRSign p q * ((Complex.I^m * (m.factorial : ℂ)) * (-1 : ℂ)^r) *
      ((-1 : ℂ)^(ℓ.choose 2 + q) * (Complex.I^d)⁻¹) = (m.factorial : ℂ) := by
  rw [liHRSign, ← Nat.choose_two_right]
  calc
    _ = (m.factorial : ℂ) * (Complex.I ^ ((p : ℤ)-q) * Complex.I^m * (Complex.I^d)⁻¹) *
      (-1 : ℂ)^((p+q).choose 2 + r + ℓ.choose 2 + q) := by
        simp only [pow_add]
        ring
    _ = _ := by
      rw [complexI_middle_phase hd, mul_assoc, ← pow_add, negOne_pow_mod]
      have he := choose_two_even_shift ℓ r
      rw [hl] at he
      have hh : (q + ((p+q).choose 2 + r + ℓ.choose 2 + q)) % 2 = 0 := by omega
      rw [hh, pow_zero, mul_one]

private theorem standardRaise_eq_lefschetz (d : ℕ) :
    standardRaise d = lefschetzWedge (1 : Matrix (Fin d) (Fin d) ℂ) := by
  apply LinearMap.ext
  intro x
  exact standardRaise_apply d x

private theorem ordinaryBasis_pair {d p q : ℕ} {x : FormAlgebra d} (hx : standardLower d x = 0)
    (hd : p+q ≤ d) (s : Finset (FormLabel d)) (hp : formHolomorphicDegree s = p)
    (hq : formAntiholomorphicDegree s = q) :
    liHRRaw d p q (matrixForm (1 : Matrix (Fin d) (Fin d) ℂ) ^ (d-(p+q))) x
      (exteriorFormBasis d s) = ((d-(p+q)).factorial : ℂ) * formCoeff s x := by
  let m := d-(p+q)
  let Z := holSlots s
  let B := antiSlots s
  have hp' : Z.card = p := (holSlots_card s).trans hp
  have hq' : B.card = q := (antiSlots_card s).trans hq
  have hs : slottedLabels Z B = s := slottedLabels_hol_anti s
  have hd' : Z.card+B.card+m = d := by omega
  have hh := singleton_pair_card Z B
  unfold liHRRaw
  rw [← lefschetzWedge_pow_apply, ← standardRaise_eq_lefschetz, ← hs, topCoeff_conj_read,
    standardRaise_primitive_complement Z B m hx hd', hq']
  rw [show liHRSign p q *
      (((Complex.I^m * (m.factorial : ℂ)) * (-1 : ℂ)^((Z ∩ B).card) * formCoeff (slottedLabels Z B) x) *
      ((-1 : ℂ)^(((Z \ B) ∪ (B \ Z)).card.choose 2 + q) * (Complex.I^d)⁻¹)) =
      (liHRSign p q * ((Complex.I^m * (m.factorial : ℂ)) * (-1 : ℂ)^((Z ∩ B).card)) *
      ((-1 : ℂ)^(((Z \ B) ∪ (B \ Z)).card.choose 2 + q) * (Complex.I^d)⁻¹)) *
      formCoeff (slottedLabels Z B) x by ring,
    ordinaryScalar_phase (show p+q+m=d by omega)
      (show ((Z \ B) ∪ (B \ Z)).card + 2*(Z ∩ B).card = p+q by omega)]

private theorem formCoeff_grade {d p q : ℕ} {x : FormAlgebra d} (hx : x ∈ forms d p q)
    (s : Finset (FormLabel d)) (hs : ¬(formHolomorphicDegree s = p ∧ formAntiholomorphicDegree s = q)) :
    formCoeff s x = 0 := by
  induction hx using Submodule.span_induction with
  | mem x hx =>
    obtain ⟨⟨t, ht, ht'⟩, rfl⟩ := hx
    have hts : t ≠ s := fun te => hs (te ▸ ⟨ht,ht'⟩)
    simp [hts]
  | zero => simp
  | add x y hx hy ihx ihy => simp [ihx, ihy]
  | smul c x hx ih => simp [ih]

private theorem ordinaryPair_standard {d p q : ℕ} {x : FormAlgebra d} (hx : x ∈ forms d p q)
    (hprimitive : standardLower d x = 0) (hd : p+q ≤ d) :
    liHRRaw d p q (matrixForm (1 : Matrix (Fin d) (Fin d) ℂ) ^ (d-(p+q))) x x =
      ((d-(p+q)).factorial : ℂ) *
        ∑ s : Finset (FormLabel d), formCoeff s x * star (formCoeff s x) := by
  let ω := matrixForm (1 : Matrix (Fin d) (Fin d) ℂ) ^ (d-(p+q))
  let v := ω * x
  have hconj : formConj d x =
      ∑ s : Finset (FormLabel d), star (formCoeff s x) • formConj d (exteriorFormBasis d s) := by
    conv_lhs => rw [← (exteriorFormBasis d).sum_repr x]
    simp only [map_sum, formConj_smul, formCoeff, LinearMap.comp_apply, Finsupp.lapply_apply]
    rfl
  change liHRSign p q * formTopCoefficient d (v * formConj d x) = _
  rw [hconj, Finset.mul_sum, map_sum]
  simp only [mul_smul_comm, map_smul, smul_eq_mul, Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro s _
  by_cases hs : formHolomorphicDegree s = p ∧ formAntiholomorphicDegree s = q
  · have he := ordinaryBasis_pair hprimitive hd s hs.1 hs.2
    change liHRSign p q * formTopCoefficient d (v * formConj d (exteriorFormBasis d s)) = _ at he
    rw [show liHRSign p q * (star (formCoeff s x) *
        formTopCoefficient d (v * formConj d (exteriorFormBasis d s))) =
        (liHRSign p q * formTopCoefficient d (v * formConj d (exteriorFormBasis d s))) *
        star (formCoeff s x) by ring, he]
    ring
  · simp [formCoeff_grade hx s hs]

private theorem ordinaryPair_standard_pos {d p q : ℕ} {x : FormAlgebra d} (hx : x ∈ forms d p q)
    (hprimitive : standardLower d x = 0) (hd : p+q ≤ d) (hn : x ≠ 0) :
    0 < (liHRRaw d p q (matrixForm (1 : Matrix (Fin d) (Fin d) ℂ) ^ (d-(p+q))) x x).re := by
  rw [ordinaryPair_standard hx hprimitive hd]
  simp only [Complex.star_def, Complex.mul_conj, ← Complex.ofReal_sum, ← Complex.ofReal_natCast,
    ← Complex.ofReal_mul, Complex.ofReal_re]
  have he : ∃ s, formCoeff s x ≠ 0 := by
    by_contra! h
    apply hn
    apply (exteriorFormBasis d).repr.injective
    rw [map_zero]
    ext s
    exact h s
  obtain ⟨s, hs⟩ := he
  have hsum : 0 < ∑ s : Finset (FormLabel d), Complex.normSq (formCoeff s x) := by
    apply Finset.sum_pos' (fun _ _ => Complex.normSq_nonneg _)
    exact ⟨s, Finset.mem_univ _, (Complex.normSq_pos).mpr hs⟩
  exact mul_pos (by exact_mod_cast Nat.factorial_pos _) hsum

private theorem coframe_conj_dz {d : ℕ} (C : Matrix (Fin d) (Fin d) ℂ) (i : Fin d) :
    coframeMap C (formConj d (dz i)) = formConj d (coframeMap C (dz i)) := by
  rw [formConj_dz, coframeMap_dbar, coframeMap_dz, map_sum]
  simp only [formConj_smul, formConj_dz]

private theorem coframe_conj_dbar {d : ℕ} (C : Matrix (Fin d) (Fin d) ℂ) (i : Fin d) :
    coframeMap C (formConj d (dbar i)) = formConj d (coframeMap C (dbar i)) := by
  rw [formConj_dbar, coframeMap_dz, coframeMap_dbar, map_sum]
  simp only [formConj_smul, formConj_dbar, star_star]

private theorem coframe_conj_slotWord {d : ℕ} (C : Matrix (Fin d) (Fin d) ℂ)
    (Z B : Finset (Fin d)) (i : Fin d) :
    coframeMap C (formConj d (slotWord Z B i)) = formConj d (coframeMap C (slotWord Z B i)) := by
  by_cases hz : i ∈ Z <;> by_cases hb : i ∈ B <;>
    simp [slotWord, hz, hb, coframe_conj_dz, coframe_conj_dbar]

private theorem coframe_conj {d : ℕ} (C : Matrix (Fin d) (Fin d) ℂ) (x : FormAlgebra d) :
    coframeMap C (formConj d x) = formConj d (coframeMap C x) := by
  rw [← (exteriorFormBasis d).sum_repr x]
  simp only [map_sum, map_smul, formConj_smul]
  apply Finset.sum_congr rfl
  intro s _
  congr 1
  rw [← slottedLabels_hol_anti s, slotWord_basis]
  simp only [map_list_prod, List.map_map, Function.comp_def, coframe_conj_slotWord]

private theorem topBasis_unique {d : ℕ} (s : Finset (FormLabel d))
    (hZ : formHolomorphicDegree s = d) (hB : formAntiholomorphicDegree s = d) :
    s = Finset.univ := by
  have hz : holSlots s = Finset.univ :=
    Finset.eq_of_subset_of_card_le (Finset.subset_univ _)
      (by rw [holSlots_card, hZ, Finset.card_univ, Fintype.card_fin])
  have hb : antiSlots s = Finset.univ :=
    Finset.eq_of_subset_of_card_le (Finset.subset_univ _)
      (by rw [antiSlots_card, hB, Finset.card_univ, Fintype.card_fin])
  rw [← slottedLabels_hol_anti s, hz, hb]
  ext j
  rcases label_cases j with ⟨i,rfl⟩ | ⟨i,rfl⟩ <;> simp

private theorem topVolume_expand {d : ℕ} {x : FormAlgebra d} (hx : x ∈ forms d d d) :
    x = formTopCoefficient d x • formTopVolume d := by
  have he : x = formCoeff Finset.univ x • exteriorFormBasis d Finset.univ := by
    conv_lhs => rw [← (exteriorFormBasis d).sum_repr x]
    rw [Finset.sum_eq_single Finset.univ]
    · rfl
    · intro s hs hn
      change formCoeff s x • exteriorFormBasis d s = 0
      rw [formCoeff_grade hx s (fun h => hn (topBasis_unique s h.1 h.2)), zero_smul]
    · simp
  rw [formTopVolume_eq_basis, smul_smul]
  have hc : formTopCoefficient d x = (Complex.I ^ d)⁻¹ * formCoeff Finset.univ x := by
    simp [formTopCoefficient, formTopVolume_coordinate, formCoeff, smul_eq_mul]
  rw [hc, mul_comm (Complex.I^d)⁻¹, mul_assoc, inv_mul_cancel₀ (pow_ne_zero _ Complex.I_ne_zero),
    mul_one]
  exact he

private theorem coframe_topCoefficient {d : ℕ} {C H : Matrix (Fin d) (Fin d) ℂ}
    (hC : C*Cᴴ = H) {x : FormAlgebra d} (hx : x ∈ forms d d d) :
    formTopCoefficient d (coframeMap C x) = H.det * formTopCoefficient d x := by
  let I := (1 : Matrix (Fin d) (Fin d) ℂ)
  have hI : matrixForm I ^ d ∈ forms d d d :=
    formPower11_mem (⟨matrixForm I, matrixForm_mem_forms I⟩ : forms d 1 1) d
  have ht : matrixForm I ^ d = (d.factorial : ℂ) • formTopVolume d := by
    rw [topVolume_expand hI, formDeterminant]
    simp [I]
  have h := congrArg (fun u => formTopCoefficient d (coframeMap C u)) ht
  change formTopCoefficient d (coframeMap C (matrixForm I ^ d)) =
    formTopCoefficient d (coframeMap C ((d.factorial : ℂ) • formTopVolume d)) at h
  rw [map_pow, coframeMap_identityForm, hC, formDeterminant, map_smul, map_smul] at h
  have hn : (d.factorial : ℂ) ≠ 0 := by exact_mod_cast (Nat.factorial_ne_zero d)
  have hvol : formTopCoefficient d (coframeMap C (formTopVolume d)) = H.det :=
    mul_left_cancel₀ hn (by simpa [smul_eq_mul] using h.symm)
  conv_lhs => rw [topVolume_expand hx]
  rw [map_smul, map_smul, hvol, smul_eq_mul, mul_comm]

/-- The positive primitive form in Li's normalization in every classical bidegree. -/
theorem ordinaryPrimitive_positive {d p q : ℕ} {H : Matrix (Fin d) (Fin d) ℂ}
    (hH : H.PosDef) (hd : p+q ≤ d) {x : FormAlgebra d} (hx : x ∈ forms d p q)
    (hp : lefschetzPrimitive H p q x) (hn : x ≠ 0) :
    0 < (liHRRaw d p q (matrixForm H ^ (d-(p+q))) x x).re := by
  let C := CFC.sqrt H
  obtain ⟨hC, hleft, hright⟩ := positiveCoframe hH
  change C*Cᴴ = H at hC
  change C⁻¹*C = 1 at hleft
  change C*C⁻¹ = 1 at hright
  let y := coframeMap C⁻¹ x
  let m := d-(p+q)
  have hxy : coframeMap C y = x := coframeMap_leftInverse hright x
  have hy : y ∈ forms d p q := coframeMap_mem C⁻¹ hx
  have hyn : y ≠ 0 := by
    intro hzero
    rw [hzero, map_zero] at hxy
    exact hn hxy.symm
  have hprim : standardLower d y = 0 := by
    refine (standardPrimitive_iff hy hd).mpr ?_
    have hzero := coframeMap_raisePow hC (m+1) y
    rw [hxy, show (lefschetzWedge H ^ (m+1)) x = 0 from hp] at hzero
    exact (coframeMap_leftInverse hleft).injective (hzero.trans (map_zero _).symm)
  let ω := matrixForm (1 : Matrix (Fin d) (Fin d) ℂ)
  have ht : (ω ^ m * y) * formConj d y ∈ forms d d d := by
    have hω : ω ^ m ∈ forms d m m :=
      formPower11_mem (⟨ω, matrixForm_mem_forms _⟩ : forms d 1 1) m
    have ht := wedge_mem_forms (wedge_mem_forms hω hy) (formConj_mem_forms hy)
    have h₁ : m+p+q = d := by omega
    have h₂ : m+q+p = d := by omega
    simpa only [h₁, h₂] using ht
  have htop := coframe_topCoefficient hC ht
  simp only [map_mul, map_pow, coframe_conj, hxy, ω, coframeMap_identityForm, hC] at htop
  have hpair : liHRRaw d p q (matrixForm H ^ m) x x =
      H.det * liHRRaw d p q (ω ^ m) y y := by
    unfold liHRRaw
    rw [htop]
    ring
  have hdet := Matrix.PosDef.det_pos hH
  have hdetR : 0 < H.det.re := (Complex.lt_def.mp hdet).1
  have hdetI : H.det.im = 0 := (Complex.lt_def.mp hdet).2.symm
  rw [hpair, Complex.mul_re, hdetI, zero_mul, sub_zero]
  exact mul_pos hdetR (ordinaryPair_standard_pos hy hprim hd hyn)

private theorem ordinaryFormPower_real {d : ℕ} {H : Matrix (Fin d) (Fin d) ℂ}
    (hH : H.IsHermitian) (k : ℕ) :
    formConj d (matrixForm H ^ k) = matrixForm H ^ k := by
  rw [map_pow, formConj_matrixForm_hermitian (⟨H,hH⟩ : matrixModel (Fin d))]

theorem ordinaryPrefix_annihilator {d p q : ℕ} {H : Matrix (Fin d) (Fin d) ℂ}
    (hH : H.PosDef) (a : ℕ) (ha : p+q+a ≤ d) :
    thetaAnnihilator d p q (matrixForm H ^ a) = ⊥ := by
  apply le_antisymm _ bot_le
  intro x hx
  rw [Submodule.mem_bot]
  have he : (lefschetzWedge H ^ a) x.val = 0 := by
    rw [lefschetzWedge_pow_apply]
    exact (thetaAnnihilator_mem _ _ _ _ _).mp hx
  apply Subtype.ext
  change x.val = 0
  exact lefschetzWedge_injOn hH a ha x.property (Submodule.zero_mem _) (by rw [he, map_zero])

theorem ordinaryQuotientPrimitive_positive {d p q : ℕ} {H : Matrix (Fin d) (Fin d) ℂ}
    (hH : H.PosDef) (hd : p+q ≤ d) (a : ℕ) (ha : a ≤ d-(p+q)) :
    let ω : forms d 1 1 := ⟨matrixForm H, matrixForm_mem_forms H⟩
    let Θ := ω.val ^ a
    let r := d-(p+q)-a
    let C : forms d r r := ⟨ω.val ^ r, formPower11_mem ω r⟩
    ∀ u : quotientHR d p q Θ, u ∈ quotientMixedPrimitive Θ C ω → u ≠ 0 →
      0 < (quotientSignedPair Θ C.val (ordinaryFormPower_real hH.isHermitian a)
        (ordinaryFormPower_real hH.isHermitian r) u u).re := by
  dsimp only
  intro u
  induction u using Submodule.Quotient.induction_on with
  | _ x =>
    intro hprim hn
    let m := d-(p+q)
    let r := m-a
    let ω : forms d 1 1 := ⟨matrixForm H, matrixForm_mem_forms H⟩
    let C : forms d r r := ⟨ω.val ^ r, formPower11_mem ω r⟩
    have hpow : ω.val ^ a * C.val = ω.val ^ m := by
      change ω.val ^ a * ω.val ^ (m-a) = _
      rw [← pow_add, Nat.add_sub_of_le ha]
    have hker := (quotientMixedPrimitive_mk (ω.val ^ a) C ω x).mp hprim
    rw [hpow, ← pow_succ] at hker
    have hpx : lefschetzPrimitive H p q x.val := by
      unfold lefschetzPrimitive
      rw [lefschetzWedge_pow_apply]
      exact hker
    have hnx : x.val ≠ 0 := by
      intro hz
      apply hn
      rw [show x = 0 from Subtype.ext hz]
      simp
    rw [quotientSignedPair_eq_liHRRaw
      (ordinaryFormPower_real hH.isHermitian a)
      (ordinaryFormPower_real hH.isHermitian r) C.property, hpow]
    exact ordinaryPrimitive_positive hH hd x.property hpx hnx

/-- Hard Lefschetz and the signed positive primitive pairing for a positive Hermitian
form. Every admissible power prefix has the same positive pairing on its true quotient. -/
theorem lefschetzOrdinary {d p q : ℕ} {H : Matrix (Fin d) (Fin d) ℂ}
    (hH : H.PosDef) (hd : p+q ≤ d) :
    Set.BijOn (lefschetzWedge H ^ (d-(p+q))) (forms d p q : Set (FormAlgebra d))
      (forms d (d-q) (d-p) : Set (FormAlgebra d)) ∧
    (∀ x ∈ forms d p q, lefschetzPrimitive H p q x → x ≠ 0 →
      0 < (liHRRaw d p q (matrixForm H ^ (d-(p+q))) x x).re) ∧
    (∀ a ≤ d-(p+q), thetaAnnihilator d p q (matrixForm H ^ a) = ⊥) ∧
    (∀ a ≤ d-(p+q),
      let ω : forms d 1 1 := ⟨matrixForm H, matrixForm_mem_forms H⟩
      let Θ := ω.val ^ a
      let r := d-(p+q)-a
      let C : forms d r r := ⟨ω.val ^ r, formPower11_mem ω r⟩
      ∀ u : quotientHR d p q Θ, u ∈ quotientMixedPrimitive Θ C ω → u ≠ 0 →
        0 < (quotientSignedPair Θ C.val (ordinaryFormPower_real hH.isHermitian a)
          (ordinaryFormPower_real hH.isHermitian r) u u).re) := by
  refine ⟨(classicalLefschetzStrings hH p q).2.1 hd, fun x hx => ?_,
    fun a ha => ordinaryPrefix_annihilator hH a (by omega), ordinaryQuotientPrimitive_positive hH hd⟩
  exact ordinaryPrimitive_positive hH hd hx

theorem lefschetzOrdinary_middle_one_zero :
    ∃ x ∈ forms 1 1 0,
      lefschetzPrimitive (1 : Matrix (Fin 1) (Fin 1) ℂ) 1 0 x ∧
      0 < (liHRRaw 1 1 0 1 x x).re := by
  obtain ⟨x,hx,hn,hp⟩ := lefschetz_middle_nonzero
  refine ⟨x,hx,hp,?_⟩
  simpa using ordinaryPrimitive_positive Matrix.PosDef.one (show 1+0 ≤ 1 by decide) hx hp hn

theorem lefschetzOrdinary_middle_two_one :
    ∃ x ∈ forms 3 2 1,
      lefschetzPrimitive (1 : Matrix (Fin 3) (Fin 3) ℂ) 2 1 x ∧
      0 < (liHRRaw 3 2 1 1 x x).re := by
  let Z : Finset (Fin 3) := {0,1}
  let B : Finset (Fin 3) := {2}
  let s := slottedLabels Z B
  let x := exteriorFormBasis 3 s
  have hx : x ∈ forms 3 2 1 := by
    have hz : formHolomorphicDegree s = 2 := by
      rw [← holSlots_card, holSlots_slottedLabels]
      decide
    have hb : formAntiholomorphicDegree s = 1 := by
      rw [← antiSlots_card, antiSlots_slottedLabels]
      decide
    exact hz ▸ hb ▸ exteriorFormBasis_mem_forms s
  have hd : Disjoint Z B := by decide
  have hD : standardLower 3 x = 0 := by
    simp only [standardLower, LinearMap.smul_apply, LinearMap.sum_apply]
    suffices (∑ i : Fin 3, deleteSlot i x) = 0 by rw [this, smul_zero]
    apply Finset.sum_eq_zero
    intro i _
    rw [show x = exteriorFormBasis 3 s from rfl, deleteSlot_basis, ite_eq_right]
    intro hi
    have h := (slotLabels_subset_slotted Z B i).mp hi
    exact Finset.disjoint_left.mp hd h.1 h.2
  have hp : lefschetzPrimitive (1 : Matrix (Fin 3) (Fin 3) ℂ) 2 1 x := by
    unfold lefschetzPrimitive
    rw [← standardRaise_eq_lefschetz]
    exact (standardPrimitive_iff hx (by decide)).mp hD
  refine ⟨x, hx, hp, ?_⟩
  simpa using ordinaryPrimitive_positive Matrix.PosDef.one (show 2+1 ≤ 3 by decide) hx hp
    ((exteriorFormBasis 3).ne_zero s)

end
end AnisotropicBarriers
