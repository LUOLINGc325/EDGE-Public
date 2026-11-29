import MatrixDiscrepancyExactPolynomialDirections
import Mathlib.Algebra.MvPolynomial.Funext
import Mathlib.LinearAlgebra.Matrix.Determinant.Basic
import Mathlib.LinearAlgebra.Matrix.SchurComplement
import Mathlib.LinearAlgebra.Matrix.GeneralLinearGroup.MvPolynomial

open Matrix
open scoped BigOperators

namespace AnisotropicBarriers

variable {ι : Type*} [Fintype ι] [DecidableEq ι]

/-- The determinant as a polynomial in the independent complex matrix entries. -/
noncomputable def coordinateDet : CoordinatePolynomial ι :=
  Matrix.det (fun i j : ι => MvPolynomial.X (i, j))

/-- Directional differentiation agrees with differentiation on the line. -/
theorem coordinateLine_derivative (A H : Matrix ι ι ℂ) (p : CoordinatePolynomial ι) :
    Polynomial.derivative (coordinateLine A H p) = coordinateLine A H (directional H p) := by
  induction p using MvPolynomial.induction_on with
  | C u => simp [coordinateLine, directional_C]
  | add p q hp hq => simp [hp, hq, directional_add]
  | mul_X p ij hp =>
    rw [map_mul, Polynomial.derivative_mul, hp, directional_mul, directional_X,
      map_add, map_mul, map_mul]
    simp [coordinateLine]

/-- Iterated derivatives commute with a further directional derivative. -/
theorem directional_iterated_comm (H : Matrix ι ι ℂ) (L : List (Matrix ι ι ℂ))
    (p : CoordinatePolynomial ι) :
    directional H (iteratedDirectional L p) = iteratedDirectional L (directional H p) := by
  induction L with
  | nil => rfl
  | cons K L ih =>
    simp only [iteratedDirectional_cons]
    rw [directional_comm, ih]

/-- If a directional second derivative vanishes on a polynomial, it also
vanishes after any fixed list of complex directional derivatives. -/
theorem directional_square_iterated (H : Matrix ι ι ℂ) (L : List (Matrix ι ι ℂ))
    (p : CoordinatePolynomial ι) (h : directional H (directional H p) = 0) :
    directional H (directional H (iteratedDirectional L p)) = 0 := by
  rw [directional_iterated_comm, directional_iterated_comm, h]
  induction L with
  | nil => rfl
  | cons K L ih => simp [iteratedDirectional_cons, ih, directional]

/-- Affinity at invertible backgrounds follows from the determinant lemma. -/
theorem rankOne_det_affine_of_unit (A : Matrix ι ι ℂ) (hA : IsUnit A.det)
    (a b : ι → ℂ) (t : ℂ) :
    (A + t • Matrix.vecMulVec a b).det =
      (1 - t) * A.det + t * (A + Matrix.vecMulVec a b).det := by
  have hdet (z : ℂ) : (A + z • Matrix.vecMulVec a b).det =
      A.det * (1 + z * (b ⬝ᵥ A⁻¹ *ᵥ a)) := by
    have h := Matrix.det_add_replicateCol_mul_replicateRow (ι := Unit) hA (fun i => z * a i) b
    have hm : Matrix.replicateCol Unit (fun i => z * a i) * Matrix.replicateRow Unit b =
        z • Matrix.vecMulVec a b := by
      ext i j
      simp [Matrix.mul_apply, Matrix.replicateCol, Matrix.replicateRow, Matrix.vecMulVec,
        smul_eq_mul, mul_assoc]
    rw [hm] at h
    rw [h]
    simp [Matrix.det_unique, Matrix.mul_apply, Matrix.replicateCol, Matrix.replicateRow,
      Matrix.mulVec, dotProduct, Finset.mul_sum, mul_assoc, mul_comm, mul_left_comm]
    exact Or.inl (Finset.sum_comm)
  have h1 := hdet 1
  simp only [one_smul, one_mul] at h1
  rw [hdet, h1]
  ring

/-- Translation of all independent matrix coordinates. -/
noncomputable def coordinateShift (H : Matrix ι ι ℂ) : CoordinatePolynomial ι →+* CoordinatePolynomial ι :=
  MvPolynomial.eval₂Hom MvPolynomial.C (fun ij => MvPolynomial.X ij + MvPolynomial.C (H ij.1 ij.2))

theorem coordinateShift_eval (A H : Matrix ι ι ℂ) (p : CoordinatePolynomial ι) :
    coordinateEval A (coordinateShift H p) = coordinateEval (A + H) p := by
  change (MvPolynomial.eval _) (MvPolynomial.eval₂ _ _ p) = _
  rw [MvPolynomial.eval₂_comp_left]
  have hC : (MvPolynomial.eval fun ij : ι × ι => A ij.1 ij.2).comp MvPolynomial.C = RingHom.id ℂ := by
    ext a
    simp
  rw [hC, MvPolynomial.eval₂_id]
  have hargs : (⇑(MvPolynomial.eval fun ij : ι × ι => A ij.1 ij.2) ∘
      fun ij : ι × ι => MvPolynomial.X ij + MvPolynomial.C (H ij.1 ij.2)) =
      (fun ij => (A + H) ij.1 ij.2) := by
    funext ij
    simp
  rw [hargs]
  rfl

theorem coordinateDet_eval (A : Matrix ι ι ℂ) : coordinateEval A coordinateDet = A.det := by
  change (MvPolynomial.eval _) (Matrix.mvPolynomialX ι ι ℂ).det = _
  exact Matrix.eval_det_mvPolynomialX ι ℂ _

