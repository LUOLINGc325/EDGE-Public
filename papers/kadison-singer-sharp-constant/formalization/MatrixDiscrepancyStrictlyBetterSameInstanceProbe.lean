import MatrixDiscrepancyThreeProjectorCovarianceCalculation
import MatrixDiscrepancyCommonProbesForHermitianCoefficients
import MatrixDiscrepancyStrictMarginalVarianceBound

open Matrix
open scoped BigOperators ComplexOrder MatrixOrder Matrix.Norms.L2Operator
namespace AnisotropicBarriers
noncomputable section

def projectorProbeMatrix : matrixModel (Fin 2) :=
  ⟨Matrix.diagonal ![(3/5:ℂ), (9/20:ℂ)], by
    apply Matrix.isHermitian_diagonal_iff.mpr
    intro i
    fin_cases i <;> norm_num [IsSelfAdjoint, Complex.star_def]⟩

theorem projectorProbeMatrix_pos : projectorProbeMatrix.val.PosDef := by
  apply Matrix.PosDef.diagonal
  intro i
  fin_cases i <;> norm_num

def projectorProbe : RectangleProbe (Fin 2) (Fin 2) :=
  rectangleCommonProbe ⟨projectorProbeMatrix, projectorProbeMatrix_pos⟩

theorem projectorProbe_cost :
    (rectangleLeftCost threeProjectorModel projectorProbe).val =
      Matrix.diagonal ![(199/60:ℂ),(589/180:ℂ)] ∧
    (rectangleRightCost threeProjectorModel projectorProbe).val =
      Matrix.diagonal ![(199/60:ℂ),(589/180:ℂ)] := by
  have h : projectorProbeMatrix.val⁻¹ + rectanglePhi threeProjectorModel projectorProbeMatrix.val =
      Matrix.diagonal ![(199/60:ℂ),(589/180:ℂ)] := by
    change (Matrix.diagonal ![(3/5:ℂ),(9/20:ℂ)])⁻¹ +
      rectanglePhi threeProjectorModel (Matrix.diagonal ![(3/5:ℂ),(9/20:ℂ)]) = _
    have hi : (Matrix.diagonal ![(3/5:ℂ),(9/20:ℂ)])⁻¹ =
        Matrix.diagonal ![(5/3:ℂ),(20/9:ℂ)] := by
      apply Matrix.inv_eq_right_inv
      rw [Matrix.diagonal_mul_diagonal]
      ext i j
      fin_cases i <;> fin_cases j <;> norm_num [Matrix.diagonal_apply,Matrix.one_apply]
    rw [threeProjector_phi_diagonal, hi]
    ext i j
    fin_cases i <;> fin_cases j <;> norm_num [Matrix.add_apply,Matrix.diagonal_apply]
  refine ⟨h,?_⟩
  change projectorProbeMatrix.val⁻¹ + rectanglePhiAdjoint threeProjectorModel projectorProbeMatrix.val = _
  rwa [threeProjector_phiAdjoint]

private theorem projectorCost_eigen (A : matrixModel (Fin 2))
    (hA : A.val = Matrix.diagonal ![(199/60:ℂ),(589/180:ℂ)]) :
    matrixLargestEigenvalue A = 199/60 := by
  apply le_antisymm
  · apply (matrixLargestEigenvalue_le_iff A _).2
    rw [hA]
    have hd : (199/60:ℝ) • (1 : Matrix (Fin 2) (Fin 2) ℂ) -
        Matrix.diagonal ![(199/60:ℂ),(589/180:ℂ)] =
        Matrix.diagonal ![0,(2/45:ℂ)] := by
      ext i j
      fin_cases i <;> fin_cases j <;>
        norm_num [Matrix.one_apply,Matrix.diagonal_apply,Matrix.smul_apply, Complex.real_smul]
    rw [hd]
    apply Matrix.PosSemidef.diagonal
    intro i
    fin_cases i <;> apply Complex.nonneg_iff.mpr <;> norm_num
  · have hs := (matrixLargestEigenvalue_le_iff A (matrixLargestEigenvalue A)).1 le_rfl
    have hh := hs.diag_nonneg (i := (0 : Fin 2))
    rw [hA] at hh
    have hr := (Complex.nonneg_iff.mp hh).1
    simp only [Matrix.sub_apply, Matrix.smul_apply, Matrix.one_apply_eq, Matrix.diagonal_apply_eq,
      Matrix.cons_val_zero, Complex.real_smul, mul_one, Complex.sub_re, Complex.ofReal_re] at hr
    simpa using (sub_nonneg.mp hr)

theorem projectorProbe_value :
    rectangleProbeValue threeProjectorModel projectorProbe = 199/60 := by
  have hl := projectorCost_eigen (rectangleLeftCost threeProjectorModel projectorProbe) projectorProbe_cost.1
  have hr := projectorCost_eigen (rectangleRightCost threeProjectorModel projectorProbe) projectorProbe_cost.2
  simp [rectangleProbeValue, hl, hr]

/-- A common probe strictly improves the marginal estimate for these same projector laws. -/
theorem exampleProjectorBound :
    rectangleProbeValue threeProjectorModel projectorProbe =
      max (199/60:ℝ) (589/180:ℝ) ∧
    max (199/60:ℝ) (589/180:ℝ) = 199/60 ∧
    (199/60:ℝ) < 2*Real.sqrt 3 ∧
    (∃ x : rectangleChoices threeProjectorModel, ‖rectangleZ threeProjectorModel x‖ < 199/60) ∧
    (∃ x : rectangleChoices threeProjectorModel, ‖rectangleZ threeProjectorModel x‖ < 2*Real.sqrt 3) := by
  have hnum : max (199/60:ℝ) (589/180:ℝ) = 199/60 := by norm_num
  refine ⟨projectorProbe_value.trans hnum.symm, hnum,?_,?_,?_⟩
  · have hs := Real.sq_sqrt (by norm_num : (0:ℝ) ≤ 3)
    have hlt : (199/60:ℝ)^2 < (2*Real.sqrt 3)^2 := by nlinarith
    exact (sq_lt_sq₀ (by positivity) (by positivity)).mp hlt
  · refine ⟨rectangleMinChoice threeProjectorModel,?_⟩
    change rectangleMinNorm threeProjectorModel < _
    rw [← projectorProbe_value]
    exact (rectangleInfimum threeProjectorModel).2 ⟨Sum.inl 0⟩ projectorProbe
  · have hl : rectangleLeftMarginal threeProjectorModel = 3 := by
      simpa only [rectangleLeftMarginal,matrixOperatorNorm_eq_l2] using threeProjector_marginal
    have hr : rectangleRightMarginal threeProjectorModel = 3 := by
      simpa only [rectangleRightMarginal,threeProjector_phiAdjoint,matrixOperatorNorm_eq_l2] using threeProjector_marginal
    obtain ⟨x,hx⟩ := marginalBound threeProjectorModel
      (by rw [hl]; norm_num) (by rw [hr]; norm_num)
    exact ⟨x,by simpa only [hl,hr,two_mul] using hx⟩

end
end AnisotropicBarriers
