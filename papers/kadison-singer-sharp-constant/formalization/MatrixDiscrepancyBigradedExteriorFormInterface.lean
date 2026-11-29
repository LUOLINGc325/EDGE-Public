import MatrixDiscrepancyHermitianSpacesAndLoewnerOrder
import Mathlib.LinearAlgebra.ExteriorAlgebra.Basis
import Mathlib.LinearAlgebra.Finsupp.LSum
import Mathlib.Data.List.OfFn

open scoped BigOperators

namespace AnisotropicBarriers

/-- Holomorphic and antiholomorphic labels are interleaved in the orientation
(dz_0, d\bar z_0, dz_1, d\bar z_1, \ldots). -/
abbrev FormLabel (d : ℕ) := Fin (2 * d)

abbrev FormVectors (d : ℕ) := FormLabel d →₀ ℂ

abbrev FormAlgebra (d : ℕ) := ExteriorAlgebra ℂ (FormVectors d)

def dzLabel {d : ℕ} (i : Fin d) : FormLabel d := ⟨2 * i, by omega⟩

def dbarLabel {d : ℕ} (i : Fin d) : FormLabel d := ⟨2 * i + 1, by omega⟩

noncomputable def dz {d : ℕ} (i : Fin d) : FormAlgebra d :=
  ExteriorAlgebra.ι ℂ (Finsupp.single (dzLabel i) 1)

noncomputable def dbar {d : ℕ} (i : Fin d) : FormAlgebra d :=
  ExteriorAlgebra.ι ℂ (Finsupp.single (dbarLabel i) 1)

noncomputable def exteriorFormBasis (d : ℕ) :
    Module.Basis (Finset (FormLabel d)) ℂ (FormAlgebra d) :=
  (Finsupp.basisSingleOne : Module.Basis (FormLabel d) ℂ (FormVectors d)).ExteriorAlgebra

def formHolomorphicDegree {d : ℕ} (s : Finset (FormLabel d)) : ℕ :=
  (s.filter fun i => i.val % 2 = 0).card

def formAntiholomorphicDegree {d : ℕ} (s : Finset (FormLabel d)) : ℕ :=
  (s.filter fun i => i.val % 2 = 1).card

