import MatrixDiscrepancyAuxiliaryCoordinateDeterminantLift
import MatrixDiscrepancyExactPolynomialDirections
import MatrixDiscrepancyPositivePseudoinverseAndRange
import MatrixDiscrepancySchurDerivativeOperatorInterface

open Matrix
open scoped BigOperators ComplexOrder
namespace AnisotropicBarriers
noncomputable section
local instance (α : Type*) : DecidableEq α := Classical.decEq α
variable {ι Λ : Type*} [Fintype ι] [DecidableEq ι] [Fintype Λ] [DecidableEq Λ]

/-- Extend a physical direction by zero on all auxiliary rows and columns. -/
def physicalLift (H : Matrix ι ι ℂ) : Matrix (ι ⊕ Λ) (ι ⊕ Λ) ℂ :=
  Matrix.fromBlocks H 0 0 0

theorem physicalLift_single (i j : ι) :
    physicalLift (Λ := Λ) (Matrix.single i j 1) = Matrix.single (Sum.inl i) (Sum.inl j) 1 := by
  apply Matrix.ext
  intro a b
  cases a <;> cases b <;> simp [physicalLift, Matrix.single_apply]

theorem liftPoint_physical_line (A H : Matrix ι ι ℂ) (l r : Λ → ι → ℂ)
    (w : Λ → ℝ) (t : ℂ) :
    liftPoint (A + t • H) l r w = liftPoint A l r w + t • physicalLift H := by
  apply Matrix.ext
  intro a b
  cases a <;> cases b <;> simp [liftPoint, physicalLift, sub_eq_add_neg, add_comm, add_left_comm, add_assoc]

/-- Derivative of any two functions agreeing on the physical lift. -/
theorem lift_transfer_one (l r : Λ → ι → ℂ) (w : Λ → ℝ)
    (P : CoordinatePolynomial (ι ⊕ Λ)) (p : CoordinatePolynomial ι)
    (h : ∀ A, coordinateEval (liftPoint A l r w) P = coordinateEval A p)
    (A H : Matrix ι ι ℂ) :
    coordinateEval (liftPoint A l r w) (directional (physicalLift H) P) =
      coordinateEval A (directional H p) := by
  rw [← directional_coeff_one, ← directional_coeff_one]
  apply congrArg (fun f : Polynomial ℂ => f.coeff 1)
  apply Polynomial.funext
  intro t
  rw [coordinateLine_eval, coordinateLine_eval, ← liftPoint_physical_line]
  exact h _

/-- Arbitrary iterated complex physical variations transport exactly. -/
theorem liftDerivative_eval (l r : Λ → ι → ℂ) (w : Λ → ℝ) (hw : ∀ i, 0 ≤ w i)
    (A : Matrix ι ι ℂ) (K : List (Matrix ι ι ℂ)) :
    coordinateEval (liftPoint A l r w)
      (iteratedDirectional (K.map physicalLift) (liftPolynomial l r w)) =
    coordinateEval A (iteratedDirectional K (pairPolynomial l r w)) := by
  induction K generalizing A with
  | nil => exact (mixedLift l r w hw A).2
  | cons H K ih =>
    change coordinateEval (liftPoint A l r w)
      (directional (physicalLift H) (iteratedDirectional (K.map physicalLift) (liftPolynomial l r w))) =
      coordinateEval A (directional H (iteratedDirectional K (pairPolynomial l r w)))
    exact lift_transfer_one l r w _ _ ih A H

/-- Physical–physical gradient entries agree after every physical variation. -/
theorem liftPhysical_gradient (l r : Λ → ι → ℂ) (w : Λ → ℝ) (hw : ∀ i, 0 ≤ w i)
    (A : Matrix ι ι ℂ) (K : List (Matrix ι ι ℂ)) (i j : ι) :
    matrixGradient (liftPoint A l r w)
      (iteratedDirectional (K.map physicalLift) (liftPolynomial l r w)) (Sum.inl i) (Sum.inl j) =
    matrixGradient A (iteratedDirectional K (pairPolynomial l r w)) i j := by
  rw [← directional_entry, ← directional_entry, ← physicalLift_single]
  exact liftDerivative_eval l r w hw A (Matrix.single j i 1 :: K)

