import MatrixDiscrepancyPositiveResolventAboveSpectralEdge
import MatrixDiscrepancyDeletingARootIdentifiesChildTrees

open Matrix
open scoped BigOperators ComplexOrder
namespace AnisotropicBarriers
noncomputable section

/-- The rooted Hilbert tree associated to a type, independent of its parent label. -/
def typeRootedTree (T : treeModel) (v : T.TypeLabel) : treeHilbertModel := ⟨T,v⟩

/-- One common root-resolvent probe for every type. -/
def typeRootProbe (T : treeModel) (t : ℝ)
    (ht : ∀ v, (typeRootedTree T v).resolventEdge < t) (v : T.TypeLabel) :
    T.Fiber v →L[ℂ] T.Fiber v :=
  (typeRootedTree T v).rootResolvent t (ht v)

/-- The Schur complement has one summand per actual child label. -/
def typeRootSchur (T : treeModel) (t : ℝ)
    (ht : ∀ v, (typeRootedTree T v).resolventEdge < t) (v : T.TypeLabel) :
    T.Fiber v →L[ℂ] T.Fiber v :=
  algebraMap ℝ (T.Fiber v →L[ℂ] T.Fiber v) t -
    ∑ e : T.Child v, (T.edgeMap v e).adjoint ∘L
      typeRootProbe T t ht (T.target v e) ∘L T.edgeMap v e

/-- The exact root coordinate of the shifted full adjacency. -/
theorem treeRoot_shift_root (H : treeHilbertModel) (t : ℝ) (x : H.Space) :
    H.rootEmbedding.adjoint (H.resolventShift t x) =
      t • H.rootEmbedding.adjoint x -
        ∑ e, (H.branchRootB e).adjoint ((H.branchIn e).adjoint x) := by
  have hh := H.block_root_coordinate x
  simp only [H.unitary_read_root, H.unitary_read_child] at hh
  simp [treeHilbertModel.resolventShift, hh]

/-- Each labelled child coordinate sees exactly its own rooted subtree shift. -/
theorem treeRoot_shift_child (H : treeHilbertModel) (t : ℝ) (x : H.Space)
    (e : H.tree.Child H.rootType) :
    (H.branchIn e).adjoint (H.resolventShift t x) =
      (H.childCopy e).resolventShift t ((H.branchIn e).adjoint x) -
        H.branchRootB e (H.rootEmbedding.adjoint x) := by
  have hh := H.block_child_coordinate e x
  simp only [H.unitary_read_root, H.unitary_read_child] at hh
  simp [treeHilbertModel.resolventShift, hh, sub_add_eq_sub_sub]
  abel


/-- Eliminating each child coordinate uses its actual bounded inverse. -/
theorem treeRoot_childSolution (H : treeHilbertModel) (t : ℝ)
    (ht : H.resolventEdge < t) (hc : ∀ e : H.tree.Child H.rootType,
      (H.childCopy e).resolventEdge < t) (x : H.tree.Fiber H.rootType)
    (e : H.tree.Child H.rootType) :
    (H.branchIn e).adjoint (H.resolventInverse t ht (H.rootEmbedding x)) =
      (H.childCopy e).resolventInverse t (hc e)
        (H.branchRootB e (H.rootResolvent t ht x)) := by
  let y := H.resolventInverse t ht (H.rootEmbedding x)
  have hshift : H.resolventShift t y = H.rootEmbedding x := by
    have hh := congrArg (fun Q : H.Space →L[ℂ] H.Space => Q (H.rootEmbedding x))
      (H.resolventShift_inverse t ht)
    simpa [y] using hh
  have hg : H.rootEmbedding.adjoint y = H.rootResolvent t ht x := rfl
  have he := treeRoot_shift_child H t y e
  rw [hshift, H.branch_reads_root, hg] at he
  have hchild : (H.childCopy e).resolventShift t ((H.branchIn e).adjoint y) =
      H.branchRootB e (H.rootResolvent t ht x) := sub_eq_zero.mp he.symm
  have hinv := congrArg (fun Q : (H.childCopy e).Space →L[ℂ] (H.childCopy e).Space =>
      Q ((H.branchIn e).adjoint y)) ((H.childCopy e).resolventInverse_shift t (hc e))
  change (H.branchIn e).adjoint y = _
  calc
    _ = (H.childCopy e).resolventInverse t (hc e)
        ((H.childCopy e).resolventShift t ((H.branchIn e).adjoint y)) := by simpa using hinv.symm
    _ = _ := by rw [hchild]


