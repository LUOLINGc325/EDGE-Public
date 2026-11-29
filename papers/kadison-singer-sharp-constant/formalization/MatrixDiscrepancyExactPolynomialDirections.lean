import MatrixDiscrepancyHermitianSpacesAndLoewnerOrder
import Mathlib.Algebra.MvPolynomial.PDeriv
import Mathlib.Algebra.Polynomial.Roots
import Mathlib.LinearAlgebra.Matrix.Trace

open scoped BigOperators
open Matrix

namespace AnisotropicBarriers

abbrev CoordinatePolynomial (ι : Type*) := MvPolynomial (ι × ι) ℂ

section Directional

variable {ι : Type*} [Fintype ι]

/-- Evaluation on complex matrix coordinates, before any Hermitian restriction. -/
noncomputable def coordinateEval (A : Matrix ι ι ℂ) : CoordinatePolynomial ι →+* ℂ :=
  MvPolynomial.eval fun ij => A ij.1 ij.2

/-- Derivation in the direction of a complex matrix. -/
noncomputable def directional (H : Matrix ι ι ℂ) (p : CoordinatePolynomial ι) :
    CoordinatePolynomial ι :=
  ∑ ij : ι × ι, MvPolynomial.C (H ij.1 ij.2) * MvPolynomial.pderiv ij p

theorem directional_C (H : Matrix ι ι ℂ) (u : ℂ) :
    directional H (MvPolynomial.C u) = 0 := by
  simp [directional, MvPolynomial.pderiv_C]

theorem directional_add (H : Matrix ι ι ℂ) (p q : CoordinatePolynomial ι) :
    directional H (p + q) = directional H p + directional H q := by
  simp [directional, mul_add, Finset.sum_add_distrib]

theorem directional_add_direction (H K : Matrix ι ι ℂ) (p : CoordinatePolynomial ι) :
    directional (H + K) p = directional H p + directional K p := by
  simp [directional, add_mul, Finset.sum_add_distrib]

theorem directional_smul_direction (u : ℂ) (H : Matrix ι ι ℂ) (p : CoordinatePolynomial ι) :
    directional (u • H) p = MvPolynomial.C u * directional H p := by
  simp [directional, Finset.mul_sum, mul_assoc, smul_eq_mul]

theorem directional_mul (H : Matrix ι ι ℂ) (p q : CoordinatePolynomial ι) :
    directional H (p * q) = directional H p * q + p * directional H q := by
  simp only [directional, MvPolynomial.pderiv_mul, mul_add, Finset.sum_add_distrib,
    Finset.sum_mul, Finset.mul_sum]
  congr 1
  · simp only [mul_assoc]
  · exact Finset.sum_congr rfl fun ij _ => by ac_rfl

theorem directional_X (H : Matrix ι ι ℂ) (ij : ι × ι) :
    directional H (MvPolynomial.X ij) = MvPolynomial.C (H ij.1 ij.2) := by
  classical
  simp only [directional, MvPolynomial.pderiv_X, Pi.single_apply, mul_ite, mul_one, mul_zero]
  rw [Finset.sum_eq_single ij]
  · simp
  · intro j _ h
    simp [h, Ne.symm h]
  · simp

theorem directional_comm (H K : Matrix ι ι ℂ) (p : CoordinatePolynomial ι) :
    directional H (directional K p) = directional K (directional H p) := by
  simp only [directional, map_sum, MvPolynomial.pderiv_C_mul, Finset.mul_sum]
  rw [Finset.sum_comm]
  refine Finset.sum_congr rfl fun ij _ => Finset.sum_congr rfl fun kl _ => ?_
  rw [MvPolynomial.pderiv_comm]
  exact mul_left_comm _ _ _


/-- Apply a finite list of directional derivatives, with the empty list acting as identity. -/
noncomputable def iteratedDirectional (directions : List (Matrix ι ι ℂ))
    (p : CoordinatePolynomial ι) : CoordinatePolynomial ι :=
  directions.foldr directional p

@[simp] theorem iteratedDirectional_nil (p : CoordinatePolynomial ι) :
    iteratedDirectional [] p = p := rfl

@[simp] theorem iteratedDirectional_cons (H : Matrix ι ι ℂ)
    (directions : List (Matrix ι ι ℂ)) (p : CoordinatePolynomial ι) :
    iteratedDirectional (H :: directions) p = directional H (iteratedDirectional directions p) :=
  rfl

