import MatrixDiscrepancyWordFockAndLeftCreation
import MatrixDiscrepancyBoundedSelfAdjointTreeAdjacency
import MatrixDiscrepancyRectangularRankOneVarianceInterface
import MatrixDiscrepancyDependentTreeHilbertDirectSumAndFiniteSections
import Mathlib.Analysis.InnerProductSpace.TensorProduct
import Mathlib.Data.Matrix.ColumnRowPartitioned

open Matrix
open scoped BigOperators TensorProduct
namespace AnisotropicBarriers
noncomputable section
variable {ι : Type} {E F : Type*} [Fintype ι] [DecidableEq ι] [Fintype E] [Fintype F]
  [DecidableEq E] [DecidableEq F]

/-- The fixed coordinate equivalence only relabels the actual rectangular sum. -/
def circularIndex : (E ⊕ F) ≃ Fin (Fintype.card (E ⊕ F)) := Fintype.equivFin _

/-- The upper-right √variance-scaled rectangular edge. -/
def circularUpper (M : rectangleModel ι E F) (i : ι) : Matrix (E ⊕ F) (E ⊕ F) ℂ :=
  Matrix.fromBlocks 0 ((Real.sqrt (rectangleVariance M i) : ℂ) • rectangleCoefficient M i) 0 0

/-- The two labels of each generator carry upper and lower adjoint edges. -/
def circularTaggedEdge (M : rectangleModel ι E F) (a : FockLetter ι) :
    Matrix (E ⊕ F) (E ⊕ F) ℂ :=
  if a.2 = 0 then circularUpper M a.1 else (circularUpper M a.1)ᴴ

/-- The actual one-type tree with distinct labels and the required internal dimension. -/
def circularTree (M : rectangleModel ι E F) (hn : 0 < Fintype.card (E ⊕ F)) : treeModel where
  TypeLabel := Unit
  Child := fun _ => FockLetter ι
  target := fun _ _ => ()
  dim := fun _ => Fintype.card (E ⊕ F)
  dim_pos := fun _ => hn
  edge := fun _ a => Matrix.reindex circularIndex circularIndex (circularTaggedEdge M a)

@[simp] theorem circularTaggedEdge_zero (M : rectangleModel ι E F) (i : ι) :
    circularTaggedEdge M (i,0) = circularUpper M i := by
  simp [circularTaggedEdge]

@[simp] theorem circularTaggedEdge_one (M : rectangleModel ι E F) (i : ι) :
    circularTaggedEdge M (i,1) = (circularUpper M i)ᴴ := by
  simp [circularTaggedEdge]

theorem circularTaggedEdge_zeroVariance (M : rectangleModel ι E F) (i : ι)
    (h : rectangleVariance M i = 0) (a : Fin 2) : circularTaggedEdge M (i,a) = 0 := by
  fin_cases a <;> simp [circularTaggedEdge, circularUpper, h]

/-- The actual bounded self-adjoint tree operator exists on the dependent ℓ² space. -/
theorem circularTree_bounded (M : rectangleModel ι E F) (hn : 0 < Fintype.card (E ⊕ F)) :
    let H : treeHilbertModel := ⟨circularTree M hn, ()⟩
    H.treeAdjacency.adjoint = H.treeAdjacency ∧
      ‖H.treeAdjacency‖ ≤ (H.maximumDegree : ℝ) * (H.maximumEdgeNorm : ℝ) := by
  intro H
  exact ⟨(treeBounded H).2.1, (treeBounded H).2.2.1⟩

/-- Reversal converts left-prefix creation into a right-append operation. -/
theorem circular_reverse_prefix (a : FockLetter ι) (w : FockWord ι) :
    (a :: w).reverse = w.reverse ++ [a] := by simp

 
theorem circular_creation_delta (a : FockLetter ι) (w : FockWord ι) :
    fockCreation a (fockDelta w) = fockDelta (a :: w) := fockCreation_delta a w