/-- The rank-one determinant identity holds also at singular backgrounds,
by extending the polynomial identity from the invertible matrices. -/
theorem rankOne_det_affine (A : Matrix ι ι ℂ) (a b : ι → ℂ) (t : ℂ) :
    (A + t • Matrix.vecMulVec a b).det =
      (1 - t) * A.det + t * (A + Matrix.vecMulVec a b).det := by
  let H := Matrix.vecMulVec a b
  have hid : coordinateShift (t • H) (coordinateDet : CoordinatePolynomial ι) =
      MvPolynomial.C (1 - t) * coordinateDet + MvPolynomial.C t * coordinateShift H coordinateDet := by
    apply MvPolynomial.eq_of_eval_eq_on_gl
    intro g
    change coordinateEval (g : Matrix ι ι ℂ) (coordinateShift (t • H) coordinateDet) =
      coordinateEval (g : Matrix ι ι ℂ)
        (MvPolynomial.C (1 - t) * coordinateDet + MvPolynomial.C t * coordinateShift H coordinateDet)
    simp only [map_add, map_mul]
    have he (u : ℂ) : coordinateEval (g : Matrix ι ι ℂ) (MvPolynomial.C u) = u := by simp [coordinateEval]
    rw [he, he]
    rw [coordinateShift_eval, coordinateShift_eval, coordinateDet_eval, coordinateDet_eval, coordinateDet_eval]
    exact rankOne_det_affine_of_unit _ (isUnit_iff_ne_zero.mpr g.det_ne_zero) a b t
  have h := congrArg (coordinateEval A) hid
  simp only [map_add, map_mul] at h
  have he (u : ℂ) : coordinateEval A (MvPolynomial.C u) = u := by simp [coordinateEval]
  rw [he, he] at h
  rw [coordinateShift_eval, coordinateShift_eval, coordinateDet_eval, coordinateDet_eval, coordinateDet_eval] at h
  exact h

/-- The determinant polynomial restricted to an outer-product line is affine. -/
theorem rankOne_det_line (A : Matrix ι ι ℂ) (a b : ι → ℂ) :
    coordinateLine A (Matrix.vecMulVec a b) coordinateDet =
      Polynomial.C A.det + Polynomial.C ((A + Matrix.vecMulVec a b).det - A.det) * Polynomial.X := by
  apply Polynomial.funext
  intro t
  rw [coordinateLine_eval, coordinateDet_eval, rankOne_det_affine]
  simp
  ring

/-- The repeated rank-one directional derivative of det vanishes identically. -/
theorem rankOne_det_directional_square (a b : ι → ℂ) :
    directional (Matrix.vecMulVec a b)
      (directional (Matrix.vecMulVec a b) (coordinateDet : CoordinatePolynomial ι)) = 0 := by
  apply MvPolynomial.funext
  intro x
  let A : Matrix ι ι ℂ := fun i j => x (i,j)
  change coordinateEval A (directional (Matrix.vecMulVec a b)
    (directional (Matrix.vecMulVec a b) coordinateDet)) = 0
  rw [← coordinateLine_coeff_zero A (Matrix.vecMulVec a b),
    ← coordinateLine_derivative, ← coordinateLine_derivative, rankOne_det_line]
  simp

/-- Rank-one affine determinant and annihilation after every fixed mixed
complex derivative; no invertibility or nonzero-direction assumption is made. -/
theorem rankOneAffine (a b : ι → ℂ) :
    (∀ (A : Matrix ι ι ℂ) (t : ℂ),
      (A + t • Matrix.vecMulVec a (star b)).det =
        (1 - t) * A.det + t * (A + Matrix.vecMulVec a (star b)).det) ∧
    (∀ L : List (Matrix ι ι ℂ),
      directional (Matrix.vecMulVec a (star b))
        (directional (Matrix.vecMulVec a (star b))
          (iteratedDirectional L (coordinateDet : CoordinatePolynomial ι))) = 0) := by
  refine ⟨fun A t => rankOne_det_affine A a (star b) t, ?_⟩
  intro L
  exact directional_square_iterated _ L _ (rankOne_det_directional_square a (star b))

/-- The affine law includes a singular background and a nonzero rank-one update. -/
example (t : ℂ) :
    ((0 : Matrix (Fin 1) (Fin 1) ℂ) +
      t • Matrix.vecMulVec (fun _ => (1 : ℂ)) (star (fun _ => (1 : ℂ)))).det = t := by
  have h := (rankOneAffine (ι := Fin 1) (fun _ => (1 : ℂ)) (fun _ => (1 : ℂ))).1
    (0 : Matrix (Fin 1) (Fin 1) ℂ) t
  simpa [Matrix.det_unique, Matrix.vecMulVec, Matrix.one_apply] using h

/-- Zero rank-one direction and a genuinely complex mixed direction are allowed. -/
example : directional (Matrix.vecMulVec (0 : Fin 1 → ℂ) (star (fun _ => (1 : ℂ))))
    (directional (Matrix.vecMulVec (0 : Fin 1 → ℂ) (star (fun _ => (1 : ℂ))))
      (iteratedDirectional [Matrix.single 0 0 Complex.I] (coordinateDet : CoordinatePolynomial (Fin 1)))) = 0 := by
  exact (rankOneAffine (ι := Fin 1) 0 (fun _ => 1)).2 _

end AnisotropicBarriers
