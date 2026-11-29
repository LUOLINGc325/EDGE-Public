import MatrixDiscrepancyTypedLocallyFiniteWordTree
import MatrixDiscrepancyDependentTreeHilbertDirectSumAndFiniteSections
import Mathlib.Analysis.InnerProductSpace.Adjoint
import Mathlib.Analysis.Normed.Operator.Extend

open Matrix
open scoped BigOperators
namespace AnisotropicBarriers
noncomputable section
local instance (α : Type*) : DecidableEq α := Classical.decEq α
set_option maxHeartbeats 800000
namespace treeHilbertModel
variable (H : treeHilbertModel)

 
def childEdge (w : H.Vertex) (e : H.tree.Child (H.tree.vertexType w)) :
    H.Fiber w →L[ℂ] H.Fiber (H.tree.child w e) := by
  change H.tree.Fiber (H.tree.vertexType w) →L[ℂ]
    H.tree.Fiber (H.tree.vertexType (H.tree.child w e))
  rw [H.tree.vertexType_child]
  exact H.tree.edgeMap (H.tree.vertexType w) e

/-- Evaluation at a vertex is adjoint to its canonical fibre embedding. -/
theorem vertexEmbedding_adjoint (w : H.Vertex) :
    (H.vertexEmbedding w).adjoint = lp.evalCLM ℂ H.Fiber 2 w := by
  apply ContinuousLinearMap.ext
  intro x
  apply ext_inner_left ℂ
  intro v
  rw [ContinuousLinearMap.adjoint_inner_right]
  simp [vertexEmbedding, lp.inner_single_left, lp.evalCLM]

theorem vertexEvaluation_adjoint (w : H.Vertex) :
    (lp.evalCLM ℂ H.Fiber 2 w).adjoint = H.vertexEmbedding w := by
  rw [← H.vertexEmbedding_adjoint, ContinuousLinearMap.adjoint_adjoint]

/-- Actual transfer along a single directed labelled edge. -/
def edgeTransfer (w : H.Vertex) (e : H.tree.Child (H.tree.vertexType w)) : H.Space →L[ℂ] H.Space :=
  H.vertexEmbedding (H.tree.child w e) ∘L H.childEdge w e ∘L lp.evalCLM ℂ H.Fiber 2 w

/-- Its adjoint is the reverse transfer using the adjoint edge map. -/
def edgeTransferBack (w : H.Vertex) (e : H.tree.Child (H.tree.vertexType w)) : H.Space →L[ℂ] H.Space :=
  H.vertexEmbedding w ∘L (H.childEdge w e).adjoint ∘L
    lp.evalCLM ℂ H.Fiber 2 (H.tree.child w e)

theorem edgeTransfer_adjoint (w : H.Vertex) (e : H.tree.Child (H.tree.vertexType w)) :
    (H.edgeTransfer w e).adjoint = H.edgeTransferBack w e := by
  simp [edgeTransfer, edgeTransferBack, ContinuousLinearMap.adjoint_comp,
    H.vertexEmbedding_adjoint, H.vertexEvaluation_adjoint, ContinuousLinearMap.comp_assoc]

/-- A single edge acts towards the child, with no spurious components. -/
theorem edgeTransfer_apply (w : H.Vertex) (e : H.tree.Child (H.tree.vertexType w))
    (x : H.Space) :
    H.edgeTransfer w e x = H.vertexEmbedding (H.tree.child w e) (H.childEdge w e (x w)) := rfl

/-- The reverse edge acts towards the parent by the actual adjoint map. -/
theorem edgeTransferBack_apply (w : H.Vertex) (e : H.tree.Child (H.tree.vertexType w))
    (x : H.Space) :
    H.edgeTransferBack w e x = H.vertexEmbedding w
      ((H.childEdge w e).adjoint (x (H.tree.child w e))) := rfl

/-- Finite-ball adjacency as a genuine bounded self-adjoint operator on the
full dependent Hilbert space, retaining every labelled child separately. -/
def finiteAdjacency (N : ℕ) : H.Space →L[ℂ] H.Space :=
  ∑ w ∈ H.ballVertices N, ∑ e : H.tree.Child (H.tree.vertexType w),
    (H.edgeTransfer w e + H.edgeTransferBack w e)

theorem finiteAdjacency_selfAdjoint (N : ℕ) : (H.finiteAdjacency N).adjoint = H.finiteAdjacency N := by
  simp [finiteAdjacency, ← H.edgeTransfer_adjoint, add_comm]

/-- Every finite truncation is zero when the tree has no child edges. -/
theorem finiteAdjacency_no_edges (N : ℕ)
    (h : ∀ w : H.Vertex, IsEmpty (H.tree.Child (H.tree.vertexType w))) :
    H.finiteAdjacency N = 0 := by
  unfold finiteAdjacency
  apply Finset.sum_eq_zero
  intro w hw
  letI := h w
  simp

