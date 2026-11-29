import MatrixDiscrepancyTypedLocallyFiniteWordTree
import MatrixDiscrepancyHermitianSpacesAndLoewnerOrder
import Mathlib.Analysis.InnerProductSpace.l2Space
import Mathlib.Order.Filter.AtTopBot.Finset

open scoped BigOperators Topology
open Filter
namespace AnisotropicBarriers
noncomputable section
set_option maxHeartbeats 800000

/-- A chosen rooted typed tree and its unaltered vertex fibres. -/
structure treeHilbertModel where
  tree : treeModel
  rootType : tree.TypeLabel

namespace treeHilbertModel
variable (H : treeHilbertModel)

abbrev Vertex := H.tree.Word H.rootType
local instance vertexDecidableEq : DecidableEq H.Vertex := Classical.decEq _

abbrev Fiber (w : H.Vertex) := H.tree.Fiber (H.tree.vertexType w)
/-- Genuine dependent square-summable Hilbert direct sum. -/
abbrev Space := lp H.Fiber 2

/-- Injection of a vertex fibre into its own direct summand. -/
def vertexEmbedding (w : H.Vertex) : H.Fiber w →L[ℂ] H.Space :=
  lp.singleContinuousLinearMap ℂ H.Fiber 2 w

theorem vertexEmbedding_isometry (w : H.Vertex) : Isometry (H.vertexEmbedding w) :=
  lp.isometry_single w

/-- A Hermitian fibre probe reads the same quadratic form after embedding. -/
theorem vertexEmbedding_quadratic (w : H.Vertex)
    (G : matrixModel (Fin (H.tree.dim (H.tree.vertexType w)))) (v : H.Fiber w) :
    matrixQuadratic G.val (H.vertexEmbedding w v w) = matrixQuadratic G.val v := by
  simp [vertexEmbedding, lp.single_apply_self]

def rootEmbedding : H.tree.Fiber H.rootType →L[ℂ] H.Space :=
  H.vertexEmbedding (H.tree.root H.rootType)

theorem rootEmbedding_isometry : Isometry H.rootEmbedding :=
  H.vertexEmbedding_isometry _

/-- Each finite ball uses the actual typed words of bounded length. -/
def ballVertices (n : ℕ) : Finset H.Vertex := by
  classical
  letI : Fintype (H.tree.Ball H.rootType n) := Fintype.ofFinite _
  exact (Finset.univ : Finset (H.tree.Ball H.rootType n)).image (fun w => w.val)

@[simp] theorem mem_ballVertices (n : ℕ) (w : H.Vertex) :
    w ∈ H.ballVertices n ↔ H.tree.level w ≤ n := by
  classical
  simp only [ballVertices, Finset.mem_image, Finset.mem_univ, true_and]
  constructor
  · rintro ⟨z, rfl⟩; exact z.property
  · intro h; exact ⟨⟨w,h⟩, rfl⟩

/-- Finite-radius section space embedded in the full Hilbert space. -/
def ballSection (n : ℕ) : Submodule ℂ H.Space where
  carrier := {x | ∀ w, n < H.tree.level w → x w = 0}
  zero_mem' := by simp
  add_mem' := by intro x y hx hy w hw; simp [hx w hw, hy w hw]
  smul_mem' := by intro c x hx w hw; simp [hx w hw]

/-- Actual truncation retaining all and only coordinates in the finite ball. -/
def truncate (n : ℕ) (x : H.Space) : H.Space :=
  ∑ w ∈ H.ballVertices n, lp.single 2 w (x w)

/-- Algebraic finite sections, not identified with their completion. -/
def finiteSections : Submodule ℂ H.Space :=
  Submodule.span ℂ (Set.range fun p : Σ w : H.Vertex, H.Fiber w => H.vertexEmbedding p.1 p.2)


@[simp] theorem truncate_apply (n : ℕ) (x : H.Space) (w : H.Vertex) :
    H.truncate n x w = if H.tree.level w ≤ n then x w else 0 := by
  classical
  simp only [truncate, lp.coeFn_sum, lp.coeFn_single, Finset.sum_apply, Finset.sum_pi_single, mem_ballVertices]

theorem truncate_mem_ballSection (n : ℕ) (x : H.Space) : H.truncate n x ∈ H.ballSection n := by
  intro w hw
  simp [truncate_apply, Nat.not_le_of_gt hw]

theorem truncate_mem_finiteSections (n : ℕ) (x : H.Space) : H.truncate n x ∈ H.finiteSections := by
  unfold truncate
  apply Submodule.sum_mem
  intro w hw
  exact Submodule.subset_span ⟨⟨w,x w⟩, rfl⟩

/-- The actual finite balls are cofinal among all finite vertex sets. -/
theorem ballVertices_tendsto : Tendsto H.ballVertices atTop atTop := by
  apply Filter.tendsto_atTop_finset_of_monotone
  · intro n m h w hw
    exact (H.mem_ballVertices m w).2 ((H.mem_ballVertices n w).1 hw |>.trans h)
  · intro w
    exact ⟨H.tree.level w, (H.mem_ballVertices _ w).2 le_rfl⟩

