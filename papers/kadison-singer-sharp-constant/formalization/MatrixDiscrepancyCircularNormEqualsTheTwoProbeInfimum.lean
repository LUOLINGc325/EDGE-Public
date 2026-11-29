import MatrixDiscrepancyRectangularVariationalSupportBound
import MatrixDiscrepancyFiniteTypeTreeVariationalTheorem
import MatrixDiscrepancyCircularDilationAsWordTreeAdjacency
import MatrixDiscrepancyBlockDiagonalRootProbesForCircularDilation
import MatrixDiscrepancyHilbertDilationEdgeEqualsRectangularNorm
import MatrixDiscrepancyStrictRectangularBlockSchurTest
import Mathlib.LinearAlgebra.TensorProduct.Prod

open scoped ComplexOrder MatrixOrder

open Matrix
open scoped TensorProduct
namespace AnisotropicBarriers
noncomputable section
variable (E F : Type*) [Fintype E] [Fintype F] (ι : Type)

private def splitPhysical :
    EuclideanSpace ℂ (E ⊕ F) ≃ₗᵢ[ℂ] WithLp 2 (EuclideanSpace ℂ E × EuclideanSpace ℂ F) :=
  PiLp.sumPiLpEquivProdLpPiLp 2 (fun _ : E ⊕ F => ℂ)

private def splitTensorLinear :
    circularTensor (E ⊕ F) ι ≃ₗ[ℂ] WithLp 2 (circularTensor E ι × circularTensor F ι) :=
  ((EuclideanSpace.sumEquivProd (𝕜:=ℂ) (ι:=E) (κ:=F)).toLinearEquiv.rTensor (fockModel ι)).trans
    ((TensorProduct.prodLeft ℂ ℂ (EuclideanSpace ℂ E) (EuclideanSpace ℂ F) (fockModel ι)).trans
      (WithLp.linearEquiv 2 ℂ _).symm)

private theorem splitTensorLinear_tmul (x : EuclideanSpace ℂ (E ⊕ F)) (y : fockModel ι) :
    splitTensorLinear E F ι (x ⊗ₜ[ℂ] y) = WithLp.toLp 2
      (((splitPhysical E F x).fst ⊗ₜ[ℂ] y), ((splitPhysical E F x).snd ⊗ₜ[ℂ] y)) := by
  change WithLp.toLp 2 ((TensorProduct.prodLeft ℂ ℂ _ _ _)
    ((((splitPhysical E F x).fst, (splitPhysical E F x).snd)) ⊗ₜ[ℂ] y)) = _
  rw [TensorProduct.prodLeft_tmul]

