import MatrixDiscrepancyHermitianSpacesAndLoewnerOrder
import MatrixDiscrepancyExactPolynomialDirections
import Mathlib.Algebra.MvPolynomial.CommRing
import Mathlib.Algebra.MvPolynomial.Degrees
import Mathlib.LinearAlgebra.Matrix.Determinant.Basic

open Matrix
open scoped BigOperators

namespace AnisotropicBarriers

noncomputable section

variable {ι : Type*} [Fintype ι] [DecidableEq ι]

/-- The rank-one matrix whose action is x ↦ u ⟪v,x⟫. -/
def rankOneMatrix (u v : ι → ℂ) : Matrix ι ι ℂ :=
  Matrix.vecMulVec u (star v)

theorem rankOneMatrix_isHermitian (u : ι → ℂ) : (rankOneMatrix u u).IsHermitian := by
  apply Matrix.IsHermitian.ext
  intro i j
  simp [rankOneMatrix, Matrix.vecMulVec_apply, mul_comm]

/-- The determinant polynomial on matrix coordinates. -/
def coordinateDeterminant : CoordinatePolynomial ι :=
  Matrix.det (Matrix.of (fun i j : ι => MvPolynomial.X (i,j)))

theorem coordinateDeterminant_eval (A : Matrix ι ι ℂ) :
    coordinateEval A coordinateDeterminant = A.det := by
  rw [coordinateDeterminant, RingHom.map_det]
  apply congrArg Matrix.det
  ext i j
  simp [coordinateEval]

theorem coordinateDeterminant_real (A : matrixModel ι) :
    star (coordinateEval A.val coordinateDeterminant) =
      coordinateEval A.val coordinateDeterminant := by
  rw [coordinateDeterminant_eval, ← Matrix.det_conjTranspose, A.property.eq]

theorem coordinateDeterminant_totalDegree :
    (coordinateDeterminant (ι := ι)).totalDegree ≤ Fintype.card ι := by
  rw [coordinateDeterminant, Matrix.det_apply]
  apply MvPolynomial.totalDegree_finsetSum_le
  intro σ _
  refine (MvPolynomial.totalDegree_smul_le _ _).trans ?_
  apply (MvPolynomial.totalDegree_finsetProd _ _).trans
  simp [MvPolynomial.totalDegree_X]

