import MatrixDiscrepancyCircularNormEqualsTheTwoProbeInfimum
import MatrixDiscrepancyRectangularVariationalSupportBound
import MatrixDiscrepancyHilbertDilationEdgeEqualsRectangularNorm
import MatrixDiscrepancyFourthRootScalarCovariance
import MatrixDiscrepancyFockSemicircularRealization
import MatrixDiscrepancyCircularDilationAsWordTreeAdjacency

namespace AnisotropicBarriers
noncomputable section
variable {ι : Type*}
local instance : DecidableEq ι := Classical.decEq ι

def circularLetter (i : ι) : fockModel ι →L[ℂ] fockModel ι :=
  fockCreation (i,0) + (fockCreation (i,1)).adjoint

def circularRealDirection (i : ι) : fockOne ι :=
  lp.single 2 (i,0) (1:ℂ) + lp.single 2 (i,1) (1:ℂ)

def circularImagDirection (i : ι) : fockOne ι :=
  (-Complex.I) • (lp.single 2 (i,0) (1:ℂ) - lp.single 2 (i,1) (1:ℂ))

theorem circular_real_decompose (i : ι) :
    circularLetter i + (circularLetter i).adjoint = fockSemiVector (circularRealDirection i) := by
  unfold circularLetter circularRealDirection fockSemiVector
  rw [fockCreationVector_add, fockCreationVector_basis, fockCreationVector_basis]
  simp [add_comm, add_left_comm, add_assoc]

theorem circular_imag_decompose (i : ι) :
    (-Complex.I) • (circularLetter i - (circularLetter i).adjoint) =
      fockSemiVector (circularImagDirection i) := by
  rw [circularImagDirection, fockSemiVector, fockCreationVector_smul]
  have hs : fockCreationVector (lp.single 2 (i,0) (1:ℂ) - lp.single 2 (i,1) (1:ℂ)) =
      fockCreation (i,0) - fockCreation (i,1) := by
    rw [sub_eq_add_neg, fockCreationVector_add]
    have hn : fockCreationVector (-lp.single 2 (i,1) (1:ℂ)) = -fockCreation (i,1) := by
      calc
        fockCreationVector (-lp.single 2 (i,1) (1:ℂ)) =
            (-1:ℂ) • fockCreationVector (lp.single 2 (i,1) (1:ℂ)) := by
          convert fockCreationVector_smul (-1 : ℂ) (lp.single 2 (i,1) (1:ℂ)) using 1 <;> simp
        _ = -fockCreation (i,1) := by rw [fockCreationVector_basis]; exact neg_one_smul ℂ (fockCreation (i,1))

    rw [hn, fockCreationVector_basis]
    rfl
  rw [hs]
  simp only [← ContinuousLinearMap.star_eq_adjoint, circularLetter, star_add, star_sub,
    star_star, star_smul, map_neg, Complex.star_def, Complex.conj_I, neg_neg]
  module

/-- The two directions are mutually perpendicular and have squared norm two. -/
theorem circular_directions_inner (i : ι) :
    inner ℂ (circularRealDirection i) (circularRealDirection i) = 2 ∧
    inner ℂ (circularImagDirection i) (circularImagDirection i) = 2 ∧
    inner ℂ (circularRealDirection i) (circularImagDirection i) = 0 := by
  classical
  simp only [circularRealDirection, circularImagDirection, inner_add_left, inner_add_right,
    inner_sub_left, inner_sub_right, inner_smul_left, inner_smul_right, lp.inner_single_left,
    lp.inner_single_right, lp.single_apply, Complex.star_def, Complex.conj_I]
  norm_num
  linear_combination -2 * Complex.I_sq

def circularRotatedPair (i : ι) (j : Fin 2) : fockOne ι :=
  (((Real.sqrt 2)⁻¹ : ℝ) : ℂ) • if j = 0 then circularRealDirection i else circularImagDirection i

