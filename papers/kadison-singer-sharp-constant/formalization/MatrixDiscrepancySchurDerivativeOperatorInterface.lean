import MatrixDiscrepancyUnitLineSplitAndProjectedPairs
import MatrixDiscrepancyExactPolynomialDirections

open Matrix
open scoped BigOperators

namespace AnisotropicBarriers
noncomputable section
local instance (α : Type*) : DecidableEq α := Classical.decEq α

variable {n Λ : Type*} [Fintype n] [DecidableEq n] [Fintype Λ]

/-- The physical directions of the Schur derivative calculation. -/
structure SchurOperators (n : Type*) (Λ : Type*) where
  alpha : Λ → ℂ
  delta : Λ → ℂ
  left : Λ → n → ℂ
  right : Λ → n → ℂ
  weight : Λ → ℝ

def SchurOperators.h (D : SchurOperators n Λ) (i : Λ) : n → ℂ :=
  fun b => D.left i b * star (D.alpha i)

def SchurOperators.k (D : SchurOperators n Λ) (i : Λ) : n → ℂ :=
  fun b => D.right i b * star (D.delta i)

def SchurOperators.leftRank (D : SchurOperators n Λ) (i : Λ) : Matrix n n ℂ :=
  rankOneMatrix (D.left i) (D.left i)

def SchurOperators.rightRank (D : SchurOperators n Λ) (i : Λ) : Matrix n n ℂ :=
  rankOneMatrix (D.right i) (D.right i)

/-- C acts on the actual complement polynomial by directional differentiation. -/
def SchurOperators.C (D : SchurOperators n Λ) (p : CoordinatePolynomial n) :
    CoordinatePolynomial n :=
  ∑ i, (MvPolynomial.C ((D.weight i * Complex.normSq (D.alpha i) : ℝ) : ℂ) *
      directional (D.rightRank i) p +
    MvPolynomial.C ((D.weight i * Complex.normSq (D.delta i) : ℝ) : ℂ) *
      directional (D.leftRank i) p)

/-- These matrices act only on W′; their adjoints are used in the upper-row derivatives. -/
def SchurOperators.M (D : SchurOperators n Λ) (b : n) : Matrix n n ℂ :=
  ∑ i, (D.weight i : ℂ) •
    (D.h i b • D.rightRank i + D.k i b • D.leftRank i)

def SchurOperators.J (D : SchurOperators n Λ) : Matrix n n ℂ :=
  ∑ i, (D.weight i : ℂ) •
    (Matrix.vecMulVec (D.h i) (star (D.k i)) +
     Matrix.vecMulVec (D.k i) (star (D.h i)))

/-- Every entry is differentiated as a polynomial before evaluating at B. -/
def SchurOperators.v (D : SchurOperators n Λ) (q : CoordinatePolynomial n)
    (B : Matrix n n ℂ) : n → ℂ :=
  fun a => ∑ b, coordinateEval B
    (directional (D.M b) (MvPolynomial.pderiv (b,a) q))

def SchurOperators.S (D : SchurOperators n Λ) (q : CoordinatePolynomial n)
    (B : Matrix n n ℂ) : ℂ :=
  ∑ a, ∑ b, coordinateEval B
    (directional ((D.M a)ᴴ) (directional (D.M b) (MvPolynomial.pderiv (b,a) q)))

 
def schurOperators {ι : Type*} [Fintype ι] [DecidableEq ι]
    {u : EuclideanSpace ℂ ι} (split : UnitSplit u)
    (l r : Λ → ι → ℂ) (w : Λ → ℝ) : SchurOperators split.Rest Λ where
  alpha := fun i => split.scalarCoordinate (l i)
  delta := fun i => split.scalarCoordinate (r i)
  left := fun i => split.complementCoordinate (l i)
  right := fun i => split.complementCoordinate (r i)
  weight := w

/-- The exact right-hand side of (4), retaining independently supplied complex z. -/
def SchurOperators.cofactorRHS (D : SchurOperators n Λ) (q : CoordinatePolynomial n)
    (a : ℂ) (z : n → ℂ) (B : Matrix n n ℂ) : ℂ :=
  a * coordinateEval B q - coordinateEval B (D.C q) +
    Matrix.trace (matrixGradient B q * D.J) -
    star z ⬝ᵥ (matrixGradient B q *ᵥ z) +
    ((2 * (star z ⬝ᵥ D.v q B).re : ℝ) : ℂ) - D.S q B

/-- C is the sum of the two stated weighted directional operators. -/
theorem SchurOperators.C_apply (D : SchurOperators n Λ) (q : CoordinatePolynomial n) :
    D.C q = ∑ i, (MvPolynomial.C ((D.weight i * Complex.normSq (D.alpha i) : ℝ) : ℂ) *
      directional (D.rightRank i) q +
      MvPolynomial.C ((D.weight i * Complex.normSq (D.delta i) : ℝ) : ℂ) *
      directional (D.leftRank i) q) := rfl

