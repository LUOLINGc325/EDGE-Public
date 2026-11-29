import MatrixDiscrepancySchurDerivativeOperatorInterface
import MatrixDiscrepancyCovarianceSquareAndCompression

open Matrix
open scoped BigOperators ComplexOrder
namespace AnisotropicBarriers
noncomputable section
local instance (α : Type*) : DecidableEq α := Classical.decEq α
set_option maxHeartbeats 800000
variable {n Λ : Type*} [Fintype n] [DecidableEq n] [Fintype Λ]

/-- The projected vector occurring in the covariance square. -/
def schurTestVector (D : SchurOperators n Λ) (i : Λ) : n → ℂ :=
  D.alpha i • D.right i - D.delta i • D.left i

theorem schurTraceRank (Q : Matrix n n ℂ) (x y : n → ℂ) :
    Matrix.trace (Q * Matrix.vecMulVec x (star y)) = matrixSesquilinear Q y x := by
  rw [Matrix.mul_vecMulVec, Matrix.trace_vecMulVec, dotProduct_comm]
  rfl

/-- Algebraic square, without requiring positivity or Hermiticity. -/
theorem schurSquareTerm (Q : Matrix n n ℂ) (α δ : ℂ) (l r : n → ℂ) :
    ((Complex.normSq α : ℝ) : ℂ) * matrixSesquilinear Q r r +
      ((Complex.normSq δ : ℝ) : ℂ) * matrixSesquilinear Q l l -
      matrixSesquilinear Q (fun x => r x * star δ) (fun x => l x * star α) -
      matrixSesquilinear Q (fun x => l x * star α) (fun x => r x * star δ) =
    matrixSesquilinear Q (α • r - δ • l) (α • r - δ • l) := by
  have hα : ((Complex.normSq α : ℝ) : ℂ) = star α * α := by
    simpa [Complex.star_def, mul_comm] using (Complex.mul_conj α).symm
  have hδ : ((Complex.normSq δ : ℝ) : ℂ) = star δ * δ := by
    simpa [Complex.star_def, mul_comm] using (Complex.mul_conj δ).symm
  rw [hα, hδ]
  have hl : (fun x => l x * star α) = star α • l := by ext i; simp [smul_eq_mul, mul_comm]
  have hr : (fun x => r x * star δ) = star δ • r := by ext i; simp [smul_eq_mul, mul_comm]
  rw [hl, hr]
  simp [matrixSesquilinear, Matrix.mulVec_sub, Matrix.mulVec_smul, dotProduct_sub,
    sub_dotProduct, dotProduct_smul, smul_dotProduct, star_sub, star_smul, smul_eq_mul]
  ring

/-- Cq minus the J trace is the unnormalized covariance square. -/
theorem schurSquareIdentity (D : SchurOperators n Λ) (p : CoordinatePolynomial n)
    (B : Matrix n n ℂ) :
    coordinateEval B (D.C p) - Matrix.trace (matrixGradient B p * D.J) =
      ∑ i, (D.weight i : ℂ) * matrixSesquilinear (matrixGradient B p)
        (schurTestVector D i) (schurTestVector D i) := by
  let Q := matrixGradient B p
  have he (c : ℂ) : coordinateEval B (MvPolynomial.C c) = c := by simp [coordinateEval]
  have h1 : coordinateEval B (D.C p) =
      ∑ i, (D.weight i : ℂ) *
        (((Complex.normSq (D.alpha i) : ℝ) : ℂ) * matrixSesquilinear Q (D.right i) (D.right i) +
         ((Complex.normSq (D.delta i) : ℝ) : ℂ) * matrixSesquilinear Q (D.left i) (D.left i)) := by
    simp only [SchurOperators.C, map_sum, map_add, map_mul, he, Complex.ofReal_mul,
      directional_trace]
    apply Finset.sum_congr rfl
    intro i hi
    simp only [SchurOperators.leftRank, SchurOperators.rightRank, rankOneMatrix,
      schurTraceRank, Q]
    ring
  have h2 : Matrix.trace (Q * D.J) = ∑ i, (D.weight i : ℂ) *
      (matrixSesquilinear Q (D.k i) (D.h i) + matrixSesquilinear Q (D.h i) (D.k i)) := by
    simp only [SchurOperators.J, Matrix.mul_sum, Matrix.trace_sum, Matrix.mul_smul,
      Matrix.trace_smul, smul_eq_mul, Matrix.mul_add, Matrix.trace_add, schurTraceRank]
  change coordinateEval B (D.C p) - Matrix.trace (Q * D.J) = _
  rw [h1, h2, ← Finset.sum_sub_distrib]
  apply Finset.sum_congr rfl
  intro i hi
  have hs : ((Complex.normSq (D.alpha i) : ℝ) : ℂ) *
      matrixSesquilinear Q (D.right i) (D.right i) +
      ((Complex.normSq (D.delta i) : ℝ) : ℂ) *
      matrixSesquilinear Q (D.left i) (D.left i) -
      matrixSesquilinear Q (D.k i) (D.h i) -
      matrixSesquilinear Q (D.h i) (D.k i) =
      matrixSesquilinear Q (schurTestVector D i) (schurTestVector D i) :=
    schurSquareTerm Q (D.alpha i) (D.delta i) (D.left i) (D.right i)
  change _ = (D.weight i : ℂ) * matrixSesquilinear Q _ _
  rw [← hs]
  ring