/-- A nonzero edge map produces a genuinely nonzero directed transfer. -/
theorem edgeTransfer_ne_zero (w : H.Vertex) (e : H.tree.Child (H.tree.vertexType w))
    (v : H.Fiber w) (hv : H.childEdge w e v ≠ 0) : H.edgeTransfer w e ≠ 0 := by
  intro h
  have hh := congrArg (fun T : H.Space →L[ℂ] H.Space =>
    T (H.vertexEmbedding w v) (H.tree.child w e)) h
  apply hv
  simpa [edgeTransfer_apply, vertexEmbedding, lp.single_apply_self] using hh

end treeHilbertModel

/-- Concrete model with two distinct, nonzero-labelled child edges of one type. -/
private def twoChildTree : treeModel where
  TypeLabel := Unit
  Child := fun _ => Fin 2
  target := fun _ _ => ()
  dim := fun _ => 1
  dim_pos := fun _ => by decide
  edge := fun _ _ => 1

private def twoChildHilbert : treeHilbertModel := ⟨twoChildTree, ()⟩

example :
    ∃ (e f : twoChildTree.Child ()), e ≠ f ∧
      twoChildTree.target () e = twoChildTree.target () f ∧
      twoChildHilbert.edgeTransfer (twoChildTree.root ()) e ≠ 0 := by
  let H := twoChildHilbert
  let w := twoChildTree.root ()
  let v : EuclideanSpace ℂ (Fin 1) := WithLp.toLp 2 (fun _ => (1 : ℂ))
  have hv : H.childEdge w (0 : Fin 2) v ≠ 0 := by
    intro h
    change twoChildTree.edgeMap () (0 : Fin 2) v = 0 at h
    have he := twoChildTree.edgeMap_apply () (0 : Fin 2) v
    rw [h] at he
    change (0 : Fin 1 → ℂ) = (1 : Matrix (Fin 1) (Fin 1) ℂ) *ᵥ (fun _ => 1) at he
    have hh := congrFun he (0 : Fin 1)
    norm_num [Matrix.mulVec, dotProduct, Matrix.one_apply, Fin.sum_univ_one] at hh
  refine ⟨(0 : Fin 2), (1 : Fin 2), ?_, rfl,
    H.edgeTransfer_ne_zero w (0 : Fin 2) v hv⟩
  change (0 : Fin 2) ≠ 1
  decide

end
end AnisotropicBarriers

open Matrix Filter
open scoped BigOperators Topology
namespace AnisotropicBarriers.treeHilbertModel
noncomputable section
local instance (α : Type*) : DecidableEq α := Classical.decEq α
set_option maxHeartbeats 1600000
variable (H : treeHilbertModel)

private abbrev Ed := Σ w : H.Vertex, H.tree.Child (H.tree.vertexType w)

private def targetEmbedding : H.Ed ↪ H.Vertex where
  toFun p := H.tree.child p.1 p.2
  inj' := by
    rintro ⟨w,e⟩ ⟨z,f⟩ he
    have hp := congrArg H.tree.parent he
    change H.tree.parent (H.tree.child w e) = H.tree.parent (H.tree.child z f) at hp
    rw [H.tree.parent_child,H.tree.parent_child] at hp
    have hw := Option.some.inj hp
    subst z
    have hlabel := H.tree.child_injective w he
    change e = f at hlabel
    cases hlabel
    rfl

private theorem child_not_nil (w : H.Vertex) (e : H.tree.Child (H.tree.vertexType w)) :
    (H.tree.child w e).val ≠ [] := by
  intro hn
  have h0 : H.tree.level (H.tree.child w e) = 0 := by change (H.tree.child w e).val.length = 0; rw [hn]; rfl
  rw [H.tree.level_child] at h0
  omega

private theorem ball_mono {n m : ℕ} (h : n ≤ m) : H.ballVertices n ⊆ H.ballVertices m := by
  intro v hv
  exact (H.mem_ballVertices m v).2 (((H.mem_ballVertices n v).1 hv).trans h)

