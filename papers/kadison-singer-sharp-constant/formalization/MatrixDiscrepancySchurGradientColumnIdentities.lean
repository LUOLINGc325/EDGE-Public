import MatrixDiscrepancyUnitLineSplitAndProjectedPairs
import MatrixDiscrepancySchurDerivativeOperatorInterface
import MatrixDiscrepancyCommonTruncatedSchurRowAndColumnTranslation

open Matrix
open scoped BigOperators
namespace AnisotropicBarriers
noncomputable section
local instance (α : Type*) : DecidableEq α := Classical.decEq α
variable {n Λ : Type*} [Fintype n] [DecidableEq n] [Fintype Λ]

/-- Vary the distinguished diagonal coordinate while fixing all other blocks. -/
theorem schurDiagonal_line (a t : ℂ) (y z : n → ℂ) (B : Matrix n n ℂ) :
    independentBlock (a+t) y z B = independentBlock a y z B +
      t • Matrix.single (Sum.inl ()) (Sum.inl ()) 1 := by
  apply Matrix.ext
  intro i j
  cases i <;> cases j <;> simp [independentBlock, Matrix.fromBlocks, Matrix.single_apply]

/-- Vary one upper-row coordinate independently of the lower column. -/
theorem schurUpper_line (a t : ℂ) (y z : n → ℂ) (B : Matrix n n ℂ) (i : n) :
    independentBlock a (y + t • Pi.single i 1) z B = independentBlock a y z B +
      t • Matrix.single (Sum.inl ()) (Sum.inr i) 1 := by
  apply Matrix.ext
  intro x v
  cases x <;> cases v <;>
    simp [independentBlock, Matrix.fromBlocks, Matrix.single_apply, Matrix.replicateRow, Pi.single_apply,
      eq_comm]

/-- The independent-row expression is affine in its diagonal scalar. -/
theorem schurTranslation_diagonal (D : SchurOperators n Λ) (a t : ℂ)
    (y z : n → ℂ) (B : Matrix n n ℂ) :
    schurIndependentTranslation D (a+t) y z B =
      schurIndependentTranslation D a y z B + t * coordinateEval B (schurPhysicalQ D) := by
  simp only [schurIndependentTranslation]
  ring

