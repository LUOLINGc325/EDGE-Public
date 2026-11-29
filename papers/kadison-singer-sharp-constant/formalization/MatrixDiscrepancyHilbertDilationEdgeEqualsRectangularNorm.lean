import MatrixDiscrepancyRayleighCharacterizationOfTheUpperSpectralEdge
import Mathlib.Analysis.InnerProductSpace.ProdL2

open scoped InnerProductSpace

namespace AnisotropicBarriers

variable {E F : Type*} [NormedAddCommGroup E] [InnerProductSpace ℂ E] [CompleteSpace E]
  [NormedAddCommGroup F] [InnerProductSpace ℂ F] [CompleteSpace F]

/-- Hermitian dilation on the Hilbert direct sum. -/
noncomputable def hilbertDilation (T : F →L[ℂ] E) :
    WithLp 2 (E × F) →L[ℂ] WithLp 2 (E × F) :=
  (WithLp.prodContinuousLinearEquiv 2 ℂ E F).symm.toContinuousLinearMap.comp
    (((T.comp (ContinuousLinearMap.snd ℂ E F)).prod
      (T.adjoint.comp (ContinuousLinearMap.fst ℂ E F))).comp
      (WithLp.prodContinuousLinearEquiv 2 ℂ E F).toContinuousLinearMap)

@[simp] theorem hilbertDilation_apply (T : F →L[ℂ] E) (x : WithLp 2 (E × F)) :
    hilbertDilation T x = WithLp.toLp 2 (T x.ofLp.2, T.adjoint x.ofLp.1) := rfl

/-- The two off-diagonal blocks are adjoints, hence the dilation is self-adjoint. -/
theorem hilbertDilation_selfAdjoint (T : F →L[ℂ] E) :
    IsSelfAdjoint (hilbertDilation T) := by
  rw [ContinuousLinearMap.isSelfAdjoint_iff_isSymmetric]
  intro x y
  change inner ℂ (hilbertDilation T x) y = inner ℂ x (hilbertDilation T y)
  simp only [hilbertDilation_apply, WithLp.prod_inner_apply]
  rw [ContinuousLinearMap.adjoint_inner_left, ContinuousLinearMap.adjoint_inner_right]
  exact add_comm _ _

/-- The dilation has the same operator norm as the rectangular block. -/
theorem hilbertDilation_norm (T : F →L[ℂ] E) : ‖hilbertDilation T‖ = ‖T‖ := by
  apply le_antisymm
  · apply ContinuousLinearMap.opNorm_le_bound _ (norm_nonneg T)
    intro x
    rw [← sq_le_sq₀ (norm_nonneg _) (mul_nonneg (norm_nonneg _) (norm_nonneg _))]
    rw [hilbertDilation_apply, WithLp.prod_norm_sq_eq_of_L2, mul_pow,
      WithLp.prod_norm_sq_eq_of_L2]
    simp only [WithLp.toLp_fst, WithLp.toLp_snd]
    have h₁ := T.le_opNorm x.ofLp.2
    have h₂ := T.adjoint.le_opNorm x.ofLp.1
    simp only [LinearIsometryEquiv.norm_map] at h₂
    have h₁' := sq_le_sq₀ (norm_nonneg _) (mul_nonneg (norm_nonneg T) (norm_nonneg _)) |>.mpr h₁
    have h₂' := sq_le_sq₀ (norm_nonneg _) (mul_nonneg (norm_nonneg T) (norm_nonneg _)) |>.mpr h₂
    change ‖T x.ofLp.2‖ ^ 2 + ‖T.adjoint x.ofLp.1‖ ^ 2 ≤ ‖T‖ ^ 2 * (‖x.ofLp.1‖ ^ 2 + ‖x.ofLp.2‖ ^ 2)
    nlinarith
  · apply ContinuousLinearMap.opNorm_le_bound _ (norm_nonneg _)
    intro x
    have h := (hilbertDilation T).le_opNorm (WithLp.toLp 2 (0, x))
    simpa [hilbertDilation_apply, WithLp.prod_norm_eq_of_L2] using h

/-- Negating one summand reverses the dilation quadratic form. -/
theorem hilbertDilation_flip (T : F →L[ℂ] E) (x : WithLp 2 (E × F)) :
    (hilbertDilation T).rayleighQuotient (WithLp.toLp 2 (x.ofLp.1, -x.ofLp.2)) =
      -(hilbertDilation T).rayleighQuotient x := by
  have hn : ‖WithLp.toLp 2 (x.ofLp.1, -x.ofLp.2)‖ = ‖x‖ := by
    rw [← sq_eq_sq₀ (norm_nonneg _) (norm_nonneg _)]
    simp [WithLp.prod_norm_sq_eq_of_L2]
  change ‖WithLp.toLp 2 (x.fst, -x.snd)‖ = ‖x‖ at hn
  simp [ContinuousLinearMap.rayleighQuotient, ContinuousLinearMap.reApplyInnerSelf_apply,
    hilbertDilation_apply, WithLp.prod_inner_apply, hn, inner_neg_left, inner_neg_right]
  ring