/-- Root evaluation is a left inverse of the isometric root embedding. -/
theorem treeRoot_read_embedding (H : treeHilbertModel) (x : H.tree.Fiber H.rootType) :
    H.rootEmbedding.adjoint (H.rootEmbedding x) = x := by
  have hh := congrArg (fun f : lp H.SplitPiece 2 => f none) (H.unitary_root x)
  rw [H.unitary_read_root] at hh
  change H.rootEmbedding.adjoint (H.rootEmbedding x) = x at hh
  exact hh

end
end AnisotropicBarriers

namespace AnisotropicBarriers
noncomputable section
set_option backward.isDefEq.respectTransparency false
set_option maxHeartbeats 600000

private theorem treeRoot_branch_compression (H : treeHilbertModel)
    (t : ℝ) (e : H.tree.Child H.rootType) (hc : (H.childCopy e).resolventEdge < t)
    (u : H.tree.Fiber H.rootType) :
    (H.branchRootB e).adjoint ((H.childCopy e).resolventInverse t hc (H.branchRootB e u)) =
      (H.tree.edgeMap H.rootType e).adjoint
        ((H.childCopy e).rootResolvent t hc (H.tree.edgeMap H.rootType e u)) := by
  have hb : H.branchRootB e =
      (H.childCopy e).rootEmbedding ∘L H.tree.edgeMap H.rootType e := by
    apply ContinuousLinearMap.ext
    intro x
    exact (treeRootBlocks H).2.2.1 e x
  rw [hb,ContinuousLinearMap.adjoint_comp]
  rfl

/-- Applying the labelled Schur complement to the root compression gives back the input. -/
theorem typeRootSchur_apply_probe (T : treeModel) (t : ℝ)
    (ht : ∀ v, (typeRootedTree T v).resolventEdge < t) (v : T.TypeLabel) (x : T.Fiber v) :
    typeRootSchur T t ht v (typeRootProbe T t ht v x) = x := by
  let H := typeRootedTree T v
  let y := H.resolventInverse t (ht v) (H.rootEmbedding x)
  let g := typeRootProbe T t ht v x
  have hshift : H.resolventShift t y = H.rootEmbedding x := by
    exact congrArg (fun Q : H.Space →L[ℂ] H.Space => Q (H.rootEmbedding x))
      ((positiveResolvent H t (ht v)).2.1)
  have hg : H.rootEmbedding.adjoint y = g := rfl
  have hroot := treeRoot_shift_root H t y
  rw [hshift,treeRoot_read_embedding,hg] at hroot
  have hterm (e : T.Child v) :
      (H.branchRootB e).adjoint ((H.branchIn e).adjoint y) =
        (T.edgeMap v e).adjoint (typeRootProbe T t ht (T.target v e) (T.edgeMap v e g)) := by
    have hc : ∀ j : T.Child v, (H.childCopy j).resolventEdge < t := fun j => ht (T.target v j)
    have he := treeRoot_childSolution H t (ht v) hc x e
    change (H.branchIn e).adjoint y = (H.childCopy e).resolventInverse t (hc e) (H.branchRootB e g) at he
    exact (congrArg (fun b : (H.childCopy e).Space => (H.branchRootB e).adjoint b) he).trans
      (treeRoot_branch_compression H t e (hc e) g)
  have sumEq := Finset.sum_congr (s₁ := (Finset.univ : Finset (T.Child v))) rfl (fun e _ => hterm e)
  have heq : t • g - ∑ e : T.Child v, (T.edgeMap v e).adjoint
      (typeRootProbe T t ht (T.target v e) (T.edgeMap v e g)) = x :=
    (congrArg (fun b : T.Fiber v => t • g - b) sumEq.symm).trans hroot.symm
  change (algebraMap ℝ (T.Fiber v →L[ℂ] T.Fiber v) t) g -
    (∑ e : T.Child v, (T.edgeMap v e).adjoint ∘L typeRootProbe T t ht (T.target v e) ∘L T.edgeMap v e) g = x
  rw [_root_.sum_apply]
  exact heq

