import MatrixDiscrepancyGaugeInvarianceForEveryTreeSigning
import MatrixDiscrepancyFiniteHistorySpectralLimit
import MatrixDiscrepancyWeightedScalarTreeRealizesProfileValue
import MatrixDiscrepancyZeroAndEmptyProfiles
import MatrixDiscrepancySignedMatrixUnitsObeyDirectedCaps

open Filter
open scoped Topology
namespace AnisotropicBarriers
noncomputable section
variable {L R : Type} [Fintype L] [Fintype R] [DecidableEq L] [DecidableEq R]

/-- The root and finite depth are chosen before any discretization denominator. -/
theorem profileFiniteBall_near (s : ProfileCaps L R) [Nonempty (L ⊕ R)]
    (ε : ℝ) (hε : 0 < ε) :
    ∃ (root : L ⊕ R) (h : ℕ),
      profileScalars s - ε < (ScalarProfile.rooted s root).ballUpperEdge h := by
  have h := (profileScalarTree s).finiteBalls
  have hlt : profileScalars s - ε < sSup (Set.range fun p : (L ⊕ R) × ℕ =>
      (ScalarProfile.rooted s p.1).ballUpperEdge p.2) := by
    rw [← h]
    linarith
  obtain ⟨x, ⟨⟨root,depth⟩, rfl⟩, hx⟩ :=
    exists_lt_of_lt_csSup (Set.range_nonempty _) hlt
  exact ⟨root,depth,hx⟩

/-- At any fixed root and height, the genuine history-compression largest eigenvalue
approaches the largest eigenvalue of the actual scalar root-ball coordinate matrix. -/
theorem profileHistory_eigenvalue_approaches (s : ProfileCaps L R)
    (root : L ⊕ R) (h : ℕ) (ε : ℝ) (hε : 0 < ε) :
    ∀ᶠ N : ℕ in atTop,
      matrixLargestEigenvalue (HistoryBall.rootHermitian s root h) - ε <
        matrixLargestEigenvalue (HistoryBall.compressedHermitian s root h N) := by
  have ht := (historyLimit s root h).largestEigenvalue
  exact ht.eventually (eventually_gt_nhds (by linarith))



theorem profileFixedBall_discretization (s : ProfileCaps L R)
    (root : L ⊕ R) (h : ℕ) (ε : ℝ) (hε : 0 < ε)
    (hbridge : matrixLargestEigenvalue (HistoryBall.rootHermitian s root h) =
      (ScalarProfile.rooted s root).ballUpperEdge h) :
    ∀ᶠ N : ℕ in atTop,
      (ScalarProfile.rooted s root).ballUpperEdge h - ε <
        matrixLargestEigenvalue (HistoryBall.compressedHermitian s root h N) := by
  simpa only [hbridge] using profileHistory_eigenvalue_approaches s root h ε hε

/-- Inactive profiles include all one-sided and empty type spaces. -/
theorem profileLower_inactive_value (s : ProfileCaps L R)
    (h : ∀ u v, ¬ s.active u v) : profileScalars s = 0 :=
  (profileScalarTree s).inactive h

omit [DecidableEq L] [DecidableEq R] in
/-- Every inactive profile has an actual feasible zero model whose every original
support outcome vanishes. -/
theorem profileLower_inactive_model (s : ProfileCaps L R)
    (h : ∀ u v, ¬ s.active u v) :
    ∃ M : profileModel Unit (fun _ : L => 0) (fun _ : R => 0) s,
      (∀ x : rectangleChoices M.val, rectangleZ M.val x = 0) ∧ profileScalars s = 0 := by
  let M := profileZeroInstance s (fun _ => 0) (fun _ => 0)
  have hh := profileDegenerate_model _ _ s M h
  exact ⟨M, hh.2.2.1, hh.2.2.2⟩

omit [DecidableEq L] [DecidableEq R] in


theorem profileLower_fixed_tree (s : ProfileCaps L R) (root : L ⊕ R) (h : ℕ) :
    ∃ N₀ : ℕ, 0 < N₀ ∧ ∀ N ≥ N₀,
      let D : FloorProfileData L R := ⟨s,N,h,root⟩
      letI : Fintype D.Edge := D.edgeFintype
      ∃ M : profileModel D.Edge D.dimL D.dimR s, D.Realizes M :=
  treeProfileCaps s h root

end
end AnisotropicBarriers

open Matrix
open scoped InnerProductSpace BigOperators
namespace AnisotropicBarriers.ProfileFloor
noncomputable section
set_option backward.isDefEq.respectTransparency false
variable {L R : Type} [Fintype L] [Fintype R] [DecidableEq L] [DecidableEq R]
variable (s : ProfileCaps L R) (r : L ⊕ R) (h : ℕ)
open HistoryBall
local instance (α : Type*) : DecidableEq α := Classical.decEq _
abbrev rootedHilbert := ScalarProfile.rooted s r
def oneFiber : EuclideanSpace ℂ (Fin 1) := WithLp.toLp 2 fun _ => 1

theorem inner_oneFiber (v : EuclideanSpace ℂ (Fin 1)) : inner ℂ oneFiber v = v 0 := by
  simp [PiLp.inner_apply, oneFiber, RCLike.inner_apply]

def point (a : Ball s r h) : (rootedHilbert s r).ballSection h :=
  ⟨(rootedHilbert s r).vertexEmbedding a.val oneFiber, by
    intro w hw
    apply lp.single_apply_ne
    intro he
    subst w
    exact (not_lt_of_ge a.property) hw⟩

theorem point_inner (a : Ball s r h) (x : (rootedHilbert s r).ballSection h) :
    inner ℂ (point s r h a) x = (x.val a.val) (0 : Fin 1) := by
  change inner ℂ (lp.single (E := (rootedHilbert s r).Fiber) 2 a.val oneFiber) x.val = _
  rw [lp.inner_single_left]
  exact inner_oneFiber _

private theorem point_coordinate (a b : Ball s r h) :
    ((point s r h a).val b.val) (0 : Fin 1) = if a=b then 1 else 0 := by
  classical
  by_cases hab : a=b
  · subst b
    simp [point, treeHilbertModel.vertexEmbedding, oneFiber]
  · have hne : b.val ≠ a.val := fun he => hab (Subtype.ext he.symm)
    change (lp.single (E := (rootedHilbert s r).Fiber) 2 a.val oneFiber b.val) (0 : Fin 1) = _
    rw [lp.single_apply_ne (E := (rootedHilbert s r).Fiber) 2 a.val oneFiber hne, ite_eq_right hab]
    rfl

theorem point_orthonormal : Orthonormal ℂ (point s r h) := by
  classical
  rw [orthonormal_iff_ite]
  intro a b
  rw [point_inner, point_coordinate]
  by_cases he : a=b <;> simp [he, eq_comm]

private theorem point_total : (Submodule.span ℂ (Set.range (point s r h)))ᗮ = ⊥ := by
  apply eq_bot_iff.mpr
  intro x hx
  have zero_at (a : Ball s r h) : x.val a.val (0 : Fin 1) = 0 := by
    rw [← point_inner]
    exact hx (point s r h a) (Submodule.subset_span ⟨a, rfl⟩)
  change x = 0
  apply Subtype.ext
  apply lp.ext
  funext w
  by_cases hw : (rootedHilbert s r).tree.level w ≤ h
  · apply PiLp.ext
    intro j
    change Fin 1 at j
    have hj : j=0 := Subsingleton.elim _ _
    subst j
    exact zero_at ⟨w, hw⟩
  · exact x.property w (lt_of_not_ge hw)

 
def pointBasis : OrthonormalBasis (Ball s r h) ℂ ((rootedHilbert s r).ballSection h) :=
  OrthonormalBasis.mkOfOrthogonalEqBot (point_orthonormal s r h) (point_total s r h)

@[simp] theorem pointBasis_apply (a : Ball s r h) : pointBasis s r h a = point s r h a := by
  exact congrFun (OrthonormalBasis.coe_of_orthogonal_eq_bot_mk _ _) a

theorem pointBasis_repr (x : (rootedHilbert s r).ballSection h) (a : Ball s r h) :
    (pointBasis s r h).repr x a = x.val a.val (0 : Fin 1) := by
  rw [OrthonormalBasis.repr_apply_apply, pointBasis_apply, point_inner]

end
end AnisotropicBarriers.ProfileFloor

