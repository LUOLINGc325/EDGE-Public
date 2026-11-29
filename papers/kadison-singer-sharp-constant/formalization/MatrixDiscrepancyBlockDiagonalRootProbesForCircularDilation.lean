import MatrixDiscrepancyCircularDilationAsWordTreeAdjacency
import MatrixDiscrepancyHilbertBlockInverseSchurLemma
import MatrixDiscrepancyRectangularRankOneVarianceInterface

open Matrix
open scoped BigOperators ComplexOrder
namespace AnisotropicBarriers
noncomputable section
variable {ι : Type} {E F : Type*} [Fintype ι] [DecidableEq ι] [Fintype E] [Fintype F]
  [DecidableEq E] [DecidableEq F]

/-- Both Fock letters give the full rectangular covariance; the off-diagonal
blocks of the probe are arbitrary and disappear. -/
theorem circularCovariance_blocks (M : rectangleModel ι E F)
    (U : Matrix E E ℂ) (W : Matrix E F ℂ) (Z : Matrix F E ℂ) (V : Matrix F F ℂ) :
    (∑ a : FockLetter ι, (circularTaggedEdge M a)ᴴ * Matrix.fromBlocks U W Z V *
      circularTaggedEdge M a) =
      Matrix.fromBlocks (rectanglePhi M V) 0 0 (rectanglePhiAdjoint M U) := by
  classical
  rw [Fintype.sum_prod_type]
  simp only [Fin.sum_univ_two, circularTaggedEdge_zero, circularTaggedEdge_one,
    Matrix.conjTranspose_conjTranspose]
  have hs (i : ι) : (Real.sqrt (rectangleVariance M i) : ℂ) *
      (Real.sqrt (rectangleVariance M i) : ℂ) = (rectangleVariance M i : ℂ) := by
    rw [← Complex.ofReal_mul, Real.mul_self_sqrt (rectangleVariance_nonneg M i)]
  simp only [circularUpper, Matrix.fromBlocks_conjTranspose, Matrix.conjTranspose_zero,
    Matrix.conjTranspose_smul, Matrix.fromBlocks_multiply,
    Matrix.zero_mul, Matrix.mul_zero, zero_add, add_zero]
  simp only [Matrix.smul_mul, Matrix.mul_smul, smul_smul]
  unfold rectanglePhi rectanglePhiAdjoint
  ext x y
  rcases x with x | x <;> rcases y with y | y <;>
    simp [Matrix.sum_apply, hs, Matrix.fromBlocks_apply₁₁, Matrix.fromBlocks_apply₁₂,
      Matrix.fromBlocks_apply₂₁, Matrix.fromBlocks_apply₂₂, Complex.real_smul]
/-- The covariance identity accepts an entirely arbitrary probe matrix. -/
theorem circularCovariance (M : rectangleModel ι E F) (G : Matrix (E ⊕ F) (E ⊕ F) ℂ) :
    (∑ a : FockLetter ι, (circularTaggedEdge M a)ᴴ * G * circularTaggedEdge M a) =
      Matrix.fromBlocks (rectanglePhi M (G.submatrix Sum.inr Sum.inr)) 0 0
        (rectanglePhiAdjoint M (G.submatrix Sum.inl Sum.inl)) := by
  have h : G = Matrix.fromBlocks (G.submatrix Sum.inl Sum.inl)
      (G.submatrix Sum.inl Sum.inr) (G.submatrix Sum.inr Sum.inl)
      (G.submatrix Sum.inr Sum.inr) := by
    ext x y
    rcases x with x | x <;> rcases y with y | y <;> rfl
  conv_lhs => rw [h]
  exact circularCovariance_blocks M _ _ _ _

 
def circularRootMatrix (M : rectangleModel ι E F) (hn : 0 < Fintype.card (E ⊕ F))
    (t : ℝ) (ht : (circularHilbert M hn).resolventEdge < t) : Matrix (E ⊕ F) (E ⊕ F) ℂ :=
  (typeRootMatrix (circularTree M hn) t (fun v => by cases v; exact ht) ()).submatrix
    circularIndex circularIndex

 