private theorem incidence_le (N : ℕ) (q : H.Vertex → ℝ) (hq : ∀ w, 0 ≤ q w) :
    (∑ w ∈ H.ballVertices N, ∑ e : H.tree.Child (H.tree.vertexType w),
      (q w + q (H.tree.child w e))) ≤
    ∑ v ∈ H.ballVertices (N+1), (H.tree.degree v : ℝ) * q v := by
  let es := (H.ballVertices N).sigma (fun w => (Finset.univ : Finset (H.tree.Child (H.tree.vertexType w))))
  let g : H.Vertex → ℝ := fun w => if w.val = [] then 0 else q w
  have hc : es.map H.targetEmbedding ⊆ H.ballVertices (N+1) := by
    intro z hz
    obtain ⟨⟨w,e⟩,he,rfl⟩ := Finset.mem_map.mp hz
    have hw := (Finset.mem_sigma.mp he).1
    apply (H.mem_ballVertices _ _).2
    change H.tree.level (H.tree.child w e) ≤ N+1
    rw [H.tree.level_child]
    exact Nat.add_le_add_right ((H.mem_ballVertices N w).1 hw) 1
  have htar : (∑ w ∈ H.ballVertices N, ∑ e : H.tree.Child (H.tree.vertexType w),
      q (H.tree.child w e)) ≤ ∑ v ∈ H.ballVertices (N+1), g v := by
    calc
      _ = ∑ v ∈ es.map H.targetEmbedding, g v := by
        rw [Finset.sum_map]
        change _ = ∑ p ∈ (H.ballVertices N).sigma (fun w => (Finset.univ : Finset (H.tree.Child (H.tree.vertexType w)))), g (H.tree.child p.1 p.2)
        rw [Finset.sum_sigma]
        simp [g,H.child_not_nil]
      _ ≤ _ := Finset.sum_le_sum_of_subset_of_nonneg hc (by intro w _ _; dsimp [g]; split <;> simp [hq])
  have hsrc : (∑ w ∈ H.ballVertices N, (Fintype.card (H.tree.Child (H.tree.vertexType w)) : ℝ)*q w)
      ≤ ∑ w ∈ H.ballVertices (N+1), (Fintype.card (H.tree.Child (H.tree.vertexType w)) : ℝ)*q w :=
    Finset.sum_le_sum_of_subset_of_nonneg (H.ball_mono (Nat.le_succ _))
      (by intro w _ _; exact mul_nonneg (by positivity) (hq w))
  simp only [Finset.sum_add_distrib,Finset.sum_const,Finset.card_univ,nsmul_eq_mul]
  apply (add_le_add hsrc htar).trans_eq
  rw [← Finset.sum_add_distrib]
  apply Finset.sum_congr rfl
  intro v _
  by_cases hv : v.val = [] <;> simp [g,treeModel.degree,hv,add_mul]

private theorem finite_square_le (s : Finset H.Vertex) (x : H.Space) :
    (∑ v ∈ s, ‖x v‖ ^ 2) ≤ ‖x‖ ^ 2 := by
  have hs : HasSum (fun v => ‖x v‖ ^ 2) (‖x‖ ^ 2) := by
    simpa using (lp.hasSum_norm (p:=2) (by norm_num) x)
  exact sum_le_hasSum s (fun v _ => sq_nonneg _) hs

private theorem edge_inner_le {E F : Type*} [NormedAddCommGroup E] [InnerProductSpace ℂ E]
    [NormedAddCommGroup F] [InnerProductSpace ℂ F]
    (T : E →L[ℂ] F) (x : E) (y : F) (C : ℝ) (hT : ‖T‖ ≤ C) :
    (inner ℂ (T x) y).re ≤ C / 2 * (‖x‖ ^ 2 + ‖y‖ ^ 2) := by
  have hc : 0 ≤ C := (norm_nonneg _).trans hT
  calc
    _ ≤ ‖T x‖ * ‖y‖ := re_inner_le_norm (𝕜:=ℂ) _ _
    _ ≤ (C * ‖x‖) * ‖y‖ := by gcongr; exact (T.le_opNorm x).trans (mul_le_mul_of_nonneg_right hT (norm_nonneg _))
    _ ≤ C / 2 * (‖x‖ ^ 2 + ‖y‖ ^ 2) := by nlinarith [mul_nonneg hc (sq_nonneg (‖x‖ - ‖y‖))]

