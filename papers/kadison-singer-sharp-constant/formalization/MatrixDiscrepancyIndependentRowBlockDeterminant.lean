import MatrixDiscrepancyRankOneAffineDeterminant
import MatrixDiscrepancyAdjugateDeterminantDerivative

open Matrix
open scoped BigOperators

namespace AnisotropicBarriers

noncomputable section
variable {ι : Type*} [Fintype ι] [DecidableEq ι]

/-- The actual square block matrix with an independent upper row and lower column. -/
def independentBlock (a : ℂ) (y z : ι → ℂ) (B : Matrix ι ι ℂ) :
    Matrix (Unit ⊕ ι) (Unit ⊕ ι) ℂ :=
  Matrix.fromBlocks (fun _ _ => a) (Matrix.replicateRow Unit y) (Matrix.replicateCol Unit z) B

/-- For any background, the increment in a rank-one direction is the trace
of its product with the adjugate. -/
theorem det_rankOne_increment (B : Matrix ι ι ℂ) (z y : ι → ℂ) :
    (B + Matrix.vecMulVec z y).det = B.det + Matrix.trace (B.adjugate * Matrix.vecMulVec z y) := by
  let H := Matrix.vecMulVec z y
  have line : coordinateLine B H (coordinateDeterminant : CoordinatePolynomial ι) =
      Polynomial.C B.det + Polynomial.C ((B + H).det - B.det) * Polynomial.X := by
    apply Polynomial.funext
    intro t
    rw [coordinateLine_eval, coordinateDeterminant_eval]
    simp only [Polynomial.eval_add, Polynomial.eval_mul, Polynomial.eval_C, Polynomial.eval_X]
    have h := rankOne_det_affine B z y t
    change (B + t • H).det = _ at h
    rw [h]
    ring
  have hcoeff := directional_coeff_one B H (coordinateDeterminant : CoordinatePolynomial ι)
  rw [line, directional_trace, detGradient] at hcoeff
  simp only [Polynomial.coeff_add, Polynomial.coeff_C, Polynomial.coeff_mul_X, Nat.reduceSub,
    Polynomial.coeff_C_zero] at hcoeff
  dsimp [H] at hcoeff ⊢
  linear_combination hcoeff

/-- Rank-one determinant subtraction, valid also at singular matrices. -/
theorem det_sub_outer (B : Matrix ι ι ℂ) (z y : ι → ℂ) :
    (B - Matrix.vecMulVec z y).det = B.det - y ⬝ᵥ B.adjugate *ᵥ z := by
  have h := det_rankOne_increment B (-z) y
  have hz : Matrix.vecMulVec (-z) y = -Matrix.vecMulVec z y := by
    ext i j
    simp [Matrix.vecMulVec_apply]
  rw [hz, ← sub_eq_add_neg, Matrix.mul_neg, Matrix.trace_neg, Matrix.mul_vecMulVec,
    Matrix.trace_vecMulVec, dotProduct_comm] at h
  exact h

/-- Unit-pivot Schur reduction, with no condition on B. -/
theorem independentBlock_one (B : Matrix ι ι ℂ) (y z : ι → ℂ) :
    (independentBlock 1 y z B).det = (B - Matrix.vecMulVec z y).det := by
  have hu : (fun _ _ : Unit => (1 : ℂ)) = (1 : Matrix Unit Unit ℂ) := by
    ext i j
    cases i; cases j
    simp
  have hm : Matrix.replicateCol Unit z * Matrix.replicateRow Unit y = Matrix.vecMulVec z y := by
    ext i j
    simp [Matrix.mul_apply, Matrix.replicateCol, Matrix.replicateRow, Matrix.vecMulVec_apply]
  unfold independentBlock
  rw [hu, Matrix.det_fromBlocks_one₁₁, hm]

/-- The first diagonal cofactor is det B, also when B is singular or empty. -/
theorem independentBlock_first_cofactor (B : Matrix ι ι ℂ) (y z : ι → ℂ) :
    (independentBlock 1 y z B).adjugate (Sum.inl ()) (Sum.inl ()) = B.det := by
  rw [Matrix.adjugate_apply]
  have hrow : (independentBlock 1 y z B).updateRow (Sum.inl ()) (Pi.single (Sum.inl ()) 1) =
      Matrix.fromBlocks (1 : Matrix Unit Unit ℂ) (0 : Matrix Unit ι ℂ)
        (Matrix.replicateCol Unit z) B := by
    ext (i | i) (j | j)
    · cases i; cases j
      simp [independentBlock, Matrix.updateRow_apply, Matrix.fromBlocks]
    · cases i
      simp [independentBlock, Matrix.updateRow_apply, Pi.single_apply]
    · cases j
      simp [independentBlock, Matrix.updateRow_apply, Matrix.replicateCol, Matrix.fromBlocks]
    · simp [independentBlock, Matrix.updateRow_apply, Matrix.fromBlocks]
  rw [hrow, Matrix.det_fromBlocks_zero₁₂, Matrix.det_one, one_mul]

/-- Independent upper row and lower column block determinant, without any
invertibility or nonzero-dimensional assumption. -/
theorem blockDeterminant (a : ℂ) (B : Matrix ι ι ℂ) (y z : ι → ℂ) :
    (independentBlock a y z B).det = a * B.det - y ⬝ᵥ B.adjugate *ᵥ z := by
  have hmat : independentBlock a y z B = independentBlock 1 y z B +
      (a - 1) • Matrix.single (Sum.inl ()) (Sum.inl ()) 1 := by
    ext (i | i) (j | j)
    · cases i; cases j
      simp [independentBlock, Matrix.fromBlocks, Matrix.single_apply, smul_eq_mul]
    · cases i
      simp [independentBlock, Matrix.fromBlocks, Matrix.single_apply]
    · cases j
      simp [independentBlock, Matrix.fromBlocks, Matrix.single_apply]
    · simp [independentBlock, Matrix.fromBlocks, Matrix.single_apply]
  have h := det_single_line (independentBlock 1 y z B) (Sum.inl ()) (Sum.inl ()) (a - 1)
  rw [← hmat, independentBlock_first_cofactor, independentBlock_one, det_sub_outer] at h
  linear_combination h

/-- A genuinely independent complex row and column, with singular B,
retain the minus sign in the determinant. -/
theorem blockDeterminant_singularWitness (a : ℂ) :
    (independentBlock a (fun _ : Fin 1 => Complex.I)
      (fun _ : Fin 1 => (2 : ℂ)) (0 : Matrix (Fin 1) (Fin 1) ℂ)).det = -2 * Complex.I := by
  rw [blockDeterminant]
  norm_num [Matrix.det_unique, Matrix.adjugate_apply, Matrix.updateRow_self,
    dotProduct, Matrix.mulVec, Fin.sum_univ_one]
  ring

/-- The empty lower block contributes determinant one and zero correction. -/
theorem blockDeterminant_empty (a : ℂ) (B : Matrix (Fin 0) (Fin 0) ℂ)
    (y z : Fin 0 → ℂ) : (independentBlock a y z B).det = a := by
  rw [blockDeterminant]
  simp [Matrix.det_isEmpty, dotProduct]

end
end AnisotropicBarriers
