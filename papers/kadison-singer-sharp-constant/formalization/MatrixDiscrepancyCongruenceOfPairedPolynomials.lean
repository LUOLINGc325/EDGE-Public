import MatrixDiscrepancyPairedDeterminantAndCovariance
import MatrixDiscrepancyExactPolynomialDirections
import Mathlib.Analysis.Matrix.Order

open Matrix
open scoped BigOperators ComplexOrder MatrixOrder Matrix.Norms.L2Operator
namespace AnisotropicBarriers
noncomputable section
set_option maxHeartbeats 800000
variable {ι Λ : Type*} [Fintype ι] [DecidableEq ι] [Fintype Λ]

def congruenceMatrix (C A : Matrix ι ι ℂ) : Matrix ι ι ℂ := C * A * Cᴴ

theorem congruenceMatrix_line (C A H : Matrix ι ι ℂ) (t : ℂ) :
    congruenceMatrix C (A + t • H) = congruenceMatrix C A + t • congruenceMatrix C H := by
  simp [congruenceMatrix, Matrix.mul_add, Matrix.add_mul, Matrix.mul_smul, Matrix.smul_mul]

theorem congruenceRankOne (C : Matrix ι ι ℂ) (v : ι → ℂ) :
    congruenceMatrix C (rankOneMatrix v v) = rankOneMatrix (C *ᵥ v) (C *ᵥ v) := by
  unfold congruenceMatrix rankOneMatrix
  rw [Matrix.mul_vecMulVec, Matrix.vecMulVec_mul]
  congr 1
  exact (Matrix.star_mulVec C v).symm

/-- Differentiate a true congruence identity along any complex direction. -/
theorem congruenceDirectional (C : Matrix ι ι ℂ) (d : ℂ)
    (P p : CoordinatePolynomial ι)
    (h : ∀ A, coordinateEval (congruenceMatrix C A) P = d * coordinateEval A p)
    (H A : Matrix ι ι ℂ) :
    coordinateEval (congruenceMatrix C A) (directional (congruenceMatrix C H) P) =
      d * coordinateEval A (directional H p) := by
  rw [← directional_coeff_one, ← directional_coeff_one, ← Polynomial.coeff_C_mul]
  apply congrArg (fun q : Polynomial ℂ => q.coeff 1)
  apply Polynomial.funext
  intro t
  rw [Polynomial.eval_mul, Polynomial.eval_C, coordinateLine_eval, coordinateLine_eval,
    ← congruenceMatrix_line]
  exact h _

/-- Congruence holds label by label, including repeated and zero pairs. -/
theorem congruencePairOn (C : Matrix ι ι ℂ) (l r : Λ → ι → ℂ)
    (w : Λ → ℝ) (s : List Λ) (A : Matrix ι ι ℂ) :
    coordinateEval (congruenceMatrix C A)
      (pairPolynomialOn s (fun i => C *ᵥ l i) (fun i => C *ᵥ r i) w) =
      (C.det * Cᴴ.det) * coordinateEval A (pairPolynomialOn s l r w) := by
  induction s generalizing A with
  | nil =>
    simp only [pairPolynomialOn, List.foldr_nil, coordinateDeterminant_eval,
      congruenceMatrix, Matrix.det_mul]
    ring
  | cons i s ih =>
    let P := pairPolynomialOn s (fun i => C *ᵥ l i) (fun i => C *ᵥ r i) w
    let p := pairPolynomialOn s l r w
    let L := rankOneMatrix (l i) (l i)
    let R := rankOneMatrix (r i) (r i)
    let d := C.det * Cᴴ.det
    have h : ∀ A, coordinateEval (congruenceMatrix C A) P = d * coordinateEval A p := ih
    have hR := congruenceDirectional C d P p h R
    have hLR := congruenceDirectional C d (directional (congruenceMatrix C R) P)
      (directional R p) hR L A
    change coordinateEval (congruenceMatrix C A)
      (P - MvPolynomial.C (w i : ℂ) * directional (rankOneMatrix (C *ᵥ l i) (C *ᵥ l i))
        (directional (rankOneMatrix (C *ᵥ r i) (C *ᵥ r i)) P)) =
      d * coordinateEval A (p - MvPolynomial.C (w i : ℂ) * directional L (directional R p))
    rw [← congruenceRankOne C (l i), ← congruenceRankOne C (r i)]
    simp only [map_sub, map_mul, coordinateEval, MvPolynomial.eval_C] at *
    rw [h A, hLR]
    ring

