import MatrixDiscrepancySchurDerivativeOperatorInterface
import MatrixDiscrepancyCommonTruncatedSchurRowAndColumnTranslation

open Matrix
open scoped BigOperators
namespace AnisotropicBarriers
noncomputable section
local instance (α : Type*) : DecidableEq α := Classical.decEq α
variable {n Λ : Type*} [Fintype n] [DecidableEq n] [Fintype Λ]

theorem schurGradient_direction_add (B : Matrix n n ℂ) (q : CoordinatePolynomial n)
    (H K : Matrix n n ℂ) :
    matrixGradient B (directional (H + K) q) =
      matrixGradient B (directional H q) + matrixGradient B (directional K q) := by
  rw [directional_add_direction]
  apply Matrix.ext
  intro i j
  simp [matrixGradient]

theorem schurGradient_direction_smul (B : Matrix n n ℂ) (q : CoordinatePolynomial n)
    (c : ℂ) (H : Matrix n n ℂ) :
    matrixGradient B (directional (c • H) q) = c • matrixGradient B (directional H q) := by
  rw [directional_smul_direction]
  apply Matrix.ext
  intro i j
  simp [matrixGradient, MvPolynomial.pderiv_C_mul, coordinateEval, smul_eq_mul]

/-- The gradient of a complex directional derivative conjugates to the
gradient in the adjoint direction at Hermitian backgrounds. -/
theorem schurGradient_direction_adjoint (B : matrixModel n) (q : CoordinatePolynomial n)
    (hq : ∀ X : matrixModel n, star (coordinateEval X.val q) = coordinateEval X.val q)
    (H : Matrix n n ℂ) :
    (matrixGradient B.val (directional H q))ᴴ = matrixGradient B.val (directional Hᴴ q) := by
  let U : Matrix n n ℂ := (1 / 2 : ℂ) • (H + Hᴴ)
  let V : Matrix n n ℂ := (-Complex.I / 2 : ℂ) • (H - Hᴴ)
  have hU : U.IsHermitian := by
    change ((1 / 2 : ℂ) • (H + Hᴴ))ᴴ = (1 / 2 : ℂ) • (H + Hᴴ)
    simp [Matrix.conjTranspose_smul, Matrix.conjTranspose_add, add_comm]
  have hV : V.IsHermitian := by
    change ((-Complex.I / 2 : ℂ) • (H - Hᴴ))ᴴ = (-Complex.I / 2 : ℂ) • (H - Hᴴ)
    simp only [Matrix.conjTranspose_smul, Matrix.conjTranspose_sub,
      Matrix.conjTranspose_conjTranspose, Complex.star_def, map_div₀, map_neg,
      Complex.conj_I, Complex.conj_ofNat]
    ext i j
    simp only [Matrix.smul_apply, Matrix.sub_apply, smul_eq_mul]
    ring
  have hH : H = U + Complex.I • V := by
    ext i j
    simp only [U, V, Matrix.add_apply, Matrix.sub_apply, Matrix.smul_apply, smul_eq_mul]
    ring_nf
    rw [show Complex.I ^ 2 = -1 by simp [pow_two, Complex.I_mul_I]]
    ring
  have hHstar : Hᴴ = U - Complex.I • V := by
    calc
      Hᴴ = (U + Complex.I • V)ᴴ := congrArg Matrix.conjTranspose hH
      _ = U - Complex.I • V := by
        rw [Matrix.conjTranspose_add]
        change Uᴴ + (Complex.I • V)ᴴ = U - Complex.I • V
        rw [hU.eq, Matrix.conjTranspose_smul, hV.eq]
        simp [Complex.star_def, Complex.conj_I, sub_eq_add_neg]
  have hGU : (matrixGradient B.val (directional U q)).IsHermitian :=
    matrixGradient_isHermitian B _ (fun X => directional_real_of_hermitian X ⟨U, hU⟩ q hq)
  have hGV : (matrixGradient B.val (directional V q)).IsHermitian :=
    matrixGradient_isHermitian B _ (fun X => directional_real_of_hermitian X ⟨V, hV⟩ q hq)
  calc
    (matrixGradient B.val (directional H q))ᴴ =
        (matrixGradient B.val (directional (U + Complex.I • V) q))ᴴ :=
      congrArg (fun T => (matrixGradient B.val (directional T q))ᴴ) hH
    _ = matrixGradient B.val (directional (U - Complex.I • V) q) := by
      have h1 : matrixGradient B.val (directional (U + Complex.I • V) q) =
          matrixGradient B.val (directional U q) + Complex.I • matrixGradient B.val (directional V q) := by
        calc
          _ = matrixGradient B.val (directional U q) + matrixGradient B.val (directional (Complex.I • V) q) :=
            schurGradient_direction_add B.val q U (Complex.I • V)
          _ = _ := congrArg (fun X => matrixGradient B.val (directional U q) + X)
            (schurGradient_direction_smul B.val q Complex.I V)
      have h2 : matrixGradient B.val (directional (U - Complex.I • V) q) =
          matrixGradient B.val (directional U q) + (-Complex.I) • matrixGradient B.val (directional V q) := by
        calc
          _ = matrixGradient B.val (directional U q) + matrixGradient B.val (directional ((-Complex.I) • V) q) := by
            convert schurGradient_direction_add B.val q U ((-Complex.I) • V) using 1 <;> simp [sub_eq_add_neg]
          _ = _ := congrArg (fun X => matrixGradient B.val (directional U q) + X)
            (schurGradient_direction_smul B.val q (-Complex.I) V)
      rw [h1, h2, Matrix.conjTranspose_add]
      change (matrixGradient B.val (directional U q))ᴴ +
        (Complex.I • matrixGradient B.val (directional V q))ᴴ = _
      rw [hGU.eq, Matrix.conjTranspose_smul, hGV.eq]
      simp [Complex.star_def, Complex.conj_I]
    _ = matrixGradient B.val (directional Hᴴ q) :=
      congrArg (fun T => matrixGradient B.val (directional T q)) hHstar.symm