open Matrix
open scoped BigOperators InnerProductSpace
namespace AnisotropicBarriers.ProfileFloor
noncomputable section
set_option backward.isDefEq.respectTransparency false
local instance (α : Type*) : DecidableEq α := Classical.decEq _
open HistoryBall
variable {L R : Type} [Fintype L] [Fintype R] [DecidableEq L] [DecidableEq R]
variable (s : ProfileCaps L R) (r : L ⊕ R) (h : ℕ)

private def forward (K : treeHilbertModel) (h : ℕ) : K.Space →L[ℂ] K.Space :=
  ∑ w ∈ K.ballVertices h, ∑ e : K.tree.Child (K.tree.vertexType w), K.edgeTransfer w e
private theorem both (K : treeHilbertModel) (h : ℕ) :
    K.finiteAdjacency h = forward K h + (forward K h).adjoint := by
  simp [treeHilbertModel.finiteAdjacency, forward, Finset.sum_add_distrib, K.edgeTransfer_adjoint]

private theorem forward_single (K : treeHilbertModel) (h : ℕ) (w : K.Vertex) (x : K.Fiber w) (hw : K.tree.level w ≤ h) :
    forward K h (K.vertexEmbedding w x) = ∑ e : K.tree.Child (K.tree.vertexType w),
      K.vertexEmbedding (K.tree.child w e) (K.childEdge w e x) := by
  simp only [forward, _root_.sum_apply, K.edgeTransfer_apply]
  rw [Finset.sum_eq_single w]
  · simp [treeHilbertModel.vertexEmbedding]
  · intro v _ hn
    have hz : K.vertexEmbedding w x v = 0 := lp.single_apply_ne 2 w x hn
    simp [hz]
  · exact fun hw' => False.elim (hw' ((K.mem_ballVertices _ _).2 hw))

private theorem child_coordinate (v : (rootedHilbert s r).Vertex) (e : (T s r).Child ((T s r).vertexType v)) :
    ((rootedHilbert s r).childEdge v e oneFiber) (0 : Fin 1) =
      (Real.sqrt (s.prune.cap ((T s r).vertexType v) e.val : ℝ) : ℂ) := by
  have he : (rootedHilbert s r).childEdge v e = (T s r).edgeMap ((T s r).vertexType v) e := by
    unfold treeHilbertModel.childEdge
    rfl
  rw [he]
  have he' := congrFun ((T s r).edgeMap_apply ((T s r).vertexType v) e oneFiber) (0 : Fin 1)
  refine he'.trans ?_
  change (∑ j : Fin 1, ((T s r).edge ((T s r).vertexType v) e (0 : Fin 1) j) * oneFiber j) = _
  simp [oneFiber, T, profileScalarTree_edge]

private theorem forward_entry (a b : Ball s r h) :
    inner ℂ (point s r h b).val (forward (rootedHilbert s r) h (point s r h a).val) = (oriented s r h a b : ℂ) := by
  let K := rootedHilbert s r
  let amp := fun e : K.tree.Child (K.tree.vertexType a.val) => K.childEdge a.val e oneFiber
  change inner ℂ (K.vertexEmbedding b.val oneFiber) (forward K h (K.vertexEmbedding a.val oneFiber)) = _
  rw [forward_single _ _ _ _ a.property, inner_sum]
  have zero_entry (e : K.tree.Child (K.tree.vertexType a.val)) (hne : K.tree.child a.val e ≠ b.val) :
      inner ℂ (K.vertexEmbedding b.val oneFiber) (K.vertexEmbedding (K.tree.child a.val e) (amp e)) = 0 := by
    change inner ℂ (lp.single (E := K.Fiber) 2 b.val oneFiber) _ = _
    rw [lp.inner_single_left]
    have hz : K.vertexEmbedding (K.tree.child a.val e) (amp e) b.val = 0 :=
      lp.single_apply_ne 2 _ _ hne.symm
    rw [hz, inner_zero_right]
  by_cases hc : Child s r h a b
  · obtain ⟨e, he⟩ := hc
    change K.tree.Child (K.tree.vertexType a.val) at e
    erw [Finset.sum_eq_single e]
    · have hv := (T s r).vertexType_child a.val e
      rw [he] at hv
      change (T s r).vertexType b.val = e.val at hv
      have hc : Child s r h a b := ⟨e, he⟩
      simp only [oriented, ite_eq_left hc, hv]
      change inner ℂ (lp.single (E := K.Fiber) 2 b.val oneFiber)
        (K.vertexEmbedding (K.tree.child a.val e) (amp e)) = _
      rw [lp.inner_single_left, inner_oneFiber]
      have eq_coord : (K.vertexEmbedding (K.tree.child a.val e) (amp e) b.val) (0 : Fin 1) = (amp e) (0 : Fin 1) := by
        change (lp.single (E := K.Fiber) 2 (K.tree.child a.val e) (amp e) b.val) (0 : Fin 1) = _
        generalize (amp e) = u
        have aux (v w : K.Vertex) (u : K.Fiber v) (hv : v=w) :
            (lp.single (E := K.Fiber) 2 v u w) (0 : Fin 1) = u (0 : Fin 1) := by
          subst w
          simp
        exact aux _ _ _ he
      rw [eq_coord]
      exact child_coordinate s r a.val e
    · intro f _ hf
      apply zero_entry
      exact fun he' => hf ((T s r).child_injective a.val (he'.trans he.symm))
    · simp
  · simp only [oriented, ite_eq_right hc, Complex.ofReal_zero]
    apply Finset.sum_eq_zero
    intro e _
    exact zero_entry e (fun he => hc ⟨e, he⟩)

theorem compression_entry (a b : Ball s r h) :
    inner ℂ (point s r h b) ((rootedHilbert s r).ballCompression h (point s r h a)) = rootBallMatrix s r h b a := by
  let K := rootedHilbert s r
  let : FiniteDimensional ℂ (K.ballSection h) := K.ballSection_finiteDimensional h
  let x := point s r h a
  let y := point s r h b
  change inner ℂ y ((K.ballSection h).subtypeL.adjoint (K.treeAdjacency x.val)) = _
  rw [ContinuousLinearMap.adjoint_inner_right, K.treeAdjacency_ball x.val x.property, both]
  change inner ℂ y.val ((forward K h + (forward K h).adjoint) x.val) = _
  rw [_root_.add_apply, inner_add_right, ContinuousLinearMap.adjoint_inner_right]
  have hb := forward_entry s r h a b
  have ha := forward_entry s r h b a
  change inner ℂ y.val (forward K h x.val) = _ at hb
  change inner ℂ x.val (forward K h y.val) = _ at ha
  rw [hb, ← inner_conj_symm (forward K h y.val) x.val, ha]
  simp [rootBallMatrix, add_comm]

theorem compression_matrix :
    LinearMap.toMatrix (pointBasis s r h).toBasis (pointBasis s r h).toBasis
      (rootedHilbert s r |>.ballCompression h).toLinearMap = rootBallMatrix s r h := by
  ext b a
  rw [LinearMap.toMatrix_apply, OrthonormalBasis.coe_toBasis_repr_apply,
    OrthonormalBasis.repr_apply_apply, OrthonormalBasis.coe_toBasis, pointBasis_apply, pointBasis_apply]
  exact compression_entry s r h a b

end
end AnisotropicBarriers.ProfileFloor

open Matrix
open scoped InnerProductSpace
namespace AnisotropicBarriers.ProfileFloor
noncomputable section
open HistoryBall
set_option backward.isDefEq.respectTransparency false
variable {L R : Type} [Fintype L] [Fintype R] [DecidableEq L] [DecidableEq R]