section Split
variable {ι : Type*} [Fintype ι] [DecidableEq ι]
variable {u : EuclideanSpace ℂ ι} (S : UnitSplit u)
variable (l r : Λ → ι → ℂ) (w : Λ → ℝ)

theorem split_square_coordinates (i : Λ) :
    schurTestVector (schurOperators S l r w) i =
      fun j => S.coordinates (pairSquareVector (WithLp.ofLp u) (l i) (r i)) j.val := by
  funext j
  simp only [schurTestVector, schurOperators, UnitSplit.complementCoordinate,
    UnitSplit.scalarCoordinate_eq, pairSquareVector, UnitSplit.coordinates,
    Matrix.mulVec_sub, Matrix.mulVec_smul, Pi.sub_apply, Pi.smul_apply]

theorem split_square_first (i : Λ) :
    S.coordinates (pairSquareVector (WithLp.ofLp u) (l i) (r i)) S.first = 0 := by
  change S.scalarCoordinate (pairSquareVector (WithLp.ofLp u) (l i) (r i)) = 0
  rw [UnitSplit.scalarCoordinate_eq]
  simp only [pairSquareVector, dotProduct_sub, dotProduct_smul, smul_eq_mul]
  ring

theorem split_coordinates_norm (x : ι → ℂ) :
    star (S.coordinates x) ⬝ᵥ S.coordinates x = star x ⬝ᵥ x := by
  simp only [UnitSplit.coordinates, Matrix.star_mulVec, dotProduct_mulVec,
    Matrix.vecMul_vecMul, Matrix.conjTranspose_conjTranspose,
    S.changeOfBasis_unitary_right, Matrix.vecMul_one]

theorem split_square_norm (i : Λ) :
    matrixSesquilinear 1 (schurTestVector (schurOperators S l r w) i)
      (schurTestVector (schurOperators S l r w) i) =
    matrixSesquilinear 1 (pairSquareVector (WithLp.ofLp u) (l i) (r i))
      (pairSquareVector (WithLp.ofLp u) (l i) (r i)) := by
  rw [split_square_coordinates S l r w i]
  simp only [matrixSesquilinear, Matrix.one_mulVec]
  let v := S.coordinates (pairSquareVector (WithLp.ofLp u) (l i) (r i))
  have hsum : (∑ j : S.indices, star (v j) * v j) =
      ∑ j : Unit ⊕ S.Rest, star (v (S.splitIndex j)) * v (S.splitIndex j) := by
    exact (Fintype.sum_equiv S.splitIndex _ _ (fun _ => rfl)).symm
  rw [← split_coordinates_norm S (pairSquareVector (WithLp.ofLp u) (l i) (r i))]
  change (∑ j : S.Rest, star (v j.val) * v j.val) = ∑ j : S.indices, star (v j) * v j
  rw [hsum, Fintype.sum_sum_type]
  simp only [Fintype.sum_unique (ι := Unit)]
  change (∑ j : S.Rest, star (v j.val) * v j.val) =
    star (v S.first) * v S.first + ∑ j : S.Rest, star (v j.val) * v j.val
  have hz : v S.first = 0 := split_square_first S l r i
  simp [hz]

