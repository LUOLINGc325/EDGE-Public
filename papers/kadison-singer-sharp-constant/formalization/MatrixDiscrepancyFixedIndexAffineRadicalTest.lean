import MatrixDiscrepancyHermitianSpacesAndLoewnerOrder
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Order.Lattice.Nat
open Filter Topology Matrix Set
open scoped Matrix

namespace AnisotropicBarriers
variable {ι : Type*} [Fintype ι]

private def q (A : Matrix ι ι ℂ) (v : ι → ℂ) : ℝ :=
  (star v ⬝ᵥ A *ᵥ v).re

private lemma q_cont (A : Matrix ι ι ℂ) : Continuous (q A) :=
  Complex.continuous_re.comp (continuous_id.star.dotProduct (continuous_const.matrix_mulVec continuous_id))

private lemma q_smul (A : Matrix ι ι ℂ) (c : ℂ) (v : ι → ℂ) :
    q A (c • v) = Complex.normSq c * q A v := by
  unfold q
  rw [star_smul, mulVec_smul, smul_dotProduct, dotProduct_smul, smul_eq_mul, smul_eq_mul,
    ← mul_assoc, mul_comm (star c) c]
  change ((c * (starRingEnd ℂ) c) * _).re = _
  rw [Complex.mul_conj]
  simp [Complex.mul_re]

private lemma q_rad_add {Q : Matrix ι ι ℂ} (hQ : Q.IsHermitian)
    {x : ι → ℂ} (hx : Q *ᵥ x = 0) (v : ι → ℂ) (c : ℂ) :
    q Q (v + c • x) = q Q v := by
  have hcross : star x ⬝ᵥ Q *ᵥ v = 0 := by
    rw [← hQ.star_dotProduct_mulVec_comm v x, hx, dotProduct_zero, star_zero]
  simp [q, mulVec_add, mulVec_smul, hx, star_add, star_smul, add_dotProduct, smul_dotProduct, hcross]

private lemma q_pencil (Q D : Matrix ι ι ℂ) (t : ℝ) (v : ι → ℂ) :
    q (Q + (t : ℂ) • D) v = q Q v + t * q D v := by
  simp [q, add_mulVec, smul_mulVec, dotProduct_add, dotProduct_smul, Complex.mul_re]

private lemma uniform_neg {Y : Type*} [TopologicalSpace Y] {K : Set Y}
    (hK : IsCompact K) {a b : Y → ℝ} (ha : Continuous a) (hb : Continuous b)
    (h0 : ∀ y ∈ K, a y ≤ 0) (hor : ∀ y ∈ K, a y < 0 ∨ b y < 0) :
    ∀ᶠ t in 𝓝[>] (0 : ℝ), ∀ y ∈ K, a y + t * b y < 0 := by
  have h : ∀ᶠ t in 𝓝 (0 : ℝ), ∀ y ∈ K, a y + t * b y < 0 ∨ b y < 0 := by
    apply hK.eventually_forall_of_forall_eventually
    intro y hy
    have h₁ : Continuous (fun z : ℝ × Y => a z.2 + z.1 * b z.2) :=
      (ha.comp continuous_snd).add (continuous_fst.mul (hb.comp continuous_snd))
    have h₂ : Continuous (fun z : ℝ × Y => b z.2) := hb.comp continuous_snd
    rcases hor y hy with ha0 | hb0
    · exact (h₁.continuousAt.eventually_lt continuousAt_const (by simpa using ha0)).mono
        fun _ hneg => Or.inl hneg
    · exact (h₂.continuousAt.eventually_lt continuousAt_const hb0).mono fun _ hneg => Or.inr hneg
  have htpos : ∀ᶠ t in 𝓝[>] (0 : ℝ), 0 < t := self_mem_nhdsWithin
  filter_upwards [h.filter_mono nhdsWithin_le_nhds, htpos] with t ht ht0 y hy
  rcases ht y hy with hn | hn
  · exact hn
  · exact add_neg_of_nonpos_of_neg (h0 y hy) (mul_neg_of_pos_of_neg ht0 hn)