/-- Determinants transform by det(C) det(C*), including singular A. -/
theorem congruenceDet_eval (C : Matrix ι ι ℂ) (l r : Λ → ι → ℂ)
    (w : Λ → ℝ) (A : Matrix ι ι ℂ) :
    coordinateEval (congruenceMatrix C A)
      (pairPolynomial (fun i => C *ᵥ l i) (fun i => C *ᵥ r i) w) =
      (C.det * Cᴴ.det) * coordinateEval A (pairPolynomial l r w) :=
  congruencePairOn C l r w Finset.univ.toList A

/-- Trace-dual gradient transport, valid without a positivity hypothesis. -/
theorem congruenceGradient (C : Matrix ι ι ℂ) (l r : Λ → ι → ℂ)
    (w : Λ → ℝ) (A : Matrix ι ι ℂ) :
    Cᴴ * matrixGradient (congruenceMatrix C A)
        (pairPolynomial (fun i => C *ᵥ l i) (fun i => C *ᵥ r i) w) * C =
      (C.det * Cᴴ.det) • matrixGradient A (pairPolynomial l r w) := by
  let P := pairPolynomial (fun i => C *ᵥ l i) (fun i => C *ᵥ r i) w
  let p := pairPolynomial l r w
  let G := matrixGradient (congruenceMatrix C A) P
  let d := C.det * Cᴴ.det
  have h : ∀ A, coordinateEval (congruenceMatrix C A) P = d * coordinateEval A p :=
    congruenceDet_eval C l r w
  apply Matrix.ext
  intro i j
  have ht := congruenceDirectional C d P p h (Matrix.single j i 1) A
  rw [directional_trace, directional_trace] at ht
  change Matrix.trace (G * (C * Matrix.single j i 1 * Cᴴ)) =
    d * Matrix.trace (matrixGradient A p * Matrix.single j i 1) at ht
  have hcyc : Matrix.trace (G * (C * Matrix.single j i 1 * Cᴴ)) =
      Matrix.trace ((Cᴴ * G * C) * Matrix.single j i 1) := by
    calc
      _ = Matrix.trace ((G * C * Matrix.single j i 1) * Cᴴ) := by simp [Matrix.mul_assoc]
      _ = Matrix.trace (Cᴴ * (G * C * Matrix.single j i 1)) := Matrix.trace_mul_comm _ _
      _ = _ := by simp [Matrix.mul_assoc]
  rw [hcyc, Matrix.trace_mul_single, Matrix.trace_mul_single] at ht
  simpa [G, p, P, d, smul_eq_mul] using ht

