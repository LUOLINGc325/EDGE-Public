import MatrixDiscrepancyTypedLocallyFiniteWordTree
import MatrixDiscrepancyBoundedSelfAdjointTreeAdjacency
import MatrixDiscrepancyDependentTreeHilbertDirectSumAndFiniteSections

open Matrix
open scoped BigOperators
namespace AnisotropicBarriers
noncomputable section
local instance (α : Type*) : DecidableEq α := Classical.decEq α

namespace treeModel
variable (T : treeModel) (v : T.TypeLabel)

/-- Each component remembers the actual first child label, even when different
labels have the same target type. -/
abbrev ChildWords := Σ e : T.Child v, T.Word (T.target v e)

/-- The root and the disjoint union of labelled child words form all vertices. -/
def rootChildJoin : Unit ⊕ T.ChildWords v → T.Word v
  | Sum.inl _ => T.root v
  | Sum.inr ⟨e, w⟩ => T.prepend e w

theorem prepend_ne_root (e : T.Child v) (w : T.Word (T.target v e)) :
    T.prepend e w ≠ T.root v := by
  intro h
  have hh := congrArg T.level h
  simp at hh

theorem rootChildJoin_injective : Function.Injective (T.rootChildJoin v) := by
  intro x y h
  cases x with
  | inl x =>
    cases x
    cases y with
    | inl y => cases y; rfl
    | inr y =>
      rcases y with ⟨e, w⟩
      exact (T.prepend_ne_root v e w h.symm).elim
  | inr x =>
    rcases x with ⟨e, w⟩
    cases y with
    | inl y =>
      cases y
      exact (T.prepend_ne_root v e w h).elim
    | inr y =>
      rcases y with ⟨f, z⟩
      have he : e = f := T.prepend_label_unique w z h
      subst f
      have hz : w = z := T.prepend_injective e h
      subst z
      rfl

theorem rootChildJoin_surjective : Function.Surjective (T.rootChildJoin v) := by
  intro w
  by_cases h : w = T.root v
  · exact ⟨Sum.inl (), h.symm⟩
  · obtain ⟨e, tail, htail⟩ := T.exists_firstChild w h
    exact ⟨Sum.inr ⟨e, tail⟩, htail.symm⟩

/-- Exact set-theoretic root-plus-children decomposition. -/
def rootChildWordEquiv : T.Word v ≃ Unit ⊕ T.ChildWords v :=
  (Equiv.ofBijective (T.rootChildJoin v) ⟨T.rootChildJoin_injective v, T.rootChildJoin_surjective v⟩).symm

@[simp] theorem rootChildWordEquiv_root : T.rootChildWordEquiv v (T.root v) = Sum.inl () := by
  change (Equiv.ofBijective (T.rootChildJoin v) _).symm (T.rootChildJoin v (Sum.inl ())) = _
  have h := (Equiv.ofBijective (T.rootChildJoin v)
    ⟨T.rootChildJoin_injective v, T.rootChildJoin_surjective v⟩).symm_apply_apply
      (Sum.inl () : Unit ⊕ T.ChildWords v)
  exact h

@[simp] theorem rootChildWordEquiv_prepend (e : T.Child v) (w : T.Word (T.target v e)) :
    T.rootChildWordEquiv v (T.prepend e w) = Sum.inr ⟨e,w⟩ := by
  change (Equiv.ofBijective (T.rootChildJoin v) _).symm (T.rootChildJoin v (Sum.inr ⟨e,w⟩)) = _
  have h := (Equiv.ofBijective (T.rootChildJoin v)
    ⟨T.rootChildJoin_injective v, T.rootChildJoin_surjective v⟩).symm_apply_apply
      (Sum.inr ⟨e,w⟩ : Unit ⊕ T.ChildWords v)
  exact h

/-- Prefixing preserves the exact dependent fibre type, and hence its dimension. -/
theorem prepend_fibre_type (e : T.Child v) (w : T.Word (T.target v e)) :
    T.vertexType (T.prepend e w) = T.vertexType w := T.vertexType_prepend e w

/-- Subtrees are disjoint for different child labels, even for coincident targets. -/
theorem childSubtree_disjoint {e f : T.Child v} (h : e ≠ f)
    (w : T.Word (T.target v e)) (z : T.Word (T.target v f)) :
    T.prepend e w ≠ T.prepend f z := by
  intro heq
  exact h (T.prepend_label_unique w z heq)

/-- If there are no children the root is the only vertex. -/
theorem word_eq_root_of_no_children [IsEmpty (T.Child v)] (w : T.Word v) : w = T.root v := by
  by_contra h
  obtain ⟨e, tail, _⟩ := T.exists_firstChild w h
  exact isEmptyElim e

end treeModel

namespace treeHilbertModel
variable (H : treeHilbertModel)

