import MatrixDiscrepancyOriginalSupportPlaneSelection
import MatrixDiscrepancyDilationCovarianceBlockIdentity
import MatrixDiscrepancyLargestRootAtAnOriginalSupportLeaf
import MatrixDiscrepancyStrictRectangularBlockSchurTest
open Matrix
open scoped BigOperators ComplexOrder Matrix.Norms.L2Operator MatrixOrder
namespace AnisotropicBarriers
noncomputable section
variable {ι E F : Type*} [Fintype ι] [Fintype E] [Fintype F] [DecidableEq E] [DecidableEq F]

/-- Lift every selected dilation atom to its original scalar support, and identify its centered sum. -/
theorem rectangle_lift (M : rectangleModel ι E F) (y : ι → matrixModel (E ⊕ F))
    (hy : ∀ i, y i ∈ finiteLawSupport (rectanglePlane M i).law) :
    ∃ x : rectangleChoices M,
      (∑ i, planeCentered (rectanglePlane M i) (y i)) =
        Matrix.fromBlocks 0 (rectangleZ M x) (rectangleZ M x)ᴴ 0 := by
  classical
  have hx (i : ι) : ∃ z ∈ finiteLawSupport (M.law i), rectangleDilation M i z = y i := by
    apply rectangleDilation_support_original M i (y i)
    simpa only [rectanglePlane_law] using hy i
  let x : rectangleChoices M := fun i => ⟨Classical.choose (hx i), (Classical.choose_spec (hx i)).1⟩
  refine ⟨x, ?_⟩
  have he (i : ι) : y i = rectangleDilation M i (x i) := (Classical.choose_spec (hx i)).2.symm
  have hm (i : ι) : planeMean (rectanglePlane M i) =
      (rectangleDilation M i (rectangleMean M i)).val := by
    unfold planeMean
    rw [rectanglePlane_law]
    exact RectanglePlaneCore.mean_dilation M i
  ext (a | a) (b | b) <;>
    simp [planeCentered, he, hm, rectangleDilation, rectangleZ, Matrix.fromBlocks,
      Matrix.conjTranspose_apply, Matrix.sum_apply, Matrix.smul_apply, sub_mul, Finset.sum_sub_distrib]

/-- The selected strictly positive dilation block gives the normalized contraction. -/
theorem rectangle_of_dilation_selection (M : rectangleModel ι E F)
    (A : matrixModel E) (B : matrixModel F) (hA : A.val.PosDef) (hB : B.val.PosDef)
    (y : ι → matrixModel (E ⊕ F))
    (hy : ∀ i, y i ∈ finiteLawSupport (rectanglePlane M i).law)
    (hpos : (Matrix.fromBlocks A.val 0 0 B.val -
      ∑ i, planeCentered (rectanglePlane M i) (y i)).PosDef) :
    ∃ x : rectangleChoices M,
      ‖CFC.sqrt A.val⁻¹ * rectangleZ M x * CFC.sqrt B.val⁻¹‖ < 1 := by
  obtain ⟨x,hx⟩ := rectangle_lift M y hy
  refine ⟨x, (finiteBlockSchur A B (rectangleZ M x) hA hB).mp ?_⟩
  rw [hx] at hpos
  convert hpos using 1
  ext (a | a) (b | b) <;> simp [Matrix.fromBlocks]

/-- Diagonal positive definite blocks remain positive definite in their direct sum. -/
theorem rectangle_block_posDef (A : Matrix E E ℂ) (B : Matrix F F ℂ)
    (hA : A.PosDef) (hB : B.PosDef) : (Matrix.fromBlocks A 0 0 B).PosDef := by
  simpa using (strictSchurLeading (0 : Matrix E F ℂ) B hA).mpr (by simpa using hB)


theorem rectangle_block_posSemidef (A : Matrix E E ℂ) (B : Matrix F F ℂ)
    (hA : A.PosSemidef) (hB : B.PosSemidef) : (Matrix.fromBlocks A 0 0 B).PosSemidef := by
  apply Matrix.PosSemidef.of_dotProduct_mulVec_nonneg
  · simp [Matrix.IsHermitian, Matrix.fromBlocks_conjTranspose, hA.isHermitian.eq, hB.isHermitian.eq]
  · intro x
    have ha := hA.dotProduct_mulVec_nonneg (fun e => x (Sum.inl e))
    have hb := hB.dotProduct_mulVec_nonneg (fun f => x (Sum.inr f))
    have h := add_nonneg ha hb
    simpa [dotProduct, Matrix.mulVec, Fintype.sum_sum_type, Matrix.fromBlocks] using h

 
