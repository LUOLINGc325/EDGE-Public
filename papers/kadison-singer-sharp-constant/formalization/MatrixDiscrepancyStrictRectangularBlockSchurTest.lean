import MatrixDiscrepancyHermitianSpacesAndLoewnerOrder
import Mathlib.LinearAlgebra.Matrix.SchurComplement
import Mathlib.Analysis.Matrix.PosDef
import Mathlib.Analysis.Matrix.Order
import Mathlib.Analysis.CStarAlgebra.ContinuousFunctionalCalculus.Order

open Matrix
open scoped ComplexOrder Matrix.Norms.L2Operator MatrixOrder Pointwise

namespace AnisotropicBarriers

variable {m n : Type*} [Fintype m] [Fintype n] [DecidableEq m] [DecidableEq n]

/-- The strict Schur complement criterion for a positive definite leading block.
Unlike an invertibility-only test, this includes the semidefinite requirement. -/
theorem strictSchurLeading {A : Matrix m m ℂ} (C : Matrix m n ℂ)
    (D : Matrix n n ℂ) (hA : A.PosDef) :
    (fromBlocks A C Cᴴ D).PosDef ↔ (D - Cᴴ * A⁻¹ * C).PosDef := by
  letI := hA.isUnit.invertible
  have hsemi : (fromBlocks A C Cᴴ D).PosSemidef ↔
      (D - Cᴴ * A⁻¹ * C).PosSemidef := Matrix.PosDef.fromBlocks₁₁ C D hA
  have hunit : IsUnit (fromBlocks A C Cᴴ D) ↔ IsUnit (D - Cᴴ * A⁻¹ * C) := by
    simpa only [invOf_eq_nonsing_inv] using
      (Matrix.isUnit_fromBlocks_iff_of_invertible₁₁ (A := A) (B := C) (C := Cᴴ) (D := D))
  constructor
  · intro h
    have hS := hsemi.mp h.posSemidef
    exact hS.posDef_iff_isUnit.mpr (hunit.mp h.isUnit)
  · intro h
    have hS := hsemi.mpr h.posSemidef
    exact hS.posDef_iff_isUnit.mpr (hunit.mpr h.isUnit)

/-- For a positive semidefinite finite matrix, strict positivity of its
complement is equivalent to its operator norm being strictly below one. -/
theorem strictComplement_norm (X : Matrix n n ℂ) (hX : X.PosSemidef) :
    (1 - X).PosDef ↔ ‖X‖ < 1 := by
  have hs : IsSelfAdjoint (1 - X) := by
    exact IsSelfAdjoint.sub (IsSelfAdjoint.one _) hX.isHermitian
  have hspec : (1 - X).PosDef ↔ ∀ r ∈ spectrum ℝ X, r < 1 := by
    rw [← Matrix.isStrictlyPositive_iff_posDef,
      StarOrderedRing.isStrictlyPositive_iff_spectrum_pos (R := ℝ) _ hs]
    have heq : spectrum ℝ (1 - X) = ({1} : Set ℝ) - spectrum ℝ X := by
      simpa using (spectrum.singleton_sub_eq X (1 : ℝ)).symm
    rw [heq]
    simp only [Set.singleton_sub, Set.mem_image, forall_exists_index, and_imp,
      forall_apply_eq_imp_iff₂, sub_pos]
  rw [hspec]
  by_cases hn : Nonempty n
  · letI := hn
    constructor
    · intro h
      exact h ‖X‖ (CStarAlgebra.norm_mem_spectrum_of_nonneg X hX.nonneg)
    · intro h r hr
      have := spectrum.norm_le_norm_of_mem hr
      rw [Real.norm_eq_abs] at this
      exact (le_abs_self r).trans_lt (this.trans_lt h)
  · haveI : IsEmpty n := not_nonempty_iff.mp hn
    have hzero : X = 0 := Subsingleton.elim _ _
    simp [hzero, spectrum.of_subsingleton]