/-- With no scalar labels the actual one-type tree has no child labels. -/
theorem circularTree_noAlphabet [IsEmpty ι] (M : rectangleModel ι E F)
    (hn : 0 < Fintype.card (E ⊕ F)) (v : (circularTree M hn).TypeLabel) :
    IsEmpty ((circularTree M hn).Child v) := by
  change IsEmpty (ι × Fin 2)
  exact ⟨fun p => isEmptyElim p.1⟩

/-- A concrete complex rectangular coefficient detects the upper-right polarity. -/
private def circularRectangularWitness : rectangleModel Unit Unit (Fin 2) where
  left := fun _ _ => 1 + Complex.I
  right := fun _ j => if j = 0 then 1 else 0
  law := fun _ => Convexity.StdSimplex.single 0

private theorem circularRectangularWitness_entry :
    rectangleCoefficient circularRectangularWitness () () 0 = 1 + Complex.I ∧
    rectangleCoefficient circularRectangularWitness () () 1 = 0 := by
  simp [rectangleCoefficient, circularRectangularWitness]

section WordCoordinates

abbrev circularHilbert (M : rectangleModel ι E F) (hn : 0 < Fintype.card (E ⊕ F)) :
    treeHilbertModel := ⟨circularTree M hn, ()⟩

variable (M : rectangleModel ι E F) (hn : 0 < Fintype.card (E ⊕ F))

private def circleStep : FockLetter ι ≃ (circularTree M hn).Step where
  toFun a := ⟨(), a⟩
  invFun a := a.2
  left_inv _ := rfl
  right_inv := by rintro ⟨⟨⟩, a⟩; rfl

omit [DecidableEq E] [DecidableEq F] in
private theorem circleValid (w : List (circularTree M hn).Step) :
    ∀ v, (circularTree M hn).Valid v w := by
  induction w with
  | nil => intro v; trivial
  | cons a w ih => intro v; exact ⟨@Subsingleton.elim Unit _ _ _, ih _⟩

private def circularRawWords : FockWord ι ≃ List (circularTree M hn).Step :=
  let reverse : FockWord ι ≃ FockWord ι :=
    { toFun := List.reverse, invFun := List.reverse
      left_inv := List.reverse_reverse, right_inv := List.reverse_reverse }
  reverse.trans (Equiv.listEquivOfEquiv (circleStep M hn))

/-- Reverse the word and tag each letter with its unique valid source type. -/
def circularWordEquiv : FockWord ι ≃ (circularHilbert M hn).Vertex where
  toFun w := ⟨circularRawWords M hn w, circleValid M hn _ _⟩
  invFun v := (circularRawWords M hn).symm v.1
  left_inv := (circularRawWords M hn).symm_apply_apply
  right_inv v := Subtype.ext ((circularRawWords M hn).apply_symm_apply v.1)

theorem circularWordEquiv_cons (a : FockLetter ι) (w : FockWord ι) :
    circularWordEquiv M hn (a :: w) = (circularTree M hn).child (circularWordEquiv M hn w) a := by
  apply Subtype.ext
  change (a :: w).reverse.map (circleStep M hn) = w.reverse.map (circleStep M hn) ++ [_]
  simp [circleStep, List.map_append]
  rfl

def circularPhysical :
    EuclideanSpace ℂ (E ⊕ F) ≃ₗᵢ[ℂ] EuclideanSpace ℂ (Fin (Fintype.card (E ⊕ F))) :=
  LinearIsometryEquiv.piLpCongrLeft 2 ℂ ℂ circularIndex

omit [DecidableEq E] [DecidableEq F] in
private theorem circularPhysical_apply (x : EuclideanSpace ℂ (E ⊕ F)) (j) :
    circularPhysical x j = x (circularIndex.symm j) := rfl

def circularPhysicalEdge (a : FockLetter ι) :=
  (Matrix.toEuclideanLin.trans LinearMap.toContinuousLinearMap) (circularTaggedEdge M a)

omit [DecidableEq E] [DecidableEq F] in
private theorem circleChildEdge (w : (circularHilbert M hn).Vertex) (a : FockLetter ι) :
    (circularHilbert M hn).childEdge w a = (circularTree M hn).edgeMap () a := by
  unfold treeHilbertModel.childEdge
  rfl