/-- Truncating to successive balls converges in the full ℓ² norm. -/
theorem truncate_tendsto (x : H.Space) : Tendsto (fun n => H.truncate n x) atTop (𝓝 x) := by
  have hs := lp.hasSum_single (p := 2) (by norm_num) x
  exact hs.comp H.ballVertices_tendsto

/-- Finitely supported sections are dense in the actual Hilbert completion. -/
theorem finiteSections_dense : Dense (H.finiteSections : Set H.Space) := by
  intro x
  exact mem_closure_of_tendsto (H.truncate_tendsto x)
    (Filter.Eventually.of_forall fun n => H.truncate_mem_finiteSections n x)


/-- The canonical finite-ball inclusion preserves the full ℓ² norm. -/
theorem ballSection_inclusion_isometry (n : ℕ) :
    Isometry (fun x : H.ballSection n => (x : H.Space)) := fun _ _ => rfl

/-- A finite ball has a finite-dimensional section space even when fibres vary. -/
theorem ballSection_finiteDimensional (n : ℕ) : FiniteDimensional ℂ (H.ballSection n) := by
  classical
  letI : Fintype (H.tree.Ball H.rootType n) := Fintype.ofFinite _
  let f : H.ballSection n →ₗ[ℂ] (∀ w : H.tree.Ball H.rootType n, H.Fiber w.val) :=
    { toFun := fun x w => x.val w.val
      map_add' := by intro x y; rfl
      map_smul' := by intro c x; rfl }
  apply FiniteDimensional.of_injective f
  intro x y h
  apply Subtype.ext
  apply lp.ext
  funext w
  by_cases hw : H.tree.level w ≤ n
  · exact congrFun h ⟨w,hw⟩
  · have hgt : n < H.tree.level w := Nat.lt_of_not_ge hw
    rw [x.property w hgt, y.property w hgt]


/-- Finite sections occupy one finite ball, with a radius depending on the section. -/
theorem finiteSections_bounded (x : H.Space) (hx : x ∈ H.finiteSections) :
    ∃ n, x ∈ H.ballSection n := by
  induction hx using Submodule.span_induction with
  | mem y hy =>
    obtain ⟨⟨w, v⟩, rfl⟩ := hy
    refine ⟨H.tree.level w, ?_⟩
    intro z hz
    change lp.single 2 w v z = 0
    apply lp.single_apply_ne
    intro he
    subst z
    omega
  | zero => exact ⟨0, (H.ballSection 0).zero_mem⟩
  | add x y hx hy ihx ihy =>
    obtain ⟨a, ha⟩ := ihx
    obtain ⟨b, hb⟩ := ihy
    refine ⟨max a b, ?_⟩
    intro w hw
    have hwa : a < H.tree.level w := lt_of_le_of_lt (le_max_left a b) hw
    have hwb : b < H.tree.level w := lt_of_le_of_lt (le_max_right a b) hw
    simp [ha w hwa, hb w hwb]
  | smul c x hx ih =>
    obtain ⟨n, hn⟩ := ih
    exact ⟨n, (H.ballSection n).smul_mem c hn⟩


theorem ballSection_le_finiteSections (n : ℕ) : H.ballSection n ≤ H.finiteSections := by
  intro x hx
  have heq : H.truncate n x = x := by
    apply lp.ext
    funext w
    by_cases hw : H.tree.level w ≤ n
    · simp [hw]
    · simp [hw, hx w (Nat.lt_of_not_ge hw)]
  rw [← heq]
  exact H.truncate_mem_finiteSections n x

/-- A vector is finitely supported precisely when a finite rooted ball contains it. -/
theorem finiteSections_iff_ball (x : H.Space) :
    x ∈ H.finiteSections ↔ ∃ n, x ∈ H.ballSection n := by
  constructor
  · exact H.finiteSections_bounded x
  · rintro ⟨n, hn⟩
    exact H.ballSection_le_finiteSections n hn

end treeHilbertModel

/-- Two types of different positive dimensions; the false type is isolated. -/
private def witnessTree : treeModel where
  TypeLabel := Bool
  Child := fun b => if b then Fin 1 else Fin 0
  childFintype := by intro b; cases b <;> simp only [Bool.false_eq_true, ite_false, ite_true] <;> infer_instance
  childDecidableEq := by intro b; cases b <;> simp only [Bool.false_eq_true, ite_false, ite_true] <;> infer_instance
  target := fun _ _ => false
  dim := fun b => if b then 2 else 1
  dim_pos := by intro b; cases b <;> decide
  edge := fun _ _ => 0

private theorem witness_varying_and_isolated :
    witnessTree.dim false = 1 ∧ witnessTree.dim true = 2 ∧
    IsEmpty (witnessTree.Child false) ∧
    witnessTree.vertexType (witnessTree.child (witnessTree.root true) (0 : Fin 1)) = false := by
  refine ⟨rfl, rfl, ?_, ?_⟩
  · change IsEmpty (Fin 0); infer_instance
  · exact witnessTree.vertexType_child _ _

end
end AnisotropicBarriers