private theorem pderiv_totalDegree_le (j : ι × ι) (p : CoordinatePolynomial ι) :
    (MvPolynomial.pderiv j p).totalDegree ≤ p.totalDegree - 1 := by
  rw [MvPolynomial.totalDegree]
  apply Finset.sup_le
  intro m hm
  have hc := MvPolynomial.mem_support_iff.mp hm
  rw [MvPolynomial.coeff_pderiv] at hc
  have h := MvPolynomial.le_totalDegree
    (MvPolynomial.mem_support_iff.mpr (left_ne_zero_of_mul hc))
  have hsum : (m + Finsupp.single j 1).sum (fun _ n => n) = (m.sum fun _ n => n) + 1 := by
    simp [Finsupp.sum_add_index']
  rw [hsum] at h
  omega

theorem directional_totalDegree_le (H : Matrix ι ι ℂ) (p : CoordinatePolynomial ι) :
    (directional H p).totalDegree ≤ p.totalDegree - 1 := by
  unfold directional
  apply MvPolynomial.totalDegree_finsetSum_le
  intro j _
  exact (MvPolynomial.totalDegree_mul _ _).trans (by
    simp only [MvPolynomial.totalDegree_C, zero_add]
    exact pderiv_totalDegree_le j p)

theorem directional_sub (H : Matrix ι ι ℂ) (p q : CoordinatePolynomial ι) :
    directional H (p - q) = directional H p - directional H q := by
  simp [directional, mul_sub, Finset.sum_sub_distrib]

theorem directional_C_mul (H : Matrix ι ι ℂ) (c : ℂ) (p : CoordinatePolynomial ι) :
    directional H (MvPolynomial.C c * p) = MvPolynomial.C c * directional H p := by
  simp only [directional, MvPolynomial.pderiv_C_mul, Finset.mul_sum]
  exact Finset.sum_congr rfl fun _ _ => mul_left_comm _ _ _

/-- One factor of the paired differential operator. -/
def pairStep (l r : ι → ℂ) (w : ℝ) (p : CoordinatePolynomial ι) : CoordinatePolynomial ι :=
  p - MvPolynomial.C (w : ℂ) *
      directional (rankOneMatrix l l) (directional (rankOneMatrix r r) p)

theorem pairStep_sub (l r : ι → ℂ) (w : ℝ) (p q : CoordinatePolynomial ι) :
    pairStep l r w (p - q) = pairStep l r w p - pairStep l r w q := by
  simp only [pairStep, directional_sub, mul_sub]
  abel

theorem pairStep_C_mul (l r : ι → ℂ) (w : ℝ) (c : ℂ) (p : CoordinatePolynomial ι) :
    pairStep l r w (MvPolynomial.C c * p) = MvPolynomial.C c * pairStep l r w p := by
  simp only [pairStep, directional_C_mul, mul_sub, mul_left_comm]

theorem directional_pairStep (H : Matrix ι ι ℂ) (l r : ι → ℂ)
    (w : ℝ) (p : CoordinatePolynomial ι) :
    directional H (pairStep l r w p) = pairStep l r w (directional H p) := by
  simp only [pairStep, directional_sub, directional_C_mul]
  rw [directional_comm H (rankOneMatrix l l), directional_comm H (rankOneMatrix r r)]

theorem pairStep_comm (l r u v : ι → ℂ) (w a : ℝ) (p : CoordinatePolynomial ι) :
    pairStep l r w (pairStep u v a p) = pairStep u v a (pairStep l r w p) := by
  change pairStep u v a p - MvPolynomial.C (w : ℂ) *
    directional (rankOneMatrix l l) (directional (rankOneMatrix r r) (pairStep u v a p)) =
      pairStep u v a (p - MvPolynomial.C (w : ℂ) *
        directional (rankOneMatrix l l) (directional (rankOneMatrix r r) p))
  rw [directional_pairStep, directional_pairStep, pairStep_sub, pairStep_C_mul]

theorem pairStep_totalDegree (l r : ι → ℂ) (w : ℝ) (p : CoordinatePolynomial ι) :
    (pairStep l r w p).totalDegree ≤ p.totalDegree := by
  unfold pairStep
  apply (MvPolynomial.totalDegree_sub _ _).trans
  apply max_le le_rfl
  refine (MvPolynomial.totalDegree_mul _ _).trans ?_
  simp only [MvPolynomial.totalDegree_C, zero_add]
  exact (directional_totalDegree_le _ _).trans
    (Nat.sub_le _ _ |>.trans ((directional_totalDegree_le _ _).trans (Nat.sub_le _ _)))

theorem pairStep_real (l r : ι → ℂ) (w : ℝ) (p : CoordinatePolynomial ι)
    (hp : ∀ A : matrixModel ι, star (coordinateEval A.val p) = coordinateEval A.val p)
    (A : matrixModel ι) :
    star (coordinateEval A.val (pairStep l r w p)) = coordinateEval A.val (pairStep l r w p) := by
  let L : matrixModel ι := ⟨rankOneMatrix l l, rankOneMatrix_isHermitian l⟩
  let R : matrixModel ι := ⟨rankOneMatrix r r, rankOneMatrix_isHermitian r⟩
  have hR := fun B : matrixModel ι => directional_real_of_hermitian B R p hp
  have hLR := directional_real_of_hermitian A L (directional R.val p) hR
  change star (coordinateEval A.val (p - MvPolynomial.C (w : ℂ) *
    directional L.val (directional R.val p))) = coordinateEval A.val
      (p - MvPolynomial.C (w : ℂ) * directional L.val (directional R.val p))
  have hC : coordinateEval A.val (MvPolynomial.C (w : ℂ)) = (w : ℂ) := by
    simp [coordinateEval]
  rw [map_sub, map_mul, star_sub, star_mul, hp A, hLR, hC]
  simp only [Complex.star_def, Complex.conj_ofReal]
  rw [mul_comm]

variable {Λ : Type*}

def pairPolynomialOn (labels : List Λ) (l r : Λ → ι → ℂ) (w : Λ → ℝ) :
    CoordinatePolynomial ι :=
  labels.foldr (fun i => pairStep (l i) (r i) (w i)) coordinateDeterminant

/-- The determinant acted on by every paired factor, once for each label. -/
def pairPolynomial [Fintype Λ] (l r : Λ → ι → ℂ) (w : Λ → ℝ) :
    CoordinatePolynomial ι :=
  pairPolynomialOn Finset.univ.toList l r w

theorem pairPolynomialOn_perm {labels labels' : List Λ} (h : labels.Perm labels')
    (l r : Λ → ι → ℂ) (w : Λ → ℝ) :
    pairPolynomialOn labels l r w = pairPolynomialOn labels' l r w := by
  induction h with
  | nil => rfl
  | cons i _ ih => exact congrArg (pairStep (l i) (r i) (w i)) ih
  | swap i j rest => exact pairStep_comm (l j) (r j) (l i) (r i) (w j) (w i) _
  | trans _ _ ih ih' => exact ih.trans ih'

theorem pairPolynomialOn_real (labels : List Λ) (l r : Λ → ι → ℂ) (w : Λ → ℝ)
    (A : matrixModel ι) :
    star (coordinateEval A.val (pairPolynomialOn labels l r w)) =
      coordinateEval A.val (pairPolynomialOn labels l r w) := by
  induction labels generalizing A with
  | nil => exact coordinateDeterminant_real A
  | cons i rest ih => exact pairStep_real (l i) (r i) (w i) _ ih A

theorem pairPolynomial_real [Fintype Λ] (l r : Λ → ι → ℂ) (w : Λ → ℝ)
    (A : matrixModel ι) :
    star (coordinateEval A.val (pairPolynomial l r w)) =
      coordinateEval A.val (pairPolynomial l r w) :=
  pairPolynomialOn_real _ l r w A

theorem pairPolynomialOn_totalDegree (labels : List Λ) (l r : Λ → ι → ℂ) (w : Λ → ℝ) :
    (pairPolynomialOn labels l r w).totalDegree ≤ Fintype.card ι := by
  induction labels with
  | nil => exact coordinateDeterminant_totalDegree
  | cons i rest ih => exact (pairStep_totalDegree (l i) (r i) (w i) _).trans ih

theorem pairPolynomial_totalDegree [Fintype Λ] (l r : Λ → ι → ℂ) (w : Λ → ℝ) :
    (pairPolynomial l r w).totalDegree ≤ Fintype.card ι :=
  pairPolynomialOn_totalDegree _ l r w

def matrixSesquilinear (G : Matrix ι ι ℂ) (x y : ι → ℂ) : ℂ :=
  star x ⬝ᵥ (G *ᵥ y)

/-- The matrix-valued covariance with both complex cross terms. -/
def pairCovariance [Fintype Λ] (l r : Λ → ι → ℂ) (w : Λ → ℝ) (G : Matrix ι ι ℂ) :
    Matrix ι ι ℂ :=
  ∑ i : Λ, (w i : ℂ) •
    (matrixSesquilinear G (r i) (r i) • rankOneMatrix (l i) (l i) +
     matrixSesquilinear G (l i) (l i) • rankOneMatrix (r i) (r i) -
     matrixSesquilinear G (l i) (r i) • rankOneMatrix (l i) (r i) -
     matrixSesquilinear G (r i) (l i) • rankOneMatrix (r i) (l i))

/-- The normalization used where the paired polynomial is positive. -/
def normalizedGradient (A : matrixModel ι) (p : CoordinatePolynomial ι)
    (_positive : 0 < (coordinateEval A.val p).re) : Matrix ι ι ℂ :=
  (coordinateEval A.val p)⁻¹ • matrixGradient A.val p

theorem normalizedGradient_trace (A : matrixModel ι) (H : Matrix ι ι ℂ)
    (p : CoordinatePolynomial ι) (hp : 0 < (coordinateEval A.val p).re) :
    Matrix.trace (normalizedGradient A p hp * H) =
      coordinateEval A.val (directional H p) / coordinateEval A.val p := by
  rw [normalizedGradient, smul_mul_assoc, Matrix.trace_smul, ← directional_trace]
  simp [div_eq_mul_inv, smul_eq_mul, mul_comm]


@[simp] theorem pairStep_zero_weight (l r : ι → ℂ) (p : CoordinatePolynomial ι) :
    pairStep l r 0 p = p := by
  simp [pairStep]

theorem pairPolynomialOn_zero_weights (labels : List Λ) (l r : Λ → ι → ℂ) :
    pairPolynomialOn labels l r (fun _ => 0) = coordinateDeterminant := by
  induction labels with
  | nil => rfl
  | cons i tail ih => simpa [pairPolynomialOn] using ih

theorem pairPolynomial_no_labels [Fintype Λ] [IsEmpty Λ] (l r : Λ → ι → ℂ)
    (w : Λ → ℝ) :
    pairPolynomial l r w = coordinateDeterminant := by
  simp [pairPolynomial, pairPolynomialOn, Finset.univ_eq_empty]

@[simp] theorem directional_zero_matrix (p : CoordinatePolynomial ι) :
    directional (0 : Matrix ι ι ℂ) p = 0 := by
  simp [directional]

@[simp] theorem directional_zero_polynomial (H : Matrix ι ι ℂ) :
    directional H 0 = 0 := by
  simp [directional]

theorem pairStep_zero_left (r : ι → ℂ) (w : ℝ) (p : CoordinatePolynomial ι) :
    pairStep 0 r w p = p := by
  have h : rankOneMatrix (0 : ι → ℂ) 0 = 0 := by
    ext i j
    simp [rankOneMatrix, Matrix.vecMulVec_apply]
  simp [pairStep, h]

theorem pairStep_zero_right (l : ι → ℂ) (w : ℝ) (p : CoordinatePolynomial ι) :
    pairStep l 0 w p = p := by
  have h : rankOneMatrix (0 : ι → ℂ) 0 = 0 := by
    ext i j
    simp [rankOneMatrix, Matrix.vecMulVec_apply]
  simp [pairStep, h]

theorem pairCovariance_same [Fintype Λ] (l : Λ → ι → ℂ) (w : Λ → ℝ)
    (G : Matrix ι ι ℂ) :
    pairCovariance l l w G = 0 := by
  unfold pairCovariance
  apply Finset.sum_eq_zero
  intro i _
  rw [add_sub_cancel_left, sub_self, smul_zero]

/-- A nonzero proportional pair on a one-dimensional coordinate space. -/
example : pairCovariance (fun _ : Unit => fun _ : Fin 1 => (1 : ℂ))
    (fun _ : Unit => fun _ : Fin 1 => (2 : ℂ)) (fun _ => 1)
    (1 : Matrix (Fin 1) (Fin 1) ℂ) = 0 := by
  ext i j
  fin_cases i
  fin_cases j
  norm_num [pairCovariance, matrixSesquilinear, rankOneMatrix, Matrix.vecMulVec_apply,
    Matrix.mulVec, dotProduct, Fin.sum_univ_one]

end

end AnisotropicBarriers