theorem circularRotatedPair_orthonormal (i : ι) : Orthonormal ℂ (circularRotatedPair i) := by
  classical
  have hs : (Real.sqrt 2) ^ 2 = 2 := Real.sq_sqrt (by norm_num)
  have hs0 : Real.sqrt 2 ≠ 0 := by positivity
  have hc : (((Real.sqrt 2)⁻¹ : ℝ) : ℂ) * (((Real.sqrt 2)⁻¹ : ℝ) : ℂ) * 2 = 1 := by
    have h : (Real.sqrt 2)⁻¹ * (Real.sqrt 2)⁻¹ * 2 = 1 := by field_simp; nlinarith
    exact_mod_cast h
  have h0 : (⟨0, by decide⟩ : Fin 2) = 0 := rfl
  have h1 : (⟨1, by decide⟩ : Fin 2) = 1 := rfl
  rw [orthonormal_iff_ite]
  intro a b
  have h := circular_directions_inner i
  have hcross : inner ℂ (circularImagDirection i) (circularRealDirection i) = 0 := by
    rw [← inner_conj_symm, h.2.2]
    simp
  fin_cases a <;> fin_cases b <;>
    simp only [circularRotatedPair, h0, h1, Fin.isValue, Fin.reduceEq, ↓reduceIte,
      inner_smul_left, inner_smul_right, RCLike.star_def, Complex.conj_ofReal,
      h.1, h.2.1, h.2.2, hcross, mul_zero, ← mul_assoc, hc]

/-- The actual normalized rotated fields have the free variance-one semicircular law. -/
theorem circularRotatedPair_free (i : ι) :
    FockSemicircularFamily (fun j : Fin 2 => fockSemiVector (circularRotatedPair i j)) :=
  fockSemi_orthonormal (circularRotatedPair i) (circularRotatedPair_orthonormal i)

/-- Different generator labels use disjoint one-particle coordinates. -/
theorem circular_directions_disjoint (i j : ι) (hij : i ≠ j) :
    inner ℂ (circularRealDirection i) (circularRealDirection j) = 0 ∧
    inner ℂ (circularRealDirection i) (circularImagDirection j) = 0 ∧
    inner ℂ (circularImagDirection i) (circularRealDirection j) = 0 ∧
    inner ℂ (circularImagDirection i) (circularImagDirection j) = 0 := by
  classical
  simp only [circularRealDirection, circularImagDirection, inner_add_left, inner_add_right,
    inner_sub_left, inner_sub_right, inner_smul_left, inner_smul_right,
    lp.inner_single_right, lp.single_apply, Prod.mk.injEq]
  simp [hij, Ne.symm hij]

theorem circularRotatedFamily_orthonormal :
    Orthonormal ℂ (fun a : ι × Fin 2 => circularRotatedPair a.1 a.2) := by
  classical
  rw [orthonormal_iff_ite]
  rintro ⟨i,a⟩ ⟨j,b⟩
  by_cases hij : i = j
  · subst j
    have h := orthonormal_iff_ite.mp (circularRotatedPair_orthonormal i) a b
    simpa only [Prod.mk.injEq, true_and] using h
  · have hn : (i,a) ≠ (j,b) := by simp [hij]
    have h := circular_directions_disjoint i j hij
    simp only [if_neg hn]
    unfold circularRotatedPair
    simp only [inner_smul_left, inner_smul_right]
    split_ifs <;> simp [h.1, h.2.1, h.2.2.1, h.2.2.2]

theorem circularRotatedFamily_free :
    FockSemicircularFamily (fun a : ι × Fin 2 => fockSemiVector (circularRotatedPair a.1 a.2)) :=
  fockSemi_orthonormal _ circularRotatedFamily_orthonormal

theorem fockSemiVector_realScale (r : ℝ) (v : fockOne ι) :
    fockSemiVector ((r : ℂ) • v) = (r : ℂ) • fockSemiVector v := by
  unfold fockSemiVector
  rw [fockCreationVector_smul]
  simp [← ContinuousLinearMap.star_eq_adjoint, star_smul, smul_add]
  exact (RCLike.real_smul_eq_coe_smul (K:=ℂ) r (fockCreationVector v)).symm