theorem finiteAdjacency_uniform (N : ℕ) (D : ℕ) (C : ℝ) (hC : 0 ≤ C)
    (hdeg : ∀ v : H.Vertex, H.tree.degree v ≤ D)
    (hedge : ∀ (w : H.Vertex) (e : H.tree.Child (H.tree.vertexType w)), ‖H.childEdge w e‖ ≤ C) :
    ‖H.finiteAdjacency N‖ ≤ (D:ℝ)*C := by
  apply ContinuousLinearMap.opNorm_le_of_re_inner_le (mul_nonneg (by positivity) hC)
  intro x y hx hy
  let q : H.Vertex → ℝ := fun v => ‖x v‖^2 + ‖y v‖^2
  have hq (v) : 0 ≤ q v := by dsimp [q]; positivity
  have hpair (w : H.Vertex) (e : H.tree.Child (H.tree.vertexType w)) :
      (inner ℂ ((H.edgeTransfer w e + H.edgeTransferBack w e) x) y).re ≤
        C/2 * (q w + q (H.tree.child w e)) := by
    rw [_root_.add_apply, inner_add_left, Complex.add_re,
      H.edgeTransfer_apply, H.edgeTransferBack_apply]
    simp only [vertexEmbedding, lp.singleContinuousLinearMap_apply, lp.inner_single_left]
    have hf := edge_inner_le (H.childEdge w e) (x w) (y (H.tree.child w e)) C (hedge w e)
    have hb := edge_inner_le (H.childEdge w e).adjoint (x (H.tree.child w e)) (y w) C
      (by simpa using hedge w e)
    dsimp [q]
    linarith
  change (inner ℂ (H.finiteAdjacency N x) y).re ≤ _
  simp only [finiteAdjacency, _root_.sum_apply, sum_inner, Complex.re_sum]
  calc
    _ ≤ ∑ w ∈ H.ballVertices N, ∑ e, C/2*(q w+q (H.tree.child w e)) :=
      Finset.sum_le_sum fun w _ => Finset.sum_le_sum fun e _ => hpair w e
    _ = (C/2)*(∑ w ∈ H.ballVertices N, ∑ e, (q w+q (H.tree.child w e))) := by simp [Finset.mul_sum]
    _ ≤ (C/2)*(∑ w ∈ H.ballVertices (N+1), (H.tree.degree w:ℝ)*q w) :=
      mul_le_mul_of_nonneg_left (H.incidence_le N q hq) (by positivity)
    _ ≤ (C/2)*(∑ w ∈ H.ballVertices (N+1), (D:ℝ)*q w) := by
      apply mul_le_mul_of_nonneg_left _ (by positivity)
      exact Finset.sum_le_sum fun w _ => mul_le_mul_of_nonneg_right (by exact_mod_cast hdeg w) (hq w)
    _ = (C/2)*D*((∑ w ∈ H.ballVertices (N+1), ‖x w‖^2)+(∑ w ∈ H.ballVertices (N+1), ‖y w‖^2)) := by
      simp [q,Finset.mul_sum,Finset.sum_add_distrib,mul_add,mul_assoc]
    _ ≤ (C/2)*D*(‖x‖^2+‖y‖^2) :=
      mul_le_mul_of_nonneg_left (add_le_add (H.finite_square_le _ x) (H.finite_square_le _ y)) (by positivity)
    _ = (D : ℝ) * C := by rw [hx,hy]; ring


theorem finiteAdjacency_stable {n N : ℕ} (h : n ≤ N) (x : H.Space) (hx : x ∈ H.ballSection n) :
    H.finiteAdjacency N x = H.finiteAdjacency n x := by
  simp only [finiteAdjacency,_root_.sum_apply]
  symm
  apply Finset.sum_subset (H.ball_mono h)
  intro w _ hw
  have hl : n < H.tree.level w := Nat.lt_of_not_ge (fun hle => hw ((H.mem_ballVertices n w).2 hle))
  apply Finset.sum_eq_zero
  intro e _
  have hc : n < H.tree.level (H.tree.child w e) := by rw [H.tree.level_child]; omega
  rw [_root_.add_apply,H.edgeTransfer_apply,H.edgeTransferBack_apply,hx w hl,hx _ hc]
  simp

private theorem ballSection_mono {n m : ℕ} (h : n ≤ m) : H.ballSection n ≤ H.ballSection m :=
  fun _ hx w hw => hx w (lt_of_le_of_lt h hw)

private def supportRadius (x : H.finiteSections) : ℕ := Classical.choose (H.finiteSections_bounded x x.property)

private theorem supportRadius_mem (x : H.finiteSections) : x.val ∈ H.ballSection (H.supportRadius x) :=
  Classical.choose_spec (H.finiteSections_bounded x x.property)

def finiteAction (x : H.finiteSections) : H.Space := H.finiteAdjacency (H.supportRadius x) x.val

theorem finiteAction_eq (x : H.finiteSections) {n : ℕ} (hx : x.val ∈ H.ballSection n) :
    H.finiteAction x = H.finiteAdjacency n x.val :=
  (H.finiteAdjacency_stable (le_max_left (H.supportRadius x) n) x.val (H.supportRadius_mem x)).symm.trans
    (H.finiteAdjacency_stable (le_max_right (H.supportRadius x) n) x.val hx)

