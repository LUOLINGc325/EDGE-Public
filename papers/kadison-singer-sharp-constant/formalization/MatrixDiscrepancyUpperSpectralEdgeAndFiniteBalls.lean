import MatrixDiscrepancyBoundedSelfAdjointTreeAdjacency
import MatrixDiscrepancyRayleighCharacterizationOfTheUpperSpectralEdge
import MatrixDiscrepancyDependentTreeHilbertDirectSumAndFiniteSections

open scoped InnerProductSpace Topology
open Filter Matrix

namespace AnisotropicBarriers
set_option maxHeartbeats 800000

noncomputable section

private theorem selfAdjoint_realSpectrum_nonempty {K : Type*} [NormedAddCommGroup K]
    [InnerProductSpace ℂ K] [CompleteSpace K] [Nontrivial K]
    (T : K →L[ℂ] K) (hT : IsSelfAdjoint T) : (spectrum ℝ T).Nonempty :=
  ContinuousFunctionalCalculus.spectrum_nonempty T hT

namespace treeHilbertModel
variable (H : treeHilbertModel)

/-- The root fibre embeds isometrically, so the full tree Hilbert space is nonzero. -/
theorem space_nontrivial : Nontrivial H.Space :=
  H.rootEmbedding_isometry.injective.nontrivial

local instance ballFiniteDimensional (n : ℕ) : FiniteDimensional ℂ (H.ballSection n) :=
  H.ballSection_finiteDimensional n

/-- The exact compression of the infinite adjacency to the actual finite ball. -/
def ballCompression (n : ℕ) : H.ballSection n →L[ℂ] H.ballSection n :=
  (H.ballSection n).subtypeL.adjoint ∘L H.treeAdjacency ∘L (H.ballSection n).subtypeL

theorem ballCompression_selfAdjoint (n : ℕ) : (H.ballCompression n).adjoint = H.ballCompression n := by
  simp [ballCompression, ContinuousLinearMap.adjoint_comp, (treeBounded H).2.1,
    ContinuousLinearMap.comp_assoc]

/-- The spectral edge of the actual bounded tree adjacency equals the unit
Rayleigh supremum, with no maximizer or compactness assumption. -/
theorem tree_spectrum_eq_rayleigh :
    sSup (spectrum ℝ H.treeAdjacency) =
      sSup ((fun x : H.Space => (inner ℂ (H.treeAdjacency x) x).re) ''
        {x : H.Space | ‖x‖ = 1}) := by
  letI : Nontrivial H.Space := H.space_nontrivial
  apply upperEdgeRayleigh
  change H.treeAdjacency.adjoint = H.treeAdjacency
  exact (treeBounded H).2.1

/-- Every root fibre is nonzero and lies in every finite root ball. -/
theorem rootEmbedding_mem_ball (n : ℕ) (x : H.tree.Fiber H.rootType) :
    H.rootEmbedding x ∈ H.ballSection n := by
  classical
  intro w hw
  have hn : w ≠ H.tree.root H.rootType := by
    intro he
    subst w
    simp at hw
  change (lp.single (E := H.Fiber) 2 (H.tree.root H.rootType) x) w = 0
  exact lp.single_apply_ne 2 _ _ hn

/-- Every finite ball is a genuine nonzero finite-dimensional Hilbert space. -/
theorem ballSection_nontrivial (n : ℕ) : Nontrivial (H.ballSection n) := by
  let f : H.tree.Fiber H.rootType → H.ballSection n :=
    fun x => ⟨H.rootEmbedding x, H.rootEmbedding_mem_ball n x⟩
  apply Function.Injective.nontrivial (f := f)
  intro x y he
  exact H.rootEmbedding_isometry.injective (congrArg Subtype.val he)

/-- The compressed operator has the same quadratic form as the infinite
adjacency on every vector supported in the ball. -/
theorem ballCompression_quadratic (n : ℕ) (x : H.ballSection n) :
    inner ℂ (H.ballCompression n x) x = inner ℂ (H.treeAdjacency x.val) x.val := by
  change inner ℂ ((H.ballSection n).subtypeL.adjoint (H.treeAdjacency x.val)) x = _
  exact ContinuousLinearMap.adjoint_inner_left (H.ballSection n).subtypeL x (H.treeAdjacency x.val)