theorem circularRoot_schur (M : rectangleModel ι E F) (hn : 0 < Fintype.card (E ⊕ F))
    (t : ℝ) (ht : (circularHilbert M hn).resolventEdge < t) :
    let G := circularRootMatrix M hn t ht
    G.PosDef ∧ G⁻¹ = (t : ℂ) • 1 -
      ∑ a : FockLetter ι, (circularTaggedEdge M a)ᴴ * G * circularTaggedEdge M a := by
  let e : (E ⊕ F) ≃ Fin (Fintype.card (E ⊕ F)) := circularIndex
  let ht' : ∀ v, (typeRootedTree (circularTree M hn) v).resolventEdge < t := fun v => by
    cases v
    exact ht
  let X : Matrix (Fin (Fintype.card (E ⊕ F))) (Fin (Fintype.card (E ⊕ F))) ℂ :=
    typeRootMatrix (circularTree M hn) t ht' ()
  let G := circularRootMatrix M hn t ht
  let f := Matrix.reindexAlgEquiv ℂ ℂ e.symm
  have hs := rootInverseSchur (circularTree M hn) t ht' ()
  have hpos : G.PosDef := hs.1.submatrix e.injective
  refine ⟨hpos, ?_⟩
  have hX := hs.2.2.2
  change X⁻¹ = (t : ℂ) • 1 - ∑ a : FockLetter ι,
    (Matrix.reindex e e (circularTaggedEdge M a))ᴴ * X * Matrix.reindex e e (circularTaggedEdge M a) at hX
  have back (B : Matrix (E ⊕ F) (E ⊕ F) ℂ) : f (Matrix.reindex e e B) = B := by
    ext i j
    change B (e.symm (e i)) (e.symm (e j)) = B i j
    simp
  have hi : f X⁻¹ = G⁻¹ := (Matrix.inv_submatrix_equiv X e e).symm
  have h := congrArg f hX
  rw [hi, map_sub, map_smul, map_one, map_sum] at h
  simp only [map_mul, Matrix.conjTranspose_reindex, back] at h
  exact h

/-- The actual root and its inverse split into their two positive diagonal blocks. -/
theorem circularRoot_diagonal (M : rectangleModel ι E F) (hn : 0 < Fintype.card (E ⊕ F))
    (t : ℝ) (ht : (circularHilbert M hn).resolventEdge < t) :
    let G := circularRootMatrix M hn t ht
    let U := G.submatrix Sum.inl Sum.inl
    let V := G.submatrix Sum.inr Sum.inr
    G.PosDef ∧ U.PosDef ∧ V.PosDef ∧ G = Matrix.fromBlocks U 0 0 V ∧
    G⁻¹ = Matrix.fromBlocks ((t : ℂ) • 1 - rectanglePhi M V) 0 0
      ((t : ℂ) • 1 - rectanglePhiAdjoint M U) ∧
    U⁻¹ = (t : ℂ) • 1 - rectanglePhi M V ∧ V⁻¹ = (t : ℂ) • 1 - rectanglePhiAdjoint M U := by
  let G := circularRootMatrix M hn t ht
  let U := G.submatrix (Sum.inl : E → E ⊕ F) Sum.inl
  let V := G.submatrix (Sum.inr : F → E ⊕ F) Sum.inr
  let A := (t : ℂ) • (1 : Matrix E E ℂ) - rectanglePhi M V
  let D := (t : ℂ) • (1 : Matrix F F ℂ) - rectanglePhiAdjoint M U
  obtain ⟨hg, hs⟩ := circularRoot_schur M hn t ht
  change G.PosDef at hg
  change G⁻¹ = (t : ℂ) • 1 - _ at hs
  rw [circularCovariance] at hs
  have hInv : G⁻¹ = Matrix.fromBlocks A 0 0 D := by
    rw [hs]
    ext i j
    rcases i with i | i <;> rcases j with j | j <;> simp [A, D, U, V, G, Matrix.one_apply]
  have hA : A.PosDef := by
    have h := hg.inv.submatrix (Sum.inl_injective (α := E) (β := F))
    rw [hInv] at h
    exact h
  have hD : D.PosDef := by
    have h := hg.inv.submatrix (Sum.inr_injective (α := E) (β := F))
    rw [hInv] at h
    exact h
  have hua := (Matrix.isUnit_iff_isUnit_det A).mp hA.isUnit
  have hud := (Matrix.isUnit_iff_isUnit_det D).mp hD.isUnit
  have hug := (Matrix.isUnit_iff_isUnit_det G).mp hg.isUnit
  have hG : G = Matrix.fromBlocks A⁻¹ 0 0 D⁻¹ := by
    calc
      G = G⁻¹⁻¹ := (Matrix.nonsing_inv_nonsing_inv G hug).symm
      _ = _ := Matrix.inv_eq_right_inv (by
        rw [hInv, Matrix.fromBlocks_multiply]
        simp [Matrix.mul_nonsing_inv A hua, Matrix.mul_nonsing_inv D hud, Matrix.fromBlocks_one])
  have hu : U = A⁻¹ := congrArg (fun X : Matrix (E ⊕ F) (E ⊕ F) ℂ => X.submatrix Sum.inl Sum.inl) hG
  have hv : V = D⁻¹ := congrArg (fun X : Matrix (E ⊕ F) (E ⊕ F) ℂ => X.submatrix Sum.inr Sum.inr) hG
  refine ⟨hg, hg.submatrix Sum.inl_injective, hg.submatrix Sum.inr_injective,
    hG.trans (by rw [← hu, ← hv]), hInv, ?_, ?_⟩
  · change U⁻¹ = A
    rw [hu, Matrix.nonsing_inv_nonsing_inv A hua]
  · change V⁻¹ = D
    rw [hv, Matrix.nonsing_inv_nonsing_inv D hud]