/-- Logarithmic trace-gradient transport whenever the value and congruence
factor are nonzero. No Hermitian restriction is needed. -/
theorem congruenceLogGradient (C : Matrix ι ι ℂ) (l r : Λ → ι → ℂ)
    (w : Λ → ℝ) (A : Matrix ι ι ℂ) (hC : IsUnit C)
    (hp : coordinateEval A (pairPolynomial l r w) ≠ 0) :
    Cᴴ * ((coordinateEval (congruenceMatrix C A)
      (pairPolynomial (fun i => C *ᵥ l i) (fun i => C *ᵥ r i) w))⁻¹ •
      matrixGradient (congruenceMatrix C A)
        (pairPolynomial (fun i => C *ᵥ l i) (fun i => C *ᵥ r i) w)) * C =
    (coordinateEval A (pairPolynomial l r w))⁻¹ • matrixGradient A (pairPolynomial l r w) := by
  have hdC : C.det ≠ 0 := isUnit_iff_ne_zero.mp ((Matrix.isUnit_iff_isUnit_det C).mp hC)
  have hd : C.det * Cᴴ.det ≠ 0 := by
    rw [Matrix.det_conjTranspose]
    exact mul_ne_zero hdC (star_ne_zero.mpr hdC)
  rw [Matrix.mul_smul, Matrix.smul_mul, congruenceDet_eval, congruenceGradient,
    smul_smul]
  have h : (C.det * Cᴴ.det * coordinateEval A (pairPolynomial l r w))⁻¹ *
      (C.det * Cᴴ.det) = (coordinateEval A (pairPolynomial l r w))⁻¹ := by
    rw [_root_.mul_inv_rev]
    calc
      _ = (coordinateEval A (pairPolynomial l r w))⁻¹ *
          ((C.det * Cᴴ.det)⁻¹ * (C.det * Cᴴ.det)) := by ring
      _ = _ := by rw [inv_mul_cancel₀ hd, mul_one]
  rw [h]

/-- The paired polynomial, trace-dual gradient and (when defined)
logarithmic gradient all transform under the same congruence. -/
theorem congruenceDet (C : Matrix ι ι ℂ) (l r : Λ → ι → ℂ)
    (w : Λ → ℝ) (A : Matrix ι ι ℂ) :
    let P := pairPolynomial (fun i => C *ᵥ l i) (fun i => C *ᵥ r i) w
    let p := pairPolynomial l r w
    coordinateEval (congruenceMatrix C A) P =
        (C.det * Cᴴ.det) * coordinateEval A p ∧
    Cᴴ * matrixGradient (congruenceMatrix C A) P * C =
        (C.det * Cᴴ.det) • matrixGradient A p ∧
    (IsUnit C → coordinateEval A p ≠ 0 →
      Cᴴ * ((coordinateEval (congruenceMatrix C A) P)⁻¹ •
        matrixGradient (congruenceMatrix C A) P) * C =
      (coordinateEval A p)⁻¹ • matrixGradient A p) := by
  exact ⟨congruenceDet_eval C l r w A, congruenceGradient C l r w A,
    congruenceLogGradient C l r w A⟩

/-- The canonical positive square root is Hermitian, invertible and has the
exact determinant factor in the manuscript. -/
theorem positiveSqrtCongruence (G : matrixModel ι) (hG : G.val.PosDef)
    (l r : Λ → ι → ℂ) (w : Λ → ℝ) (A : Matrix ι ι ℂ) :
    let C := CFC.sqrt G.val
    C.IsHermitian ∧ IsUnit C ∧ C * C = G.val ∧ (0 : ℂ) < G.val.det ∧
      coordinateEval (C * A * C)
        (pairPolynomial (fun i => C *ᵥ l i) (fun i => C *ᵥ r i) w) =
      G.val.det * coordinateEval A (pairPolynomial l r w) := by
  dsimp only
  let C := CFC.sqrt G.val
  have hnonneg : (0 : Matrix ι ι ℂ) ≤ G.val := hG.posSemidef.nonneg
  have hsqrt : C * C = G.val := CFC.sqrt_mul_sqrt_self G.val hnonneg
  have hherm : C.IsHermitian := (Matrix.nonneg_iff_posSemidef.mp (CFC.sqrt_nonneg G.val)).isHermitian
  have hunit : IsUnit C := isUnit_of_mul_isUnit_left (hsqrt ▸ hG.isUnit)
  have hdet : C.det * Cᴴ.det = G.val.det := by
    rw [hherm.eq, ← Matrix.det_mul, hsqrt]
  refine ⟨hherm, hunit, hsqrt, hG.det_pos, ?_⟩
  have h := congruenceDet_eval C l r w A
  rw [hdet] at h
  simpa [congruenceMatrix, hherm.eq] using h