/-- A polynomial is insensitive to either off-diagonal block on triangular inputs. -/
def liftTriangularBlind (P : CoordinatePolynomial (ι ⊕ Λ)) : Prop :=
  (∀ (B : Matrix ι ι ℂ) (U : Matrix Λ Λ ℂ) (V : Matrix ι Λ ℂ),
    coordinateEval (Matrix.fromBlocks B V 0 U) P =
      coordinateEval (Matrix.fromBlocks B 0 0 U) P) ∧
  (∀ (B : Matrix ι ι ℂ) (U : Matrix Λ Λ ℂ) (V : Matrix Λ ι ℂ),
    coordinateEval (Matrix.fromBlocks B 0 V U) P =
      coordinateEval (Matrix.fromBlocks B 0 0 U) P)

theorem liftDet_triangularBlind :
    liftTriangularBlind (coordinateDeterminant : CoordinatePolynomial (ι ⊕ Λ)) := by
  constructor <;> intro B U V <;>
    simp only [coordinateDeterminant_eval, Matrix.det_fromBlocks_zero₂₁,
      Matrix.det_fromBlocks_zero₁₂]

/-- Differentiating along a block-diagonal direction preserves triangular
insensitivity, without any invertibility assumption. -/
theorem liftTriangularBlind_directional (P : CoordinatePolynomial (ι ⊕ Λ))
    (hp : liftTriangularBlind P) (H : Matrix ι ι ℂ) (K : Matrix Λ Λ ℂ) :
    liftTriangularBlind (directional (Matrix.fromBlocks H 0 0 K) P) := by
  constructor
  · intro B U V
    rw [← directional_coeff_one, ← directional_coeff_one]
    apply congrArg (fun p : Polynomial ℂ => p.coeff 1)
    apply Polynomial.funext
    intro t
    rw [coordinateLine_eval, coordinateLine_eval]
    have h1 : Matrix.fromBlocks B V 0 U + t • Matrix.fromBlocks H 0 0 K =
        Matrix.fromBlocks (B + t • H) V 0 (U + t • K) := by
      apply Matrix.ext; intro a b; cases a <;> cases b <;> simp
    have h2 : Matrix.fromBlocks B 0 0 U + t • Matrix.fromBlocks H 0 0 K =
        Matrix.fromBlocks (B + t • H) 0 0 (U + t • K) := by
      apply Matrix.ext; intro a b; cases a <;> cases b <;> simp
    rw [h1, h2]
    exact hp.1 _ _ _
  · intro B U V
    rw [← directional_coeff_one, ← directional_coeff_one]
    apply congrArg (fun p : Polynomial ℂ => p.coeff 1)
    apply Polynomial.funext
    intro t
    rw [coordinateLine_eval, coordinateLine_eval]
    have h1 : Matrix.fromBlocks B 0 V U + t • Matrix.fromBlocks H 0 0 K =
        Matrix.fromBlocks (B + t • H) 0 V (U + t • K) := by
      apply Matrix.ext; intro a b; cases a <;> cases b <;> simp
    have h2 : Matrix.fromBlocks B 0 0 U + t • Matrix.fromBlocks H 0 0 K =
        Matrix.fromBlocks (B + t • H) 0 0 (U + t • K) := by
      apply Matrix.ext; intro a b; cases a <;> cases b <;> simp
    rw [h1, h2]
    exact hp.2 _ _ _

/-- All derivatives used in the actual lift preserve the triangular property. -/
theorem liftPolynomial_triangularBlind (l r : Λ → ι → ℂ) (w : Λ → ℝ) :
    liftTriangularBlind (liftPolynomial l r w) := by
  unfold liftPolynomial
  generalize (Finset.univ : Finset Λ).toList = s
  induction s with
  | nil => exact liftDet_triangularBlind
  | cons i s ih =>
    change liftTriangularBlind (directional (liftDirection l r w i)
      (iteratedDirectional (s.map (liftDirection l r w)) coordinateDeterminant))
    rw [liftDirection_blocks]
    exact liftTriangularBlind_directional _ ih _ _

