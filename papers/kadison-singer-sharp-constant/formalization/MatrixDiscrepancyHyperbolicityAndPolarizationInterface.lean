import MatrixDiscrepancyExactPolynomialDirections
import Mathlib.RingTheory.MvPolynomial.Homogeneous
import Mathlib.Algebra.Polynomial.Splits
import Mathlib.LinearAlgebra.Matrix.Determinant.Basic

open scoped BigOperators
open Matrix

namespace AnisotropicBarriers

noncomputable section

variable {ι : Type*} [Fintype ι]

/-- A coordinate polynomial is real on the Hermitian space if its restriction
takes values fixed by complex conjugation. -/
def RealOnHermitian (h : CoordinatePolynomial ι) : Prop :=
  ∀ A : matrixModel ι, star (coordinateEval A.val h) = coordinateEval A.val h

theorem coordinateLine_conj_fixed (h : CoordinatePolynomial ι)
    (hx : RealOnHermitian h) (A E : matrixModel ι) :
    (coordinateLine A.val E.val h).map (starRingEnd ℂ) =
      coordinateLine A.val E.val h := by
  apply Polynomial.eq_of_infinite_eval_eq
  refine (Set.infinite_range_of_injective Complex.ofReal_injective).mono ?_
  rintro _ ⟨t, rfl⟩
  change ((coordinateLine A.val E.val h).map (starRingEnd ℂ)).eval (t : ℂ) =
    (coordinateLine A.val E.val h).eval (t : ℂ)
  rw [← Complex.conj_ofReal t, Polynomial.eval_map_apply, Complex.conj_ofReal, coordinateLine_eval]
  have hB : (A.val + (t : ℂ) • E.val).IsHermitian :=
    A.property.add (E.property.smul (by simp [IsSelfAdjoint, Complex.star_def]))
  exact hx ⟨_, hB⟩

/-- The one-variable polynomial with real coefficients of the Hermitian affine line. -/
def realCoordinateLine (h : CoordinatePolynomial ι) (A E : matrixModel ι) :
    Polynomial ℝ :=
  Polynomial.ofFinsupp
    ⟨Finsupp.mapRange Complex.re (by simp) (coordinateLine A.val E.val h).toFinsupp.coeff⟩

theorem realCoordinateLine_coeff (h : CoordinatePolynomial ι) (A E : matrixModel ι) (n : ℕ) :
    (realCoordinateLine h A E).coeff n = ((coordinateLine A.val E.val h).coeff n).re := by
  rfl

theorem realCoordinateLine_complexification (h : CoordinatePolynomial ι)
    (hx : RealOnHermitian h) (A E : matrixModel ι) :
    (realCoordinateLine h A E).map Complex.ofRealHom = coordinateLine A.val E.val h := by
  ext n
  rw [Polynomial.coeff_map, realCoordinateLine_coeff]
  have hc := congrArg (fun p : Polynomial ℂ => p.coeff n) (coordinateLine_conj_fixed h hx A E)
  simp only [Polynomial.coeff_map] at hc
  have him := Complex.conj_eq_iff_im.mp hc
  apply Complex.ext
  · simp
  · simp [him]

theorem realCoordinateLine_coeff_one (h : CoordinatePolynomial ι) (A E : matrixModel ι) :
    (realCoordinateLine h A E).coeff 1 =
      (coordinateEval A.val (directional E.val h)).re := by
  rw [realCoordinateLine_coeff, directional_coeff_one]

/-- Homogeneous hyperbolicity on the real Hermitian space, including degree zero. -/
structure coneModel (ι : Type*) [Fintype ι] where
  polynomial : CoordinatePolynomial ι
  degree : ℕ
  direction : matrixModel ι
  realRestriction : RealOnHermitian polynomial
  homogeneous : polynomial.IsHomogeneous degree
  direction_positive : 0 < (coordinateEval direction.val polynomial).re
  line_splits : ∀ A : matrixModel ι, (realCoordinateLine polynomial A direction).Splits

/-- With the line A+tE, generalized roots are the negatives of its roots in t. -/
def generalizedRoots (h : coneModel ι) (A : matrixModel ι) : Multiset ℝ :=
  (realCoordinateLine h.polynomial A h.direction).roots.map Neg.neg

def hyperbolicOpenCone (h : coneModel ι) : Set (matrixModel ι) :=
  { A | ∀ r ∈ generalizedRoots h A, 0 < r }

def hyperbolicClosedCone (h : coneModel ι) : Set (matrixModel ι) :=
  closure (hyperbolicOpenCone h)

