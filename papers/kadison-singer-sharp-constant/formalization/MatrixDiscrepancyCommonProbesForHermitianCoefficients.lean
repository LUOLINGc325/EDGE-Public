import MatrixDiscrepancyRectangularVariationalSupportBound
import MatrixDiscrepancyRectangularRankOneVarianceInterface
import MatrixDiscrepancyConvexityOfMatrixInversion

open Matrix
open scoped BigOperators ComplexOrder MatrixOrder Matrix.Norms.L2Operator
namespace AnisotropicBarriers
noncomputable section

variable {ι E : Type*} [Fintype ι] [Fintype E] [DecidableEq E]

def rectangleMidpoint (U V : matrixModel E) : matrixModel E :=
  ⟨(1/2 : ℝ) • U.val + (1/2 : ℝ) • V.val,
    (U.property.smul (by simp [IsSelfAdjoint])).add (V.property.smul (by simp [IsSelfAdjoint]))⟩

theorem rectangleMidpoint_pos (U V : matrixModel E) (hU : U.val.PosDef) (hV : V.val.PosDef) :
    (rectangleMidpoint U V).val.PosDef :=
  (hU.smul (by norm_num : (0 : ℝ) < 1/2)).add_posSemidef
      (hV.posSemidef.smul (by norm_num : (0 : ℝ) ≤ 1/2))

theorem hermitianRectangle_symmetry (M : rectangleModel ι E E)
    (hM : ∀ i, (rectangleCoefficient M i).IsHermitian) (G : Matrix E E ℂ) :
    rectanglePhi M G = rectanglePhiAdjoint M G := by
  simp only [rectanglePhi, rectanglePhiAdjoint, fun i => (hM i).eq]