private theorem typeRootSchur_right (T : treeModel) (t : ℝ)
    (ht : ∀ v, (typeRootedTree T v).resolventEdge < t) (v : T.TypeLabel) :
    typeRootProbe T t ht v * typeRootSchur T t ht v = 1 := by
  let G := typeRootProbe T t ht v
  let S := typeRootSchur T t ht v
  have hl : Function.LeftInverse S G := typeRootSchur_apply_probe T t ht v
  have hon : Function.Surjective G := LinearMap.surjective_of_injective (f:=G.toLinearMap) hl.injective
  apply ContinuousLinearMap.ext
  intro x
  obtain ⟨y,rfl⟩ := hon x
  exact congrArg (fun u => G u) (hl y)

def typeRootProbeUnit (T : treeModel) (t : ℝ)
    (ht : ∀ v, (typeRootedTree T v).resolventEdge < t) (v : T.TypeLabel) :
    (T.Fiber v →L[ℂ] T.Fiber v)ˣ where
  val := typeRootProbe T t ht v
  inv := typeRootSchur T t ht v
  val_inv := typeRootSchur_right T t ht v
  inv_val := ContinuousLinearMap.ext (typeRootSchur_apply_probe T t ht v)

end
end AnisotropicBarriers

namespace AnisotropicBarriers
noncomputable section
set_option backward.isDefEq.respectTransparency false
set_option maxHeartbeats 600000

/-- Coordinates of a physical endomorphism in the ordinary orthonormal fibre basis. -/
abbrev treeFiberCoordinates (n : ℕ) :
    (EuclideanSpace ℂ (Fin n) →L[ℂ] EuclideanSpace ℂ (Fin n)) ≃⋆ₐ[ℂ] Matrix (Fin n) (Fin n) ℂ :=
  (Matrix.toEuclideanCLM (𝕜:=ℂ) (n:=Fin n)).symm

/-- The compressed physical inverse represented in the original type coordinates. -/
def typeRootMatrix (T : treeModel) (t : ℝ)
    (ht : ∀ v, (typeRootedTree T v).resolventEdge < t) (v : T.TypeLabel) :
    Matrix (Fin (T.dim v)) (Fin (T.dim v)) ℂ := treeFiberCoordinates (T.dim v) (typeRootProbe T t ht v)

theorem typeRootMatrix_compression (T : treeModel) (t : ℝ)
    (ht : ∀ v, (typeRootedTree T v).resolventEdge < t) (v : T.TypeLabel) :
    (Matrix.toEuclideanCLM (𝕜:=ℂ) (n:=Fin (T.dim v))) (typeRootMatrix T t ht v) =
      (typeRootedTree T v).rootResolvent t (ht v) :=
  (Matrix.toEuclideanCLM (𝕜:=ℂ) (n:=Fin (T.dim v))).apply_symm_apply _

private theorem rootRectangularPullback {m n : ℕ} (A : Matrix (Fin m) (Fin n) ℂ)
    (G : EuclideanSpace ℂ (Fin m) →L[ℂ] EuclideanSpace ℂ (Fin m)) :
    let E := (Matrix.toEuclideanLin.trans LinearMap.toContinuousLinearMap) A
    treeFiberCoordinates n (E.adjoint ∘L G ∘L E) = Aᴴ * treeFiberCoordinates m G * A := by
  let E := (Matrix.toEuclideanLin.trans LinearMap.toContinuousLinearMap) A
  let bn := EuclideanSpace.basisFun (Fin n) ℂ
  let bm := EuclideanSpace.basisFun (Fin m) ℂ
  have hE : LinearMap.toMatrix bn.toBasis bm.toBasis E.toLinearMap = A := by
    change LinearMap.toMatrix bn.toBasis bm.toBasis (Matrix.toEuclideanLin A) = _
    rw [Matrix.toEuclideanLin_eq_toLin_orthonormal]
    exact LinearMap.toMatrix_toLin _ _ _
  change LinearMap.toMatrix bn.toBasis bn.toBasis
      (E.adjoint.toLinearMap ∘ₗ (G.toLinearMap ∘ₗ E.toLinearMap)) = _
  rw [LinearMap.toMatrix_comp bn.toBasis bm.toBasis bn.toBasis,
    LinearMap.toMatrix_comp bn.toBasis bm.toBasis bm.toBasis,
    ← ContinuousLinearMap.adjoint_toLinearMap,LinearMap.toMatrix_adjoint bn bm,hE]
  exact (Matrix.mul_assoc _ _ _).symm