theorem mem_hyperbolicOpenCone_iff (h : coneModel ι) (A : matrixModel ι) :
    A ∈ hyperbolicOpenCone h ↔
      ∀ t ∈ (realCoordinateLine h.polynomial A h.direction).roots, t < 0 := by
  constructor
  · intro ha t ht
    have hr := ha (-t) (Multiset.mem_map.mpr ⟨t, ht, rfl⟩)
    exact neg_pos.mp hr
  · intro ha r hr
    obtain ⟨t, ht, rfl⟩ := Multiset.mem_map.mp hr
    exact neg_pos.mpr (ha t ht)

/-- Substitution of a linear combination of the D arguments into h. -/
def mixedPolarizationPolynomial (h : CoordinatePolynomial ι) {D : ℕ}
    (v : Fin D → matrixModel ι) : MvPolynomial (Fin D) ℂ :=
  MvPolynomial.eval₂ MvPolynomial.C
    (fun ij => ∑ j, MvPolynomial.C ((v j).val ij.1 ij.2) * MvPolynomial.X j) h

/-- The exponent vector for the coefficient of the product of all D variables. -/
def completeMixedIndex (D : ℕ) : Fin D →₀ ℕ :=
  Finsupp.equivFunOnFinite.symm (fun _ => 1)

/-- The real symmetric complete polarization, normalized by D!. -/
def mixedPolarization (h : CoordinatePolynomial ι) {D : ℕ}
    (v : Fin D → matrixModel ι) : ℝ :=
  ((mixedPolarizationPolynomial h v).coeff (completeMixedIndex D)).re / (Nat.factorial D : ℝ)

theorem mixedPolarization_scale (h : CoordinatePolynomial ι) {D : ℕ}
    (v : Fin D → matrixModel ι) :
    mixedPolarization h v * (Nat.factorial D : ℝ) =
      ((mixedPolarizationPolynomial h v).coeff (completeMixedIndex D)).re := by
  unfold mixedPolarization
  apply div_mul_cancel₀
  exact_mod_cast Nat.factorial_ne_zero D

theorem mixedPolarizationPolynomial_rename (h : CoordinatePolynomial ι) {D : ℕ}
    (v : Fin D → matrixModel ι) (e : Equiv.Perm (Fin D)) :
    MvPolynomial.rename e (mixedPolarizationPolynomial h (v ∘ e)) =
      mixedPolarizationPolynomial h v := by
  unfold mixedPolarizationPolynomial
  change (MvPolynomial.rename e).toRingHom (MvPolynomial.eval₂ MvPolynomial.C _ h) = _
  rw [MvPolynomial.eval₂_comp_left]
  have hC : (MvPolynomial.rename (R := ℂ) e).toRingHom.comp MvPolynomial.C = MvPolynomial.C := by
    ext c
    simp
  rw [hC]
  apply congrArg (fun a => MvPolynomial.eval₂ MvPolynomial.C a h)
  funext ij
  simp only [Function.comp_apply, map_sum, map_mul]
  change (∑ j, (MvPolynomial.rename e) (MvPolynomial.C ((v (e j)).val ij.1 ij.2)) *
    (MvPolynomial.rename e) (MvPolynomial.X j)) = _
  simp only [MvPolynomial.rename_C, MvPolynomial.rename_X]
  exact Equiv.sum_comp e fun i => MvPolynomial.C ((v i).val ij.1 ij.2) * MvPolynomial.X i

theorem completeMixedIndex_rename {D : ℕ} (e : Equiv.Perm (Fin D)) :
    (completeMixedIndex D).mapDomain e = completeMixedIndex D := by
  ext j
  obtain ⟨i, rfl⟩ := e.surjective j
  rw [Finsupp.mapDomain_apply_of_injective e.injective]
  simp [completeMixedIndex]

theorem mixedPolarization_symmetric (h : CoordinatePolynomial ι) {D : ℕ}
    (v : Fin D → matrixModel ι) (e : Equiv.Perm (Fin D)) :
    mixedPolarization h (v ∘ e) = mixedPolarization h v := by
  have hc := MvPolynomial.coeff_rename_mapDomain e e.injective
    (mixedPolarizationPolynomial h (v ∘ e)) (completeMixedIndex D)
  rw [completeMixedIndex_rename, mixedPolarizationPolynomial_rename] at hc
  simp only [mixedPolarization, hc]