/-- The two independently generated linear terms become complex conjugates
when the upper row is z*. -/
theorem schurLinearTerms_conjugate (D : SchurOperators n Λ) (B : matrixModel n) (z : n → ℂ) :
    (∑ i, ∑ j, z j * coordinateEval B.val
      (directional ((D.M i)ᴴ) (MvPolynomial.pderiv (j,i) (schurPhysicalQ D)))) =
    star (star z ⬝ᵥ D.v (schurPhysicalQ D) B.val) := by
  let q := schurPhysicalQ D
  have hg (i j : n) :
      star (coordinateEval B.val (directional (D.M j) (MvPolynomial.pderiv (j,i) q))) =
      coordinateEval B.val (directional ((D.M j)ᴴ) (MvPolynomial.pderiv (i,j) q)) := by
    have h := congrFun (congrFun
      (schurGradient_direction_adjoint B q (pairPolynomial_real D.left D.right D.weight) (D.M j)) j) i
    simpa only [Matrix.conjTranspose_apply, matrixGradient, pderiv_directional_comm] using h
  simp only [SchurOperators.v, dotProduct, Finset.mul_sum, star_sum, star_mul, star_star,
    Pi.star_apply, hg]
  rw [Finset.sum_comm]
  apply Finset.sum_congr rfl
  intro i hi
  apply Finset.sum_congr rfl
  intro j hj
  change z i * coordinateEval B.val (directional ((D.M j)ᴴ)
    (MvPolynomial.pderiv (i,j) q)) = star (coordinateEval B.val
      (directional (D.M j) (MvPolynomial.pderiv (j,i) q))) * z i
  rw [hg i j]
  ring

/-- Specialization of the independent translation to the Hermitian row z*. -/
theorem schurTranslation_hermitian (D : SchurOperators n Λ) (a : ℂ)
    (z : n → ℂ) (B : matrixModel n) :
    schurIndependentTranslation D a (star z) z B.val =
      D.cofactorRHS (schurPhysicalQ D) a z B.val := by
  let q := schurPhysicalQ D
  let Q := matrixGradient B.val q
  let v := D.v q B.val
  let t := star z ⬝ᵥ v
  have h1 : (∑ i, ∑ j, star z i * coordinateEval B.val
      (directional (D.M j) (MvPolynomial.pderiv (j,i) q))) = t := by
    simp only [t, v, SchurOperators.v, dotProduct, Finset.mul_sum, Pi.star_apply]
  have h2 : (∑ i, ∑ j, z j * coordinateEval B.val
      (directional ((D.M i)ᴴ) (MvPolynomial.pderiv (j,i) q))) = star t :=
    schurLinearTerms_conjugate D B z
  have hq : (∑ i, ∑ j, star z i * Q i j * z j) = star z ⬝ᵥ (Q *ᵥ z) := by
    simp only [dotProduct, Matrix.mulVec, Finset.mul_sum]
    apply Finset.sum_congr rfl
    intro i hi
    apply Finset.sum_congr rfl
    intro j hj
    ring
  have ht : t + star t = ((2 * t.re : ℝ) : ℂ) := by
    apply Complex.ext <;> simp [Complex.star_def] <;> ring
  change a * coordinateEval B.val q - coordinateEval B.val (D.C q) + Matrix.trace (Q * D.J) -
      (∑ i, ∑ j, star z i * Q i j * z j) +
      (∑ i, ∑ j, star z i * coordinateEval B.val
        (directional (D.M j) (MvPolynomial.pderiv (j,i) q))) +
      (∑ i, ∑ j, z j * coordinateEval B.val
        (directional ((D.M i)ᴴ) (MvPolynomial.pderiv (j,i) q))) - D.S q B.val = _
  change _ = a * coordinateEval B.val q - coordinateEval B.val (D.C q) + Matrix.trace (Q * D.J) -
    (star z ⬝ᵥ (Q *ᵥ z)) + ((2 * t.re : ℝ) : ℂ) - D.S q B.val
  rw [hq, h1, h2, ← ht]
  ring