theorem circularPhysical_edge (w : (circularHilbert M hn).Vertex) (a : FockLetter ι)
    (x : EuclideanSpace ℂ (E ⊕ F)) :
    (circularHilbert M hn).childEdge w a (circularPhysical x) =
      circularPhysical (circularPhysicalEdge M a x) := by
  rw [circleChildEdge]
  apply PiLp.ext
  intro j
  change WithLp.ofLp ((circularTree M hn).edgeMap () a (circularPhysical x)) j = _
  have he := congrFun ((circularTree M hn).edgeMap_apply () a (circularPhysical x)) j
  refine he.trans ?_
  change (Matrix.reindex circularIndex circularIndex (circularTaggedEdge M a) *ᵥ
    WithLp.ofLp (circularPhysical x)) j = (circularTaggedEdge M a *ᵥ WithLp.ofLp x) (circularIndex.symm j)
  exact (Equiv.sum_comp circularIndex (fun i => circularTaggedEdge M a
    (circularIndex.symm j) (circularIndex.symm i) * (circularPhysical x) i)).symm.trans
      (Finset.sum_congr rfl (fun i _ => by simp [circularPhysical_apply]))

end WordCoordinates

section TensorCompletion

variable (K : Type*) [Fintype K] [DecidableEq K] (ι : Type)
abbrev circularTensor := EuclideanSpace ℂ K ⊗[ℂ] fockModel ι

private def circularTensorSynthesis :
    PiLp 2 (fun _ : K => fockModel ι) →ₗ[ℂ] circularTensor K ι where
  toFun y := ∑ i, (EuclideanSpace.basisFun K ℂ i) ⊗ₜ[ℂ] y i
  map_add' x y := by simp [TensorProduct.tmul_add, Finset.sum_add_distrib]
  map_smul' c x := by simp [TensorProduct.tmul_smul, Finset.smul_sum]

private theorem circularSynthesisInner (x y : PiLp 2 (fun _ : K => fockModel ι)) :
    inner ℂ (circularTensorSynthesis K ι x) (circularTensorSynthesis K ι y) = inner ℂ x y := by
  classical
  change inner ℂ (∑ i, _ ⊗ₜ[ℂ] x i) (∑ j, _ ⊗ₜ[ℂ] y j) = _
  simp only [sum_inner, inner_sum, TensorProduct.inner_tmul, PiLp.inner_apply,
    orthonormal_iff_ite.mp (EuclideanSpace.basisFun K ℂ).orthonormal]
  simp [ite_mul]

private theorem circularSynthesisSurj : Function.Surjective (circularTensorSynthesis K ι) := by
  intro z
  induction z using TensorProduct.inductionOn with
  | tmul x y =>
    refine ⟨WithLp.toLp 2 (fun i : K => x i • y), ?_⟩
    change (∑ i, (EuclideanSpace.basisFun K ℂ i) ⊗ₜ[ℂ] (x i • y)) = _
    simp_rw [← TensorProduct.smul_tmul]
    rw [← TensorProduct.sum_tmul]
    exact congrArg (· ⊗ₜ[ℂ] y) ((EuclideanSpace.basisFun K ℂ).sum_repr x)
  | add x y hx hy =>
    obtain ⟨x, rfl⟩ := hx
    obtain ⟨y, rfl⟩ := hy
    exact ⟨x+y, map_add _ _ _⟩

private def circularTensorEquiv :
    PiLp 2 (fun _ : K => fockModel ι) ≃ₗᵢ[ℂ] circularTensor K ι :=
  LinearIsometryEquiv.ofSurjective
    ((circularTensorSynthesis K ι).isometryOfInner (circularSynthesisInner K ι))
    (circularSynthesisSurj K ι)

/-- A finite physical factor makes the algebraic inner-product tensor complete. -/
instance circularTensorComplete : CompleteSpace (circularTensor K ι) :=
  (circularTensorEquiv K ι).toIsometryEquiv.completeSpace_iff.mp inferInstance

end TensorCompletion

section WordDecomposition

variable (M : rectangleModel ι E F) (hn : 0 < Fintype.card (E ⊕ F))

