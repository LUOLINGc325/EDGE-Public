import MatrixDiscrepancyGradientRangeUnderContractions
import MatrixDiscrepancyPositivePseudoinverseAndRange
import MatrixDiscrepancyPerfectExteriorCoefficientPairing
import MatrixDiscrepancyFirstWedgeDerivativeIdentity
import MatrixDiscrepancySecondWedgeDerivativeIdentity

open Matrix
open scoped BigOperators ComplexOrder

namespace AnisotropicBarriers

noncomputable section

private theorem primitive_gradient_directional {d : ℕ}
    (X M : Matrix (Fin d) (Fin d) ℂ) (p : CoordinatePolynomial (Fin d)) :
    matrixGradientDirectional X M p = matrixGradient X (directional M p) := by
  apply Matrix.ext
  intro i j
  change coordinateEval X (directional M (MvPolynomial.pderiv (j,i) p)) =
    coordinateEval X (MvPolynomial.pderiv (j,i) (directional M p))
  congr 1
  simp only [directional,map_sum,MvPolynomial.pderiv_C_mul]
  apply Finset.sum_congr rfl
  intro a _
  rw [MvPolynomial.pderiv_comm]

private theorem primitive_vector_eq {d : ℕ}
    (T : List (Matrix (Fin d) (Fin d) ℂ)) (X : Matrix (Fin d) (Fin d) ℂ)
    (M : Fin d → Matrix (Fin d) (Fin d) ℂ) :
    formSecondVector T X M = matrixGradientContraction X (iteratedDirectional T coordinateDeterminant) M := by
  funext i
  rw [formSecondVector_apply]
  simp only [matrixGradientContraction,primitive_gradient_directional]

private theorem primitive_even_commute {d r p q : ℕ} {A B : FormAlgebra d}
    (ha : A ∈ forms d r r) (hb : B ∈ forms d p q) : Commute A B := by
  have he : Even ((p+q)*(r+r)) := ⟨(p+q)*r,by ring⟩
  show A*B = B*A
  exact by
    simpa only [he.neg_one_pow,one_smul] using forms_graded_comm ha hb

private theorem primitive_power_mem {d : ℕ} (X : Matrix (Fin d) (Fin d) ℂ) (n : ℕ) :
    matrixForm X ^ n ∈ forms d n n := by
  simpa [wedgePrefix] using wedgePrefix_mem (List.replicate n X)

private theorem primitive_gradient_closed {d : ℕ}
    (C : coneModel (Fin d)) (T : List (Matrix (Fin d) (Fin d) ℂ))
    (hT : ∀ A ∈ T, A.PosSemidef) (hC : C.polynomial = iteratedDirectional T coordinateDeterminant)
    (he : C.direction = determinantDirection) :
    ∀ Z : matrixModel (Fin d), Z.val.PosSemidef → Z ∈ hyperbolicClosedCone C := by
  have hD : determinantPolynomial (ι := Fin d) = coordinateDeterminant := rfl
  rcases (gardDerivative (ι := Fin d)).2 T hT with hz | ⟨D,hDp,_,hDe,_,hcl,_,_⟩
  · rw [hD, ← hC] at hz
    have hpos := C.direction_positive
    simp [hz] at hpos
  have hCone : hyperbolicOpenCone C = hyperbolicOpenCone D := by
    ext X
    simp only [mem_hyperbolicOpenCone_iff,hC,hDp,hD,he,hDe]
  intro Z hZ
  change Z ∈ closure (hyperbolicOpenCone C)
  rw [hCone]
  exact hcl Z hZ

private theorem primitive_alpha_mem {d : ℕ} (c : Fin d → ℂ) :
    formAlpha c ∈ forms d 1 0 := by
  unfold formAlpha
  exact Submodule.sum_mem _ fun i _ => Submodule.smul_mem _ _ (dz_mem_forms i)