def finiteActionL : H.finiteSections →ₗ[ℂ] H.Space where
  toFun := H.finiteAction
  map_add' x y := by
    let n := max (H.supportRadius x) (H.supportRadius y)
    have hx : x.val ∈ H.ballSection n := H.ballSection_mono (le_max_left _ _) (H.supportRadius_mem x)
    have hy : y.val ∈ H.ballSection n := H.ballSection_mono (le_max_right _ _) (H.supportRadius_mem y)
    rw [H.finiteAction_eq (x+y) ((H.ballSection n).add_mem hx hy),H.finiteAction_eq x hx,H.finiteAction_eq y hy]
    exact map_add _ _ _
  map_smul' c x := by
    let n := H.supportRadius x
    have hx := H.supportRadius_mem x
    rw [H.finiteAction_eq (c • x) ((H.ballSection n).smul_mem c hx),H.finiteAction_eq x hx]
    exact map_smul _ _ _

private theorem finiteActionL_bound (D : ℕ) (C : ℝ) (hC : 0 ≤ C)
    (hdeg : ∀ v : H.Vertex, H.tree.degree v ≤ D)
    (hedge : ∀ (w : H.Vertex) (e : H.tree.Child (H.tree.vertexType w)), ‖H.childEdge w e‖ ≤ C)
    (x : H.finiteSections) :
    ‖H.finiteActionL x‖ ≤ ((D:ℝ)*C)*‖H.finiteSections.subtype x‖ :=
  ((H.finiteAdjacency (H.supportRadius x)).le_opNorm x.val).trans
    (mul_le_mul_of_nonneg_right (H.finiteAdjacency_uniform _ D C hC hdeg hedge) (norm_nonneg _))

def treeAdjacency : H.Space →L[ℂ] H.Space := H.finiteActionL.extendOfNorm H.finiteSections.subtype

private theorem finiteSections_denseRange : DenseRange H.finiteSections.subtype :=
  H.finiteSections_dense.denseRange_val

theorem treeAdjacency_norm_le (D : ℕ) (C : ℝ) (hC : 0 ≤ C)
    (hdeg : ∀ v : H.Vertex, H.tree.degree v ≤ D)
    (hedge : ∀ (w : H.Vertex) (e : H.tree.Child (H.tree.vertexType w)), ‖H.childEdge w e‖ ≤ C) :
    ‖H.treeAdjacency‖ ≤ (D:ℝ)*C :=
  LinearMap.opNorm_extendOfNorm_le H.finiteSections_denseRange (mul_nonneg (by positivity) hC)
    (H.finiteActionL_bound D C hC hdeg hedge)

theorem childEdge_nnnorm (w : H.Vertex) (e : H.tree.Child (H.tree.vertexType w)) :
    ‖H.childEdge w e‖₊ = ‖H.tree.edgeMap (H.tree.vertexType w) e‖₊ := by
  have key (a b : H.tree.TypeLabel) (h : a = b) (A : H.Fiber w →L[ℂ] H.tree.Fiber b) :
      ‖(Eq.mpr (congrArg (fun t => H.Fiber w →L[ℂ] H.tree.Fiber t) h) A)‖₊ = ‖A‖₊ := by
    cases h
    rfl
  exact key _ _ (H.tree.vertexType_child w e) _

private theorem degrees_finite : (Set.range (fun w : H.Vertex => H.tree.degree w)).Finite := by
  let D := (Finset.univ : Finset H.tree.TypeLabel).sup (fun v => Fintype.card (H.tree.Child v))
  apply (Set.finite_Iic (D+1)).subset
  rintro _ ⟨w,rfl⟩
  have hD : Fintype.card (H.tree.Child (H.tree.vertexType w)) ≤ D :=
    Finset.le_sup (f:=fun v => Fintype.card (H.tree.Child v)) (Finset.mem_univ _)
  change H.tree.degree w ≤ D+1
  unfold treeModel.degree
  split <;> omega

private theorem edgeNorms_finite : (Set.range (fun p : H.Ed => ‖H.childEdge p.1 p.2‖₊)).Finite := by
  apply (Set.finite_range (fun p : H.tree.Step => ‖H.tree.edgeMap p.1 p.2‖₊)).subset
  rintro _ ⟨⟨w,e⟩,rfl⟩
  exact ⟨⟨H.tree.vertexType w,e⟩,(H.childEdge_nnnorm w e).symm⟩

def maximumDegree : ℕ := sSup (Set.range (fun w : H.Vertex => H.tree.degree w))

def maximumEdgeNorm : NNReal := sSup (Set.range (fun p : H.Ed => ‖H.childEdge p.1 p.2‖₊))

theorem degree_le_maximum (w : H.Vertex) : H.tree.degree w ≤ H.maximumDegree :=
  le_csSup H.degrees_finite.bddAbove ⟨w,rfl⟩

