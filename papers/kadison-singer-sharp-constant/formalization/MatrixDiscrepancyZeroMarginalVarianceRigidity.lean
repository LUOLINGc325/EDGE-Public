import MatrixDiscrepancyRectangularRankOneVarianceInterface
import MatrixDiscrepancyZeroPSDSumImpliesEveryWeightedVectorZero
import MatrixDiscrepancyFiniteOriginalSupportLawInterface

open scoped BigOperators Matrix.Norms.L2Operator
open Matrix

namespace AnisotropicBarriers

theorem finiteLaw_zeroCenteredVariance
    (p : finiteLaw ℂ) (c : ℂ)
    (h : finiteLawExpect p (fun z => ‖z - c‖ ^ 2) = (0 : ℝ)) :
    ∀ z ∈ finiteLawSupport p, z = c := by
  unfold finiteLawExpect at h
  have hnonneg : ∀ x ∈ finiteLawSupport p, 0 ≤ p.weights x • (‖x - c‖ ^ 2) := by
    intro x _
    exact smul_nonneg (p.nonneg x) (sq_nonneg ‖x - c‖)
  have hsum : (∑ x ∈ finiteLawSupport p, p.weights x • (‖x - c‖ ^ 2)) = (0 : ℝ) := by
    simpa using h
  have hterms : ∀ x ∈ finiteLawSupport p, p.weights x • (‖x - c‖ ^ 2) = 0 :=
    (Finset.sum_eq_zero_iff_of_nonneg hnonneg).mp hsum
  intro z hz
  have hterm : p.weights z • (‖z - c‖ ^ 2) = 0 := hterms z hz
  rw [smul_eq_mul] at hterm
  have hwpos : 0 < p.weights z := (finiteLawSupport_iff p z).mp hz
  have hnorm_sq : ‖z - c‖ ^ 2 = 0 :=
    (mul_eq_zero.mp hterm).resolve_left (ne_of_gt hwpos)
  have hnorm : ‖z - c‖ = 0 := sq_eq_zero_iff.mp hnorm_sq
  exact sub_eq_zero.mp (norm_eq_zero.mp hnorm)


section Marginals

variable {ι E F : Type*} [Fintype ι] [Fintype E] [Fintype F] [DecidableEq E] [DecidableEq F]
variable (M : rectangleModel ι E F)

private def vectorSquare {α : Type*} [Fintype α] (v : α → ℂ) : ℝ :=
  ∑ i, Complex.normSq (v i)

private theorem vectorSquare_nonneg {α : Type*} [Fintype α] (v : α → ℂ) :
    0 ≤ vectorSquare v :=
  Finset.sum_nonneg fun i _ => Complex.normSq_nonneg (v i)

private theorem vectorSquare_pos {α : Type*} [Fintype α] {v : α → ℂ} (h : v ≠ 0) :
    0 < vectorSquare v := by
  by_contra! h'
  have hz := le_antisymm h' (vectorSquare_nonneg v)
  apply h
  funext i
  exact Complex.normSq_eq_zero.mp
    ((Finset.sum_eq_zero_iff_of_nonneg fun j _ => Complex.normSq_nonneg (v j)).1
      hz i (Finset.mem_univ i))

private theorem dotProduct_star_self {α : Type*} [Fintype α] (v : α → ℂ) :
    star v ⬝ᵥ v = (vectorSquare v : ℂ) := by
  rw [vectorSquare, Complex.ofReal_sum]
  apply Finset.sum_congr rfl
  intro i _
  simp [Pi.star_apply, Complex.star_def, mul_comm _ (v i), Complex.mul_conj]

private theorem rectangleCoefficient_eq_vecMulVec (i : ι) :
    rectangleCoefficient M i = Matrix.vecMulVec (M.left i) (star (M.right i)) := rfl

private theorem rectanglePhi_one (M : rectangleModel ι E F) :
    rectanglePhi M 1 =
      weightedGramSum (fun i => rectangleVariance M i * vectorSquare (M.right i)) M.left := by
  rw [rectanglePhi, weightedGramSum]
  apply Finset.sum_congr rfl
  intro i _
  rw [Matrix.mul_one, rectangleCoefficient_eq_vecMulVec, Matrix.conjTranspose_vecMulVec,
    star_star, Matrix.vecMulVec_mul_vecMulVec, dotProduct_star_self]
  ext a b
  simp [Matrix.smul_apply, Complex.real_smul, smul_eq_mul, Complex.ofReal_mul, mul_assoc]

private theorem rectanglePhiAdjoint_one (M : rectangleModel ι E F) :
    rectanglePhiAdjoint M 1 =
      weightedGramSum (fun i => rectangleVariance M i * vectorSquare (M.left i)) M.right := by
  rw [rectanglePhiAdjoint, weightedGramSum]
  apply Finset.sum_congr rfl
  intro i _
  rw [Matrix.mul_one, rectangleCoefficient_eq_vecMulVec, Matrix.conjTranspose_vecMulVec,
    star_star, Matrix.vecMulVec_mul_vecMulVec, dotProduct_star_self]
  ext a b
  simp [Matrix.smul_apply, Complex.real_smul, smul_eq_mul, Complex.ofReal_mul, mul_assoc]