private def circularSummand (v : (circularHilbert M hn).Vertex) :
    (circularHilbert M hn).Fiber v →ₗᵢ[ℂ] circularTensor (E ⊕ F) ι := by
  change EuclideanSpace ℂ (Fin (Fintype.card (E ⊕ F))) →ₗᵢ[ℂ] circularTensor (E ⊕ F) ι
  exact {
    toFun z := circularPhysical.symm z ⊗ₜ[ℂ] fockDelta ((circularWordEquiv M hn).symm v)
    map_add' x y := by simp [TensorProduct.add_tmul]
    map_smul' c y := by simp [TensorProduct.smul_tmul']
    norm_map' z := by
      change ‖circularPhysical.symm z ⊗ₜ[ℂ] fockDelta ((circularWordEquiv M hn).symm v)‖ = ‖z‖
      rw [TensorProduct.norm_tmul, LinearIsometryEquiv.norm_map, ← fockBasis_apply,
      (fockBasis ι).orthonormal.norm_eq_one, mul_one] }

private theorem circularHilbertSum :
    IsHilbertSum ℂ (circularHilbert M hn).Fiber (circularSummand M hn) := by
  classical
  apply IsHilbertSum.mk
  · intro v u h x y
    change inner ℂ (_ ⊗ₜ[ℂ] fockDelta _) (_ ⊗ₜ[ℂ] fockDelta _) = 0
    rw [TensorProduct.inner_tmul, ← fockBasis_apply, ← fockBasis_apply]
    rw [(fockBasis ι).orthonormal.2 ((circularWordEquiv M hn).symm.injective.ne h), mul_zero]
  · let S := ⨆ v, LinearMap.range (circularSummand M hn v).toLinearMap
    intro z hz
    clear hz
    change z ∈ S.topologicalClosure
    induction z using TensorProduct.inductionOn with
    | tmul x y =>
      let L := TensorProduct.mkL ℂ (EuclideanSpace ℂ (E ⊕ F)) (fockModel ι) x
      have hsum := L.hasSum ((fockBasis ι).hasSum_repr y)
      apply mem_closure_of_tendsto hsum (Filter.Eventually.of_forall ?_)
      intro t
      apply S.sum_mem
      intro w _
      rw [map_smul]
      apply S.smul_mem
      apply (le_iSup (fun v => LinearMap.range (circularSummand M hn v).toLinearMap)
        (circularWordEquiv M hn w))
      refine ⟨circularPhysical x, ?_⟩
      change circularPhysical.symm (circularPhysical x) ⊗ₜ[ℂ]
        fockDelta ((circularWordEquiv M hn).symm (circularWordEquiv M hn w)) =
          x ⊗ₜ[ℂ] fockBasis ι w
      simp
    | add x y hx hy => exact S.topologicalClosure.add_mem hx hy

/-- The unitary from the complete finite-dimensional-fibre Hilbert tensor to the
actual dependent word-tree Hilbert space. -/
def circularUnitary : circularTensor (E ⊕ F) ι ≃ₗᵢ[ℂ] (circularHilbert M hn).Space :=
  (circularHilbertSum M hn).linearIsometryEquiv

@[simp] theorem circularUnitary_delta (w : FockWord ι) (x : EuclideanSpace ℂ (E ⊕ F)) :
    circularUnitary M hn (x ⊗ₜ[ℂ] fockDelta w) =
      (circularHilbert M hn).vertexEmbedding (circularWordEquiv M hn w) (circularPhysical x) := by
  classical
  apply (circularUnitary M hn).symm.injective
  rw [LinearIsometryEquiv.symm_apply_apply]
  change _ = (circularHilbertSum M hn).linearIsometryEquiv.symm (lp.single 2 _ _)
  refine Eq.trans ?_ ((circularHilbertSum M hn).linearIsometryEquiv_symm_apply_single
    (i := circularWordEquiv M hn w) (circularPhysical x)).symm
  change _ = circularPhysical.symm (circularPhysical x) ⊗ₜ[ℂ]
    fockDelta ((circularWordEquiv M hn).symm (circularWordEquiv M hn w))
  simp