private theorem primitive_factorial_cancel (n : ℕ) :
    ((n+2).factorial : ℂ) * ((n+2 : ℕ) : ℂ)⁻¹ = ((n+1).factorial : ℂ) := by
  have hn : ((n+2 : ℕ) : ℂ) ≠ 0 := Nat.cast_ne_zero.mpr (by omega)
  rw [Nat.factorial_succ (n+1), Nat.cast_mul, mul_comm (((n+2 : ℕ) : ℂ)),
    mul_assoc, mul_inv_cancel₀ hn, mul_one]

private theorem primitive_dot_factor {d n : ℕ} (z u v : Fin d → ℂ)
    (hu : u = ((n+2 : ℕ) : ℂ)⁻¹ • v) :
    ((n+1).factorial : ℂ) * (star z ⬝ᵥ v) = ((n+2).factorial : ℂ) * (star z ⬝ᵥ u) := by
  rw [hu, dotProduct_smul, smul_eq_mul, ← mul_assoc, primitive_factorial_cancel]

private theorem primitive_strip_i {d : ℕ} (x y P Q : FormAlgebra d)
    (h : formTopCoefficient d ((Complex.I • x)*P) = formTopCoefficient d ((Complex.I • y)*Q)) :
    formTopCoefficient d (x*P) = formTopCoefficient d (y*Q) := by
  apply mul_left_cancel₀ Complex.I_ne_zero
  simpa only [smul_mul_assoc, map_smul, smul_eq_mul] using h

private theorem primitive_pair_equal {d n : ℕ} (T : List (Matrix (Fin d) (Fin d) ℂ))
    (hD : T.length+(n+3)=d) (X : Matrix (Fin d) (Fin d) ℂ)
    (M : Fin d → Matrix (Fin d) (Fin d) ℂ) (c z : Fin d → ℂ)
    (hc : matrixGradient X (iteratedDirectional T coordinateDeterminant) *ᵥ c =
      ((n+2 : ℕ) : ℂ)⁻¹ • formSecondVector T X M) :
    formTopCoefficient d ((formBeta M * formConj d (formAlpha z)) * (wedgePrefix T * matrixForm X ^ (n+1))) =
    formTopCoefficient d ((formAlpha c * formConj d (formAlpha z)) * (wedgePrefix T * matrixForm X ^ (n+2))) := by
  apply primitive_strip_i
  exact (formSecond T (n := n+1) (by omega) X M z).trans
    ((primitive_dot_factor z _ _ hc).trans (formFirst T (n := n+2) (by omega) X c z).symm)

