import MatrixDiscrepancyContinuityOfLargestRealRoot
import Mathlib.Algebra.Polynomial.Reverse

open Filter Polynomial
open scoped Topology

namespace AnisotropicBarriers

/-- Fixed-degree coefficient reversal preserves real-rootedness, including
zero roots introduced by missing high coefficients. -/
theorem reflect_splits_real (p : ℝ[X]) (d : ℕ) (hp : p.Splits)
    (hd : p.natDegree ≤ d) : (p.reflect d).Splits := by
  by_cases hp0 : p = 0
  · simp [hp0, Polynomial.Splits.zero]
  let j := Complex.ofRealHom
  apply Polynomial.Splits.of_splits_map j (IsAlgClosed.splits _)
  intro z hz
  by_cases hz0 : z = 0
  · rw [hz0]
    exact ⟨0, map_zero j⟩
  have hreflect0 : p.reflect d ≠ 0 := by simpa using hp0
  have hmap0 : (p.reflect d).map j ≠ 0 := by
    exact Polynomial.map_ne_zero hreflect0
  have hroot : eval₂ j z (p.reflect d) = 0 := by
    rw [← Polynomial.eval_map]
    exact (Polynomial.mem_roots hmap0).mp hz
  letI : Invertible z⁻¹ := invertibleOfNonzero (inv_ne_zero hz0)
  have hroot' : eval₂ j z⁻¹ p = 0 := by
    apply (eval₂_reflect_eq_zero_iff j z⁻¹ d p hd).mp
    simpa [invOf_eq_inv] using hroot
  have hmapp : p.map j ≠ 0 := Polynomial.map_ne_zero hp0
  have hmem : z⁻¹ ∈ (p.map j).roots := by
    apply (Polynomial.mem_roots hmapp).mpr
    simpa [Polynomial.eval_map] using hroot'
  rw [hp.roots_map_of_injective (i := j) Complex.ofReal_injective] at hmem
  obtain ⟨x, hx, hxz⟩ := Multiset.mem_map.mp hmem
  apply RingHom.mem_range.mpr
  refine ⟨x⁻¹, ?_⟩
  have := congrArg Inv.inv hxz
  simpa [j] using this

