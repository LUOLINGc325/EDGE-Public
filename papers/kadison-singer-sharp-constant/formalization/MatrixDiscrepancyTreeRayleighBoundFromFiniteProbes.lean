import MatrixDiscrepancyTypedLocallyFiniteWordTree
import MatrixDiscrepancyBoundedSelfAdjointTreeAdjacency
import MatrixDiscrepancyUpperSpectralEdgeAndFiniteBalls
import MatrixDiscrepancyASingleEdgeSPositiveMetricInequality
import MatrixDiscrepancyDependentTreeHilbertDirectSumAndFiniteSections
import Mathlib.Analysis.Matrix.Order

open Matrix
open scoped BigOperators ComplexOrder
namespace AnisotropicBarriers
noncomputable section

/-- One genuinely positive definite probe on each type's own fibre. -/
def treeTypeProbes (T : treeModel) :=
  ∀ v : T.TypeLabel, {G : matrixModel (Fin (T.dim v)) // G.val.PosDef}

/-- The prescribed type-dependent matrix G_v⁻¹ + Σ B* G_child B. -/
def treeProbeCost (T : treeModel) (G : treeTypeProbes T) (v : T.TypeLabel) :
    matrixModel (Fin (T.dim v)) :=
  ⟨(G v).val.val⁻¹ + ∑ e : T.Child v,
      (T.edge v e)ᴴ * (G (T.target v e)).val.val * T.edge v e, by
    apply Matrix.IsHermitian.add (G v).val.property.inv
    unfold Matrix.IsHermitian
    simp only [Matrix.conjTranspose_sum, Matrix.conjTranspose_mul,
      Matrix.conjTranspose_conjTranspose]
    apply Finset.sum_congr rfl
    intro e _
    rw [(G (T.target v e)).val.property.eq]
    simp [Matrix.mul_assoc]⟩

/-- Each fibre has positive dimension, hence an actual largest eigenvalue. -/
def treeProbeEigenvalue (T : treeModel) (G : treeTypeProbes T) (v : T.TypeLabel) : ℝ := by
  letI : Nonempty (Fin (T.dim v)) := ⟨⟨0,T.dim_pos v⟩⟩
  exact matrixLargestEigenvalue (treeProbeCost T G v)

/-- The maximum is taken over the actual finite nonempty type set. -/
def treeProbeMaximum (T : treeModel) (G : treeTypeProbes T) : ℝ :=
  sSup (Set.range fun v : T.TypeLabel => treeProbeEigenvalue T G v)

theorem treeProbeCost_le_maximum (T : treeModel) (G : treeTypeProbes T) (v : T.TypeLabel) :
    treeProbeEigenvalue T G v ≤ treeProbeMaximum T G := by
  apply le_csSup
  · exact (Set.finite_range _).bddAbove
  · exact ⟨v,rfl⟩

/-- The edge inequality uses the target probe, with the inverse charged once
to the child and the pulled-back term to the parent. -/
theorem treeProbe_edgeEnergy (T : treeModel) (G : treeTypeProbes T)
    (v : T.TypeLabel) (e : T.Child v) (x : Fin (T.dim v) → ℂ)
    (y : Fin (T.dim (T.target v e)) → ℂ) :
    2 * (star y ⬝ᵥ (T.edge v e *ᵥ x)).re ≤
      matrixQuadratic (G (T.target v e)).val.val⁻¹ (WithLp.toLp 2 y) +
      matrixQuadratic (G (T.target v e)).val.val (WithLp.toLp 2 (T.edge v e *ᵥ x)) :=
  edgeEnergy (G (T.target v e)).val (G (T.target v e)).property (T.edge v e) x y

end
end AnisotropicBarriers

open Matrix
open scoped BigOperators ComplexOrder MatrixOrder Matrix.Norms.L2Operator
namespace AnisotropicBarriers
noncomputable section
set_option backward.isDefEq.respectTransparency false
set_option maxHeartbeats 600000

private theorem quad_pull {ι κ : Type*} [Fintype ι] [Fintype κ]
    (P : Matrix κ κ ℂ) (B : Matrix κ ι ℂ) (x : EuclideanSpace ℂ ι) :
    matrixQuadratic (Bᴴ * P * B) x =
      matrixQuadratic P (WithLp.toLp 2 (B *ᵥ WithLp.ofLp x)) := by
  change (star _ ⬝ᵥ (Bᴴ * P * B) *ᵥ WithLp.ofLp x).re =
    (star (B *ᵥ WithLp.ofLp x) ⬝ᵥ (P *ᵥ (B *ᵥ WithLp.ofLp x))).re
  rw [Matrix.star_mulVec,← Matrix.dotProduct_mulVec,← Matrix.mulVec_mulVec,← Matrix.mulVec_mulVec]

private theorem quad_cost (T : treeModel) (G : treeTypeProbes T) (v : T.TypeLabel) (x : T.Fiber v) :
    matrixQuadratic (treeProbeCost T G v).val x = matrixQuadratic (G v).val.val⁻¹ x +
    ∑ e : T.Child v, matrixQuadratic (T.edgeProbePullback v e (G (T.target v e)).val).val x := by
  change matrixQuadratic ((G v).val.val⁻¹ + ∑ e : T.Child v, (T.edgeProbePullback v e (G (T.target v e)).val).val) x = _
  simp [matrixQuadratic, Matrix.add_mulVec, Matrix.sum_mulVec, dotProduct_add, dotProduct_sum,Complex.re_sum]

private theorem quad_nonneg {ι : Type*} [Fintype ι] {A : Matrix ι ι ℂ} (h : A.PosSemidef)
    (x : EuclideanSpace ℂ ι) : 0 ≤ matrixQuadratic A x :=
  (Complex.nonneg_iff.mp (h.dotProduct_mulVec_nonneg (WithLp.ofLp x))).1

private theorem quad_le_largest {ι : Type*} [Fintype ι] [DecidableEq ι] [Nonempty ι]
    (A : matrixModel ι) (x : EuclideanSpace ℂ ι) :
    matrixQuadratic A.val x ≤ matrixLargestEigenvalue A * ‖x‖^2 := by
  let t := matrixLargestEigenvalue A
  have hs : IsSelfAdjoint (algebraMap ℝ (Matrix ι ι ℂ) t - A.val) := by
    apply IsSelfAdjoint.sub _ A.property.isSelfAdjoint
    simp [IsSelfAdjoint,Algebra.algebraMap_eq_smul_one,star_smul]
  have hp : 0 ≤ algebraMap ℝ (Matrix ι ι ℂ) t - A.val := by
    apply (StarOrderedRing.nonneg_iff_spectrum_nonneg (R := ℝ) _ hs).2
    rw [← spectrum.singleton_sub_eq]
    rintro z ⟨a,ha,b,hb,rfl⟩
    have ha' : a=t := Set.mem_singleton_iff.mp ha
    subst a
    have h := (matrixLargestEigenvalue_isGreatest A).2 hb
    linarith
  have hnorm : star (WithLp.ofLp x) ⬝ᵥ WithLp.ofLp x = (‖x‖ ^ 2 : ℝ) := by
    calc
      _ = inner ℂ x x := by rw [EuclideanSpace.inner_eq_star_dotProduct,dotProduct_comm]
      _ = _ := by simp
  have h := quad_nonneg (Matrix.nonneg_iff_posSemidef.mp hp) x
  simpa [matrixQuadratic,Matrix.sub_mulVec,dotProduct_sub,Matrix.smul_mulVec,
    Algebra.algebraMap_eq_smul_one,hnorm,sub_nonneg,t, ← Complex.ofReal_pow] using h

private theorem ordinary_edge_bound (T : treeModel) (G : treeTypeProbes T) (v : T.TypeLabel) (e : T.Child v)
    (x : T.Fiber v) (y : T.Fiber (T.target v e)) :
    2 * (inner ℂ y (T.edgeMap v e x)).re ≤
      matrixQuadratic (G (T.target v e)).val.val⁻¹ y +
      matrixQuadratic (T.edgeProbePullback v e (G (T.target v e)).val).val x := by
  rw [EuclideanSpace.inner_eq_star_dotProduct,T.edgeMap_apply,dotProduct_comm]
  unfold treeModel.edgeProbePullback
  rw [quad_pull]
  exact treeProbe_edgeEnergy T G v e (WithLp.ofLp x) (WithLp.ofLp y)

private theorem cast_edge_bound (T : treeModel) (G : treeTypeProbes T) (v : T.TypeLabel) (e : T.Child v)
    (k : T.TypeLabel) (hk : k = T.target v e) (x : T.Fiber v) :
    ∀ y : T.Fiber k, 2 * (inner ℂ y
      ((Eq.mpr (congrArg (fun j => T.Fiber v →L[ℂ] T.Fiber j) hk) (T.edgeMap v e)) x)).re ≤
      matrixQuadratic (G k).val.val⁻¹ y +
      matrixQuadratic (T.edgeProbePullback v e (G (T.target v e)).val).val x := by
  subst k
  exact ordinary_edge_bound T G v e x

namespace treeHilbertModel
variable (H : treeHilbertModel)

private theorem fibre_edge_bound (G : treeTypeProbes H.tree) (w : H.Vertex)
    (e : H.tree.Child (H.tree.vertexType w)) (x : H.Fiber w) :
    ∀ y : H.Fiber (H.tree.child w e), 2 * (inner ℂ y (H.childEdge w e x)).re ≤
      matrixQuadratic (G (H.tree.vertexType (H.tree.child w e))).val.val⁻¹ y +
      matrixQuadratic (H.tree.edgeProbePullback (H.tree.vertexType w) e (G (H.tree.target _ e)).val).val x := by
  exact cast_edge_bound H.tree G (H.tree.vertexType w) e _ (H.tree.vertexType_child w e) x

private theorem edge_quadratic_bound (G : treeTypeProbes H.tree) (w : H.Vertex)
    (e : H.tree.Child (H.tree.vertexType w)) (x : H.Space) :
    (inner ℂ ((H.edgeTransfer w e + H.edgeTransferBack w e) x) x).re ≤
      matrixQuadratic (G (H.tree.vertexType (H.tree.child w e))).val.val⁻¹ (x (H.tree.child w e)) +
      matrixQuadratic (H.tree.edgeProbePullback (H.tree.vertexType w) e (G (H.tree.target _ e)).val).val (x w) := by
  rw [_root_.add_apply,inner_add_left,Complex.add_re,H.edgeTransfer_apply,H.edgeTransferBack_apply]
  simp only [vertexEmbedding,lp.singleContinuousLinearMap_apply,lp.inner_single_left,ContinuousLinearMap.adjoint_inner_left]
  have h := H.fibre_edge_bound G w e (x w) (x (H.tree.child w e))
  have he := inner_re_symm (𝕜 := ℂ) (H.childEdge w e (x w)) (x (H.tree.child w e))
  change (inner ℂ _ _).re = (inner ℂ _ _).re at he
  linarith

end treeHilbertModel
end
end AnisotropicBarriers

open Matrix
open scoped BigOperators ComplexOrder
namespace AnisotropicBarriers.treeHilbertModel
noncomputable section
local instance (α : Type*) : DecidableEq α := Classical.decEq _
set_option backward.isDefEq.respectTransparency false
variable (H : treeHilbertModel)

private def probeTarget : (Σ w : H.Vertex, H.tree.Child (H.tree.vertexType w)) ↪ H.Vertex where
  toFun p := H.tree.child p.1 p.2
  inj' := by
    rintro ⟨w,e⟩ ⟨z,f⟩ he
    have hp := congrArg H.tree.parent he
    change H.tree.parent (H.tree.child w e) = H.tree.parent (H.tree.child z f) at hp
    rw [H.tree.parent_child,H.tree.parent_child] at hp
    obtain rfl := Option.some.inj hp
    have hl := H.tree.child_injective w he
    change e = f at hl
    cases hl
    rfl

private theorem probe_has_parent {w : H.Vertex} (hw : w ≠ H.tree.root H.rootType) :
    ∃ (z : H.Vertex) (e : H.tree.Child (H.tree.vertexType z)), H.tree.child z e = w := by
  rcases List.eq_nil_or_concat' w.val with hn | ⟨l,⟨v,e⟩,hl⟩
  · exact (hw (Subtype.ext hn)).elim
  · obtain ⟨hvalid,hstep⟩ := (H.tree.valid_append H.rootType l [⟨v,e⟩]).mp (hl ▸ w.property)
    have hv : v = H.tree.endpoint H.rootType l := hstep.1
    subst v
    exact ⟨⟨l,hvalid⟩,e,Subtype.ext hl.symm⟩

theorem probe_sum_child_targets (N : ℕ) (q : H.Vertex → ℝ) :
    (∑ w ∈ H.ballVertices N, ∑ e : H.tree.Child (H.tree.vertexType w), q (H.tree.child w e)) =
      ∑ w ∈ (H.ballVertices (N+1)).erase (H.tree.root H.rootType), q w := by
  let E := (H.ballVertices N).sigma (fun w => (Finset.univ : Finset (H.tree.Child (H.tree.vertexType w))))
  have hs : E.map H.probeTarget = (H.ballVertices (N+1)).erase (H.tree.root H.rootType) := by
    ext z
    constructor
    · intro hz
      obtain ⟨⟨w,e⟩,he,rfl⟩ := Finset.mem_map.mp hz
      have hw : H.tree.level w ≤ N := (H.mem_ballVertices _ _).mp (Finset.mem_sigma.mp he).1
      change H.tree.child w e ∈ _
      apply Finset.mem_erase.mpr
      exact ⟨fun h => by have he := congrArg H.tree.level h; simp at he,
        (H.mem_ballVertices _ _).mpr (by rw [H.tree.level_child]; omega)⟩
    · intro hz
      obtain ⟨hr,hv⟩ := Finset.mem_erase.mp hz
      obtain ⟨w,e,rfl⟩ := H.probe_has_parent hr
      apply Finset.mem_map.mpr
      refine ⟨⟨w,e⟩,Finset.mem_sigma.mpr ⟨?_,Finset.mem_univ _⟩,rfl⟩
      apply (H.mem_ballVertices _ _).mpr
      have hh := (H.mem_ballVertices _ _).mp hv
      rw [H.tree.level_child] at hh
      change H.tree.level w ≤ N
      omega
  rw [← hs,Finset.sum_map]
  change _ = ∑ a ∈ (H.ballVertices N).sigma (fun w => (Finset.univ : Finset (H.tree.Child (H.tree.vertexType w)))), q (H.tree.child a.1 a.2)
  rw [Finset.sum_sigma]

end
end AnisotropicBarriers.treeHilbertModel


namespace AnisotropicBarriers.treeHilbertModel
noncomputable section
local instance (α : Type*) : DecidableEq α := Classical.decEq _
set_option backward.isDefEq.respectTransparency false
variable (H : treeHilbertModel)

/-- Every outgoing label contributes at its own parent. The inverse charge
ranges exactly over the nonroot vertices of the enlarged ball. -/
theorem finiteProbeRootAccounting (G : treeTypeProbes H.tree) (N : ℕ) (x : H.Space) :
    (inner ℂ (H.finiteAdjacency N x) x).re ≤
      (∑ w ∈ (H.ballVertices (N+1)).erase (H.tree.root H.rootType),
        matrixQuadratic (G (H.tree.vertexType w)).val.val⁻¹ (x w)) +
      ∑ w ∈ H.ballVertices N, ∑ e : H.tree.Child (H.tree.vertexType w),
        matrixQuadratic (H.tree.edgeProbePullback _ e (G (H.tree.target _ e)).val).val (x w) := by
  let I : H.Vertex → ℝ := fun w => matrixQuadratic (G (H.tree.vertexType w)).val.val⁻¹ (x w)
  let P (w : H.Vertex) (e : H.tree.Child (H.tree.vertexType w)) : ℝ :=
    matrixQuadratic (H.tree.edgeProbePullback _ e (G (H.tree.target _ e)).val).val (x w)
  change _ ≤ (∑ w ∈ (H.ballVertices (N+1)).erase _, I w) + ∑ w ∈ H.ballVertices N, ∑ e, P w e
  simp only [finiteAdjacency,_root_.sum_apply,sum_inner,Complex.re_sum]
  calc
    _ ≤ ∑ w ∈ H.ballVertices N, ∑ e, (I (H.tree.child w e) + P w e) :=
      Finset.sum_le_sum fun w _ => Finset.sum_le_sum fun e _ => H.edge_quadratic_bound G w e x
    _ = _ := by simp only [Finset.sum_add_distrib,H.probe_sum_child_targets]

theorem finiteProbeBound (G : treeTypeProbes H.tree) (N : ℕ) (x : H.Space) :
    (inner ℂ (H.finiteAdjacency N x) x).re ≤
      ∑ w ∈ H.ballVertices (N+1), matrixQuadratic (treeProbeCost H.tree G (H.tree.vertexType w)).val (x w) := by
  refine (H.finiteProbeRootAccounting G N x).trans ?_
  simp only [quad_cost,Finset.sum_add_distrib]
  apply add_le_add
  · apply Finset.sum_le_sum_of_subset_of_nonneg (Finset.erase_subset _ _)
    intro w _ _
    exact quad_nonneg (G (H.tree.vertexType w)).property.inv.posSemidef _
  · apply Finset.sum_le_sum_of_subset_of_nonneg
    · intro w hw
      exact (H.mem_ballVertices _ _).mpr (Nat.le_succ_of_le ((H.mem_ballVertices _ _).mp hw))
    · intro w _ _
      apply Finset.sum_nonneg
      intro e _
      change 0 ≤ matrixQuadratic ((H.tree.edge _ e)ᴴ * (G (H.tree.target _ e)).val.val * H.tree.edge _ e) (x w)
      rw [quad_pull]
      exact quad_nonneg (G (H.tree.target _ e)).property.posSemidef _

private theorem probe_finite_norm (N : ℕ) (x : H.Space) (hx : x ∈ H.ballSection N) :
    ∑ w ∈ H.ballVertices (N+1), ‖x w‖ ^ 2 = ‖x‖ ^ 2 := by
  have hs : HasSum (fun w => ‖x w‖ ^ 2) (‖x‖ ^ 2) := by simpa using (lp.hasSum_norm (p:=2) (by norm_num) x)
  refine HasSum.unique (hasSum_sum_of_ne_finset_zero (fun w hw => ?_)) hs
  have hh : ¬ H.tree.level w ≤ N+1 := fun h => hw ((H.mem_ballVertices _ _).mpr h)
  simp [hx w (by omega)]

theorem treeProbeQuadratic (G : treeTypeProbes H.tree) (x : H.Space) :
    (inner ℂ (H.treeAdjacency x) x).re ≤ treeProbeMaximum H.tree G * ‖x‖ ^ 2 := by
  let b := treeProbeMaximum H.tree G
  let S := {z : H.Space | (inner ℂ (H.treeAdjacency z) z).re ≤ b * ‖z‖^2}
  have hclosed : IsClosed S := isClosed_le (by fun_prop) (by fun_prop)
  apply (closure_minimal (s := (H.finiteSections : Set H.Space)) (t := S) ?_ hclosed) (H.finiteSections_dense x)
  intro z hz
  obtain ⟨N,hN⟩ := H.finiteSections_bounded z hz
  change (inner ℂ (H.treeAdjacency z) z).re ≤ b * ‖z‖^2
  rw [(treeBounded H).1 N z hN]
  refine (H.finiteProbeBound G N z).trans ?_
  calc
    _ ≤ ∑ w ∈ H.ballVertices (N+1), b * ‖z w‖^2 := by
      apply Finset.sum_le_sum
      intro w _
      let : Nonempty (Fin (H.tree.dim (H.tree.vertexType w))) := ⟨⟨0,H.tree.dim_pos _⟩⟩
      exact (quad_le_largest _ _).trans (mul_le_mul_of_nonneg_right (treeProbeCost_le_maximum H.tree G _) (sq_nonneg _))
    _ = _ := by rw [← Finset.mul_sum,H.probe_finite_norm N z hN]

theorem treeProbeRootUpper (G : treeTypeProbes H.tree) :
    sSup (spectrum ℝ H.treeAdjacency) ≤ treeProbeMaximum H.tree G := by
  rw [(AnisotropicBarriers.treeRayleigh H).2.1]
  apply csSup_le (Set.range_nonempty _)
  rintro _ ⟨n,rfl⟩
  exact H.ballUpperEdge_le_of_quadratic _ _ (H.treeProbeQuadratic G)

end
end AnisotropicBarriers.treeHilbertModel

namespace AnisotropicBarriers
noncomputable section
/-- The maximum over all roots of their genuine upper spectral edges is bounded
by the maximum eigenvalue of the prescribed per-type probe costs. -/
theorem treeUpper (T : treeModel) (G : treeTypeProbes T) :
    sSup (Set.range fun v : T.TypeLabel =>
      sSup (spectrum ℝ (treeHilbertModel.mk T v).treeAdjacency)) ≤ treeProbeMaximum T G := by
  apply csSup_le (Set.range_nonempty _)
  rintro _ ⟨v,rfl⟩
  exact (treeHilbertModel.mk T v).treeProbeRootUpper G

theorem treeProbeMaximum_attained (T : treeModel) (G : treeTypeProbes T) :
    ∃ v, treeProbeEigenvalue T G v = treeProbeMaximum T G :=
  Set.Nonempty.csSup_mem (Set.range_nonempty _) (Set.finite_range _)

theorem treeUpper_isolated (T : treeModel) (G : treeTypeProbes T) (v : T.TypeLabel)
    [IsEmpty (T.Child v)] :
    sSup (spectrum ℝ (treeHilbertModel.mk T v).treeAdjacency) = 0 ∧
    (treeProbeCost T G v).val = (G v).val.val⁻¹ :=
  ⟨(treeHilbertModel.mk T v).treeUpperEdge_isolated_root inferInstance,by simp [treeProbeCost]⟩
end
end AnisotropicBarriers


namespace AnisotropicBarriers
noncomputable section
private abbrev isolatedProbeTree : treeModel where
  TypeLabel := Unit
  Child := fun _ => Empty
  target := fun _ e => nomatch e
  dim := fun _ => 1
  dim_pos := fun _ => by decide
  edge := fun _ e => nomatch e

private def isolatedProbes : treeTypeProbes isolatedProbeTree :=
  fun _ => ⟨⟨1,Matrix.isHermitian_one⟩,Matrix.PosDef.one⟩

example : sSup (spectrum ℝ (treeHilbertModel.mk isolatedProbeTree ()).treeAdjacency) = 0 ∧
    (treeProbeCost isolatedProbeTree isolatedProbes ()).val = 1 := by
  have h := treeUpper_isolated isolatedProbeTree isolatedProbes ()
  exact ⟨h.1,by simpa [isolatedProbes] using h.2⟩

private abbrev twoProbeTree : treeModel where
  TypeLabel := Bool
  Child := fun _ => Fin 2
  target := fun _ _ => true
  dim := fun _ => 2
  dim_pos := fun _ => by decide
  edge := fun _ e => if e = 0 then 1 else !![0, 1+Complex.I; 1, 0]

private def diagonalProbe : Matrix (Fin 2) (Fin 2) ℂ := Matrix.diagonal ![1,2]
private def complexProbeVector : Fin 2 → ℂ := ![1,Complex.I]
private def complexProbe : Matrix (Fin 2) (Fin 2) ℂ :=
  1 + Matrix.vecMulVec complexProbeVector (star complexProbeVector)

private theorem diagonalProbe_pd : diagonalProbe.PosDef :=
  Matrix.PosDef.diagonal (by intro i; fin_cases i <;> norm_num)
private theorem complexProbe_pd : complexProbe.PosDef :=
  Matrix.PosDef.one.add_posSemidef (Matrix.posSemidef_vecMulVec_self_star _)

private def twoProbes : treeTypeProbes twoProbeTree
  | false => ⟨⟨diagonalProbe,diagonalProbe_pd.isHermitian⟩,diagonalProbe_pd⟩
  | true => ⟨⟨complexProbe,complexProbe_pd.isHermitian⟩,complexProbe_pd⟩

/-- Two distinct labels form loops at the same target, one edge has a nonreal
entry, and the two positive probes fail to commute. -/
example :
    (twoProbes false).val.val * (twoProbes true).val.val ≠
      (twoProbes true).val.val * (twoProbes false).val.val ∧
    (0 : Fin 2) ≠ 1 ∧ twoProbeTree.target true (0:Fin 2) = true ∧
    twoProbeTree.target true (1:Fin 2) = true ∧
    twoProbeTree.edge true (1:Fin 2) 0 1 = 1+Complex.I ∧
    sSup (Set.range fun v : twoProbeTree.TypeLabel =>
      sSup (spectrum ℝ (treeHilbertModel.mk twoProbeTree v).treeAdjacency)) ≤
        treeProbeMaximum twoProbeTree twoProbes := by
  refine ⟨?_,by decide,rfl,rfl,by norm_num [twoProbeTree],treeUpper _ _⟩
  intro he
  have h := congrArg (fun A : Matrix (Fin 2) (Fin 2) ℂ => (A 0 1).im) he
  have hv : complexProbe 0 1 = -Complex.I := by
    change (1 : Matrix (Fin 2) (Fin 2) ℂ) 0 1 + complexProbeVector 0 * star (complexProbeVector 1) = _
    norm_num [Matrix.one_apply,complexProbeVector,Complex.star_def]
  change ((diagonalProbe * complexProbe) 0 1).im = ((complexProbe * diagonalProbe) 0 1).im at h
  norm_num [diagonalProbe,Matrix.mul_apply,Fin.sum_univ_two,Matrix.diagonal_apply,hv] at h

end
end AnisotropicBarriers