/-- The normalized Schur complement is positive definite exactly for strict contractions. -/
theorem strictContraction_iff (Y : Matrix m n ℂ) :
    (1 - Yᴴ * Y).PosDef ↔ ‖Y‖ < 1 := by
  rw [strictComplement_norm _ (Matrix.posSemidef_conjTranspose_mul_self Y),
    Matrix.l2_opNorm_conjTranspose_mul_self]
  constructor <;> intro h <;> nlinarith [norm_nonneg Y, sq_nonneg (‖Y‖ - 1)]

/-- The inverse positive square root is self-adjoint and normalizes the matrix. -/
theorem inverseSqrt_spec (A : Matrix n n ℂ) (hA : A.PosDef) :
    IsUnit (CFC.sqrt A⁻¹) ∧
    (CFC.sqrt A⁻¹)ᴴ = CFC.sqrt A⁻¹ ∧
    CFC.sqrt A⁻¹ * CFC.sqrt A⁻¹ = A⁻¹ ∧
    CFC.sqrt A⁻¹ * A * CFC.sqrt A⁻¹ = 1 := by
  let S := CFC.sqrt A
  have hs2 : S * S = A := CFC.sqrt_mul_sqrt_self A hA.posSemidef.nonneg
  have hsu : IsUnit S := by
    apply (isUnit_pow_iff (n := 2) (by decide)).mp
    simpa only [sq, hs2] using hA.isUnit
  have hsinv : S⁻¹ = CFC.sqrt A⁻¹ := hA.posSemidef.inv_sqrt
  have hleft : S⁻¹ * S = 1 := Matrix.nonsing_inv_mul S ((Matrix.isUnit_iff_isUnit_det S).mp hsu)
  have hright : S * S⁻¹ = 1 := Matrix.mul_nonsing_inv S ((Matrix.isUnit_iff_isUnit_det S).mp hsu)
  refine ⟨hsinv ▸ (Matrix.isUnit_nonsing_inv_iff.mpr hsu), ?_, CFC.sqrt_mul_sqrt_self A⁻¹ hA.inv.posSemidef.nonneg, ?_⟩
  · exact (CFC.sqrt_nonneg A⁻¹).posSemidef.isHermitian
  · rw [← hsinv, ← hs2]
    simp only [Matrix.mul_assoc, hright, Matrix.mul_one, hleft]

/-- Strict Schur test for the genuine operator norm of the rectangular block. -/
theorem finiteBlockSchur (A : matrixModel m) (B : matrixModel n) (Z : Matrix m n ℂ)
    (hA : A.val.PosDef) (hB : B.val.PosDef) :
    (fromBlocks A.val (-Z) (-Zᴴ) B.val).PosDef ↔
      ‖CFC.sqrt A.val⁻¹ * Z * CFC.sqrt B.val⁻¹‖ < 1 := by
  let P := CFC.sqrt A.val⁻¹
  let Q := CFC.sqrt B.val⁻¹
  obtain ⟨hPu, hPh, hPsq, hPnorm⟩ := inverseSqrt_spec A.val hA
  obtain ⟨hQu, hQh, hQsq, hQnorm⟩ := inverseSqrt_spec B.val hB
  change IsUnit P at hPu
  change Pᴴ = P at hPh
  change P * P = A.val⁻¹ at hPsq
  change IsUnit Q at hQu
  change Qᴴ = Q at hQh
  change Q * B.val * Q = 1 at hQnorm
  have hschur : (fromBlocks A.val (-Z) (-Zᴴ) B.val).PosDef ↔
      (B.val - Zᴴ * A.val⁻¹ * Z).PosDef := by
    simpa using strictSchurLeading (-Z) B.val hA
  have hcalc : star Q * (B.val - Zᴴ * A.val⁻¹ * Z) * Q =
      1 - (P * Z * Q)ᴴ * (P * Z * Q) := by
    rw [Matrix.star_eq_conjTranspose, hQh, Matrix.mul_sub, Matrix.sub_mul, hQnorm]
    simp only [Matrix.conjTranspose_mul, hPh, hQh, ← hPsq]
    simp only [Matrix.mul_assoc]
  rw [hschur, ← hQu.posDef_star_left_conjugate_iff, hcalc, strictContraction_iff]

end AnisotropicBarriers
