import MatrixDiscrepancyHermitianSpacesAndLoewnerOrder
import Mathlib.Analysis.Matrix.Order

open Matrix
open scoped MatrixOrder BigOperators ComplexOrder

set_option maxHeartbeats 1200000

namespace AnisotropicBarriers

variable {ι : Type*} [Fintype ι] [DecidableEq ι]

/-- Exact triangular Schur factorization, valid even when the lower complement is singular. -/
theorem inverseBlockFactor (G H : Matrix ι ι ℂ) (hG : G.PosDef) :
    Matrix.fromBlocks G 1 1 H =
      (Matrix.fromBlocks (1 : Matrix ι ι ℂ) G⁻¹ 0 1)ᴴ *
        Matrix.fromBlocks G 0 0 (H - G⁻¹) *
          Matrix.fromBlocks (1 : Matrix ι ι ℂ) G⁻¹ 0 1 := by
  letI : Invertible G := hG.isUnit.invertible
  have hi : G⁻¹ᴴ = G⁻¹ := hG.isHermitian.inv.eq
  simpa only [Matrix.fromBlocks_conjTranspose, Matrix.conjTranspose_one,
    Matrix.conjTranspose_zero, hi, Matrix.invOf_eq_nonsing_inv,
    Matrix.mul_one, Matrix.one_mul] using
      (Matrix.fromBlocks_eq_of_invertible₁₁ G (1 : Matrix ι ι ℂ) 1 H)

theorem inverseBlockPSD (G H : Matrix ι ι ℂ) (hG : G.PosDef) :
    (Matrix.fromBlocks G 1 1 H).PosSemidef ↔ (H - G⁻¹).PosSemidef := by
  letI : Invertible G := hG.isUnit.invertible
  simpa using (Matrix.PosDef.fromBlocks₁₁ (1 : Matrix ι ι ℂ) H hG)

theorem inverseConvex (A B : Matrix ι ι ℂ) (hA : A.PosDef) (hB : B.PosDef)
    (t : ℝ) (ht : 0 ≤ t) (ht1 : t ≤ 1) :
    ((1-t) • A⁻¹ + t • B⁻¹ - ((1-t) • A + t • B)⁻¹).PosSemidef := by
  have hG : ((1-t) • A + t • B).PosDef := by
    by_cases he : t = 1
    · subst t
      simpa using hB
    · have hp : 0 < 1 - t := sub_pos.mpr (lt_of_le_of_ne ht1 he)
      exact (hA.smul hp).add_posSemidef (hB.posSemidef.smul ht)
  have hAblock : (Matrix.fromBlocks A 1 1 A⁻¹).PosSemidef := by
    apply (inverseBlockPSD A A⁻¹ hA).2
    simpa using (Matrix.PosSemidef.zero : (0 : Matrix ι ι ℂ).PosSemidef)
  have hBblock : (Matrix.fromBlocks B 1 1 B⁻¹).PosSemidef := by
    apply (inverseBlockPSD B B⁻¹ hB).2
    simpa using (Matrix.PosSemidef.zero : (0 : Matrix ι ι ℂ).PosSemidef)
  have hblock := (hAblock.smul (sub_nonneg.mpr ht1)).add (hBblock.smul ht)
  rw [Matrix.fromBlocks_smul, Matrix.fromBlocks_smul, Matrix.fromBlocks_add] at hblock
  have hunit : (1-t) • (1 : Matrix ι ι ℂ) + t • (1 : Matrix ι ι ℂ) = 1 := by
    rw [← add_smul, sub_add_cancel, one_smul]
  rw [hunit] at hblock
  exact (inverseBlockPSD _ _ hG).1 hblock

/-- The midpoint inequality, with no commutativity assumption. -/
theorem inverseConvex_midpoint (A B : Matrix ι ι ℂ) (hA : A.PosDef) (hB : B.PosDef) :
    ((1/2 : ℝ) • A⁻¹ + (1/2 : ℝ) • B⁻¹ -
      ((1/2 : ℝ) • A + (1/2 : ℝ) • B)⁻¹).PosSemidef := by
  convert inverseConvex A B hA hB (1/2) (by norm_num) (by norm_num) using 1 <;> norm_num

/-- Two unequal positive definite 2-by-2 matrices which do not commute. -/
theorem inverseConvex_noncommuting_witness :
    ∃ A B : Matrix (Fin 2) (Fin 2) ℂ,
      A.PosDef ∧ B.PosDef ∧ A ≠ B ∧ A * B ≠ B * A ∧
      ((1/2 : ℝ) • A⁻¹ + (1/2 : ℝ) • B⁻¹ -
        ((1/2 : ℝ) • A + (1/2 : ℝ) • B)⁻¹).PosSemidef := by
  let A : Matrix (Fin 2) (Fin 2) ℂ := 1 + Matrix.diagonal ![0,1]
  let v : Fin 2 → ℂ := ![1,1]
  let B : Matrix (Fin 2) (Fin 2) ℂ := 1 + Matrix.vecMulVec v (star v)
  have hA : A.PosDef := Matrix.PosDef.one.add_posSemidef (Matrix.PosSemidef.diagonal (by
    intro i; fin_cases i <;> norm_num))
  have hB : B.PosDef := Matrix.PosDef.one.add_posSemidef (Matrix.posSemidef_vecMulVec_self_star v)
  refine ⟨A, B, hA, hB, ?_, ?_, inverseConvex_midpoint A B hA hB⟩
  · intro h
    have he := congrArg (fun M : Matrix (Fin 2) (Fin 2) ℂ => M 0 0) h
    norm_num [A, B, v, Matrix.diagonal_apply, Matrix.vecMulVec, Matrix.one_apply] at he
  · intro h
    have he := congrArg (fun M : Matrix (Fin 2) (Fin 2) ℂ => M 0 1) h
    norm_num [A, B, v, Matrix.mul_apply, Fin.sum_univ_two, Matrix.diagonal_apply,
      Matrix.vecMulVec, Matrix.one_apply] at he

/-- Inversion is convex in the Loewner order on bundled Hermitian probes. -/
theorem inverseConvex_model (A B : matrixModel ι) (ha : A.val.PosDef) (hb : B.val.PosDef)
    (t : ℝ) (ht : 0 ≤ t) (h1 : t ≤ 1) :
    matrixLoewner
      ⟨((1-t) • A.val + t • B.val)⁻¹,
        ((A.property.smul (show IsSelfAdjoint (1-t) by simp [IsSelfAdjoint])).add
          (B.property.smul (show IsSelfAdjoint t by simp [IsSelfAdjoint]))).inv⟩
      ⟨(1-t) • A.val⁻¹ + t • B.val⁻¹,
        (A.property.inv.smul (show IsSelfAdjoint (1-t) by simp [IsSelfAdjoint])).add
          (B.property.inv.smul (show IsSelfAdjoint t by simp [IsSelfAdjoint]))⟩ :=
  inverseConvex A.val B.val ha hb t ht h1

end AnisotropicBarriers
