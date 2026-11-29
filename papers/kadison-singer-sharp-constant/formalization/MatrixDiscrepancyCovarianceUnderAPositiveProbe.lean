import MatrixDiscrepancyCovarianceSquareAndCompression

open Matrix
open scoped BigOperators ComplexOrder

namespace AnisotropicBarriers

noncomputable section
variable {ι Λ : Type*} [Fintype ι] [DecidableEq ι] [Fintype Λ]

/-- Congruence holds for every Hermitian C, without a positivity assumption
on C or the weights; the positive-definite probe case is included. -/
theorem congruenceCovariance (l r : Λ → ι → ℂ) (w : Λ → ℝ)
    (C : Matrix ι ι ℂ) (hC : C.IsHermitian) :
    pairCovariance (fun i => C *ᵥ l i) (fun i => C *ᵥ r i) w 1 =
      C * pairCovariance l r w (C * C) * C := by
  let L := fun i => C *ᵥ l i
  let R := fun i => C *ᵥ r i
  let G := C * C
  let A := pairCovariance L R w 1
  let B := C * pairCovariance l r w G * C
  have hG : G.IsHermitian := by
    change (C * C)ᴴ = C * C
    simp [hC.eq]
  have hA : A.IsHermitian := covarianceHermitian L R w 1 Matrix.isHermitian_one
  have hB : B.IsHermitian := by
    change (C * pairCovariance l r w G * C).IsHermitian
    simpa only [hC.eq] using
      Matrix.isHermitian_conjTranspose_mul_mul C (covarianceHermitian l r w G hG)
  have hq (u : ι → ℂ) : matrixSesquilinear A u u = matrixSesquilinear B u u := by
    change matrixSesquilinear (pairCovariance L R w 1) u u = _
    have hb : matrixSesquilinear B u u =
        matrixSesquilinear (pairCovariance l r w G) (C *ᵥ u) (C *ᵥ u) := by
      simpa only [B, hC.eq] using sesquilinear_congruence (pairCovariance l r w G) C u
    rw [hb, covarianceSquare, covarianceSquare]
    apply Finset.sum_congr rfl
    intro i hi
    congr 1
    change matrixSesquilinear 1 (pairSquareVector u (C *ᵥ l i) (C *ᵥ r i)) _ = _
    rw [pairSquare_project C hC]
    simpa only [G, hC.eq, Matrix.mul_one] using
      (sesquilinear_congruence (1 : Matrix ι ι ℂ) C
        (pairSquareVector (C *ᵥ u) (l i) (r i))).symm
  have hd : (A - B).PosSemidef := by
    rw [Matrix.posSemidef_iff_dotProduct_mulVec]
    refine ⟨hA.sub hB, fun u => ?_⟩
    have hu := hq u
    change star u ⬝ᵥ A *ᵥ u = star u ⬝ᵥ B *ᵥ u at hu
    rw [Matrix.sub_mulVec, dotProduct_sub, hu, sub_self]
  have hz (u : ι → ℂ) : (A - B) *ᵥ u = 0 := by
    apply hd.dotProduct_mulVec_zero_iff.mp
    have hu := hq u
    change star u ⬝ᵥ A *ᵥ u = star u ⬝ᵥ B *ᵥ u at hu
    rw [Matrix.sub_mulVec, dotProduct_sub, hu, sub_self]
  have hab : A - B = 0 := by
    ext i j
    have h := congrFun (hz (Pi.single j 1)) i
    simpa [Matrix.mulVec, dotProduct, Pi.single_apply] using h
  exact sub_eq_zero.mp hab

/-- A genuinely non-diagonal positive probe, with both zero and nonzero weights. -/
example :
    let C : Matrix (Fin 2) (Fin 2) ℂ :=
      1 + rankOneMatrix (fun _ => 1) (fun _ => 1)
    C.PosDef ∧ (C * C) 0 1 = 4 ∧
      pairCovariance (fun _ : Bool => fun _ : Fin 2 => 0)
        (fun _ => fun _ => 0) (fun b => if b then 0 else 1) (C * C) = 0 := by
  dsimp only
  refine ⟨?_, ?_, ?_⟩
  · exact Matrix.PosDef.one.add_posSemidef
      (Matrix.posSemidef_vecMulVec_self_star (fun _ : Fin 2 => (1 : ℂ)))
  · norm_num [rankOneMatrix, Matrix.vecMulVec_apply, Matrix.mul_apply, Fin.sum_univ_two,
      Matrix.one_apply]
  · simp [pairCovariance, rankOneMatrix, Matrix.vecMulVec_apply]

/-- A nonzero pair has nonzero covariance for the same non-diagonal probe,
while a second label has zero weight. -/
example :
    let C : Matrix (Fin 2) (Fin 2) ℂ :=
      1 + rankOneMatrix (fun _ => 1) (fun _ => 1)
    pairCovariance (fun _ : Bool => Pi.single 0 1) (fun _ => Pi.single 1 1)
      (fun b => if b then 0 else 1) (C * C) 0 0 = 5 := by
  norm_num [pairCovariance, matrixSesquilinear, rankOneMatrix, Matrix.vecMulVec_apply,
    Matrix.mul_apply, Matrix.mulVec, dotProduct, Fin.sum_univ_two, Matrix.one_apply,
    Pi.single_apply, Fintype.sum_bool]

/-- The stated positive-probe form follows directly from the stronger identity. -/
theorem congruenceCovariancePositive (l r : Λ → ι → ℂ) (w : Λ → ℝ)
    (C G : Matrix ι ι ℂ) (hC : C.PosDef) (hG : G = C * C) :
    pairCovariance (fun i => C *ᵥ l i) (fun i => C *ᵥ r i) w 1 =
      C * pairCovariance l r w G * C := by
  subst G
  exact congruenceCovariance l r w C hC.isHermitian

end
end AnisotropicBarriers