def RectanglePlaneSelectionInput (M : rectangleModel ι E F) : Prop :=
  ∀ (G : { G : matrixModel (E ⊕ F) // G.val.PosDef }) (A : matrixModel (E ⊕ F)),
    (A.val - (G.val.val⁻¹ + planeCovarianceMap (rectanglePlane M) G.val.val)).PosSemidef →
    ∃ y ∈ finiteLawSupport (planeIndependentLaw (rectanglePlane M)),
      (A.val - ∑ i, planeCentered (rectanglePlane M i) (y i)).PosDef

/-- Strict rectangular selection follows from plane selection for the dilated laws. -/
theorem weightedRectangle_of_planeSelection (M : rectangleModel ι E F)
    (U : matrixModel E) (V : matrixModel F) (A : matrixModel E) (B : matrixModel F)
    (hU : U.val.PosDef) (hV : V.val.PosDef)
    (hA : (A.val - (U.val⁻¹ + rectanglePhi M V.val)).PosSemidef)
    (hB : (B.val - (V.val⁻¹ + rectanglePhiAdjoint M U.val)).PosSemidef)
    (hselect : RectanglePlaneSelectionInput M) :
    ∃ x : rectangleChoices M,
      ‖CFC.sqrt A.val⁻¹ * rectangleZ M x * CFC.sqrt B.val⁻¹‖ < 1 := by
  classical
  have hAp : A.val.PosDef := by
    have h := (hU.inv.add_posSemidef (rectanglePhi_positive M hV.posSemidef)).add_posSemidef hA
    convert h using 1 <;> abel
  have hBp : B.val.PosDef := by
    have h := (hV.inv.add_posSemidef (rectanglePhiAdjoint_positive M hU.posSemidef)).add_posSemidef hB
    convert h using 1 <;> abel
  let G : matrixModel (E ⊕ F) := ⟨Matrix.fromBlocks U.val 0 0 V.val, by
    simp [Matrix.IsHermitian, Matrix.fromBlocks_conjTranspose, U.property.eq, V.property.eq]⟩
  let T : matrixModel (E ⊕ F) := ⟨Matrix.fromBlocks A.val 0 0 B.val, by
    simp [Matrix.IsHermitian, Matrix.fromBlocks_conjTranspose, A.property.eq, B.property.eq]⟩
  have hG : G.val.PosDef := rectangle_block_posDef U.val V.val hU hV
  have hinv : G.val⁻¹ = Matrix.fromBlocks U.val⁻¹ 0 0 V.val⁻¹ := by
    simpa [G] using Matrix.inv_fromBlocks_zero₂₁_of_isUnit_iff U.val (0 : Matrix E F ℂ) V.val
      ⟨fun _ => hV.isUnit, fun _ => hU.isUnit⟩
  have hb : (T.val - (G.val⁻¹ + planeCovarianceMap (rectanglePlane M) G.val)).PosSemidef := by
    rw [hinv, show G.val = Matrix.fromBlocks U.val 0 0 V.val from rfl, dilatedCovariance]
    have h := rectangle_block_posSemidef _ _ hA hB
    convert h using 1
    ext (a | a) (b | b) <;> simp [T, Matrix.fromBlocks]
  obtain ⟨y,hy,hpos⟩ := hselect ⟨G,hG⟩ T hb
  exact rectangle_of_dilation_selection M A B hAp hBp y ((supportTreeProduct_iff _ _).mp hy) hpos

end
end AnisotropicBarriers
namespace AnisotropicBarriers
noncomputable section
open Matrix
open scoped BigOperators ComplexOrder Matrix.Norms.L2Operator MatrixOrder
variable {ι E F : Type*} [Fintype ι] [Fintype E] [Fintype F] [DecidableEq E] [DecidableEq F]

theorem rectanglePlaneSelection (M : rectangleModel ι E F) : RectanglePlaneSelectionInput M := by
  intro G A hb
  obtain ⟨y,hy,_,hpos⟩ := planeSelection (rectanglePlane M) G.val A
    (rectanglePlane_condition M) G.property hb
  exact ⟨y,hy,hpos⟩

/-- The closed two-probe rectangular selection, using actual scalar support. -/
theorem weightedRectangle (M : rectangleModel ι E F)
    (U : matrixModel E) (V : matrixModel F) (A : matrixModel E) (B : matrixModel F)
    (hU : U.val.PosDef) (hV : V.val.PosDef)
    (hA : (A.val - (U.val⁻¹ + rectanglePhi M V.val)).PosSemidef)
    (hB : (B.val - (V.val⁻¹ + rectanglePhiAdjoint M U.val)).PosSemidef) :
    ∃ x : rectangleChoices M,
      ‖CFC.sqrt A.val⁻¹ * rectangleZ M x * CFC.sqrt B.val⁻¹‖ < 1 :=
  weightedRectangle_of_planeSelection M U V A B hU hV hA hB (rectanglePlaneSelection M)
end
end AnisotropicBarriers