/-- Differentiating Q before evaluation commutes with a physical direction. -/
theorem pderiv_directional_comm (H : Matrix n n ℂ) (p : CoordinatePolynomial n)
    (ij : n × n) :
    MvPolynomial.pderiv ij (directional H p) = directional H (MvPolynomial.pderiv ij p) := by
  simp only [directional, map_sum, MvPolynomial.pderiv_C_mul, MvPolynomial.pderiv_comm]

theorem SchurOperators.v_gradient (D : SchurOperators n Λ) (q : CoordinatePolynomial n)
    (B : Matrix n n ℂ) (a : n) :
    D.v q B a = ∑ b, matrixGradient B (directional (D.M b) q) a b := by
  simp only [v, matrixGradient, pderiv_directional_comm]

theorem SchurOperators.S_gradient (D : SchurOperators n Λ) (q : CoordinatePolynomial n)
    (B : Matrix n n ℂ) :
    D.S q B = ∑ a, ∑ b, matrixGradient B
      (directional ((D.M a)ᴴ) (directional (D.M b) q)) a b := by
  simp only [S, matrixGradient, pderiv_directional_comm]

/-- The reconstructed vector has the scalar component and the projected components. -/
def SchurOperators.fullLeft (D : SchurOperators n Λ) (i : Λ) : Unit ⊕ n → ℂ :=
  Sum.elim (fun _ => D.alpha i) (D.left i)

def SchurOperators.fullRight (D : SchurOperators n Λ) (i : Λ) : Unit ⊕ n → ℂ :=
  Sum.elim (fun _ => D.delta i) (D.right i)

/-- Full rank-one updates decompose into the stated scalar, cross and physical blocks. -/
theorem SchurOperators.left_blocks (D : SchurOperators n Λ) (i : Λ) :
    rankOneMatrix (D.fullLeft i) (D.fullLeft i) =
      Matrix.fromBlocks (fun _ _ : Unit => (Complex.normSq (D.alpha i) : ℂ))
        (fun _ b => star (D.h i b)) (fun a _ => D.h i a) (D.leftRank i) := by
  apply Matrix.ext
  intro a b
  cases a with
  | inl a =>
    cases b with
    | inl b =>
      change D.alpha i * star (D.alpha i) = (Complex.normSq (D.alpha i) : ℂ)
      exact Complex.mul_conj _
    | inr b =>
      change D.alpha i * star (D.left i b) = star (D.h i b)
      simp [h, mul_comm]
  | inr a =>
    cases b with
    | inl b => rfl
    | inr b => rfl

theorem SchurOperators.right_blocks (D : SchurOperators n Λ) (i : Λ) :
    rankOneMatrix (D.fullRight i) (D.fullRight i) =
      Matrix.fromBlocks (fun _ _ : Unit => (Complex.normSq (D.delta i) : ℂ))
        (fun _ b => star (D.k i b)) (fun a _ => D.k i a) (D.rightRank i) := by
  apply Matrix.ext
  intro a b
  cases a with
  | inl a =>
    cases b with
    | inl b =>
      change D.delta i * star (D.delta i) = (Complex.normSq (D.delta i) : ℂ)
      exact Complex.mul_conj _
    | inr b =>
      change D.delta i * star (D.right i b) = star (D.k i b)
      simp [k, mul_comm]
  | inr a =>
    cases b with
    | inl b => rfl
    | inr b => rfl

 
theorem schurOperators_fullLeft {ι : Type*} [Fintype ι] [DecidableEq ι]
    {u : EuclideanSpace ℂ ι} (split : UnitSplit u)
    (l r : Λ → ι → ℂ) (w : Λ → ℝ) (i : Λ) :
    (schurOperators split l r w).fullLeft i = split.coordinates (l i) ∘ split.splitIndex := by
  funext x
  cases x <;> rfl

theorem schurOperators_fullRight {ι : Type*} [Fintype ι] [DecidableEq ι]
    {u : EuclideanSpace ℂ ι} (split : UnitSplit u)
    (l r : Λ → ι → ℂ) (w : Λ → ℝ) (i : Λ) :
    (schurOperators split l r w).fullRight i = split.coordinates (r i) ∘ split.splitIndex := by
  funext x
  cases x <;> rfl

/-- Reindexing the complement keeps all scalar coefficients and transports every vector. -/
def SchurOperators.reindex {m : Type*} (D : SchurOperators n Λ) (e : n ≃ m) :
    SchurOperators m Λ where
  alpha := D.alpha
  delta := D.delta
  left := fun i => D.left i ∘ e.symm
  right := fun i => D.right i ∘ e.symm
  weight := D.weight