/-- Equation (5), with the true split, projected polynomial and gradient. -/
theorem schurSquare (q : ℝ) (hq : 0 < q) (hw : ∀ i, 0 ≤ w i)
    (B : Matrix S.Rest S.Rest ℂ)
    (hvalue : coordinateEval B (S.complementPolynomial l r w) = (q : ℂ))
    (hQ : (matrixGradient B (S.complementPolynomial l r w)).PosSemidef)
    (hbound : ((q : ℝ) • (1 : Matrix S.Rest S.Rest ℂ) -
      matrixGradient B (S.complementPolynomial l r w)).PosSemidef) :
    let D := schurOperators S l r w
    let p := S.complementPolynomial l r w
    let N := q⁻¹ • matrixGradient B p
    ((q : ℂ)⁻¹) * (coordinateEval B (D.C p) - Matrix.trace (matrixGradient B p * D.J)) =
      ∑ i, (w i : ℂ) * matrixSesquilinear N (schurTestVector D i) (schurTestVector D i) ∧
    ((q : ℂ)⁻¹) * (coordinateEval B (D.C p) - Matrix.trace (matrixGradient B p * D.J)) ≤
      matrixSesquilinear (pairCovariance l r w 1) (WithLp.ofLp u) (WithLp.ofLp u) := by
  dsimp only
  let D := schurOperators S l r w
  let p := S.complementPolynomial l r w
  let Q := matrixGradient B p
  let N : Matrix S.Rest S.Rest ℂ := q⁻¹ • Q
  have hN : N.PosSemidef := hQ.smul (inv_nonneg.mpr hq.le)
  have hNI : (1 - N).PosSemidef := by
    have h := hbound.smul (inv_nonneg.mpr hq.le)
    have he : q⁻¹ • (q • (1 : Matrix S.Rest S.Rest ℂ) - Q) = 1 - N := by
      simp [N, smul_sub, smul_smul, ne_of_gt hq]
    rw [he] at h
    exact h
  have hid : ((q : ℂ)⁻¹) *
      (coordinateEval B (D.C p) - Matrix.trace (Q * D.J)) =
      ∑ i, (w i : ℂ) * matrixSesquilinear N (schurTestVector D i) (schurTestVector D i) := by
    rw [schurSquareIdentity, Finset.mul_sum]
    apply Finset.sum_congr rfl
    intro i hi
    simp only [N, matrixSesquilinear, Matrix.smul_mulVec, dotProduct_smul,
      Complex.real_smul, Complex.ofReal_inv]
    change _ = (w i : ℂ) * ((q : ℂ)⁻¹ *
      (star (schurTestVector D i) ⬝ᵥ Q *ᵥ schurTestVector D i))
    change ((q : ℂ)⁻¹) * ((w i : ℂ) *
      (star (schurTestVector D i) ⬝ᵥ Q *ᵥ schurTestVector D i)) = _
    ring
  refine ⟨hid, ?_⟩
  rw [hid, covarianceSquare]
  apply Finset.sum_le_sum
  intro i hi
  apply mul_le_mul_of_nonneg_left _ (RCLike.nonneg_iff.mpr ⟨hw i, by simp⟩)
  rw [← split_square_norm S l r w i]
  have hh := hNI.dotProduct_mulVec_nonneg (schurTestVector D i)
  rw [Matrix.sub_mulVec, dotProduct_sub, sub_nonneg] at hh
  exact hh

