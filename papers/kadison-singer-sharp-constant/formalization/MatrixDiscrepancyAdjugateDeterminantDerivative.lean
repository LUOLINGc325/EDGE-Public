import MatrixDiscrepancyExactPolynomialDirections
import MatrixDiscrepancyPairedDeterminantAndCovariance
import Mathlib.LinearAlgebra.Matrix.Adjugate

open Matrix
open scoped BigOperators

namespace AnisotropicBarriers

variable {ι : Type*} [Fintype ι] [DecidableEq ι]

/-- A single coordinate update expands by the corresponding adjugate entry,
even when the background is singular. -/
theorem det_single_line (A : Matrix ι ι ℂ) (i j : ι) (t : ℂ) :
    (A + t • Matrix.single j i 1).det = A.det + t * A.adjugate i j := by
  have h : A + t • Matrix.single j i 1 =
      A.updateRow j (A j + t • Pi.single i 1) := by
    ext r c
    simp only [Matrix.updateRow_apply, Matrix.add_apply, Matrix.smul_apply,
      Matrix.single_apply, Pi.add_apply, Pi.smul_apply, Pi.single_apply]
    split_ifs <;> simp_all [smul_eq_mul]
  rw [h, Matrix.det_updateRow_add, Matrix.det_updateRow_smul,
    Matrix.updateRow_eq_self, Matrix.adjugate_apply]

/-- With the trace pairing convention, the gradient is the classical adjugate. -/
theorem detGradient (A : Matrix ι ι ℂ) :
    matrixGradient A (coordinateDeterminant : CoordinatePolynomial ι) = A.adjugate := by
  ext i j
  rw [← directional_entry A coordinateDeterminant i j, ← directional_coeff_one]
  have hline : coordinateLine A (Matrix.single j i 1) coordinateDeterminant =
      Polynomial.C A.det + Polynomial.C (A.adjugate i j) * Polynomial.X := by
    apply Polynomial.funext
    intro t
    rw [coordinateLine_eval, coordinateDeterminant_eval, det_single_line]
    simp only [Polynomial.eval_add, Polynomial.eval_mul, Polynomial.eval_C, Polynomial.eval_X]
    ring
  rw [hline]
  simp

/-- Singular background, off-diagonal update and genuinely complex coefficient. -/
example :
    ((!![(0 : ℂ), 1; 0, 0] : Matrix (Fin 2) (Fin 2) ℂ) +
      Complex.I • Matrix.single 1 0 1).det = -Complex.I := by
  norm_num [Matrix.det_fin_two, Matrix.single_apply, Matrix.add_apply, Matrix.smul_apply]

example :
    coordinateEval (!![(0 : ℂ), 1; 0, 0] : Matrix (Fin 2) (Fin 2) ℂ)
      (directional (Complex.I • Matrix.single 1 0 1)
        (coordinateDeterminant : CoordinatePolynomial (Fin 2))) = -Complex.I := by
  rw [directional_smul_direction, map_mul, directional_trace, detGradient]
  norm_num [coordinateEval, Matrix.adjugate_apply, Matrix.det_fin_two,
    Matrix.trace, Matrix.mul_apply, Matrix.single_apply, Matrix.updateRow_apply,
    Fin.sum_univ_two, Matrix.vecMul, dotProduct]

example :
    matrixGradient (0 : Matrix (Fin 1) (Fin 1) ℂ)
      (coordinateDeterminant : CoordinatePolynomial (Fin 1)) = 1 := by
  rw [detGradient]
  ext i j
  fin_cases i
  fin_cases j
  simp [Matrix.adjugate_apply, Matrix.det_unique, Matrix.updateRow_self]

example (A : Matrix (Fin 0) (Fin 0) ℂ) :
    matrixGradient A (coordinateDeterminant : CoordinatePolynomial (Fin 0)) = A.adjugate :=
  detGradient A

end AnisotropicBarriers