theorem iteratedDirectional_append (first last : List (Matrix ι ι ℂ))
    (p : CoordinatePolynomial ι) :
    iteratedDirectional (first ++ last) p = iteratedDirectional first (iteratedDirectional last p) :=
  List.foldr_append

theorem iteratedDirectional_perm {first last : List (Matrix ι ι ℂ)}
    (h : first.Perm last) (p : CoordinatePolynomial ι) :
    iteratedDirectional first p = iteratedDirectional last p := by
  induction h with
  | nil => rfl
  | cons H _ ih => simpa only [iteratedDirectional_cons] using congrArg (directional H) ih
  | swap H K rest => exact directional_comm K H (iteratedDirectional rest p)
  | trans _ _ ih ih' => exact ih.trans ih'

/-- The polynomial in one parameter obtained by substituting the affine line A+tH. -/
noncomputable def coordinateLine (A H : Matrix ι ι ℂ) :
    CoordinatePolynomial ι →+* Polynomial ℂ :=
  MvPolynomial.eval₂Hom Polynomial.C
    (fun ij => Polynomial.C (A ij.1 ij.2) + Polynomial.C (H ij.1 ij.2) * Polynomial.X)

theorem coordinateLine_eval (A H : Matrix ι ι ℂ) (p : CoordinatePolynomial ι) (t : ℂ) :
    (coordinateLine A H p).eval t = coordinateEval (A + t • H) p := by
  change Polynomial.evalRingHom t (MvPolynomial.eval₂ _ _ p) = _
  rw [MvPolynomial.eval₂_comp_left]
  have hC : (Polynomial.evalRingHom t).comp Polynomial.C = RingHom.id ℂ := by
    ext a
    simp
  rw [hC, MvPolynomial.eval₂_id]
  have hargs : (⇑(Polynomial.evalRingHom t) ∘ fun ij : ι × ι =>
      Polynomial.C (A ij.1 ij.2) + Polynomial.C (H ij.1 ij.2) * Polynomial.X) =
      (fun ij => (A + t • H) ij.1 ij.2) := by
    funext ij
    simp [Function.comp_def, smul_eq_mul, mul_comm t]
  rw [hargs]
  rfl

theorem coordinateLine_coeff_zero (A H : Matrix ι ι ℂ) (p : CoordinatePolynomial ι) :
    (coordinateLine A H p).coeff 0 = coordinateEval A p := by
  rw [Polynomial.coeff_zero_eq_eval_zero, coordinateLine_eval, zero_smul, add_zero]

theorem directional_coeff_one (A H : Matrix ι ι ℂ) (p : CoordinatePolynomial ι) :
    (coordinateLine A H p).coeff 1 = coordinateEval A (directional H p) := by
  induction p using MvPolynomial.induction_on with
  | C u => simp [coordinateLine, directional_C]
  | add p q hp hq =>
    simp only [map_add, Polynomial.coeff_add, directional_add, hp, hq]
  | mul_X p ij hp =>
    rw [map_mul, Polynomial.mul_coeff_one, coordinateLine_coeff_zero, hp, directional_mul,
      directional_X, map_add, map_mul, map_mul]
    simp [coordinateLine, coordinateEval]
    ring

/-- The trace-dual gradient uses the transposed coordinate derivative. -/
noncomputable def matrixGradient (A : Matrix ι ι ℂ) (p : CoordinatePolynomial ι) :
    Matrix ι ι ℂ :=
  fun i j => coordinateEval A (MvPolynomial.pderiv (j,i) p)

theorem directional_trace (A H : Matrix ι ι ℂ) (p : CoordinatePolynomial ι) :
    coordinateEval A (directional H p) = Matrix.trace (matrixGradient A p * H) := by
  simp only [directional, map_sum, map_mul, coordinateEval, MvPolynomial.eval_C,
    Fintype.sum_prod_type, Matrix.trace, Matrix.diag_apply, Matrix.mul_apply, matrixGradient]
  rw [Finset.sum_comm]
  simp_rw [mul_comm]

theorem directional_entry [DecidableEq ι] (A : Matrix ι ι ℂ)
    (p : CoordinatePolynomial ι) (i j : ι) :
    coordinateEval A (directional (Matrix.single j i 1) p) = matrixGradient A p i j := by
  rw [directional_trace, Matrix.trace_mul_single]
  simp


