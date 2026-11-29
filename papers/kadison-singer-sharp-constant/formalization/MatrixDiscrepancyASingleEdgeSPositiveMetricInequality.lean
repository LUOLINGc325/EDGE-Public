import MatrixDiscrepancyHermitianSpacesAndLoewnerOrder
import Mathlib.LinearAlgebra.Matrix.NonsingularInverse

open Matrix
open scoped ComplexOrder

namespace AnisotropicBarriers

theorem edgePairing_commute {κ : Type*} [Fintype κ] (G : matrixModel κ) (u z : κ → ℂ) :
    star u ⬝ᵥ (G.val *ᵥ z) = star (G.val *ᵥ u) ⬝ᵥ z := by
  rw [Matrix.star_mulVec, G.property.eq, Matrix.dotProduct_mulVec]

private theorem real_star_dotProduct_comm {κ : Type*} [Fintype κ] (u z : κ → ℂ) :
    (star u ⬝ᵥ z).re = (star z ⬝ᵥ u).re := by
  simpa using congrArg Complex.re (Matrix.star_dotProduct u z)

theorem edgeEnergyIdentity {ι κ : Type*} [Fintype ι] [Fintype κ] [DecidableEq κ]
    (G : matrixModel κ) (hG : G.val.PosDef) (B : Matrix κ ι ℂ) (x : ι → ℂ) (y : κ → ℂ) :
    matrixQuadratic G.val (WithLp.toLp 2 (G.val⁻¹ *ᵥ y - B *ᵥ x)) =
      matrixQuadratic G.val⁻¹ (WithLp.toLp 2 y) + matrixQuadratic G.val (WithLp.toLp 2 (B *ᵥ x)) -
        2 * (star y ⬝ᵥ (B *ᵥ x)).re := by
  let u := G.val⁻¹ *ᵥ y
  let z := B *ᵥ x
  have hdet := (Matrix.isUnit_iff_isUnit_det G.val).mp hG.isUnit
  have hu : G.val *ᵥ u = y := by
    change G.val *ᵥ (G.val⁻¹ *ᵥ y) = y
    rw [Matrix.mulVec_mulVec, Matrix.mul_nonsing_inv _ hdet, Matrix.one_mulVec]
  change (star (u - z) ⬝ᵥ (G.val *ᵥ (u - z))).re =
    (star y ⬝ᵥ u).re + (star z ⬝ᵥ (G.val *ᵥ z)).re - 2 * (star y ⬝ᵥ z).re
  rw [Matrix.mulVec_sub, hu, star_sub, sub_dotProduct, dotProduct_sub, dotProduct_sub,
    edgePairing_commute G u z, hu]
  simp only [Complex.sub_re]
  rw [real_star_dotProduct_comm u y, real_star_dotProduct_comm z y]
  ring

/-- The positive metric bounds the contribution of this edge and its adjoint. -/
theorem edgeEnergy {ι κ : Type*} [Fintype ι] [Fintype κ] [DecidableEq κ]
    (G : matrixModel κ) (hG : G.val.PosDef) (B : Matrix κ ι ℂ) (x : ι → ℂ) (y : κ → ℂ) :
    2 * (star y ⬝ᵥ (B *ᵥ x)).re ≤
      matrixQuadratic G.val⁻¹ (WithLp.toLp 2 y) + matrixQuadratic G.val (WithLp.toLp 2 (B *ᵥ x)) := by
  have h := (Matrix.posSemidef_iff_dotProduct_mulVec.mp hG.posSemidef).2
    (G.val⁻¹ *ᵥ y - B *ᵥ x)
  have h₀ : 0 ≤ matrixQuadratic G.val (WithLp.toLp 2 (G.val⁻¹ *ᵥ y - B *ᵥ x)) :=
    (RCLike.nonneg_iff.mp h).1
  rw [edgeEnergyIdentity G hG B x y] at h₀
  linarith

theorem edgeEnergy_eq {ι κ : Type*} [Fintype ι] [Fintype κ] [DecidableEq κ]
    (G : matrixModel κ) (hG : G.val.PosDef) (B : Matrix κ ι ℂ) (x : ι → ℂ) (y : κ → ℂ)
    (hy : y = G.val *ᵥ (B *ᵥ x)) :
    2 * (star y ⬝ᵥ (B *ᵥ x)).re =
      matrixQuadratic G.val⁻¹ (WithLp.toLp 2 y) + matrixQuadratic G.val (WithLp.toLp 2 (B *ᵥ x)) := by
  have hdet := (Matrix.isUnit_iff_isUnit_det G.val).mp hG.isUnit
  have h := edgeEnergyIdentity G hG B x y
  have hzero : G.val⁻¹ *ᵥ y - B *ᵥ x = 0 := by
    rw [hy, Matrix.mulVec_mulVec, Matrix.nonsing_inv_mul _ hdet, Matrix.one_mulVec, sub_self]
  have hq : matrixQuadratic G.val (WithLp.toLp 2 (0 : κ → ℂ)) = 0 := by
    simp [matrixQuadratic]
  rw [hzero, hq] at h
  linarith


example :
    let G : matrixModel (Fin 1) := ⟨1, Matrix.isHermitian_one⟩
    let B : Matrix (Fin 1) (Fin 1) ℂ := Matrix.of fun _ _ => 1 + Complex.I
    let x : Fin 1 → ℂ := fun _ => 1
    let y := B *ᵥ x
    2 * (star y ⬝ᵥ (B *ᵥ x)).re =
      matrixQuadratic G.val⁻¹ (WithLp.toLp 2 y) + matrixQuadratic G.val (WithLp.toLp 2 (B *ᵥ x)) := by
  intro G B x y
  exact edgeEnergy_eq G (show G.val.PosDef from Matrix.PosDef.one) B x y (by simp [G, y])

end AnisotropicBarriers