theorem edgeNorm_le_maximum (w : H.Vertex) (e : H.tree.Child (H.tree.vertexType w)) :
    ‖H.childEdge w e‖ ≤ (H.maximumEdgeNorm:ℝ) :=
  NNReal.coe_le_coe.mpr (le_csSup H.edgeNorms_finite.bddAbove ⟨⟨w,e⟩,rfl⟩)

theorem maximumDegree_attained : ∃ w : H.Vertex, H.tree.degree w = H.maximumDegree :=
  Set.Nonempty.csSup_mem (s:=Set.range (fun w : H.Vertex => H.tree.degree w)) ⟨_,H.tree.root H.rootType,rfl⟩ H.degrees_finite

theorem maximumEdgeNorm_attained (w : H.Vertex) (e : H.tree.Child (H.tree.vertexType w)) :
    ∃ (v : H.Vertex) (f : H.tree.Child (H.tree.vertexType v)), ‖H.childEdge v f‖₊ = H.maximumEdgeNorm := by
  obtain ⟨⟨v,f⟩,h⟩ := Set.Nonempty.csSup_mem (s:=Set.range (fun p : H.Ed => ‖H.childEdge p.1 p.2‖₊)) ⟨_,⟨w,e⟩,rfl⟩ H.edgeNorms_finite
  exact ⟨v,f,h⟩

theorem maximumEdgeNorm_no_edges (h : ∀ w : H.Vertex, IsEmpty (H.tree.Child (H.tree.vertexType w))) :
    H.maximumEdgeNorm = 0 := by
  have hr : (Set.range (fun p : H.Ed => ‖H.childEdge p.1 p.2‖₊)) = ∅ := by
    apply Set.eq_empty_iff_forall_notMem.mpr
    rintro _ ⟨⟨w,e⟩,_⟩
    exact (h w).false e
  simp [maximumEdgeNorm,hr]

theorem treeAdjacency_finiteAction (x : H.finiteSections) : H.treeAdjacency x.val = H.finiteAction x :=
  LinearMap.extendOfNorm_eq H.finiteSections_denseRange
    ⟨_,H.finiteActionL_bound H.maximumDegree H.maximumEdgeNorm H.maximumEdgeNorm.coe_nonneg
      H.degree_le_maximum H.edgeNorm_le_maximum⟩ x

theorem treeAdjacency_ball {n : ℕ} (x : H.Space) (hx : x ∈ H.ballSection n) :
    H.treeAdjacency x = H.finiteAdjacency n x := by
  let xs : H.finiteSections := ⟨x,H.ballSection_le_finiteSections n hx⟩
  exact (H.treeAdjacency_finiteAction xs).trans (H.finiteAction_eq xs hx)

theorem finiteAdjacency_mem_ball (n : ℕ) (x : H.Space) :
    H.finiteAdjacency n x ∈ H.ballSection (n+1) := by
  have singleMem (w : H.Vertex) (v : H.Fiber w) (hw : H.tree.level w ≤ n+1) :
      H.vertexEmbedding w v ∈ H.ballSection (n+1) := by
    intro z hz
    change lp.single 2 w v z = 0
    apply lp.single_apply_ne
    intro he
    subst z
    omega
  simp only [finiteAdjacency,_root_.sum_apply]
  apply Submodule.sum_mem
  intro w hw
  have hlev := (H.mem_ballVertices _ _).1 hw
  apply Submodule.sum_mem
  intro e _
  rw [_root_.add_apply,H.edgeTransfer_apply,H.edgeTransferBack_apply]
  apply Submodule.add_mem
  · apply singleMem
    rw [H.tree.level_child]
    omega
  · apply singleMem
    omega

theorem treeAdjacency_mem_ball {n : ℕ} (x : H.Space) (hx : x ∈ H.ballSection n) :
    H.treeAdjacency x ∈ H.ballSection (n+1) := by
  rw [H.treeAdjacency_ball x hx]
  exact H.finiteAdjacency_mem_ball n x

theorem treeAdjacency_selfAdjoint : H.treeAdjacency.adjoint = H.treeAdjacency := by
  symm
  apply (ContinuousLinearMap.eq_adjoint_iff _ _).2
  intro x y
  let s : Set (H.Space × H.Space) :=
    {p | inner ℂ (H.treeAdjacency p.1) p.2 = inner ℂ p.1 (H.treeAdjacency p.2)}
  have hc : IsClosed s := isClosed_eq (by fun_prop) (by fun_prop)
  have hsub : (H.finiteSections : Set H.Space) ×ˢ (H.finiteSections : Set H.Space) ⊆ s := by
    rintro ⟨v,z⟩ ⟨hv,hz⟩
    obtain ⟨a,ha⟩ := H.finiteSections_bounded v hv
    obtain ⟨b,hb⟩ := H.finiteSections_bounded z hz
    let n := max a b
    have hvn : v ∈ H.ballSection n := H.ballSection_mono (le_max_left _ _) ha
    have hzn : z ∈ H.ballSection n := H.ballSection_mono (le_max_right _ _) hb
    change inner ℂ (H.treeAdjacency v) z = inner ℂ v (H.treeAdjacency z)
    rw [H.treeAdjacency_ball v hvn,H.treeAdjacency_ball z hzn]
    exact (ContinuousLinearMap.eq_adjoint_iff _ _).1 (H.finiteAdjacency_selfAdjoint n).symm v z
  exact closure_minimal hsub hc ((H.finiteSections_dense.prod H.finiteSections_dense) (x,y))