/-- On a nonzero direct sum the genuine real spectral edge equals the block norm. -/
theorem dilationNorm_nontrivial [Nontrivial (WithLp 2 (E × F))] (T : F →L[ℂ] E) :
    sSup (spectrum ℝ (hilbertDilation T)) = ‖T‖ := by
  let D := hilbertDilation T
  let b := sSup (spectrum ℝ D)
  have hunit : ∀ x : WithLp 2 (E × F), ‖x‖ = 1 → D.rayleighQuotient x ≤ b := by
    let q := fun y : WithLp 2 (E × F) => (inner ℂ (D y) y).re
    let U := {y : WithLp 2 (E × F) | ‖y‖ = 1}
    have hq (y : WithLp 2 (E × F)) (hy : y ∈ U) : D.rayleighQuotient y = q y := by
      change ‖y‖ = 1 at hy
      simp [q, ContinuousLinearMap.rayleighQuotient, ContinuousLinearMap.reApplyInnerSelf_apply, hy]
    have hbound : BddAbove (q '' U) := by
      refine ⟨‖D‖, ?_⟩
      rintro _ ⟨y, hy, rfl⟩
      rw [← hq y hy]
      exact (le_abs_self _).trans (D.rayleighQuotient_le_norm y)
    have hedge : b = sSup (q '' U) := upperEdgeRayleigh D (hilbertDilation_selfAdjoint T)
    intro x hx
    rw [hq x hx, hedge]
    exact le_csSup hbound ⟨x, hx, rfl⟩
  have hnorm (x : WithLp 2 (E × F)) :
      ‖WithLp.toLp 2 (x.ofLp.1, -x.ofLp.2)‖ = ‖x‖ := by
    rw [← sq_eq_sq₀ (norm_nonneg _) (norm_nonneg _)]
    simp [WithLp.prod_norm_sq_eq_of_L2]
  have h0 : 0 ≤ b := by
    obtain ⟨x, hx⟩ := exists_ne (0 : WithLp 2 (E × F))
    have hm : D.rayleighQuotient x ∈ D.rayleighQuotient '' Metric.sphere (0 : WithLp 2 (E × F)) 1 := by
      rw [← D.image_rayleigh_eq_image_rayleigh_sphere (by norm_num : (0 : ℝ) < 1)]
      exact ⟨x, by simpa using hx, rfl⟩
    obtain ⟨y, hy, _⟩ := hm
    have hy' : ‖y‖ = 1 := by simpa [Metric.mem_sphere, dist_zero_right] using hy
    have h1 := hunit y hy'
    have h2 := hunit (WithLp.toLp 2 (y.ofLp.1, -y.ofLp.2)) (by rw [hnorm, hy'])
    change (hilbertDilation T).rayleighQuotient _ ≤ b at h2
    rw [hilbertDilation_flip] at h2
    linarith
  have hall (x : WithLp 2 (E × F)) : D.rayleighQuotient x ≤ b := by
    by_cases hx : x = 0
    · simpa [hx] using h0
    have hm : D.rayleighQuotient x ∈ D.rayleighQuotient '' Metric.sphere (0 : WithLp 2 (E × F)) 1 := by
      rw [← D.image_rayleigh_eq_image_rayleigh_sphere (by norm_num : (0 : ℝ) < 1)]
      exact ⟨x, by simpa using hx, rfl⟩
    obtain ⟨y, hy, heq⟩ := hm
    have hy' : ‖y‖ = 1 := by simpa [Metric.mem_sphere, dist_zero_right] using hy
    exact heq ▸ hunit y hy'
  have hlo : ‖T‖ ≤ b := by
    rw [← hilbertDilation_norm T, ContinuousLinearMap.norm_eq_iSup_rayleighQuotient D
      (hilbertDilation_selfAdjoint T).isSymmetric]
    apply ciSup_le
    intro x
    apply abs_le.mpr
    have h := hall (WithLp.toLp 2 (x.ofLp.1, -x.ofLp.2))
    change (hilbertDilation T).rayleighQuotient _ ≤ b at h
    rw [hilbertDilation_flip] at h
    exact ⟨neg_le.mp h, hall x⟩
  have hhi : b ≤ ‖T‖ := by
    have hs : (spectrum ℝ D).Nonempty :=
      ContinuousFunctionalCalculus.spectrum_nonempty D (hilbertDilation_selfAdjoint T)
    apply csSup_le hs
    intro r hr
    have h := spectrum.norm_le_norm_of_mem hr
    rw [hilbertDilation_norm] at h
    simpa [Real.norm_eq_abs] using (le_trans (le_abs_self r) h)
  exact le_antisymm hhi hlo

/-- The Hermitian dilation has upper spectral edge equal to the norm of its
rectangular block, with the usual zero value on the zero Hilbert space. -/
theorem dilationNorm (T : F →L[ℂ] E) :
    sSup (spectrum ℝ (hilbertDilation T)) = ‖T‖ := by
  rcases subsingleton_or_nontrivial (WithLp 2 (E × F)) with h | h
  · letI := h
    have hd : hilbertDilation T = 0 := Subsingleton.elim _ _
    rw [spectrum.of_subsingleton, Real.sSup_empty, ← hilbertDilation_norm T, hd, norm_zero]
  · letI := h
    exact dilationNorm_nontrivial T

end AnisotropicBarriers