theorem liftPhysical_triangularBlind (l r : Λ → ι → ℂ) (w : Λ → ℝ)
    (K : List (Matrix ι ι ℂ)) :
    liftTriangularBlind (iteratedDirectional (K.map physicalLift) (liftPolynomial l r w)) := by
  induction K with
  | nil => exact liftPolynomial_triangularBlind l r w
  | cons H K ih =>
    change liftTriangularBlind (directional (physicalLift H)
      (iteratedDirectional (K.map physicalLift) (liftPolynomial l r w)))
    exact liftTriangularBlind_directional _ ih H 0

/-- Off-block directional derivatives vanish on block-diagonal inputs. -/
theorem liftTriangularBlind_upper_zero (P : CoordinatePolynomial (ι ⊕ Λ))
    (hp : liftTriangularBlind P) (B : Matrix ι ι ℂ) (U : Matrix Λ Λ ℂ)
    (V : Matrix ι Λ ℂ) :
    coordinateEval (Matrix.fromBlocks B 0 0 U) (directional (Matrix.fromBlocks 0 V 0 0) P) = 0 := by
  rw [← directional_coeff_one]
  have hline : coordinateLine (Matrix.fromBlocks B 0 0 U) (Matrix.fromBlocks 0 V 0 0) P =
      Polynomial.C (coordinateEval (Matrix.fromBlocks B 0 0 U) P) := by
    apply Polynomial.funext
    intro t
    rw [coordinateLine_eval, Polynomial.eval_C]
    have h : Matrix.fromBlocks B 0 0 U + t • Matrix.fromBlocks 0 V 0 0 =
        Matrix.fromBlocks B (t • V) 0 U := by
      apply Matrix.ext; intro a b; cases a <;> cases b <;> simp
    rw [h]
    exact hp.1 _ _ _
  rw [hline]
  simp

theorem liftTriangularBlind_lower_zero (P : CoordinatePolynomial (ι ⊕ Λ))
    (hp : liftTriangularBlind P) (B : Matrix ι ι ℂ) (U : Matrix Λ Λ ℂ)
    (V : Matrix Λ ι ℂ) :
    coordinateEval (Matrix.fromBlocks B 0 0 U) (directional (Matrix.fromBlocks 0 0 V 0) P) = 0 := by
  rw [← directional_coeff_one]
  have hline : coordinateLine (Matrix.fromBlocks B 0 0 U) (Matrix.fromBlocks 0 0 V 0) P =
      Polynomial.C (coordinateEval (Matrix.fromBlocks B 0 0 U) P) := by
    apply Polynomial.funext
    intro t
    rw [coordinateLine_eval, Polynomial.eval_C]
    have h : Matrix.fromBlocks B 0 0 U + t • Matrix.fromBlocks 0 0 V 0 =
        Matrix.fromBlocks B 0 (t • V) U := by
      apply Matrix.ext; intro a b; cases a <;> cases b <;> simp
    rw [h]
    exact hp.2 _ _ _
  rw [hline]
  simp

/-- The physical–auxiliary and auxiliary–physical gradient blocks vanish,
after every list of physical derivatives. -/
theorem liftOffBlock_gradient (l r : Λ → ι → ℂ) (w : Λ → ℝ)
    (A : Matrix ι ι ℂ) (K : List (Matrix ι ι ℂ)) (i : ι) (j : Λ) :
    matrixGradient (liftPoint A l r w)
      (iteratedDirectional (K.map physicalLift) (liftPolynomial l r w)) (Sum.inl i) (Sum.inr j) = 0 ∧
    matrixGradient (liftPoint A l r w)
      (iteratedDirectional (K.map physicalLift) (liftPolynomial l r w)) (Sum.inr j) (Sum.inl i) = 0 := by
  let P := iteratedDirectional (K.map physicalLift) (liftPolynomial l r w)
  have hp := liftPhysical_triangularBlind l r w K
  have upper : Matrix.single (Sum.inl i) (Sum.inr j) (1 : ℂ) =
      Matrix.fromBlocks (0 : Matrix ι ι ℂ) (Matrix.single i j 1) 0 (0 : Matrix Λ Λ ℂ) := by
    apply Matrix.ext; intro a b; cases a <;> cases b <;> simp [Matrix.single_apply]
  have lower : Matrix.single (Sum.inr j) (Sum.inl i) (1 : ℂ) =
      Matrix.fromBlocks (0 : Matrix ι ι ℂ) 0 (Matrix.single j i 1) (0 : Matrix Λ Λ ℂ) := by
    apply Matrix.ext; intro a b; cases a <;> cases b <;> simp [Matrix.single_apply]
  constructor
  · rw [← directional_entry, lower]
    exact liftTriangularBlind_lower_zero P hp _ _ _
  · rw [← directional_entry, upper]
    exact liftTriangularBlind_upper_zero P hp _ _ _