theorem treeAdjacency_no_edges (h : ∀ w : H.Vertex, IsEmpty (H.tree.Child (H.tree.vertexType w))) :
    H.treeAdjacency = 0 := by
  have hn := H.treeAdjacency_norm_le H.maximumDegree H.maximumEdgeNorm H.maximumEdgeNorm.coe_nonneg
    H.degree_le_maximum H.edgeNorm_le_maximum
  rw [H.maximumEdgeNorm_no_edges h] at hn
  exact norm_le_zero_iff.mp (by simpa using hn)

end
end AnisotropicBarriers.treeHilbertModel

namespace AnisotropicBarriers
theorem treeBounded (H : treeHilbertModel) :
    (∀ (n : ℕ) (x : H.Space), x ∈ H.ballSection n → H.treeAdjacency x = H.finiteAdjacency n x) ∧
    H.treeAdjacency.adjoint = H.treeAdjacency ∧
    ‖H.treeAdjacency‖ ≤ (H.maximumDegree:ℝ) * (H.maximumEdgeNorm:ℝ) ∧
    ((∀ w : H.Vertex, IsEmpty (H.tree.Child (H.tree.vertexType w))) → H.treeAdjacency = 0) :=
  ⟨fun _ _ hx => H.treeAdjacency_ball _ hx, H.treeAdjacency_selfAdjoint,
    H.treeAdjacency_norm_le H.maximumDegree H.maximumEdgeNorm H.maximumEdgeNorm.coe_nonneg
      H.degree_le_maximum H.edgeNorm_le_maximum, H.treeAdjacency_no_edges⟩
end AnisotropicBarriers



namespace AnisotropicBarriers.treeHilbertModel
noncomputable section
variable (H : treeHilbertModel)

theorem treeAdjacency_unique (T : H.Space →L[ℂ] H.Space)
    (hT : ∀ x : H.finiteSections, T x.val = H.finiteAction x) : T = H.treeAdjacency := by
  apply ContinuousLinearMap.ext
  intro x
  exact closure_minimal
    (s:= (H.finiteSections : Set H.Space))
    (t:= {x : H.Space | T x = H.treeAdjacency x})
    (fun v hv => (hT ⟨v,hv⟩).trans (H.treeAdjacency_finiteAction ⟨v,hv⟩).symm)
    (isClosed_eq (by fun_prop) (by fun_prop)) (H.finiteSections_dense x)

theorem ballVertices_zero : H.ballVertices 0 = {H.tree.root H.rootType} := by
  classical
  ext w
  rw [H.mem_ballVertices,Finset.mem_singleton]
  constructor
  · intro h
    exact Subtype.ext (List.length_eq_zero_iff.mp (Nat.le_zero.mp h))
  · rintro rfl
    simp

theorem treeAdjacency_root_child (r : H.Vertex) (hr : r = H.tree.root H.rootType)
    (e : H.tree.Child (H.tree.vertexType r)) (v : H.Fiber r) :
    H.treeAdjacency (H.vertexEmbedding r v) (H.tree.child r e) = H.childEdge r e v := by
  classical
  have h0 : H.tree.level r = 0 := by rw [hr,H.tree.level_root]
  have b0 : H.ballVertices 0 = {r} := by rw [hr,H.ballVertices_zero]
  let x := H.vertexEmbedding r v
  change H.treeAdjacency x (H.tree.child r e) = H.childEdge r e v
  have hx : x ∈ H.ballSection 0 := by
    intro z hz
    change lp.single 2 r v z = 0
    apply lp.single_apply_ne
    intro he
    rw [he,h0] at hz
    omega
  have hx0 (f : H.tree.Child (H.tree.vertexType r)) : x (H.tree.child r f) = 0 :=
    hx _ (by rw [H.tree.level_child]; omega)
  have hxr : x r = v := lp.single_apply_self (E:=H.Fiber) 2 r v
  rw [H.treeAdjacency_ball x hx]
  simp only [finiteAdjacency,b0,Finset.sum_singleton,_root_.sum_apply,
    _root_.add_apply,H.edgeTransfer_apply,H.edgeTransferBack_apply,hxr,hx0,map_zero,add_zero]
  rw [lp.coeFn_sum,Finset.sum_apply,Finset.sum_eq_single e]
  · exact lp.single_apply_self (E:=H.Fiber) 2 _ _
  · intro f _ hf
    apply lp.single_apply_ne
    exact fun he => hf ((H.tree.child_injective r he).symm)
  · simp

