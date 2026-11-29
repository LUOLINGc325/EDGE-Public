import MatrixDiscrepancySecondWedgeDerivativeIdentity
import MatrixDiscrepancyWedgePowerAndDeterminant
import MatrixDiscrepancyExactPolynomialDirections

open scoped BigOperators
open Matrix
namespace AnisotropicBarriers
noncomputable section

/-- The third differential contraction with the original adjoint order. -/
def formThirdScalar {d : ℕ} (T : List (Matrix (Fin d) (Fin d) ℂ))
    (X : Matrix (Fin d) (Fin d) ℂ) (M : Fin d → Matrix (Fin d) (Fin d) ℂ) : ℂ :=
  ∑ a, ∑ b, matrixGradient X
    (directional (M b) (directional (M a)ᴴ (iteratedDirectional T coordinateDeterminant))) a b

private theorem alpha_single {d : ℕ} (b : Fin d) :
    formAlpha (Pi.single b (1 : ℂ)) = dz b := by
  simp [formAlpha, Pi.single_apply, ite_smul, Finset.sum_ite_eq]

private theorem third_reorder {d : ℕ} (A B : Matrix (Fin d) (Fin d) ℂ) (a b : Fin d) :
    (dz b * matrixForm A) * (dbar a * matrixForm B) =
      (dz b * dbar a) * (matrixForm A * matrixForm B) := by
  have h := forms_graded_comm (matrixForm_mem_forms A) (dbar_mem_forms a)
  have hs : (-1 : ℂ) ^ ((0 + 1) * (1 + 1) : ℕ) = 1 := by norm_num
  rw [hs, one_smul] at h
  calc
    _ = dz b * (matrixForm A * dbar a) * matrixForm B := by simp [mul_assoc]
    _ = _ := by rw [h]; simp [mul_assoc]

/-- First identity (3), in arbitrary complex directions. -/
theorem formThird {d n : ℕ} (T : List (Matrix (Fin d) (Fin d) ℂ))
    (hD : T.length + (n+3) = d) (X : Matrix (Fin d) (Fin d) ℂ)
    (M : Fin d → Matrix (Fin d) (Fin d) ℂ) :
    formTopCoefficient d ((Complex.I • (formBeta M * formConj d (formBeta M))) *
      (wedgePrefix T * matrixForm X ^ n)) = (n.factorial : ℂ) * formThirdScalar T X M := by
  rw [formBeta_conj, formBeta, Finset.sum_mul]
  simp only [Finset.mul_sum, Finset.smul_sum, Finset.sum_mul, map_sum, formThirdScalar, Finset.mul_sum]
  rw [Finset.sum_comm]
  apply Finset.sum_congr rfl
  intro a _
  apply Finset.sum_congr rfl
  intro b _
  have hlen : ((M b) :: (M a)ᴴ :: T).length + (n+1) = d := by simp; omega
  have h := formFirst ((M b) :: (M a)ᴴ :: T) hlen X (Pi.single b 1) (Pi.single a 1)
  rw [alpha_single, alpha_single, formConj_dz] at h
  rw [third_reorder]
  simpa [wedgePrefix, iteratedDirectional_cons, Matrix.mulVec_single_one,
    dotProduct, Pi.single_apply, Finset.sum_ite_eq, mul_assoc] using h


private theorem prefix_conj {d : ℕ} (T : List (matrixModel (Fin d))) :
    formConj d (wedgePrefix (T.map Subtype.val)) = wedgePrefix (T.map Subtype.val) := by
  induction T with
  | nil => simp [wedgePrefix]
  | cons A T ih =>
    simp only [List.map_cons, wedgePrefix, List.map_map, List.prod_cons, map_mul,
      formConj_matrixForm_hermitian]
    simp only [wedgePrefix, List.map_map] at ih
    exact congrArg (fun z => matrixForm A.val * z) ih