/-- Extend physical matrices by zero and use the zero direction for every
auxiliary index. -/
def liftDirectionFamily (M : ι → Matrix ι ι ℂ) :
    ι ⊕ Λ → Matrix (ι ⊕ Λ) (ι ⊕ Λ) ℂ :=
  Sum.elim (fun i => physicalLift (M i)) (fun _ => 0)

theorem physicalLift_adjoint (M : Matrix ι ι ℂ) :
    (physicalLift (Λ := Λ) M)ᴴ = physicalLift Mᴴ := by
  simp [physicalLift, Matrix.fromBlocks_conjTranspose]

/-- The full lifted v in §2, with physical and auxiliary indices explicit. -/
def liftContractionVector (l r : Λ → ι → ℂ) (w : Λ → ℝ)
    (A : Matrix ι ι ℂ) (M : ι → Matrix ι ι ℂ) : ι ⊕ Λ → ℂ :=
  fun a => ∑ b, matrixGradient (liftPoint A l r w)
    (directional (liftDirectionFamily M b) (liftPolynomial l r w)) a b

/-- The full lifted S in §2, including conjugate-transpose upper-row directions. -/
def liftContractionScalar (l r : Λ → ι → ℂ) (w : Λ → ℝ)
    (A : Matrix ι ι ℂ) (M : ι → Matrix ι ι ℂ) : ℂ :=
  ∑ a, ∑ b, matrixGradient (liftPoint A l r w)
    (directional ((liftDirectionFamily M a)ᴴ)
      (directional (liftDirectionFamily M b) (liftPolynomial l r w))) a b

theorem liftContractionVector_physical (l r : Λ → ι → ℂ) (w : Λ → ℝ)
    (hw : ∀ i, 0 ≤ w i) (A : Matrix ι ι ℂ) (M : ι → Matrix ι ι ℂ) (a : ι) :
    liftContractionVector l r w A M (Sum.inl a) =
      ∑ b, matrixGradient A (directional (M b) (pairPolynomial l r w)) a b := by
  simp only [liftContractionVector, Fintype.sum_sum_type]
  have hzero : (∑ b : Λ, matrixGradient (liftPoint A l r w)
      (directional (liftDirectionFamily M (Sum.inr b)) (liftPolynomial l r w)) (Sum.inl a) (Sum.inr b)) = 0 := by
    simp [liftDirectionFamily, directional_zero_matrix, matrixGradient]
  rw [hzero, add_zero]
  apply Finset.sum_congr rfl
  intro b hb
  simpa [liftDirectionFamily] using liftPhysical_gradient l r w hw A [M b] a b

theorem liftContractionVector_auxiliary (l r : Λ → ι → ℂ) (w : Λ → ℝ)
    (A : Matrix ι ι ℂ) (M : ι → Matrix ι ι ℂ) (a : Λ) :
    liftContractionVector l r w A M (Sum.inr a) = 0 := by
  simp only [liftContractionVector, Fintype.sum_sum_type]
  have hzero1 : (∑ b : ι, matrixGradient (liftPoint A l r w)
      (directional (liftDirectionFamily M (Sum.inl b)) (liftPolynomial l r w)) (Sum.inr a) (Sum.inl b)) = 0 := by
    apply Finset.sum_eq_zero
    intro b hb
    simpa [liftDirectionFamily] using (liftOffBlock_gradient l r w A [M b] b a).2
  have hzero2 : (∑ b : Λ, matrixGradient (liftPoint A l r w)
      (directional (liftDirectionFamily M (Sum.inr b)) (liftPolynomial l r w)) (Sum.inr a) (Sum.inr b)) = 0 := by
    simp [liftDirectionFamily, directional_zero_matrix, matrixGradient]
  rw [hzero1, hzero2, add_zero]

