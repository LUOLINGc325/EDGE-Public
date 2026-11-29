import MatrixDiscrepancyWedgePowerAndDeterminant
import MatrixDiscrepancyExactPolynomialDirections
import MatrixDiscrepancyPerfectExteriorCoefficientPairing

open scoped BigOperators
open Matrix

namespace AnisotropicBarriers


lemma matrixForm_crossAlpha {d : ℕ} (c z : Fin d → ℂ) :
    matrixForm (Matrix.vecMulVec c (star z)) =
      Complex.I • (formAlpha c * formConj d (formAlpha z)) := by
  rw [formAlpha_conj]
  simp only [formAlpha, matrixForm, Matrix.vecMulVec_apply, Pi.star_apply,
    Finset.sum_mul, Finset.mul_sum, smul_mul_assoc, mul_smul_comm]
  simp only [Finset.smul_sum, smul_smul]
  rw [Finset.sum_comm]
  simp_rw [mul_comm]

noncomputable section

/-- The polarized first wedge derivative pairs the two independent complex
vectors with the trace gradient in their original order. -/
theorem formFirst {d n : ℕ} (T : List (Matrix (Fin d) (Fin d) ℂ))
    (hD : T.length + (n+1) = d) (X : Matrix (Fin d) (Fin d) ℂ) (c z : Fin d → ℂ) :
    formTopCoefficient d
        ((Complex.I • (formAlpha c * formConj d (formAlpha z))) *
          (wedgePrefix T * matrixForm X ^ n)) =
      (n.factorial : ℂ) *
        (star z ⬝ᵥ (matrixGradient X (iteratedDirectional T coordinateDeterminant) *ᵥ c)) := by
  let H := Matrix.vecMulVec c (star z)
  have hlen : (H :: T).length + n = d := by simp; omega
  have hp := formMixedDeterminant (H :: T) n hlen X
  rw [iteratedDirectional_cons, directional_trace] at hp
  change Matrix.trace (matrixGradient X (iteratedDirectional T coordinateDeterminant) *
    Matrix.vecMulVec c (star z)) = _ at hp
  rw [Matrix.mul_vecMulVec, Matrix.trace_vecMulVec, dotProduct_comm] at hp
  unfold wedgeValue at hp
  have hf : (n.factorial : ℂ) ≠ 0 := Nat.cast_ne_zero.mpr (Nat.factorial_ne_zero n)
  have h := (eq_div_iff hf).mp hp
  rw [← matrixForm_crossAlpha]
  change formTopCoefficient d ((matrixForm H) * (wedgePrefix T * matrixForm X ^ n)) = _
  simpa [wedgeValue, wedgePrefix, mul_assoc, mul_comm (n.factorial : ℂ)] using h.symm

example :
    formTopCoefficient 1
      (Complex.I • (formAlpha (fun _ : Fin 1 => 1) *
        formConj 1 (formAlpha (fun _ : Fin 1 => Complex.I)))) = -Complex.I := by
  rw [← matrixForm_crossAlpha]
  have h := formDeterminant (Matrix.vecMulVec (fun _ : Fin 1 => (1 : ℂ))
    (star (fun _ : Fin 1 => Complex.I)))
  simpa [Matrix.det_fin_one, Matrix.vecMulVec_apply, Pi.star_apply] using h

end

end AnisotropicBarriers