/-- Positivity uses the actual compressed resolvent and its finite-dimensional invertibility. -/
theorem typeRootMatrix_posDef (T : treeModel) (t : ℝ)
    (ht : ∀ v, (typeRootedTree T v).resolventEdge < t) (v : T.TypeLabel) :
    (typeRootMatrix T t ht v).PosDef := by
  have hpos : (typeRootProbe T t ht v).IsPositive :=
    (positiveResolvent (typeRootedTree T v) t (ht v)).2.2.2.2.1
  have hs : (typeRootMatrix T t ht v).PosSemidef := by
    change ((typeRootProbe T t ht v).toLinearMap.toMatrix (EuclideanSpace.basisFun _ ℂ).toBasis
      (EuclideanSpace.basisFun _ ℂ).toBasis).PosSemidef
    exact (LinearMap.posSemidef_toMatrix_iff _).mpr hpos.toLinearMap
  apply hs.posDef_iff_isUnit.mpr
  exact (typeRootProbeUnit T t ht v).isUnit.map (treeFiberCoordinates (T.dim v)).toAlgEquiv.toRingEquiv.toMonoidHom

private theorem rootSchur_coordinates (T : treeModel) (t : ℝ)
    (ht : ∀ v, (typeRootedTree T v).resolventEdge < t) (v : T.TypeLabel) :
    treeFiberCoordinates (T.dim v) (typeRootSchur T t ht v) =
      (t:ℂ) • (1 : Matrix (Fin (T.dim v)) (Fin (T.dim v)) ℂ) -
        ∑ e : T.Child v, (T.edge v e)ᴴ * typeRootMatrix T t ht (T.target v e) * T.edge v e := by
  unfold typeRootSchur
  rw [map_sub,map_sum]
  congr 1
  · have scalar : algebraMap ℝ (T.Fiber v →L[ℂ] T.Fiber v) t =
        (t:ℂ) • (1 : T.Fiber v →L[ℂ] T.Fiber v) := by
      apply ContinuousLinearMap.ext
      intro x
      change t • x = (t:ℂ) • x
      exact RCLike.real_smul_eq_coe_smul (K:=ℂ) t x
    rw [scalar,map_smul,map_one]
  · exact Finset.sum_congr rfl (fun e _ => rootRectangularPullback (T.edge v e) (typeRootProbe T t ht (T.target v e)))

/-- The positive type-root resolvent is invertible. Its physical matrix inverse is the Schur
complement, with one rectangular pullback per actual child label and one common probe per type. -/
theorem rootInverseSchur (T : treeModel) (t : ℝ)
    (ht : ∀ v, (typeRootedTree T v).resolventEdge < t) (v : T.TypeLabel) :
    (typeRootMatrix T t ht v).PosDef ∧ IsUnit (typeRootProbe T t ht v) ∧
    (↑((typeRootProbeUnit T t ht v)⁻¹) : T.Fiber v →L[ℂ] T.Fiber v) = typeRootSchur T t ht v ∧
    (typeRootMatrix T t ht v)⁻¹ = (t:ℂ) • (1 : Matrix (Fin (T.dim v)) (Fin (T.dim v)) ℂ) -
      ∑ e : T.Child v, (T.edge v e)ᴴ * typeRootMatrix T t ht (T.target v e) * T.edge v e := by
  refine ⟨typeRootMatrix_posDef T t ht v,(typeRootProbeUnit T t ht v).isUnit,rfl,?_⟩
  rw [← rootSchur_coordinates]
  apply Matrix.inv_eq_left_inv
  change treeFiberCoordinates (T.dim v) (typeRootSchur T t ht v) *
    treeFiberCoordinates (T.dim v) (typeRootProbe T t ht v) = 1
  have hleft : typeRootSchur T t ht v * typeRootProbe T t ht v = 1 := (typeRootProbeUnit T t ht v).inv_val
  rw [← map_mul,hleft,map_one]