theorem liftContractionScalar_physical (l r : Λ → ι → ℂ) (w : Λ → ℝ)
    (hw : ∀ i, 0 ≤ w i) (A : Matrix ι ι ℂ) (M : ι → Matrix ι ι ℂ) :
    liftContractionScalar l r w A M =
      ∑ a, ∑ b, matrixGradient A
        (directional ((M a)ᴴ) (directional (M b) (pairPolynomial l r w))) a b := by
  simp only [liftContractionScalar, Fintype.sum_sum_type]
  simp only [liftDirectionFamily, Sum.elim_inl, Sum.elim_inr, Matrix.conjTranspose_zero,
    directional_zero_matrix, directional_zero_polynomial, matrixGradient, map_zero, Finset.sum_const_zero,
    add_zero]
  apply Finset.sum_congr rfl
  intro a ha
  apply Finset.sum_congr rfl
  intro b hb
  simpa [matrixGradient, physicalLift_adjoint] using
    liftPhysical_gradient l r w hw A [(M a)ᴴ, M b] a b

 
theorem liftSchurVector (l r : Λ → ι → ℂ) (w : Λ → ℝ)
    (hw : ∀ i, 0 ≤ w i) (A : Matrix ι ι ℂ) (D : SchurOperators ι Λ) (a : ι) :
    liftContractionVector l r w A D.M (Sum.inl a) =
      D.v (pairPolynomial l r w) A a := by
  rw [liftContractionVector_physical l r w hw, D.v_gradient]

 
theorem liftSchurScalar (l r : Λ → ι → ℂ) (w : Λ → ℝ)
    (hw : ∀ i, 0 ≤ w i) (A : Matrix ι ι ℂ) (D : SchurOperators ι Λ) :
    liftContractionScalar l r w A D.M = D.S (pairPolynomial l r w) A := by
  rw [liftContractionScalar_physical l r w hw, D.S_gradient]

/-- The full gradient after physical variations has the transported physical
block and zero mixed blocks; the auxiliary block remains unconstrained. -/
theorem liftGradient_blocks (l r : Λ → ι → ℂ) (w : Λ → ℝ) (hw : ∀ i, 0 ≤ w i)
    (A : Matrix ι ι ℂ) (K : List (Matrix ι ι ℂ)) :
    let H := matrixGradient (liftPoint A l r w)
      (iteratedDirectional (K.map physicalLift) (liftPolynomial l r w))
    H = Matrix.fromBlocks (matrixGradient A (iteratedDirectional K (pairPolynomial l r w)))
      0 0 H.toBlocks₂₂ := by
  dsimp only
  apply Matrix.ext
  intro a b
  cases a with
  | inl a =>
    cases b with
    | inl b => exact liftPhysical_gradient l r w hw A K a b
    | inr b => exact (liftOffBlock_gradient l r w A K a b).1
  | inr a =>
    cases b with
    | inl b => exact (liftOffBlock_gradient l r w A K b a).2
    | inr b => rfl



theorem liftPolynomial_real (l r : Λ → ι → ℂ) (w : Λ → ℝ)
    (X : matrixModel (ι ⊕ Λ)) :
    star (coordinateEval X.val (liftPolynomial l r w)) =
      coordinateEval X.val (liftPolynomial l r w) := by
  unfold liftPolynomial
  generalize (Finset.univ : Finset Λ).toList = s
  induction s generalizing X with
  | nil => exact coordinateDeterminant_real X
  | cons i s ih =>
    change star (coordinateEval X.val (directional (liftDirection l r w i)
      (iteratedDirectional (s.map (liftDirection l r w)) coordinateDeterminant))) = _
    exact directional_real_of_hermitian X
      ⟨liftDirection l r w i, (liftDirection_positive l r w i).isHermitian⟩ _ ih

