import MatrixDiscrepancyHermitianSpacesAndLoewnerOrder
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Matrix.Mul

open scoped BigOperators
open Matrix

namespace AnisotropicBarriers

def weightedGramSum {J : Type*} {ι : Type*} [Fintype J]
    (w : J → ℝ) (v : J → (ι → ℂ)) : Matrix ι ι ℂ :=
  ∑ j, (w j : ℂ) • Matrix.vecMulVec (v j) (star (v j))

theorem psdSummands {J : Type*} {ι : Type*} [Fintype J]
    (w : J → ℝ) (v : J → (ι → ℂ))
    (hw : ∀ j, 0 ≤ w j) (hsum : weightedGramSum w v = 0) :
    ∀ j, 0 < w j → v j = 0 := by
  intro j hj
  funext i
  have h_entry_real :
      ((∑ k, w k * Complex.normSq ((v k) i) : ℝ) : ℂ) = 0 := by
    have h := congrFun (congrFun hsum i) i
    simpa [weightedGramSum, Matrix.sum_apply, Matrix.smul_apply, Matrix.vecMulVec_apply,
      Pi.star_apply, smul_eq_mul, Complex.star_def,
      Complex.mul_conj, Complex.ofReal_mul, Complex.ofReal_sum] using h
  have h_real : (∑ k, w k * Complex.normSq ((v k) i)) = 0 := by
    have h := congrArg Complex.re h_entry_real
    simpa using h
  have h_nonneg : ∀ k ∈ (Finset.univ : Finset J),
      0 ≤ w k * Complex.normSq ((v k) i) := by
    intro k hk
    exact mul_nonneg (hw k) (Complex.normSq_nonneg _)
  have hterm : w j * Complex.normSq ((v j) i) = 0 := by
    exact (Finset.sum_eq_zero_iff_of_nonneg h_nonneg).1 h_real j
      (Finset.mem_univ j)
  have hnorm : Complex.normSq ((v j) i) = 0 := by
    exact (mul_eq_zero.mp hterm).resolve_left (ne_of_gt hj)
  exact Complex.normSq_eq_zero.mp hnorm


/-- Applying a Hermitian compression matrix to the sum is exactly the sum of
the rank-one factors with the compressed vectors. -/
theorem weightedGramSum_compression {J ι : Type*} [Fintype J] [Fintype ι]
    (P : matrixModel ι) (w : J → ℝ) (v : J → ι → ℂ) :
    P.val * weightedGramSum w v * P.val =
      weightedGramSum w (fun j => P.val *ᵥ v j) := by
  simp only [weightedGramSum, Finset.mul_sum, Finset.sum_mul, Matrix.mul_smul,
    smul_mul_assoc, Matrix.mul_vecMulVec, Matrix.vecMulVec_mul, Matrix.star_mulVec, P.property.eq]

/-- In particular, zero compressed sum forces every positive-weight compressed
vector to vanish for an orthogonal projection. -/
theorem psdSummands_compression {J ι : Type*} [Fintype J] [Fintype ι]
    (P : matrixModel ι) (_projector : P.val * P.val = P.val)
    (w : J → ℝ) (v : J → ι → ℂ) (hw : ∀ j, 0 ≤ w j)
    (hsum : P.val * weightedGramSum w v * P.val = 0) :
    ∀ j, 0 < w j → P.val *ᵥ v j = 0 := by
  rw [weightedGramSum_compression] at hsum
  exact psdSummands w _ hw hsum

example :
    ∃ (w : Fin 2 → ℝ) (v : Fin 2 → Fin 1 → ℂ),
      0 < w 0 ∧ w 1 = 0 ∧ v 1 ≠ 0 ∧ weightedGramSum w v = 0 := by
  refine ⟨fun j => if j = 0 then 1 else 0,
      fun j _ => if j = 0 then 0 else 1, ?_, ?_, ?_, ?_⟩
  · simp
  · simp
  · intro h
    have h' := congrFun h 0
    simpa using h'
  · ext i j
    simp [weightedGramSum, Fin.sum_univ_two, Matrix.vecMulVec_apply]

end AnisotropicBarriers