end WordDecomposition

section FiniteTreeTests

namespace treeHilbertModel
variable (H : treeHilbertModel)

private def circularBallForward (n : ℕ) : H.Space →L[ℂ] H.Space :=
  ∑ w ∈ H.ballVertices n, ∑ e : H.tree.Child (H.tree.vertexType w), H.edgeTransfer w e

private theorem circularBallBoth (n : ℕ) :
    H.finiteAdjacency n = circularBallForward H n + (circularBallForward H n).adjoint := by
  simp [finiteAdjacency, circularBallForward, Finset.sum_add_distrib, edgeTransfer_adjoint]

private theorem circularBallSingle (n : ℕ) (w : H.Vertex) (x : H.Fiber w)
    (hw : H.tree.level w ≤ n) :
    circularBallForward H n (H.vertexEmbedding w x) =
      ∑ e : H.tree.Child (H.tree.vertexType w),
        H.vertexEmbedding (H.tree.child w e) (H.childEdge w e x) := by
  classical
  simp only [circularBallForward, _root_.sum_apply, edgeTransfer_apply]
  rw [Finset.sum_eq_single w]
  · simp [vertexEmbedding]
  · intro v hv h
    have hz : H.vertexEmbedding w x v = 0 := lp.single_apply_ne 2 w x h
    simp [hz]
  · exact fun hw' => False.elim (hw' ((H.mem_ballVertices _ _).2 hw))

private theorem circularSingleInBall (n : ℕ) (w : H.Vertex) (x : H.Fiber w)
    (hw : H.tree.level w ≤ n) : H.vertexEmbedding w x ∈ H.ballSection n := by
  classical
  intro v hv
  apply lp.single_apply_ne
  exact fun h => by subst v; omega

/-- A bounded forward operator specified on the point sections determines the full
self-adjoint adjacency, by finite truncation on each pair of test sections. -/
theorem circularAdjacency_of_forward (P : H.Space →L[ℂ] H.Space)
    (hp : ∀ (w : H.Vertex) (x : H.Fiber w), P (H.vertexEmbedding w x) =
      ∑ e : H.tree.Child (H.tree.vertexType w),
        H.vertexEmbedding (H.tree.child w e) (H.childEdge w e x)) :
    H.treeAdjacency = P + P.adjoint := by
  classical
  apply ContinuousLinearMap.ext_on (s := Set.range fun p : Σ w : H.Vertex, H.Fiber w =>
    H.vertexEmbedding p.1 p.2) H.finiteSections_dense
  rintro _ ⟨⟨w,x⟩, rfl⟩
  apply lp.ext
  funext v
  apply ext_inner_left ℂ
  intro y
  rw [← lp.inner_single_left (𝕜 := ℂ), ← lp.inner_single_left (𝕜 := ℂ)]
  change inner ℂ (H.vertexEmbedding v y) (H.treeAdjacency (H.vertexEmbedding w x)) =
    inner ℂ (H.vertexEmbedding v y) ((P + P.adjoint) (H.vertexEmbedding w x))
  let n := max (H.tree.level w) (H.tree.level v)
  have hw : H.tree.level w ≤ n := le_max_left _ _
  have hv : H.tree.level v ≤ n := le_max_right _ _
  rw [H.treeAdjacency_ball _ (circularSingleInBall H n w x hw), circularBallBoth]
  simp only [_root_.add_apply, inner_add_right, ContinuousLinearMap.adjoint_inner_right,
    hp, circularBallSingle H n w x hw, circularBallSingle H n v y hv]
end treeHilbertModel

end FiniteTreeTests

section RectangularDilation

private def circleMatrix {A B : Type*} [Fintype A] [Fintype B] [DecidableEq A] [DecidableEq B]
    (m : Matrix A B ℂ) : EuclideanSpace ℂ B →L[ℂ] EuclideanSpace ℂ A :=
  (Matrix.toEuclideanLin.trans LinearMap.toContinuousLinearMap) m

