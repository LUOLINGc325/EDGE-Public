import MatrixDiscrepancyBoundedSelfAdjointTreeAdjacency
import MatrixDiscrepancyRayleighCharacterizationOfTheUpperSpectralEdge
import MatrixDiscrepancyDependentTreeHilbertDirectSumAndFiniteSections
import Mathlib.Analysis.CStarAlgebra.ContinuousFunctionalCalculus.Unital

open scoped InnerProductSpace
namespace AnisotropicBarriers
noncomputable section
namespace treeHilbertModel
variable (H : treeHilbertModel)
local instance : Nontrivial H.Space := H.rootEmbedding_isometry.injective.nontrivial

/-- Actual upper edge of the bounded self-adjoint tree adjacency. -/
def resolventEdge : ℝ := sSup (spectrum ℝ H.treeAdjacency)

/-- The actual shifted operator on the full dependent Hilbert sum. -/
def resolventShift (t : ℝ) : H.Space →L[ℂ] H.Space :=
  algebraMap ℝ (H.Space →L[ℂ] H.Space) t - H.treeAdjacency

 
theorem resolventEdge_eq_rayleigh :
    H.resolventEdge =
      sSup ((fun x : H.Space => (inner ℂ (H.treeAdjacency x) x).re) ''
        {x : H.Space | ‖x‖ = 1}) := by
  have hs : IsSelfAdjoint H.treeAdjacency := by
    change H.treeAdjacency.adjoint = H.treeAdjacency
    exact (treeBounded H).2.1
  exact upperEdgeRayleigh H.treeAdjacency hs

/-- Spectral edge controls the actual adjacency quadratic form. -/
theorem resolventEdge_quadratic (x : H.Space) :
    (inner ℂ (H.treeAdjacency x) x).re ≤ H.resolventEdge * ‖x‖^2 := by
  have hs : IsSelfAdjoint H.treeAdjacency := by
    change H.treeAdjacency.adjoint = H.treeAdjacency
    exact (treeBounded H).2.1
  apply (quadratic_upper_bound H.treeAdjacency hs H.resolventEdge).mp
  apply (spectrum_upper_bound H.treeAdjacency hs H.resolventEdge).mp
  intro r hr
  exact le_csSup (spectrum.isCompact H.treeAdjacency).bddAbove hr

/-- The shifted operator is uniformly positive with the sharp spectral gap. -/
theorem resolventShift_gap (t : ℝ) (ht : H.resolventEdge < t) (x : H.Space) :
    (t - H.resolventEdge) * ‖x‖^2 ≤ (inner ℂ (H.resolventShift t x) x).re := by
  have h := H.resolventEdge_quadratic x
  have heq : (inner ℂ (H.resolventShift t x) x).re =
      t * ‖x‖^2 - (inner ℂ (H.treeAdjacency x) x).re := by
    simp only [resolventShift, sub_apply, ContinuousLinearMap.algebraMap_apply,
      inner_sub_left, Complex.sub_re]
    rw [← algebraMap_smul ℂ t x, inner_smul_left]
    simp [RCLike.algebraMap_eq_ofReal, inner_self_eq_norm_sq_to_K, ← Complex.ofReal_pow]
  rw [heq]
  nlinarith

/-- No point strictly above the upper edge belongs to the spectrum. -/
theorem resolventShift_isUnit (t : ℝ) (ht : H.resolventEdge < t) :
    IsUnit (H.resolventShift t) := by
  apply spectrum.notMem_iff.mp
  intro hm
  have hle : t ≤ H.resolventEdge := le_csSup (spectrum.isCompact H.treeAdjacency).bddAbove hm
  linarith



/-- The exact bounded inverse, selected from the proven invertible shift. -/
def resolventInverse (t : ℝ) (ht : H.resolventEdge < t) : H.Space →L[ℂ] H.Space :=
  ↑((H.resolventShift_isUnit t ht).unit⁻¹)

theorem resolventShift_inverse (t : ℝ) (ht : H.resolventEdge < t) :
    H.resolventShift t * H.resolventInverse t ht = 1 := by
  unfold resolventInverse
  have hu := Units.mul_inv (H.resolventShift_isUnit t ht).unit
  simpa only [IsUnit.unit_spec] using hu