private theorem splitTensor_inner (z w : circularTensor (E ⊕ F) ι) :
    inner ℂ (splitTensorLinear E F ι z) (splitTensorLinear E F ι w) = inner ℂ z w := by
  induction z using TensorProduct.inductionOn with
  | add z z' hz hz' => simp only [map_add, inner_add_left, hz, hz']
  | tmul x y =>
    induction w using TensorProduct.inductionOn with
    | add w w' hw hw' => simp only [map_add, inner_add_right, hw, hw']
    | tmul v t =>
      simp only [splitTensorLinear_tmul, WithLp.prod_inner_apply,
        TensorProduct.inner_tmul, ← add_mul]
      exact congrArg (· * inner ℂ y t) ((splitPhysical E F).inner_map_map x v)

/-- Unitary that splits off the finite physical summands and leaves the Fock factor intact. -/
def circularTensorSplit :
    circularTensor (E ⊕ F) ι ≃ₗᵢ[ℂ] WithLp 2 (circularTensor E ι × circularTensor F ι) :=
  (splitTensorLinear E F ι).isometryOfInner (splitTensor_inner E F ι)

private theorem split_tmul (x : EuclideanSpace ℂ (E ⊕ F)) (y : fockModel ι) :
    circularTensorSplit E F ι (x ⊗ₜ[ℂ] y) = WithLp.toLp 2
      (((splitPhysical E F x).fst ⊗ₜ[ℂ] y), ((splitPhysical E F x).snd ⊗ₜ[ℂ] y)) :=
  splitTensorLinear_tmul E F ι x y

private def physicalMap {K L : Type*} [Fintype K] [Fintype L] [DecidableEq K] [DecidableEq L]
    (A : Matrix K L ℂ) : EuclideanSpace ℂ L →L[ℂ] EuclideanSpace ℂ K :=
  (Matrix.toEuclideanLin.trans LinearMap.toContinuousLinearMap) A

variable [DecidableEq E] [DecidableEq F]

private def includeLeft : circularTensor E ι →L[ℂ] circularTensor (E ⊕ F) ι :=
  TensorProduct.mapL (physicalMap (Matrix.fromRows (1 : Matrix E E ℂ) (0 : Matrix F E ℂ)))
    (ContinuousLinearMap.id ℂ (fockModel ι))

private def projectRight : circularTensor (E ⊕ F) ι →L[ℂ] circularTensor F ι :=
  TensorProduct.mapL (physicalMap (Matrix.fromCols (0 : Matrix F E ℂ) (1 : Matrix F F ℂ)))
    (ContinuousLinearMap.id ℂ (fockModel ι))

private theorem physical_include (x : EuclideanSpace ℂ E) :
    splitPhysical E F (physicalMap (Matrix.fromRows (1 : Matrix E E ℂ) (0 : Matrix F E ℂ)) x) =
      WithLp.toLp 2 (x, 0) := by
  apply WithLp.ofLp_injective
  apply Prod.ext
  · apply PiLp.ext
    intro i
    change ((Matrix.fromRows (1 : Matrix E E ℂ) (0 : Matrix F E ℂ)) *ᵥ WithLp.ofLp x) (.inl i) = x i
    simp
  · apply PiLp.ext
    intro j
    change ((Matrix.fromRows (1 : Matrix E E ℂ) (0 : Matrix F E ℂ)) *ᵥ WithLp.ofLp x) (.inr j) = 0
    simp

private theorem physical_project (x : EuclideanSpace ℂ (E ⊕ F)) :
    physicalMap (Matrix.fromCols (0 : Matrix F E ℂ) (1 : Matrix F F ℂ)) x = (splitPhysical E F x).snd := by
  apply PiLp.ext
  intro j
  change ((Matrix.fromCols (0 : Matrix F E ℂ) (1 : Matrix F F ℂ)) *ᵥ WithLp.ofLp x) j =
    (WithLp.ofLp x) (.inr j)
  simp

private theorem split_include (x : circularTensor E ι) :
    circularTensorSplit E F ι (includeLeft E F ι x) = WithLp.toLp 2 (x, 0) := by
  induction x using TensorProduct.inductionOn with
  | tmul x y =>
    simp only [includeLeft, TensorProduct.mapL_tmul, ContinuousLinearMap.id_apply,
      split_tmul, physical_include, WithLp.toLp_fst, WithLp.toLp_snd, TensorProduct.zero_tmul]
  | add x y hx hy =>
    simp only [map_add, hx, hy, ← WithLp.toLp_add, Prod.mk_add_mk, zero_add]

private theorem split_project (x : circularTensor (E ⊕ F) ι) :
    projectRight E F ι x = (circularTensorSplit E F ι x).snd := by
  induction x using TensorProduct.inductionOn with
  | tmul x y =>
    simp only [projectRight, TensorProduct.mapL_tmul, ContinuousLinearMap.id_apply,
      split_tmul, WithLp.toLp_snd, physical_project]
  | add x y hx hy => simp only [map_add, WithLp.add_snd, hx, hy]

section ProductUpper
variable {H K : Type*} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
  [NormedAddCommGroup K] [InnerProductSpace ℂ K] [CompleteSpace K]

private def productUpper (B : K →L[ℂ] H) : WithLp 2 (H × K) →L[ℂ] WithLp 2 (H × K) :=
  (WithLp.prodContinuousLinearEquiv 2 ℂ H K).symm.toContinuousLinearMap ∘L
    ContinuousLinearMap.inl ℂ H K ∘L B ∘L WithLp.sndL 2 ℂ H K

omit [CompleteSpace H] [CompleteSpace K] in
private theorem productUpper_apply (B : K →L[ℂ] H) (x : WithLp 2 (H × K)) :
    productUpper B x = WithLp.toLp 2 (B x.snd, 0) := rfl

private theorem productUpper_adjoint (B : K →L[ℂ] H) (x : WithLp 2 (H × K)) :
    (productUpper B).adjoint x = WithLp.toLp 2 (0, B.adjoint x.fst) := by
  apply ext_inner_left ℂ
  intro y
  rw [ContinuousLinearMap.adjoint_inner_right]
  simp only [productUpper_apply, WithLp.prod_inner_apply, inner_zero_left,
    inner_zero_right, zero_add, add_zero, ContinuousLinearMap.adjoint_inner_right]
  rfl

private theorem productUpper_both (B : K →L[ℂ] H) :
    productUpper B + (productUpper B).adjoint = hilbertDilation B := by
  apply ContinuousLinearMap.ext
  intro x
  rw [_root_.add_apply, productUpper_apply, productUpper_adjoint, hilbertDilation_apply]
  apply WithLp.ofLp_injective 2
  simp

end ProductUpper

private theorem split_upper (B : circularTensor F ι →L[ℂ] circularTensor E ι) :
    (circularTensorSplit E F ι).conjStarAlgEquiv (circularUpperBlock B) = productUpper B := by
  apply ContinuousLinearMap.ext
  intro x
  change circularTensorSplit E F ι (includeLeft E F ι
    (B (projectRight E F ι ((circularTensorSplit E F ι).symm x)))) = _
  rw [split_include, split_project, LinearIsometryEquiv.apply_symm_apply, productUpper_apply]

 
theorem circularDilation_split (B : circularTensor F ι →L[ℂ] circularTensor E ι) :
    (circularTensorSplit E F ι : _ →L[ℂ] _) ∘L circularDilation B ∘L
      ((circularTensorSplit E F ι).symm : _ →L[ℂ] _) = hilbertDilation B := by
  let φ := (circularTensorSplit E F ι).conjStarAlgEquiv
  let A := circularUpperBlock B
  have hsum : φ (A + star A) = φ A + φ (star A) := φ.map_add' _ _
  have hstar : φ (star A) = star (φ A) := φ.map_star' _
  have hupper : φ A = productUpper B := split_upper E F ι B
  change φ (A + star A) = _
  rw [hsum, hstar, hupper]
  exact productUpper_both B

/-- In particular this identification transports the genuine spectral edge, including empty blocks. -/
theorem circularDilation_spectralEdge (B : circularTensor F ι →L[ℂ] circularTensor E ι) :
    sSup (spectrum ℝ (circularDilation B)) = ‖B‖ := by
  let U := circularTensorSplit E F ι
  let φ := U.conjStarAlgEquiv.toAlgEquiv.restrictScalars ℝ
  have h : φ (circularDilation B) = hilbertDilation B := circularDilation_split E F ι B
  rw [← AlgEquiv.spectrum_eq φ (circularDilation B), h, dilationNorm]

 
theorem circularRectangular_dilation [Fintype ι] [DecidableEq ι] (M : rectangleModel ι E F) :
    (circularTensorSplit E F ι : _ →L[ℂ] _) ∘L circularDilation (circularRectangular M) ∘L
      ((circularTensorSplit E F ι).symm : _ →L[ℂ] _) = hilbertDilation (circularRectangular M) :=
  circularDilation_split E F ι _

end
end AnisotropicBarriers

namespace AnisotropicBarriers
noncomputable section
set_option maxHeartbeats 500000
variable {E F : Type*} [NormedAddCommGroup E] [InnerProductSpace ℂ E] [CompleteSpace E]
  [NormedAddCommGroup F] [InnerProductSpace ℂ F] [CompleteSpace F]

/-- Real spectrum is preserved by a complex Hilbert-space unitary. -/
theorem circular_spectrum_unitary (U : E ≃ₗᵢ[ℂ] F) (A : E →L[ℂ] E) :
    spectrum ℝ ((U : E →L[ℂ] F) ∘L A ∘L (U.symm : F →L[ℂ] E)) = spectrum ℝ A := by
  let φ := U.conjStarAlgEquiv.toAlgEquiv.restrictScalars ℝ
  exact AlgEquiv.spectrum_eq φ A

theorem circular_spectral_edge_unitary (U : E ≃ₗᵢ[ℂ] F) (A : E →L[ℂ] E) :
    sSup (spectrum ℝ ((U : E →L[ℂ] F) ∘L A ∘L (U.symm : F →L[ℂ] E))) =
      sSup (spectrum ℝ A) := by rw [circular_spectrum_unitary]

variable {ι : Type} {X Y : Type*} [Fintype ι] [DecidableEq ι] [Fintype X] [Fintype Y]
  [DecidableEq X] [DecidableEq Y]

theorem circular_tree_edge (M : rectangleModel ι X Y) (hn : 0 < Fintype.card (X ⊕ Y)) :
    (circularHilbert M hn).resolventEdge =
      sSup (spectrum ℝ (circularDilation (circularRectangular M))) := by
  rw [treeHilbertModel.resolventEdge, fockAdjacency M hn]
  exact congrArg sSup (circular_spectrum_unitary (circularUnitary M hn) _)

theorem circular_no_letters [IsEmpty ι] (M : rectangleModel ι X Y)
    (hn : 0 < Fintype.card (X ⊕ Y)) :
    circularRectangular M = 0 ∧ (circularHilbert M hn).resolventEdge = 0 := by
  constructor
  · simp [circularRectangular]
  · rw [circular_tree_edge, (circularAdjacency_empty M hn).2]
    rcases subsingleton_or_nontrivial (circularTensor (X ⊕ Y) ι →L[ℂ] circularTensor (X ⊕ Y) ι) with h | h
    · letI := h
      rw [spectrum.of_subsingleton, Real.sSup_empty]
    · letI := h
      rw [spectrum.zero_eq]
      simp
/-- With either rectangular block absent, every genuine coefficient vanishes. -/
theorem circular_empty_left [IsEmpty X] (M : rectangleModel ι X Y) :
    circularRectangular M = 0 := by
  unfold circularRectangular
  apply Finset.sum_eq_zero
  intro i hi
  have hc : rectangleCoefficient M i = 0 := by
    ext x y
    exact isEmptyElim x
  rw [hc]
  simp only [smul_zero]
  change TensorProduct.mapL ((Matrix.toEuclideanLin.trans LinearMap.toContinuousLinearMap) (0 : Matrix X Y ℂ))
    (fockCreation (i, 0) + (fockCreation (i, 1)).adjoint) = 0
  rw [map_zero, TensorProduct.mapL_zero_left]

theorem circular_empty_right [IsEmpty Y] (M : rectangleModel ι X Y) :
    circularRectangular M = 0 := by
  unfold circularRectangular
  apply Finset.sum_eq_zero
  intro i hi
  have hc : rectangleCoefficient M i = 0 := by
    ext x y
    exact isEmptyElim y
  rw [hc]
  simp only [smul_zero]
  change TensorProduct.mapL ((Matrix.toEuclideanLin.trans LinearMap.toContinuousLinearMap) (0 : Matrix X Y ℂ))
    (fockCreation (i, 0) + (fockCreation (i, 1)).adjoint) = 0
  rw [map_zero, TensorProduct.mapL_zero_left]
end
end AnisotropicBarriers


namespace AnisotropicBarriers
noncomputable section
variable {ι : Type} {E F : Type*} [Fintype ι] [DecidableEq ι] [Fintype E] [Fintype F]
  [DecidableEq E] [DecidableEq F]

def rectangleFullProbe (p : RectangleProbe E F) : matrixModel (E ⊕ F) :=
  ⟨Matrix.fromBlocks p.1.val.val 0 0 p.2.val.val, by
    have h := (strictSchurLeading (0 : Matrix E F ℂ) p.2.val.val p.1.property).2 (by simpa using p.2.property)
    simpa using h.isHermitian⟩

theorem rectangleFullProbe_pos (p : RectangleProbe E F) : (rectangleFullProbe p).val.PosDef := by
  have h := (strictSchurLeading (0 : Matrix E F ℂ) p.2.val.val p.1.property).2 (by simpa using p.2.property)
  simpa [rectangleFullProbe] using h

def rectangleTreeProbe (M : rectangleModel ι E F) (hn : 0 < Fintype.card (E ⊕ F))
    (p : RectangleProbe E F) : treeTypeProbes (circularTree M hn) := by
  intro v
  let e : (E ⊕ F) ≃ Fin (Fintype.card (E ⊕ F)) := circularIndex
  let X := (rectangleFullProbe p).val.submatrix e.symm e.symm
  have hX : X.PosDef := (rectangleFullProbe_pos p).submatrix e.symm.injective
  exact ⟨⟨X,hX.isHermitian⟩,hX⟩
theorem rectangleTreeProbe_cost (M : rectangleModel ι E F) (hn : 0 < Fintype.card (E ⊕ F))
    (p : RectangleProbe E F) :
    (treeProbeCost (circularTree M hn) (rectangleTreeProbe M hn p) ()).val.submatrix
        circularIndex circularIndex =
      (rectangleFullProbe p).val⁻¹ + ∑ a : FockLetter ι,
        (circularTaggedEdge M a)ᴴ * (rectangleFullProbe p).val * circularTaggedEdge M a := by
  let e : (E ⊕ F) ≃ Fin (Fintype.card (E ⊕ F)) := circularIndex
  let f := Matrix.reindexAlgEquiv ℂ ℂ e.symm
  have back (B : Matrix (E ⊕ F) (E ⊕ F) ℂ) : f (Matrix.reindex e e B) = B := by
    ext i j
    change B (e.symm (e i)) (e.symm (e j)) = B i j
    simp
  change f ((Matrix.reindex e e (rectangleFullProbe p).val)⁻¹ +
    ∑ a : FockLetter ι, (Matrix.reindex e e (circularTaggedEdge M a))ᴴ *
      Matrix.reindex e e (rectangleFullProbe p).val * Matrix.reindex e e (circularTaggedEdge M a)) = _
  rw [map_add, map_sum]
  have hi : f ((Matrix.reindex e e (rectangleFullProbe p).val)⁻¹) = (rectangleFullProbe p).val⁻¹ := by
    rw [Matrix.inv_reindex]
    exact back _
  rw [hi]
  simp only [map_mul, Matrix.conjTranspose_reindex, back]

theorem rectangleTreeProbe_cost_blocks (M : rectangleModel ι E F) (hn : 0 < Fintype.card (E ⊕ F))
    (p : RectangleProbe E F) :
    (treeProbeCost (circularTree M hn) (rectangleTreeProbe M hn p) ()).val.submatrix
        circularIndex circularIndex =
      Matrix.fromBlocks (rectangleLeftCost M p).val 0 0 (rectangleRightCost M p).val := by
  rw [rectangleTreeProbe_cost, circularCovariance]
  have hi : (rectangleFullProbe p).val⁻¹ = Matrix.fromBlocks p.1.val.val⁻¹ 0 0 p.2.val.val⁻¹ := by
    change (Matrix.fromBlocks p.1.val.val 0 0 p.2.val.val)⁻¹ = _
    have hu : IsUnit p.1.val.val ↔ IsUnit p.2.val.val := ⟨fun _ => p.2.property.isUnit, fun _ => p.1.property.isUnit⟩
    simpa using Matrix.inv_fromBlocks_zero₂₁_of_isUnit_iff p.1.val.val (0 : Matrix E F ℂ) p.2.val.val hu
  rw [hi]
  have hl : (rectangleFullProbe p).val.submatrix Sum.inl Sum.inl = p.1.val.val := by ext x y; rfl
  have hr : (rectangleFullProbe p).val.submatrix Sum.inr Sum.inr = p.2.val.val := by ext x y; rfl
  rw [hl, hr]
  ext x y
  rcases x with x | x <;> rcases y with y | y <;>
    simp [rectangleLeftCost, rectangleRightCost, rectangleFullProbe, Matrix.add_apply]

private theorem blocks_psd {A : Matrix E E ℂ} {B : Matrix F F ℂ}
    (hA : A.PosSemidef) (hB : B.PosSemidef) : (Matrix.fromBlocks A 0 0 B).PosSemidef := by
  let P : Matrix E (E ⊕ F) ℂ := Matrix.fromCols 1 0
  let Q : Matrix F (E ⊕ F) ℂ := Matrix.fromCols 0 1
  have h := (hA.conjTranspose_mul_mul_same P).add (hB.conjTranspose_mul_mul_same Q)
  have heq : Pᴴ * A * P + Qᴴ * B * Q = Matrix.fromBlocks A 0 0 B := by
    simp only [P, Q, Matrix.conjTranspose_fromCols_eq_fromRows_conjTranspose,
      Matrix.conjTranspose_one, Matrix.conjTranspose_zero, Matrix.fromRows_mul,
      Matrix.mul_fromCols, Matrix.fromRows_mul_fromCols, Matrix.one_mul, Matrix.mul_one,
      Matrix.zero_mul, Matrix.mul_zero, Matrix.fromBlocks_add, add_zero, zero_add]
    ext x y
    rcases x with x | x <;> rcases y with y | y <;> simp [Matrix.fromRows, Matrix.fromCols, Matrix.fromBlocks, Matrix.add_apply, Sum.elim]
  rw [heq] at h
  exact h

open scoped MatrixOrder ComplexOrder
variable {n : Type*} [Fintype n] [DecidableEq n] [Nonempty n]
private theorem root_largest_le_iff (A : matrixModel n) (t : ℝ) :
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

theorem rectangleProbe_blocks_bound (M : rectangleModel ι E F) (p : RectangleProbe E F) :
    let t := rectangleProbeValue M p
    (t • (1 : Matrix E E ℂ) - (rectangleLeftCost M p).val).PosSemidef ∧
    (t • (1 : Matrix F F ℂ) - (rectangleRightCost M p).val).PosSemidef := by
  classical
  let t := rectangleProbeValue M p
  have hl : (t • (1 : Matrix E E ℂ) - (rectangleLeftCost M p).val).PosSemidef := by
    by_cases he : Nonempty E
    · letI := he
      apply (root_largest_le_iff _ _).mp
      by_cases hf : Nonempty F
      · letI := hf
        change matrixLargestEigenvalue (rectangleLeftCost M p) ≤ rectangleProbeValue M p
        simp only [rectangleProbeValue, dif_pos he, dif_pos hf]
        exact le_max_left _ _
      · change matrixLargestEigenvalue (rectangleLeftCost M p) ≤ rectangleProbeValue M p
        simp only [rectangleProbeValue, dif_pos he, dif_neg hf]
        exact le_rfl
    · letI : IsEmpty E := not_nonempty_iff.mp he
      have hz : t • (1 : Matrix E E ℂ) - (rectangleLeftCost M p).val = 0 := Subsingleton.elim _ _
      rw [hz]
      exact Matrix.PosSemidef.zero
  have hr : (t • (1 : Matrix F F ℂ) - (rectangleRightCost M p).val).PosSemidef := by
    by_cases hf : Nonempty F
    · letI := hf
      apply (root_largest_le_iff _ _).mp
      by_cases he : Nonempty E
      · letI := he
        change matrixLargestEigenvalue (rectangleRightCost M p) ≤ rectangleProbeValue M p
        simp only [rectangleProbeValue, dif_pos he, dif_pos hf]
        exact le_max_right _ _
      · change matrixLargestEigenvalue (rectangleRightCost M p) ≤ rectangleProbeValue M p
        simp only [rectangleProbeValue, dif_neg he, dif_pos hf]
        exact le_rfl
    · letI : IsEmpty F := not_nonempty_iff.mp hf
      have hz : t • (1 : Matrix F F ℂ) - (rectangleRightCost M p).val = 0 := Subsingleton.elim _ _
      rw [hz]
      exact Matrix.PosSemidef.zero
  exact ⟨hl, hr⟩

theorem rectangleTreeProbe_max_le (M : rectangleModel ι E F) (hn : 0 < Fintype.card (E ⊕ F))
    (p : RectangleProbe E F) :
    treeProbeMaximum (circularTree M hn) (rectangleTreeProbe M hn p) ≤ rectangleProbeValue M p := by
  let T := circularTree M hn
  let G := rectangleTreeProbe M hn p
  let t := rectangleProbeValue M p
  letI : Nonempty (Fin (Fintype.card (E ⊕ F))) := ⟨⟨0, hn⟩⟩
  have hc := rectangleTreeProbe_cost_blocks M hn p
  have hb := rectangleProbe_blocks_bound M p
  have hp := blocks_psd hb.1 hb.2
  let C : Matrix (Fin (Fintype.card (E ⊕ F))) (Fin (Fintype.card (E ⊕ F))) ℂ :=
    (treeProbeCost T G ()).val
  let e : (E ⊕ F) ≃ Fin (Fintype.card (E ⊕ F)) := circularIndex
  change C.submatrix e e = Matrix.fromBlocks (rectangleLeftCost M p).val 0 0 (rectangleRightCost M p).val at hc
  have hmat : t • (1 : Matrix (E ⊕ F) (E ⊕ F) ℂ) - C.submatrix e e =
      Matrix.fromBlocks (t • 1 - (rectangleLeftCost M p).val) 0 0
        (t • 1 - (rectangleRightCost M p).val) := by
    rw [hc]
    ext x y
    rcases x with x | x <;> rcases y with y | y <;>
      simp [Matrix.sub_apply, Matrix.smul_apply, Matrix.one_apply]
  rw [← hmat] at hp
  have htree : (t • (1 : Matrix (Fin (Fintype.card (E ⊕ F))) (Fin (Fintype.card (E ⊕ F))) ℂ) - C).PosSemidef := by
    have h := hp.submatrix e.symm
    convert h using 1
    ext x y
    simp only [Matrix.submatrix_apply, Matrix.sub_apply, Matrix.smul_apply, Matrix.one_apply]
    simp [e.symm.injective.eq_iff]
  have hmax : treeProbeEigenvalue T G () ≤ t := by
    letI : Nonempty (Fin (T.dim ())) := ⟨⟨0, T.dim_pos ()⟩⟩
    change matrixLargestEigenvalue (treeProbeCost T G ()) ≤ t
    exact (root_largest_le_iff _ _).2 htree
  change sSup (Set.range (fun v : Unit => treeProbeEigenvalue T G v)) ≤ t
  simpa [Set.range_unique] using hmax

/-- Every genuine two-block probe bounds the true circular tree edge. -/
theorem circular_treeEdge_le_probe (M : rectangleModel ι E F)
    (hn : 0 < Fintype.card (E ⊕ F)) (p : RectangleProbe E F) :
    (circularHilbert M hn).resolventEdge ≤ rectangleProbeValue M p := by
  have h := treeUpper (circularTree M hn) (rectangleTreeProbe M hn p)
  change sSup (Set.range (fun v : Unit =>
    sSup (spectrum ℝ (treeHilbertModel.mk (circularTree M hn) v).treeAdjacency))) ≤ _ at h
  have hs : (circularHilbert M hn).resolventEdge ≤
      treeProbeMaximum (circularTree M hn) (rectangleTreeProbe M hn p) := by
    simpa [treeHilbertModel.resolventEdge, Set.range_unique] using h
  exact hs.trans (rectangleTreeProbe_max_le M hn p)

theorem circular_treeEdge_le_variation (M : rectangleModel ι E F)
    (hn : 0 < Fintype.card (E ⊕ F)) :
    (circularHilbert M hn).resolventEdge ≤ rectangleVariation M := by
  apply le_csInf
  · exact ⟨rectangleProbeValue M (Classical.choice rectangleProbe_nonempty),
      ⟨Classical.choice rectangleProbe_nonempty, rfl⟩⟩
  · rintro x ⟨p, rfl⟩
    exact circular_treeEdge_le_probe M hn p

end
end AnisotropicBarriers


namespace AnisotropicBarriers
noncomputable section
variable {ι : Type} {E F : Type*} [Fintype ι] [DecidableEq ι] [Fintype E] [Fintype F]
  [DecidableEq E] [DecidableEq F]

private theorem scalar_largest {X : Type*} [Fintype X] [DecidableEq X] [Nonempty X]
    (A : matrixModel X) (t : ℝ) (hA : A.val = (t:ℂ) • (1 : Matrix X X ℂ)) :
    matrixLargestEigenvalue A = t := by
  have hmem := (matrixLargestEigenvalue_isGreatest A).1
  have hspec : spectrum ℝ A.val = {t} := by
    rw [hA]
    have he : algebraMap ℝ (Matrix X X ℂ) t = (t:ℂ) • (1 : Matrix X X ℂ) := by
      rw [Algebra.algebraMap_eq_smul_one]
      exact RCLike.real_smul_eq_coe_smul (K:=ℂ) t _
    rw [← he]
    exact spectrum.scalar_eq t
  rw [hspec] at hmem
  exact Set.mem_singleton_iff.mp hmem

def rectangleRootProbe (M : rectangleModel ι E F) (hn : 0 < Fintype.card (E ⊕ F))
    (t : ℝ) (ht : (circularHilbert M hn).resolventEdge < t) : RectangleProbe E F := by
  let G := circularRootMatrix M hn t ht
  let U := G.submatrix Sum.inl Sum.inl
  let V := G.submatrix Sum.inr Sum.inr
  have h := circularRoot_diagonal M hn t ht
  exact ⟨⟨⟨U,h.2.1.isHermitian⟩,h.2.1⟩,⟨⟨V,h.2.2.1.isHermitian⟩,h.2.2.1⟩⟩

theorem rectangleRootProbe_cost (M : rectangleModel ι E F)
    (hn : 0 < Fintype.card (E ⊕ F)) (t : ℝ)
    (ht : (circularHilbert M hn).resolventEdge < t) :
    (rectangleLeftCost M (rectangleRootProbe M hn t ht)).val = (t:ℂ) • 1 ∧
    (rectangleRightCost M (rectangleRootProbe M hn t ht)).val = (t:ℂ) • 1 := by
  have h := circularRoot_diagonal M hn t ht
  dsimp [rectangleRootProbe, rectangleLeftCost, rectangleRightCost]
  constructor
  · change _⁻¹ + rectanglePhi M _ = _
    rw [h.2.2.2.2.2.1]
    exact sub_add_cancel _ _
  · change _⁻¹ + rectanglePhiAdjoint M _ = _
    rw [h.2.2.2.2.2.2]
    exact sub_add_cancel _ _

theorem rectangleRootProbe_value (M : rectangleModel ι E F)
    (hn : 0 < Fintype.card (E ⊕ F)) (t : ℝ)
    (ht : (circularHilbert M hn).resolventEdge < t) :
    rectangleProbeValue M (rectangleRootProbe M hn t ht) = t := by
  classical
  have h := rectangleRootProbe_cost M hn t ht
  by_cases he : Nonempty E
  · letI := he
    by_cases hf : Nonempty F
    · letI := hf
      simp only [rectangleProbeValue, dif_pos he, dif_pos hf]
      rw [scalar_largest _ _ h.1, scalar_largest _ _ h.2, max_self]
    · simp only [rectangleProbeValue, dif_pos he, dif_neg hf]
      exact scalar_largest _ _ h.1
  · have hf : Nonempty F := by
      by_contra hf
      have : IsEmpty (E ⊕ F) := ⟨fun x => by cases x with
        | inl e => exact he ⟨e⟩
        | inr f => exact hf ⟨f⟩⟩
      have hz : Fintype.card (E ⊕ F) = 0 := Fintype.card_eq_zero
      omega
    letI := hf
    simp only [rectangleProbeValue, dif_neg he, dif_pos hf]
    exact scalar_largest _ _ h.2
/-- The actual resolvent probes attain every value strictly above the tree edge. -/
theorem rectangleVariation_le_treeEdge (M : rectangleModel ι E F)
    (hn : 0 < Fintype.card (E ⊕ F))
    (hbdd : BddBelow (Set.range (rectangleProbeValue M))) :
    rectangleVariation M ≤ (circularHilbert M hn).resolventEdge := by
  apply le_of_forall_pos_le_add
  intro ε hε
  let t := (circularHilbert M hn).resolventEdge + ε
  have ht : (circularHilbert M hn).resolventEdge < t := by dsimp [t]; linarith
  have hm : t ∈ Set.range (rectangleProbeValue M) :=
    ⟨rectangleRootProbe M hn t ht, rectangleRootProbe_value M hn t ht⟩
  exact csInf_le hbdd hm

end
end AnisotropicBarriers


namespace AnisotropicBarriers
noncomputable section
variable {ι E F : Type*} [Fintype ι] [Fintype E] [Fintype F] [DecidableEq E] [DecidableEq F]

theorem rectangleVariation_both_empty [IsEmpty E] [IsEmpty F] (M : rectangleModel ι E F) :
    rectangleVariation M = 0 := by
  classical
  have hz (p : RectangleProbe E F) : rectangleProbeValue M p = 0 := by
    have hE : ¬ Nonempty E := not_nonempty_iff.mpr inferInstance
    have hF : ¬ Nonempty F := not_nonempty_iff.mpr inferInstance
    simp [rectangleProbeValue, hE, hF]
  have h : Set.range (rectangleProbeValue M) = {0} := by
    ext x
    constructor
    · rintro ⟨p, rfl⟩
      simp [hz]
    · intro hx
      have hx' : x = 0 := by simpa using hx
      subst x
      let p : RectangleProbe E F := ⟨⟨⟨1, Matrix.isHermitian_one⟩, Matrix.PosDef.one⟩,
        ⟨⟨1, Matrix.isHermitian_one⟩, Matrix.PosDef.one⟩⟩
      exact ⟨p, hz p⟩
  simp [rectangleVariation, h]
end
end AnisotropicBarriers


namespace AnisotropicBarriers
noncomputable section
variable {ι : Type} {E F : Type*} [Fintype ι] [DecidableEq ι] [Fintype E] [Fintype F]
  [DecidableEq E] [DecidableEq F]

/-- The exact two-probe variational value is the norm of the actual circular sum. -/
theorem circularVariation (M : rectangleModel ι E F) :
    rectangleVariation M = ‖circularRectangular M‖ := by
  classical
  by_cases hn : 0 < Fintype.card (E ⊕ F)
  · have hedge : (circularHilbert M hn).resolventEdge = ‖circularRectangular M‖ := by
      rw [circular_tree_edge, circularDilation_spectralEdge E F ι]
    apply le_antisymm
    · rw [← hedge]
      exact rectangleVariation_le_treeEdge M hn (rectangleProbeValue_range_bddBelow M)
    · rw [← hedge]
      exact circular_treeEdge_le_variation M hn
  · have hz : Fintype.card (E ⊕ F) = 0 := by omega
    letI : IsEmpty (E ⊕ F) := Fintype.card_eq_zero_iff.mp hz
    letI : IsEmpty E := ⟨fun x => isEmptyElim (Sum.inl x : E ⊕ F)⟩
    letI : IsEmpty F := ⟨fun x => isEmptyElim (Sum.inr x : E ⊕ F)⟩
    rw [rectangleVariation_both_empty M, circular_empty_left M]
    exact (norm_zero (E := circularTensor F ι →L[ℂ] circularTensor E ι)).symm

/-- A genuinely complex nonzero rectangular coefficient with positive scalar variance. -/
theorem circularVariation_witness :
    ∃ M : rectangleModel Unit Unit (Fin 2), rectangleVariance M () = 1 ∧
      rectangleCoefficient M () () 1 = -Complex.I ∧
      rectangleVariation M = ‖circularRectangular M‖ := by
  obtain ⟨M,t,ht,hv,hc,_⟩ := fockDiagonal_rectangular_witness
  exact ⟨M,hv,hc,circularVariation M⟩

end
end AnisotropicBarriers
