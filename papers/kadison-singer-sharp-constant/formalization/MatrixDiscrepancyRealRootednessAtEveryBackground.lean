import MatrixDiscrepancyPhysicalLiftDirectionIsInterior
import MatrixDiscrepancyAuxiliaryCoordinateDeterminantLift
import MatrixDiscrepancyGardingConeGeometry
import MatrixDiscrepancyPairedDeterminantAndCovariance

open Matrix
open scoped BigOperators ComplexOrder
namespace AnisotropicBarriers
noncomputable section
variable {ι Λ : Type*} [Fintype ι] [DecidableEq ι] [Fintype Λ] [DecidableEq Λ]

/-- Translation of the physical background is precisely translation by the
physical identity in the enlarged matrix space. -/
theorem liftPoint_translate (A : Matrix ι ι ℂ) (l r : Λ → ι → ℂ) (w : Λ → ℝ) (t : ℂ) :
    liftPoint (A + t • (1 : Matrix ι ι ℂ)) l r w =
      liftPoint A l r w + t • (physicalConePoint (ι := ι) (Λ := Λ)).val := by
  ext i j
  rcases i with i | i <;> rcases j with j | j <;>
    simp [liftPoint, physicalConePoint, Matrix.fromBlocks_apply₁₁,
      Matrix.fromBlocks_apply₁₂, Matrix.fromBlocks_apply₂₁, Matrix.fromBlocks_apply₂₂]
  ring

/-- The univariate line is the genuine mixed lift line, including complex t. -/
theorem pairedLine_eq_liftLine (A : Matrix ι ι ℂ) (l r : Λ → ι → ℂ) (w : Λ → ℝ)
    (hw : ∀ i, 0 ≤ w i) :
    coordinateLine A 1 (pairPolynomial l r w) =
      coordinateLine (liftPoint A l r w) (physicalConePoint (ι := ι) (Λ := Λ)).val
        (liftPolynomial l r w) := by
  apply Polynomial.funext
  intro t
  rw [coordinateLine_eval, coordinateLine_eval, ← liftPoint_translate]
  exact (mixedLift l r w hw _).2.symm
/-- The actual paired line inherits normalized cone root data whenever the
lifted origin is exhibited as a Hermitian matrix. -/
theorem pairedLine_root_data [Nonempty ι] (A : Matrix ι ι ℂ)
    (l r : Λ → ι → ℂ) (w : Λ → ℝ) (hw : ∀ i, 0 ≤ w i)
    (X : matrixModel (ι ⊕ Λ)) (hX : X.val = liftPoint A l r w) :
    ∃ p : Polynomial ℝ, p.Monic ∧ p.natDegree = Fintype.card ι ∧ p.Splits ∧
      p.map Complex.ofRealHom = coordinateLine A 1 (pairPolynomial l r w) := by
  obtain ⟨hv, k, hk, hd, _, he⟩ := physicalCone l r w
  let E := physicalConePoint (ι := ι) (Λ := Λ)
  let q := gardReorient k E he
  have hvq : (coordinateEval q.direction.val q.polynomial).re = 1 := by
    change (coordinateEval E.val k.polynomial).re = 1
    rw [hk, hv]
    norm_num
  have hnorm : gardNormalizedLine q X = realCoordinateLine q.polynomial X q.direction := by
    simp [gardNormalizedLine, hvq]
  refine ⟨gardNormalizedLine q X, gardNormalizedLine_monic q X, ?_,
    gardNormalizedLine_splits q X, ?_⟩
  · simpa [q] using (gardNormalizedLine_degree q X).trans hd
  · rw [hnorm, realCoordinateLine_complexification _ q.realRestriction]
    change coordinateLine X.val E.val k.polynomial = _
    rw [hk, hX, pairedLine_eq_liftLine A l r w hw]

/-- The translated background preserves the Hermitian structure. -/
theorem liftPoint_isHermitian (A : matrixModel ι) (l r : Λ → ι → ℂ) (w : Λ → ℝ) :
    (liftPoint A.val l r w).IsHermitian := by
  apply Matrix.IsHermitian.fromBlocks
  · apply A.property.sub
    apply isSelfAdjoint_sum
    intro i hi
    apply ((rankOneMatrix_isHermitian (l i)).add (rankOneMatrix_isHermitian (r i))).smul
    simp [IsSelfAdjoint]
  · simp
  · exact Matrix.isHermitian_one

theorem pairedRealRoot_positive [Nonempty ι] (A : matrixModel ι)
    (l r : Λ → ι → ℂ) (w : Λ → ℝ) (hw : ∀ i, 0 ≤ w i) :
    ∃ p : Polynomial ℝ, p.Monic ∧ p.natDegree = Fintype.card ι ∧ p.Splits ∧
      p.map Complex.ofRealHom = coordinateLine A.val 1 (pairPolynomial l r w) :=
  pairedLine_root_data A.val l r w hw ⟨_, liftPoint_isHermitian A l r w⟩ rfl

/-- The paired polynomial on every Hermitian identity line is monic and
real rooted with the physical degree, including the zero-dimensional case. -/
theorem pairedRealRoot (A : matrixModel ι)
    (l r : Λ → ι → ℂ) (w : Λ → ℝ) (hw : ∀ i, 0 ≤ w i) :
    ∃ p : Polynomial ℝ, p.Monic ∧ p.natDegree = Fintype.card ι ∧ p.Splits ∧
      p.map Complex.ofRealHom = coordinateLine A.val 1 (pairPolynomial l r w) ∧
      (Fintype.card ι = 0 → p = 1) := by
  classical
  obtain he | hn := isEmpty_or_nonempty ι
  · letI : IsEmpty ι := he
    refine ⟨1, by simp, by simp, Polynomial.Splits.one, ?_, by simp⟩
    apply Polynomial.funext
    intro t
    simp only [Polynomial.map_one, Polynomial.eval_one, coordinateLine_eval]
    rw [← (mixedLift l r w hw (A.val + t • (1 : Matrix ι ι ℂ))).2]
    exact (mixedLift_empty_physical l r w hw _).symm
  · letI : Nonempty ι := hn
    obtain ⟨p, hp, hd, hs, heq⟩ := pairedRealRoot_positive A l r w hw
    exact ⟨p, hp, hd, hs, heq, fun hz => Polynomial.eq_one_of_monic_natDegree_zero hp (hd.trans hz)⟩

example : ∃ p : Polynomial ℝ, p.Monic ∧ p.natDegree = 1 ∧ p.Splits ∧
    p.map Complex.ofRealHom = coordinateLine (0 : Matrix (Fin 1) (Fin 1) ℂ) 1
      (pairPolynomial (fun _ : Fin 1 => fun _ : Fin 1 => (1 : ℂ))
        (fun _ => fun _ => 1) (fun _ => 1)) := by
  let A : matrixModel (Fin 1) := ⟨0, Matrix.isHermitian_zero⟩
  obtain ⟨p, hp, hd, hs, he, _⟩ := pairedRealRoot A (fun _ _ => 1) (fun _ _ => 1)
    (fun _ : Fin 1 => 1) (fun _ => by norm_num)
  exact ⟨p, hp, by simpa using hd, hs, he⟩

end
end AnisotropicBarriers