/-- Translating a bounded-degree polynomial is coefficientwise continuous. -/
theorem coeff_translate_tendsto {ι : Type*} {l : Filter ι}
    {p : ι → ℝ[X]} {q : ℝ[X]} {d : ℕ} (t : ℝ)
    (hp : ∀ i, (p i).natDegree ≤ d) (hq : q.natDegree ≤ d)
    (hc : ∀ k, Tendsto (fun i => (p i).coeff k) l (𝓝 (q.coeff k))) (k : ℕ) :
    Tendsto (fun i => ((p i).comp (X + C t)).coeff k) l
      (𝓝 ((q.comp (X + C t)).coeff k)) := by
  have hexp (r : ℝ[X]) (hr : r.natDegree ≤ d) :
      (r.comp (X + C t)).coeff k =
        ∑ j ∈ Finset.range (d+1), r.coeff j * ((X + C t) ^ j).coeff k := by
    conv_lhs => rw [r.as_sum_range_C_mul_X_pow' (Nat.lt_succ_of_le hr)]
    simp [Polynomial.sum_comp]
  simp_rw [hexp _ (hp _), hexp _ hq]
  exact tendsto_finsetSum _ (fun j _ => (hc j).mul_const _)

/-- Fixed-degree reversal normalized by the constant coefficient. -/
noncomputable def normalizeReflect (d : ℕ) (p : ℝ[X]) : ℝ[X] :=
  C ((p.coeff 0)⁻¹) * p.reflect d

theorem normalizeReflect_spec (p : ℝ[X]) (d : ℕ)
    (hd : p.natDegree ≤ d) (h0 : p.coeff 0 ≠ 0) :
    (normalizeReflect d p).natDegree = d ∧ (normalizeReflect d p).Monic := by
  have hcoeff : (p.reflect d).coeff d = p.coeff 0 := by
    simp [coeff_reflect, revAt_le]
  have hdeg : (p.reflect d).natDegree = d := by
    apply natDegree_eq_of_le_of_coeff_ne_zero
    · exact (natDegree_reflect_le (N := d) (p := p)).trans (by simp [hd])
    · rw [hcoeff]; exact h0
  have hn : (normalizeReflect d p).natDegree = d := by
    rw [normalizeReflect, natDegree_C_mul (inv_ne_zero h0), hdeg]
  refine ⟨hn, ?_⟩
  rw [Monic.def, Polynomial.leadingCoeff, hn, normalizeReflect, coeff_C_mul, hcoeff]
  exact inv_mul_cancel₀ h0

theorem normalizeReflect_splits (p : ℝ[X]) (d : ℕ) (hd : p.natDegree ≤ d)
    (hp : p.Splits) : (normalizeReflect d p).Splits :=
  (reflect_splits_real p d hp hd).C_mul _

/-- Closure with a nonzero constant coefficient, by normalized reversal. -/
theorem splits_limit_of_constant_ne_zero {ι : Type*} {l : Filter ι} [NeBot l]
    {p : ι → ℝ[X]} {q : ℝ[X]} {d : ℕ}
    (hd : 0 < d) (hpdeg : ∀ i, (p i).natDegree ≤ d) (hqdeg : q.natDegree ≤ d)
    (hpsplit : ∀ i, (p i).Splits) (hq0 : q.coeff 0 ≠ 0)
    (hc : ∀ k, Tendsto (fun i => (p i).coeff k) l (𝓝 (q.coeff k))) : q.Splits := by
  classical
  let Q := normalizeReflect d q
  let P : ι → ℝ[X] := fun i => if (p i).coeff 0 = 0 then X ^ d else normalizeReflect d (p i)
  have hqspec := normalizeReflect_spec q d hqdeg hq0
  have hPspec (i : ι) : (P i).natDegree = d ∧ (P i).Monic ∧ (P i).Splits := by
    dsimp [P]
    split_ifs with h
    · exact ⟨by simp, monic_X_pow d, Splits.X_pow d⟩
    · exact ⟨(normalizeReflect_spec (p i) d (hpdeg i) h).1,
        (normalizeReflect_spec (p i) d (hpdeg i) h).2,
        normalizeReflect_splits (p i) d (hpdeg i) (hpsplit i)⟩
  have hcoeff : ∀ k, Tendsto (fun i => (P i).coeff k) l (𝓝 (Q.coeff k)) := by
    intro k
    have hnorm : Tendsto (fun i => (normalizeReflect d (p i)).coeff k) l
        (𝓝 ((normalizeReflect d q).coeff k)) := by
      simpa [normalizeReflect, coeff_C_mul, coeff_reflect] using
        ((hc 0).inv₀ hq0).mul (hc (revAt d k))
    apply hnorm.congr'
    filter_upwards [(hc 0).eventually_ne hq0] with i hi
    simp [P, hi]
  have hQsplit : Q.Splits := (rootOrderContinuity hd
    (fun i => (hPspec i).2.1) hqspec.2 (fun i => (hPspec i).1) hqspec.1
    (fun i => (hPspec i).2.2) hcoeff).1
  have hreflect : (q.reflect d).Splits := by
    have h := hQsplit.C_mul (q.coeff 0)
    simpa [Q, normalizeReflect, ← mul_assoc, ← C_mul, hq0] using h
  have hbound : (q.reflect d).natDegree ≤ d :=
    (natDegree_reflect_le (N := d) (p := q)).trans (by simp [hqdeg])
  simpa using reflect_splits_real (q.reflect d) d hreflect hbound
  
/-- Real-rootedness is closed under bounded-degree coefficient limits even when
the limit loses degree. The inputs may include zero polynomials. -/
theorem realRootedClosedUnderDegreeDrop {ι : Type*} {l : Filter ι} [NeBot l]
    {p : ι → ℝ[X]} {q : ℝ[X]} {d : ℕ}
    (hpdeg : ∀ i, (p i).natDegree ≤ d) (hpsplit : ∀ i, (p i).Splits)
    (hq0 : q ≠ 0)
    (hc : ∀ k, Tendsto (fun i => (p i).coeff k) l (𝓝 (q.coeff k))) : q.Splits := by
  have hqdeg : q.natDegree ≤ d := by
    apply natDegree_le_iff_coeff_eq_zero.mpr
    intro k hk
    apply tendsto_nhds_unique (hc k)
    apply tendsto_const_nhds.congr'
    filter_upwards with i
    symm
    exact coeff_eq_zero_of_natDegree_lt (lt_of_le_of_lt (hpdeg i) hk)
  by_cases hd : d = 0
  · have hqdeg0 : q.natDegree = 0 := by omega
    rw [eq_C_of_natDegree_eq_zero hqdeg0]
    exact Splits.C _
  have hdpos : 0 < d := Nat.pos_of_ne_zero hd
  obtain ⟨t, ht⟩ := (finite_setOfPred_isRoot hq0).exists_notMem
  have hzero : (q.comp (X + C t)).coeff 0 ≠ 0 := by
    simpa [coeff_zero_eq_eval_zero, eval_comp] using ht
  have hpd (i : ι) : ((p i).comp (X + C t)).natDegree ≤ d := by
    simpa [natDegree_comp, natDegree_X_add_C] using hpdeg i
  have hqd : (q.comp (X + C t)).natDegree ≤ d := by
    simpa [natDegree_comp, natDegree_X_add_C] using hqdeg
  have hsplit : (q.comp (X + C t)).Splits :=
    splits_limit_of_constant_ne_zero hdpos hpd hqd (fun i => (hpsplit i).comp_X_add_C t)
      hzero (coeff_translate_tendsto t hpdeg hqdeg hc)
  exact (splits_iff_comp_splits_of_natDegree_eq_one (natDegree_X_add_C t)).mpr hsplit

/-- A concrete family includes a zero polynomial, and its degree-one members
converge coefficientwise to a nonzero constant. -/
example : ∃ p : ℝ → ℝ[X], p 2 = 0 ∧ (p 1).natDegree = 1 ∧
    ∀ᶠ t in 𝓝 (0 : ℝ), p t ≠ 0 ∧
    (∀ k, Tendsto (fun t => (p t).coeff k) (𝓝 0) (𝓝 ((1 : ℝ[X]).coeff k))) ∧
    (1 : ℝ[X]).Splits := by
  classical
  let p : ℝ → ℝ[X] := fun t => if t = 2 then 0 else C t * X + 1
  have hdeg : ∀ t, (p t).natDegree ≤ 1 := by
    intro t
    dsimp [p]
    split_ifs
    · simp
    · calc
        (C t * X + 1 : ℝ[X]).natDegree ≤ max (C t * X : ℝ[X]).natDegree (1 : ℝ[X]).natDegree := natDegree_add_le _ _
        _ ≤ 1 := by simp only [natDegree_one, max_le_iff]; exact ⟨(natDegree_C_mul_le t X).trans_eq (by simp), by decide⟩
  have hs : ∀ t, (p t).Splits := by
    intro t
    by_cases h : (p t).natDegree = 0
    · rw [eq_C_of_natDegree_eq_zero h]; exact Splits.C _
    · apply Splits.of_natDegree_eq_one
      have := hdeg t
      omega
  have hc (k : ℕ) : Tendsto (fun t => (p t).coeff k) (𝓝 0) (𝓝 ((1 : ℝ[X]).coeff k)) := by
    have ht : ∀ᶠ t in 𝓝 (0 : ℝ), t ≠ 2 := eventually_ne_nhds (by norm_num)
    have hlim : Tendsto (fun t : ℝ => (C t * X + 1 : ℝ[X]).coeff k)
        (𝓝 0) (𝓝 ((1 : ℝ[X]).coeff k)) := by
      simpa [coeff_add, coeff_C_mul] using
        ((tendsto_id : Tendsto (fun t : ℝ => t) (𝓝 0) (𝓝 0)).mul_const ((X : ℝ[X]).coeff k)).add_const ((1 : ℝ[X]).coeff k)
    apply hlim.congr'
    filter_upwards [ht] with t ht'
    simp [p, ht']
  have hclosure := realRootedClosedUnderDegreeDrop hdeg hs (one_ne_zero : (1 : ℝ[X]) ≠ 0) hc
  refine ⟨p, by simp [p], ?_, ?_⟩
  · simp [p]
  · have he : ∀ᶠ t in 𝓝 (0 : ℝ), t ≠ 2 := eventually_ne_nhds (by norm_num)
    filter_upwards [he] with t ht
    refine ⟨?_, hc, hclosure⟩
    intro h
    have h0 := congrArg (fun r : ℝ[X] => r.coeff 0) h
    simpa [p, ht, coeff_add, coeff_C_mul_X] using h0

end AnisotropicBarriers