/-- The upper-row coefficient is the physical gradient column v − Qz. -/
theorem schurTranslation_upper (D : SchurOperators n Λ) (a t : ℂ)
    (y z : n → ℂ) (B : Matrix n n ℂ) (i : n) :
    schurIndependentTranslation D a (y + t • Pi.single i 1) z B =
      schurIndependentTranslation D a y z B + t *
        (D.v (schurPhysicalQ D) B i - (matrixGradient B (schurPhysicalQ D) *ᵥ z) i) := by
  simp only [schurIndependentTranslation, SchurOperators.v, Matrix.mulVec, dotProduct,
    Pi.add_apply, Pi.smul_apply, Pi.single_apply, smul_eq_mul]
  simp only [mul_add, add_mul, Finset.sum_add_distrib]
  have h1 : (∑ x, ∑ j, (t * (if x = i then 1 else 0)) *
      matrixGradient B (schurPhysicalQ D) x j * z j) =
      t * ∑ j, matrixGradient B (schurPhysicalQ D) i j * z j := by
    simp [Finset.mul_sum, Finset.sum_ite_eq', mul_assoc]
  have h2 : (∑ x, ∑ j, (t * (if x = i then 1 else 0)) * coordinateEval B
      (directional (D.M j) (MvPolynomial.pderiv (j,x) (schurPhysicalQ D)))) =
      t * ∑ j, coordinateEval B
        (directional (D.M j) (MvPolynomial.pderiv (j,i) (schurPhysicalQ D))) := by
    simp [Finset.mul_sum, Finset.sum_ite_eq']
  rw [h1, h2]
  ring

/-- The distinguished diagonal gradient entry is q, at every independent
row, column, and physical block, even for singular B. -/
theorem schurGradient_diagonal (D : SchurOperators n Λ) (a : ℂ)
    (y z : n → ℂ) (B : Matrix n n ℂ) :
    matrixGradient (independentBlock a y z B)
      (pairPolynomial D.fullLeft D.fullRight D.weight) (Sum.inl ()) (Sum.inl ()) =
    coordinateEval B (schurPhysicalQ D) := by
  rw [← directional_entry, ← directional_coeff_one]
  have hline : coordinateLine (independentBlock a y z B)
      (Matrix.single (Sum.inl ()) (Sum.inl ()) 1)
      (pairPolynomial D.fullLeft D.fullRight D.weight) =
      Polynomial.C (schurIndependentTranslation D a y z B) +
        Polynomial.C (coordinateEval B (schurPhysicalQ D)) * Polynomial.X := by
    apply Polynomial.funext
    intro t
    rw [Polynomial.eval_add, Polynomial.eval_mul, Polynomial.eval_C, Polynomial.eval_C,
      Polynomial.eval_X, coordinateLine_eval, ← schurDiagonal_line, truncatedSchurTranslation,
      schurTranslation_diagonal]
    ring
  rw [hline]
  simp

/-- Differentiating the independent upper row gives the lower gradient column. -/
theorem schurGradient_lower (D : SchurOperators n Λ) (a : ℂ)
    (y z : n → ℂ) (B : Matrix n n ℂ) (i : n) :
    matrixGradient (independentBlock a y z B)
      (pairPolynomial D.fullLeft D.fullRight D.weight) (Sum.inr i) (Sum.inl ()) =
    D.v (schurPhysicalQ D) B i - (matrixGradient B (schurPhysicalQ D) *ᵥ z) i := by
  rw [← directional_entry, ← directional_coeff_one]
  have hline : coordinateLine (independentBlock a y z B)
      (Matrix.single (Sum.inl ()) (Sum.inr i) 1)
      (pairPolynomial D.fullLeft D.fullRight D.weight) =
      Polynomial.C (schurIndependentTranslation D a y z B) +
        Polynomial.C (D.v (schurPhysicalQ D) B i -
          (matrixGradient B (schurPhysicalQ D) *ᵥ z) i) * Polynomial.X := by
    apply Polynomial.funext
    intro t
    rw [Polynomial.eval_add, Polynomial.eval_mul, Polynomial.eval_C, Polynomial.eval_C,
      Polynomial.eval_X, coordinateLine_eval, ← schurUpper_line, truncatedSchurTranslation,
      schurTranslation_upper]
    ring
  rw [hline]
  simp

/-- Both identities of (4), with independent upper and lower blocks. -/
theorem cofactorColumns (D : SchurOperators n Λ) (a : ℂ)
    (y z : n → ℂ) (B : Matrix n n ℂ) :
    matrixGradient (independentBlock a y z B)
      (pairPolynomial D.fullLeft D.fullRight D.weight) (Sum.inl ()) (Sum.inl ()) =
        coordinateEval B (schurPhysicalQ D) ∧
    (∀ i, matrixGradient (independentBlock a y z B)
      (pairPolynomial D.fullLeft D.fullRight D.weight) (Sum.inr i) (Sum.inl ()) =
        D.v (schurPhysicalQ D) B i - (matrixGradient B (schurPhysicalQ D) *ᵥ z) i) :=
  ⟨schurGradient_diagonal D a y z B, schurGradient_lower D a y z B⟩

 
theorem cofactorColumns_unitSplit {ι : Type*} [Fintype ι] [DecidableEq ι]
    {u : EuclideanSpace ℂ ι} (split : UnitSplit u)
    (l r : Λ → ι → ℂ) (w : Λ → ℝ) (a : ℂ) (y z : split.Rest → ℂ)
    (B : Matrix split.Rest split.Rest ℂ) :
    let D := schurOperators split l r w
    matrixGradient (independentBlock a y z B)
      (pairPolynomial D.fullLeft D.fullRight D.weight) (Sum.inl ()) (Sum.inl ()) =
        coordinateEval B (schurPhysicalQ D) ∧
    (∀ i, matrixGradient (independentBlock a y z B)
      (pairPolynomial D.fullLeft D.fullRight D.weight) (Sum.inr i) (Sum.inl ()) =
        D.v (schurPhysicalQ D) B i - (matrixGradient B (schurPhysicalQ D) *ᵥ z) i) :=
  cofactorColumns _ _ _ _ _

/-- For a Hermitian full block matrix the companion upper row is the adjoint
of the lower column, with no extra real-scalar assumption on the pairs. -/
theorem schurGradient_upper_hermitian (D : SchurOperators n Λ) (a : ℂ)
    (y z : n → ℂ) (B : Matrix n n ℂ) (hA : (independentBlock a y z B).IsHermitian) (i : n) :
    matrixGradient (independentBlock a y z B)
      (pairPolynomial D.fullLeft D.fullRight D.weight) (Sum.inl ()) (Sum.inr i) =
    star (D.v (schurPhysicalQ D) B i - (matrixGradient B (schurPhysicalQ D) *ᵥ z) i) := by
  have hG := matrixGradient_isHermitian ⟨independentBlock a y z B, hA⟩
    (pairPolynomial D.fullLeft D.fullRight D.weight)
      (pairPolynomial_real D.fullLeft D.fullRight D.weight)
  rw [← hG.apply (Sum.inl ()) (Sum.inr i), schurGradient_lower]

/-- Vanishing of the lower column is exactly the substitution Qz = v. -/
theorem schurColumn_eq_zero_iff (D : SchurOperators n Λ) (a : ℂ)
    (y z : n → ℂ) (B : Matrix n n ℂ) :
    (∀ i, matrixGradient (independentBlock a y z B)
      (pairPolynomial D.fullLeft D.fullRight D.weight) (Sum.inr i) (Sum.inl ()) = 0) ↔
    matrixGradient B (schurPhysicalQ D) *ᵥ z = D.v (schurPhysicalQ D) B := by
  simp_rw [schurGradient_lower, sub_eq_zero]
  exact ⟨fun h => funext fun i => (h i).symm, fun h i => (congrFun h i).symm⟩

/-- Two overlapping nonreal pairs give the genuine one-dimensional q = B. -/
private def schurColumnWitness : SchurOperators (Fin 1) (Fin 2) where
  alpha := fun _ => Complex.I
  delta := fun _ => 1 + Complex.I
  left := fun _ _ => 1
  right := fun _ _ => Complex.I
  weight := fun _ => 1

private theorem schurColumnWitness_q :
    schurPhysicalQ schurColumnWitness = MvPolynomial.X ((0 : Fin 1), (0 : Fin 1)) := by
  norm_num [schurPhysicalQ, pairPolynomial, pairPolynomialOn, pairStep, schurColumnWitness,
    coordinateDeterminant, Matrix.det_unique, rankOneMatrix, Matrix.vecMulVec_apply,
    directional, MvPolynomial.pderiv_X, Pi.single_apply, Complex.star_def, Complex.conj_I,
    Fin.sum_univ_one, Fintype.sum_prod_type]
  have hs : pairStep (fun _ : Fin 1 => (1 : ℂ)) (fun _ => Complex.I) 1
      (MvPolynomial.X ((0 : Fin 1), (0 : Fin 1))) = MvPolynomial.X (0,0) := by
    simp [pairStep, directional_X, directional_C]
  generalize (Finset.univ : Finset (Fin 2)).toList = s
  induction s with
  | nil => rfl
  | cons i s ih => simpa only [List.foldr_cons, ih] using hs

/-- The actual full gradient has a nonzero imaginary column at singular B,
with two overlapping pairs and an independent nonreal upper row. -/
example :
    matrixGradient (independentBlock (2 + Complex.I) (fun _ : Fin 1 => 1 + Complex.I)
      (fun _ : Fin 1 => Complex.I) (0 : Matrix (Fin 1) (Fin 1) ℂ))
      (pairPolynomial schurColumnWitness.fullLeft schurColumnWitness.fullRight schurColumnWitness.weight)
      (Sum.inr 0) (Sum.inl ()) = -Complex.I := by
  rw [schurGradient_lower, schurColumnWitness_q]
  norm_num [SchurOperators.v, schurColumnWitness, matrixGradient, coordinateEval,
    MvPolynomial.pderiv_X, Pi.single_apply, directional, Matrix.mulVec, dotProduct,
    Fin.sum_univ_one, Fintype.sum_prod_type]

/-- The same nonzero complex column occurs for an actual Hermitian full block. -/
example :
    let A := independentBlock (2 : ℂ) (fun _ : Fin 1 => -Complex.I)
      (fun _ : Fin 1 => Complex.I) (0 : Matrix (Fin 1) (Fin 1) ℂ)
    A.IsHermitian ∧
    matrixGradient A
      (pairPolynomial schurColumnWitness.fullLeft schurColumnWitness.fullRight schurColumnWitness.weight)
      (Sum.inr 0) (Sum.inl ()) = -Complex.I := by
  dsimp only
  constructor
  · change (independentBlock (2 : ℂ) (fun _ : Fin 1 => -Complex.I)
      (fun _ : Fin 1 => Complex.I) (0 : Matrix (Fin 1) (Fin 1) ℂ))ᴴ = _
    apply Matrix.ext
    intro i j
    cases i with
    | inl i => cases i; cases j with
      | inl j => cases j; norm_num [independentBlock, Matrix.fromBlocks, Matrix.conjTranspose_apply]
      | inr j => fin_cases j; norm_num [independentBlock, Matrix.fromBlocks, Matrix.conjTranspose_apply,
          Matrix.replicateRow, Matrix.replicateCol, Complex.star_def, Complex.conj_I]
    | inr i => fin_cases i; cases j with
      | inl j => cases j; norm_num [independentBlock, Matrix.fromBlocks, Matrix.conjTranspose_apply,
          Matrix.replicateRow, Matrix.replicateCol, Complex.star_def, Complex.conj_I]
      | inr j => fin_cases j; simp [independentBlock, Matrix.fromBlocks, Matrix.conjTranspose_apply]
  · rw [schurGradient_lower, schurColumnWitness_q]
    norm_num [SchurOperators.v, schurColumnWitness, matrixGradient, coordinateEval,
      MvPolynomial.pderiv_X, Pi.single_apply, directional, Matrix.mulVec, dotProduct,
      Fin.sum_univ_one, Fintype.sum_prod_type]

/-- Canonical unit-vector split applied to the original Hermitian matrix. -/
theorem cofactorColumns_canonical {ι : Type*} [Fintype ι] [DecidableEq ι]
    (u : EuclideanSpace ℂ ι) (hu : ‖u‖ = 1) (A : matrixModel ι)
    (l r : Λ → ι → ℂ) (w : Λ → ℝ) :
    let S := unitSplit u hu
    let D := schurOperators S l r w
    let B := S.complementBlock A.val
    let z := S.lowerBlock A.val
    let G := matrixGradient ((S.adapted A.val).submatrix S.splitIndex S.splitIndex)
      (pairPolynomial D.fullLeft D.fullRight D.weight)
    let q := S.complementPolynomial l r w
    G (Sum.inl ()) (Sum.inl ()) = coordinateEval B q ∧
      (∀ i, G (Sum.inr i) (Sum.inl ()) = D.v q B i - (matrixGradient B q *ᵥ z) i) := by
  dsimp only
  let S := unitSplit u hu
  change matrixGradient ((S.adapted A.val).submatrix S.splitIndex S.splitIndex) _ _ _ = _ ∧ _
  rw [S.adapted_blocks A]
  exact cofactorColumns_unitSplit S l r w (S.scalarBlock A.val) (star (S.lowerBlock A.val))
    (S.lowerBlock A.val) (S.complementBlock A.val)

theorem schurGradient_upper_canonical {ι : Type*} [Fintype ι] [DecidableEq ι]
    (u : EuclideanSpace ℂ ι) (hu : ‖u‖=1) (A : matrixModel ι)
    (l r : Λ → ι → ℂ) (w : Λ → ℝ) :
    let S := unitSplit u hu
    let D := schurOperators S l r w
    let B := S.complementBlock A.val
    let z := S.lowerBlock A.val
    let G := matrixGradient ((S.adapted A.val).submatrix S.splitIndex S.splitIndex)
      (pairPolynomial D.fullLeft D.fullRight D.weight)
    ∀ i, G (Sum.inl ()) (Sum.inr i) =
      star (D.v (schurPhysicalQ D) B i - (matrixGradient B (schurPhysicalQ D) *ᵥ z) i) := by
  dsimp only
  let S := unitSplit u hu
  intro i
  change matrixGradient ((S.adapted A.val).submatrix S.splitIndex S.splitIndex) _ _ _ = _
  have hherm := (S.adapted_hermitian A).submatrix S.splitIndex
  rw [S.adapted_blocks A] at hherm ⊢
  exact schurGradient_upper_hermitian (schurOperators S l r w) (S.scalarBlock A.val)
    (star (S.lowerBlock A.val)) (S.lowerBlock A.val) (S.complementBlock A.val) hherm i


end
end AnisotropicBarriers
