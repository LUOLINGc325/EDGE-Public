import Mathlib.Analysis.InnerProductSpace.StarOrder
import Mathlib.Analysis.InnerProductSpace.Rayleigh

open scoped InnerProductSpace

namespace AnisotropicBarriers

variable {H : Type*} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]

/-- An upper bound on the real spectrum is exactly a Loewner upper bound. -/
theorem spectrum_upper_bound (T : H →L[ℂ] H) (hT : IsSelfAdjoint T) (t : ℝ) :
    (∀ r ∈ spectrum ℝ T, r ≤ t) ↔ T ≤ algebraMap ℝ (H →L[ℂ] H) t := by
  have hs : IsSelfAdjoint (algebraMap ℝ (H →L[ℂ] H) t - T) := by
    apply IsSelfAdjoint.sub _ hT
    simp [IsSelfAdjoint, Algebra.algebraMap_eq_smul_one]
  rw [← sub_nonneg, StarOrderedRing.nonneg_iff_spectrum_nonneg (R := ℝ) _ hs,
    ← spectrum.singleton_sub_eq]
  simp only [Set.singleton_sub, Set.mem_image, forall_exists_index, and_imp, forall_apply_eq_imp_iff₂]
  simp only [sub_nonneg]

/-- Loewner upper bounds are exactly bounds on every quadratic form. -/
theorem quadratic_upper_bound (T : H →L[ℂ] H) (hT : IsSelfAdjoint T) (t : ℝ) :
    T ≤ algebraMap ℝ (H →L[ℂ] H) t ↔
      ∀ x : H, (inner ℂ (T x) x).re ≤ t * ‖x‖ ^ 2 := by
  let S := algebraMap ℝ (H →L[ℂ] H) t - T
  have hs : IsSelfAdjoint S := by
    apply IsSelfAdjoint.sub _ hT
    simp [IsSelfAdjoint, Algebra.algebraMap_eq_smul_one]
  have hr (x : H) : ((inner ℂ (S x) x).re : ℂ) = inner ℂ (S x) x := by
    have hc := (LinearMap.isSymmetric_iff_inner_map_self_real S.toLinearMap).mp hs.isSymmetric x
    have hi := Complex.conj_eq_iff_im.mp hc
    change (inner ℂ (S x) x).im = 0 at hi
    apply Complex.ext <;> simp [hi]
  rw [← sub_nonneg, ContinuousLinearMap.nonneg_iff_isPositive,
    ContinuousLinearMap.isPositive_iff_complex]
  change (∀ x : H, ((inner ℂ (S x) x).re : ℂ) = inner ℂ (S x) x ∧
    0 ≤ (inner ℂ (S x) x).re) ↔ _
  simp only [hr, true_and]
  simp [S, ContinuousLinearMap.algebraMap_apply, inner_sub_left, inner_smul_left,
    ← algebraMap_smul ℂ, inner_smul_left, ← Complex.ofReal_pow, sub_nonneg]

omit [CompleteSpace H] in
/-- Bounds on unit Rayleigh quotients control all quadratic forms by normalization. -/
theorem unit_rayleigh_upper_bound (T : H →L[ℂ] H) (t : ℝ) :
    (∀ x : H, ‖x‖ = 1 → T.rayleighQuotient x ≤ t) ↔
      ∀ x : H, (inner ℂ (T x) x).re ≤ t * ‖x‖ ^ 2 := by
  constructor
  · intro h x
    by_cases hx : x = 0
    · simp [hx]
    · have hm : T.rayleighQuotient x ∈ T.rayleighQuotient '' Metric.sphere (0 : H) 1 := by
        rw [← T.image_rayleigh_eq_image_rayleigh_sphere (by norm_num : (0 : ℝ) < 1)]
        exact ⟨x, by simpa using hx, rfl⟩
      obtain ⟨y, hy, heq⟩ := hm
      have hy' : ‖y‖ = 1 := by simpa [Metric.mem_sphere, dist_zero_right] using hy
      have hb : T.rayleighQuotient x ≤ t := heq ▸ h y hy'
      have hp : 0 < ‖x‖ ^ 2 := sq_pos_of_pos (norm_pos_iff.mpr hx)
      rw [ContinuousLinearMap.rayleighQuotient, ContinuousLinearMap.reApplyInnerSelf_apply,
        div_le_iff₀ hp] at hb
      exact hb
  · intro h x hx
    have := h x
    simpa [ContinuousLinearMap.rayleighQuotient, ContinuousLinearMap.reApplyInnerSelf_apply, hx] using this

/-- The upper edge of the real spectrum equals the supremum of the real
quadratic forms on the unit sphere, without any eigenvector assumption. -/
theorem upperEdgeRayleigh [Nontrivial H] (T : H →L[ℂ] H) (hT : IsSelfAdjoint T) :
    sSup (spectrum ℝ T) =
      sSup ((fun x : H => (inner ℂ (T x) x).re) '' {x : H | ‖x‖ = 1}) := by
  let q : H → ℝ := fun x => (inner ℂ (T x) x).re
  let U : Set H := {x | ‖x‖ = 1}
  have hn : U.Nonempty := by
    obtain ⟨x, hx⟩ := exists_ne (0 : H)
    have hm : T.rayleighQuotient x ∈ T.rayleighQuotient '' Metric.sphere (0 : H) 1 := by
      rw [← T.image_rayleigh_eq_image_rayleigh_sphere (by norm_num : (0 : ℝ) < 1)]
      exact ⟨x, by simpa using hx, rfl⟩
    obtain ⟨y, hy, _⟩ := hm
    exact ⟨y, by simpa [U, Metric.mem_sphere, dist_zero_right] using hy⟩
  have hspec : (spectrum ℝ T).Nonempty :=
    ContinuousFunctionalCalculus.spectrum_nonempty T hT
  have hb : BddAbove (spectrum ℝ T) := (spectrum.isCompact T).bddAbove
  have hbq : BddAbove (q '' U) := by
    obtain ⟨b, hb⟩ := hb
    refine ⟨b, ?_⟩
    rintro _ ⟨x, hx, rfl⟩
    change ‖x‖ = 1 at hx
    have h := (quadratic_upper_bound T hT b).mp ((spectrum_upper_bound T hT b).mp hb) x
    simpa [q, U] using (show (inner ℂ (T x) x).re ≤ b * ‖x‖ ^ 2 from h).trans_eq (by simp [hx])
  have equiv (b : ℝ) : (∀ r ∈ spectrum ℝ T, r ≤ b) ↔
      (∀ r ∈ q '' U, r ≤ b) := by
    rw [spectrum_upper_bound T hT b, quadratic_upper_bound T hT b,
      ← unit_rayleigh_upper_bound T b]
    constructor
    · intro h r hr
      obtain ⟨x, hx, rfl⟩ := hr
      change ‖x‖ = 1 at hx
      simpa [q, U, ContinuousLinearMap.rayleighQuotient,
        ContinuousLinearMap.reApplyInnerSelf_apply, hx] using h x hx
    · intro h x hx
      have := h (q x) ⟨x, hx, rfl⟩
      simpa [q, U, ContinuousLinearMap.rayleighQuotient,
        ContinuousLinearMap.reApplyInnerSelf_apply, hx] using this
  apply le_antisymm
  · apply csSup_le hspec
    exact (equiv _).mpr fun r hr => le_csSup hbq hr
  · apply csSup_le (hn.image q)
    exact (equiv _).mp fun r hr => le_csSup hb hr

end AnisotropicBarriers
