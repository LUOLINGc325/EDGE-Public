import MatrixDiscrepancyAuxiliaryCoordinateDeterminantLift
import MatrixDiscrepancyGardingConeGeometry
import MatrixDiscrepancyClosedConeDirectionalDifferentiation
import MatrixDiscrepancyPhysicalLiftDirectionIsInterior

open Matrix
open scoped BigOperators ComplexOrder
namespace AnisotropicBarriers
noncomputable section
variable {ι Λ : Type*} [Fintype ι] [DecidableEq ι] [Nonempty ι] [Fintype Λ] [DecidableEq Λ]

private theorem rayLiftPoint_translate (A : Matrix ι ι ℂ) (l r : Λ → ι → ℂ)
    (w : Λ → ℝ) (t : ℂ) :
    liftPoint (A + t • (1 : Matrix ι ι ℂ)) l r w =
      liftPoint A l r w + t • (physicalConePoint (ι := ι) (Λ := Λ)).val := by
  ext i j
  rcases i with i | i <;> rcases j with j | j <;>
    simp [liftPoint, physicalConePoint, Matrix.fromBlocks_apply₁₁,
      Matrix.fromBlocks_apply₁₂, Matrix.fromBlocks_apply₂₁, Matrix.fromBlocks_apply₂₂]
  ring

private theorem rayLiftPoint_hermitian (A : matrixModel ι) (l r : Λ → ι → ℂ) (w : Λ → ℝ) :
    (liftPoint A.val l r w).IsHermitian := by
  apply Matrix.IsHermitian.fromBlocks
  · apply A.property.sub
    apply isSelfAdjoint_sum
    intro i hi
    apply ((rankOneMatrix_isHermitian (l i)).add (rankOneMatrix_isHermitian (r i))).smul
    simp [IsSelfAdjoint]
  · simp
  · exact Matrix.isHermitian_one

/-- Strict positivity on the physical ray puts the actual lifted background
in the open cone of the actual mixed derivative determinant. -/
theorem liftConeRay (B : matrixModel ι) (l r : Λ → ι → ℂ) (w : Λ → ℝ)
    (hw : ∀ i, 0 ≤ w i)
    (hray : ∀ t : ℝ, 0 ≤ t → 0 < (coordinateEval
      (B.val + (t : ℂ) • (1 : Matrix ι ι ℂ)) (pairPolynomial l r w)).re) :
    let X : matrixModel (ι ⊕ Λ) := ⟨liftPoint B.val l r w, rayLiftPoint_hermitian B l r w⟩
    liftPolynomial l r w ≠ 0 ∧
    ∃ k : coneModel (ι ⊕ Λ), k.polynomial = liftPolynomial l r w ∧
      k.degree = Fintype.card ι ∧ k.direction = determinantDirection ∧
      X ∈ hyperbolicOpenCone k := by
  obtain ⟨hv, k, hk, hd, he, hE⟩ := physicalCone l r w
  let E := physicalConePoint (ι := ι) (Λ := Λ)
  let X : matrixModel (ι ⊕ Λ) := ⟨liftPoint B.val l r w, rayLiftPoint_hermitian B l r w⟩
  have hn : liftPolynomial l r w ≠ 0 := by
    intro hz
    rw [hz] at hv
    simp at hv
  refine ⟨hn, k, hk, hd, he, ?_⟩
  let k' := gardReorient k E hE
  have hm : X ∈ hyperbolicOpenCone k' := by
    rw [gardOpen_iff_roots]
    intro t ht
    by_contra hnot
    have ht0 : 0 ≤ t := le_of_not_gt hnot
    have heval := strictLine_eval k' X E t
    have hzero : coordinateEval (strictLinePoint X E t).val k'.polynomial = 0 := by
      rw [← heval]
      exact_mod_cast ht
    have hp := hray t ht0
    have hidentity : (strictLinePoint X E t).val =
        liftPoint (B.val + (t : ℂ) • (1 : Matrix ι ι ℂ)) l r w := by
      change liftPoint B.val l r w + (t : ℂ) • E.val = _
      exact (rayLiftPoint_translate B.val l r w t).symm
    change coordinateEval (strictLinePoint X E t).val k.polynomial = 0 at hzero
    rw [hidentity, hk, (mixedLift l r w hw _).2] at hzero
    rw [hzero] at hp
    norm_num at hp
  exact (gardReorient_same k E hE) ▸ hm
/-- A one-dimensional physical space with an actual zero-weight auxiliary label. -/
example : ∃ k : coneModel (Fin 1 ⊕ Fin 1), k.degree = 1 ∧
    (⟨liftPoint (1 : Matrix (Fin 1) (Fin 1) ℂ)
      (fun _ _ => 1) (fun _ _ => 1) (fun _ => 0),
      rayLiftPoint_hermitian (⟨1, Matrix.isHermitian_one⟩ : matrixModel (Fin 1))
        (fun _ _ => 1) (fun _ _ => 1) (fun _ => 0)⟩ : matrixModel (Fin 1 ⊕ Fin 1))
      ∈ hyperbolicOpenCone k := by
  let B : matrixModel (Fin 1) := ⟨1, Matrix.isHermitian_one⟩
  have hray : ∀ t : ℝ, 0 ≤ t → 0 < (coordinateEval
      (B.val + (t : ℂ) • (1 : Matrix (Fin 1) (Fin 1) ℂ))
      (pairPolynomial (fun _ : Fin 1 => fun _ : Fin 1 => (1 : ℂ))
        (fun _ => fun _ => 1) (fun _ => 0))).re := by
    intro t ht
    rw [pairPolynomial, pairPolynomialOn_zero_weights, coordinateDeterminant_eval]
    simpa [B, Matrix.det_fin_one, Matrix.one_apply] using (show 0 < 1 + t by linarith)
  obtain ⟨_, k, _, hd, _, hm⟩ := liftConeRay B (fun _ _ => 1) (fun _ _ => 1)
    (fun _ : Fin 1 => 0) (fun _ => le_rfl) hray
  exact ⟨k, by simpa using hd, hm⟩

end
end AnisotropicBarriers