theorem rectangleMidpoint_cost (M : rectangleModel ι E E)
    (hM : ∀ i, (rectangleCoefficient M i).IsHermitian)
    (U V : matrixModel E) (hU : U.val.PosDef) (hV : V.val.PosDef) (t : ℝ)
    (hleft : (t • (1 : Matrix E E ℂ) - (U.val⁻¹ + rectanglePhi M V.val)).PosSemidef)
    (hright : (t • (1 : Matrix E E ℂ) - (V.val⁻¹ + rectanglePhiAdjoint M U.val)).PosSemidef) :
    let W := rectangleMidpoint U V
    (t • (1 : Matrix E E ℂ) - (W.val⁻¹ + rectanglePhi M W.val)).PosSemidef := by
  change (t • (1 : Matrix E E ℂ) - ((rectangleMidpoint U V).val⁻¹ +
    rectanglePhi M (rectangleMidpoint U V).val)).PosSemidef
  have h := inverseConvex_midpoint U.val V.val hU hV
  have hhalf : (0 : ℝ) ≤ 1/2 := by norm_num
  let I : Matrix E E ℂ := 1
  have hs := ((hleft.smul hhalf).add (hright.smul hhalf)).add h
  rw [← hermitianRectangle_symmetry M hM U.val] at hs
  change (t • I - ((rectangleMidpoint U V).val⁻¹ +
    rectanglePhi M ((1/2:ℝ) • U.val + (1/2:ℝ) • V.val))).PosSemidef
  rw [rectanglePhi_add, rectanglePhi_smul, rectanglePhi_smul]
  have he : (1/2 : ℝ) • (t • I) + (1/2 : ℝ) • (t • I) = t • I := by
    rw [← add_smul]
    norm_num
  have he' : (1/2 : ℝ) • (t • I - (U.val⁻¹ + rectanglePhi M V.val)) +
      (1/2 : ℝ) • (t • I - (V.val⁻¹ + rectanglePhi M U.val)) +
      ((1/2 : ℝ) • U.val⁻¹ + (1/2 : ℝ) • V.val⁻¹ -
        (rectangleMidpoint U V).val⁻¹) =
      t • I - ((rectangleMidpoint U V).val⁻¹ +
        ((1/2 : ℝ) • rectanglePhi M U.val + (1/2 : ℝ) • rectanglePhi M V.val)) := by
    simp only [smul_sub,smul_add]
    calc
      _ = ((1/2:ℝ) • (t • I) + (1/2:ℝ) • (t • I)) -
          ((rectangleMidpoint U V).val⁻¹ +
            ((1/2:ℝ) • rectanglePhi M U.val + (1/2:ℝ) • rectanglePhi M V.val)) := by abel
      _ = _ := by rw [he]
  rw [← he']
  exact hs

def rectangleCommonProbe (W : {X : matrixModel E // X.val.PosDef}) : RectangleProbe E E := (W,W)

/-- A common midpoint probe never increases the two-probe objective. -/
theorem commonProbe_midpoint (M : rectangleModel ι E E)
    (hM : ∀ i, (rectangleCoefficient M i).IsHermitian) (P : RectangleProbe E E) :
    let W : {X : matrixModel E // X.val.PosDef} :=
      ⟨rectangleMidpoint P.1.val P.2.val, rectangleMidpoint_pos _ _ P.1.property P.2.property⟩
    rectangleProbeValue M (rectangleCommonProbe W) ≤ rectangleProbeValue M P := by
  classical
  dsimp only
  by_cases he : Nonempty E
  · let t := max (matrixLargestEigenvalue (rectangleLeftCost M P))
      (matrixLargestEigenvalue (rectangleRightCost M P))
    have hleft := (matrixLargestEigenvalue_le_iff (rectangleLeftCost M P) t).1 (le_max_left _ _)
    have hright := (matrixLargestEigenvalue_le_iff (rectangleRightCost M P) t).1 (le_max_right _ _)
    have hm := rectangleMidpoint_cost M hM P.1.val P.2.val P.1.property P.2.property t hleft hright
    let W : {X : matrixModel E // X.val.PosDef} :=
      ⟨rectangleMidpoint P.1.val P.2.val, rectangleMidpoint_pos _ _ P.1.property P.2.property⟩
    have h1 : matrixLargestEigenvalue (rectangleLeftCost M (rectangleCommonProbe W)) ≤ t :=
      (matrixLargestEigenvalue_le_iff _ _).2 hm
    have h2 : matrixLargestEigenvalue (rectangleRightCost M (rectangleCommonProbe W)) ≤ t := by
      apply (matrixLargestEigenvalue_le_iff _ _).2
      change (t • (1 : Matrix E E ℂ) - (W.val.val⁻¹ + rectanglePhiAdjoint M W.val.val)).PosSemidef
      rwa [← hermitianRectangle_symmetry M hM]
    change rectangleProbeValue M (rectangleCommonProbe W) ≤ _
    simpa [rectangleProbeValue,he,t] using max_le h1 h2
  · simp [rectangleProbeValue,he]

/-- The same infimum is obtained by a common probe for Hermitian coefficients. -/
theorem symmetricProbes (M : rectangleModel ι E E)
    (hM : ∀ i, (rectangleCoefficient M i).IsHermitian) :
    (∀ G, rectanglePhi M G = rectanglePhiAdjoint M G) ∧
    rectangleVariation M = sInf (Set.range fun W : {X : matrixModel E // X.val.PosDef} =>
      rectangleProbeValue M (rectangleCommonProbe W)) := by
  refine ⟨hermitianRectangle_symmetry M hM,?_⟩
  unfold rectangleVariation
  let S := Set.range (rectangleProbeValue M)
  let T := Set.range fun W : {X : matrixModel E // X.val.PosDef} =>
    rectangleProbeValue M (rectangleCommonProbe W)
  let I : {X : matrixModel E // X.val.PosDef} :=
    ⟨⟨1, Matrix.isHermitian_one⟩, Matrix.PosDef.one⟩
  have hs : S.Nonempty := ⟨_,rectangleCommonProbe I,rfl⟩
  have ht : T.Nonempty := ⟨_,I,rfl⟩
  have hb : BddBelow S := rectangleProbeValue_range_bddBelow M
  have hin : T ⊆ S := by
    rintro _ ⟨x,rfl⟩
    exact ⟨rectangleCommonProbe x,rfl⟩
  have hb' : BddBelow T := hb.mono hin
  change sInf S = sInf T
  apply le_antisymm
  · apply le_csInf ht
    intro r hr
    exact csInf_le hb (hin hr)
  · apply le_csInf hs
    rintro _ ⟨P,rfl⟩
    exact (csInf_le hb' (show _ ∈ T from ⟨_,rfl⟩)).trans (commonProbe_midpoint M hM P)

end
end AnisotropicBarriers