/-- The child root retains its label even if another edge has the same target. -/
abbrev childCopy (e : H.tree.Child H.rootType) : treeHilbertModel :=
  ⟨H.tree, H.tree.target H.rootType e⟩

/-- A child-fibre embedding into its exact prefixed parent vertex. -/
def childFibreEmbedding (e : H.tree.Child H.rootType) (w : (H.childCopy e).Vertex) :
    (H.childCopy e).Fiber w →ₗᵢ[ℂ] H.Space := by
  change H.Fiber (H.tree.prepend e w) →ₗᵢ[ℂ] H.Space
  refine ⟨(H.vertexEmbedding (H.tree.prepend e w)).toLinearMap, ?_⟩
  intro x
  exact lp.norm_single (by norm_num) _ x

/-- Distinct prefixed vertices contribute mutually orthogonal fibres. -/
theorem childFibreEmbedding_orthogonal (e : H.tree.Child H.rootType) :
    OrthogonalFamily ℂ (H.childCopy e).Fiber (H.childFibreEmbedding e) := by
  intro w z hn x y
  have hp : H.tree.prepend e w ≠ H.tree.prepend e z := by
    intro hh
    exact hn (H.tree.prepend_injective e hh)
  change inner ℂ (lp.single 2 (H.tree.prepend e w) x : H.Space)
    (lp.single 2 (H.tree.prepend e z) y) = 0
  have hi := lp.inner_single_left (𝕜 := ℂ) (G := H.Fiber) (H.tree.prepend e w) x
    (lp.single 2 (H.tree.prepend e z) y)
  have hz : (lp.single 2 (H.tree.prepend e z) y : H.Space) (H.tree.prepend e w) = 0 :=
    lp.single_apply_ne (E := H.Fiber) 2 (H.tree.prepend e z) y hp
  rw [hz] at hi
  have hx0 : inner ℂ x (0 : (H.childCopy e).Fiber w) = 0 := inner_zero_right x
  exact hi.trans hx0

/-- The child subtree embeds isometrically into the actual dependent ℓ² space. -/
def childSubtreeIsometry (e : H.tree.Child H.rootType) : (H.childCopy e).Space →ₗᵢ[ℂ] H.Space :=
  (H.childFibreEmbedding_orthogonal e).linearIsometry

theorem childSubtreeIsometry_single (e : H.tree.Child H.rootType)
    (w : (H.childCopy e).Vertex) (x : (H.childCopy e).Fiber w) :
    H.childSubtreeIsometry e (lp.single 2 w x) =
      H.vertexEmbedding (H.tree.prepend e w) x := by
  exact (H.childFibreEmbedding_orthogonal e).linearIsometry_apply_single x

/-- Distinct labelled child copies have orthogonal embedded vertex fibres. -/
theorem childSubtree_single_orthogonal {e f : H.tree.Child H.rootType} (hef : e ≠ f)
    (w : (H.childCopy e).Vertex) (z : (H.childCopy f).Vertex)
    (x : (H.childCopy e).Fiber w) (y : (H.childCopy f).Fiber z) :
    inner ℂ (H.childSubtreeIsometry e (lp.single 2 w x))
      (H.childSubtreeIsometry f (lp.single 2 z y)) = 0 := by
  rw [H.childSubtreeIsometry_single, H.childSubtreeIsometry_single]
  have hp : H.tree.prepend e w ≠ H.tree.prepend f z :=
    H.tree.childSubtree_disjoint H.rootType hef w z
  change inner ℂ (lp.single 2 (H.tree.prepend e w) x : H.Space)
    (lp.single 2 (H.tree.prepend f z) y) = 0
  have hi := lp.inner_single_left (𝕜 := ℂ) (G := H.Fiber) (H.tree.prepend e w) x
    (lp.single 2 (H.tree.prepend f z) y)
  have hz : (lp.single 2 (H.tree.prepend f z) y : H.Space) (H.tree.prepend e w) = 0 :=
    lp.single_apply_ne (E := H.Fiber) 2 (H.tree.prepend f z) y hp
  rw [hz] at hi
  have hx0 : inner ℂ x (0 : (H.childCopy e).Fiber w) = 0 := inner_zero_right x
  exact hi.trans hx0

end treeHilbertModel
end
end AnisotropicBarriers


open Matrix
open scoped BigOperators
namespace AnisotropicBarriers.treeHilbertModel
noncomputable section
local instance (α : Type*) : DecidableEq α := Classical.decEq _
set_option maxHeartbeats 1000000
set_option backward.isDefEq.respectTransparency false
variable (H : treeHilbertModel)

abbrev branchIn (e : H.tree.Child H.rootType) := (H.childSubtreeIsometry e).toContinuousLinearMap