theorem liftPoint_hermitian (A : matrixModel ι) (l r : Λ → ι → ℂ) (w : Λ → ℝ) :
    (liftPoint A.val l r w).IsHermitian := by
  have hs : (∑ i, Real.sqrt (w i) •
      (rankOneMatrix (l i) (l i) + rankOneMatrix (r i) (r i))).IsHermitian := by
    change (∑ i, Real.sqrt (w i) •
      (rankOneMatrix (l i) (l i) + rankOneMatrix (r i) (r i)))ᴴ = _
    simp only [Matrix.conjTranspose_sum, Matrix.conjTranspose_smul, star_trivial]
    apply Finset.sum_congr rfl
    intro i hi
    rw [((rankOneMatrix_isHermitian (l i)).add (rankOneMatrix_isHermitian (r i))).eq]
  exact Matrix.IsHermitian.fromBlocks (A.property.sub hs) (by simp) Matrix.isHermitian_one

/-- The genuine lifted gradient as a Hermitian matrix. -/
def liftGradientModel (A : matrixModel ι) (l r : Λ → ι → ℂ) (w : Λ → ℝ) :
    matrixModel (ι ⊕ Λ) :=
  ⟨matrixGradient (liftPoint A.val l r w) (liftPolynomial l r w),
    matrixGradient_isHermitian ⟨liftPoint A.val l r w, liftPoint_hermitian A l r w⟩
      (liftPolynomial l r w) (liftPolynomial_real l r w)⟩

/-- Exact pseudoinverse quadratic for the actual lifted gradient; the full
PSD and physical positive-definite hypotheses are stated separately. -/
theorem liftGradient_pseudoinverse (A : matrixModel ι)
    (l r : Λ → ι → ℂ) (w : Λ → ℝ) (hw : ∀ i, 0 ≤ w i)
    (hPSD : (liftGradientModel A l r w).val.PosSemidef)
    (hQ : (matrixGradient A.val (pairPolynomial l r w)).PosDef) (v : ι → ℂ) :
    matrixQuadratic (mpInverse (liftGradientModel A l r w))
        (WithLp.toLp 2 (Sum.elim v (0 : Λ → ℂ))) =
      matrixQuadratic (matrixGradient A.val (pairPolynomial l r w))⁻¹ (WithLp.toLp 2 v) := by
  let H := liftGradientModel A l r w
  let R := H.val.toBlocks₂₂
  have hb : H.val = Matrix.fromBlocks (matrixGradient A.val (pairPolynomial l r w)) 0 0 R := by
    simpa [H, R, liftGradientModel] using liftGradient_blocks l r w hw A.val []
  exact mpInverse_block_quadratic H _ R hb hQ v


/-- Lifted derivative transport, the full gradient block form, and the
pseudoinverse quadratic identity on physical directions. -/
theorem liftDerivative (l r : Λ → ι → ℂ) (w : Λ → ℝ) (hw : ∀ i, 0 ≤ w i) :
    (∀ (A : Matrix ι ι ℂ) (K : List (Matrix ι ι ℂ)),
      coordinateEval (liftPoint A l r w)
        (iteratedDirectional (K.map physicalLift) (liftPolynomial l r w)) =
      coordinateEval A (iteratedDirectional K (pairPolynomial l r w))) ∧
    (∀ (A : Matrix ι ι ℂ) (K : List (Matrix ι ι ℂ)),
      let H := matrixGradient (liftPoint A l r w)
        (iteratedDirectional (K.map physicalLift) (liftPolynomial l r w))
      H = Matrix.fromBlocks (matrixGradient A (iteratedDirectional K (pairPolynomial l r w)))
        0 0 H.toBlocks₂₂) ∧
    ∀ (A : matrixModel ι) (_ : (liftGradientModel A l r w).val.PosSemidef)
      (_ : (matrixGradient A.val (pairPolynomial l r w)).PosDef) (v : ι → ℂ),
      matrixQuadratic (mpInverse (liftGradientModel A l r w))
        (WithLp.toLp 2 (Sum.elim v (0 : Λ → ℂ))) =
      matrixQuadratic (matrixGradient A.val (pairPolynomial l r w))⁻¹ (WithLp.toLp 2 v) := by
  refine ⟨liftDerivative_eval l r w hw, liftGradient_blocks l r w hw, ?_⟩
  intro A hPSD hQ v
  exact liftGradient_pseudoinverse A l r w hw hPSD hQ v

