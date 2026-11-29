import MatrixDiscrepancyStrictTwoProbeRectangularSelection
import Mathlib.Analysis.Matrix.Order
open Matrix
open scoped BigOperators ComplexOrder Matrix.Norms.L2Operator
namespace AnisotropicBarriers
noncomputable section
variable {ι E F : Type*} [Fintype ι] [Fintype E] [Fintype F] [DecidableEq E] [DecidableEq F]

def RectangleProbe (E F : Type*) [Fintype E] [Fintype F] [DecidableEq E] [DecidableEq F] :=
  { U : matrixModel E // U.val.PosDef } × { V : matrixModel F // V.val.PosDef }

def rectangleLeftCost (M : rectangleModel ι E F) (p : RectangleProbe E F) : matrixModel E :=
  ⟨p.1.val.val⁻¹ + rectanglePhi M p.2.val.val,
    p.1.val.property.inv.add (rectanglePhi_hermitian M p.2.val.property)⟩

def rectangleRightCost (M : rectangleModel ι E F) (p : RectangleProbe E F) : matrixModel F :=
  ⟨p.2.val.val⁻¹ + rectanglePhiAdjoint M p.1.val.val,
    p.2.val.property.inv.add (rectanglePhiAdjoint_hermitian M p.1.val.property)⟩

def rectangleProbeValue (M : rectangleModel ι E F) (p : RectangleProbe E F) : ℝ := by
  classical
  exact if hE : Nonempty E then
    if hF : Nonempty F then
      letI := hE
      letI := hF
      max (matrixLargestEigenvalue (rectangleLeftCost M p))
        (matrixLargestEigenvalue (rectangleRightCost M p))
    else
      letI := hE
      matrixLargestEigenvalue (rectangleLeftCost M p)
  else if hF : Nonempty F then
    letI := hF
    matrixLargestEigenvalue (rectangleRightCost M p)
  else 0

def rectangleVariation (M : rectangleModel ι E F) : ℝ := sInf (Set.range (rectangleProbeValue M))

theorem rectangleProbe_nonempty : Nonempty (RectangleProbe E F) := by
  refine ⟨⟨⟨⟨1, Matrix.isHermitian_one⟩, Matrix.PosDef.one⟩,
    ⟨⟨1, Matrix.isHermitian_one⟩, Matrix.PosDef.one⟩⟩⟩

theorem rectangleMinNorm_nonneg (M : rectangleModel ι E F) : 0 ≤ rectangleMinNorm M :=
  norm_nonneg _

theorem rectangleMinNorm_left_empty [IsEmpty E] (M : rectangleModel ι E F) : rectangleMinNorm M = 0 := by
  classical
  unfold rectangleMinNorm rectangleNorm
  rw [rectangleZ_left_empty]
  letI : DecidableEq F := Classical.decEq F
  exact norm_zero

theorem rectangleMinNorm_right_empty [IsEmpty F] (M : rectangleModel ι E F) : rectangleMinNorm M = 0 := by
  classical
  unfold rectangleMinNorm rectangleNorm
  rw [rectangleZ_right_empty]
  letI : DecidableEq F := Classical.decEq F
  exact norm_zero

/-- The final order argument uses the original common minimum and no probe attainment. -/
theorem rectangleInfimum_of_strict_probes (M : rectangleModel ι E F)
    (hstrict : Nonempty (E ⊕ F) → ∀ p : RectangleProbe E F,
      rectangleMinNorm M < rectangleProbeValue M p) :
    rectangleMinNorm M ≤ rectangleVariation M := by
  classical
  letI : Nonempty (RectangleProbe E F) := rectangleProbe_nonempty
  by_cases hn : Nonempty (E ⊕ F)
  · apply le_csInf
    · exact Set.range_nonempty _
    · rintro _ ⟨p,rfl⟩
      exact le_of_lt (hstrict hn p)
  · have he : IsEmpty E := ⟨fun e => hn ⟨Sum.inl e⟩⟩
    have hf : IsEmpty F := ⟨fun f => hn ⟨Sum.inr f⟩⟩
    letI := he
    letI := hf
    rw [rectangleMinNorm_left_empty]
    have hv : rectangleVariation M = 0 := by
      have hvp (p : RectangleProbe E F) : rectangleProbeValue M p = 0 := by
        simp [rectangleProbeValue, not_nonempty_iff.mpr he, not_nonempty_iff.mpr hf]
      unfold rectangleVariation
      rw [show rectangleProbeValue M = (fun _ => 0) from funext hvp]
      simpa only [Set.range_const] using (csInf_singleton (0 : ℝ))
    rw [hv]


end
end AnisotropicBarriers
open Matrix
open scoped ComplexOrder Matrix.Norms.L2Operator MatrixOrder
namespace AnisotropicBarriers
variable {E F : Type*} [Fintype E] [Fintype F] [DecidableEq E] [DecidableEq F]

lemma scalar_inv_sqrt {n : Type*} [Fintype n] [DecidableEq n] (t : ℝ) (ht : 0 < t) :
    CFC.sqrt (((t : ℂ) • (1 : Matrix n n ℂ))⁻¹) = ((Real.sqrt t⁻¹ : ℝ) : ℂ) • (1 : Matrix n n ℂ) := by
  apply CFC.sqrt_unique
  · have h : ((Real.sqrt t⁻¹ : ℝ) : ℂ) * ((Real.sqrt t⁻¹ : ℝ) : ℂ) = (t⁻¹ : ℂ) := by
      norm_cast
      exact Real.mul_self_sqrt (inv_nonneg.mpr ht.le)
    have hi : (((t : ℂ) • (1 : Matrix n n ℂ)))⁻¹ = ((t⁻¹ : ℝ) : ℂ) • (1 : Matrix n n ℂ) := by
      letI : Invertible (t : ℂ) := invertibleOfNonzero (by exact_mod_cast ht.ne')
      rw [Matrix.inv_smul (A := (1 : Matrix n n ℂ)) (t : ℂ) (by simp)]
      simp
    rw [hi]
    simp only [Matrix.smul_mul, Matrix.mul_smul, Matrix.one_mul, Matrix.mul_one, smul_smul, h, Complex.ofReal_inv]

  · apply Matrix.PosSemidef.nonneg
    exact Matrix.PosSemidef.one.smul (by exact_mod_cast Real.sqrt_nonneg t⁻¹)

lemma scalar_normalized_norm (t : ℝ) (ht : 0 < t) (Z : Matrix E F ℂ)
    (h : ‖CFC.sqrt (((t : ℂ) • (1 : Matrix E E ℂ))⁻¹) * Z *
       CFC.sqrt (((t : ℂ) • (1 : Matrix F F ℂ))⁻¹)‖ < 1) : ‖Z‖ < t := by
  rw [scalar_inv_sqrt t ht, scalar_inv_sqrt t ht] at h
  have hh : ((Real.sqrt t⁻¹ : ℝ) : ℂ) * ((Real.sqrt t⁻¹ : ℝ) : ℂ) = (t⁻¹ : ℂ) := by
    norm_cast
    exact Real.mul_self_sqrt (inv_nonneg.mpr ht.le)
  simp only [Matrix.smul_mul, Matrix.mul_smul, Matrix.one_mul, Matrix.mul_one, smul_smul, hh,
    norm_smul, Complex.norm_real, Real.norm_of_nonneg (inv_nonneg.mpr ht.le)] at h
  have hi : ‖(t⁻¹ : ℂ)‖ = t⁻¹ := by simp [ht.le]
  rw [hi] at h
  have : 0 < t⁻¹ := inv_pos.mpr ht
  nlinarith [mul_inv_cancel₀ ht.ne']
end AnisotropicBarriers
open Matrix
open scoped ComplexOrder Matrix.Norms.L2Operator MatrixOrder
namespace AnisotropicBarriers
noncomputable section
/-- The largest eigenvalue gives the exact semidefinite scalar ceiling. -/
theorem rectangle_largestEigen_ceiling {ι : Type*} [Fintype ι] [DecidableEq ι] [Nonempty ι] (B : matrixModel ι) :
    ((matrixLargestEigenvalue B : ℂ) • (1 : Matrix ι ι ℂ) - B.val).PosSemidef := by
  let t := matrixLargestEigenvalue B
  have hs : IsSelfAdjoint (algebraMap ℝ (Matrix ι ι ℂ) t - B.val) := by
    apply IsSelfAdjoint.sub _ B.property.isSelfAdjoint
    simp [IsSelfAdjoint, Algebra.algebraMap_eq_smul_one, star_smul]
  have hp : 0 ≤ algebraMap ℝ (Matrix ι ι ℂ) t - B.val := by
    apply (StarOrderedRing.nonneg_iff_spectrum_nonneg (R := ℝ) _ hs).2
    rw [← spectrum.singleton_sub_eq]
    intro z hz
    obtain ⟨a, ha, b, hb, rfl⟩ := hz
    have ha' : a = t := Set.mem_singleton_iff.mp ha
    subst a
    have hb' := (matrixLargestEigenvalue_isGreatest B).2 hb
    linarith
  simpa [Algebra.algebraMap_eq_smul_one,t] using Matrix.nonneg_iff_posSemidef.mp hp


end
end AnisotropicBarriers
namespace AnisotropicBarriers
noncomputable section
open Matrix
open scoped ComplexOrder Matrix.Norms.L2Operator MatrixOrder
variable {ι E F : Type*} [Fintype ι] [Fintype E] [Fintype F] [DecidableEq E] [DecidableEq F]

theorem rectangle_largestEigen_pos {n : Type*} [Fintype n] [DecidableEq n] [Nonempty n]
    (A : matrixModel n) (hA : A.val.PosDef) : 0 < matrixLargestEigenvalue A := by
  have hs := (matrixLargestEigenvalue_isGreatest A).1
  rw [A.property.spectrum_real_eq_range_eigenvalues] at hs
  obtain ⟨i, hi⟩ := hs
  rw [← hi]
  exact hA.eigenvalues_pos i

theorem rectangleLeftCost_pos (M : rectangleModel ι E F) (p : RectangleProbe E F) :
    (rectangleLeftCost M p).val.PosDef :=
  p.1.property.inv.add_posSemidef (rectanglePhi_positive M p.2.property.posSemidef)

theorem rectangleRightCost_pos (M : rectangleModel ι E F) (p : RectangleProbe E F) :
    (rectangleRightCost M p).val.PosDef :=
  p.2.property.inv.add_posSemidef (rectanglePhiAdjoint_positive M p.1.property.posSemidef)

 
theorem rectangleProbe_strict_of_planeSelection (M : rectangleModel ι E F)
    (hselect : RectanglePlaneSelectionInput M) (hn : Nonempty (E ⊕ F))
    (p : RectangleProbe E F) : rectangleMinNorm M < rectangleProbeValue M p := by
  classical
  by_cases hE : Nonempty E
  · letI := hE
    by_cases hF : Nonempty F
    · letI := hF
      let t := max (matrixLargestEigenvalue (rectangleLeftCost M p))
        (matrixLargestEigenvalue (rectangleRightCost M p))
      have ht : 0 < t := lt_of_lt_of_le (rectangle_largestEigen_pos _ (rectangleLeftCost_pos M p)) (le_max_left _ _)
      let A : matrixModel E := ⟨(t : ℂ) • 1, Matrix.isHermitian_one.smul (by simp [IsSelfAdjoint, Complex.star_def])⟩
      let B : matrixModel F := ⟨(t : ℂ) • 1, Matrix.isHermitian_one.smul (by simp [IsSelfAdjoint, Complex.star_def])⟩
      have hA : (A.val - (p.1.val.val⁻¹ + rectanglePhi M p.2.val.val)).PosSemidef := by
        have hs := rectangle_largestEigen_ceiling (rectangleLeftCost M p)
        have hd : 0 ≤ t - matrixLargestEigenvalue (rectangleLeftCost M p) := sub_nonneg.mpr (le_max_left _ _)
        have hk := hs.add (Matrix.PosSemidef.one.smul (by exact_mod_cast hd))
        convert hk using 1 <;> simp [A, rectangleLeftCost, sub_smul] <;> module
      have hB : (B.val - (p.2.val.val⁻¹ + rectanglePhiAdjoint M p.1.val.val)).PosSemidef := by
        have hs := rectangle_largestEigen_ceiling (rectangleRightCost M p)
        have hd : 0 ≤ t - matrixLargestEigenvalue (rectangleRightCost M p) := sub_nonneg.mpr (le_max_right _ _)
        have hk := hs.add (Matrix.PosSemidef.one.smul (by exact_mod_cast hd))
        convert hk using 1 <;> simp [B, rectangleRightCost, sub_smul] <;> module
      obtain ⟨x,hx⟩ := weightedRectangle_of_planeSelection M p.1.val p.2.val A B p.1.property p.2.property hA hB hselect
      have hnorm : ‖rectangleZ M x‖ < t := scalar_normalized_norm t ht _ hx
      have hmin := rectangleMinNorm_le M x
      have heq : rectangleNorm M x = ‖rectangleZ M x‖ := rfl
      rw [heq] at hmin
      simp only [rectangleProbeValue, hE, hF, dite_true]
      exact lt_of_le_of_lt hmin hnorm
    · letI : IsEmpty F := not_nonempty_iff.mp hF
      rw [rectangleMinNorm_right_empty]
      simpa [rectangleProbeValue, hE, hF] using rectangle_largestEigen_pos (rectangleLeftCost M p) (rectangleLeftCost_pos M p)
  · letI : IsEmpty E := not_nonempty_iff.mp hE
    have hF : Nonempty F := by
      obtain ⟨x⟩ := hn
      cases x with
      | inl e => exact isEmptyElim e
      | inr f => exact ⟨f⟩
    letI := hF
    rw [rectangleMinNorm_left_empty]
    simpa [rectangleProbeValue, hE, hF] using rectangle_largestEigen_pos (rectangleRightCost M p) (rectangleRightCost_pos M p)

end
end AnisotropicBarriers
namespace AnisotropicBarriers
noncomputable section
open Matrix
open scoped ComplexOrder Matrix.Norms.L2Operator MatrixOrder
variable {ι E F : Type*} [Fintype ι] [Fintype E] [Fintype F] [DecidableEq E] [DecidableEq F]

theorem rectangleProbeValue_nonneg_of_planeSelection (M : rectangleModel ι E F)
    (hselect : RectanglePlaneSelectionInput M) (p : RectangleProbe E F) :
    0 ≤ rectangleProbeValue M p := by
  classical
  by_cases hn : Nonempty (E ⊕ F)
  · exact (rectangleMinNorm_nonneg M).trans (le_of_lt (rectangleProbe_strict_of_planeSelection M hselect hn p))
  · have he : ¬ Nonempty E := fun h => hn ⟨Sum.inl (Classical.choice h)⟩
    have hf : ¬ Nonempty F := fun h => hn ⟨Sum.inr (Classical.choice h)⟩
    simp [rectangleProbeValue, he, hf]

theorem rectangleProbeValue_range_bddBelow_of_planeSelection (M : rectangleModel ι E F)
    (hselect : RectanglePlaneSelectionInput M) : BddBelow (Set.range (rectangleProbeValue M)) := by
  refine ⟨0, ?_⟩
  rintro _ ⟨p,rfl⟩
  exact rectangleProbeValue_nonneg_of_planeSelection M hselect p

/-- First inequality in (11), with strictness at every finite probe in nonzero dimension. -/
theorem rectangleInfimum_of_planeSelection (M : rectangleModel ι E F)
    (hselect : RectanglePlaneSelectionInput M) :
    rectangleMinNorm M ≤ rectangleVariation M ∧
      (Nonempty (E ⊕ F) → ∀ p : RectangleProbe E F,
        rectangleMinNorm M < rectangleProbeValue M p) := by
  have hs := rectangleProbe_strict_of_planeSelection M hselect
  exact ⟨rectangleInfimum_of_strict_probes M hs, hs⟩

end
end AnisotropicBarriers

open Matrix
open scoped MatrixOrder ComplexOrder
namespace AnisotropicBarriers

variable {n : Type*} [Fintype n] [DecidableEq n] [Nonempty n]

theorem matrixLargestEigenvalue_le_iff (A : matrixModel n) (t : ℝ) :
    matrixLargestEigenvalue A ≤ t ↔
      (t • (1 : Matrix n n ℂ) - A.val).PosSemidef := by
  rw [← Algebra.algebraMap_eq_smul_one]
  have hs : IsSelfAdjoint (algebraMap ℝ (Matrix n n ℂ) t - A.val) := by
    apply IsSelfAdjoint.sub _ A.property.isSelfAdjoint
    simp [IsSelfAdjoint, Algebra.algebraMap_eq_smul_one, star_smul]
  rw [← Matrix.nonneg_iff_posSemidef,
    StarOrderedRing.nonneg_iff_spectrum_nonneg (R := ℝ) _ hs, ← spectrum.singleton_sub_eq]
  constructor
  · intro h
    rintro _ ⟨a,ha,b,hb,rfl⟩
    have ha' := Set.mem_singleton_iff.mp ha
    subst a
    exact sub_nonneg.mpr (((matrixLargestEigenvalue_isGreatest A).2 hb).trans h)
  · intro h
    apply sub_nonneg.mp
    apply h
    exact ⟨t,rfl,matrixLargestEigenvalue A,(matrixLargestEigenvalue_isGreatest A).1,rfl⟩

end AnisotropicBarriers
namespace AnisotropicBarriers
noncomputable section
variable {ι E F : Type*} [Fintype ι] [Fintype E] [Fintype F] [DecidableEq E] [DecidableEq F]

theorem rectangleProbeValue_nonneg (M : rectangleModel ι E F) (p : RectangleProbe E F) :
    0 ≤ rectangleProbeValue M p :=
  rectangleProbeValue_nonneg_of_planeSelection M (rectanglePlaneSelection M) p

theorem rectangleProbeValue_range_bddBelow (M : rectangleModel ι E F) :
    BddBelow (Set.range (rectangleProbeValue M)) :=
  rectangleProbeValue_range_bddBelow_of_planeSelection M (rectanglePlaneSelection M)

/-- First inequality of (11), and strictness for each probe whenever a block survives. -/
theorem rectangleInfimum (M : rectangleModel ι E F) :
    rectangleMinNorm M ≤ rectangleVariation M ∧
      (Nonempty (E ⊕ F) → ∀ p : RectangleProbe E F,
        rectangleMinNorm M < rectangleProbeValue M p) :=
  rectangleInfimum_of_planeSelection M (rectanglePlaneSelection M)
end
end AnisotropicBarriers