theorem realCoordinateLine_C (A E : matrixModel ι) (c : ℝ) :
    realCoordinateLine (MvPolynomial.C (c : ℂ)) A E = Polynomial.C c := by
  ext n
  simp only [realCoordinateLine_coeff, coordinateLine, MvPolynomial.eval₂Hom_C,
    Polynomial.coeff_C]
  split_ifs <;> simp

/-- The positive constant has the full space as its cone and its closure. -/
def positiveConstantCone (E : matrixModel ι) (c : ℝ) (hc : 0 < c) : coneModel ι where
  polynomial := MvPolynomial.C (c : ℂ)
  degree := 0
  direction := E
  realRestriction := fun _ => by simp [coordinateEval, Complex.star_def]
  homogeneous := MvPolynomial.isHomogeneous_C _ _
  direction_positive := by simpa [coordinateEval] using hc
  line_splits := fun A => by rw [realCoordinateLine_C]; exact Polynomial.Splits.C c

theorem positiveConstant_openCone (E : matrixModel ι) (c : ℝ) (hc : 0 < c) :
    hyperbolicOpenCone (positiveConstantCone E c hc) = Set.univ := by
  ext A
  simp [hyperbolicOpenCone, generalizedRoots, positiveConstantCone, realCoordinateLine_C]

theorem positiveConstant_closedCone (E : matrixModel ι) (c : ℝ) (hc : 0 < c) :
    hyperbolicClosedCone (positiveConstantCone E c hc) = Set.univ := by
  rw [hyperbolicClosedCone, positiveConstant_openCone, closure_univ]


/-- The identity is the direction of the determinant specialization. -/
def determinantDirection [DecidableEq ι] : matrixModel ι :=
  ⟨1, Matrix.isHermitian_one⟩

/-- The determinant restricted to the diagonal coordinates. -/
def diagonalCoordinateDeterminant : CoordinatePolynomial ι :=
  ∏ i : ι, MvPolynomial.X (i,i)

theorem diagonalCoordinateDeterminant_eval_diagonal [DecidableEq ι] (v : ι → ℂ) :
    coordinateEval (Matrix.diagonal v) diagonalCoordinateDeterminant = (Matrix.diagonal v).det := by
  simp [coordinateEval, diagonalCoordinateDeterminant, Matrix.det_diagonal]

private theorem diagonalEntry_real (A : matrixModel ι) (i : ι) :
    ((A.val i i).re : ℂ) = A.val i i := by
  have him : (A.val i i).im = 0 := Complex.conj_eq_iff_im.mp (A.property.apply i i)
  apply Complex.ext
  · simp
  · simp [him]

theorem diagonalCoordinateDeterminant_real :
    RealOnHermitian (diagonalCoordinateDeterminant (ι := ι)) := by
  intro A
  simp [diagonalCoordinateDeterminant, coordinateEval, Complex.star_def, A.property.apply]

theorem realCoordinateLine_diagonal [DecidableEq ι] (A : matrixModel ι) :
    realCoordinateLine diagonalCoordinateDeterminant A determinantDirection =
      ∏ i : ι, (Polynomial.C (A.val i i).re + Polynomial.X) := by
  apply Polynomial.map_injective Complex.ofRealHom Complex.ofReal_injective
  rw [realCoordinateLine_complexification _ diagonalCoordinateDeterminant_real]
  simp [diagonalCoordinateDeterminant, coordinateLine, determinantDirection,
    Polynomial.map_prod, diagonalEntry_real]

/-- On the diagonal, the generalized roots are represented by the actual
factors t + A_ii in the identity direction. -/
def diagonalDeterminantCone [DecidableEq ι] : coneModel ι where
  polynomial := diagonalCoordinateDeterminant
  degree := Fintype.card ι
  direction := determinantDirection
  realRestriction := diagonalCoordinateDeterminant_real
  homogeneous := by
    simpa [diagonalCoordinateDeterminant] using
      (MvPolynomial.IsHomogeneous.prod (Finset.univ : Finset ι)
        (fun i => (MvPolynomial.X (i,i) : CoordinatePolynomial ι)) (fun _ => 1)
        (fun i _ => MvPolynomial.isHomogeneous_X ℂ (i,i)))
  direction_positive := by
    simp [determinantDirection, diagonalCoordinateDeterminant, coordinateEval]
  line_splits := fun A => by
    rw [realCoordinateLine_diagonal]
    apply Polynomial.Splits.prod
    intro i _
    simpa [add_comm] using Polynomial.Splits.X_add_C ((A.val i i).re)

end

end AnisotropicBarriers