/-- The largest finite-ball Rayleigh value, defined using nonzero section vectors. -/
def ballUpperEdge (n : ℕ) : ℝ :=
  ⨆ x : {x : H.ballSection n // x ≠ 0}, (H.ballCompression n).rayleighQuotient x.val

/-- Finite-dimensional self-adjointness realizes each finite-ball edge as an eigenvalue. -/
theorem ballUpperEdge_eigenvalue (n : ℕ) :
    Module.End.HasEigenvalue (H.ballCompression n).toLinearMap (H.ballUpperEdge n : ℂ) := by
  letI : Nontrivial (H.ballSection n) := H.ballSection_nontrivial n
  have hs : IsSelfAdjoint (H.ballCompression n) := by
    change (H.ballCompression n).adjoint = H.ballCompression n
    exact H.ballCompression_selfAdjoint n
  exact hs.isSymmetric.hasEigenvalue_iSup_of_finiteDimensional

theorem ballUpperEdge_le_of_quadratic (n : ℕ) (b : ℝ)
    (hb : ∀ x : H.Space, (inner ℂ (H.treeAdjacency x) x).re ≤ b * ‖x‖ ^ 2) :
    H.ballUpperEdge n ≤ b := by
  letI : Nontrivial (H.ballSection n) := H.ballSection_nontrivial n
  letI : Nonempty {x : H.ballSection n // x ≠ 0} := by
    obtain ⟨x, hx⟩ := exists_ne (0 : H.ballSection n)
    exact ⟨⟨x, hx⟩⟩
  apply ciSup_le
  intro x
  have hp : 0 < ‖x.val‖ ^ 2 := sq_pos_of_pos (norm_pos_iff.mpr x.property)
  have hh := hb x.val.val
  rw [← H.ballCompression_quadratic n x.val] at hh
  change (inner ℂ (H.ballCompression n x.val) x.val).re ≤ b * ‖x.val‖ ^ 2 at hh
  change (inner ℂ (H.ballCompression n x.val) x.val).re / ‖x.val‖ ^ 2 ≤ b
  exact (div_le_iff₀ hp).mpr hh

theorem ballUpperEdge_bound (n : ℕ) : H.ballUpperEdge n ≤ ‖H.treeAdjacency‖ := by
  letI : Nontrivial (H.ballSection n) := H.ballSection_nontrivial n
  letI : Nonempty {x : H.ballSection n // x ≠ 0} := by
    obtain ⟨x, hx⟩ := exists_ne (0 : H.ballSection n)
    exact ⟨⟨x, hx⟩⟩
  apply ciSup_le
  intro x
  have hh := H.treeAdjacency.rayleighQuotient_le_norm x.val.val
  have heq : (H.ballCompression n).rayleighQuotient x.val =
      H.treeAdjacency.rayleighQuotient x.val.val := by
    simp only [ContinuousLinearMap.rayleighQuotient, ContinuousLinearMap.reApplyInnerSelf_apply,
      H.ballCompression_quadratic]
    rfl
  rw [heq]
  exact (le_abs_self _).trans hh

/-- Every nonzero finite-ball vector has Rayleigh quotient at most the
attained finite-ball edge. -/
theorem ballUpperEdge_bounds_rayleigh (n : ℕ) (x : H.ballSection n) (hx : x ≠ 0) :
    (H.ballCompression n).rayleighQuotient x ≤ H.ballUpperEdge n := by
  have hb : BddAbove (Set.range fun z : {y : H.ballSection n // y ≠ 0} =>
      (H.ballCompression n).rayleighQuotient z.val) := by
    refine ⟨‖H.ballCompression n‖, ?_⟩
    rintro r ⟨z,rfl⟩
    exact (le_abs_self _).trans ((H.ballCompression n).rayleighQuotient_le_norm z.val)
  exact le_ciSup hb ⟨x,hx⟩

/-- Uniform upper bounds on all finite-ball edges control every finite section. -/
theorem finiteSections_quadratic_bound (b : ℝ)
    (hb : ∀ n, H.ballUpperEdge n ≤ b) (x : H.Space) (hx : x ∈ H.finiteSections) :
    (inner ℂ (H.treeAdjacency x) x).re ≤ b * ‖x‖ ^ 2 := by
  by_cases hx0 : x = 0
  · simp [hx0]
  obtain ⟨n, hn⟩ := (H.finiteSections_iff_ball x).mp hx
  let y : H.ballSection n := ⟨x, hn⟩
  have hyn : y ≠ 0 := by
    intro hy
    apply hx0
    exact congrArg Subtype.val hy
  let ys : {y : H.ballSection n // y ≠ 0} := ⟨y, hyn⟩
  have hbd : BddAbove (Set.range fun z : {y : H.ballSection n // y ≠ 0} =>
      (H.ballCompression n).rayleighQuotient z.val) := by
    refine ⟨‖H.ballCompression n‖, ?_⟩
    rintro r ⟨z,rfl⟩
    exact (le_abs_self _).trans ((H.ballCompression n).rayleighQuotient_le_norm z.val)
  have hq : (H.ballCompression n).rayleighQuotient y ≤ b :=
    (le_ciSup hbd ys).trans (hb n)
  have hp : 0 < ‖y‖ ^ 2 := sq_pos_of_pos (norm_pos_iff.mpr hyn)
  change (inner ℂ (H.ballCompression n y) y).re / ‖y‖ ^ 2 ≤ b at hq
  have hq' := (div_le_iff₀ hp).mp hq
  rw [H.ballCompression_quadratic] at hq'
  exact hq'

/-- The quadratic upper bound extends from finite sections by Hilbert-space density. -/
theorem all_quadratic_bound_of_ballUpperEdges (b : ℝ)
    (hb : ∀ n, H.ballUpperEdge n ≤ b) (x : H.Space) :
    (inner ℂ (H.treeAdjacency x) x).re ≤ b * ‖x‖ ^ 2 := by
  have hcont : Continuous (fun y : H.Space => (inner ℂ (H.treeAdjacency y) y).re) := by fun_prop
  have hclosed : IsClosed {y : H.Space | (inner ℂ (H.treeAdjacency y) y).re ≤ b * ‖y‖ ^ 2} := by
    apply isClosed_le hcont
    fun_prop
  have hsubset : (H.finiteSections : Set H.Space) ⊆
      {y : H.Space | (inner ℂ (H.treeAdjacency y) y).re ≤ b * ‖y‖ ^ 2} := by
    intro y hy
    exact H.finiteSections_quadratic_bound b hb y hy
  exact (closure_minimal hsubset hclosed) (H.finiteSections_dense x)

/-- The upper spectral edge equals the supremum of the largest finite-ball
eigenvalues, for every root type. -/
theorem treeRayleigh :
    sSup (spectrum ℝ H.treeAdjacency) =
      sSup ((fun x : H.Space => (inner ℂ (H.treeAdjacency x) x).re) '' {x : H.Space | ‖x‖ = 1}) ∧
    sSup (spectrum ℝ H.treeAdjacency) = sSup (Set.range H.ballUpperEdge) ∧
    ∀ n, Module.End.HasEigenvalue (H.ballCompression n).toLinearMap (H.ballUpperEdge n : ℂ) := by
  refine ⟨H.tree_spectrum_eq_rayleigh, ?_, H.ballUpperEdge_eigenvalue⟩
  letI : Nontrivial H.Space := H.space_nontrivial
  have hs : IsSelfAdjoint H.treeAdjacency := by
    change H.treeAdjacency.adjoint = H.treeAdjacency
    exact (treeBounded H).2.1
  have hspec : (spectrum ℝ H.treeAdjacency).Nonempty :=
    selfAdjoint_realSpectrum_nonempty H.treeAdjacency hs
  have hbSpec : BddAbove (spectrum ℝ H.treeAdjacency) := (spectrum.isCompact H.treeAdjacency).bddAbove
  have hbBall : BddAbove (Set.range H.ballUpperEdge) := by
    refine ⟨‖H.treeAdjacency‖, ?_⟩
    rintro r ⟨n,rfl⟩
    exact H.ballUpperEdge_bound n
  apply le_antisymm
  · apply csSup_le hspec
    have hb : ∀ n, H.ballUpperEdge n ≤ sSup (Set.range H.ballUpperEdge) :=
      fun n => le_csSup hbBall ⟨n,rfl⟩
    have hquad := H.all_quadratic_bound_of_ballUpperEdges _ hb
    exact (spectrum_upper_bound H.treeAdjacency hs _).mpr
      ((quadratic_upper_bound H.treeAdjacency hs _).mpr hquad)
  · apply csSup_le (Set.range_nonempty _)
    rintro r ⟨n,rfl⟩
    apply H.ballUpperEdge_le_of_quadratic n _
    apply (quadratic_upper_bound H.treeAdjacency hs _).mp
    apply (spectrum_upper_bound H.treeAdjacency hs _).mp
    intro x hx
    exact le_csSup hbSpec hx

/-- With no edges, every actual finite-ball compression and its upper edge vanish. -/
theorem ballUpperEdge_no_edges (h : ∀ w : H.Vertex,
    IsEmpty (H.tree.Child (H.tree.vertexType w))) (n : ℕ) : H.ballUpperEdge n = 0 := by
  letI : Nontrivial (H.ballSection n) := H.ballSection_nontrivial n
  letI : Nonempty {x : H.ballSection n // x ≠ 0} := by
    obtain ⟨x,hx⟩ := exists_ne (0 : H.ballSection n)
    exact ⟨⟨x,hx⟩⟩
  simp [ballUpperEdge, ballCompression, H.treeAdjacency_no_edges h]

/-- The isolated tree has upper spectral edge zero. -/
theorem treeUpperEdge_no_edges (h : ∀ w : H.Vertex,
    IsEmpty (H.tree.Child (H.tree.vertexType w))) : sSup (spectrum ℝ H.treeAdjacency) = 0 := by
  rw [H.treeRayleigh.2.1]
  have hf : H.ballUpperEdge = fun _ => 0 := funext (H.ballUpperEdge_no_edges h)
  rw [hf]
  simp

/-- If the root type is isolated, no other typed word is reachable and its
upper spectral edge is zero even when unrelated types have children. -/
theorem treeUpperEdge_isolated_root (h : IsEmpty (H.tree.Child H.rootType)) :
    sSup (spectrum ℝ H.treeAdjacency) = 0 := by
  letI := h
  have hroot (w : H.Vertex) : w = H.tree.root H.rootType := by
    apply Subtype.ext
    cases hw : w.val with
    | nil => rfl
    | cons e es =>
      have hv := w.property
      rw [hw] at hv
      rcases e with ⟨v,e⟩
      change v = H.rootType ∧ _ at hv
      rcases hv with ⟨rfl, _⟩
      exact isEmptyElim e
  apply H.treeUpperEdge_no_edges
  intro w
  rw [hroot w]
  exact h

/-- A vector supported at the root has no root component after adjacency. -/
theorem treeAdjacency_root_zero (x : H.Space) (hx : x ∈ H.ballSection 0) :
    H.treeAdjacency x (H.tree.root H.rootType) = 0 := by
  classical
  rw [H.treeAdjacency_coordinate_section 0 x hx, H.ballVertices_zero]
  simp only [Finset.sum_singleton]
  apply Finset.sum_eq_zero
  intro e he
  have hc : H.tree.child (H.tree.root H.rootType) e ≠ H.tree.root H.rootType := by
    intro hh
    have hv := congrArg H.tree.level hh
    simp [H.tree.level_child, H.tree.level_root] at hv
  have hxchild : x (H.tree.child (H.tree.root H.rootType) e) = 0 :=
    hx _ (by simp [H.tree.level_child, H.tree.level_root])
  simp only [hxchild, map_zero, lp.coeFn_zero, Pi.zero_apply, add_zero]
  change (lp.single (E := H.Fiber) 2 (H.tree.child (H.tree.root H.rootType) e)
    (H.childEdge (H.tree.root H.rootType) e (x (H.tree.root H.rootType))))
      (H.tree.root H.rootType) = 0
  exact lp.single_apply_ne 2 _ _ hc.symm

/-- A vector supported in the zero ball is exactly the embedded root fibre. -/
theorem ballZero_eq_rootEmbedding (x : H.ballSection 0) :
    H.rootEmbedding (x.val (H.tree.root H.rootType)) = x.val := by
  classical
  apply lp.ext
  funext w
  by_cases hw : w = H.tree.root H.rootType
  · subst w
    change (lp.single (E := H.Fiber) 2 _ _) _ = _
    exact lp.single_apply_self 2 _ _
  · have hl : 0 < H.tree.level w := by
      by_contra hn
      have hm : w ∈ H.ballVertices 0 := (H.mem_ballVertices 0 w).mpr (by omega)
      rw [H.ballVertices_zero] at hm
      exact hw (Finset.mem_singleton.mp hm)
    have hz := x.property w hl
    change (lp.single (E := H.Fiber) 2 _ _) w = _
    rw [lp.single_apply_ne 2 _ _ hw, hz]

/-- The degree-zero ball has zero adjacency and hence upper edge zero. -/
theorem ballUpperEdge_zero : H.ballUpperEdge 0 = 0 := by
  classical
  letI : Nontrivial (H.ballSection 0) := H.ballSection_nontrivial 0
  letI : Nonempty {x : H.ballSection 0 // x ≠ 0} := by
    obtain ⟨x,hx⟩ := exists_ne (0 : H.ballSection 0)
    exact ⟨⟨x,hx⟩⟩
  have hquad (x : H.ballSection 0) : inner ℂ (H.ballCompression 0 x) x = 0 := by
    rw [H.ballCompression_quadratic]
    let v := x.val (H.tree.root H.rootType)
    calc
      _ = inner ℂ (H.treeAdjacency (H.rootEmbedding v)) (H.rootEmbedding v) := by
        rw [H.ballZero_eq_rootEmbedding x]
      _ = inner ℂ (H.treeAdjacency (H.rootEmbedding v) (H.tree.root H.rootType)) v := by
        change inner ℂ (H.treeAdjacency (H.rootEmbedding v))
          (lp.single (E := H.Fiber) 2 (H.tree.root H.rootType) v) = _
        exact lp.inner_single_right _ _ _
      _ = 0 := by rw [H.treeAdjacency_root_zero _ (H.rootEmbedding_mem_ball 0 v)]; simp
  simp only [ballUpperEdge, ContinuousLinearMap.rayleighQuotient,
    ContinuousLinearMap.reApplyInnerSelf_apply, hquad, map_zero, zero_div, ciSup_const]

/-- Explicit nonzero, one-type, one-child weighted tree. -/
private def treeEdgeWitnessModel : treeModel where
  TypeLabel := Unit
  Child := fun _ => Fin 1
  target := fun _ _ => ()
  dim := fun _ => 1
  dim_pos := fun _ => by decide
  edge := fun _ _ => 1

/-- The theorem is nonvacuous for a genuine nonzero edge, while the
radius-zero ball still has edge zero. -/
theorem treeRayleigh_nonzero_witness :
    ∃ K : treeHilbertModel, K.treeAdjacency ≠ 0 ∧ K.ballUpperEdge 0 = 0 ∧
      sSup (spectrum ℝ K.treeAdjacency) = sSup (Set.range K.ballUpperEdge) := by
  let K : treeHilbertModel := ⟨treeEdgeWitnessModel, ()⟩
  have hne : K.treeAdjacency ≠ 0 := by
    let r := treeEdgeWitnessModel.root ()
    let v : EuclideanSpace ℂ (Fin 1) := WithLp.toLp 2 (fun _ => (1 : ℂ))
    let e : Fin 1 := 0
    have hv : K.childEdge r e v ≠ 0 := by
      intro hh
      change treeEdgeWitnessModel.edgeMap () e v = 0 at hh
      have hv := treeEdgeWitnessModel.edgeMap_apply () e v
      rw [hh] at hv
      change (0 : Fin 1 → ℂ) = (1 : Matrix (Fin 1) (Fin 1) ℂ) *ᵥ (fun _ => 1) at hv
      have ht := congrFun hv (0 : Fin 1)
      norm_num [treeEdgeWitnessModel, Matrix.mulVec, dotProduct, Matrix.one_apply, Fin.sum_univ_one, v] at ht
    intro hh
    have hg := K.treeAdjacency_root_child r rfl e v
    rw [hh] at hg
    simp only [ContinuousLinearMap.zero_apply, lp.coeFn_zero, Pi.zero_apply] at hg
    exact hv hg.symm
  exact ⟨K, hne, K.ballUpperEdge_zero, K.treeRayleigh.2.1⟩

end treeHilbertModel

/-- The full upper edge, unit Rayleigh supremum, and finite-ball eigenvalue
supremum agree for any rooted typed tree. -/
theorem treeRayleigh (H : treeHilbertModel) :
    sSup (spectrum ℝ H.treeAdjacency) =
      sSup ((fun x : H.Space => (inner ℂ (H.treeAdjacency x) x).re) '' {x : H.Space | ‖x‖ = 1}) ∧
    sSup (spectrum ℝ H.treeAdjacency) = sSup (Set.range H.ballUpperEdge) ∧
    ∀ n, Module.End.HasEigenvalue (H.ballCompression n).toLinearMap (H.ballUpperEdge n : ℂ) :=
  H.treeRayleigh

end
end AnisotropicBarriers