/-- This is the normalized gradient congruence displayed after (6). -/
theorem positiveSqrtLogGradient (G : matrixModel ι) (hG : G.val.PosDef)
    (l r : Λ → ι → ℂ) (w : Λ → ℝ) (A : matrixModel ι)
    (hp : 0 < (coordinateEval A.val (pairPolynomial l r w)).re) :
    let C := CFC.sqrt G.val
    C * ((coordinateEval (C * A.val * C)
      (pairPolynomial (fun i => C *ᵥ l i) (fun i => C *ᵥ r i) w))⁻¹ •
      matrixGradient (C * A.val * C)
        (pairPolynomial (fun i => C *ᵥ l i) (fun i => C *ᵥ r i) w)) * C =
    (coordinateEval A.val (pairPolynomial l r w))⁻¹ • matrixGradient A.val (pairPolynomial l r w) := by
  dsimp only
  let C := CFC.sqrt G.val
  obtain ⟨hherm, hunit, _, _, _⟩ := positiveSqrtCongruence G hG l r w A.val
  have hpne : coordinateEval A.val (pairPolynomial l r w) ≠ 0 := by
    intro h
    rw [h] at hp
    norm_num at hp
  change C.IsHermitian at hherm
  change C * ((coordinateEval (C * A.val * C)
    (pairPolynomial (fun i => C *ᵥ l i) (fun i => C *ᵥ r i) w))⁻¹ •
    matrixGradient (C * A.val * C)
      (pairPolynomial (fun i => C *ᵥ l i) (fun i => C *ᵥ r i) w)) * C = _
  simpa only [congruenceMatrix, hherm.eq] using congruenceLogGradient C l r w A.val hunit hpne

/-- A positive definite probe has a positive real determinant. -/
theorem positiveSqrt_det_real (G : matrixModel ι) (hG : G.val.PosDef) :
    0 < G.val.det.re ∧ G.val.det.im = 0 :=
  RCLike.pos_iff.mp hG.det_pos

/-- An invertible genuinely complex phase, nonzero overlapping pairs, and a
singular background are all admitted. -/
example :
    let C : Matrix (Fin 1) (Fin 1) ℂ := Complex.I • 1
    let l : Unit → Fin 1 → ℂ := fun _ _ => 1
    let r : Unit → Fin 1 → ℂ := fun _ _ => Complex.I
    let w : Unit → ℝ := fun _ => 1
    IsUnit C ∧ C 0 0 = Complex.I ∧
      coordinateEval (congruenceMatrix C (0 : Matrix (Fin 1) (Fin 1) ℂ))
        (pairPolynomial (fun i => C *ᵥ l i) (fun i => C *ᵥ r i) w) =
      (C.det * Cᴴ.det) * coordinateEval (0 : Matrix (Fin 1) (Fin 1) ℂ) (pairPolynomial l r w) := by
  dsimp only
  refine ⟨?_, ?_, congruenceDet_eval _ _ _ _ _⟩
  · rw [Matrix.isUnit_iff_isUnit_det, Matrix.det_unique, isUnit_iff_ne_zero]
    simpa [Matrix.one_apply] using Complex.I_ne_zero
  · simp [Matrix.one_apply]

/-- The empty-dimensional congruence has the correct determinant one. -/
example (C : Matrix (Fin 0) (Fin 0) ℂ) :
    coordinateEval (congruenceMatrix C (0 : Matrix (Fin 0) (Fin 0) ℂ))
      (pairPolynomial (fun i : Fin 0 => Fin.elim0 i)
        (fun i : Fin 0 => Fin.elim0 i) (fun i : Fin 0 => Fin.elim0 i)) = 1 := by
  rw [pairPolynomial_no_labels, coordinateDeterminant_eval, Matrix.det_isEmpty]

/-- Even the empty positive definite probe has a positive determinant. -/
example : ∃ G : matrixModel (Fin 0), G.val.PosDef ∧ 0 < G.val.det.re := by
  let G : matrixModel (Fin 0) := ⟨0, Matrix.isHermitian_zero⟩
  have hG : G.val.PosDef := matrixPosDef_empty G
  exact ⟨G, hG, (positiveSqrt_det_real G hG).1⟩

end
end AnisotropicBarriers