theorem SchurOperators.M_reindex {m : Type*} [Fintype m] [DecidableEq m]
    (D : SchurOperators n Λ) (e : n ≃ m) (b : n) :
    (D.reindex e).M (e b) = Matrix.reindex e e (D.M b) := by
  apply Matrix.ext
  intro x y
  simp [M, reindex, h, k, leftRank, rightRank, rankOneMatrix,
    Matrix.vecMulVec_apply, Matrix.reindex_apply, Matrix.submatrix_apply,
    Matrix.sum_apply, Matrix.smul_apply, Matrix.add_apply, Pi.star_apply, Function.comp_def]

theorem SchurOperators.J_reindex {m : Type*} [Fintype m] [DecidableEq m]
    (D : SchurOperators n Λ) (e : n ≃ m) :
    (D.reindex e).J = Matrix.reindex e e D.J := by
  apply Matrix.ext
  intro x y
  simp [J, reindex, h, k, Matrix.vecMulVec_apply, Matrix.reindex_apply,
    Matrix.submatrix_apply, Matrix.sum_apply, Matrix.smul_apply, Matrix.add_apply,
    Pi.star_apply, Function.comp_def]

theorem SchurOperators.C_reindex {m : Type*} [Fintype m] [DecidableEq m]
    (D : SchurOperators n Λ) (e : n ≃ m) (p : CoordinatePolynomial n) :
    (D.reindex e).C (MvPolynomial.rename (Equiv.prodCongr e e) p) =
      MvPolynomial.rename (Equiv.prodCongr e e) (D.C p) := by
  simp only [C, map_sum, map_add, map_mul, MvPolynomial.rename_C]
  apply Finset.sum_congr rfl
  intro i hi
  simp only [reindex, leftRank, rightRank]
  rw [← rankOneMatrix_reindex e (D.right i) (D.right i),
    ← rankOneMatrix_reindex e (D.left i) (D.left i), directional_reindex,
    directional_reindex]

theorem coordinateEval_reindex {m : Type*} [Fintype m] [DecidableEq m]
    (e : n ≃ m) (B : Matrix n n ℂ) (p : CoordinatePolynomial n) :
    coordinateEval (Matrix.reindex e e B) (MvPolynomial.rename (Equiv.prodCongr e e) p) =
      coordinateEval B p := by
  change MvPolynomial.eval _ (MvPolynomial.rename _ p) = MvPolynomial.eval _ p
  rw [MvPolynomial.eval_rename]
  have hf : ((fun ij : m × m => (Matrix.reindex e e B) ij.1 ij.2) ∘
      Equiv.prodCongr e e) = (fun ij : n × n => B ij.1 ij.2) := by
    funext ij
    simp [Matrix.reindex_apply, Function.comp_def]
  rw [hf]

theorem conjTranspose_reindex {m : Type*} (e : n ≃ m) (A : Matrix n n ℂ) :
    (Matrix.reindex e e A)ᴴ = Matrix.reindex e e Aᴴ := by
  apply Matrix.ext
  intro a b
  rfl

theorem SchurOperators.v_reindex {m : Type*} [Fintype m] [DecidableEq m]
    (D : SchurOperators n Λ) (e : n ≃ m) (p : CoordinatePolynomial n)
    (B : Matrix n n ℂ) (a : n) :
    (D.reindex e).v (MvPolynomial.rename (Equiv.prodCongr e e) p)
      (Matrix.reindex e e B) (e a) = D.v p B a := by
  unfold v
  refine Fintype.sum_equiv e.symm _ _ (fun b => ?_)
  have hp : MvPolynomial.pderiv (b, e a)
      (MvPolynomial.rename (Equiv.prodCongr e e) p) =
      MvPolynomial.rename (Equiv.prodCongr e e) (MvPolynomial.pderiv (e.symm b, a) p) := by
    simpa only [Equiv.prodCongr_apply, Prod.map_apply, Equiv.apply_symm_apply] using
      MvPolynomial.pderiv_rename (Equiv.prodCongr e e).injective (e.symm b, a) p
  have hm : (D.reindex e).M b = Matrix.reindex e e (D.M (e.symm b)) := by
    simpa using D.M_reindex e (e.symm b)
  rw [hp, hm]
  rw [directional_reindex, coordinateEval_reindex]

