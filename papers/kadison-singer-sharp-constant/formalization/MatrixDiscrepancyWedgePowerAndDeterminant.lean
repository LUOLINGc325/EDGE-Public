import MatrixDiscrepancyBigradedExteriorFormInterface
import MatrixDiscrepancyPerfectExteriorCoefficientPairing
import MatrixDiscrepancyExactPolynomialDirections
import MatrixDiscrepancyPairedDeterminantAndCovariance
import Mathlib.LinearAlgebra.Determinant
import Mathlib.Algebra.BigOperators.Ring.List
import Mathlib.Algebra.BigOperators.Fin
import Mathlib.Data.Nat.Choose.Sum
import Mathlib.RingTheory.MvPolynomial.EulerIdentity
import Mathlib.Algebra.MvPolynomial.Funext

open Matrix
open scoped BigOperators

namespace AnisotropicBarriers

noncomputable section

private theorem pow_succ_add_of_square_zero {R : Type*} [Ring R] {a b : R}
    (hab : Commute a b) (haa : a * a = 0) (n : ℕ) :
    (a + b) ^ (n + 1) = b ^ (n + 1) + (n + 1) • (a * b ^ n) := by
  induction n with
  | zero => simp [add_comm]
  | succ n ih =>
    rw [pow_succ' (a + b), ih, add_mul, mul_add, mul_add, pow_succ' b (n + 1),
      mul_smul_comm, mul_smul_comm, ← mul_assoc a a, haa, zero_mul, nsmul_zero, add_zero,
      ← mul_assoc b a, hab.eq.symm, mul_assoc a b, ← pow_succ' b n]
    simp only [add_nsmul, one_nsmul]
    abel

private theorem list_sum_pow_of_square_zero {R : Type*} [Ring R] (l : List R)
    (h : l.Pairwise Commute) (hz : ∀ a ∈ l, a * a = 0) :
    l.sum ^ l.length = l.length.factorial • l.prod ∧ l.sum ^ (l.length + 1) = 0 := by
  induction l with
  | nil => simp
  | cons a l ih =>
    obtain ⟨hal, hl⟩ := List.pairwise_cons.mp h
    obtain ⟨hpow, hvanish⟩ := ih hl (fun x hx => hz x (List.mem_cons_of_mem a hx))
    have hc : Commute a l.sum := Commute.list_sum_right a l hal
    have ha := hz a (List.mem_cons_self)
    simp only [List.sum_cons, List.length_cons, List.prod_cons]
    constructor
    · rw [pow_succ_add_of_square_zero hc ha, hvanish, zero_add, hpow, mul_smul_comm,
        smul_smul, Nat.factorial_succ]
    · rw [pow_succ_add_of_square_zero hc ha, hvanish, mul_zero, nsmul_zero, add_zero,
        pow_succ, hvanish, zero_mul]


private def formDegreeOne {d : ℕ} (i : FormLabel d) : FormVectors d :=
  Finsupp.single i 1

private def formPair {d : ℕ} (x y : FormVectors d) : FormAlgebra d :=
  Complex.I • (ExteriorAlgebra.ι ℂ x * ExteriorAlgebra.ι ℂ y)

private theorem formPair_eq_ιMulti {d : ℕ} (x y : FormVectors d) :
    formPair x y = Complex.I • ExteriorAlgebra.ιMulti ℂ 2 ![x, y] := by
  simp [formPair, ExteriorAlgebra.ιMulti_succ_apply,
    ExteriorAlgebra.ιMulti_zero_apply, Matrix.vecTail]

private theorem commute_formPair {d : ℕ} (x y v w : FormVectors d) :
    Commute (formPair x y) (formPair v w) := by
  change formPair x y * formPair v w = formPair v w * formPair x y
  simp only [formPair_eq_ιMulti, smul_mul_assoc, mul_smul_comm]
  congr 2
  have h := ExteriorAlgebra.ιMulti_mul_ιMulti_anticomm ℂ ![x, y] ![v, w]
  have hs : (-1 : ℤˣ) ^ (2 * 2 : ℕ) = 1 := by decide
  simpa only [hs, one_smul] using h

private theorem formPair_square_zero {d : ℕ} (x y : FormVectors d) :
    formPair x y * formPair x y = 0 := by
  let a := ExteriorAlgebra.ι ℂ x
  let b := ExteriorAlgebra.ι ℂ y
  have hba : b * a = -(a * b) :=
    eq_neg_of_add_eq_zero_left (ExteriorAlgebra.ι_add_mul_swap y x)
  have hbb : b * b = 0 := ExteriorAlgebra.ι_sq_zero y
  have h : a * b * (a * b) = 0 := by
    calc
      a * b * (a * b) = a * ((b * a) * b) := by simp [mul_assoc]
      _ = 0 := by rw [hba, neg_mul, mul_assoc a b b, hbb, mul_zero, neg_zero, mul_zero]
  unfold formPair
  rw [smul_mul_assoc, mul_smul_comm]
  change Complex.I • Complex.I • (a * b * (a * b)) = 0
  rw [h, smul_zero, smul_zero]


private def labelParity (d : ℕ) : Fin d ⊕ Fin d ≃ FormLabel d :=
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

private def labelBasis (d : ℕ) : Module.Basis (FormLabel d) ℂ (FormVectors d) :=
  Finsupp.basisSingleOne

private def splitBasis (d : ℕ) : Module.Basis (Fin d ⊕ Fin d) ℂ (FormVectors d) :=
  (labelBasis d).reindex (labelParity d).symm

private theorem splitBasis_inl {d : ℕ} (i : Fin d) :
    splitBasis d (Sum.inl i) = formDegreeOne (dzLabel i) := by
  rw [splitBasis, Module.Basis.reindex_apply, Equiv.symm_symm]
  rfl

private theorem splitBasis_inr {d : ℕ} (i : Fin d) :
    splitBasis d (Sum.inr i) = formDegreeOne (dbarLabel i) := by
  rw [splitBasis, Module.Basis.reindex_apply, Equiv.symm_symm]
  rfl

private def antiFormMap {d : ℕ} (A : Matrix (Fin d) (Fin d) ℂ) :
    FormVectors d →ₗ[ℂ] FormVectors d :=
  (Matrix.fromBlocks (1 : Matrix (Fin d) (Fin d) ℂ) 0 0 Aᵀ).toLin
    (splitBasis d) (splitBasis d)

private theorem antiFormMap_det {d : ℕ} (A : Matrix (Fin d) (Fin d) ℂ) :
    LinearMap.det (antiFormMap A) = A.det := by
  simp [antiFormMap, LinearMap.det_toLin, Matrix.det_fromBlocks_zero₂₁]

private theorem antiFormMap_dz {d : ℕ} (A : Matrix (Fin d) (Fin d) ℂ) (i : Fin d) :
    antiFormMap A (formDegreeOne (dzLabel i)) = formDegreeOne (dzLabel i) := by
  rw [← splitBasis_inl, antiFormMap, Matrix.toLin_self, Fintype.sum_sum_type]
  simp [Matrix.one_apply]

private theorem antiFormMap_dbar {d : ℕ} (A : Matrix (Fin d) (Fin d) ℂ) (i : Fin d) :
    antiFormMap A (formDegreeOne (dbarLabel i)) =
      ∑ j, A i j • formDegreeOne (dbarLabel j) := by
  rw [← splitBasis_inr, antiFormMap, Matrix.toLin_self, Fintype.sum_sum_type]
  simp [splitBasis_inr]


private def rowForm {d : ℕ} (A : Matrix (Fin d) (Fin d) ℂ) (i : Fin d) : FormAlgebra d :=
  formPair (formDegreeOne (dzLabel i)) (∑ j, A i j • formDegreeOne (dbarLabel j))

private theorem matrixForm_eq_row_sum {d : ℕ} (A : Matrix (Fin d) (Fin d) ℂ) :
    matrixForm A = ∑ i, rowForm A i := by
  rw [matrixForm, Finset.smul_sum]
  apply Finset.sum_congr rfl
  intro i _
  simp only [rowForm, formPair, map_sum, LinearMap.map_smul, Finset.mul_sum, mul_smul_comm]
  rfl

private theorem matrixForm_pow_eq_row_product {d : ℕ} (A : Matrix (Fin d) (Fin d) ℂ) :
    matrixForm A ^ d = d.factorial • (List.ofFn (rowForm A)).prod := by
  rw [matrixForm_eq_row_sum, ← List.sum_ofFn]
  let l := List.ofFn (rowForm A)
  have hl : l.length = d := List.length_ofFn
  have hpair : l.Pairwise Commute := by
    rw [List.pairwise_ofFn]
    intro i j _
    exact commute_formPair _ _ _ _
  have hz : ∀ a ∈ l, a * a = 0 := by
    intro a ha
    obtain ⟨i, rfl⟩ := List.mem_ofFn.mp ha
    exact formPair_square_zero _ _
  simpa [hl] using (list_sum_pow_of_square_zero l hpair hz).1

private theorem antiFormMap_topVolume {d : ℕ} (A : Matrix (Fin d) (Fin d) ℂ) :
    ExteriorAlgebra.map (antiFormMap A) (formTopVolume d) = (List.ofFn (rowForm A)).prod := by
  rw [formTopVolume, map_list_prod, List.map_ofFn]
  apply congrArg List.prod
  apply congrArg List.ofFn
  funext i
  change ExteriorAlgebra.map (antiFormMap A)
    (formPair (formDegreeOne (dzLabel i)) (formDegreeOne (dbarLabel i))) = _
  simp [formPair, rowForm, antiFormMap_dz, antiFormMap_dbar]


private theorem topVolume_eq_ιMulti (d : ℕ) :
    formTopVolume d =
      Complex.I ^ d • ExteriorAlgebra.ιMulti ℂ (2 * d) (labelBasis d) := by
  rw [formTopVolume_eq_basis]
  congr 1
  have hc : (Finset.univ : Finset (FormLabel d)).card = 2 * d := by simp [FormLabel]
  have he : Set.powersetCard.ofFinEmbEquiv.symm (Set.powersetCard.ofCard hc) =
      (OrderIso.refl (FormLabel d)).toOrderEmbedding :=
    (Finset.orderEmbOfFin_unique' hc (fun _ => Finset.mem_univ _)).symm
  rw [exteriorFormBasis, ExteriorAlgebra.basis_apply_ofCard _ hc, ExteriorAlgebra.ιMulti_family, he]
  rfl

private theorem topCoefficient_map_volume {d : ℕ} (f : FormVectors d →ₗ[ℂ] FormVectors d) :
    formTopCoefficient d (ExteriorAlgebra.map f (formTopVolume d)) = LinearMap.det f := by
  let alt := (formTopCoefficient d).compAlternatingMap
    (ExteriorAlgebra.ιMulti ℂ (2 * d) (M := FormVectors d))
  have h := DFunLike.congr_fun (alt.eq_smul_basis_det (labelBasis d))
    (f ∘ labelBasis d)
  have hD : (labelBasis d).det (f ∘ labelBasis d) = LinearMap.det f := by
    rw [Module.Basis.det_comp_basis]
    simp
  change alt (f ∘ labelBasis d) = alt (labelBasis d) • (labelBasis d).det (f ∘ labelBasis d) at h
  rw [hD] at h
  have hTop : Complex.I ^ d • alt (labelBasis d) = (1 : ℂ) := by
    rw [← formTopCoefficient_volume d, topVolume_eq_ιMulti, map_smul]
    rfl
  rw [topVolume_eq_ιMulti, map_smul, ExteriorAlgebra.map_apply_ιMulti, map_smul]
  change Complex.I ^ d • alt (f ∘ labelBasis d) = _
  rw [h]
  rw [smul_smul, ← smul_eq_mul, hTop, one_smul]

/-- The normalized top coefficient of the full wedge power is the factorial times the determinant. -/
theorem formDeterminant {d : ℕ} (A : Matrix (Fin d) (Fin d) ℂ) :
    formTopCoefficient d (matrixForm A ^ d) = (d.factorial : ℂ) * A.det := by
  rw [matrixForm_pow_eq_row_product, map_nsmul, ← antiFormMap_topVolume,
    topCoefficient_map_volume, antiFormMap_det, nsmul_eq_mul]


theorem matrixForm_add {d : ℕ} (A B : Matrix (Fin d) (Fin d) ℂ) :
    matrixForm (A + B) = matrixForm A + matrixForm B := by
  simp [matrixForm, add_smul, Finset.sum_add_distrib, smul_add]

theorem matrixForm_smul {d : ℕ} (c : ℂ) (A : Matrix (Fin d) (Fin d) ℂ) :
    matrixForm (c • A) = c • matrixForm A := by
  simp only [matrixForm, Matrix.smul_apply, smul_eq_mul, Finset.smul_sum, smul_smul]
  simp only [mul_left_comm]

theorem matrixForms_commute {d : ℕ} (A B : Matrix (Fin d) (Fin d) ℂ) :
    Commute (matrixForm A) (matrixForm B) := by
  rw [matrixForm_eq_row_sum, matrixForm_eq_row_sum]
  exact Commute.sum_left _ _ _ fun i _ =>
    Commute.sum_right _ _ _ fun j _ => commute_formPair _ _ _ _

/-- The normalized top coefficient with a fixed exterior prefix. -/
def wedgeValue {d : ℕ} (Θ : FormAlgebra d) (n : ℕ) (A : Matrix (Fin d) (Fin d) ℂ) : ℂ :=
  formTopCoefficient d (Θ * matrixForm A ^ n) / (n.factorial : ℂ)

private def wedgeLinePolynomial {d : ℕ} (Θ : FormAlgebra d) (n : ℕ)
    (A H : Matrix (Fin d) (Fin d) ℂ) : Polynomial ℂ :=
  ∑ j ∈ Finset.range (n + 1),
    Polynomial.C ((n.choose j : ℂ) *
      (formTopCoefficient d (Θ * (matrixForm H ^ j * matrixForm A ^ (n-j))) /
        (n.factorial : ℂ))) * Polynomial.X ^ j

private theorem wedgeLinePolynomial_eval {d : ℕ} (Θ : FormAlgebra d) (n : ℕ)
    (A H : Matrix (Fin d) (Fin d) ℂ) (t : ℂ) :
    (wedgeLinePolynomial Θ n A H).eval t = wedgeValue Θ n (A + t • H) := by
  rw [wedgeLinePolynomial, Polynomial.eval_finsetSum, wedgeValue, matrixForm_add, matrixForm_smul,
    add_comm (matrixForm A), ((matrixForms_commute H A).smul_left t).add_pow,
    Finset.mul_sum, map_sum, Finset.sum_div]
  apply Finset.sum_congr rfl
  intro j _
  rw [Polynomial.eval_mul, Polynomial.eval_C, Polynomial.eval_pow, Polynomial.eval_X,
    smul_pow, smul_mul_assoc, smul_mul_assoc, mul_smul_comm, map_smul]
  rw [← map_natCast (algebraMap ℂ (FormAlgebra d)) (n.choose j),
    ← Algebra.commutes, ← Algebra.smul_def, mul_smul_comm, map_smul]
  simp only [smul_eq_mul]
  ring

private theorem wedgeLinePolynomial_coeff_one {d : ℕ} (Θ : FormAlgebra d) (n : ℕ)
    (A H : Matrix (Fin d) (Fin d) ℂ) :
    (wedgeLinePolynomial Θ (n + 1) A H).coeff 1 = wedgeValue (Θ * matrixForm H) n A := by
  have hmem : 1 ∈ Finset.range (n + 1 + 1) := Finset.mem_range.mpr (by omega)
  rw [wedgeLinePolynomial, Polynomial.finsetSum_coeff]
  simp only [Polynomial.coeff_C_mul_X_pow]
  rw [Finset.sum_ite_eq, ite_eq_left hmem, Nat.choose_one_right, Nat.add_sub_cancel, pow_one,
    wedgeValue, mul_assoc, Nat.factorial_succ, Nat.cast_mul]
  have hm : (↑(n + 1) : ℂ) ≠ 0 := Nat.cast_ne_zero.mpr (Nat.succ_ne_zero n)
  field_simp

theorem formDirectional {d : ℕ} (Θ : FormAlgebra d) (n : ℕ) (p : CoordinatePolynomial (Fin d))
    (hp : ∀ A, coordinateEval A p = wedgeValue Θ (n + 1) A)
    (A H : Matrix (Fin d) (Fin d) ℂ) :
    coordinateEval A (directional H p) = wedgeValue (Θ * matrixForm H) n A := by
  have h : coordinateLine A H p = wedgeLinePolynomial Θ (n + 1) A H :=
    Polynomial.funext fun t => by
      rw [coordinateLine_eval, hp, wedgeLinePolynomial_eval]
  rw [← directional_coeff_one, h, wedgeLinePolynomial_coeff_one]

def wedgePrefix {d : ℕ} (T : List (Matrix (Fin d) (Fin d) ℂ)) : FormAlgebra d :=
  (T.map matrixForm).prod

private theorem matrixForm_commute_prefix {d : ℕ} (H : Matrix (Fin d) (Fin d) ℂ)
    (T : List (Matrix (Fin d) (Fin d) ℂ)) : Commute (matrixForm H) (wedgePrefix T) := by
  induction T with
  | nil => simp [wedgePrefix]
  | cons B T ih =>
    exact (matrixForms_commute H B).mul_right ih

theorem formMixedDeterminant {d : ℕ} (T : List (Matrix (Fin d) (Fin d) ℂ))
    (D : ℕ) (hD : T.length + D = d) (A : Matrix (Fin d) (Fin d) ℂ) :
    coordinateEval A (iteratedDirectional T coordinateDeterminant) = wedgeValue (wedgePrefix T) D A := by
  induction T generalizing D A with
  | nil =>
    simp only [List.length_nil, Nat.zero_add] at hD
    subst D
    rw [iteratedDirectional_nil, coordinateDeterminant_eval, wedgeValue]
    simp only [wedgePrefix, List.map_nil, List.prod_nil, one_mul, formDeterminant]
    have hf : (d.factorial : ℂ) ≠ 0 := Nat.cast_ne_zero.mpr (Nat.factorial_ne_zero d)
    field_simp
  | cons H T ih =>
    have hd' : T.length + (D + 1) = d := by simp at hD; omega
    rw [iteratedDirectional_cons,
      formDirectional (wedgePrefix T) D _ (fun B => ih (D+1) hd' B)]
    have hc := (matrixForm_commute_prefix H T).eq
    have hpre : wedgePrefix (H :: T) = matrixForm H * wedgePrefix T := rfl
    rw [hpre, hc]


private theorem basis_mul_disjoint_scalar {d : ℕ} {s t : Finset (FormLabel d)} (h : Disjoint s t) :
    ∃ c : ℂ, c ≠ 0 ∧
      exteriorFormBasis d s * exteriorFormBasis d t = c • exteriorFormBasis d (s ∪ t) := by
  let S : Set.powersetCard (FormLabel d) s.card := ⟨s, rfl⟩
  let T : Set.powersetCard (FormLabel d) t.card := ⟨t, rfl⟩
  have hu : (Set.powersetCard.disjUnion (s := S) (t := T) h).val = s ∪ t := by
    rw [Set.powersetCard.coe_disjUnion, Finset.disjUnion_eq_union]
  have hm := ExteriorAlgebra.basis_mul_of_disjoint (labelBasis d) S T h
  change exteriorFormBasis d s * exteriorFormBasis d t =
    (Set.powersetCard.permOfDisjoint (s := S) (t := T) h).sign •
      exteriorFormBasis d (Set.powersetCard.disjUnion (s := S) (t := T) h).val at hm
  rw [hu] at hm
  obtain hp | hn := Int.units_eq_one_or ((Set.powersetCard.permOfDisjoint (s := S) (t := T) h).sign)
  · exact ⟨1, one_ne_zero, by simpa [hp] using hm⟩
  · exact ⟨-1, neg_ne_zero.mpr one_ne_zero, by simpa [hn] using hm⟩

private theorem exteriorFormBasis_empty (d : ℕ) :
    exteriorFormBasis d (∅ : Finset (FormLabel d)) = 1 := by
  rw [exteriorFormBasis, ExteriorAlgebra.basis_apply_ofCard _ (n := 0) (by simp),
    ExteriorAlgebra.ιMulti_family, ExteriorAlgebra.ιMulti_zero_apply]

private theorem matrixForm_single {d : ℕ} (i j : Fin d) :
    matrixForm (Matrix.single i j (1 : ℂ)) = Complex.I • (dz i * dbar j) := by
  classical
  unfold matrixForm
  congr 1
  have h (a : Fin d) : (∑ b, Matrix.single i j (1 : ℂ) a b • (dz a * dbar b)) =
      if i = a then dz a * dbar j else 0 := by
    by_cases ha : i = a <;> simp [Matrix.single_apply, ha, ite_smul, Finset.sum_ite_eq]
  simp only [h, Finset.sum_ite_eq, Finset.mem_univ, ite_true]

private theorem formBasis_of_pure_degree {d k : ℕ} (s : Finset (FormLabel d))
    (h₁ : formHolomorphicDegree s = k) (h₂ : formAntiholomorphicDegree s = k) :
    ∃ T : List (Matrix (Fin d) (Fin d) ℂ), T.length = k ∧ ∃ c : ℂ, c ≠ 0 ∧
      wedgePrefix T = c • exteriorFormBasis d s := by
  induction k generalizing s with
  | zero =>
    have h₁' := Finset.card_eq_zero.mp h₁
    have h₂' := Finset.card_eq_zero.mp h₂
    have h : s = ∅ := by
      apply Finset.eq_empty_iff_forall_notMem.mpr
      intro i hi
      rcases Nat.mod_two_eq_zero_or_one i.val with he | ho
      · have h : i ∈ s.filter (fun x : FormLabel d => x.val % 2 = 0) :=
          Finset.mem_filter.mpr ⟨hi, he⟩
        simp [h₁'] at h
      · have h : i ∈ s.filter (fun x : FormLabel d => x.val % 2 = 1) :=
          Finset.mem_filter.mpr ⟨hi, ho⟩
        simp [h₂'] at h
    exact ⟨[], rfl, 1, one_ne_zero, by simp [h, exteriorFormBasis_empty, wedgePrefix]⟩
  | succ k ih =>
    have hn₁ : (s.filter (fun x : FormLabel d => x.val % 2 = 0)).Nonempty :=
      Finset.card_pos.mp (show 0 < formHolomorphicDegree s by omega)
    have hn₂ : (s.filter (fun x : FormLabel d => x.val % 2 = 1)).Nonempty :=
      Finset.card_pos.mp (show 0 < formAntiholomorphicDegree s by omega)
    obtain ⟨a, ha⟩ := hn₁
    obtain ⟨b, hb⟩ := hn₂
    obtain ⟨has, hap⟩ := Finset.mem_filter.mp ha
    obtain ⟨hbs, hbp⟩ := Finset.mem_filter.mp hb
    have hab : a ≠ b := fun h => by subst b; omega
    let i : Fin d := ⟨a.val / 2, by omega⟩
    let j : Fin d := ⟨b.val / 2, by omega⟩
    have hai : dzLabel i = a := by ext; simp only [dzLabel, i]; omega
    have hbj : dbarLabel j = b := by ext; simp only [dbarLabel, j]; omega
    let s' := (s.erase a).erase b
    have h₁e : s'.filter (fun x : FormLabel d => x.val % 2 = 0) =
        (s.filter (fun x : FormLabel d => x.val % 2 = 0)).erase a := by
      ext x
      simp only [s', Finset.mem_filter, Finset.mem_erase]
      by_cases hx : x.val % 2 = 0
      · have hxb : x ≠ b := fun h => by subst x; omega
        simp [hx, hxb]
      · simp [hx]
    have h₂e : s'.filter (fun x : FormLabel d => x.val % 2 = 1) =
        (s.filter (fun x : FormLabel d => x.val % 2 = 1)).erase b := by
      ext x
      simp only [s', Finset.mem_filter, Finset.mem_erase]
      by_cases hx : x.val % 2 = 1
      · have hxa : x ≠ a := fun h => by subst x; omega
        simp [hx, hxa]
      · simp [hx]
    obtain ⟨T, hT, c, hc, hv⟩ := ih s'
      (by rw [formHolomorphicDegree, h₁e, Finset.card_erase_of_mem ha]; change formHolomorphicDegree s - 1 = k; omega)
      (by rw [formAntiholomorphicDegree, h₂e, Finset.card_erase_of_mem hb]; change formAntiholomorphicDegree s - 1 = k; omega)
    have hsg : Disjoint ({a} : Finset (FormLabel d)) {b} := by simpa using hab
    obtain ⟨q, hq, hqv⟩ := basis_mul_disjoint_scalar hsg
    simp only [exteriorFormBasis_singleton, Finset.singleton_union] at hqv
    have hd : Disjoint ({a,b} : Finset (FormLabel d)) s' := by
      simp [s', Finset.disjoint_insert_left, hab, hab.symm]
    have hu : ({a,b} : Finset (FormLabel d)) ∪ s' = s := by
      ext x
      by_cases hxa : x = a
      · subst x; simp [has]
      by_cases hxb : x = b
      · subst x; simp [hbs]
      simp [s', hxa, hxb]
    obtain ⟨r, hr, hrv⟩ := basis_mul_disjoint_scalar hd
    refine ⟨Matrix.single i j 1 :: T, by simp [hT],
      Complex.I * q * c * r, mul_ne_zero (mul_ne_zero (mul_ne_zero Complex.I_ne_zero hq) hc) hr, ?_⟩
    change matrixForm (Matrix.single i j 1) * wedgePrefix T = _
    rw [matrixForm_single, dz, dbar, hai, hbj, hqv, hv]
    simp only [smul_smul, smul_mul_assoc, mul_smul_comm, hrv, hu]
    congr 1
    ring


theorem wedgePrefix_mem {d : ℕ} (T : List (Matrix (Fin d) (Fin d) ℂ)) :
    wedgePrefix T ∈ forms d T.length T.length := by
  induction T with
  | nil =>
    have h := exteriorFormBasis_mem_forms (∅ : Finset (FormLabel d))
    simpa [wedgePrefix, exteriorFormBasis_empty, formHolomorphicDegree,
      formAntiholomorphicDegree] using h
  | cons A T h =>
    simpa [wedgePrefix, Nat.add_comm] using wedge_mem_forms (matrixForm_mem_forms A) h

theorem coordinateDeterminant_homogeneous (d : ℕ) :
    (coordinateDeterminant (ι := Fin d)).IsHomogeneous d := by
  classical
  unfold coordinateDeterminant
  rw [Matrix.det_apply]
  apply MvPolynomial.IsHomogeneous.sum
  intro σ _
  have hp : (∏ i : Fin d, MvPolynomial.X (R := ℂ) (σ i, i)).IsHomogeneous d := by
    simpa using (MvPolynomial.IsHomogeneous.prod Finset.univ
      (fun i : Fin d => MvPolynomial.X (R := ℂ) (σ i, i)) (fun _ => 1)
      (fun i _ => MvPolynomial.isHomogeneous_X ℂ (σ i, i)))
  obtain hσ | hσ := Int.units_eq_one_or σ.sign
  · simpa [hσ] using hp
  · have hn : (-∏ i : Fin d, MvPolynomial.X (R := ℂ) (σ i, i)).IsHomogeneous d :=
      (MvPolynomial.homogeneousSubmodule (Fin d × Fin d) ℂ d).neg_mem hp
    simpa only [hσ, Units.neg_smul, one_smul, Matrix.of_apply] using hn

private theorem directional_homogeneous {d n : ℕ} (H : Matrix (Fin d) (Fin d) ℂ)
    (p : CoordinatePolynomial (Fin d)) (hp : p.IsHomogeneous (n + 1)) :
    (directional H p).IsHomogeneous n := by
  unfold directional
  apply MvPolynomial.IsHomogeneous.sum
  intro ij _
  simpa using (hp.pderiv (i := ij)).C_mul (H ij.1 ij.2)

theorem formMixedDeterminant_homogeneous {d D : ℕ} (T : List (Matrix (Fin d) (Fin d) ℂ))
    (hD : T.length + D = d) : (iteratedDirectional T coordinateDeterminant).IsHomogeneous D := by
  induction T generalizing D with
  | nil =>
    simp only [List.length_nil, Nat.zero_add] at hD
    subst D
    simpa only [iteratedDirectional_nil] using coordinateDeterminant_homogeneous d
  | cons H T ih =>
    have h : T.length + (D + 1) = d := by simp at hD; omega
    exact directional_homogeneous H _ (ih h)

private theorem iteratedDirectional_zero {d : ℕ} (T : List (Matrix (Fin d) (Fin d) ℂ)) :
    iteratedDirectional T (0 : CoordinatePolynomial (Fin d)) = 0 := by
  induction T with
  | nil => rfl
  | cons H T ih => simp only [iteratedDirectional_cons, ih, directional_zero_polynomial]

/-- The mixed determinant polynomial vanishes exactly when the exterior prefix vanishes. -/
theorem formMixedDeterminant_eq_zero_iff {d D : ℕ} (T : List (Matrix (Fin d) (Fin d) ℂ))
    (hD : T.length + D = d) : iteratedDirectional T coordinateDeterminant = 0 ↔ wedgePrefix T = 0 := by
  constructor
  · intro h
    apply formDual_left (wedgePrefix_mem T)
    have hsub : d - T.length = D := by omega
    rw [hsub]
    intro y hy
    induction hy using Submodule.span_induction with
    | mem y hy =>
      obtain ⟨⟨s, hs₁, hs₂⟩, rfl⟩ := hy
      obtain ⟨U, hU, c, hc, hUc⟩ := formBasis_of_pure_degree s hs₁ hs₂
      have hz : iteratedDirectional (T ++ U) coordinateDeterminant = 0 := by
        rw [iteratedDirectional_perm (show (T ++ U).Perm (U ++ T) from List.perm_append_comm),
          iteratedDirectional_append, h, iteratedDirectional_zero]
      have hf := formMixedDeterminant (T ++ U) 0 (by simp [hU, hD]) 0
      rw [hz, map_zero, wedgeValue, pow_zero, mul_one, Nat.factorial_zero,
        Nat.cast_one, div_one] at hf
      have he : wedgePrefix (T ++ U) = wedgePrefix T * wedgePrefix U := by
        simp [wedgePrefix, List.prod_append]
      rw [he, hUc, mul_smul_comm, map_smul, smul_eq_mul] at hf
      exact (mul_eq_zero.mp hf.symm).resolve_left hc
    | zero => rw [mul_zero, map_zero]
    | add u v hu hv ihu ihv => rw [mul_add, map_add, ihu, ihv, zero_add]
    | smul c u hu ih => rw [mul_smul_comm, map_smul, ih, smul_zero]
  · intro h
    apply MvPolynomial.funext
    intro x
    let A : Matrix (Fin d) (Fin d) ℂ := fun i j => x (i,j)
    change coordinateEval A (iteratedDirectional T coordinateDeterminant) = coordinateEval A 0
    rw [formMixedDeterminant T D hD, h, wedgeValue, zero_mul, map_zero, zero_div, map_zero]

example :
    formTopCoefficient 0 (matrixForm (0 : Matrix (Fin 0) (Fin 0) ℂ) ^ 0) = 1 := by
  rw [formDeterminant]
  simp

example :
    formTopCoefficient 2 (matrixForm (!![1, Complex.I; 0, 3] : Matrix (Fin 2) (Fin 2) ℂ) ^ 2)
      = 6 := by
  rw [formDeterminant, Matrix.det_fin_two]
  norm_num [Nat.factorial]


example :
    coordinateEval (0 : Matrix (Fin 1) (Fin 1) ℂ)
      (iteratedDirectional [1] coordinateDeterminant) = 1 := by
  have h := formDeterminant (1 : Matrix (Fin 1) (Fin 1) ℂ)
  have hvol : formTopCoefficient 1 (matrixForm (1 : Matrix (Fin 1) (Fin 1) ℂ)) = 1 := by
    simpa using h
  rw [formMixedDeterminant [1] 0 (by simp)]
  simpa [wedgePrefix, wedgeValue] using hvol

end

end AnisotropicBarriers