/-- Pseudoinverse transport requires only the physical block to be invertible;
the auxiliary block may be singular. -/
theorem liftPseudoinverse (H : matrixModel (ι ⊕ Λ)) (Q : Matrix ι ι ℂ)
    (R : Matrix Λ Λ ℂ) (hblock : H.val = Matrix.fromBlocks Q 0 0 R)
    (hPSD : H.val.PosSemidef) (hQ : Q.PosDef) (v : ι → ℂ) :
    matrixQuadratic (mpInverse H) (WithLp.toLp 2 (Sum.elim v (0 : Λ → ℂ))) =
      matrixQuadratic Q⁻¹ (WithLp.toLp 2 v) :=
  mpInverse_block_quadratic H Q R hblock hQ v

/-- No label or invertibility assumption is needed for physical derivatives. -/
example (H : Matrix (Fin 1) (Fin 1) ℂ) :
    coordinateEval (liftPoint (0 : Matrix (Fin 1) (Fin 1) ℂ)
      (fun i : Fin 0 => Fin.elim0 i) (fun i : Fin 0 => Fin.elim0 i)
      (fun i : Fin 0 => Fin.elim0 i))
      (directional (physicalLift H)
        (liftPolynomial (fun i : Fin 0 => Fin.elim0 i) (fun i : Fin 0 => Fin.elim0 i)
          (fun i : Fin 0 => Fin.elim0 i))) =
    coordinateEval (0 : Matrix (Fin 1) (Fin 1) ℂ)
      (directional H (pairPolynomial (fun i : Fin 0 => Fin.elim0 i)
        (fun i : Fin 0 => Fin.elim0 i) (fun i : Fin 0 => Fin.elim0 i))) := by
  simpa using liftDerivative_eval (fun i : Fin 0 => Fin.elim0 i) (fun i : Fin 0 => Fin.elim0 i)
    (fun i : Fin 0 => Fin.elim0 i) (fun i => Fin.elim0 i)
    (0 : Matrix (Fin 1) (Fin 1) ℂ) [H]

/-- A singular auxiliary gradient block is allowed. -/
example (v : Fin 1 → ℂ) :
    ∃ H : matrixModel (Fin 1 ⊕ Fin 1), H.val.PosSemidef ∧
      H.val = Matrix.fromBlocks (1 : Matrix (Fin 1) (Fin 1) ℂ) 0 0 0 ∧
      matrixQuadratic (mpInverse H) (WithLp.toLp 2 (Sum.elim v (0 : Fin 1 → ℂ))) =
        matrixQuadratic (1 : Matrix (Fin 1) (Fin 1) ℂ)⁻¹ (WithLp.toLp 2 v) := by
  let A : Matrix (Fin 1 ⊕ Fin 1) (Fin 1 ⊕ Fin 1) ℂ :=
    Matrix.fromBlocks (1 : Matrix (Fin 1) (Fin 1) ℂ) 0 0 0
  have hp : A.PosSemidef := by
    have hd : (Matrix.diagonal (Sum.elim (fun _ : Fin 1 => (1 : ℂ))
        (fun _ : Fin 1 => (0 : ℂ)))).PosSemidef := by
      apply Matrix.PosSemidef.diagonal
      intro i
      cases i <;> simp
    simpa [A, ← Matrix.fromBlocks_diagonal] using hd
  let H : matrixModel (Fin 1 ⊕ Fin 1) := ⟨A, hp.isHermitian⟩
  exact ⟨H, hp, rfl, liftPseudoinverse H 1 0 rfl hp Matrix.PosDef.one v⟩

end
end AnisotropicBarriers