/-- The coordinate matrix and the genuine finite-section compression have the same maximal eigenvalue. -/
theorem root_eigenvalue (s : ProfileCaps L R) (r : L ⊕ R) (h : ℕ) :
    matrixLargestEigenvalue (rootHermitian s r h) = (rootedHilbert s r).ballUpperEdge h := by
  let K := rootedHilbert s r
  let : FiniteDimensional ℂ (K.ballSection h) := K.ballSection_finiteDimensional h
  let P := (K.ballCompression h).toLinearMap
  let A := rootHermitian s r h
  have spec : spectrum ℂ P = spectrum ℂ A.val := by
    let U := LinearMap.toMatrixAlgEquiv (pointBasis s r h).toBasis
    have he : U P = A.val := compression_matrix s r h
    rw [← he]
    exact (AlgEquiv.spectrum_eq U P).symm
  obtain ⟨hm, hupper⟩ := matrixLargestEigenvalue_isGreatest A
  apply le_antisymm
  · have hm' := spectrum.algebraMap_mem ℂ hm
    rw [← spec] at hm'
    obtain ⟨x, hx⟩ := (Module.End.HasEigenvalue.of_mem_spectrum hm').exists_hasEigenvector
    have he := Module.End.mem_eigenspace_iff.mp hx.1
    have hq : (K.ballCompression h).rayleighQuotient x = matrixLargestEigenvalue A := by
      change (inner ℂ (P x) x).re / ‖x‖ ^ 2 = _
      rw [he, inner_smul_left, inner_self_eq_norm_sq_to_K]
      change ((star (matrixLargestEigenvalue A : ℂ))*(‖x‖:ℂ)^2).re / ‖x‖^2 = _
      simp [← Complex.ofReal_pow, ← Complex.ofReal_mul]
      have hx' : x.val ≠ 0 := fun hh => hx.2 (Subtype.ext hh)
      exact mul_div_cancel_right₀ _ (pow_ne_zero 2 (norm_ne_zero_iff.mpr hx'))
    exact hq ▸ K.ballUpperEdge_bounds_rayleigh h x hx.2
  · apply hupper
    apply spectrum.of_algebraMap_mem ℂ
    rw [←spec]
    exact (K.ballUpperEdge_eigenvalue h).mem_spectrum

end
end AnisotropicBarriers.ProfileFloor

open SimpleGraph Matrix
open scoped BigOperators Matrix.Norms.L2Operator
namespace AnisotropicBarriers.ProfileFloor
noncomputable section
set_option backward.isDefEq.respectTransparency false
variable {L R : Type} [Fintype L] [Fintype R] (D : FloorProfileData L R)
local instance (α : Type*) : DecidableEq α := Classical.decEq _
local instance (p : Prop) : Decidable p := Classical.propDecidable p

def label (e : D.Edge) : Sym2 (D.Row ⊕ D.Col) := s(Sum.inl (D.ends e).1, Sum.inr (D.ends e).2)
def graph : SimpleGraph (D.Row ⊕ D.Col) := .fromEdgeSet (Set.range (label D))

theorem label_inj : Function.Injective (label D) := by
  intro e f he
  rcases Sym2.eq_iff.mp he with ⟨hl, hr⟩ | ⟨hl, _⟩
  · exact D.ends_injective (Prod.ext (Sum.inl.inj hl) (Sum.inr.inj hr))
  · contradiction

theorem label_mem (e : D.Edge) : label D e ∈ (graph D).edgeSet := by
  apply (graph D).mem_edgeSet.mpr
  exact (SimpleGraph.fromEdgeSet_adj _).mpr ⟨⟨e, rfl⟩, Sum.inl_ne_inr⟩

theorem graph_range : (graph D).edgeSet = Set.range (label D) := by
  apply Set.Subset.antisymm
  · rw [graph, SimpleGraph.edgeSet_fromEdgeSet]
    exact Set.sdiff_subset
  · rintro _ ⟨e, rfl⟩
    exact label_mem D e

def labelEquiv : D.Edge ≃ (graph D).edgeSet := Equiv.ofBijective
  (fun e => ⟨label D e, label_mem D e⟩)
  ⟨fun _ _ hh => label_inj D (congrArg Subtype.val hh), fun v => by
    have hv : v.val ∈ Set.range (label D) := (graph_range D).le v.property
    obtain ⟨e, he⟩ := hv
    exact ⟨e, Subtype.ext he⟩⟩

theorem label_words (e : D.Edge) :
    label D e = s(D.wordEquiv.symm e.1, D.wordEquiv.symm (D.tip e)) := by
  have hl : D.wordEquiv (Sum.inl (D.ends e).1) = D.leftWord (D.ends e).1 := rfl
  have hr : D.wordEquiv (Sum.inr (D.ends e).2) = D.rightWord (D.ends e).2 := rfl
  rcases D.ends_orient e with ⟨ha, hb⟩ | ⟨ha, hb⟩
  · rw [← hl] at ha
    rw [← hr] at hb
    simp [label, ← ha, ← hb]
  · rw [← hl] at ha
    rw [← hr] at hb
    simp [label, ← ha, ← hb, Sym2.eq_swap]

theorem edge_adj (e : D.Edge) : (graph D).Adj (D.wordEquiv.symm e.1) (D.wordEquiv.symm (D.tip e)) := by
  rw [← SimpleGraph.mem_edgeSet, ← label_words]
  exact label_mem D e

private theorem rootReach (v : D.Vertex) : (graph D).Reachable
    (D.wordEquiv.symm (D.tree.root D.rootState)) (D.wordEquiv.symm v) := by
  rcases D.root_or_tip v with hv | ⟨e, he⟩
  · rw [hv]
  · have hp : D.tree.level e.1 < D.tree.level v := by rw [← he]; simp [FloorProfileData.tip]
    rw [← he]
    exact (rootReach e.1).trans (edge_adj D e).reachable
termination_by D.tree.level v

def vertexEquiv : Option D.Edge ≃ D.Vertex := Equiv.ofBijective
  (fun e => e.elim (D.tree.root D.rootState) D.tip) ⟨by
    rintro (_|e) (_|f) he
    · rfl
    · exact ((D.tip_ne_root f) he.symm).elim
    · exact ((D.tip_ne_root e) he).elim
    · exact congrArg some (D.tip_injective he), by
    intro v
    rcases D.root_or_tip v with hv | ⟨e, he⟩
    · exact ⟨none, hv.symm⟩
    · exact ⟨some e, he⟩⟩

theorem graph_tree : (graph D).IsTree := by
  apply SimpleGraph.isTree_iff_connected_and_card.mpr
  constructor
  · apply (SimpleGraph.connected_iff_exists_forall_reachable _).mpr
    refine ⟨D.wordEquiv.symm (D.tree.root D.rootState), fun w => ?_⟩
    simpa only [Equiv.symm_apply_apply] using rootReach D (D.wordEquiv w)
  · rw [← Nat.card_congr (labelEquiv D), Nat.card_congr D.wordEquiv, ← Nat.card_congr (vertexEquiv D)]
    simp

end
end AnisotropicBarriers.ProfileFloor

open Matrix SimpleGraph
open scoped BigOperators Matrix.Norms.L2Operator
namespace AnisotropicBarriers.ProfileFloor
noncomputable section
set_option backward.isDefEq.respectTransparency false
local instance (α : Type*) : DecidableEq α := Classical.decEq _
local instance (p : Prop) : Decidable p := Classical.propDecidable _
variable {L R : Type} [Fintype L] [Fintype R] (D : FloorProfileData L R)

def weight (_ : Sym2 (D.Row ⊕ D.Col)) : ℝ := (Real.sqrt D.N)⁻¹

def signing (z : rectangleChoices D.matrixData) (q : Sym2 (D.Row ⊕ D.Col)) : ℂ :=
  if h : q ∈ (graph D).edgeSet then (z ((labelEquiv D).symm ⟨q, h⟩)).val else 1

theorem signing_label (z : rectangleChoices D.matrixData) (e : D.Edge) : signing D z (label D e) = (z e).val := by
  rw [signing, dite_eq_left (label_mem D e)]
  change (z ((labelEquiv D).symm (labelEquiv D e))).val = _
  rw [Equiv.symm_apply_apply]

theorem signing_valid (z : rectangleChoices D.matrixData) (q : Sym2 (D.Row ⊕ D.Col)) (hq : q ∈ (graph D).edgeSet) :
    signing D z q = 1 ∨ signing D z q = -1 := by
  rw [signing, dite_eq_left hq]
  let e := (labelEquiv D).symm ⟨q, hq⟩
  have he : (z e).val ∈ finiteLawSupport floorFairSignLaw := (z e).property
  simpa [floorFairSign_support] using he

theorem adj_iff (u v : D.Row ⊕ D.Col) : (graph D).Adj u v ↔ ∃ e, label D e = s(u, v) := by
  rw [← SimpleGraph.mem_edgeSet, graph_range]
  rfl

theorem bipartite : RespectsBipartition (graph D) := by
  constructor <;> intro i j hg <;> obtain ⟨e, he⟩ := (adj_iff D _ _).mp hg <;>
    rcases Sym2.eq_iff.mp he with ⟨hu, hv⟩ | ⟨hu, hv⟩ <;> contradiction

private theorem label_cross (e : D.Edge) (i : D.Row) (j : D.Col) :
    label D e = s(Sum.inl i, Sum.inr j) ↔ D.ends e = (i, j) := by
  constructor
  · intro h
    rcases Sym2.eq_iff.mp h with ⟨hu, hv⟩ | ⟨hu, hv⟩
    · exact Prod.ext (Sum.inl.inj hu) (Sum.inr.inj hv)
    · contradiction
  · intro h
    simp [label, h]

theorem signed_rectangle (z : rectangleChoices D.matrixData) :
    rectangleZ D.matrixData z = forestRectangle (graph D) (weight D) (signing D z) := by
  rw [D.signed_draw]
  ext i j
  rw [Matrix.sum_apply]
  have term (e : D.Edge) :
      ((z e).val • D.matrixUnit e) i j =
        if D.ends e = (i, j) then (z e).val * floorUnitWeight D.N else 0 := by
    by_cases h : D.ends e = (i, j)
    · simp [FloorProfileData.matrixUnit, h, Matrix.smul_apply]
    · have h' : ¬((D.ends e).1 = i ∧ (D.ends e).2 = j) := fun he => h (Prod.ext he.1 he.2)
      simp [FloorProfileData.matrixUnit, Matrix.smul_apply, h, h']
  simp only [term, forestRectangle, signedForestAdjacency, Matrix.of_apply]
  by_cases hg : (graph D).Adj (Sum.inl i) (Sum.inr j)
  · obtain ⟨e, he⟩ := (adj_iff D _ _).mp hg
    have hp := (label_cross D e i j).mp he
    rw [ite_eq_left hg, ←he, signing_label, Finset.sum_eq_single e, ite_eq_left hp]
    · rfl
    · intro f _ hf
      rw [ite_eq_right (fun hk => hf (D.ends_injective (hk.trans hp.symm)))]
    · simp
  · rw [ite_eq_right hg]
    apply Finset.sum_eq_zero
    intro e _
    rw [ite_eq_right (fun he => hg ((adj_iff D _ _).mpr ⟨e, (label_cross D e i j).mpr he⟩))]

theorem signed_norm (z : rectangleChoices D.matrixData) :
    rectangleNorm D.matrixData z = ‖unsignedForestRectangle (graph D) (weight D)‖ := by
  change ‖rectangleZ D.matrixData z‖ = _
  rw [signed_rectangle]
  exact forestRectangle_norm _ (graph_tree D).isAcyclic _ _ (signing_valid D z)

end
end AnisotropicBarriers.ProfileFloor

open Matrix
open scoped Matrix.Norms.L2Operator BigOperators
namespace AnisotropicBarriers.ProfileFloor
noncomputable section
variable {I J : Type*} [Fintype I] [Fintype J] [DecidableEq I] [DecidableEq J]
private def leftPart (x : EuclideanSpace ℂ (I ⊕ J)) : EuclideanSpace ℂ I := WithLp.toLp 2 fun i => x (.inl i)
private def rightPart (x : EuclideanSpace ℂ (I ⊕ J)) : EuclideanSpace ℂ J := WithLp.toLp 2 fun j => x (.inr j)

omit [DecidableEq I] [DecidableEq J] in
private theorem norm_parts (x : EuclideanSpace ℂ (I ⊕ J)) : ‖x‖^2 = ‖leftPart x‖^2 + ‖rightPart x‖^2 := by
  simp [EuclideanSpace.norm_sq_eq, Fintype.sum_sum_type, leftPart, rightPart]

/-- The norm of the finite unsigned bipartite adjacency is bounded by the rectangular norm. -/
theorem norm_block (A : Matrix I J ℂ) : ‖Matrix.fromBlocks 0 A Aᴴ 0‖ ≤ ‖A‖ := by
  let M := Matrix.fromBlocks (0 : Matrix I I ℂ) A Aᴴ (0 : Matrix J J ℂ)
  let P := Matrix.toEuclideanCLM (n := I ⊕ J) (𝕜 := ℂ) M
  change ‖P‖ ≤ ‖A‖
  apply P.opNorm_le_bound (norm_nonneg _)
  intro x
  let l := leftPart x
  let r := rightPart x
  have hl : leftPart (P x) = WithLp.toLp 2 (A *ᵥ WithLp.ofLp r) := by
    apply PiLp.ext
    intro i
    change (M *ᵥ WithLp.ofLp x) (.inl i) = (A *ᵥ WithLp.ofLp r) i
    simp [M, Matrix.mulVec, dotProduct, Fintype.sum_sum_type, r, rightPart, Matrix.fromBlocks]
  have hr : rightPart (P x) = WithLp.toLp 2 (Aᴴ *ᵥ WithLp.ofLp l) := by
    apply PiLp.ext
    intro j
    change (M *ᵥ WithLp.ofLp x) (.inr j) = (Aᴴ *ᵥ WithLp.ofLp l) j
    simp [M, Matrix.mulVec, dotProduct, Fintype.sum_sum_type, l, leftPart, Matrix.fromBlocks]
  have bl := Matrix.l2_opNorm_mulVec A r
  have br := Matrix.l2_opNorm_mulVec Aᴴ l
  rw [Matrix.l2_opNorm_conjTranspose] at br
  have h₁ := pow_le_pow_left₀ (norm_nonneg _) bl 2
  have h₂ := pow_le_pow_left₀ (norm_nonneg _) br 2
  have hs : ‖P x‖^2 ≤ (‖A‖*‖x‖)^2 := by
    rw [norm_parts (P x), hl, hr, mul_pow, norm_parts x]
    change _ ≤ ‖A‖ ^ 2 * (‖l‖ ^ 2 + ‖r‖ ^ 2)
    simp only [mul_pow] at h₁ h₂
    exact (add_le_add h₁ h₂).trans_eq (by ring)
  nlinarith [norm_nonneg (P x), mul_nonneg (norm_nonneg A) (norm_nonneg x)]

theorem norm_rect_le_block (A : Matrix I J ℂ) : ‖A‖ ≤ ‖Matrix.fromBlocks 0 A Aᴴ 0‖ := by
  let M := Matrix.fromBlocks (0 : Matrix I I ℂ) A Aᴴ (0 : Matrix J J ℂ)
  let U := (Matrix.toEuclideanLin.trans LinearMap.toContinuousLinearMap) A
  let P := Matrix.toEuclideanCLM (n := I ⊕ J) (𝕜 := ℂ) M
  change ‖U‖ ≤ ‖P‖
  apply U.opNorm_le_bound (norm_nonneg _)
  intro x
  let y : EuclideanSpace ℂ (I ⊕ J) := WithLp.toLp 2 (Sum.elim (fun _ => 0) (WithLp.ofLp x))
  have h₀ : leftPart y = 0 := by ext; rfl
  have h₁ : rightPart y = x := rfl
  have hy : ‖y‖ = ‖x‖ := by
    have hs := norm_parts y
    rw [h₀, h₁, norm_zero, zero_pow (by decide), zero_add] at hs
    nlinarith [norm_nonneg y, norm_nonneg x]
  have hx : leftPart (P y) = U x := by
    apply PiLp.ext
    intro i
    change (M *ᵥ WithLp.ofLp y) (.inl i) = (A *ᵥ WithLp.ofLp x) i
    simp [M, y, Matrix.mulVec, dotProduct, Fintype.sum_sum_type, Matrix.fromBlocks]
  have hs := norm_parts (P y)
  rw [hx] at hs
  have hle : ‖U x‖ ≤ ‖P y‖ := by nlinarith [sq_nonneg ‖rightPart (P y)‖, norm_nonneg (P y), norm_nonneg (U x)]
  exact hle.trans ((P.le_opNorm y).trans_eq (by rw [hy]))

end
end AnisotropicBarriers.ProfileFloor

open Matrix SimpleGraph
open scoped BigOperators Matrix.Norms.L2Operator
namespace AnisotropicBarriers.ProfileFloor
noncomputable section
set_option backward.isDefEq.respectTransparency false
local instance (α : Type*) : DecidableEq α := Classical.decEq _
local instance (p : Prop) : Decidable p := Classical.propDecidable _
open HistoryBall
variable {L R : Type} [Fintype L] [Fintype R] (D : FloorProfileData L R)
abbrev ballIndices := Ball D.caps D.root D.height
def words : D.Row ⊕ D.Col ≃ FloorHistoryCount.BallWord D :=
  D.wordEquiv.trans {
    toFun := FloorHistoryCount.asBall D
    invFun := Subtype.val
    left_inv := fun _ => rfl
    right_inv := fun _ => Subtype.ext rfl }

theorem floor_entry (u v : D.Row ⊕ D.Col) :
    (floorUnsignedAdjacency D (words D u) (words D v) : ℂ) = forestAdjacency (graph D) (weight D) u v := by
  have rem (e : D.Edge) :
      ((e.1 = (words D u).val ∧ D.tip e = (words D v).val) ∨
       (e.1 = (words D v).val ∧ D.tip e = (words D u).val)) ↔ label D e = s(u, v) := by
    rw [label_words, Sym2.eq_iff]
    simp only [Equiv.symm_apply_eq]
    rfl
  have base : floorUnsignedAdjacency D (words D u) (words D v) =
      if (graph D).Adj u v then (Real.sqrt D.N)⁻¹ else 0 := by
    unfold floorUnsignedAdjacency
    simp only [rem]
    by_cases hg : (graph D).Adj u v
    · obtain ⟨e, he⟩ := (adj_iff D u v).mp hg
      rw [ite_eq_left hg, Finset.sum_eq_single e, ite_eq_left he]
      · intro f _ hf
        exact ite_eq_right (fun hh => hf (label_inj D (hh.trans he.symm)))
      · simp
    · rw [ite_eq_right hg]
      apply Finset.sum_eq_zero
      intro e _
      exact ite_eq_right (fun hh => hg ((adj_iff D u v).mpr ⟨e, hh⟩))
  rw [base]
  by_cases hg : (graph D).Adj u v <;> simp [forestAdjacency, weight, hg]

def indicators (a : ballIndices D) (x : FloorHistoryCount.BallWord D) : ℝ :=
  floorHistoryIndicator D.caps D.N D.height D.root (history D.caps D.root D.height a) x

def synthesis : Matrix (D.Row ⊕ D.Col) (ballIndices D) ℂ :=
  Matrix.of fun u a => (indicators D a (words D u) : ℂ)

private theorem reindex₂ {U V : Type*} [Fintype U] [Fintype V] (E : U ≃ V) (f : V → V → ℂ) :
    (∑ u : U, ∑ v : U, f (E u) (E v)) = ∑ x : V, ∑ y : V, f x y := by
  simp only [E.sum_comp]
  exact E.sum_comp (fun v => ∑ y, f v y)

theorem compressed_factor :
    compressed D.caps D.root D.height D.N = (synthesis D)ᴴ * forestAdjacency (graph D) (weight D) * synthesis D := by
  ext a b
  let F (x y : FloorHistoryCount.BallWord D) : ℂ :=
    (indicators D a x : ℂ) * (floorUnsignedAdjacency D x y : ℂ) * (indicators D b y : ℂ)
  calc
    _ = ∑ x, ∑ y, F x y := by
      change ((∑ x, ∑ y, indicators D a x * floorUnsignedAdjacency D x y * indicators D b y : ℝ) : ℂ) = _
      push_cast
      rfl
    _ = ∑ u, ∑ v, F (words D u) (words D v) := (reindex₂ (words D) F).symm
    _ = _ := by
      simp only [Matrix.mul_apply, Matrix.conjTranspose_apply, synthesis, Matrix.of_apply,
        Complex.star_def, Complex.conj_ofReal, Finset.sum_mul, F, floor_entry]
      rw [Finset.sum_comm]

theorem orthogonal_columns
    (ho : Orthonormal ℝ (floorHistoryIndicator D.caps D.N D.height D.root)) :
    (synthesis D)ᴴ * synthesis D = 1 := by
  ext a b
  let e := (profileHistoryBallEquiv D.caps D.root D.height).symm
  have hh := orthonormal_iff_ite.mp ho (e a) (e b)
  have hr : (∑ x : FloorHistoryCount.BallWord D, indicators D a x * indicators D b x) = if a=b then 1 else 0 := by
    simpa [PiLp.inner_apply, RCLike.inner_apply, indicators, history, e, mul_comm] using hh
  have hr' : (∑ u : D.Row ⊕ D.Col, indicators D a (words D u) * indicators D b (words D u)) =
      if a=b then 1 else 0 := ((words D).sum_comp (fun x => indicators D a x * indicators D b x)).trans hr
  simp only [Matrix.mul_apply, Matrix.conjTranspose_apply, synthesis, Matrix.of_apply,
    Complex.star_def, Complex.conj_ofReal, Matrix.one_apply]
  simpa only [Complex.ofReal_sum, Complex.ofReal_mul, apply_ite Complex.ofReal, Complex.ofReal_one, Complex.ofReal_zero]
    using congrArg Complex.ofReal hr'

end
end AnisotropicBarriers.ProfileFloor

open Matrix SimpleGraph
open scoped BigOperators Matrix.Norms.L2Operator
namespace AnisotropicBarriers.ProfileFloor
noncomputable section
set_option backward.isDefEq.respectTransparency false
local instance (α : Type*) : DecidableEq α := Classical.decEq _
local instance (p : Prop) : Decidable p := Classical.propDecidable _
open HistoryBall
variable {L R : Type} [Fintype L] [Fintype R] (D : FloorProfileData L R)

theorem compressed_le_discrepancy
    (ho : Orthonormal ℝ (floorHistoryIndicator D.caps D.N D.height D.root))
    (M : profileModel D.Edge D.dimL D.dimR D.caps) (hM : D.Realizes M) :
    matrixLargestEigenvalue (compressedHermitian D.caps D.root D.height D.N) ≤ profileDiscrepancy M := by
  let P := synthesis D
  let G := forestAdjacency (graph D) (weight D)
  let B := unsignedForestRectangle (graph D) (weight D)
  let A := compressedHermitian D.caps D.root D.height D.N
  have hi : ‖P‖ ≤ 1 := by
    have hs := Matrix.l2_opNorm_conjTranspose_mul_self P
    have hp : Pᴴ * P = 1 := orthogonal_columns D ho
    rw [hp, norm_one] at hs
    nlinarith [norm_nonneg P]
  have hn : ‖G‖ ≤ ‖B‖ := by
    dsimp only [G, B]
    rw [forestAdjacency_block _ _ (bipartite D)]
    exact norm_block _
  have hgb : ‖A.val‖ ≤ ‖B‖ := calc
    _ = ‖Pᴴ * G * P‖ := congrArg norm (compressed_factor D)
    _ ≤ ‖Pᴴ * G‖*‖P‖ := Matrix.l2_opNorm_mul _ _
    _ ≤ (‖Pᴴ‖*‖G‖)*‖P‖ := by gcongr; exact Matrix.l2_opNorm_mul _ _
    _ ≤ (1*‖B‖)*1 := by rw [Matrix.l2_opNorm_conjTranspose]; gcongr
    _ = _ := by ring
  have hm := (matrixLargestEigenvalue_isGreatest A).1
  have hu : matrixLargestEigenvalue A ≤ ‖A.val‖ := by
    have hv := spectrum.norm_le_norm_of_mem (spectrum.algebraMap_mem ℂ hm)
    exact (le_abs_self _).trans (by simpa using hv)
  obtain ⟨z, hz, _⟩ := profileDiscrepancy_attains M
  rw [← hz]
  exact (hu.trans hgb).trans_eq (by
    obtain ⟨m, hm⟩ := M
    have he : m = D.matrixData := hM.matrix
    subst m
    exact (signed_norm D z).symm)

end
end AnisotropicBarriers.ProfileFloor

open Matrix Filter
open scoped ComplexOrder Topology Matrix.Norms.L2Operator
namespace AnisotropicBarriers.ProfileFloor
noncomputable section
set_option backward.isDefEq.respectTransparency false
local instance (α : Type*) : DecidableEq α := Classical.decEq _
variable {L R : Type} [Fintype L] [Fintype R] (s : ProfileCaps L R)

private theorem semidefinite_empty {V : Type*} [Fintype V] [IsEmpty V] (A : Matrix V V ℂ) : A.PosSemidef := by
  rw [Subsingleton.elim A 0]
  exact Matrix.PosSemidef.zero

/-- The empty admissible forest, with empty index set, zero fibres and the prescribed fair-sign law. -/
def emptyForest : profileModel Empty (fun _ : L => 0) (fun _ : R => 0) s := by
  let M : rectangleModel Empty (profileFiberIndex (fun _ : L => 0)) (profileFiberIndex (fun _ : R => 0)) :=
    signedFloorUnits 1 Empty.elim
  have : IsEmpty (profileFiberIndex (fun _ : L => 0)) := ⟨fun j => Fin.elim0 j.2⟩
  have : IsEmpty (profileFiberIndex (fun _ : R => 0)) := ⟨fun j => Fin.elim0 j.2⟩
  exact ⟨M, ⟨fun _ => semidefinite_empty (V := profileFiberIndex (fun _ : L => 0)) _, fun _ => semidefinite_empty (V := profileFiberIndex (fun _ : R => 0)) _⟩⟩

theorem empty_discrepancy : profileDiscrepancy (emptyForest s) = 0 := by
  obtain ⟨x, hx, _⟩ := profileDiscrepancy_attains (emptyForest s)
  rw [←hx]
  change ‖rectangleZ (emptyForest s).val x‖ = 0
  simp [rectangleZ]

abbrev datum (r : L ⊕ R) (h N : ℕ) : FloorProfileData L R := ⟨s, N, h, r⟩

theorem isolated_tree (r : L ⊕ R) : ∃ N : ℕ, 0 < N ∧
    let D := datum s r 0 N
    letI : Fintype D.Edge := D.edgeFintype
    ∃ M : profileModel D.Edge D.dimL D.dimR s, D.Realizes M ∧ IsEmpty D.Edge ∧ profileDiscrepancy M = 0 := by
  obtain ⟨N, hN, hreal⟩ := treeProfileCaps s 0 r
  let D := datum s r 0 N
  let : Fintype D.Edge := D.edgeFintype
  obtain ⟨M, hM⟩ : ∃ M : profileModel D.Edge D.dimL D.dimR s, D.Realizes M := hreal N le_rfl
  have hem : IsEmpty D.Edge := by
    constructor
    intro e
    have hw := floorTree_valid_length s N 0 r D.rootState e.1.val e.1.property
    have hr : e.1 = D.tree.root D.rootState := (D.tree.level_eq_zero_iff e.1).mp (Nat.eq_zero_of_le_zero hw)
    have emp : IsEmpty (D.tree.Child (D.tree.vertexType e.1)) := by
      rw [hr, D.tree.vertexType_root]
      exact floorTree_depthZero s N r
    exact emp.false e.2
  refine ⟨N, hN, M, hM, hem, ?_⟩
  obtain ⟨z, hz, _⟩ := profileDiscrepancy_attains M
  rw [← hz]
  change ‖rectangleZ M.val z‖ = 0
  have : IsEmpty D.Edge := hem
  simp [rectangleZ]

/-- For positive tolerance, first choose a root and depth. Every sufficiently large denominator
then yields a feasible fair-sign tree whose original support minimum obeys the claimed lower bound. -/
theorem eventual_trees [Nonempty (L ⊕ R)] (ε : ℝ) (hε : 0 < ε) :
    ∃ (r : L ⊕ R) (h : ℕ), ∀ᶠ N : ℕ in atTop, 0 < N ∧
      let D := datum s r h N
      letI : Fintype D.Edge := D.edgeFintype
      ∃ M : profileModel D.Edge D.dimL D.dimR s, D.Realizes M ∧
        profileScalars s - ε < profileDiscrepancy M ∧
        ∀ z : rectangleChoices M.val, profileScalars s - ε < rectangleNorm M.val z := by
  obtain ⟨r, h, hball⟩ := profileFiniteBall_near s (ε/2) (half_pos hε)
  have hclose := profileFixedBall_discretization s r h (ε/2) (half_pos hε) (root_eigenvalue s r h)
  obtain ⟨n₀, hn₀, htree⟩ := treeProfileCaps s h r
  refine ⟨r, h, ?_⟩
  filter_upwards [hclose, (historyLimit s r h).realizedHistories, eventually_ge_atTop n₀] with N hN ho hg
  let D := datum s r h N
  let : Fintype D.Edge := D.edgeFintype
  obtain ⟨M, hM⟩ : ∃ M : profileModel D.Edge D.dimL D.dimR s, D.Realizes M := htree N hg
  have hb := compressed_le_discrepancy D ho.2 M hM
  have hl : profileScalars s - ε < profileDiscrepancy M := by
    change matrixLargestEigenvalue (HistoryBall.compressedHermitian s r h N) ≤ _ at hb
    linarith
  refine ⟨hn₀.trans_le hg, M, hM, hl, ?_⟩
  obtain ⟨z, _, hz⟩ := profileDiscrepancy_attains M
  exact fun y => hl.trans_le (hz y)

end
end AnisotropicBarriers.ProfileFloor

open Matrix SimpleGraph
open scoped BigOperators Matrix.Norms.L2Operator
namespace AnisotropicBarriers.ProfileFloor
noncomputable section
set_option backward.isDefEq.respectTransparency false
local instance (α : Type*) : DecidableEq α := Classical.decEq _
local instance (p : Prop) : Decidable p := Classical.propDecidable _
variable {L R : Type} [Fintype L] [Fintype R] (D : FloorProfileData L R)

def capSum (s : ProfileCaps L R) : ℝ := ∑ v, ∑ w, (s.prune.cap v w : ℝ)
theorem capSum_nonneg (s : ProfileCaps L R) : 0 ≤ capSum s := by unfold capSum; positivity

theorem child_ratio (v : D.Vertex) (hN : 0 < D.N) :
    (Fintype.card (D.tree.Child (D.tree.vertexType v)) : ℝ) / D.N ≤ capSum D.caps := by
  let t := D.tree.vertexType v
  have hg (w : L ⊕ R) : (floorChildCount D.caps D.N t w : ℝ) ≤ (D.N : ℝ) * D.caps.prune.cap t.2.1 w := by
    apply le_trans _ (finiteProfileFloor_le D.caps D.N t.2.1 w)
    exact_mod_cast (show floorChildCount D.caps D.N t w ≤ finiteProfileFloor D.caps D.N t.2.1 w by
      unfold floorChildCount
      split <;> omega)
  have hcard : Fintype.card (D.tree.Child t) = ∑ w : L ⊕ R, floorChildCount D.caps D.N t w := by
    change Fintype.card (Σ w : L ⊕ R, Fin (floorChildCount D.caps D.N t w)) = _
    simp
  rw [hcard, Nat.cast_sum]
  apply (div_le_iff₀ (show (0 : ℝ)<D.N by exact_mod_cast hN)).mpr
  refine (Finset.sum_le_sum (fun w _ => hg w)).trans ?_
  rw [←Finset.mul_sum, mul_comm]
  apply mul_le_mul_of_nonneg_right _ (by positivity)
  exact Finset.single_le_sum (fun x _ => Finset.sum_nonneg fun w _ => NNReal.coe_nonneg _) (Finset.mem_univ t.2.1)

private def Directed (u v : D.Row ⊕ D.Col) : Prop :=
  ∃ e : D.Edge, D.wordEquiv.symm (D.tip e) = u ∧ D.wordEquiv.symm e.1 = v
private def down : Matrix (D.Row ⊕ D.Col) (D.Row ⊕ D.Col) ℂ :=
  Matrix.of fun u v => if Directed D u v then floorUnitWeight D.N else 0

private theorem directed_asymm (u v : D.Row ⊕ D.Col) (h : Directed D u v) : ¬Directed D v u := by
  rintro ⟨f, ht, hp⟩
  obtain ⟨e, et, ep⟩ := h
  have h₁ := congrArg D.tree.level (D.wordEquiv.symm.injective (et.trans hp.symm))
  have h₂ := congrArg D.tree.level (D.wordEquiv.symm.injective (ht.trans ep.symm))
  simp only [FloorProfileData.tip, treeModel.level_child] at h₁ h₂
  omega

private theorem graph_both : forestAdjacency (graph D) (weight D) = down D + (down D)ᴴ := by
  ext u v
  have hiff : (graph D).Adj u v ↔ Directed D u v ∨ Directed D v u := by
    rw [adj_iff]
    constructor
    · rintro ⟨e, he⟩
      rw [label_words, Sym2.eq_iff] at he
      rcases he with ⟨hp, ht⟩ | ⟨hp, ht⟩
      · exact .inr ⟨e, ht, hp⟩
      · exact .inl ⟨e, ht, hp⟩
    · rintro (⟨e, ht, hp⟩ | ⟨e, ht, hp⟩)
      · exact ⟨e, (label_words D e).trans (Sym2.eq_iff.mpr (Or.inr ⟨hp, ht⟩))⟩
      · exact ⟨e, (label_words D e).trans (Sym2.eq_iff.mpr (Or.inl ⟨hp, ht⟩))⟩
  by_cases h : Directed D u v
  · simp [forestAdjacency, down, Matrix.conjTranspose_apply, hiff, h, directed_asymm D u v h, weight, floorUnitWeight]
  · by_cases k : Directed D v u <;> simp [forestAdjacency, down, Matrix.conjTranspose_apply, hiff, h, k, weight, floorUnitWeight]

private def vertices := (vertexEquiv D).trans D.wordEquiv.symm

private theorem down_none (x : EuclideanSpace ℂ (D.Row ⊕ D.Col)) :
    (down D *ᵥ WithLp.ofLp x) (vertices D none) = 0 := by
  have hn (v) : ¬Directed D (vertices D none) v := by
    rintro ⟨e, he, _⟩
    exact D.tip_ne_root e (D.wordEquiv.symm.injective he)
  simp [Matrix.mulVec, dotProduct, down, hn]

private theorem down_some (e : D.Edge) (x : EuclideanSpace ℂ (D.Row ⊕ D.Col)) :
    (down D *ᵥ WithLp.ofLp x) (vertices D (some e)) = floorUnitWeight D.N * x (D.wordEquiv.symm e.1) := by
  have hf (v) : Directed D (vertices D (some e)) v ↔ D.wordEquiv.symm e.1 = v := by
    constructor
    · rintro ⟨f, ht, hp⟩
      have he : f=e := D.tip_injective (D.wordEquiv.symm.injective ht)
      exact he ▸ hp
    · exact fun he => ⟨e, rfl, he⟩
  simp [Matrix.mulVec, dotProduct, down, hf, ite_mul]

private theorem down_norm (hN : 0 < D.N) : ‖down D‖ ≤ capSum D.caps + 1 := by
  let W := floorUnitWeight D.N
  have hn : (0 : ℝ) < D.N := by exact_mod_cast hN
  have hw : ‖W‖^2 = (D.N : ℝ)⁻¹ := by
    have a := congrArg norm (floorUnitWeight_sq D.N)
    rw [norm_mul, norm_inv] at a
    simpa only [W, pow_two, Complex.norm_natCast] using a
  have hC := capSum_nonneg D.caps
  let P := Matrix.toEuclideanCLM (n := D.Row ⊕ D.Col) (𝕜 := ℂ) (down D)
  change ‖P‖ ≤ _
  apply P.opNorm_le_bound (by linarith)
  intro x
  have hsq : ‖P x‖^2 ≤ capSum D.caps * ‖x‖^2 := calc
    _ = ∑ q : Option D.Edge, ‖(down D *ᵥ WithLp.ofLp x) (vertices D q)‖^2 := by
      rw [EuclideanSpace.norm_sq_eq]
      exact ((vertices D).sum_comp (fun v => ‖(down D *ᵥ WithLp.ofLp x) v‖^2)).symm
    _ = ∑ e : D.Edge, ((D.N : ℝ)⁻¹ * ‖x (D.wordEquiv.symm e.1)‖^2) := by
      rw [Fintype.sum_option, down_none]
      simp only [norm_zero, down_some, norm_mul, mul_pow]
      rw [show ‖floorUnitWeight D.N‖^2=(D.N : ℝ)⁻¹ from hw]
      norm_num
    _ = ∑ v : D.Vertex, (Fintype.card (D.tree.Child (D.tree.vertexType v)) : ℝ)/D.N * ‖x (D.wordEquiv.symm v)‖^2 := by
      rw [Fintype.sum_sigma]
      simp [div_eq_mul_inv, mul_assoc]
    _ ≤ ∑ v : D.Vertex, capSum D.caps * ‖x (D.wordEquiv.symm v)‖^2 := by
      apply Finset.sum_le_sum
      intro v _
      exact mul_le_mul_of_nonneg_right (child_ratio D v hN) (sq_nonneg _)
    _ = _ := by
      rw [← Finset.mul_sum, EuclideanSpace.norm_sq_eq]
      exact congrArg (capSum D.caps * ·) (D.wordEquiv.symm.sum_comp (fun v => ‖x v‖^2))
  have hd : capSum D.caps ≤ (capSum D.caps + 1)^2 := by nlinarith [sq_nonneg (capSum D.caps)]
  have hu := hsq.trans (mul_le_mul_of_nonneg_right hd (sq_nonneg ‖x‖))
  rw [←mul_pow] at hu
  nlinarith [mul_nonneg (show 0 ≤ capSum D.caps+1 by linarith) (norm_nonneg x), norm_nonneg (P x)]

theorem graph_norm_uniform (hN : 0 < D.N) : ‖forestAdjacency (graph D) (weight D)‖ ≤ 2*(capSum D.caps+1) := by
  rw [graph_both]
  refine (norm_add_le _ _).trans ?_
  rw [Matrix.l2_opNorm_conjTranspose]
  linarith [down_norm D hN]

end
end AnisotropicBarriers.ProfileFloor

open Matrix
open scoped Matrix.Norms.L2Operator
namespace AnisotropicBarriers.ProfileFloor
noncomputable section
set_option backward.isDefEq.respectTransparency false
local instance (α : Type*) : DecidableEq α := Classical.decEq _
variable {L R : Type} [Fintype L] [Fintype R] (D : FloorProfileData L R)

theorem all_signs (M : profileModel D.Edge D.dimL D.dimR D.caps) (hM : D.Realizes M)
    (z : rectangleChoices M.val) : rectangleNorm M.val z = ‖unsignedForestRectangle (graph D) (weight D)‖ := by
  obtain ⟨m, hm⟩ := M
  have he : m = D.matrixData := hM.matrix
  subst m
  exact signed_norm D z

theorem minimum_eq (M : profileModel D.Edge D.dimL D.dimR D.caps) (hM : D.Realizes M) :
    profileDiscrepancy M = ‖unsignedForestRectangle (graph D) (weight D)‖ := by
  obtain ⟨z, hz, _⟩ := profileDiscrepancy_attains M
  exact hz.symm.trans (all_signs D M hM z)

theorem tree_uniform (hN : 0 < D.N) (M : profileModel D.Edge D.dimL D.dimR D.caps) (hM : D.Realizes M) :
    profileDiscrepancy M ≤ 2*(capSum D.caps+1) := by
  rw [minimum_eq D M hM]
  apply (norm_rect_le_block _).trans
  rw [← forestAdjacency_block _ _ (bipartite D)]
  exact graph_norm_uniform D hN

end
end AnisotropicBarriers.ProfileFloor

namespace AnisotropicBarriers
noncomputable section
open ProfileFloor
set_option backward.isDefEq.respectTransparency false
local instance (α : Type*) : DecidableEq α := Classical.decEq _

/-- A concrete asymmetric two-type profile gives a depth-one tree with strictly positive
discrepancy. Every signing has precisely the same norm on its original support. -/
theorem profileLower_positive_witness :
    let D := floorProfileExample (.inl ())
    letI : Fintype D.Edge := D.edgeFintype
    ∃ M : profileModel D.Edge D.dimL D.dimR exampleProfileCaps,
      D.Realizes M ∧ 0 < profileDiscrepancy M ∧
      ∀ z : rectangleChoices M.val, rectangleNorm M.val z = profileDiscrepancy M := by
  let D := floorProfileExample (.inl ())
  let : Fintype D.Edge := D.edgeFintype
  obtain ⟨M, _, _, e, _, hM, _, _⟩ := treeProfileCaps_asymmetric_example
  have e' : D.Edge := e
  have ha : (graph D).Adj (.inl (D.ends e').1) (.inr (D.ends e').2) := (graph D).mem_edgeSet.mp (label_mem D e')
  have hneq : unsignedForestRectangle (graph D) (weight D) ≠ 0 := by
    intro hh
    have he := congrArg (fun A : Matrix D.Row D.Col ℂ => A (D.ends e').1 (D.ends e').2) hh
    have hNZ : (Real.sqrt (D.N : ℝ))⁻¹ ≠ 0 := by change (Real.sqrt 2)⁻¹ ≠ 0; positivity
    exact hNZ (Complex.ofReal_injective (by simpa only [unsignedForestRectangle, forestAdjacency, Matrix.of_apply, ite_eq_left ha, weight, Matrix.zero_apply, Complex.ofReal_zero] using he))
  refine ⟨M, hM, ?_, ?_⟩
  · rw [minimum_eq D M hM]
    exact norm_pos_iff.mpr hneq
  · intro z
    exact (all_signs D M hM z).trans (minimum_eq D M hM).symm

end
end AnisotropicBarriers

open Matrix Filter
open scoped Topology ENNReal
namespace AnisotropicBarriers
noncomputable section
open ProfileFloor
set_option backward.isDefEq.respectTransparency false
variable {L R : Type} [Fintype L] [Fintype R] (s : ProfileCaps L R)

/-- Values are the attained original-support minima, over arbitrary finite index sets
and all finite-dimensional type fibres satisfying the original caps. -/
def profileFeasibleValues : Set ℝ := {t | ∃ (ι : Type) (fi : Fintype ι) (nL : L → ℕ) (nR : R → ℕ),
  letI : Fintype ι := fi
  ∃ M : profileModel ι nL nR s, profileDiscrepancy M = t}

 
def profileFairTreeValues : Set ℝ := insert (profileDiscrepancy (emptyForest s))
  {t | ∃ (r : L ⊕ R) (h N : ℕ), 0 < N ∧
    let D := datum s r h N
    letI : Fintype D.Edge := D.edgeFintype
    ∃ M : profileModel D.Edge D.dimL D.dimR s, D.Realizes M ∧ profileDiscrepancy M = t}

theorem profileFairTreeValues_subset : profileFairTreeValues s ⊆ profileFeasibleValues s := by
  rintro t (ht | ⟨r, h, N, _, M, _, ht⟩)
  · exact ⟨Empty, inferInstance, _, _, emptyForest s, ht.symm⟩
  · let D := datum s r h N
    exact ⟨D.Edge, D.edgeFintype, D.dimL, D.dimR, M, ht⟩

theorem profileFairTreeValues_near (ε : ℝ) (hε : 0 < ε) :
    ∃ t ∈ profileFairTreeValues s, profileScalars s - ε < t := by
  rcases isEmpty_or_nonempty (L ⊕ R) with hi | hn
  · have : IsEmpty (L ⊕ R) := hi
    have hzero := (profileDegenerate_model _ _ s (emptyForest s) (fun v => isEmptyElim v)).2.2.2
    refine ⟨_, Set.mem_insert _ _, ?_⟩
    rw [hzero, empty_discrepancy]
    linarith
  · have : Nonempty (L ⊕ R) := hn
    obtain ⟨r, h, hh⟩ := eventual_trees s ε hε
    obtain ⟨N, hN, M, hM, hmin, _⟩ := hh.exists
    let D := datum s r h N
    let : Fintype D.Edge := D.edgeFintype
    exact ⟨_, Or.inr ⟨r, h, N, hN, M, hM, rfl⟩, hmin⟩

private theorem lower_upperBounds {S : Set ℝ} (hS : profileFairTreeValues s ⊆ S) {b : ℝ} (hb : b ∈ upperBounds S) :
    profileScalars s ≤ b := by
  by_contra! h
  obtain ⟨v, hv, hh⟩ := profileFairTreeValues_near s _ (sub_pos.mpr h)
  have hu := hb (hS hv)
  linarith

private theorem extendedSup {S : Set ℝ} (hS : profileFairTreeValues s ⊆ S) :
    ENNReal.ofReal (profileScalars s) ≤ sSup (ENNReal.ofReal '' S) := by
  by_cases ht : sSup (ENNReal.ofReal '' S) = ⊤
  · rw [ht]
    exact le_top
  apply (ENNReal.ofReal_le_iff_le_toReal ht).mpr
  apply lower_upperBounds s hS
  intro v hv
  exact (ENNReal.ofReal_le_iff_le_toReal ht).mp (le_sSup ⟨v, hv, rfl⟩)

/-- A uniform finite bound for the actual forest norms, obtained by splitting the
adjacency into the parent-to-child transfer and its adjoint. -/
theorem profileFairTreeValues_bdd : BddAbove (profileFairTreeValues s) := by
  refine ⟨2*(capSum s+1), ?_⟩
  rintro t (ht | ⟨r, h, N, hN, M, hM, ht⟩)
  · rw [ht, empty_discrepancy]
    linarith [capSum_nonneg s]
  · rw [← ht]
    exact tree_uniform (datum s r h N) hN M hM

/-- The ordinary real supremum over the finite fair-sign tree instances bounds ρ. -/
theorem profileFairTreeValues_lower : profileScalars s ≤ sSup (profileFairTreeValues s) :=
  lower_upperBounds s (Set.Subset.rfl) (fun _ hv => le_csSup (profileFairTreeValues_bdd s) hv)

structure ProfileLowerRealization : Prop where
  fixedBall : ∀ [DecidableEq L] [DecidableEq R] (r : L ⊕ R) (h : ℕ),
    matrixLargestEigenvalue (HistoryBall.rootHermitian s r h) = (ScalarProfile.rooted s r).ballUpperEdge h
  eventual : ∀ [Nonempty (L ⊕ R)] (ε : ℝ), 0 < ε →
    ∃ (r : L ⊕ R) (h : ℕ), ∀ᶠ N : ℕ in atTop, 0 < N ∧
      let D := datum s r h N
      letI : Fintype D.Edge := D.edgeFintype
      ∃ M : profileModel D.Edge D.dimL D.dimR s, D.Realizes M ∧ profileScalars s - ε < profileDiscrepancy M ∧
        ∀ z : rectangleChoices M.val, profileScalars s - ε < rectangleNorm M.val z
  isolated : ∀ r : L ⊕ R, ∃ N : ℕ, 0 < N ∧
    let D := datum s r 0 N
    letI : Fintype D.Edge := D.edgeFintype
    ∃ M : profileModel D.Edge D.dimL D.dimR s, D.Realizes M ∧ IsEmpty D.Edge ∧ profileDiscrepancy M = 0
  emptyForest : profileDiscrepancy (ProfileFloor.emptyForest s) = 0
  treeValues : profileFairTreeValues s ⊆ profileFeasibleValues s
  approach : ∀ ε : ℝ, 0 < ε → ∃ t ∈ profileFairTreeValues s, profileScalars s - ε < t
  supremumTrees : ENNReal.ofReal (profileScalars s) ≤ sSup (ENNReal.ofReal '' profileFairTreeValues s)
  supremumFeasible : ENNReal.ofReal (profileScalars s) ≤ sSup (ENNReal.ofReal '' profileFeasibleValues s)
  realTreeSupremum : profileScalars s ≤ sSup (profileFairTreeValues s)
  realUpperBound : ∀ b ∈ upperBounds (profileFairTreeValues s), profileScalars s ≤ b
  realSupremum : ∀ S : Set ℝ, profileFairTreeValues s ⊆ S → BddAbove S → profileScalars s ≤ sSup S

/-- Finite real fair-sign trees attain the profile lower bound arbitrarily closely in the
minimum over the original product support. The construction also covers disconnected types,
single vertices and the empty forest. -/
theorem profileLower : ProfileLowerRealization s where
  fixedBall r h := root_eigenvalue s r h
  eventual ε := eventual_trees s ε
  isolated := isolated_tree s
  emptyForest := empty_discrepancy s
  treeValues := profileFairTreeValues_subset s
  approach := profileFairTreeValues_near s
  supremumTrees := extendedSup s (Set.Subset.rfl)
  supremumFeasible := extendedSup s (profileFairTreeValues_subset s)
  realTreeSupremum := profileFairTreeValues_lower s
  realUpperBound _ := lower_upperBounds s (Set.Subset.rfl)
  realSupremum _ hS hB := lower_upperBounds s hS (fun _ h => le_csSup hB h)

end
end AnisotropicBarriers
