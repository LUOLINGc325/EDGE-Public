import MatrixDiscrepancyRectangularVariationalSupportBound
import MatrixDiscrepancyRectangularRankOneVarianceInterface
import MatrixDiscrepancyZeroMarginalVarianceRigidity
import Mathlib.Analysis.Matrix.Order
import Mathlib.Analysis.CStarAlgebra.ContinuousFunctionalCalculus.Order

open Matrix
open scoped BigOperators ComplexOrder MatrixOrder Matrix.Norms.L2Operator

namespace AnisotropicBarriers
noncomputable section

variable {ι E F : Type*} [Fintype ι] [Fintype E] [Fintype F] [DecidableEq E] [DecidableEq F]

def rectangleLeftMarginal (M : rectangleModel ι E F) : ℝ :=
  matrixOperatorNorm (rectanglePhi M 1)

def rectangleRightMarginal (M : rectangleModel ι E F) : ℝ :=
  matrixOperatorNorm (rectanglePhiAdjoint M 1)

def scalarMatrixProbe {n : Type*} [Fintype n] [DecidableEq n] (s : ℝ) : matrixModel n :=
  ⟨s • (1 : Matrix n n ℂ), Matrix.isHermitian_one.smul (by simp [IsSelfAdjoint])⟩

theorem scalarMatrixProbe_pos {n : Type*} [Fintype n] [DecidableEq n] (s : ℝ)
    (hs : 0 < s) : (scalarMatrixProbe (n := n) s).val.PosDef :=
  Matrix.PosDef.one.smul hs

theorem scalarMatrixProbe_inverse {n : Type*} [Fintype n] [DecidableEq n] (s : ℝ)
    (hs : s ≠ 0) : (scalarMatrixProbe (n := n) s).val⁻¹ = s⁻¹ • (1 : Matrix n n ℂ) := by
  let u : ℂˣ := Units.mk0 (s : ℂ) (by exact_mod_cast hs)
  have h := Matrix.inv_smul' (A := (1 : Matrix n n ℂ)) u (by simp)
  change (((u : ℂ) • (1 : Matrix n n ℂ))⁻¹) =
    (↑(u⁻¹) : ℂ) • (1 : Matrix n n ℂ)⁻¹ at h
  have hsmul (a : ℝ) : a • (1 : Matrix n n ℂ) = (a : ℂ) • (1 : Matrix n n ℂ) := by
    ext i j
    simp only [Matrix.smul_apply, Complex.real_smul, smul_eq_mul]
  change (s • (1 : Matrix n n ℂ))⁻¹ = s⁻¹ • 1
  rw [hsmul s, hsmul s⁻¹]
  simpa [u, Complex.ofReal_inv] using h