/-- The genuine bidegree component of the complex exterior algebra. -/
noncomputable def forms (d p q : ℕ) : Submodule ℂ (FormAlgebra d) :=
  Submodule.span ℂ (Set.range fun s :
    {s : Finset (FormLabel d) // formHolomorphicDegree s = p ∧ formAntiholomorphicDegree s = q} =>
      exteriorFormBasis d s.val)

theorem exteriorFormBasis_mem_forms {d : ℕ} (s : Finset (FormLabel d)) :
    exteriorFormBasis d s ∈ forms d (formHolomorphicDegree s) (formAntiholomorphicDegree s) :=
  Submodule.subset_span ⟨⟨s, rfl, rfl⟩, rfl⟩

theorem exteriorFormBasis_singleton {d : ℕ} (i : FormLabel d) :
    exteriorFormBasis d {i} = ExteriorAlgebra.ι ℂ (Finsupp.single i 1) := by
  have h := ExteriorAlgebra.basis_apply_ofCard
    (Finsupp.basisSingleOne : Module.Basis (FormLabel d) ℂ (FormVectors d))
    (s := {i}) (n := 1) (by simp)
  rw [exteriorFormBasis, h]
  simp [ExteriorAlgebra.ιMulti_family, ExteriorAlgebra.ιMulti_succ_apply,
    Set.powersetCard.ofFinEmbEquiv_symm_apply]

theorem dz_mem_forms {d : ℕ} (i : Fin d) : dz i ∈ forms d 1 0 := by
  have hm := exteriorFormBasis_mem_forms {dzLabel i}
  have he : (dzLabel i).val % 2 = 0 := by simp [dzLabel]
  simpa [exteriorFormBasis_singleton, dz, formHolomorphicDegree, formAntiholomorphicDegree,
    Finset.filter_singleton, he] using hm

theorem dbar_mem_forms {d : ℕ} (i : Fin d) : dbar i ∈ forms d 0 1 := by
  have hm := exteriorFormBasis_mem_forms {dbarLabel i}
  have he : (dbarLabel i).val % 2 = 1 := by
    simp [dbarLabel, Nat.add_mod]
  simpa [exteriorFormBasis_singleton, dbar, formHolomorphicDegree, formAntiholomorphicDegree,
    Finset.filter_singleton, he] using hm

theorem exteriorFormBasis_wedge_mem {d : ℕ} (s t : Finset (FormLabel d)) :
    exteriorFormBasis d s * exteriorFormBasis d t ∈
      forms d (formHolomorphicDegree s + formHolomorphicDegree t)
        (formAntiholomorphicDegree s + formAntiholomorphicDegree t) := by
  let S : Set.powersetCard (FormLabel d) s.card := ⟨s, rfl⟩
  let T : Set.powersetCard (FormLabel d) t.card := ⟨t, rfl⟩
  by_cases h : Disjoint s t
  · have hd := ExteriorAlgebra.basis_mul_of_disjoint
      (Finsupp.basisSingleOne : Module.Basis (FormLabel d) ℂ (FormVectors d)) S T h
    simp only [exteriorFormBasis]
    rw [hd]
    apply zsmul_mem
    have hu : (Set.powersetCard.disjUnion (s := S) (t := T) h).val = s ∪ t :=
      Finset.disjUnion_eq_union s t h
    rw [hu]
    change exteriorFormBasis d (s ∪ t) ∈ forms d _ _
    have hs := exteriorFormBasis_mem_forms (s ∪ t)
    have hf (f : FormLabel d → Prop) [DecidablePred f] :
        (s.filter f ∪ t.filter f).card = (s.filter f).card + (t.filter f).card :=
      Finset.card_union_of_disjoint
        (h.mono (Finset.filter_subset _ _) (Finset.filter_subset _ _))
    simpa [formHolomorphicDegree, formAntiholomorphicDegree, Finset.filter_union, hf] using hs
  · have hz := ExteriorAlgebra.basis_mul_of_not_disjoint
      (Finsupp.basisSingleOne : Module.Basis (FormLabel d) ℂ (FormVectors d)) S T h
    change exteriorFormBasis d s * exteriorFormBasis d t = 0 at hz
    rw [hz]
    exact Submodule.zero_mem _

theorem wedge_mem_forms {d p q r s : ℕ} {x y : FormAlgebra d}
    (hx : x ∈ forms d p q) (hy : y ∈ forms d r s) :
    x * y ∈ forms d (p + r) (q + s) := by
  induction hx using Submodule.span_induction with
  | mem x hx =>
    obtain ⟨⟨i, hi, hi'⟩, rfl⟩ := hx
    induction hy using Submodule.span_induction with
    | mem y hy =>
      obtain ⟨⟨j, hj, hj'⟩, rfl⟩ := hy
      simpa [hi, hi', hj, hj'] using exteriorFormBasis_wedge_mem i j
    | zero => simp
    | add a b ha hb iha ihb =>
      rw [mul_add]
      exact Submodule.add_mem _ iha ihb
    | smul c a ha ih =>
      rw [mul_smul_comm]
      exact Submodule.smul_mem _ c ih
  | zero => simp
  | add a b ha hb iha ihb =>
    rw [add_mul]
    exact Submodule.add_mem _ iha ihb
  | smul c a ha ih =>
    rw [smul_mul_assoc]
    exact Submodule.smul_mem _ c ih

/-- The (1,1)-form with matrix coefficients. -/
noncomputable def matrixForm {d : ℕ} (M : Matrix (Fin d) (Fin d) ℂ) : FormAlgebra d :=
  Complex.I • ∑ a, ∑ b, M a b • (dz a * dbar b)

theorem matrixForm_mem_forms {d : ℕ} (M : Matrix (Fin d) (Fin d) ℂ) :
    matrixForm M ∈ forms d 1 1 := by
  apply Submodule.smul_mem
  apply Submodule.sum_mem
  intro a _
  apply Submodule.sum_mem
  intro b _
  apply Submodule.smul_mem
  simpa using wedge_mem_forms (dz_mem_forms a) (dbar_mem_forms b)

/-- The top form with ordered factors i dz_a ∧ dbar z_a. -/
noncomputable def formTopVolume (d : ℕ) : FormAlgebra d :=
  (List.ofFn fun i : Fin d => Complex.I • (dz i * dbar i)).prod

/-- Coefficient of the ordered top volume in the degree (d,d) component. -/
noncomputable def formTopCoefficient (d : ℕ) : FormAlgebra d →ₗ[ℂ] ℂ :=
  ((exteriorFormBasis d).repr (formTopVolume d) Finset.univ)⁻¹ •
    ((Finsupp.lapply Finset.univ).comp (exteriorFormBasis d).repr.toLinearMap)



/-- The product in increasing generator order is the distinguished top basis element. -/
theorem ordered_volume_basis (d : ℕ) :
    (List.ofFn fun i : Fin d => dz i * dbar i).prod = exteriorFormBasis d Finset.univ := by
  let g : FormLabel d → FormAlgebra d := fun i => ExteriorAlgebra.ι ℂ (Finsupp.single i 1)
  have hc : (Finset.univ : Finset (FormLabel d)).card = 2 * d := by simp [FormLabel]
  have he : Set.powersetCard.ofFinEmbEquiv.symm (Set.powersetCard.ofCard hc) =
      (OrderIso.refl (FormLabel d)).toOrderEmbedding := by
    symm
    exact Finset.orderEmbOfFin_unique' hc (fun _ => Finset.mem_univ _)
  have hb : exteriorFormBasis d Finset.univ = (List.ofFn g).prod := by
    rw [exteriorFormBasis, ExteriorAlgebra.basis_apply_ofCard _ hc,
      ExteriorAlgebra.ιMulti_family, ExteriorAlgebra.ιMulti_apply, he]
    rfl
  rw [hb, List.ofFn_mul' g, List.prod_flatten, List.map_ofFn]
  apply congrArg List.prod
  apply congrArg List.ofFn
  funext i
  simp [List.ofFn_succ, g, dz, dbar, dzLabel, dbarLabel]

theorem formTopVolume_eq_basis (d : ℕ) :
    formTopVolume d = Complex.I ^ d • exteriorFormBasis d Finset.univ := by
  let l := List.ofFn fun i : Fin d => dz i * dbar i
  have hl : l.length = d := List.length_ofFn
  rw [← ordered_volume_basis]
  simpa [formTopVolume, l, List.map_ofFn, Function.comp_def, hl] using
    (List.smul_prod l Complex.I).symm

theorem formTopVolume_coordinate (d : ℕ) :
    (exteriorFormBasis d).repr (formTopVolume d) Finset.univ = Complex.I ^ d := by
  rw [formTopVolume_eq_basis, map_smul, Module.Basis.repr_self]
  simp

theorem formTopVolume_ne_zero (d : ℕ) : formTopVolume d ≠ 0 := by
  rw [formTopVolume_eq_basis]
  exact smul_ne_zero (pow_ne_zero _ Complex.I_ne_zero) ((exteriorFormBasis d).ne_zero _)

theorem formTopCoefficient_volume (d : ℕ) : formTopCoefficient d (formTopVolume d) = 1 := by
  simp [formTopCoefficient, formTopVolume_coordinate, Complex.I_ne_zero]

theorem forms_zero_holomorphic : forms 0 1 0 = ⊥ := by
  apply Submodule.span_eq_bot.mpr
  rintro x ⟨⟨s, hs, _⟩, rfl⟩
  let : IsEmpty (FormLabel 0) := ⟨fun i => Fin.elim0 i⟩
  have he : s = ∅ := Finset.eq_empty_of_isEmpty s
  simp [he, formHolomorphicDegree] at hs

example : dz (0 : Fin 1) * dbar (0 : Fin 1) ∈ forms 1 1 1 := by
  have h := wedge_mem_forms (d := 1) (dz_mem_forms (0 : Fin 1)) (dbar_mem_forms (0 : Fin 1))
  simpa only [Nat.add_zero, Nat.zero_add] using h

theorem dz_square_zero {d : ℕ} (i : Fin d) : dz i * dz i = 0 :=
  ExteriorAlgebra.ι_sq_zero _

theorem dbar_square_zero {d : ℕ} (i : Fin d) : dbar i * dbar i = 0 :=
  ExteriorAlgebra.ι_sq_zero _

example : formTopCoefficient 1 (matrixForm (1 : Matrix (Fin 1) (Fin 1) ℂ)) = 1 := by
  have h : matrixForm (1 : Matrix (Fin 1) (Fin 1) ℂ) = formTopVolume 1 := by
    simp [matrixForm, formTopVolume, List.ofFn_succ]
  rw [h, formTopCoefficient_volume]

def swapFormLabel {d : ℕ} (i : FormLabel d) : FormLabel d :=
  if h : i.val % 2 = 0 then ⟨i.val + 1, by omega⟩ else ⟨i.val - 1, by omega⟩

theorem swapFormLabel_involutive {d : ℕ} :
    Function.Involutive (@swapFormLabel d) := by
  intro i
  apply Fin.ext
  by_cases h : i.val % 2 = 0
  · have hn : (i.val + 1) % 2 ≠ 0 := by omega
    simp [swapFormLabel, h, hn]
  · have he : (i.val - 1) % 2 = 0 := by omega
    simp [swapFormLabel, h, he]
    omega

def swapFormLabelEquiv (d : ℕ) : Equiv.Perm (FormLabel d) :=
  swapFormLabel_involutive.toPerm _

theorem swapFormLabel_dz {d : ℕ} (i : Fin d) : swapFormLabel (dzLabel i) = dbarLabel i := by
  apply Fin.ext
  have he : (2 * i.val) % 2 = 0 := by omega
  simp [swapFormLabel, dzLabel, dbarLabel, he]

theorem swapFormLabel_dbar {d : ℕ} (i : Fin d) : swapFormLabel (dbarLabel i) = dzLabel i := by
  rw [← swapFormLabel_dz i]
  exact swapFormLabel_involutive _

noncomputable def conjugateFormVector {d : ℕ} (v : FormVectors d) : FormVectors d :=
  Finsupp.equivMapDomain (swapFormLabelEquiv d) (Finsupp.mapRange star (by simp) v)

theorem conjugateFormVector_apply {d : ℕ} (v : FormVectors d) (i : FormLabel d) :
    conjugateFormVector v i = star (v (swapFormLabel i)) := by
  simp [conjugateFormVector, Finsupp.equivMapDomain_apply, swapFormLabelEquiv]

theorem conjugateFormVector_add {d : ℕ} (x y : FormVectors d) :
    conjugateFormVector (x + y) = conjugateFormVector x + conjugateFormVector y := by
  ext i
  simp [conjugateFormVector_apply]

theorem conjugateFormVector_smul {d : ℕ} (c : ℂ) (v : FormVectors d) :
    conjugateFormVector (c • v) = star c • conjugateFormVector v := by
  ext i
  simp [conjugateFormVector_apply, smul_eq_mul, star_mul, mul_comm]

theorem conjugateFormVector_involutive {d : ℕ} :
    Function.Involutive (@conjugateFormVector d) := by
  intro x
  ext i
  simp [conjugateFormVector_apply, swapFormLabel_involutive i]

theorem conjugateFormVector_single {d : ℕ} (i : FormLabel d) (a : ℂ) :
    conjugateFormVector (Finsupp.single i a) = Finsupp.single (swapFormLabel i) (star a) := by
  rw [conjugateFormVector, Finsupp.mapRange_single, Finsupp.equivMapDomain_single]
  rfl

/-- A separate type synonym keeps the twisted scalar action disjoint in typeclass search. -/
private def FormConjugateTarget (d : ℕ) := FormAlgebra d

private noncomputable instance (d : ℕ) : Ring (FormConjugateTarget d) :=
  inferInstanceAs (Ring (FormAlgebra d))

private noncomputable instance (d : ℕ) : Algebra ℂ (FormConjugateTarget d) :=
  Algebra.compHom (FormAlgebra d) (starRingEnd ℂ)

private noncomputable def formConjugateGenerator (d : ℕ) :
    FormVectors d →ₗ[ℂ] FormConjugateTarget d where
  toFun v := ExteriorAlgebra.ι ℂ (conjugateFormVector v)
  map_add' x y := by
    change ExteriorAlgebra.ι ℂ (conjugateFormVector (x + y)) = _
    rw [conjugateFormVector_add, map_add]
    rfl
  map_smul' c x := by
    change ExteriorAlgebra.ι ℂ (conjugateFormVector (c • x)) =
      star c • ExteriorAlgebra.ι ℂ (conjugateFormVector x)
    rw [conjugateFormVector_smul, map_smul]

private noncomputable def formConjugateLift (d : ℕ) :
    FormAlgebra d →ₐ[ℂ] FormConjugateTarget d :=
  ExteriorAlgebra.lift ℂ ⟨formConjugateGenerator d,
    fun v => ExteriorAlgebra.ι_sq_zero (conjugateFormVector v)⟩

/-- Coefficient conjugation and interchange of the two sets of exterior generators. -/
noncomputable def formConj (d : ℕ) : FormAlgebra d →+* FormAlgebra d :=
  (formConjugateLift d).toRingHom

theorem formConj_ι {d : ℕ} (v : FormVectors d) :
    formConj d (ExteriorAlgebra.ι ℂ v) = ExteriorAlgebra.ι ℂ (conjugateFormVector v) :=
  ExteriorAlgebra.lift_ι_apply ℂ (formConjugateGenerator d) _ v

theorem formConj_algebraMap (d : ℕ) (c : ℂ) :
    formConj d (algebraMap ℂ (FormAlgebra d) c) =
      algebraMap ℂ (FormAlgebra d) (star c) :=
  (formConjugateLift d).commutes c

theorem formConj_smul {d : ℕ} (c : ℂ) (x : FormAlgebra d) :
    formConj d (c • x) = star c • formConj d x := by
  simp only [Algebra.smul_def, map_mul, formConj_algebraMap]

theorem formConj_involutive (d : ℕ) : Function.Involutive (formConj d) := by
  intro x
  induction x using ExteriorAlgebra.induction with
  | algebraMap r => simp [formConj_algebraMap]
  | ι v => rw [formConj_ι, formConj_ι, conjugateFormVector_involutive]
  | mul x y hx hy => simp [map_mul, hx, hy]
  | add x y hx hy => simp [map_add, hx, hy]

theorem formConj_dz {d : ℕ} (i : Fin d) : formConj d (dz i) = dbar i := by
  simp [dz, dbar, formConj_ι, conjugateFormVector_single, swapFormLabel_dz]

theorem formConj_dbar {d : ℕ} (i : Fin d) : formConj d (dbar i) = dz i := by
  rw [← formConj_dz i, formConj_involutive]

theorem formConj_dz_mul_dbar {d : ℕ} (i j : Fin d) :
    formConj d (dz i * dbar j) = -(dz j * dbar i) := by
  rw [map_mul, formConj_dz, formConj_dbar]
  apply eq_neg_of_add_eq_zero_left
  exact ExteriorAlgebra.ι_add_mul_swap _ _


open Matrix in
theorem formConj_matrixForm {d : ℕ} (M : Matrix (Fin d) (Fin d) ℂ) :
    formConj d (matrixForm M) = matrixForm Mᴴ := by
  simp only [matrixForm, formConj_smul, map_sum, formConj_dz_mul_dbar,
    show star Complex.I = -Complex.I by simp, smul_neg, Finset.sum_neg_distrib,
    neg_smul, neg_neg, Matrix.conjTranspose_apply]
  rw [Finset.sum_comm]

theorem formConj_matrixForm_hermitian {d : ℕ} (M : matrixModel (Fin d)) :
    formConj d (matrixForm M.val) = matrixForm M.val := by
  rw [formConj_matrixForm, M.property.eq]

end AnisotropicBarriers