/-- The value line of (4), for arbitrary a, z, and Hermitian B. -/
theorem cofactorValue (D : SchurOperators n Λ) (a : ℂ) (z : n → ℂ)
    (B : matrixModel n) :
    coordinateEval (independentBlock a (star z) z B.val)
      (pairPolynomial D.fullLeft D.fullRight D.weight) =
      D.cofactorRHS (schurPhysicalQ D) a z B.val := by
  rw [truncatedSchurTranslation, schurTranslation_hermitian]

 
theorem cofactorValue_unitSplit {ι : Type*} [Fintype ι] [DecidableEq ι]
    {u : EuclideanSpace ℂ ι} (split : UnitSplit u)
    (l r : Λ → ι → ℂ) (w : Λ → ℝ) (a : ℂ) (z : split.Rest → ℂ)
    (B : matrixModel split.Rest) :
    let D := schurOperators split l r w
    coordinateEval (independentBlock a (star z) z B.val)
      (pairPolynomial D.fullLeft D.fullRight D.weight) =
      D.cofactorRHS (schurPhysicalQ D) a z B.val :=
  cofactorValue _ _ _ _

/-- Two distinct labels have the same physical left vector and different
right vectors; the mixed second derivative and J index are nontrivial. -/
private def cofactorWitness : SchurOperators (Fin 3) (Fin 2) where
  alpha i := if i = 0 then 1 else 1 - Complex.I
  delta i := if i = 0 then Complex.I else 0
  left _ j := if j = 0 then 1 else 0
  right i j := if i = 0 then (if j = 1 then 1 else 0) else (if j = 2 then 1 else 0)
  weight _ := 1

private theorem cofactorWitness_mixed :
    cofactorWitness.J 1 0 = -Complex.I ∧
    -directional (cofactorWitness.M 0)ᴴ
      (directional (cofactorWitness.M 0)
        (MvPolynomial.X (1,1) * MvPolynomial.X (2,2) -
         MvPolynomial.X (1,2) * MvPolynomial.X (2,1))) = -2 := by
  have done (H : Matrix (Fin 3) (Fin 3) ℂ) :
      directional H (1 : CoordinatePolynomial (Fin 3)) = 0 := by
    simpa using directional_C H (1 : ℂ)
  norm_num [done, cofactorWitness, SchurOperators.M, SchurOperators.J, SchurOperators.h,
    SchurOperators.k, SchurOperators.leftRank, SchurOperators.rightRank, rankOneMatrix,
    Matrix.vecMulVec_apply, Pi.star_apply, Matrix.add_apply, Matrix.smul_apply, Matrix.sum_apply,
    Matrix.conjTranspose_apply, Fin.sum_univ_two, directional_sub, directional_add,
    directional_mul, directional_X, directional_C, Complex.star_def, Complex.conj_I]
  ring

/-- The actual value identity applies to a singular nonreal Hermitian block,
while the ordered J entry and negative mixed term retain their signs. -/
example :
    ∃ B : matrixModel (Fin 3), B.val.det = 0 ∧
      cofactorWitness.J 1 0 = -Complex.I ∧
      -directional (cofactorWitness.M 0)ᴴ
        (directional (cofactorWitness.M 0)
          (MvPolynomial.X (1,1) * MvPolynomial.X (2,2) -
           MvPolynomial.X (1,2) * MvPolynomial.X (2,1))) = -2 ∧
      coordinateEval (independentBlock (2 : ℂ) (star (![1 + Complex.I, 2, Complex.I] : Fin 3 → ℂ))
        ![1 + Complex.I, 2, Complex.I] B.val)
        (pairPolynomial cofactorWitness.fullLeft cofactorWitness.fullRight cofactorWitness.weight) =
      cofactorWitness.cofactorRHS (schurPhysicalQ cofactorWitness) 2 ![1 + Complex.I, 2, Complex.I] B.val := by
  let B : Matrix (Fin 3) (Fin 3) ℂ := !![1, Complex.I, 0; -Complex.I, 1, 0; 0, 0, 3]
  have hB : B.IsHermitian := by
    change Bᴴ = B
    apply Matrix.ext
    intro i j
    fin_cases i <;> fin_cases j <;>
      norm_num [B, Matrix.conjTranspose_apply, Complex.star_def, Complex.conj_I]
  let G : matrixModel (Fin 3) := ⟨B, hB⟩
  refine ⟨G, ?_, cofactorWitness_mixed.1, cofactorWitness_mixed.2, cofactorValue _ _ _ G⟩
  norm_num [G, B, Matrix.det_fin_three, Complex.I_mul_I]

end
end AnisotropicBarriers
