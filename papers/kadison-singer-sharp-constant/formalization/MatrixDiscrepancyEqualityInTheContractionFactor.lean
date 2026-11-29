import MatrixDiscrepancySharpFormContractionBound
import MatrixDiscrepancyExactPolynomialDirections
import MatrixDiscrepancySchurDerivativeOperatorInterface
import Mathlib.RingTheory.MvPolynomial.EulerIdentity

open Matrix
open scoped BigOperators ComplexOrder
namespace AnisotropicBarriers
noncomputable section

def ContractionSharpStatement : Prop :=
  ∀ {d n : ℕ} (T : List (Matrix (Fin d) (Fin d) ℂ)) (hD : T.length+(n+3)=d)
    (hT : ∀ A∈T, A.PosSemidef)
    (C : coneModel (Fin d)) (hC : C.polynomial=iteratedDirectional T coordinateDeterminant)
    (he : C.direction=determinantDirection) (X : matrixModel (Fin d))
    (hX : X∈hyperbolicOpenCone C),
    let H : matrixModel (Fin d) :=
      ⟨matrixGradient X.val C.polynomial,matrixGradient_isHermitian X C.polynomial C.realRestriction⟩
    ∃ z : Fin d → ℂ,
      let M : Fin d → Matrix (Fin d) (Fin d) ℂ := fun b => z b • X.val
      let v := formSecondVector T X.val M
      let s := formThirdScalar T X.val M
      0 < (star z ⬝ᵥ H.val *ᵥ z).re ∧
      v = (n+2:ℂ) • (H.val *ᵥ z) ∧
      s = ((n+2:ℂ)*(n+1:ℂ)) * (star z ⬝ᵥ H.val *ᵥ z) ∧
      0 < (star v ⬝ᵥ mpInverse H *ᵥ v).re ∧
      s.re = (n+1:ℝ)/(n+2:ℝ) * (star v ⬝ᵥ mpInverse H *ᵥ v).re

private theorem radialEuler {ι : Type*} [Fintype ι] (X : Matrix ι ι ℂ) {k : ℕ}
    {p : MvPolynomial (ι × ι) ℂ} (hp : p.IsHomogeneous k) :
    coordinateEval X (directional X p) = (k : ℂ) * coordinateEval X p := by
  have h := congrArg (coordinateEval X) hp.sum_X_mul_pderiv
  simpa [directional, map_sum, map_mul, map_nsmul, nsmul_eq_mul, coordinateEval] using h

/-- Homogeneity drops by one under a constant directional derivative. -/
private theorem radialDirectionHomogeneous {d k : ℕ} (X : Matrix (Fin d) (Fin d) ℂ)
    (p : CoordinatePolynomial (Fin d)) (hp : p.IsHomogeneous (k+1)) :
    (directional X p).IsHomogeneous k := by
  unfold directional
  apply MvPolynomial.IsHomogeneous.sum
  intro ij _
  simpa using (hp.pderiv (i := ij)).C_mul (X ij.1 ij.2)

private theorem radialEvaluateTwice {d k : ℕ} (X : Matrix (Fin d) (Fin d) ℂ)
    (p : CoordinatePolynomial (Fin d)) (hp : p.IsHomogeneous (k+1)) :
    coordinateEval X (directional X (directional X p)) =
      ((k : ℂ)*(k+1:ℂ)) * coordinateEval X p := by
  rw [radialEuler X (radialDirectionHomogeneous X p hp), radialEuler X hp]
  push_cast
  ring