end
end AnisotropicBarriers

namespace AnisotropicBarriers
noncomputable section
set_option backward.isDefEq.respectTransparency false
set_option maxHeartbeats 600000

/-- A common resolvent parameter exists for every finite family of root types. -/
theorem exists_typeRoot_parameter (T : treeModel) :
    ∃ t : ℝ, ∀ v, (typeRootedTree T v).resolventEdge < t := by
  let f := fun v : T.TypeLabel => (typeRootedTree T v).resolventEdge
  let M := Finset.univ.sup' Finset.univ_nonempty f
  refine ⟨M+1,fun v => ?_⟩
  have h : f v ≤ M := Finset.le_sup' f (Finset.mem_univ v)
  change f v < M+1
  linarith

theorem rootInverseSchur_isolated (T : treeModel) (t : ℝ)
    (ht : ∀ v, (typeRootedTree T v).resolventEdge < t) (v : T.TypeLabel) [IsEmpty (T.Child v)] :
    (typeRootMatrix T t ht v)⁻¹ = (t:ℂ) • (1 : Matrix (Fin (T.dim v)) (Fin (T.dim v)) ℂ) := by
  simpa using (rootInverseSchur T t ht v).2.2.2

/-- Two distinct one-by-two rows go to the same isolated child type. -/
def rectangularSchurTree : treeModel where
  TypeLabel := Bool
  Child := fun v => if v then Empty else Fin 2
  childFintype := fun v => by cases v <;> simp <;> infer_instance
  childDecidableEq := fun v => by cases v <;> simp <;> infer_instance
  target := fun _ _ => true
  dim := fun v => if v then 1 else 2
  dim_pos := fun v => by cases v <;> decide
  edge := fun v => by
    cases v with
    | false =>
      intro e
      exact fun _ j => if e.val = 0 then (if j.val = 0 then 1 else Complex.I) else (if j.val=0 then 0 else 1)
    | true => intro e; exact nomatch e

/-- Nonvacuity with parallel rectangular maps and the isolated-target formula at the same t. -/
theorem rootInverseSchur_rectangular_witness :
    let T := rectangularSchurTree
    ∃ (t : ℝ) (ht : ∀ v, (typeRootedTree T v).resolventEdge < t),
      let parent : Matrix (Fin 2) (Fin 2) ℂ := typeRootMatrix T t ht false
      let child : Matrix (Fin 1) (Fin 1) ℂ := typeRootMatrix T t ht true
      let B₀ : Matrix (Fin 1) (Fin 2) ℂ := T.edge false (0 : Fin 2)
      let B₁ : Matrix (Fin 1) (Fin 2) ℂ := T.edge false (1 : Fin 2)
      parent.PosDef ∧ child.PosDef ∧ B₀ 0 1 = Complex.I ∧ B₁ 0 1 = 1 ∧
      child⁻¹ = (t:ℂ) • 1 ∧
      parent⁻¹ = (t:ℂ) • 1 - (B₀ᴴ * child * B₀ + B₁ᴴ * child * B₁) := by
  let T := rectangularSchurTree
  obtain ⟨t,ht⟩ := exists_typeRoot_parameter T
  let hEmpty : IsEmpty (T.Child true) := inferInstanceAs (IsEmpty Empty)
  refine ⟨t,ht,typeRootMatrix_posDef T t ht false,typeRootMatrix_posDef T t ht true,rfl,rfl,
    @rootInverseSchur_isolated T t ht true hEmpty,?_⟩
  have he := (rootInverseSchur T t ht false).2.2.2
  let row (e : Fin 2) : Matrix (Fin 1) (Fin 2) ℂ := T.edge false e
  let child : Matrix (Fin 1) (Fin 1) ℂ := typeRootMatrix T t ht true
  change (typeRootMatrix T t ht false)⁻¹ = (t:ℂ) • (1 : Matrix (Fin 2) (Fin 2) ℂ) -
    ∑ e : Fin 2, (row e)ᴴ * child * row e at he
  rw [Fin.sum_univ_two] at he
  exact he

end
end AnisotropicBarriers