private theorem circleMatrix_mul {A B C : Type*} [Fintype A] [Fintype B] [Fintype C]
    [DecidableEq A] [DecidableEq B] [DecidableEq C] (m : Matrix A B ℂ) (n : Matrix B C ℂ) :
    circleMatrix (m*n) = circleMatrix m ∘L circleMatrix n := by
  apply ContinuousLinearMap.coe_inj.mp
  exact Matrix.toLpLin_mul 2 2 2 m n

private theorem circleMatrix_adjoint {K : Type*} [Fintype K] [DecidableEq K] (m : Matrix K K ℂ) :
    circleMatrix mᴴ = (circleMatrix m).adjoint := by
  exact map_star (Matrix.toEuclideanCLM (n:=K) (𝕜:=ℂ)) m

def circularForward (M : rectangleModel ι E F) : circularTensor (E ⊕ F) ι →L[ℂ] circularTensor (E ⊕ F) ι :=
  ∑ a : FockLetter ι, TensorProduct.mapL (circularPhysicalEdge M a) (fockCreation a)

private def circularTensorUpper (M : rectangleModel ι E F) :
    circularTensor (E ⊕ F) ι →L[ℂ] circularTensor (E ⊕ F) ι :=
  ∑ i, TensorProduct.mapL (circleMatrix (circularUpper M i))
    (fockCreation (i,0) + (fockCreation (i,1)).adjoint)

private theorem circularForward_both (M : rectangleModel ι E F) :
    circularForward M + (circularForward M).adjoint =
      circularTensorUpper M + (circularTensorUpper M).adjoint := by
  classical
  have hsum (f : ι → (circularTensor (E ⊕ F) ι →L[ℂ] circularTensor (E ⊕ F) ι)) :
      (∑ i, f i).adjoint = ∑ i, (f i).adjoint :=
    map_sum (ContinuousLinearMap.adjoint (𝕜:=ℂ) (E:=circularTensor (E ⊕ F) ι)
      (F:=circularTensor (E ⊕ F) ι)).toLinearEquiv.toAddEquiv _ _
  unfold circularForward circularTensorUpper
  simp only [Fintype.sum_prod_type, Fin.sum_univ_two, circularPhysicalEdge, circularTaggedEdge_zero,
    circularTaggedEdge_one, TensorProduct.mapL_add_right, hsum, ContinuousLinearMap.adjoint.map_add,
    ← Finset.sum_add_distrib]
  apply Finset.sum_congr rfl
  intro i _
  change (_ + TensorProduct.mapL (circleMatrix (circularUpper M i)ᴴ) _ +
    ((TensorProduct.mapL (circleMatrix (circularUpper M i)) _).adjoint +
      (TensorProduct.mapL (circleMatrix (circularUpper M i)ᴴ) _).adjoint)) = _
  simp only [circleMatrix_adjoint, TensorProduct.adjoint_mapL, ContinuousLinearMap.adjoint_adjoint]
  have shuffle (a b c d : circularTensor (E ⊕ F) ι →L[ℂ] circularTensor (E ⊕ F) ι) :
      (a+b)+(c+d) = (a+d)+(c+b) := by ac_rfl
  exact shuffle _ _ _ _

/-- The rectangular circular sum from the right physical tensor to the left. -/
def circularRectangular (M : rectangleModel ι E F) :
    circularTensor F ι →L[ℂ] circularTensor E ι :=
  ∑ i, TensorProduct.mapL (circleMatrix
    ((Real.sqrt (rectangleVariance M i) : ℂ) • rectangleCoefficient M i))
    (fockCreation (i,0) + (fockCreation (i,1)).adjoint)

/-- Upper-right embedding of a rectangular operator in the physical sum tensor. -/
def circularUpperBlock (B : circularTensor F ι →L[ℂ] circularTensor E ι) :
    circularTensor (E ⊕ F) ι →L[ℂ] circularTensor (E ⊕ F) ι :=
  TensorProduct.mapL (circleMatrix (Matrix.fromRows (1 : Matrix E E ℂ) (0 : Matrix F E ℂ)))
    (ContinuousLinearMap.id ℂ (fockModel ι)) ∘L B ∘L
  TensorProduct.mapL (circleMatrix (Matrix.fromCols (0 : Matrix F E ℂ) (1 : Matrix F F ℂ)))
    (ContinuousLinearMap.id ℂ (fockModel ι))