private theorem primitive_shuffle {R : Type*} [Ring R] (B A a y S : R) (n : ℕ)
    (hPy : Commute (S * A^(n+1)) y) (hAa : Commute A (a*y)) (hAS : Commute A S) :
    (B - A*a) * (S*A^n) * A * y =
      (B*y) * (S*A^(n+1)) - (a*y) * (S*A^(n+2)) := by
  have hcross : (A*a)*y*(S*A^(n+1)) = (a*y)*(S*A^(n+2)) := by
    rw [mul_assoc A a y, hAa.eq, mul_assoc (a*y), ← mul_assoc A S, hAS.eq, mul_assoc S, ← pow_succ']
  rw [mul_assoc (B-A*a) (S*A^n) A, mul_assoc S (A^n) A, ← pow_succ,
    mul_assoc (B-A*a), hPy.eq, ← mul_assoc (B-A*a), sub_mul, sub_mul, hcross]

private theorem primitive_gamma_mem {d : ℕ} {B A a : FormAlgebra d}
    (hB : B ∈ forms d 2 1) (hA : A ∈ forms d 1 1) (ha : a ∈ forms d 1 0) :
    B - A*a ∈ forms d 2 1 := by
  have hprod := wedge_mem_forms (d := d) (p := 1) (q := 1) (r := 1) (s := 0) hA ha
  norm_num only [Nat.reduceAdd] at hprod
  exact (forms d 2 1).sub_mem hB hprod

private theorem primitive_product_mem {d n l : ℕ} {g S A : FormAlgebra d}
    (hD : l+(n+3)=d) (hg : g ∈ forms d 2 1) (hS : S ∈ forms d l l)
    (hAn : A^n ∈ forms d n n) (hA : A ∈ forms d 1 1) :
    g * (S * A^n) * A ∈ forms d d (d-1) := by
  have hs := wedge_mem_forms (wedge_mem_forms hg (wedge_mem_forms hS hAn)) hA
  rwa [show 2+(l+n)+1=d by omega, show 1+(l+n)+1=d-1 by omega] at hs

private theorem primitive_test_vanish {d n l : ℕ} (B A a y S : FormAlgebra d)
    (hA : A ∈ forms d 1 1) (ha : a ∈ forms d 1 0) (hy : y ∈ forms d 0 1)
    (hS : S ∈ forms d l l) (hAn : A^(n+1) ∈ forms d (n+1) (n+1))
    (heq : formTopCoefficient d ((B*y)*(S*A^(n+1))) = formTopCoefficient d ((a*y)*(S*A^(n+2)))) :
    formTopCoefficient d ((B-A*a)*(S*A^n)*A*y) = 0 := by
  have hPy := primitive_even_commute (wedge_mem_forms hS hAn) hy
  have hAy := primitive_even_commute hA (wedge_mem_forms ha hy)
  rw [primitive_shuffle B A a y S n hPy hAy (primitive_even_commute hA hS), map_sub, heq, sub_self]

private theorem primitive_dual {d : ℕ} {x : FormAlgebra d} (hd : 0 < d)
    (hx : x ∈ forms d d (d-1)) (ht : ∀ z : Fin d → ℂ,
      formTopCoefficient d (x * formConj d (formAlpha z)) = 0) : x = 0 := by
  apply (formDual hd hx).mpr
  intro y hy
  obtain ⟨z,rfl⟩ := formAlpha_conj_surjective hy
  exact ht z

private theorem primitive_zero_of_gradient {d n : ℕ} (T : List (Matrix (Fin d) (Fin d) ℂ))
    (hD : T.length+(n+3)=d) (X : Matrix (Fin d) (Fin d) ℂ)
    (M : Fin d → Matrix (Fin d) (Fin d) ℂ) (c : Fin d → ℂ)
    (hc : matrixGradient X (iteratedDirectional T coordinateDeterminant) *ᵥ c =
      (((n+2:ℕ):ℂ)⁻¹) • formSecondVector T X M) :
    let γ := formBeta M - matrixForm X * formAlpha c
    γ ∈ forms d 2 1 ∧ γ * (wedgePrefix T * matrixForm X ^ n) * matrixForm X = 0 := by
  let A := matrixForm X
  let Θ := wedgePrefix T
  let γ := formBeta M - A * formAlpha c
  have hA : A ∈ forms d 1 1 := matrixForm_mem_forms X
  have hΘ : Θ ∈ forms d T.length T.length := wedgePrefix_mem T
  have hα := primitive_alpha_mem c
  have hγ : γ ∈ forms d 2 1 := primitive_gamma_mem (formBeta_mem M) hA hα
  refine ⟨hγ, primitive_dual (by omega) (primitive_product_mem hD hγ hΘ (primitive_power_mem X n) hA) ?_⟩
  intro z
  exact primitive_test_vanish (formBeta M) A (formAlpha c) (formConj d (formAlpha z)) Θ hA hα
    (formAlpha_conj_mem z) hΘ (primitive_power_mem X (n+1)) (primitive_pair_equal T hD X M c z hc)

/-- The correction by the pseudoinverse makes the actual mixed exterior product primitive. -/
theorem primitiveSubtract {d n : ℕ} (T : List (Matrix (Fin d) (Fin d) ℂ))
    (hD : T.length+(n+3)=d) (hT : ∀ A ∈ T, A.PosSemidef)
    (C : coneModel (Fin d)) (hC : C.polynomial = iteratedDirectional T coordinateDeterminant)
    (he : C.direction = determinantDirection) (X : matrixModel (Fin d))
    (hX : X ∈ hyperbolicOpenCone C) (M : Fin d → Matrix (Fin d) (Fin d) ℂ) :
    let H : matrixModel (Fin d) :=
      ⟨matrixGradient X.val C.polynomial,matrixGradient_isHermitian X C.polynomial C.realRestriction⟩
    let v := formSecondVector T X.val M
    let c : Fin d → ℂ := (((n+2:ℕ):ℂ)⁻¹) • (mpInverse H *ᵥ v)
    let γ := formBeta M - matrixForm X.val * formAlpha c
    γ ∈ forms d 2 1 ∧
      γ * (wedgePrefix T * matrixForm X.val ^ n) * matrixForm X.val = 0 := by
  dsimp only
  let H : matrixModel (Fin d) :=
    ⟨matrixGradient X.val C.polynomial,matrixGradient_isHermitian X C.polynomial C.realRestriction⟩
  let v := formSecondVector T X.val M
  let c : Fin d → ℂ := (((n+2:ℕ):ℂ)⁻¹) • (mpInverse H *ᵥ v)
  have hrange := (gradientRange C (primitive_gradient_closed C T hT hC he) X hX M).2
  have hv : v = matrixGradientContraction X.val C.polynomial M := by
    rw [hC]
    exact primitive_vector_eq T X.val M
  have hfix : H.val *ᵥ (mpInverse H *ᵥ v) = v := by
    apply mpInverse_range
    rw [hv]
    exact LinearMap.mem_range.mp hrange
  have hc : H.val *ᵥ c = (((n+2:ℕ):ℂ)⁻¹) • v := by
    rw [show c = (((n+2:ℕ):ℂ)⁻¹) • (mpInverse H *ᵥ v) from rfl, Matrix.mulVec_smul, hfix]
  apply primitive_zero_of_gradient T hD X.val M c
  rw [← hC]
  exact hc

/-- A degree-three mixed determinant with a genuine singular gradient. The correction works
at the identity for every complex test family. -/
theorem primitiveSubtract_singular_witness :
    let T : List (Matrix (Fin 4) (Fin 4) ℂ) := [Matrix.single 0 0 1]
    let X : matrixModel (Fin 4) := determinantDirection
    ∃ C : coneModel (Fin 4),
      C.polynomial = iteratedDirectional T coordinateDeterminant ∧
      C.degree = 3 ∧ X ∈ hyperbolicOpenCone C ∧
      (Pi.single 0 1 : Fin 4 → ℂ) ≠ 0 ∧
      matrixGradient X.val C.polynomial *ᵥ Pi.single 0 1 = 0 ∧
      ∀ M : Fin 4 → Matrix (Fin 4) (Fin 4) ℂ,
        let H : matrixModel (Fin 4) :=
          ⟨matrixGradient X.val C.polynomial,matrixGradient_isHermitian X C.polynomial C.realRestriction⟩
        let c : Fin 4 → ℂ := (2:ℂ)⁻¹ • (mpInverse H *ᵥ formSecondVector T X.val M)
        let γ := formBeta M - matrixForm X.val * formAlpha c
        γ ∈ forms 4 2 1 ∧ γ * wedgePrefix T * matrixForm X.val = 0 := by
  dsimp only
  let T : List (Matrix (Fin 4) (Fin 4) ℂ) := [Matrix.single 0 0 1]
  let X : matrixModel (Fin 4) := determinantDirection
  obtain ⟨D,hp,hd,hx,hne,hk,_⟩ := gradientRange_singular_witness
  let C := gardReorient D X hx
  have hC : C.polynomial = iteratedDirectional T coordinateDeterminant := hp
  have hcx : X ∈ hyperbolicOpenCone C := gardDirection_mem C
  have hT : ∀ A ∈ T, A.PosSemidef := by
    intro A hA
    have he : A = Matrix.single (0 : Fin 4) 0 1 := by simpa [T] using hA
    rw [he, ← Matrix.diagonal_single]
    apply Matrix.PosSemidef.diagonal
    intro i
    by_cases hi : i = 0 <;> simp [hi]
  refine ⟨C,hC,hd,hcx,hne,hk,fun M => ?_⟩
  have h := primitiveSubtract (n := 0) T (by decide) hT C hC rfl X hcx M
  simpa [pow_zero,mul_one] using h

end
end AnisotropicBarriers
