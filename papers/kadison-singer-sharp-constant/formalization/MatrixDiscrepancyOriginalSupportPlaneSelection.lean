import MatrixDiscrepancyHermitianSpacesAndLoewnerOrder
import MatrixDiscrepancyClosedProbeForcesNegativeLargestRoot
import MatrixDiscrepancyLargestRootAtAnOriginalSupportLeaf
import MatrixDiscrepancyBasisFreePlaneCovariance
import Mathlib.Analysis.Matrix.PosDef

open Matrix
open scoped BigOperators ComplexOrder
namespace AnisotropicBarriers
noncomputable section
variable {ι κ : Type*} [Fintype ι] [DecidableEq ι] [Fintype κ]

/-- A Hermitian matrix whose real characteristic roots are all negative has
positive-definite negative. -/
theorem negativeLeaf_posDef (M : matrixModel ι) (hd : 0 < Fintype.card ι)
    (hroot : largestRealRoot (supportRealCharpoly M) < 0) : (-M.val).PosDef := by
  have hs := supportRealCharpoly_spec M
  have hmax := (largestRealRoot_spec hs.1 hs.2.2 (by rw [hs.2.1]; exact hd)).2
  have hev (i : ι) : M.property.eigenvalues i < 0 := by
    have hr : (supportRealCharpoly M).IsRoot (M.property.eigenvalues i) := by
      rw [Polynomial.IsRoot, supportRealCharpoly, Polynomial.eval_prod]
      apply Finset.prod_eq_zero (Finset.mem_univ i)
      simp
    exact lt_of_le_of_lt (hmax _ hr) hroot
  let U : Matrix ι ι ℂ := M.property.eigenvectorUnitary
  let D : Matrix ι ι ℂ := Matrix.diagonal (fun i => (-(M.property.eigenvalues i) : ℂ))
  have hu : IsUnit U := by
    exact Unitary.isUnit_coe
  have hA : -M.val = U * D * star U := by
    have h := M.property.spectral_theorem
    simp only [Unitary.conjStarAlgAut_apply, Function.comp_def, Matrix.star_eq_conjTranspose] at h
    rw [h]
    change -(U * Matrix.diagonal (fun i => (M.property.eigenvalues i : ℂ)) * Uᴴ) = U * D * Uᴴ
    have hdg : D = -Matrix.diagonal (fun i => (M.property.eigenvalues i : ℂ)) := by
      ext i j
      by_cases hij : i = j <;> simp [D, Matrix.diagonal_apply, hij]
    change -(U * Matrix.diagonal (fun i => (M.property.eigenvalues i : ℂ)) * Uᴴ) = U * D * Uᴴ
    rw [hdg, Matrix.mul_neg, Matrix.neg_mul]
  rw [hA]
  apply hu.posDef_star_right_conjugate_iff.mpr
  apply Matrix.posDef_diagonal_iff.mpr
  intro i
  exact Complex.pos_iff.mpr ⟨by simpa using neg_pos.mpr (hev i), by simp⟩



theorem selection_of_strictRoot (L : κ → planeLaw ι) (A : matrixModel ι)
    (hL : ∀ j, planeCondition (L j)) (hd : 0 < Fintype.card ι)
    (hstrict : largestRealRoot (realNodePolynomial L A hL) < 0) :
    ∃ y ∈ finiteLawSupport (planeIndependentLaw L),
      (∀ j, y j ∈ finiteLawSupport (L j).law) ∧
      (A.val - ∑ j, planeCentered (L j) (y j)).PosDef := by
  obtain ⟨y,hy,hys,hbound⟩ := supportTreeDescent L A hL hd
  refine ⟨y,hy,hys,?_⟩
  have hp := negativeLeaf_posDef (supportLeafMatrix L A y) hd (lt_of_le_of_lt hbound hstrict)
  simpa [supportLeafMatrix, neg_sub] using hp

end
end AnisotropicBarriers

namespace AnisotropicBarriers
/-- Empty-dimensional selection is nonvacuous: the actual product law has a
supported tuple and its selected zero-dimensional matrix is positive definite. -/
theorem selection_empty_witness (L : Unit → planeLaw (Fin 0)) :
    ∃ y ∈ finiteLawSupport (planeIndependentLaw L),
      ((0 : Matrix (Fin 0) (Fin 0) ℂ) - ∑ i, planeCentered (L i) (y i)).PosDef := by
  obtain ⟨y,hy⟩ := (planeIndependentLaw L).support_weights_nonempty
  exact ⟨y,hy,matrixPosDef_empty ⟨_, Matrix.isHermitian_zero.sub (isSelfAdjoint_sum _ (fun i _ => planeCentered_hermitian (L i) (y i)))⟩⟩
end AnisotropicBarriers

namespace AnisotropicBarriers
open Matrix
open scoped BigOperators ComplexOrder
noncomputable section
variable {ι Λ : Type*} [Fintype ι] [DecidableEq ι] [Fintype Λ]

/-- One tuple in the original product support makes the shifted matrix strictly positive. -/
theorem planeSelection (L : Λ → planeLaw ι) (G A : matrixModel ι)
    (hL : ∀ i, planeCondition (L i)) (hG : G.val.PosDef)
    (hb : (A.val - (G.val⁻¹ + planeCovarianceMap L G.val)).PosSemidef) :
    ∃ y ∈ finiteLawSupport (planeIndependentLaw L),
      (∀ i, y i ∈ finiteLawSupport (L i).law) ∧
      (A.val - ∑ i, planeCentered (L i) (y i)).PosDef := by
  by_cases hd : 0 < Fintype.card ι
  · exact selection_of_strictRoot L A hL hd (strictRoot L G A hL hd hG hb)
  · have hz : Fintype.card ι = 0 := by omega
    letI : IsEmpty ι := Fintype.card_eq_zero_iff.mp hz
    obtain ⟨y,hy⟩ := (planeIndependentLaw L).support_weights_nonempty
    refine ⟨y,hy,(supportTreeProduct_iff L y).1 hy,?_⟩
    exact matrixPosDef_empty ⟨_,A.property.sub
      (isSelfAdjoint_sum _ (fun i _ => planeCentered_hermitian (L i) (y i)))⟩
end
end AnisotropicBarriers