theorem resolventInverse_shift (t : ℝ) (ht : H.resolventEdge < t) :
    H.resolventInverse t ht * H.resolventShift t = 1 := by
  unfold resolventInverse
  have hu := Units.inv_mul (H.resolventShift_isUnit t ht).unit
  simpa only [IsUnit.unit_spec] using hu

/-- The inverse has strictly positive quadratic form on every nonzero vector. -/
theorem resolventInverse_strict (t : ℝ) (ht : H.resolventEdge < t)
    (x : H.Space) (hx : x ≠ 0) : 0 < (inner ℂ (H.resolventInverse t ht x) x).re := by
  let y := H.resolventInverse t ht x
  have hyx : H.resolventShift t y = x := by
    have he := congrArg (fun Q : H.Space →L[ℂ] H.Space => Q x) (H.resolventShift_inverse t ht)
    simpa [y] using he
  have hy : y ≠ 0 := by
    intro hz
    apply hx
    rw [← hyx, hz, map_zero]
  have hg := H.resolventShift_gap t ht y
  have hn : 0 < (t - H.resolventEdge) * ‖y‖^2 := by
    exact mul_pos (sub_pos.mpr ht) (sq_pos_of_pos (norm_pos_iff.mpr hy))
  have hc : (inner ℂ y (H.resolventShift t y)).re =
      (inner ℂ (H.resolventShift t y) y).re := inner_re_symm (𝕜 := ℂ) _ _
  change 0 < (inner ℂ y x).re
  rw [← hyx, hc]
  linarith

/-- The actual inverse compressed to the root fibre. -/
def rootResolvent (t : ℝ) (ht : H.resolventEdge < t) :
    H.tree.Fiber H.rootType →L[ℂ] H.tree.Fiber H.rootType :=
  H.rootEmbedding.adjoint ∘L H.resolventInverse t ht ∘L H.rootEmbedding

theorem rootResolvent_strict (t : ℝ) (ht : H.resolventEdge < t)
    (x : H.tree.Fiber H.rootType) (hx : x ≠ 0) :
    0 < (inner ℂ (H.rootResolvent t ht x) x).re := by
  have hx' : H.rootEmbedding x ≠ 0 := by
    intro hh
    apply hx
    apply H.rootEmbedding_isometry.injective
    simpa using hh
  have hh := H.resolventInverse_strict t ht (H.rootEmbedding x) hx'
  simpa [rootResolvent, ContinuousLinearMap.adjoint_inner_left] using hh


/-- The inverse's quadratic form is real for every vector. -/
theorem resolventInverse_real (t : ℝ) (ht : H.resolventEdge < t) (x : H.Space) :
    ((inner ℂ (H.resolventInverse t ht x) x).re : ℂ) =
      inner ℂ (H.resolventInverse t ht x) x := by
  let y := H.resolventInverse t ht x
  have hyx : H.resolventShift t y = x := by
    have he := congrArg (fun Q : H.Space →L[ℂ] H.Space => Q x) (H.resolventShift_inverse t ht)
    simpa [y] using he
  have hs : IsSelfAdjoint H.treeAdjacency := by
    change H.treeAdjacency.adjoint = H.treeAdjacency
    exact (treeBounded H).2.1
  have hreal := (LinearMap.isSymmetric_iff_inner_map_self_real H.treeAdjacency.toLinearMap).mp hs.isSymmetric y
  have him := Complex.conj_eq_iff_im.mp hreal
  change (inner ℂ (H.treeAdjacency y) y).im = 0 at him
  have hshift : (inner ℂ (H.resolventShift t y) y).im = 0 := by
    simp only [resolventShift, sub_apply, ContinuousLinearMap.algebraMap_apply,
      inner_sub_left, Complex.sub_im]
    rw [← algebraMap_smul ℂ t y, inner_smul_left]
    simp [RCLike.algebraMap_eq_ofReal, inner_self_eq_norm_sq_to_K,
      ← Complex.ofReal_pow, him]
  have hy : (inner ℂ y (H.resolventShift t y)).im = 0 := by
    have hc := congrArg Complex.im (inner_conj_symm (𝕜 := ℂ) y (H.resolventShift t y))
    simp only [Complex.star_def, Complex.conj_im] at hc
    linarith
  change ((inner ℂ y x).re : ℂ) = inner ℂ y x
  rw [← hyx]
  apply Complex.ext <;> simp [hy]