theorem marginalCost_ceiling {n : Type*} [Fintype n] [DecidableEq n]
    (K : Matrix n n ℂ) (hK : K.IsHermitian) (a b : ℝ)
    (ha : 0 < a) (hKnorm : matrixOperatorNorm K = a) :
    ((Real.sqrt a + Real.sqrt b) • (1 : Matrix n n ℂ) -
      (Real.sqrt b • (1 : Matrix n n ℂ) + (Real.sqrt a)⁻¹ • K)).PosSemidef := by
  have h := hK.isSelfAdjoint.le_algebraMap_norm_self
  have hnorm : ‖K‖ = a := by simpa only [matrixOperatorNorm_eq_l2] using hKnorm
  rw [hnorm, Algebra.algebraMap_eq_smul_one] at h
  have hb := (Matrix.le_iff).mp h
  have hp := hb.smul (inv_nonneg.mpr (Real.sqrt_nonneg a))
  have hs : (Real.sqrt a)⁻¹ * a = Real.sqrt a := by
    have h : Real.sqrt a * Real.sqrt a = a := by
      simpa [pow_two] using Real.sq_sqrt ha.le
    rw [inv_mul_eq_div, div_eq_iff (Real.sqrt_ne_zero'.mpr ha)]
    exact h.symm
  rw [smul_sub, smul_smul, hs] at hp
  convert hp using 1
  rw [add_smul]
  abel

theorem marginalProbe_closed (M : rectangleModel ι E F)
    (ha : 0 < rectangleLeftMarginal M) (hb : 0 < rectangleRightMarginal M) :
    let a := rectangleLeftMarginal M
    let b := rectangleRightMarginal M
    let U := scalarMatrixProbe (n := E) (Real.sqrt b)⁻¹
    let V := scalarMatrixProbe (n := F) (Real.sqrt a)⁻¹
    let A := scalarMatrixProbe (n := E) (Real.sqrt a + Real.sqrt b)
    let B := scalarMatrixProbe (n := F) (Real.sqrt a + Real.sqrt b)
    U.val.PosDef ∧ V.val.PosDef ∧
    (A.val - (U.val⁻¹ + rectanglePhi M V.val)).PosSemidef ∧
    (B.val - (V.val⁻¹ + rectanglePhiAdjoint M U.val)).PosSemidef := by
  dsimp only
  have ha' := Real.sqrt_pos.2 ha
  have hb' := Real.sqrt_pos.2 hb
  refine ⟨scalarMatrixProbe_pos _ (inv_pos.mpr hb'), scalarMatrixProbe_pos _ (inv_pos.mpr ha'), ?_, ?_⟩
  · rw [scalarMatrixProbe_inverse _ (inv_ne_zero hb'.ne'), inv_inv]
    change (_ • (1 : Matrix E E ℂ) - (_ + rectanglePhi M ((Real.sqrt (rectangleLeftMarginal M))⁻¹ • 1))).PosSemidef
    rw [rectanglePhi_smul]
    exact marginalCost_ceiling _ (rectanglePhi_hermitian M Matrix.isHermitian_one) _ _ ha rfl
  · rw [scalarMatrixProbe_inverse _ (inv_ne_zero ha'.ne'), inv_inv]
    change (_ • (1 : Matrix F F ℂ) - (_ + rectanglePhiAdjoint M ((Real.sqrt (rectangleRightMarginal M))⁻¹ • 1))).PosSemidef
    rw [rectanglePhiAdjoint_smul, add_comm (Real.sqrt (rectangleLeftMarginal M))]
    exact marginalCost_ceiling _ (rectanglePhiAdjoint_hermitian M Matrix.isHermitian_one) _ _ hb rfl

theorem hermitianCoefficient_covariance (M : rectangleModel ι E E)
    (h : ∀ i, (rectangleCoefficient M i).IsHermitian) :
    (∀ G, rectanglePhi M G = rectanglePhiAdjoint M G) ∧
    rectanglePhi M 1 = ∑ i, rectangleVariance M i • ((rectangleCoefficient M i)^2) := by
  refine ⟨?_, ?_⟩
  · intro G
    simp only [rectanglePhi, rectanglePhiAdjoint, fun i => (h i).eq]
  · simp only [rectanglePhi, fun i => (h i).eq, Matrix.mul_one, pow_two]

/-- The two scalar probes give the strict marginal-variance bound on the original support. -/
theorem marginalBound (M : rectangleModel ι E F)
    (ha : 0 < rectangleLeftMarginal M) (hb : 0 < rectangleRightMarginal M) :
    ∃ x : rectangleChoices M, ‖rectangleZ M x‖ <
      Real.sqrt (rectangleLeftMarginal M) + Real.sqrt (rectangleRightMarginal M) := by
  classical
  let a := rectangleLeftMarginal M
  let b := rectangleRightMarginal M
  let t := Real.sqrt a + Real.sqrt b
  have hE : Nonempty E := by
    by_contra h
    have : IsEmpty E := not_nonempty_iff.mp h
    simp [rectangleLeftMarginal, rectanglePhi_left_empty M, matrixOperatorNorm_eq_l2] at ha
  have hF : Nonempty F := by
    by_contra h
    have : IsEmpty F := not_nonempty_iff.mp h
    simp [rectangleRightMarginal, rectanglePhiAdjoint_right_empty M, matrixOperatorNorm_eq_l2] at hb
  obtain ⟨hU,hV,hA,hB⟩ := marginalProbe_closed M ha hb
  let P : RectangleProbe E F :=
    (⟨scalarMatrixProbe (Real.sqrt b)⁻¹,hU⟩,
      ⟨scalarMatrixProbe (Real.sqrt a)⁻¹,hV⟩)
  have h1 : matrixLargestEigenvalue (rectangleLeftCost M P) ≤ t :=
    (matrixLargestEigenvalue_le_iff _ _).2 hA
  have h2 : matrixLargestEigenvalue (rectangleRightCost M P) ≤ t :=
    (matrixLargestEigenvalue_le_iff _ _).2 hB
  have hp : rectangleProbeValue M P ≤ t := by
    simpa [rectangleProbeValue,hE,hF] using max_le h1 h2
  have hd : Nonempty (E ⊕ F) := ⟨Sum.inl (Classical.choice hE)⟩
  have hs := (rectangleInfimum M).2 hd P
  refine ⟨rectangleMinChoice M, ?_⟩
  change rectangleMinNorm M < t
  exact hs.trans_le hp

/-- Hermitian rank-one coefficients have a common squared-coefficient variance marginal. -/
theorem marginalBound_hermitian (M : rectangleModel ι E E)
    (hM : ∀ i, (rectangleCoefficient M i).IsHermitian)
    (h : 0 < matrixOperatorNorm
      (∑ i, rectangleVariance M i • ((rectangleCoefficient M i)^2))) :
    ∃ x : rectangleChoices M, ‖rectangleZ M x‖ <
      2 * Real.sqrt (matrixOperatorNorm
        (∑ i, rectangleVariance M i • ((rectangleCoefficient M i)^2))) := by
  obtain ⟨he,hv⟩ := hermitianCoefficient_covariance M hM
  have ha : 0 < rectangleLeftMarginal M := by simpa [rectangleLeftMarginal,hv] using h
  have hb : 0 < rectangleRightMarginal M := by
    simpa [rectangleRightMarginal, ← he 1, hv] using h
  obtain ⟨x,hx⟩ := marginalBound M ha hb
  refine ⟨x,?_⟩
  simpa only [rectangleLeftMarginal,rectangleRightMarginal,← he 1,hv, two_mul] using hx


/-- The common Hermitian marginal is exactly the norm of the squared-coefficient sum. -/
theorem marginalBound_hermitian_exact (M : rectangleModel ι E E)
    (hM : ∀ i, (rectangleCoefficient M i).IsHermitian) :
    let a := matrixOperatorNorm (∑ i, rectangleVariance M i • ((rectangleCoefficient M i)^2))
    rectangleLeftMarginal M = a ∧ rectangleRightMarginal M = a ∧
      (0 < a → ∃ x : rectangleChoices M, ‖rectangleZ M x‖ < 2 * Real.sqrt a) := by
  obtain ⟨he,hv⟩ := hermitianCoefficient_covariance M hM
  exact ⟨by rw [rectangleLeftMarginal,hv], by rw [rectangleRightMarginal,← he 1,hv],
    marginalBound_hermitian M hM⟩

end
end AnisotropicBarriers