theorem circularRotatedPair_fields (i : ι) :
    (((Real.sqrt 2)⁻¹ : ℝ) : ℂ) • fockSemiVector (circularRotatedPair i 0) =
      (1 / 2 : ℂ) • (circularLetter i + (circularLetter i).adjoint) ∧
    (((Real.sqrt 2)⁻¹ : ℝ) : ℂ) • fockSemiVector (circularRotatedPair i 1) =
      (1 / 2 : ℂ) • ((-Complex.I) • (circularLetter i - (circularLetter i).adjoint)) := by
  have hs : (Real.sqrt 2) ^ 2 = 2 := Real.sq_sqrt (by norm_num)
  have hs0 : Real.sqrt 2 ≠ 0 := by positivity
  have hc : (((Real.sqrt 2)⁻¹ : ℝ) : ℂ) * (((Real.sqrt 2)⁻¹ : ℝ) : ℂ) = 1 / 2 := by
    have h : (Real.sqrt 2)⁻¹ * (Real.sqrt 2)⁻¹ = (1 / 2 : ℝ) := by field_simp; nlinarith
    have h2 := congrArg (fun x : ℝ => (x : ℂ)) h
    push_cast at h2
    push_cast
    exact h2
  simp only [circularRotatedPair, Fin.isValue, Fin.reduceEq, ↓reduceIte,
    fockSemiVector_realScale, smul_smul, hc, circular_real_decompose,
    circular_imag_decompose, and_self]

/-- The actual semicircular fields after the half-variance scaling. -/
def circularHalfField (i : ι) (a : Fin 2) : fockModel ι →L[ℂ] fockModel ι :=
  (((Real.sqrt 2)⁻¹ : ℝ) : ℂ) • fockSemiVector (circularRotatedPair i a)

theorem circularLetter_eq_halfFields (i : ι) :
    circularLetter i = circularHalfField i 0 + Complex.I • circularHalfField i 1 := by
  obtain ⟨hr,hi⟩ := circularRotatedPair_fields i
  unfold circularHalfField
  rw [hr,hi]
  simp only [smul_smul, smul_add, smul_sub]
  have hc : Complex.I * ((1 / 2 : ℂ) * -Complex.I) = 1 / 2 := by
    linear_combination -(1/2:ℂ) * Complex.I_sq
  rw [hc]
  module

private theorem fock_aeval_scale {J : Type*} (r : ℂ)
    (S : fockModel J →L[ℂ] fockModel J) (p : Polynomial ℂ) :
    Polynomial.aeval S (p.comp (Polynomial.C r * Polynomial.X)) =
      Polynomial.aeval (r • S) p := by
  rw [Polynomial.aeval_comp, map_mul, Polynomial.aeval_C, Polynomial.aeval_X]
  simp only [Algebra.algebraMap_eq_smul_one, smul_mul_assoc, one_mul]

private theorem fock_freeness_scale {J L : Type*}
    (S : L → fockModel J →L[ℂ] fockModel J) (hf : FockJointlyFree S) (r : ℂ) :
    FockJointlyFree (fun a => r • S a) := by
  intro w hn hc hcenter
  let f : L × Polynomial ℂ → L × Polynomial ℂ :=
    fun ap => (ap.1, ap.2.comp (Polynomial.C r * Polynomial.X))
  have hn' : w.map f ≠ [] := by simpa using hn
  have hc' : (w.map f).IsChain (fun x y => x.1 ≠ y.1) := by
    rw [List.isChain_map]
    exact hc
  have hcenter' (a) (ha : a ∈ w.map f) : fockVacuumExpectation (Polynomial.aeval (S a.1) a.2) = 0 := by
    obtain ⟨b,hb,rfl⟩ := List.mem_map.mp ha
    simpa only [f, fock_aeval_scale] using hcenter b hb
  have h := hf (w.map f) hn' hc' hcenter'
  simpa only [List.map_map, Function.comp_def, f, fock_aeval_scale] using h

theorem circularHalfField_jointlyFree (ι : Type*) :
    FockJointlyFree (fun a : ι × Fin 2 => circularHalfField a.1 a.2) :=
  fock_freeness_scale _ circularRotatedFamily_free.2.2 _