def circularDilation (B : circularTensor F ι →L[ℂ] circularTensor E ι) :=
  circularUpperBlock B + (circularUpperBlock B).adjoint

omit [DecidableEq ι] in
private theorem circularUpper_embed (M : rectangleModel ι E F) :
    circularUpperBlock (circularRectangular M) = circularTensorUpper M := by
  unfold circularUpperBlock circularRectangular circularTensorUpper
  rw [ContinuousLinearMap.finsetSum_comp, ContinuousLinearMap.comp_finsetSum]
  apply Finset.sum_congr rfl
  intro i _
  rw [← TensorProduct.mapL_comp, ← TensorProduct.mapL_comp, ← circleMatrix_mul, ← circleMatrix_mul]
  have hb (A : Matrix E F ℂ) : Matrix.fromRows (1 : Matrix E E ℂ) (0 : Matrix F E ℂ) *
      (A * Matrix.fromCols (0 : Matrix F E ℂ) (1 : Matrix F F ℂ)) =
      Matrix.fromBlocks 0 A 0 0 := by
    rw [← Matrix.mul_assoc, Matrix.fromRows_mul, Matrix.fromRows_mul_fromCols]
    simp
  simp only [hb, circularUpper, ContinuousLinearMap.id_comp, ContinuousLinearMap.comp_id]

theorem circularDilation_eq (M : rectangleModel ι E F) :
    circularDilation (circularRectangular M) = circularForward M + (circularForward M).adjoint := by
  rw [circularForward_both, circularDilation, circularUpper_embed]

end RectangularDilation

section Identification

variable (M : rectangleModel ι E F) (hn : 0 < Fintype.card (E ⊕ F))

private def circularForwardTree : (circularHilbert M hn).Space →L[ℂ] (circularHilbert M hn).Space :=
  (circularUnitary M hn : _ →L[ℂ] _) ∘L circularForward M ∘L
    ((circularUnitary M hn).symm : _ →L[ℂ] _)

private theorem circularForward_single (v : (circularHilbert M hn).Vertex)
    (z : (circularHilbert M hn).Fiber v) :
    circularForwardTree M hn ((circularHilbert M hn).vertexEmbedding v z) =
      ∑ a : (circularTree M hn).Child ((circularTree M hn).vertexType v),
        (circularHilbert M hn).vertexEmbedding ((circularTree M hn).child v a)
          ((circularHilbert M hn).childEdge v a z) := by
  obtain ⟨w,rfl⟩ := (circularWordEquiv M hn).surjective v
  change EuclideanSpace ℂ (Fin (Fintype.card (E ⊕ F))) at z
  obtain ⟨x,rfl⟩ := circularPhysical.surjective z
  rw [← circularUnitary_delta]
  change circularUnitary M hn (circularForward M ((circularUnitary M hn).symm
    (circularUnitary M hn (x ⊗ₜ[ℂ] fockDelta w)))) = _
  rw [LinearIsometryEquiv.symm_apply_apply]
  change _ = ∑ a : FockLetter ι, _
  simp only [circularForward, _root_.sum_apply, TensorProduct.mapL_tmul, fockCreation_delta,
    map_sum, circularUnitary_delta]
  apply Finset.sum_congr rfl
  intro a _
  exact congrArg₂ (fun (u : (circularHilbert M hn).Vertex)
      (y : EuclideanSpace ℂ (Fin (Fintype.card (E ⊕ F)))) =>
        (circularHilbert M hn).vertexEmbedding u y)
    (circularWordEquiv_cons M hn a w) (circularPhysical_edge M hn _ a x).symm