theorem directional_reindex {κ : Type*} [Fintype κ] (e : ι ≃ κ)
    (H : Matrix ι ι ℂ) (p : CoordinatePolynomial ι) :
    directional (Matrix.reindex e e H) (MvPolynomial.rename (Equiv.prodCongr e e) p) =
      MvPolynomial.rename (Equiv.prodCongr e e) (directional H p) := by
  let f := Equiv.prodCongr e e
  rw [directional, directional, map_sum]
  refine Fintype.sum_equiv f.symm _ _ fun ij => ?_
  have h := MvPolynomial.pderiv_rename f.injective (f.symm ij) p
  rw [f.apply_symm_apply] at h
  rw [h, map_mul, MvPolynomial.rename_C]
  rfl

/-- The derivative in a Hermitian direction is real when the polynomial is real
on the Hermitian carrier. -/
theorem directional_real_of_hermitian (A H : matrixModel ι) (p : CoordinatePolynomial ι)
    (hp : ∀ B : matrixModel ι, star (coordinateEval B.val p) = coordinateEval B.val p) :
    star (coordinateEval A.val (directional H.val p)) =
      coordinateEval A.val (directional H.val p) := by
  let P := coordinateLine A.val H.val p
  have hP : P.map (starRingEnd ℂ) = P := by
    apply Polynomial.eq_of_infinite_eval_eq
    refine (Set.infinite_range_of_injective Complex.ofReal_injective).mono ?_
    rintro _ ⟨t, rfl⟩
    change (P.map (starRingEnd ℂ)).eval (t : ℂ) = P.eval (t : ℂ)
    rw [← Complex.conj_ofReal t, Polynomial.eval_map_apply, Complex.conj_ofReal]
    have hB : (A.val + (t : ℂ) • H.val).IsHermitian :=
      A.property.add (H.property.smul (by simp [IsSelfAdjoint, Complex.star_def]))
    simpa only [P, coordinateLine_eval, ← Complex.star_def] using
      hp ⟨A.val + (t : ℂ) • H.val, hB⟩
  have hc := congrArg (fun q : Polynomial ℂ => q.coeff 1) hP
  simpa only [Polynomial.coeff_map, P, directional_coeff_one, ← Complex.star_def] using hc

open scoped ComplexOrder in
/-- A complex matrix whose trace pairing with Hermitian matrices is always real
is itself Hermitian. -/
theorem isHermitian_of_trace_right (G : Matrix ι ι ℂ)
    (h : ∀ H : matrixModel ι, star (Matrix.trace (G * H.val)) = Matrix.trace (G * H.val)) :
    G.IsHermitian := by
  let K := G - Gᴴ
  have hK : Kᴴ = -K := by simp [K, Matrix.conjTranspose_sub, neg_sub]
  have hH : (Complex.I • K).IsHermitian := by
    change (Complex.I • K)ᴴ = Complex.I • K
    rw [Matrix.conjTranspose_smul, hK]
    simp [Complex.star_def, Complex.conj_I]
  have hh := h ⟨Complex.I • K, hH⟩
  change star (Matrix.trace (G * (Complex.I • K))) =
    Matrix.trace (G * (Complex.I • K)) at hh
  rw [← Matrix.trace_conjTranspose, Matrix.conjTranspose_mul, hH.eq,
    Matrix.trace_mul_comm] at hh
  have ht : Matrix.trace (K * (Complex.I • K)) = 0 := by
    simpa only [K, Matrix.sub_mul, Matrix.trace_sub] using sub_eq_zero.mpr hh.symm
  rw [Matrix.mul_smul, Matrix.trace_smul, smul_eq_mul] at ht
  have htr := (mul_eq_zero.mp ht).resolve_left Complex.I_ne_zero
  have hz : K = 0 := Matrix.trace_conjTranspose_mul_self_eq_zero_iff.mp (by
    rw [hK, Matrix.neg_mul, Matrix.trace_neg, htr, neg_zero])
  exact (sub_eq_zero.mp hz).symm

theorem matrixGradient_isHermitian (A : matrixModel ι) (p : CoordinatePolynomial ι)
    (hp : ∀ B : matrixModel ι, star (coordinateEval B.val p) = coordinateEval B.val p) :
    (matrixGradient A.val p).IsHermitian := by
  apply isHermitian_of_trace_right
  intro H
  rw [← directional_trace]
  exact directional_real_of_hermitian A H p hp

example :
    coordinateEval (0 : Matrix (Fin 2) (Fin 2) ℂ)
      (directional (Matrix.single 0 1 Complex.I) (MvPolynomial.X (0,1))) = Complex.I := by
  rw [directional_X]
  simp [coordinateEval]

end Directional

end AnisotropicBarriers