private def negativeOn (A : Matrix ι ι ℂ) (N : Submodule ℂ (ι → ℂ)) : Prop :=
  ∀ v ∈ N, v ≠ 0 → q A v < 0

private def negDims (A : Matrix ι ι ℂ) : Set ℕ :=
  {k | ∃ N : Submodule ℂ (ι → ℂ), Module.finrank ℂ N = k ∧ negativeOn A N}

/-- The largest complex dimension of a subspace on which the form is strictly negative. -/
noncomputable def negativeIndex (A : Matrix ι ι ℂ) : ℕ := sSup (negDims A)

private lemma dims_bdd (A : Matrix ι ι ℂ) : BddAbove (negDims A) := by
  refine ⟨Module.finrank ℂ (ι → ℂ), ?_⟩
  rintro k ⟨N, rfl, _⟩
  exact N.finrank_le

private lemma dims_attained (A : Matrix ι ι ℂ) : negativeIndex A ∈ negDims A := by
  apply Nat.sSup_mem _ (dims_bdd A)
  use 0, ⊥
  refine ⟨by simp, ?_⟩
  intro v hv hv0
  exact (hv0 ((Submodule.mem_bot ℂ).mp hv)).elim

private lemma oneSided {Q D : Matrix ι ι ℂ} (hQ : Q.IsHermitian)
    (hidx : ∀ᶠ (t : ℝ) in 𝓝[>] 0, negativeIndex (Q + (t : ℂ) • D) ≤ negativeIndex Q)
    {x : ι → ℂ} (hx : Q *ᵥ x = 0) : 0 ≤ q D x := by
  classical
  by_contra! hbad
  obtain ⟨N, hNdim, hN⟩ := dims_attained Q
  have hx0 : x ≠ 0 := by
    rintro rfl
    simp [q] at hbad
  have hqx : q Q x = 0 := by simp [q, hx]
  have hxN : x ∉ N := fun hmem => (hN x hmem hx0).ne hqx
  let W := N ⊔ Submodule.span ℂ {x}
  have hxW : x ∈ W := Submodule.mem_sup_right (Submodule.mem_span_singleton_self x)
  have hdim : Module.finrank ℂ N < Module.finrank ℂ W := by
    apply Submodule.finrank_lt_finrank_of_lt
    exact lt_of_le_of_ne le_sup_left (fun e => hxN (e ▸ hxW))
  have hW (v : W) (hv : (v : ι → ℂ) ≠ 0) :
      q Q v ≤ 0 ∧ (q Q v < 0 ∨ q D v < 0) := by
    obtain ⟨n, hn, s, hs, he⟩ := Submodule.mem_sup.mp v.property
    obtain ⟨c, rfl⟩ := Submodule.mem_span_singleton.mp hs
    rw [← he, q_rad_add hQ hx]
    by_cases hn0 : n = 0
    · subst n
      have hc0 : c ≠ 0 := by
        rintro rfl
        exact hv (by simpa using he.symm)
      simpa [q, q_smul] using
        (show (0 : ℝ) ≤ 0 ∧ (0 < 0 ∨ q D (c • x) < 0) from
          ⟨le_rfl, Or.inr (by rw [q_smul]; exact mul_neg_of_pos_of_neg (Complex.normSq_pos.mpr hc0) hbad)⟩)
    · exact ⟨(hN n hn hn0).le, Or.inl (hN n hn hn0)⟩
  have hunit (v : W) (hv : v ∈ Metric.sphere (0 : W) 1) : (v : ι → ℂ) ≠ 0 := by
    obtain hnorm := mem_sphere_zero_iff_norm.mp hv
    intro he
    have : v = 0 := Subtype.ext he
    simp [this] at hnorm
  have hevent := uniform_neg (isCompact_sphere (0 : W) 1)
    ((q_cont Q).comp continuous_subtype_val) ((q_cont D).comp continuous_subtype_val)
    (fun v hv => (hW v (hunit v hv)).1) (fun v hv => (hW v (hunit v hv)).2)
  obtain ⟨t, hi, ht⟩ := (hidx.and hevent).exists
  have hneg : negativeOn (Q + (t : ℂ) • D) W := by
    intro v hv hv0
    let w : W := ⟨v, hv⟩
    have hw : w ≠ 0 := fun he => hv0 (congrArg Subtype.val he)
    let c : ℂ := ((‖w‖ : ℝ)⁻¹ : ℝ)
    have hs : c • w ∈ Metric.sphere (0 : W) 1 := by
      rw [mem_sphere_zero_iff_norm, norm_smul]
      simp [c, hw]
    have hval := ht (c • w) hs
    change q Q (c • v) + t * q D (c • v) < 0 at hval
    rw [← q_pencil, q_smul] at hval
    exact neg_of_mul_neg_right hval (Complex.normSq_nonneg _)
  have hcap := le_csSup (dims_bdd (Q + (t : ℂ) • D))
    (show Module.finrank ℂ W ∈ negDims (Q + (t : ℂ) • D) from ⟨W, rfl, hneg⟩)
  exact (not_lt_of_ge ((hcap.trans hi) : Module.finrank ℂ W ≤ negativeIndex Q)) (hNdim ▸ hdim)