end
end AnisotropicBarriers.treeHilbertModel



namespace AnisotropicBarriers
noncomputable section

example : ∃ (r : twoChildHilbert.Vertex) (v : twoChildHilbert.Fiber r)
    (e f : twoChildTree.Child (twoChildTree.vertexType r)),
    e ≠ f ∧ twoChildTree.target _ e = twoChildTree.target _ f ∧
    twoChildTree.child r e ≠ twoChildTree.child r f ∧
    twoChildHilbert.treeAdjacency (twoChildHilbert.vertexEmbedding r v) (twoChildTree.child r e) ≠ 0 ∧
    twoChildHilbert.treeAdjacency (twoChildHilbert.vertexEmbedding r v) (twoChildTree.child r f) ≠ 0 := by
  let H := twoChildHilbert
  let r := twoChildTree.root ()
  let v : EuclideanSpace ℂ (Fin 1) := WithLp.toLp 2 (fun _ => 1)
  have hB (k : Fin 2) : H.childEdge r k v ≠ 0 := by
    intro h
    change twoChildTree.edgeMap () k v = 0 at h
    have he := twoChildTree.edgeMap_apply () k v
    rw [h] at he
    change (0 : Fin 1 → ℂ) = (1 : Matrix (Fin 1) (Fin 1) ℂ) *ᵥ (fun _ => 1) at he
    have hv := congrFun he (0 : Fin 1)
    norm_num [Matrix.mulVec, dotProduct, Matrix.one_apply, Fin.sum_univ_one] at hv
  have hA (k : Fin 2) : H.treeAdjacency (H.vertexEmbedding r v) (H.tree.child r k) ≠ 0 := by
    rw [H.treeAdjacency_root_child r rfl k v]
    exact hB k
  have hne : (0 : Fin 2) ≠ 1 := by decide
  exact ⟨r,v,(0 : Fin 2),(1 : Fin 2),hne,rfl,fun hh => hne (twoChildTree.child_injective r hh),hA 0,hA 1⟩

private def noChildModel : treeModel where
  TypeLabel := Unit
  Child := fun _ => Empty
  target := fun _ e => nomatch e
  dim := fun _ => 1
  dim_pos := fun _ => by decide
  edge := fun _ e => nomatch e

example : let H : treeHilbertModel := ⟨noChildModel,()⟩
    H.treeAdjacency = 0 ∧ H.maximumDegree = 0 ∧ H.maximumEdgeNorm = 0 := by
  let H : treeHilbertModel := ⟨noChildModel,()⟩
  have h (w : H.Vertex) : IsEmpty (H.tree.Child (H.tree.vertexType w)) := inferInstanceAs (IsEmpty Empty)
  have hD : H.maximumDegree = 0 := by
    obtain ⟨w,hw⟩ := H.maximumDegree_attained
    rw [← hw]
    have hn : w.val = [] := by
      cases hs : w.val with
      | nil => rfl
      | cons a s => exact nomatch a.2
    simp [treeModel.degree,hn]
  exact ⟨H.treeAdjacency_no_edges h,hD,H.maximumEdgeNorm_no_edges h⟩

end
end AnisotropicBarriers


namespace AnisotropicBarriers.treeHilbertModel
noncomputable section
open scoped BigOperators
variable (H : treeHilbertModel)

/-- Coordinate action on any finite section: each child receives its edge
map, and each parent receives the adjoint edge contribution. -/
theorem treeAdjacency_coordinate_section (n : ℕ) (x : H.Space)
    (hx : x ∈ H.ballSection n) (v : H.Vertex) :
    H.treeAdjacency x v =
      ∑ w ∈ H.ballVertices n, ∑ e : H.tree.Child (H.tree.vertexType w),
        (H.vertexEmbedding (H.tree.child w e) (H.childEdge w e (x w)) v +
         H.vertexEmbedding w ((H.childEdge w e).adjoint (x (H.tree.child w e))) v) := by
  rw [H.treeAdjacency_ball x hx]
  simp only [finiteAdjacency, _root_.sum_apply, _root_.add_apply,
    H.edgeTransfer_apply, H.edgeTransferBack_apply, lp.coeFn_sum, Finset.sum_apply,
    lp.coeFn_add, Pi.add_apply]

end
end AnisotropicBarriers.treeHilbertModel