theorem fockAdjacency :
    (circularHilbert M hn).treeAdjacency =
      (circularUnitary M hn : _ →L[ℂ] _) ∘L circularDilation (circularRectangular M) ∘L
        ((circularUnitary M hn).symm : _ →L[ℂ] _) := by
  rw [(circularHilbert M hn).circularAdjacency_of_forward (circularForwardTree M hn)
    (circularForward_single M hn), circularDilation_eq]
  simp only [circularForwardTree, ContinuousLinearMap.adjoint_comp,
    (circularUnitary M hn).adjoint_eq_symm, (circularUnitary M hn).symm.adjoint_eq_symm,
    LinearIsometryEquiv.symm_symm, ContinuousLinearMap.comp_assoc,
    ContinuousLinearMap.add_comp, ContinuousLinearMap.comp_add]

end Identification

section Endpoints

/-- Both tags vanish at zero weight, and the reverse orientation carries the
conjugated rectangular entry at every weight. -/
theorem circular_edge_polarity (M : rectangleModel ι E F) (i : ι) (e : E) (f : F) :
    circularTaggedEdge M (i,0) (.inl e) (.inr f) =
      (Real.sqrt (rectangleVariance M i) : ℂ) * rectangleCoefficient M i e f ∧
    circularTaggedEdge M (i,1) (.inr f) (.inl e) =
      star ((Real.sqrt (rectangleVariance M i) : ℂ) * rectangleCoefficient M i e f) := by
  simp [circularUpper, Matrix.conjTranspose_apply, Matrix.smul_apply]

/-- The empty alphabet gives the zero operator on both Hilbert spaces. -/
theorem circularAdjacency_empty [IsEmpty ι] (M : rectangleModel ι E F)
    (hn : 0 < Fintype.card (E ⊕ F)) :
    (circularHilbert M hn).treeAdjacency = 0 ∧ circularDilation (circularRectangular M) = 0 := by
  constructor
  · exact (circularHilbert M hn).treeAdjacency_no_edges (fun _ => circularTree_noAlphabet M hn _)
  · rw [circularDilation_eq]
    have h : circularForward M = 0 := by simp [circularForward]
    simp [h]

end Endpoints

section CoefficientWitness

private def circularSignLaw : finiteLaw ℂ :=
  Convexity.StdSimplex.duple (1:ℂ) (-1:ℂ) (by norm_num : (0:ℝ) ≤ 1/2)
    (by norm_num : (0:ℝ) ≤ 1/2) (by norm_num)

private def circularComplexWitness : rectangleModel Unit Unit (Fin 2) where
  left := fun _ _ => 1 + Complex.I
  right := fun _ j => if j = 0 then 1 else 0
  law := fun _ => circularSignLaw

private theorem circularComplexWitness_variance : rectangleVariance circularComplexWitness () = 1 := by
  classical
  have hs : finiteLawSupport circularSignLaw = {1,-1} :=
    finiteLawDuple_support (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  have hmean : rectangleMean circularComplexWitness () = 0 := by
    change finiteLawExpect circularSignLaw id = 0
    rw [finiteLawExpect, hs]
    simp only [circularSignLaw, Convexity.StdSimplex.weights_duple]
    norm_num [Finset.sum_insert, Finsupp.single_apply, Complex.real_smul]
  rw [rectangleVariance, hmean]
  change finiteLawExpect circularSignLaw _ = _
  rw [finiteLawExpect, hs]
  simp only [circularSignLaw, Convexity.StdSimplex.weights_duple]
  norm_num [Finset.sum_insert, Finsupp.single_apply]

private theorem circularComplexWitness_polarity :
    circularTaggedEdge circularComplexWitness ((),0) (.inl ()) (.inr 0) = 1 + Complex.I ∧
    circularTaggedEdge circularComplexWitness ((),1) (.inr 0) (.inl ()) = 1 - Complex.I ∧
    circularTaggedEdge circularComplexWitness ((),0) (.inr 0) (.inl ()) = 0 ∧
    circularTaggedEdge circularComplexWitness ((),1) (.inl ()) (.inr 0) = 0 := by
  simp only [circularTaggedEdge_zero, circularTaggedEdge_one, circularUpper, circularComplexWitness_variance]
  simp [Matrix.conjTranspose_apply,
    rectangleCoefficient, circularComplexWitness, sub_eq_add_neg]

end CoefficientWitness

end
end AnisotropicBarriers