/-- At Q = qI the covariance budget is attained exactly. -/
theorem schurSquare_equal (q : ℝ) (hq : 0 < q) (hw : ∀ i, 0 ≤ w i)
    (B : Matrix S.Rest S.Rest ℂ)
    (hvalue : coordinateEval B (S.complementPolynomial l r w) = (q : ℂ))
    (heq : matrixGradient B (S.complementPolynomial l r w) = q • 1) :
    let D := schurOperators S l r w
    let p := S.complementPolynomial l r w
    ((q : ℂ)⁻¹) * (coordinateEval B (D.C p) - Matrix.trace (matrixGradient B p * D.J)) =
      matrixSesquilinear (pairCovariance l r w 1) (WithLp.ofLp u) (WithLp.ofLp u) := by
  have hQ : (matrixGradient B (S.complementPolynomial l r w)).PosSemidef := by
    rw [heq]
    exact Matrix.PosSemidef.one.smul hq.le
  have hb : (q • (1 : Matrix S.Rest S.Rest ℂ) -
      matrixGradient B (S.complementPolynomial l r w)).PosSemidef := by
    rw [heq, sub_self]
    exact Matrix.PosSemidef.zero
  have h := (schurSquare S l r w q hq hw B hvalue hQ hb).1
  dsimp only at h ⊢
  have hN : q⁻¹ • matrixGradient B (S.complementPolynomial l r w) = 1 := by
    rw [heq, smul_smul]
    simp [ne_of_gt hq]
  rw [hN] at h
  rw [covarianceSquare]
  rw [h]
  apply Finset.sum_congr rfl
  intro i hi
  rw [split_square_norm S l r w i]

end Split

/-- A nonreal, overlapping pair attains the budget at Q = qI. -/
theorem schurComplexBudget :
    coordinateEval (1 : Matrix (Fin 1) (Fin 1) ℂ)
        (schurComplexWitness.C (MvPolynomial.X ((0 : Fin 1), (0 : Fin 1)))) -
      Matrix.trace (matrixGradient (1 : Matrix (Fin 1) (Fin 1) ℂ)
        (MvPolynomial.X ((0 : Fin 1), (0 : Fin 1))) * schurComplexWitness.J) = 5 := by
  rw [schurSquareIdentity]
  norm_num [schurComplexWitness, schurTestVector, matrixSesquilinear, matrixGradient,
    coordinateEval, MvPolynomial.pderiv_X, Pi.single_apply, Matrix.mulVec,
    dotProduct, Fin.sum_univ_one, Pi.star_apply, Complex.star_def, Complex.conj_I,
    Matrix.one_apply, Complex.I_mul_I]
  ring_nf
  rw [show Complex.I ^ 2 = -1 by simp [pow_two, Complex.I_mul_I]]
  ring

example : pairPolynomial schurComplexWitness.left schurComplexWitness.right
    schurComplexWitness.weight = MvPolynomial.X ((0 : Fin 1), (0 : Fin 1)) := by
  norm_num [pairPolynomial, pairPolynomialOn, pairStep, schurComplexWitness,
    coordinateDeterminant, Matrix.det_unique, rankOneMatrix, Matrix.vecMulVec_apply,
    directional, MvPolynomial.pderiv_X, Pi.single_apply, Complex.star_def, Complex.conj_I,
    Fin.sum_univ_one, Fintype.sum_prod_type]

example :
    let p : CoordinatePolynomial (Fin 1) := MvPolynomial.X (0,0)
    coordinateEval (1 : Matrix (Fin 1) (Fin 1) ℂ) p = 1 ∧
    matrixGradient (1 : Matrix (Fin 1) (Fin 1) ℂ) p = 1 ∧
    coordinateEval (1 : Matrix (Fin 1) (Fin 1) ℂ) (schurComplexWitness.C p) -
      Matrix.trace (matrixGradient (1 : Matrix (Fin 1) (Fin 1) ℂ) p * schurComplexWitness.J) = 5 := by
  dsimp only
  refine ⟨?_, ?_, schurComplexBudget⟩
  · simp [coordinateEval, Matrix.one_apply]
  · ext i j
    fin_cases i
    fin_cases j
    simp [matrixGradient, coordinateEval, MvPolynomial.pderiv_X, Matrix.one_apply]

end
end AnisotropicBarriers