private theorem radialVector {d n : ℕ} (T : List (Matrix (Fin d) (Fin d) ℂ))
    (hD : T.length+(n+3)=d) (X : Matrix (Fin d) (Fin d) ℂ) (z : Fin d → ℂ) :
    formSecondVector T X (fun b => z b • X) =
      (n+2:ℂ) • (matrixGradient X (iteratedDirectional T coordinateDeterminant) *ᵥ z) := by
  let p := iteratedDirectional T coordinateDeterminant
  have hp : p.IsHomogeneous ((n+2)+1) := formMixedDeterminant_homogeneous T hD
  funext a
  rw [formSecondVector_apply]
  change (∑ b, coordinateEval X (MvPolynomial.pderiv (b,a) (directional (z b • X) p))) =
    (n+2:ℂ) * ∑ b, matrixGradient X p a b * z b
  rw [Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro b _
  rw [pderiv_directional_comm, directional_smul_direction, map_mul]
  have hh := radialEuler X (hp.pderiv (i := (b,a)))
  rw [show coordinateEval X (MvPolynomial.C (z b)) = z b by simp [coordinateEval], hh]
  simp only [Nat.add_sub_cancel, matrixGradient, Nat.cast_add, Nat.cast_ofNat]
  ring

private theorem radialScalar {d n : ℕ} (T : List (Matrix (Fin d) (Fin d) ℂ))
    (hD : T.length+(n+3)=d) (X : matrixModel (Fin d)) (z : Fin d → ℂ) :
    formThirdScalar T X.val (fun b => z b • X.val) = ((n+2:ℂ)*(n+1:ℂ)) *
      (star z ⬝ᵥ matrixGradient X.val (iteratedDirectional T coordinateDeterminant) *ᵥ z) := by
  let p := iteratedDirectional T coordinateDeterminant
  have hp : p.IsHomogeneous (((n+1)+1)+1) := formMixedDeterminant_homogeneous T hD
  unfold formThirdScalar
  change (∑ a, ∑ b, coordinateEval X.val (MvPolynomial.pderiv (b,a)
    (directional (z b • X.val) (directional (z a • X.val)ᴴ p)))) = _
  simp only [dotProduct, Matrix.mulVec, Matrix.conjTranspose_smul, X.property.eq]
  rw [Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro a _
  rw [Finset.mul_sum, Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro b _
  rw [pderiv_directional_comm, pderiv_directional_comm, directional_smul_direction,
    directional_smul_direction, directional_C_mul, map_mul, map_mul]
  have hh := radialEvaluateTwice (k := n+1) X.val (MvPolynomial.pderiv (b,a) p)
    (by simpa using (hp.pderiv (i := (b,a))))
  rw [hh]
  simp only [coordinateEval, MvPolynomial.eval_C, matrixGradient, Pi.star_apply,
    Nat.cast_add, Nat.cast_one, Nat.cast_ofNat]
  ring

private theorem positiveGradientDirection {d : ℕ} (H : matrixModel (Fin d))
    (hH : H.val.PosSemidef) (hne : H.val ≠ 0) :
    ∃ z : Fin d → ℂ, 0 < (star z ⬝ᵥ H.val *ᵥ z).re := by
  by_contra! h
  apply hne
  ext i j
  let z : Fin d → ℂ := Pi.single j 1
  have ha := Complex.nonneg_iff.mp (hH.dotProduct_mulVec_nonneg z)
  have hz : star z ⬝ᵥ H.val *ᵥ z = 0 := by
    apply Complex.ext
    · simpa using le_antisymm (h z) ha.1
    · simpa using ha.2.symm
  have hw := congrFun (hH.dotProduct_mulVec_zero_iff.mp hz) i
  simpa [z, Matrix.mulVec_single_one] using hw

/-- Radial directions attain the contraction factor with strictly positive energy. -/
theorem contractionSharp : ContractionSharpStatement := by
  intro d n T hD hT C hC he X hX
  dsimp only
  let H : matrixModel (Fin d) :=
    ⟨matrixGradient X.val C.polynomial,matrixGradient_isHermitian X C.polynomial C.realRestriction⟩
  have hH := (contraction T hD hT C hC he X hX (fun _ => 0)).1
  change H.val.PosSemidef at hH
  have hpos := gardOpen_positive C X hX
  have hp : C.polynomial.IsHomogeneous (n+3) :=
    hC ▸ formMixedDeterminant_homogeneous T hD
  have heul := radialEuler X.val hp
  have hne : H.val ≠ 0 := by
    intro hz
    rw [directional_trace] at heul
    change Matrix.trace (H.val * X.val) = _ at heul
    rw [hz, Matrix.zero_mul, Matrix.trace_zero] at heul
    have hr := congrArg Complex.re heul
    simp only [Complex.zero_re, ← Complex.ofReal_natCast, Complex.mul_re, Complex.ofReal_re,
      Complex.ofReal_im, zero_mul, sub_zero] at hr
    have hDpos : (0 : ℝ) < ((n+3 : ℕ) : ℝ) := by positivity
    exact (mul_pos hDpos hpos).ne' hr.symm
  obtain ⟨z,hz⟩ := positiveGradientDirection H hH hne
  let M : Fin d → Matrix (Fin d) (Fin d) ℂ := fun b => z b • X.val
  let v := formSecondVector T X.val M
  let s := formThirdScalar T X.val M
  let E := star z ⬝ᵥ H.val *ᵥ z
  have hv : v = (n+2:ℂ) • (H.val *ᵥ z) := by
    change formSecondVector T X.val M = (n+2:ℂ) • (matrixGradient X.val C.polynomial *ᵥ z)
    rw [hC]
    exact radialVector T hD X.val z
  have hs : s = ((n+2:ℂ)*(n+1:ℂ)) * E := by
    change formThirdScalar T X.val M = _ * (star z ⬝ᵥ matrixGradient X.val C.polynomial *ᵥ z)
    rw [hC]
    exact radialScalar T hD X z
  have heq : ∀ x : Fin d → ℂ,
      star (H.val *ᵥ x) ⬝ᵥ mpInverse H *ᵥ (H.val *ᵥ x) = star x ⬝ᵥ H.val *ᵥ x := by
    intro x
    rw [Matrix.star_mulVec, ← dotProduct_mulVec, H.property.eq, mpInverse_range H _ ⟨x,rfl⟩]
  have hec : (n+2:ℂ) = ((n+2:ℝ):ℂ) := by push_cast; rfl
  have hec' : (n+1:ℂ) = ((n+1:ℝ):ℂ) := by push_cast; rfl
  have henergy : star v ⬝ᵥ mpInverse H *ᵥ v = ((n+2:ℂ)^2)*E := by
    rw [hv, star_smul, Matrix.mulVec_smul, dotProduct_smul, smul_dotProduct, heq, hec]
    simp only [Complex.star_def, Complex.conj_ofReal, smul_eq_mul, E]
    ring
  have henergyRe : (star v ⬝ᵥ mpInverse H *ᵥ v).re = (n+2:ℝ)^2*E.re := by
    rw [henergy, hec, ← Complex.ofReal_pow]
    simp only [Complex.mul_re, Complex.ofReal_re, Complex.ofReal_im, zero_mul, sub_zero]
  have hsr : s.re = (n+2:ℝ)*(n+1:ℝ)*E.re := by
    rw [hs, hec, hec', ← Complex.ofReal_mul]
    simp [Complex.mul_re]
  refine ⟨z,hz,hv,hs, ?_, ?_⟩
  · change 0 < (star v ⬝ᵥ mpInverse H *ᵥ v).re
    rw [henergyRe]
    exact mul_pos (by positivity) hz
  · change s.re = _ * (star v ⬝ᵥ mpInverse H *ᵥ v).re
    rw [hsr,henergyRe]
    have hn : (n+2:ℝ) ≠ 0 := by positivity
    field_simp

/-- The determinant itself attains the constant in dimension three. -/
theorem contractionSharp_determinant :
    let X : matrixModel (Fin 3) := determinantDirection
    let H : matrixModel (Fin 3) := ⟨matrixGradient X.val determinantCone.polynomial,
      matrixGradient_isHermitian X determinantCone.polynomial determinantCone.realRestriction⟩
    ∃ z : Fin 3 → ℂ,
      let M := fun b => z b • X.val
      let v := formSecondVector [] X.val M
      0 < (star v ⬝ᵥ mpInverse H *ᵥ v).re ∧
      (formThirdScalar [] X.val M).re = (1/2:ℝ) * (star v ⬝ᵥ mpInverse H *ᵥ v).re := by
  obtain ⟨z,_,_,_,hpos,heq⟩ := contractionSharp (d := 3) (n := 0) [] (by decide)
    (by simp) determinantCone rfl rfl determinantDirection (gardDirection_mem determinantCone)
  exact ⟨z,hpos,by simpa using heq⟩

end
end AnisotropicBarriers