/-- Constancy on a two-sided neighborhood is essential: each one-sided bound yields only
    one inequality, as shown by the auxiliary `oneSided` lemma. No rank constancy is assumed. -/
theorem inertiaAffine (Q D : matrixModel ι)
    (hidx : ∀ᶠ (t : ℝ) in 𝓝 0, negativeIndex (Q.val + (t : ℂ) • D.val) = negativeIndex Q.val)
    (x : EuclideanSpace ℂ ι) (hx : Q.val *ᵥ WithLp.ofLp x = 0) :
    matrixQuadratic D.val x = 0 := by
  change q D.val (WithLp.ofLp x) = 0
  have hlocal : ∀ᶠ (t : ℝ) in 𝓝 0, negativeIndex (Q.val + (t : ℂ) • D.val) ≤ negativeIndex Q.val :=
    hidx.mono fun _ he => he.le
  have hn : Tendsto (fun t : ℝ => -t) (𝓝 0) (𝓝 0) := by
    simpa using (continuous_neg.continuousAt (x := (0 : ℝ))).tendsto
  have hother : ∀ᶠ (t : ℝ) in 𝓝 0, negativeIndex (Q.val + (t : ℂ) • (-D.val)) ≤ negativeIndex Q.val := by
    simpa only [Complex.ofReal_neg, neg_smul, smul_neg] using hn.eventually hlocal
  have hpos := oneSided Q.property (hlocal.filter_mono nhdsWithin_le_nhds) hx
  have hneg := oneSided Q.property (hother.filter_mono nhdsWithin_le_nhds) hx
  exact le_antisymm (by simpa [q, neg_mulVec, dotProduct_neg] using hneg) hpos

/-- The hypotheses hold even for a nonzero radical vector. -/
theorem inertiaAffine_nonvacuous : ∃ (Q D : matrixModel (Fin 1)) (v : EuclideanSpace ℂ (Fin 1)),
    v ≠ 0 ∧ Q.val *ᵥ WithLp.ofLp v = 0 ∧
      (∀ᶠ (t : ℝ) in 𝓝 0, negativeIndex (Q.val + (t : ℂ) • D.val) = negativeIndex Q.val) := by
  refine ⟨⟨0, Matrix.isHermitian_zero⟩, ⟨0, Matrix.isHermitian_zero⟩, WithLp.toLp 2 (fun _ => 1), ?_, by simp, ?_⟩
  · intro hh
    have he := congrArg (fun w : EuclideanSpace ℂ (Fin 1) => w 0) hh
    simpa using he
  · filter_upwards with t
    simp

end AnisotropicBarriers