theorem branch_vertex (e : H.tree.Child H.rootType) (w : (H.childCopy e).Vertex) :
    (H.branchIn e) ∘L (H.childCopy e).vertexEmbedding w = H.vertexEmbedding (H.tree.prepend e w) := by
  apply ContinuousLinearMap.ext
  exact H.childSubtreeIsometry_single e w

theorem branch_read (e : H.tree.Child H.rootType) (x : H.Space) (w : (H.childCopy e).Vertex) :
    (H.branchIn e).adjoint x w = x (H.tree.prepend e w) := by
  have he := congrArg (fun A => (ContinuousLinearMap.adjoint A) x) (H.branch_vertex e w)
  rw [ContinuousLinearMap.adjoint_comp] at he
  calc
    _ = ((H.childCopy e).vertexEmbedding w).adjoint ((H.branchIn e).adjoint x) :=
      (DFunLike.congr_fun ((H.childCopy e).vertexEmbedding_adjoint w) _).symm
    _ = (H.vertexEmbedding (H.tree.prepend e w)).adjoint x := he
    _ = _ := DFunLike.congr_fun (H.vertexEmbedding_adjoint (H.tree.prepend e w)) x

theorem vertex_ext {E : Type*} [NormedAddCommGroup E] [NormedSpace ℂ E]
    (A B : H.Space →L[ℂ] E) (hs : ∀ w x, A (H.vertexEmbedding w x) = B (H.vertexEmbedding w x)) :
    A = B := by
  apply ContinuousLinearMap.ext
  intro x
  have h := lp.hasSum_single (E := H.Fiber) (p := 2) (by norm_num) x
  have he : (fun i => A (lp.single 2 i (x i))) = (fun i => B (lp.single 2 i (x i))) :=
    funext fun i => hs i (x i)
  have ha := A.hasSum h
  rw [he] at ha
  exact ha.unique (B.hasSum h)

theorem cross_read {e f : H.tree.Child H.rootType} (he : e ≠ f) :
    (H.branchIn e).adjoint ∘L H.branchIn f = 0 := by
  apply (H.childCopy f).vertex_ext
  intro w x
  apply lp.ext
  funext z
  change (H.branchIn e).adjoint (H.childSubtreeIsometry f (lp.single 2 w x)) z = 0
  rw [H.branch_read,H.childSubtreeIsometry_single]
  exact lp.single_apply_ne (E := H.Fiber) _ _ _ (H.tree.childSubtree_disjoint _ he z w)

theorem branch_reads_root (e : H.tree.Child H.rootType) (x : H.tree.Fiber H.rootType) :
    (H.branchIn e).adjoint (H.rootEmbedding x) = 0 := by
  apply lp.ext
  funext w
  rw [H.branch_read]
  exact lp.single_apply_ne (E := H.Fiber) 2 _ _ (H.tree.prepend_ne_root _ e w)

def SplitPiece : Option (H.tree.Child H.rootType) → Type
  | none => H.tree.Fiber H.rootType
  | some e => (H.childCopy e).Space

instance splitNorm (i : Option (H.tree.Child H.rootType)) : NormedAddCommGroup (H.SplitPiece i) := by
  cases i <;> unfold SplitPiece <;> infer_instance
instance splitInner (i : Option (H.tree.Child H.rootType)) : InnerProductSpace ℂ (H.SplitPiece i) := by
  cases i <;> unfold SplitPiece <;> infer_instance
instance splitComplete (i : Option (H.tree.Child H.rootType)) : CompleteSpace (H.SplitPiece i) := by
  cases i <;> unfold SplitPiece <;> infer_instance

def splitIn : (i : Option (H.tree.Child H.rootType)) → H.SplitPiece i →ₗᵢ[ℂ] H.Space
  | none => ⟨H.rootEmbedding.toLinearMap, fun x => lp.norm_single (E := H.Fiber) (p := 2) (by norm_num) (H.tree.root H.rootType) x⟩
  | some e => H.childSubtreeIsometry e

theorem splitOrthogonal : OrthogonalFamily ℂ H.SplitPiece H.splitIn := by
  intro i j hij x y
  cases i with
  | none =>
    cases j with
    | none => exact (hij rfl).elim
    | some f =>
       change inner ℂ (H.rootEmbedding x) (H.branchIn f y) = 0
       rw [← ContinuousLinearMap.adjoint_inner_left,H.branch_reads_root,inner_zero_left]
  | some e =>
    cases j with
    | none =>
       change inner ℂ (H.branchIn e x) (H.rootEmbedding y) = 0
       rw [← ContinuousLinearMap.adjoint_inner_right,H.branch_reads_root,inner_zero_right]
    | some f =>
       change inner ℂ (H.branchIn e x) (H.branchIn f y) = 0
       rw [← ContinuousLinearMap.adjoint_inner_right]
       have he := DFunLike.congr_fun (H.cross_read (fun h => hij (congrArg some h))) y
       change (H.branchIn e).adjoint (H.branchIn f y) = 0 at he
       rw [he,inner_zero_right]