theorem SchurOperators.S_reindex {m : Type*} [Fintype m] [DecidableEq m]
    (D : SchurOperators n Λ) (e : n ≃ m) (p : CoordinatePolynomial n)
    (B : Matrix n n ℂ) :
    (D.reindex e).S (MvPolynomial.rename (Equiv.prodCongr e e) p)
      (Matrix.reindex e e B) = D.S p B := by
  unfold S
  refine Fintype.sum_equiv e.symm _ _ (fun a => ?_)
  refine Fintype.sum_equiv e.symm _ _ (fun b => ?_)
  have hp : MvPolynomial.pderiv (b,a)
      (MvPolynomial.rename (Equiv.prodCongr e e) p) =
      MvPolynomial.rename (Equiv.prodCongr e e) (MvPolynomial.pderiv (e.symm b,e.symm a) p) := by
    simpa only [Equiv.prodCongr_apply, Prod.map_apply, Equiv.apply_symm_apply] using
      MvPolynomial.pderiv_rename (Equiv.prodCongr e e).injective (e.symm b, e.symm a) p
  have hm (i : m) : (D.reindex e).M i = Matrix.reindex e e (D.M (e.symm i)) := by
    simpa using D.M_reindex e (e.symm i)
  rw [hp, hm b, hm a]
  rw [conjTranspose_reindex, directional_reindex, directional_reindex,
    coordinateEval_reindex]

/-- A concrete system with nonreal alpha and delta and nonzero physical coupling. -/
def schurComplexWitness : SchurOperators (Fin 1) Unit where
  alpha := fun _ => Complex.I
  delta := fun _ => 1 + Complex.I
  left := fun _ _ => 1
  right := fun _ _ => Complex.I
  weight := fun _ => 1

example : schurComplexWitness.h () 0 = -Complex.I ∧
    schurComplexWitness.k () 0 = 1 + Complex.I ∧
    schurComplexWitness.M 0 0 0 = 1 ∧ schurComplexWitness.J 0 0 = -2 := by
  norm_num [schurComplexWitness, SchurOperators.h, SchurOperators.k, SchurOperators.M,
    SchurOperators.J, SchurOperators.leftRank, SchurOperators.rightRank, rankOneMatrix,
    Matrix.vecMulVec_apply, Pi.star_apply, Complex.star_def, Complex.conj_I,
    Complex.I_mul_I]
  repeat' constructor
  all_goals
    ring_nf
    rw [show Complex.I ^ 2 = -1 by simp [pow_two, Complex.I_mul_I]]
    ring

/-- The lower-column input remains an independent complex vector. -/
example : schurComplexWitness.cofactorRHS
    (MvPolynomial.X ((0 : Fin 1), (0 : Fin 1))) 0 (fun _ => Complex.I) 0 = -6 := by
  norm_num [SchurOperators.cofactorRHS, schurComplexWitness, SchurOperators.C,
    SchurOperators.v, SchurOperators.S, SchurOperators.M, SchurOperators.J,
    SchurOperators.h, SchurOperators.k, SchurOperators.leftRank, SchurOperators.rightRank,
    rankOneMatrix, Matrix.vecMulVec_apply, Matrix.mul_apply, Matrix.mulVec, Matrix.trace,
    dotProduct, matrixGradient, directional_X, directional_C, coordinateEval,
    MvPolynomial.pderiv_X, Pi.single_apply, Matrix.conjTranspose_apply,
    Pi.star_apply, Complex.star_def, Complex.conj_I, Complex.normSq_apply,
    Complex.I_mul_I, Fin.sum_univ_one, directional]
  ring_nf
  rw [show Complex.I ^ 2 = -1 by simp [pow_two, Complex.I_mul_I]]
  ring

/-- In dimension one the W′ index and all of its indexed arrays are empty. -/
theorem SchurOperators.empty_M [IsEmpty n] (D : SchurOperators n Λ) : D.M = 0 :=
  Subsingleton.elim _ _

theorem SchurOperators.empty_h [IsEmpty n] (D : SchurOperators n Λ) (i : Λ) : D.h i = 0 :=
  Subsingleton.elim _ _

theorem SchurOperators.empty_k [IsEmpty n] (D : SchurOperators n Λ) (i : Λ) : D.k i = 0 :=
  Subsingleton.elim _ _

theorem SchurOperators.empty_v [IsEmpty n] (D : SchurOperators n Λ)
    (q : CoordinatePolynomial n) (B : Matrix n n ℂ) : D.v q B = 0 :=
  Subsingleton.elim _ _

theorem SchurOperators.empty_J [IsEmpty n] (D : SchurOperators n Λ) : D.J = 0 :=
  Subsingleton.elim _ _

theorem SchurOperators.empty_S [IsEmpty n] (D : SchurOperators n Λ)
    (q : CoordinatePolynomial n) (B : Matrix n n ℂ) : D.S q B = 0 := by
  simp [S]

theorem SchurOperators.empty_C [IsEmpty n] (D : SchurOperators n Λ)
    (q : CoordinatePolynomial n) : D.C q = 0 := by
  simp [C, directional]

end
end AnisotropicBarriers
