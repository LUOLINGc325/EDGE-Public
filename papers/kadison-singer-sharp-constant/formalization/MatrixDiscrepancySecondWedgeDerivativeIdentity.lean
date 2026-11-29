import MatrixDiscrepancyWedgePowerAndDeterminant
import MatrixDiscrepancyExactPolynomialDirections
import MatrixDiscrepancyAnnihilatorExteriorQuotient
import MatrixDiscrepancyFirstWedgeDerivativeIdentity

open scoped BigOperators
open Matrix

namespace AnisotropicBarriers

noncomputable def formBeta {d : ℕ} (M : Fin d → Matrix (Fin d) (Fin d) ℂ) : FormAlgebra d :=
  ∑ b, dz b * matrixForm (M b)

theorem formBeta_mem {d : ℕ} (M : Fin d → Matrix (Fin d) (Fin d) ℂ) :
    formBeta M ∈ forms d 2 1 := by
  dsimp [formBeta]
  refine Submodule.sum_mem _ ?_
  intro b hb
  simpa using wedge_mem_forms (dz_mem_forms b) (matrixForm_mem_forms (M b))

lemma formBeta_conj {d : ℕ} (M : Fin d → Matrix (Fin d) (Fin d) ℂ) :
    formConj d (formBeta M) = ∑ b, dbar b * matrixForm (Matrix.conjTranspose (M b)) := by
  simp only [formBeta, map_sum, map_mul, formConj_dz, formConj_matrixForm]


noncomputable section

/-- The sum of the b-th gradient columns of the b-th directional derivative. -/
def formSecondVector {d : ℕ} (T : List (Matrix (Fin d) (Fin d) ℂ))
    (X : Matrix (Fin d) (Fin d) ℂ) (M : Fin d → Matrix (Fin d) (Fin d) ℂ) : Fin d → ℂ :=
  ∑ b, matrixGradient X (directional (M b) (iteratedDirectional T coordinateDeterminant)) *ᵥ
    Pi.single b 1

theorem formSecondVector_apply {d : ℕ} (T : List (Matrix (Fin d) (Fin d) ℂ))
    (X : Matrix (Fin d) (Fin d) ℂ) (M : Fin d → Matrix (Fin d) (Fin d) ℂ) (a : Fin d) :
    formSecondVector T X M a =
      ∑ b, matrixGradient X (directional (M b) (iteratedDirectional T coordinateDeterminant)) a b := by
  simp [formSecondVector, Finset.sum_apply, Matrix.mulVec_single_one]

private theorem formAlpha_single {d : ℕ} (b : Fin d) :
    formAlpha (Pi.single b (1 : ℂ)) = dz b := by
  simp [formAlpha, Pi.single_apply, ite_smul, Finset.sum_ite_eq]

private theorem formSecond_reorder {d : ℕ} (A : Matrix (Fin d) (Fin d) ℂ)
    (z : Fin d → ℂ) (b : Fin d) :
    (dz b * matrixForm A) * formConj d (formAlpha z) =
      (dz b * formConj d (formAlpha z)) * matrixForm A := by
  have h := forms_graded_comm (matrixForm_mem_forms A) (formAlpha_conj_mem z)
  have hs : (-1 : ℂ) ^ ((0 + 1) * (1 + 1) : ℕ) = 1 := by norm_num
  rw [hs, one_smul] at h
  rw [mul_assoc, h, ← mul_assoc]

/-- The second wedge identity gives the exact pairing with the gradient-column sum. -/
theorem formSecond {d n : ℕ} (T : List (Matrix (Fin d) (Fin d) ℂ))
    (hD : T.length + (n+2) = d) (X : Matrix (Fin d) (Fin d) ℂ)
    (M : Fin d → Matrix (Fin d) (Fin d) ℂ) (z : Fin d → ℂ) :
    formTopCoefficient d ((Complex.I • (formBeta M * formConj d (formAlpha z))) *
      (wedgePrefix T * matrixForm X ^ n)) =
      (n.factorial : ℂ) * (star z ⬝ᵥ formSecondVector T X M) := by
  rw [formBeta, Finset.sum_mul, Finset.smul_sum, Finset.sum_mul, map_sum, formSecondVector,
    dotProduct_sum, Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro b _
  have hlen : (M b :: T).length + (n + 1) = d := by
    simp only [List.length_cons]
    omega
  have h := formFirst (M b :: T) hlen X (Pi.single b 1) z
  rw [formSecond_reorder]
  simpa [formAlpha_single, wedgePrefix, iteratedDirectional_cons, mul_assoc] using h


private def secondPhaseExample (b : Fin 2) : Matrix (Fin 2) (Fin 2) ℂ :=
  if b = 0 then Complex.I • Matrix.single 1 1 1 else 0

example :
    formTopCoefficient 2 (Complex.I • (formBeta secondPhaseExample *
      formConj 2 (formAlpha (Pi.single 0 1)))) = Complex.I := by
  have hβ : formBeta secondPhaseExample =
      dz (0 : Fin 2) * matrixForm (secondPhaseExample 0) := by
    simp [formBeta, Fin.sum_univ_two, secondPhaseExample, matrixForm]
  have hM : matrixForm (secondPhaseExample 0) =
      Complex.I • (Complex.I • (dz (1 : Fin 2) * dbar 1)) := by
    simp [secondPhaseExample, matrixForm_smul, matrixForm, Fin.sum_univ_two, Matrix.single_apply]
  have hV : formTopVolume 2 =
      (Complex.I • (dz (0 : Fin 2) * dbar 0)) *
        (Complex.I • (dz (1 : Fin 2) * dbar 1)) := by
    simp [formTopVolume, List.ofFn_succ]
  have hform :
      Complex.I • (formBeta secondPhaseExample * formConj 2 (formAlpha (Pi.single 0 1))) =
        Complex.I • formTopVolume 2 := by
    rw [hβ, formSecond_reorder, formAlpha_single, formConj_dz, hM, hV]
    simp [smul_mul_assoc, mul_smul_comm, smul_smul, mul_assoc]
  rw [hform, map_smul, formTopCoefficient_volume]
  simp

end

end AnisotropicBarriers