theorem splitTotal : IsHilbertSum ℂ H.SplitPiece H.splitIn := by
  apply IsHilbertSum.mk H.splitOrthogonal
  let S := ⨆ i, LinearMap.range (H.splitIn i).toLinearMap
  have hle : H.finiteSections ≤ S := by
    apply Submodule.span_le.mpr
    rintro _ ⟨⟨w,x⟩,rfl⟩
    by_cases h : w = H.tree.root H.rootType
    · subst w
      exact (le_iSup (fun i => LinearMap.range (H.splitIn i).toLinearMap) none)
        (show H.rootEmbedding x ∈ LinearMap.range (H.splitIn none).toLinearMap from ⟨x,rfl⟩)
    · obtain ⟨e,z,he⟩ := H.tree.exists_firstChild w h
      subst w
      exact (le_iSup (fun i => LinearMap.range (H.splitIn i).toLinearMap) (some e))
        ⟨(H.childCopy e).vertexEmbedding z x,H.childSubtreeIsometry_single e z x⟩
  intro x _
  exact closure_minimal (s := (H.finiteSections : Set H.Space)) (t := (S.topologicalClosure : Set H.Space))
    (fun _ hx => S.le_topologicalClosure (hle hx)) S.isClosed_topologicalClosure (H.finiteSections_dense x)

def rootBlocksUnitary : H.Space ≃ₗᵢ[ℂ] lp H.SplitPiece 2 := H.splitTotal.linearIsometryEquiv

@[simp] theorem rootBlocksUnitary_symm_single (i : Option (H.tree.Child H.rootType)) (x : H.SplitPiece i) :
    H.rootBlocksUnitary.symm (lp.single 2 i x) = H.splitIn i x :=
  H.splitTotal.linearIsometryEquiv_symm_apply_single x