private theorem rectangleNonzero_vectors {i : ι} (h : rectangleCoefficient M i ≠ 0) :
    M.left i ≠ 0 ∧ M.right i ≠ 0 := by
  constructor
  · intro hl
    apply h
    simp [rectangleCoefficient_eq_vecMulVec, hl]
  · intro hr
    apply h
    ext a b
    simp [rectangleCoefficient_eq_vecMulVec, hr, Matrix.vecMulVec_apply]

private theorem zeroMarginals_variance {i : ι} (hD : rectangleCoefficient M i ≠ 0)
    (h : matrixOperatorNorm (rectanglePhi M 1) = 0 ∨
      matrixOperatorNorm (rectanglePhiAdjoint M 1) = 0) :
    rectangleVariance M i = 0 := by
  have hv := rectangleVariance_nonneg M i
  by_contra hne
  have hw := hv.lt_of_ne (Ne.symm hne)
  obtain ⟨hl, hr⟩ := rectangleNonzero_vectors M hD
  rcases h with h | h
  · rw [matrixOperatorNorm_eq_l2, norm_eq_zero, rectanglePhi_one] at h
    have H := psdSummands _ M.left
      (fun j => mul_nonneg (rectangleVariance_nonneg M j) (vectorSquare_nonneg (M.right j))) h
    exact hl (H i (mul_pos hw (vectorSquare_pos hr)))
  · rw [matrixOperatorNorm_eq_l2, norm_eq_zero, rectanglePhiAdjoint_one] at h
    have H := psdSummands _ M.right
      (fun j => mul_nonneg (rectangleVariance_nonneg M j) (vectorSquare_nonneg (M.left j))) h
    exact hr (H i (mul_pos hw (vectorSquare_pos hl)))

/-- If either marginal vanishes, every nonzero coefficient has a constant
scalar on its original positive support and all centered outcomes vanish. -/
theorem zeroMarginals
    (h : matrixOperatorNorm (rectanglePhi M 1) = 0 ∨
      matrixOperatorNorm (rectanglePhiAdjoint M 1) = 0) :
    (∀ V, rectanglePhi M V = 0) ∧
    (∀ U, rectanglePhiAdjoint M U = 0) ∧
    (∀ i, rectangleCoefficient M i ≠ 0 →
      ∀ z ∈ finiteLawSupport (M.law i), z = rectangleMean M i) ∧
    ∀ x : rectangleChoices M, rectangleZ M x = 0 := by
  have hc (i) (hD : rectangleCoefficient M i ≠ 0) :
      ∀ z ∈ finiteLawSupport (M.law i), z = rectangleMean M i :=
    finiteLaw_zeroCenteredVariance (M.law i) (rectangleMean M i) (zeroMarginals_variance M hD h)
  refine ⟨?_, ?_, hc, ?_⟩
  · intro V
    apply Finset.sum_eq_zero
    intro i _
    by_cases hD : rectangleCoefficient M i = 0
    · simp [hD]
    · rw [zeroMarginals_variance M hD h, zero_smul]
  · intro U
    apply Finset.sum_eq_zero
    intro i _
    by_cases hD : rectangleCoefficient M i = 0
    · simp [hD]
    · rw [zeroMarginals_variance M hD h, zero_smul]
  · intro x
    apply Finset.sum_eq_zero
    intro i _
    by_cases hD : rectangleCoefficient M i = 0
    · simp [hD]
    · rw [hc i hD (x i).val (x i).property, sub_self, zero_smul]

end Marginals


private noncomputable def singletonRectangle (c : ℂ) : rectangleModel Unit Unit Unit where
  left := fun _ _ => 1
  right := fun _ _ => 1
  law := fun _ => Convexity.StdSimplex.single c

example (c : ℂ) : rectangleCoefficient (singletonRectangle c) () ≠ 0 := by
  intro h
  have hh := congrFun (congrFun h ()) ()
  simpa [rectangleCoefficient, singletonRectangle] using hh

example (c : ℂ) (x : rectangleChoices (singletonRectangle c)) :
    rectangleZ (singletonRectangle c) x = 0 := by
  have hv : rectangleVariance (singletonRectangle c) () = 0 := by
    simp [rectangleVariance, rectangleMean, finiteLawMean, singletonRectangle, finiteLawExpect_single]
  have h : matrixOperatorNorm (rectanglePhi (singletonRectangle c) 1) = 0 := by
    rw [matrixOperatorNorm_eq_l2]
    simp [rectanglePhi, hv]
  exact (zeroMarginals (singletonRectangle c) (Or.inl h)).2.2.2 x

example (law : finiteLaw ℂ) :
    let M : rectangleModel Unit Unit Unit := ⟨fun _ _ => 0, fun _ _ => 1, fun _ => law⟩
    ∀ x : rectangleChoices M, rectangleZ M x = 0 := by
  intro M x
  have hD : rectangleCoefficient M () = 0 := by
    ext a b
    simp [M, rectangleCoefficient]
  have h : matrixOperatorNorm (rectanglePhiAdjoint M 1) = 0 := by
    rw [matrixOperatorNorm_eq_l2]
    simp [rectanglePhiAdjoint, hD]
  exact (zeroMarginals M (Or.inr h)).2.2.2 x

end AnisotropicBarriers