/-- Root compression is positive definite in the Hilbert-space sense. -/
theorem rootResolvent_positiveDefinite (t : ℝ) (ht : H.resolventEdge < t) :
    (∀ x, ((inner ℂ (H.rootResolvent t ht x) x).re : ℂ) =
      inner ℂ (H.rootResolvent t ht x) x) ∧
    (∀ x, x ≠ 0 → 0 < (inner ℂ (H.rootResolvent t ht x) x).re) := by
  constructor
  · intro x
    have hh := H.resolventInverse_real t ht (H.rootEmbedding x)
    simpa [rootResolvent, ContinuousLinearMap.adjoint_inner_left] using hh
  · exact H.rootResolvent_strict t ht

theorem rootResolvent_isPositive (t : ℝ) (ht : H.resolventEdge < t) :
    (H.rootResolvent t ht).IsPositive := by
  apply (ContinuousLinearMap.isPositive_iff_complex _).mpr
  intro x
  refine ⟨(H.rootResolvent_positiveDefinite t ht).1 x, ?_⟩
  by_cases hx : x = 0
  · subst x; simp
  · exact (H.rootResolvent_strict t ht x hx).le

/-- Exact spectral-gap invertibility and positive root resolvent. -/
theorem positiveResolvent (t : ℝ) (ht : H.resolventEdge < t) :
    (∀ x, (t - H.resolventEdge) * ‖x‖^2 ≤ (inner ℂ (H.resolventShift t x) x).re) ∧
    H.resolventShift t * H.resolventInverse t ht = 1 ∧
    H.resolventInverse t ht * H.resolventShift t = 1 ∧
    (∀ x, x ≠ 0 → 0 < (inner ℂ (H.resolventInverse t ht x) x).re) ∧
    (H.rootResolvent t ht).IsPositive ∧
    (∀ x, ((inner ℂ (H.rootResolvent t ht x) x).re : ℂ) =
      inner ℂ (H.rootResolvent t ht x) x) ∧
    (∀ x, x ≠ 0 → 0 < (inner ℂ (H.rootResolvent t ht x) x).re) := by
  exact ⟨H.resolventShift_gap t ht, H.resolventShift_inverse t ht, H.resolventInverse_shift t ht,
    H.resolventInverse_strict t ht, H.rootResolvent_isPositive t ht, (H.rootResolvent_positiveDefinite t ht).1,
    (H.rootResolvent_positiveDefinite t ht).2⟩


/-- Every actual rooted model has nonzero root vectors and a strict resolvent point. -/
theorem positiveResolvent_witness :
    ∃ (t : ℝ) (ht : H.resolventEdge < t) (x : H.tree.Fiber H.rootType),
      x ≠ 0 ∧ 0 < (inner ℂ (H.rootResolvent t ht x) x).re := by
  let t := H.resolventEdge + 1
  have ht : H.resolventEdge < t := by dsimp [t]; linarith
  obtain ⟨x,hx⟩ := exists_ne (0 : H.tree.Fiber H.rootType)
  exact ⟨t,ht,x,hx,H.rootResolvent_strict t ht x hx⟩

end treeHilbertModel

/-- Strict positivity and the exact bounded inverse above the tree's spectral edge. -/
theorem positiveResolvent (H : treeHilbertModel) (t : ℝ) (ht : H.resolventEdge < t) :
    (∀ x, (t - H.resolventEdge) * ‖x‖^2 ≤ (inner ℂ (H.resolventShift t x) x).re) ∧
    H.resolventShift t * H.resolventInverse t ht = 1 ∧
    H.resolventInverse t ht * H.resolventShift t = 1 ∧
    (∀ x, x ≠ 0 → 0 < (inner ℂ (H.resolventInverse t ht x) x).re) ∧
    (H.rootResolvent t ht).IsPositive ∧
    (∀ x, ((inner ℂ (H.rootResolvent t ht x) x).re : ℂ) =
      inner ℂ (H.rootResolvent t ht x) x) ∧
    (∀ x, x ≠ 0 → 0 < (inner ℂ (H.rootResolvent t ht x) x).re) :=
  H.positiveResolvent t ht

end
end AnisotropicBarriers