/-- The contraction is real for Hermitian background and prefix matrices. -/
theorem formThird_real {d n : ℕ} (T : List (matrixModel (Fin d)))
    (hD : T.length + (n+3) = d) (X : matrixModel (Fin d))
    (M : Fin d → Matrix (Fin d) (Fin d) ℂ) :
    star (formThirdScalar (T.map Subtype.val) X.val M) =
      formThirdScalar (T.map Subtype.val) X.val M := by
  let C := wedgePrefix (T.map Subtype.val) * matrixForm X.val ^ n
  have hC : formConj d C = C := by
    dsimp [C]
    rw [map_mul, map_pow, prefix_conj, formConj_matrixForm_hermitian]
  let β : forms d 2 1 := ⟨formBeta M, formBeta_mem M⟩
  have hh := hrRepresentative_hermitian (Θ := (1 : FormAlgebra d))
    (C := C) (by simp) hC β β
  change star (liHRSign 2 1 * formTopCoefficient d
    (1 * formBeta M * formConj d (formBeta M) * C)) =
      liHRSign 2 1 * formTopCoefficient d (1 * formBeta M * formConj d (formBeta M) * C) at hh
  simp only [liHRSign_two_one, one_mul] at hh
  have ht := formThird (T.map Subtype.val) (n := n) (by simp; omega) X.val M
  change formTopCoefficient d (Complex.I • (formBeta M * formConj d (formBeta M)) * C) = _ at ht
  rw [smul_mul_assoc, map_smul, smul_eq_mul] at ht
  have hf : (n.factorial : ℂ) ≠ 0 := Nat.cast_ne_zero.mpr (Nat.factorial_ne_zero n)
  rw [star_mul, star_neg, Complex.star_def, Complex.conj_I] at hh
  have hr : star (formTopCoefficient d (formBeta M * formConj d (formBeta M) * C)) =
      -formTopCoefficient d (formBeta M * formConj d (formBeta M) * C) := by
    change star (formTopCoefficient d (formBeta M * formConj d (formBeta M) * C)) *
      (- -Complex.I) = -Complex.I * formTopCoefficient d (formBeta M * formConj d (formBeta M) * C) at hh
    have hi : Complex.I ≠ 0 := Complex.I_ne_zero
    apply (mul_left_cancel₀ hi)
    linear_combination hh
  have ht' := congrArg star ht
  rw [star_mul, star_mul] at ht'
  simp only [Complex.star_def, Complex.conj_I, map_natCast] at ht'
  change star (formTopCoefficient d (formBeta M * formConj d (formBeta M) * C)) *
    (-Complex.I) = star (formThirdScalar (T.map Subtype.val) X.val M) * (n.factorial : ℂ) at ht'
  rw [hr] at ht'
  apply (mul_left_cancel₀ hf)
  linear_combination ht - ht'


private def phaseWitness (b : Fin 3) : Matrix (Fin 3) (Fin 3) ℂ :=
  if b = 0 then Complex.I • Matrix.single 1 2 1 else 0

set_option maxHeartbeats 1200000 in
private theorem phaseWitness_adjoint : formThirdScalar [] (0 : Matrix (Fin 3) (Fin 3) ℂ) phaseWitness = -1 := by
  classical
  simp [formThirdScalar, phaseWitness, matrixGradient, iteratedDirectional_nil,
    coordinateDeterminant, Matrix.det_fin_three, directional, Fintype.sum_prod_type,
    Fin.sum_univ_three, Matrix.conjTranspose_apply, Matrix.single_apply,
    MvPolynomial.pderiv_mul,
    MvPolynomial.pderiv_X, coordinateEval, Complex.I_sq]


/-- Dropping conjugation changes the value, even for this one nonreal matrix unit. -/
private theorem phaseWitness_transpose : (∑ a : Fin 3, ∑ b : Fin 3, matrixGradient
    (0 : Matrix (Fin 3) (Fin 3) ℂ)
    (directional (phaseWitness b) (directional (phaseWitness a)ᵀ coordinateDeterminant)) a b) = 1 := by
  classical
  simp [phaseWitness, matrixGradient, coordinateDeterminant, Matrix.det_fin_three,
    directional, Fintype.sum_prod_type, Fin.sum_univ_three, Matrix.transpose_apply,
    Matrix.single_apply, MvPolynomial.pderiv_mul, MvPolynomial.pderiv_X, coordinateEval,
    Complex.I_sq]

end
end AnisotropicBarriers