/-- The covariance of every probe and the positive diagonal probes supplied by the
actual root resolvent above the spectral edge. -/
theorem fockDiagonal (M : rectangleModel ι E F) :
    (∀ G : Matrix (E ⊕ F) (E ⊕ F) ℂ,
      (∑ a : FockLetter ι, (circularTaggedEdge M a)ᴴ * G * circularTaggedEdge M a) =
        Matrix.fromBlocks (rectanglePhi M (G.submatrix Sum.inr Sum.inr)) 0 0
          (rectanglePhiAdjoint M (G.submatrix Sum.inl Sum.inl))) ∧
    (∀ (hn : 0 < Fintype.card (E ⊕ F)) (t : ℝ)
        (ht : (circularHilbert M hn).resolventEdge < t),
      let G := circularRootMatrix M hn t ht
      let U := G.submatrix Sum.inl Sum.inl
      let V := G.submatrix Sum.inr Sum.inr
      G.PosDef ∧ U.PosDef ∧ V.PosDef ∧ G = Matrix.fromBlocks U 0 0 V ∧
      G⁻¹ = Matrix.fromBlocks ((t : ℂ) • 1 - rectanglePhi M V) 0 0
        ((t : ℂ) • 1 - rectanglePhiAdjoint M U) ∧
      U⁻¹ = (t : ℂ) • 1 - rectanglePhi M V ∧ V⁻¹ = (t : ℂ) • 1 - rectanglePhiAdjoint M U) :=
  ⟨circularCovariance M, circularRoot_diagonal M⟩

/-- A fair-sign law of variance one on a genuinely complex one-by-two coefficient
has positive root restrictions and vanishing off-diagonal root blocks. -/
theorem fockDiagonal_rectangular_witness :
    ∃ (M : rectangleModel Unit Unit (Fin 2)) (t : ℝ)
      (ht : (circularHilbert M (by decide)).resolventEdge < t),
      rectangleVariance M () = 1 ∧ rectangleCoefficient M () () 1 = -Complex.I ∧
      let G := circularRootMatrix M (by decide) t ht
      let U := G.submatrix Sum.inl Sum.inl
      let V := G.submatrix Sum.inr Sum.inr
      U.PosDef ∧ V.PosDef ∧ G = Matrix.fromBlocks U 0 0 V ∧
        U⁻¹ = (t : ℂ) • 1 - rectanglePhi M V ∧ V⁻¹ = (t : ℂ) • 1 - rectanglePhiAdjoint M U := by
  classical
  let p : finiteLaw ℂ := Convexity.StdSimplex.duple (1 : ℂ) (-1 : ℂ)
    (by norm_num : (0 : ℝ) ≤ 1/2) (by norm_num : (0 : ℝ) ≤ 1/2) (by norm_num)
  let M : rectangleModel Unit Unit (Fin 2) :=
    ⟨fun _ _ => 1, fun _ => ![1, Complex.I], fun _ => p⟩
  have hs : finiteLawSupport p = {1,-1} :=
    finiteLawDuple_support (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  have hmean : rectangleMean M () = 0 := by
    change finiteLawExpect p id = 0
    rw [finiteLawExpect, hs]
    simp only [p, Convexity.StdSimplex.weights_duple]
    norm_num [Finset.sum_insert, Finsupp.single_apply, Complex.real_smul]
  have hvar : rectangleVariance M () = 1 := by
    rw [rectangleVariance, hmean]
    change finiteLawExpect p _ = _
    rw [finiteLawExpect, hs]
    simp only [p, Convexity.StdSimplex.weights_duple]
    norm_num [Finset.sum_insert, Finsupp.single_apply]
  let H := circularHilbert M (by decide)
  let t := H.resolventEdge + 1
  have ht : H.resolventEdge < t := lt_add_one _
  obtain ⟨_,hU,hV,hG,_,iU,iV⟩ := (fockDiagonal M).2 (by decide) t ht
  exact ⟨M,t,ht,hvar,by simp [M, rectangleCoefficient],hU,hV,hG,iU,iV⟩

end
end AnisotropicBarriers