theorem sum_ball_root_children {M : Type*} [AddCommMonoid M] (n : ℕ) (f : H.Vertex → M) :
    ∑ w ∈ H.ballVertices (n+1), f w = f (H.tree.root H.rootType) +
      ∑ e : H.tree.Child H.rootType, ∑ w ∈ (H.childCopy e).ballVertices n, f (H.tree.prepend e w) := by
  let J : Unit ⊕ H.tree.ChildWords H.rootType ↪ H.Vertex :=
    ⟨H.tree.rootChildJoin H.rootType,H.tree.rootChildJoin_injective H.rootType⟩
  let S := (Finset.univ : Finset Unit).disjSum
    ((Finset.univ : Finset (H.tree.Child H.rootType)).sigma (fun e => (H.childCopy e).ballVertices n))
  have hS : H.ballVertices (n+1) = S.map J := by
    ext w
    obtain ⟨a,rfl⟩ := H.tree.rootChildJoin_surjective H.rootType w
    change H.tree.rootChildJoin H.rootType a ∈ H.ballVertices (n+1) ↔ J a ∈ Finset.map J S
    rw [Finset.mem_map',H.mem_ballVertices]
    cases a with
    | inl u => cases u; simp [treeModel.rootChildJoin,S]
    | inr a =>
      obtain ⟨e,v⟩ := a
      simp [treeModel.rootChildJoin,S,Finset.mem_sigma,mem_ballVertices,childCopy]
  rw [hS,Finset.sum_map]
  dsimp only [S]
  rw [Finset.sum_disjSum,Finset.sum_sigma]
  simp [J,treeModel.rootChildJoin]

theorem transfer_prefix (e : H.tree.Child H.rootType) (w : (H.childCopy e).Vertex)
    (f : H.tree.Child (H.tree.vertexType w)) :
    H.edgeTransfer (H.tree.prepend e w) f =
      H.branchIn e ∘L (H.childCopy e).edgeTransfer w f ∘L (H.branchIn e).adjoint := by
  rw [edgeTransfer,edgeTransfer,← H.vertexEmbedding_adjoint,← (H.childCopy e).vertexEmbedding_adjoint]
  change H.vertexEmbedding (H.tree.prepend e (H.tree.child w f)) ∘L
    (H.childCopy e).childEdge w f ∘L (H.vertexEmbedding (H.tree.prepend e w)).adjoint = _
  rw [← H.branch_vertex e (H.tree.child w f),← H.branch_vertex e w,ContinuousLinearMap.adjoint_comp]
  simp only [ContinuousLinearMap.comp_assoc]
  rfl

theorem transferBack_prefix (e : H.tree.Child H.rootType) (w : (H.childCopy e).Vertex)
    (f : H.tree.Child (H.tree.vertexType w)) :
    H.edgeTransferBack (H.tree.prepend e w) f =
      H.branchIn e ∘L (H.childCopy e).edgeTransferBack w f ∘L (H.branchIn e).adjoint := by
  rw [← H.edgeTransfer_adjoint,← (H.childCopy e).edgeTransfer_adjoint,H.transfer_prefix]
  simp only [ContinuousLinearMap.adjoint_comp,ContinuousLinearMap.adjoint_adjoint,ContinuousLinearMap.comp_assoc]

def branchRootB (e : H.tree.Child H.rootType) :
    H.tree.Fiber H.rootType →L[ℂ] (H.childCopy e).Space :=
  (H.childCopy e).rootEmbedding ∘L H.tree.edgeMap H.rootType e

theorem transfer_root (e : H.tree.Child H.rootType) :
    H.edgeTransfer (H.tree.root H.rootType) e =
      H.branchIn e ∘L H.branchRootB e ∘L H.rootEmbedding.adjoint := by
  rw [edgeTransfer,← H.vertexEmbedding_adjoint]
  change H.vertexEmbedding (H.tree.prepend e (H.tree.root (H.tree.target H.rootType e))) ∘L
    H.tree.edgeMap H.rootType e ∘L H.rootEmbedding.adjoint = _
  rw [← H.branch_vertex e (H.tree.root (H.tree.target H.rootType e))]
  simp only [branchRootB,rootEmbedding,ContinuousLinearMap.comp_assoc]

theorem transferBack_root (e : H.tree.Child H.rootType) :
    H.edgeTransferBack (H.tree.root H.rootType) e =
      H.rootEmbedding ∘L (H.branchRootB e).adjoint ∘L (H.branchIn e).adjoint := by
  rw [← H.edgeTransfer_adjoint,H.transfer_root]
  simp only [ContinuousLinearMap.adjoint_comp,ContinuousLinearMap.adjoint_adjoint,ContinuousLinearMap.comp_assoc]

def rootOffDiagonal : H.Space →L[ℂ] H.Space :=
  ∑ e : H.tree.Child H.rootType, ((H.branchIn e ∘L H.branchRootB e ∘L H.rootEmbedding.adjoint) +
    (H.rootEmbedding ∘L (H.branchRootB e).adjoint ∘L (H.branchIn e).adjoint))

theorem finite_root_blocks (n : ℕ) :
    H.finiteAdjacency (n+1) = H.rootOffDiagonal +
      ∑ e : H.tree.Child H.rootType, H.branchIn e ∘L (H.childCopy e).finiteAdjacency n ∘L (H.branchIn e).adjoint := by
  rw [finiteAdjacency,H.sum_ball_root_children]
  congr 1
  · simp only [rootOffDiagonal,H.transfer_root,H.transferBack_root]
    rfl
  · apply Finset.sum_congr rfl
    intro e _
    apply ContinuousLinearMap.ext
    intro x
    simp only [finiteAdjacency,ContinuousLinearMap.comp_apply,_root_.sum_apply,_root_.add_apply,
      map_sum,map_add,H.transfer_prefix,H.transferBack_prefix,ContinuousLinearMap.comp_apply]
    rfl

theorem actual_root_blocks :
    H.treeAdjacency = H.rootOffDiagonal +
      ∑ e : H.tree.Child H.rootType, H.branchIn e ∘L (H.childCopy e).treeAdjacency ∘L (H.branchIn e).adjoint := by
  symm
  apply H.treeAdjacency_unique
  intro x
  obtain ⟨n,hn⟩ := H.finiteSections_bounded x.val x.property
  have hx : x.val ∈ H.ballSection (n+1) := fun w hw => hn w (by omega)
  have hc (e : H.tree.Child H.rootType) : (H.branchIn e).adjoint x.val ∈ (H.childCopy e).ballSection n := by
    intro w hw
    rw [H.branch_read]
    exact hx (H.tree.prepend e w) (by rw [H.tree.level_prepend]; exact Nat.succ_lt_succ hw)
  rw [← H.treeAdjacency_finiteAction,(treeBounded H).1 _ _ hx,H.finite_root_blocks]
  simp only [_root_.add_apply,_root_.sum_apply,ContinuousLinearMap.comp_apply]
  congr 1
  apply Finset.sum_congr rfl
  intro e _
  rw [(treeBounded (H.childCopy e)).1 _ _ (hc e)]

end
end AnisotropicBarriers.treeHilbertModel
open Matrix
open scoped BigOperators
namespace AnisotropicBarriers.treeHilbertModel
noncomputable section
local instance (α : Type*) : DecidableEq α := Classical.decEq _
set_option maxHeartbeats 600000
set_option backward.isDefEq.respectTransparency false
variable (H : treeHilbertModel)

theorem unitary_piece (i : Option (H.tree.Child H.rootType)) (x : H.SplitPiece i) :
    H.rootBlocksUnitary (H.splitIn i x) = lp.single 2 i x := by
  apply H.rootBlocksUnitary.symm.injective
  rw [H.rootBlocksUnitary.symm_apply_apply,H.rootBlocksUnitary_symm_single]

theorem unitary_root (x : H.tree.Fiber H.rootType) :
    H.rootBlocksUnitary (H.rootEmbedding x) = lp.single 2 none x := H.unitary_piece none x

theorem unitary_branch (e : H.tree.Child H.rootType) (x : (H.childCopy e).Space) :
    H.rootBlocksUnitary (H.branchIn e x) = lp.single 2 (some e) x := H.unitary_piece (some e) x

theorem unitary_read (i : Option (H.tree.Child H.rootType)) (x : H.Space) :
    H.rootBlocksUnitary x i = (H.splitIn i).toContinuousLinearMap.adjoint x := by
  apply ext_inner_left ℂ
  intro t
  calc
    inner ℂ t (H.rootBlocksUnitary x i) =
        inner ℂ (lp.single 2 i t : lp H.SplitPiece 2) (H.rootBlocksUnitary x) := (lp.inner_single_left _ _ _).symm
    _ = inner ℂ (H.splitIn i t) x := by rw [← H.unitary_piece i t,H.rootBlocksUnitary.inner_map_map]
    _ = _ := (ContinuousLinearMap.adjoint_inner_right (H.splitIn i).toContinuousLinearMap t x).symm

theorem unitary_read_root (x : H.Space) :
    H.rootBlocksUnitary x none = H.rootEmbedding.adjoint x := H.unitary_read none x
theorem unitary_read_child (e : H.tree.Child H.rootType) (x : H.Space) :
    H.rootBlocksUnitary x (some e) = (H.branchIn e).adjoint x := H.unitary_read (some e) x

private theorem childSingle_root (e : H.tree.Child H.rootType) (y : (H.childCopy e).Space) :
    (lp.single 2 (some e) y : lp H.SplitPiece 2) none = 0 := lp.single_apply_ne _ _ _ (by simp)
private theorem rootSingle_child (e : H.tree.Child H.rootType) (z : H.tree.Fiber H.rootType) :
    (lp.single 2 none z : lp H.SplitPiece 2) (some e) = 0 := lp.single_apply_ne _ _ _ (by simp)

private theorem sum_childSingle (e : H.tree.Child H.rootType) (y : (f : H.tree.Child H.rootType) → (H.childCopy f).Space) :
    (∑ f, (lp.single 2 (some f) (y f) : lp H.SplitPiece 2) (some e)) = y e := by
  rw [Finset.sum_eq_single e]
  · exact lp.single_apply_self _ _ _
  · intro f _ hf
    exact lp.single_apply_ne _ _ _ (fun h => hf (Option.some.inj h).symm)
  · simp

theorem block_root_coordinate (x : H.Space) :
    H.rootBlocksUnitary (H.treeAdjacency x) none =
      ∑ e : H.tree.Child H.rootType, (H.branchRootB e).adjoint (H.rootBlocksUnitary x (some e)) := by
  rw [H.actual_root_blocks]
  simp only [rootOffDiagonal,_root_.add_apply,_root_.sum_apply,ContinuousLinearMap.comp_apply,map_add,map_sum,
    H.unitary_root,H.unitary_branch,lp.coeFn_sum,lp.coeFn_add,Pi.add_apply,Finset.sum_apply,
    childSingle_root,lp.single_apply_self,zero_add,Finset.sum_const_zero,add_zero,H.unitary_read_child]

theorem block_child_coordinate (e : H.tree.Child H.rootType) (x : H.Space) :
    H.rootBlocksUnitary (H.treeAdjacency x) (some e) =
      H.branchRootB e (H.rootBlocksUnitary x none) +
        (H.childCopy e).treeAdjacency (H.rootBlocksUnitary x (some e)) := by
  rw [H.actual_root_blocks]
  simp only [rootOffDiagonal,_root_.add_apply,_root_.sum_apply,ContinuousLinearMap.comp_apply,map_add,map_sum,
    H.unitary_root,H.unitary_branch,lp.coeFn_sum,lp.coeFn_add,Pi.add_apply,Finset.sum_apply,
    rootSingle_child,add_zero,H.unitary_read_root,H.unitary_read_child]
  rw [H.sum_childSingle,H.sum_childSingle]

abbrev RootDeleted := H.rootEmbedding.adjoint.ker
instance rootDeleted_complete : CompleteSpace H.RootDeleted :=
  H.rootEmbedding.adjoint.isClosed_ker.completeSpace_coe

def deletedBranchIn (e : H.tree.Child H.rootType) : (H.childCopy e).Space →ₗᵢ[ℂ] H.RootDeleted where
  toLinearMap := (H.branchIn e).toLinearMap.codRestrict H.RootDeleted (fun x => by
    change H.rootEmbedding.adjoint (H.branchIn e x) = 0
    rw [← H.unitary_read_root,H.unitary_branch,H.childSingle_root])
  norm_map' := (H.childSubtreeIsometry e).norm_map

theorem deletedOrthogonal : OrthogonalFamily ℂ (fun e => (H.childCopy e).Space) H.deletedBranchIn := by
  intro e f hef x y
  exact H.splitOrthogonal (i := some e) (j := some f) (fun h => hef (Option.some.inj h)) x y

theorem deletedTotal : IsHilbertSum ℂ (fun e => (H.childCopy e).Space) H.deletedBranchIn := by
  apply IsHilbertSum.mk H.deletedOrthogonal
  intro x _
  let S := ⨆ e, LinearMap.range (H.deletedBranchIn e).toLinearMap
  apply S.le_topologicalClosure
  have h := H.splitTotal.linearIsometryEquiv_symm_apply (H.rootBlocksUnitary x.val)
  change H.rootBlocksUnitary.symm (H.rootBlocksUnitary x.val) = _ at h
  rw [H.rootBlocksUnitary.symm_apply_apply,tsum_fintype,Fintype.sum_option] at h
  have hx : H.rootBlocksUnitary x.val none = 0 := (H.unitary_read_root x.val).trans x.property
  rw [hx,map_zero,zero_add] at h
  have he : x = ∑ e, H.deletedBranchIn e (H.rootBlocksUnitary x.val (some e)) := by
    apply Subtype.ext
    rw [Submodule.coe_sum]
    exact h.trans (Finset.sum_congr rfl (fun _ _ => rfl))
  rw [he]
  exact Submodule.sum_mem S (fun e _ => (le_iSup (fun e => LinearMap.range (H.deletedBranchIn e).toLinearMap) e)
    ⟨_,rfl⟩)

def deleteRootUnitary : H.RootDeleted ≃ₗᵢ[ℂ] lp (fun e => (H.childCopy e).Space) 2 :=
  H.deletedTotal.linearIsometryEquiv

theorem deleteRootUnitary_symm_single (e : H.tree.Child H.rootType) (y : (H.childCopy e).Space) :
    (H.deleteRootUnitary.symm (lp.single 2 e y)).val = H.branchIn e y :=
  congrArg Subtype.val (H.deletedTotal.linearIsometryEquiv_symm_apply_single y)

theorem isolated_root_blocks [IsEmpty (H.tree.Child H.rootType)] : H.treeAdjacency = 0 := by
  rw [H.actual_root_blocks]
  simp [rootOffDiagonal]

theorem deleted_unitary_read (x : H.RootDeleted) (e : H.tree.Child H.rootType) :
    H.deleteRootUnitary x e = H.rootBlocksUnitary x.val (some e) := by
  apply ext_inner_left ℂ
  intro t
  have he : H.deleteRootUnitary (H.deletedBranchIn e t) = lp.single 2 e t := by
    apply H.deleteRootUnitary.symm.injective
    rw [H.deleteRootUnitary.symm_apply_apply]
    exact (H.deletedTotal.linearIsometryEquiv_symm_apply_single t).symm
  calc
    inner ℂ t (H.deleteRootUnitary x e) =
      inner ℂ (lp.single 2 e t : lp (fun j => (H.childCopy j).Space) 2) (H.deleteRootUnitary x) :=
      (lp.inner_single_left (𝕜 := ℂ) (G := fun j : H.tree.Child H.rootType => (H.childCopy j).Space) e t (H.deleteRootUnitary x)).symm
    _ = inner ℂ (H.deletedBranchIn e t) x := by rw [← he,H.deleteRootUnitary.inner_map_map]
    _ = inner ℂ (H.branchIn e t) x.val := rfl
    _ = _ := by rw [H.unitary_read_child,ContinuousLinearMap.adjoint_inner_right]

def deleteRootCompression : H.RootDeleted →L[ℂ] H.RootDeleted :=
  (((ContinuousLinearMap.id ℂ H.Space - H.rootEmbedding ∘L H.rootEmbedding.adjoint) ∘L
      H.treeAdjacency ∘L H.RootDeleted.subtypeL)).codRestrict H.RootDeleted (by
    intro x
    change H.rootEmbedding.adjoint (H.treeAdjacency x.val -
      H.rootEmbedding (H.rootEmbedding.adjoint (H.treeAdjacency x.val))) = 0
    rw [map_sub,← H.unitary_read_root (H.rootEmbedding _),H.unitary_root,lp.single_apply_self,sub_self])

theorem deleted_adjacency_blocks (x : H.RootDeleted) (e : H.tree.Child H.rootType) :
    H.deleteRootUnitary (H.deleteRootCompression x) e =
    (H.childCopy e).treeAdjacency (H.deleteRootUnitary x e) := by
  rw [H.deleted_unitary_read,H.deleted_unitary_read]
  change H.rootBlocksUnitary (H.treeAdjacency x.val - H.rootEmbedding _) (some e) = _
  rw [map_sub,H.unitary_root]
  change H.rootBlocksUnitary (H.treeAdjacency x.val) (some e) -
    (lp.single 2 none _ : lp H.SplitPiece 2) (some e) = _
  rw [H.rootSingle_child,sub_zero,H.block_child_coordinate,H.unitary_read_root]
  rw [show H.rootEmbedding.adjoint x.val = 0 from x.property,map_zero,zero_add]

theorem isolated_root_deleted [IsEmpty (H.tree.Child H.rootType)] : Subsingleton H.RootDeleted :=
  ⟨fun _ _ => H.deleteRootUnitary.injective (lp.ext (funext fun e => isEmptyElim e))⟩

end
end AnisotropicBarriers.treeHilbertModel

namespace AnisotropicBarriers
noncomputable section



theorem treeRootBlocks (H : treeHilbertModel) :
    (∀ i (t : H.SplitPiece i), H.rootBlocksUnitary.symm (lp.single 2 i t) = H.splitIn i t) ∧
    (∀ e (y : (H.childCopy e).Space),
      (H.deleteRootUnitary.symm (lp.single 2 e y)).val = H.branchIn e y) ∧
    (∀ e t, H.branchRootB e t =
      (H.childCopy e).rootEmbedding (H.tree.edgeMap H.rootType e t)) ∧
    (∀ x, H.rootBlocksUnitary (H.treeAdjacency x) none =
      ∑ e, (H.branchRootB e).adjoint (H.rootBlocksUnitary x (some e))) ∧
    (∀ e x, H.rootBlocksUnitary (H.treeAdjacency x) (some e) =
       H.branchRootB e (H.rootBlocksUnitary x none) +
       (H.childCopy e).treeAdjacency (H.rootBlocksUnitary x (some e))) ∧
    (∀ x e, H.deleteRootUnitary (H.deleteRootCompression x) e =
       (H.childCopy e).treeAdjacency (H.deleteRootUnitary x e)) ∧
    (IsEmpty (H.tree.Child H.rootType) → H.treeAdjacency = 0 ∧ Subsingleton H.RootDeleted) :=
  ⟨H.rootBlocksUnitary_symm_single,H.deleteRootUnitary_symm_single,fun _ _ => rfl,
    H.block_root_coordinate,H.block_child_coordinate,H.deleted_adjacency_blocks,
    fun h => ⟨@treeHilbertModel.isolated_root_blocks H h,@treeHilbertModel.isolated_root_deleted H h⟩⟩

end
end AnisotropicBarriers

namespace AnisotropicBarriers
noncomputable section
private def rootBlocksEmptyExample : treeModel where
  TypeLabel := Unit
  Child := fun _ => Empty
  target := fun _ e => nomatch e
  dim := fun _ => 1
  dim_pos := fun _ => by decide
  edge := fun _ e => nomatch e

private def rootBlocksParallelExample : treeModel where
  TypeLabel := Unit
  Child := fun _ => Fin 2
  target := fun _ _ => ()
  dim := fun _ => 1
  dim_pos := fun _ => by decide
  edge := fun _ _ => 1

example : let H : treeHilbertModel := ⟨rootBlocksEmptyExample,()⟩
    H.treeAdjacency = 0 ∧ Subsingleton H.RootDeleted := by
  let H : treeHilbertModel := ⟨rootBlocksEmptyExample,()⟩
  exact (treeRootBlocks H).2.2.2.2.2.2 (inferInstanceAs (IsEmpty Empty))

example : let H : treeHilbertModel := ⟨rootBlocksParallelExample,()⟩
    let e : H.tree.Child H.rootType := (0 : Fin 2)
    let f : H.tree.Child H.rootType := (1 : Fin 2)
    e ≠ f ∧ H.tree.target _ e = H.tree.target _ f ∧
    (∀ (x : (H.childCopy e).Space) (y : (H.childCopy f).Space), inner ℂ (H.branchIn e x) (H.branchIn f y) = 0) := by
  let H : treeHilbertModel := ⟨rootBlocksParallelExample,()⟩
  refine ⟨(by decide : (0 : Fin 2) ≠ 1),rfl,?_⟩
  intro x y
  exact H.splitOrthogonal (i := some (0 : Fin 2)) (j := some (1 : Fin 2)) (by decide : (some (0 : Fin 2)) ≠ some 1) x y

end
end AnisotropicBarriers