private theorem fock_operatorWord_scale {J L : Type*}
    (S : L → fockModel J →L[ℂ] fockModel J) (r : ℂ) (w : List L) :
    fockOperatorWord (fun a => r • S a) w = r ^ w.length • fockOperatorWord S w := by
  induction w with
  | nil => simp [fockOperatorWord]
  | cons a w ih =>
    rw [fockOperatorWord, ih, ContinuousLinearMap.smul_comp, ContinuousLinearMap.comp_smul,
      smul_smul, List.length_cons, pow_succ', fockOperatorWord]

/-- Joint Wick moments at variance one half. Each Wick pair contributes one half. -/
theorem circularHalfField_wick (w : List (ι × Fin 2)) :
    fockVacuumExpectation (fockOperatorWord (fun a : ι × Fin 2 => circularHalfField a.1 a.2) w) =
      ((((Real.sqrt 2)⁻¹ : ℝ) : ℂ) ^ w.length) *
        (Fintype.card (FockNoncrossingPairing w) : ℂ) := by
  unfold circularHalfField
  rw [fock_operatorWord_scale]
  change (((Real.sqrt 2 : ℝ)⁻¹ : ℝ) : ℂ)^w.length *
      fockVacuumExpectation (fockOperatorWord
        (fun a : ι × Fin 2 => fockSemiVector (circularRotatedPair a.1 a.2)) w) = _
  rw [circularRotatedFamily_free.2.1]


theorem circularHalfField_adjoint (i : ι) (a : Fin 2) :
    (circularHalfField i a).adjoint = circularHalfField i a := by
  unfold circularHalfField
  rw [← fockSemiVector_realScale]
  exact fockSemiVector_adjoint _

/-- Each of the rotated semicircular fields has variance one half, and the
cross covariance vanishes between distinct labelled fields. -/
theorem circularHalfField_secondMoment (a b : ι × Fin 2) :
    fockVacuumExpectation
      (fockOperatorWord (fun k : ι × Fin 2 => circularHalfField k.1 k.2) [a,b]) =
      if a = b then (1/2 : ℂ) else 0 := by
  rw [circularHalfField_wick, fockPairingAt_card _ _ (le_refl _)]
  have hhalf : (((Real.sqrt 2)⁻¹ : ℝ) : ℂ)^2 = 1/2 := by
    rw [← Complex.ofReal_pow, inv_pow, Real.sq_sqrt (by norm_num : (0:ℝ) ≤ 2)]
    norm_num
  simp only [List.length_cons, List.length_nil, Nat.zero_add]
  rw [hhalf]
  by_cases h : a = b
  · simp [fockStackCount, fockColor, h]
  · simp [fockStackCount, fockColor, h, Ne.symm h]

section Comparison

variable {κ : Type} {E F : Type*} [Fintype κ] [DecidableEq κ] [Fintype E] [Fintype F]
  [DecidableEq E] [DecidableEq F]

/-- The rectangular sum built from the specific real and imaginary free fields. -/
def fourPhaseFreeRectangular (M : rectangleModel κ E F) :
    circularTensor F κ →L[ℂ] circularTensor E κ :=
  ∑ i, TensorProduct.mapL
    ((Matrix.toEuclideanLin.trans LinearMap.toContinuousLinearMap) (rectangleCoefficient M i))
    (circularHalfField i 0 + Complex.I • circularHalfField i 1)

/-- The Hermitian dilation of this actual covariance-matched free rectangular sum. -/
def fourPhaseFreeDilation (M : rectangleModel κ E F) :
    WithLp 2 (circularTensor E κ × circularTensor F κ) →L[ℂ]
      WithLp 2 (circularTensor E κ × circularTensor F κ) :=
  hilbertDilation (fourPhaseFreeRectangular M)

theorem fourPhaseFreeRectangular_eq (M : rectangleModel κ E F)
    (hlaw : ∀ i, M.law i = fourPhaseLaw) :
    circularRectangular M = fourPhaseFreeRectangular M := by
  classical
  unfold circularRectangular fourPhaseFreeRectangular
  apply Finset.sum_congr rfl
  intro i _
  rw [← circularLetter_eq_halfFields, fourPhaseRectangleVariance M i (hlaw i), Real.sqrt_one]
  simp only [Complex.ofReal_one, one_smul]
  rfl

/-- The canonical circular dilation is unitarily the dilation of the indicated free fields. -/
theorem fourPhaseFreeDilation_eq (M : rectangleModel κ E F)
    (hlaw : ∀ i, M.law i = fourPhaseLaw) :
    (circularTensorSplit E F κ : _ →L[ℂ] _) ∘L circularDilation (circularRectangular M) ∘L
      ((circularTensorSplit E F κ).symm : _ →L[ℂ] _) = fourPhaseFreeDilation M := by
  rw [circularRectangular_dilation, fourPhaseFreeRectangular_eq M hlaw]
  rfl

/-- The exact four-phase covariance is matched by the joint free half-variance
fields, giving a support discrepancy bounded by their true Hermitian dilation. -/
theorem fourPhaseFree (M : rectangleModel κ E F) (hlaw : ∀ i, M.law i = fourPhaseLaw) :
    FockJointlyFree (fun a : κ × Fin 2 => circularHalfField a.1 a.2) ∧
    (∀ i : κ, circularLetter i = circularHalfField i 0 + Complex.I • circularHalfField i 1) ∧
    (∀ a b : κ × Fin 2, fockVacuumExpectation
      (fockOperatorWord (fun k : κ × Fin 2 => circularHalfField k.1 k.2) [a,b]) =
      if a = b then (1/2 : ℂ) else 0) ∧
    (∀ (i : κ) (G : Matrix (E ⊕ F) (E ⊕ F) ℂ),
      let D := RectanglePlaneCore.dilLinear M i
      finiteLawExpect (M.law i) (fun z => D z * G * D z) =
        (1/2 : ℝ) • (D 1 * G * D 1) + (1/2 : ℝ) • (D Complex.I * G * D Complex.I)) ∧
    (circularTensorSplit E F κ : _ →L[ℂ] _) ∘L circularDilation (circularRectangular M) ∘L
      ((circularTensorSplit E F κ).symm : _ →L[ℂ] _) = fourPhaseFreeDilation M ∧
    rectangleVariation M = ‖fourPhaseFreeDilation M‖ ∧
    ∃ x : rectangleChoices M, rectangleNorm M x ≤ ‖fourPhaseFreeDilation M‖ := by
  have hc : rectangleVariation M = ‖fourPhaseFreeDilation M‖ := by
    rw [circularVariation, fourPhaseFreeDilation, hilbertDilation_norm,
      fourPhaseFreeRectangular_eq M hlaw]
  refine ⟨circularHalfField_jointlyFree κ, circularLetter_eq_halfFields,
    ?_, fun i G => fourPhaseDilationCovariance M i (hlaw i) G,
    fourPhaseFreeDilation_eq M hlaw, hc, rectangleMinChoice M, (rectangleInfimum M).1.trans_eq hc⟩
  intro a b
  by_cases h : a = b
  · simpa only [if_pos h] using circularHalfField_secondMoment a b
  · simpa only [if_neg h] using circularHalfField_secondMoment a b

end Comparison

/-- A nonzero rank-one coefficient with the actual four distinct support atoms. -/
theorem fourPhaseFree_witness :
    ∃ M : rectangleModel Unit Unit Unit,
      M.law () = fourPhaseLaw ∧ rectangleCoefficient M () () () = 1 ∧
      rectangleVariance M () = 1 ∧
      ∃ x : rectangleChoices M, rectangleNorm M x ≤ ‖fourPhaseFreeDilation M‖ := by
  let M : rectangleModel Unit Unit Unit := ⟨fun _ _ => 1, fun _ _ => 1, fun _ => fourPhaseLaw⟩
  have hl (i : Unit) : M.law i = fourPhaseLaw := rfl
  have h := fourPhaseFree M hl
  exact ⟨M,hl (),by simp [M,rectangleCoefficient],fourPhaseRectangleVariance M () (hl ()),
    h.2.2.2.2.2.2⟩

end
end AnisotropicBarriers
