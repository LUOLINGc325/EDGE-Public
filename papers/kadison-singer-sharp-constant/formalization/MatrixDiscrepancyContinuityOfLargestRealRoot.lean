import Mathlib.Algebra.Polynomial.Eval.Degree
import Mathlib.Analysis.Polynomial.CauchyBound
import Mathlib.Analysis.SpecialFunctions.Pow.Continuity
import Mathlib.Analysis.Complex.Polynomial.Basic
import Mathlib.Analysis.Normed.Field.Approximation

namespace AnisotropicBarriers

open Filter Polynomial
open scoped Topology

/-- Evaluation is jointly continuous along coefficientwise convergent families of
polynomials whose degrees have a common bound. -/
theorem boundedDegree_eval_tendsto {K : Type*} [NormedField K] {ι : Type*} {l : Filter ι}
    {p : ι → K[X]} {q : K[X]} {x : ι → K} {a : K} {d : ℕ}
    (hp : ∀ i, (p i).natDegree ≤ d) (hq : q.natDegree ≤ d)
    (hc : ∀ k, Tendsto (fun i => (p i).coeff k) l (𝓝 (q.coeff k)))
    (hx : Tendsto x l (𝓝 a)) :
    Tendsto (fun i => (p i).eval (x i)) l (𝓝 (q.eval a)) := by
  have hsum : Tendsto
      (fun i => ∑ k ∈ Finset.range (d + 1), (p i).coeff k * x i ^ k) l
      (𝓝 (∑ k ∈ Finset.range (d + 1), q.coeff k * a ^ k)) := by
    exact tendsto_finsetSum _ (fun k _ => (hc k).mul (hx.pow k))
  simpa only [← Polynomial.eval_eq_sum_range' (Nat.lt_succ_of_le hq) a,
    ← Polynomial.eval_eq_sum_range' (Nat.lt_succ_of_le (hp _))] using hsum

/-- A limit of roots is a root of the coefficientwise limit. -/
theorem boundedDegree_isRoot_of_tendsto {K : Type*} [NormedField K] {ι : Type*} {l : Filter ι} [NeBot l]
    {p : ι → K[X]} {q : K[X]} {x : ι → K} {a : K} {d : ℕ}
    (hp : ∀ i, (p i).natDegree ≤ d) (hq : q.natDegree ≤ d)
    (hc : ∀ k, Tendsto (fun i => (p i).coeff k) l (𝓝 (q.coeff k)))
    (hx : Tendsto x l (𝓝 a))
    (hr : ∀ᶠ i in l, (p i).eval (x i) = 0) : q.eval a = 0 := by
  apply tendsto_nhds_unique (boundedDegree_eval_tendsto hp hq hc hx)
  exact tendsto_const_nhds.congr' (hr.mono fun _ h => h.symm)

/-- A uniform coefficient bound gives a uniform root bound for monic polynomials. -/
theorem monic_root_bound {K : Type*} [NormedField K] {p : K[X]}
    (hm : p.Monic) {M : NNReal} (hM : ∀ k < p.natDegree, ‖p.coeff k‖₊ ≤ M)
    {a : K} (ha : p.IsRoot a) : ‖a‖₊ < M + 1 := by
  have hc : p.cauchyBound ≤ M + 1 := by
    simp only [Polynomial.cauchyBound, hm.leadingCoeff, nnnorm_one, div_one]
    gcongr
    apply Finset.sup_le
    intro k hk
    exact hM k (Finset.mem_range.mp hk)
  exact lt_of_lt_of_le (ha.norm_lt_cauchyBound hm.ne_zero) hc

/-- Every root of a monic polynomial is approximated by a root of any
sufficiently coefficient-close split monic polynomial of the same degree. -/
theorem nearby_root_of_coefficient_closeness
    {K : Type*} [NormedField K] {f : K[X]} {a : K} (ha : f.eval a = 0)
    (hf : f.Monic) (hd : 0 < f.natDegree) {δ : ℝ} (hδ : 0 < δ) :
    ∃ ε > 0, ∀ g : K[X], g.Monic → g.natDegree = f.natDegree →
      (∀ k, ‖g.coeff k - f.coeff k‖ < ε) → g.Splits →
      ∃ b ∈ g.roots, ‖a - b‖ < δ := by
  have hp : 0 < (f.natDegree : ℝ)⁻¹ := inv_pos.mpr (by exact_mod_cast hd)
  let B : ℝ → ℝ := fun t => ((f.natDegree + 1) * t) ^ (f.natDegree : ℝ)⁻¹ * max ‖a‖ 1
  have hcont : ContinuousAt B 0 := by
    dsimp [B]
    have hbase : ContinuousAt (fun t : ℝ => (f.natDegree + 1) * t) 0 := by fun_prop
    have hpow : ContinuousAt (fun t : ℝ => ((f.natDegree + 1) * t) ^
        (f.natDegree : ℝ)⁻¹) 0 := by
      simpa [ContinuousAt] using hbase.tendsto.rpow_const (p := (f.natDegree : ℝ)⁻¹) (Or.inr hp.le)
    exact hpow.mul_const _
  have hB : B 0 = 0 := by simp [B, Real.zero_rpow hp.ne']
  have hev : ∀ᶠ t in 𝓝 (0 : ℝ), B t < δ := by
    exact hcont.tendsto.eventually (by simpa [hB] using (gt_mem_nhds hδ))
  obtain ⟨r, hr, hball⟩ := Metric.eventually_nhds_iff.mp hev
  refine ⟨r / 2, by positivity, ?_⟩
  intro g hgm hdeg hcoeff hg
  obtain ⟨b, hb, hab⟩ := exists_roots_norm_sub_lt_of_norm_coeff_sub_lt
    (by positivity : 0 < r / 2) ha hf hgm hdeg hcoeff hg
  refine ⟨b, hb, lt_trans hab ?_⟩
  apply hball
  rw [Real.dist_eq, sub_zero, abs_of_pos (by positivity : 0 < r / 2)]
  linarith

/-- For uniformly bounded degrees, pointwise coefficient convergence is uniform
in the coefficient index. -/
theorem boundedDegree_coeff_uniform {K : Type*} [NormedField K]
    {ι : Type*} {l : Filter ι} {p : ι → K[X]} {q : K[X]} {d : ℕ}
    (hp : ∀ i, (p i).natDegree ≤ d) (hq : q.natDegree ≤ d)
    (hc : ∀ k, Tendsto (fun i => (p i).coeff k) l (𝓝 (q.coeff k)))
    {ε : ℝ} (hε : 0 < ε) :
    ∀ᶠ i in l, ∀ k, ‖(p i).coeff k - q.coeff k‖ < ε := by
  have hfin : ∀ᶠ i in l, ∀ k ∈ Finset.range (d + 1),
      ‖(p i).coeff k - q.coeff k‖ < ε := by
    apply (Finset.eventually_all _).2
    intro k hk
    simpa only [dist_eq_norm] using (Metric.tendsto_nhds.mp (hc k) ε hε)
  filter_upwards [hfin] with i hi k
  by_cases hk : k < d + 1
  · exact hi k (Finset.mem_range.mpr hk)
  · have hpi := hp i
    have hpk : (p i).coeff k = 0 := coeff_eq_zero_of_natDegree_lt (by omega)
    have hqk : q.coeff k = 0 := coeff_eq_zero_of_natDegree_lt (by omega)
    simpa [hpk, hqk] using hε

/-- The fixed-degree coefficientwise limit of monic real-split polynomials splits. -/
theorem monic_splits_of_coeff_tendsto {ι : Type*} {l : Filter ι} [NeBot l]
    {p : ι → ℝ[X]} {q : ℝ[X]} {d : ℕ} (hd : 0 < d)
    (hpmon : ∀ i, (p i).Monic) (hqmon : q.Monic)
    (hpdeg : ∀ i, (p i).natDegree = d) (hqdeg : q.natDegree = d)
    (hpsplit : ∀ i, (p i).Splits)
    (hc : ∀ k, Tendsto (fun i => (p i).coeff k) l (𝓝 (q.coeff k))) : q.Splits := by
  let j := Complex.ofRealHom
  let P : ι → ℂ[X] := fun i => (p i).map j
  let Q : ℂ[X] := q.map j
  have hQmon : Q.Monic := hqmon.map j
  have hQdeg : Q.natDegree = d := by simpa [Q] using hqdeg
  have hPdeg : ∀ i, (P i).natDegree = d := by
    intro i
    simpa [P] using hpdeg i
  have hPmon : ∀ i, (P i).Monic := fun i => (hpmon i).map j
  have hPsplit : ∀ i, (P i).Splits := fun i => (hpsplit i).map j
  have hcc : ∀ k, Tendsto (fun i => (P i).coeff k) l (𝓝 (Q.coeff k)) := by
    intro k
    simpa [P, Q, j, Polynomial.coeff_map, Function.comp_def] using
      (Complex.continuous_ofReal.tendsto (q.coeff k)).comp (hc k)
  have hQsplit : Q.Splits := IsAlgClosed.splits Q
  apply Polynomial.Splits.of_splits_map j hQsplit
  intro a ha
  have hroot : Q.eval a = 0 := (Polynomial.mem_roots hQmon.ne_zero).mp ha
  have him : a.im = 0 := by
    by_contra hne
    have hδ : 0 < |a.im| := abs_pos.mpr hne
    obtain ⟨ε, hε, hnear⟩ := nearby_root_of_coefficient_closeness hroot hQmon
      (by rw [hQdeg]; exact hd) hδ
    have hev := boundedDegree_coeff_uniform (d := d) (fun i => (hPdeg i).le)
      hQdeg.le hcc hε
    obtain ⟨i, hi⟩ := hev.exists
    obtain ⟨b, hb, hab⟩ := hnear (P i) (hPmon i) (by rw [hPdeg i, hQdeg]) hi (hPsplit i)
    have hmap : (P i).roots = ((p i).roots.map j) := by
      exact (hpsplit i).roots_map_of_injective (i := j) Complex.ofReal_injective
    have hb' : b ∈ ((p i).roots.map j) := by rw [← hmap]; exact hb
    obtain ⟨x, hx, rfl⟩ := Multiset.mem_map.mp hb'
    have hbound := Complex.abs_im_le_norm (a - (x : ℂ))
    simp only [Complex.sub_im, Complex.ofReal_im, sub_zero] at hbound
    exact (not_lt_of_ge hbound) hab
  apply RingHom.mem_range.mpr
  refine ⟨a.re, ?_⟩
  apply Complex.ext <;> simp [j, him]

/-- A coefficientwise convergent monic family of bounded degree has an
uniform eventual bound on the norms of all its roots. -/
theorem eventually_monic_roots_bounded {ι : Type*} {l : Filter ι}
    {p : ι → ℝ[X]} {q : ℝ[X]} {d : ℕ}
    (hpmon : ∀ i, (p i).Monic) (hpdeg : ∀ i, (p i).natDegree ≤ d)
    (hqdeg : q.natDegree ≤ d)
    (hc : ∀ k, Tendsto (fun i => (p i).coeff k) l (𝓝 (q.coeff k))) :
    ∃ M : NNReal, ∀ᶠ i in l, ∀ x, (p i).IsRoot x → ‖x‖₊ < M := by
  let C : NNReal := (Finset.range (d+1)).sup (fun k => ‖q.coeff k‖₊)
  refine ⟨C + 2, ?_⟩
  have hev := boundedDegree_coeff_uniform hpdeg hqdeg hc (show (0 : ℝ) < 1 by norm_num)
  filter_upwards [hev] with i hi x hx
  have hcoeff : ∀ k < (p i).natDegree, ‖(p i).coeff k‖₊ ≤ C + 1 := by
    intro k hk
    have hk' : k ∈ Finset.range (d + 1) := Finset.mem_range.mpr (by have := hpdeg i; omega)
    have hq : ‖q.coeff k‖₊ ≤ C := by
      exact Finset.le_sup (f := fun k => ‖q.coeff k‖₊) hk'
    have he : ‖(p i).coeff k - q.coeff k‖₊ < 1 := by
      exact_mod_cast (hi k)
    have ht : ‖(p i).coeff k‖₊ ≤ ‖(p i).coeff k - q.coeff k‖₊ + ‖q.coeff k‖₊ := by
      simpa using nnnorm_add_le ((p i).coeff k - q.coeff k) (q.coeff k)
    calc
      ‖(p i).coeff k‖₊ ≤ _ := ht
      _ ≤ 1 + C := add_le_add he.le hq
      _ = C + 1 := add_comm _ _
  have h := monic_root_bound (hpmon i) hcoeff hx
  simpa [add_assoc, show (1 : NNReal) + 1 = 2 by norm_num] using h

/-- For fixed degree and a bound on the initial root, one coefficient tolerance
works simultaneously for all monic polynomials. -/
theorem uniform_nearby_root {K : Type*} [NormedField K] {d : ℕ} (hd : 0 < d)
    {M δ : ℝ} (_hM : 0 ≤ M) (hδ : 0 < δ) :
    ∃ ε > 0, ∀ (f g : K[X]) (a : K), f.Monic → g.Monic →
      f.natDegree = d → g.natDegree = d → f.eval a = 0 → ‖a‖ ≤ M →
      (∀ k, ‖g.coeff k - f.coeff k‖ < ε) → g.Splits →
      ∃ b ∈ g.roots, ‖a - b‖ < δ := by
  have hp : 0 < (d : ℝ)⁻¹ := inv_pos.mpr (by exact_mod_cast hd)
  let B : ℝ → ℝ := fun t => ((d + 1) * t) ^ (d : ℝ)⁻¹ * max M 1
  have hcont : ContinuousAt B 0 := by
    dsimp [B]
    have hbase : ContinuousAt (fun t : ℝ => (d + 1) * t) 0 := by fun_prop
    have hpow : ContinuousAt (fun t : ℝ => ((d + 1) * t) ^ (d : ℝ)⁻¹) 0 := by
      simpa [ContinuousAt] using hbase.tendsto.rpow_const (p := (d : ℝ)⁻¹) (Or.inr hp.le)
    exact hpow.mul_const _
  have hB : B 0 = 0 := by simp [B, Real.zero_rpow hp.ne']
  have hev : ∀ᶠ t in 𝓝 (0 : ℝ), B t < δ :=
    hcont.tendsto.eventually (by simpa [hB] using (gt_mem_nhds hδ))
  obtain ⟨r, hr, hball⟩ := Metric.eventually_nhds_iff.mp hev
  refine ⟨r / 2, by positivity, ?_⟩
  intro f g a hf hg hfd hgd ha ham hc hs
  obtain ⟨b, hb, hab⟩ := exists_roots_norm_sub_lt_of_norm_coeff_sub_lt
    (by positivity : 0 < r / 2) ha hf hg (hgd.trans hfd.symm) hc hs
  have hle : ((f.natDegree + 1) * (r / 2)) ^ (f.natDegree : ℝ)⁻¹ * max ‖a‖ 1 ≤ B (r / 2) := by
    rw [hfd]
    exact mul_le_mul_of_nonneg_left (max_le_max_right 1 ham) (by positivity)
  have hδ' : B (r / 2) < δ := by
    apply hball
    rw [Real.dist_eq, sub_zero, abs_of_pos (by positivity : 0 < r / 2)]
    linarith
  exact ⟨b, hb, lt_trans (hab.trans_le hle) hδ'⟩

/-- The largest real root; its specified behavior is used only for nonconstant
split monic polynomials. -/
noncomputable def largestRealRoot (p : ℝ[X]) : ℝ := sSup {x : ℝ | p.IsRoot x}

/-- A split polynomial of positive degree has a greatest real root. -/
theorem largestRealRoot_spec {p : ℝ[X]} (hm : p.Monic) (hs : p.Splits)
    (hd : 0 < p.natDegree) :
    p.IsRoot (largestRealRoot p) ∧ ∀ x, p.IsRoot x → x ≤ largestRealRoot p := by
  classical
  have hne : p.roots ≠ 0 := Multiset.card_pos.mp (by rw [← hs.natDegree_eq_card_roots]; exact hd)
  have hf : p.roots.toFinset.Nonempty := Multiset.toFinset_nonempty.mpr hne
  let m := p.roots.toFinset.max' hf
  have hmroot : p.IsRoot m := (mem_roots hm.ne_zero).mp (Multiset.mem_toFinset.mp (Finset.max'_mem _ _))
  have hmax : ∀ x, p.IsRoot x → x ≤ m := by
    intro x hx
    exact Finset.le_max' _ _ (Multiset.mem_toFinset.mpr ((mem_roots hm.ne_zero).mpr hx))
  have hgreat : IsGreatest {x : ℝ | p.IsRoot x} m := ⟨hmroot, hmax⟩
  have heq : largestRealRoot p = m := hgreat.csSup_eq
  rw [heq]
  exact ⟨hmroot, hmax⟩

/-- For fixed positive degree, monic real-rooted polynomials remain real-rooted
under coefficientwise limits, and their largest roots converge. -/
theorem rootOrderContinuity {ι : Type*} {l : Filter ι} [NeBot l]
    {p : ι → ℝ[X]} {q : ℝ[X]} {d : ℕ} (hd : 0 < d)
    (hpmon : ∀ i, (p i).Monic) (hqmon : q.Monic)
    (hpdeg : ∀ i, (p i).natDegree = d) (hqdeg : q.natDegree = d)
    (hpsplit : ∀ i, (p i).Splits)
    (hc : ∀ k, Tendsto (fun i => (p i).coeff k) l (𝓝 (q.coeff k))) :
    q.Splits ∧ Tendsto (fun i => largestRealRoot (p i)) l (𝓝 (largestRealRoot q)) := by
  have hqsplit := monic_splits_of_coeff_tendsto hd hpmon hqmon hpdeg hqdeg hpsplit hc
  refine ⟨hqsplit, ?_⟩
  have hqspec := largestRealRoot_spec hqmon hqsplit (by rw [hqdeg]; exact hd)
  have hpspec : ∀ i, (p i).IsRoot (largestRealRoot (p i)) ∧
      ∀ x, (p i).IsRoot x → x ≤ largestRealRoot (p i) := fun i =>
    largestRealRoot_spec (hpmon i) (hpsplit i) (by rw [hpdeg i]; exact hd)
  obtain ⟨M, hbound⟩ := eventually_monic_roots_bounded hpmon
    (fun i => (hpdeg i).le) hqdeg.le hc
  apply Metric.tendsto_nhds.mpr
  intro δ hδ
  obtain ⟨ε₁, hε₁, hnear₁⟩ := nearby_root_of_coefficient_closeness hqspec.1 hqmon
    (by rw [hqdeg]; exact hd) hδ
  obtain ⟨ε₂, hε₂, hnear₂⟩ := uniform_nearby_root (K := ℝ) hd
    (M := (M : ℝ)) (δ := δ) (by positivity) hδ
  have hc₁ := boundedDegree_coeff_uniform (fun i => (hpdeg i).le) hqdeg.le hc hε₁
  have hc₂ := boundedDegree_coeff_uniform (fun i => (hpdeg i).le) hqdeg.le hc hε₂
  filter_upwards [hc₁, hc₂, hbound] with i hi₁ hi₂ hiM
  obtain ⟨b, hb, hbclose⟩ := hnear₁ (p i) (hpmon i)
    (by rw [hpdeg i, hqdeg]) hi₁ (hpsplit i)
  have hbroot : (p i).IsRoot b := (mem_roots (hpmon i).ne_zero).mp hb
  have hbelow := (hpspec i).2 b hbroot
  have hnearbound : ‖largestRealRoot (p i)‖ ≤ (M : ℝ) := by
    have h := hiM _ (hpspec i).1
    exact le_of_lt (by exact_mod_cast h)
  have hreverse : ∀ k, ‖q.coeff k - (p i).coeff k‖ < ε₂ := by
    intro k
    rw [norm_sub_rev]
    exact hi₂ k
  obtain ⟨c, hcroot, hcclose⟩ := hnear₂ (p i) q (largestRealRoot (p i))
    (hpmon i) hqmon (hpdeg i) hqdeg (hpspec i).1 hnearbound hreverse hqsplit
  have habove := hqspec.2 c ((mem_roots hqmon.ne_zero).mp hcroot)
  rw [Real.dist_eq]
  apply abs_sub_lt_iff.mpr
  have h₁ := abs_sub_lt_iff.mp (by simpa [Real.norm_eq_abs] using hbclose)
  have h₂ := abs_sub_lt_iff.mp (by simpa [Real.norm_eq_abs] using hcclose)
  constructor <;> linarith [h₁.1, h₁.2, h₂.1, h₂.2]

/-- A degree-one instance witnesses that the hypotheses are inhabited. -/
example : (X : ℝ[X]).Splits ∧
    Tendsto (fun _ : ℕ => largestRealRoot (X : ℝ[X])) atTop
      (𝓝 (largestRealRoot (X : ℝ[X]))) := by
  apply rootOrderContinuity (d := 1) (by decide)
  · intro i; exact monic_X
  · exact monic_X
  · intro i; simp
  · simp
  · intro i; exact Splits.X
  · intro k; exact tendsto_const_nhds

/-- The theorem applies when both roots coincide, with multiplicity two. -/
example : ((X : ℝ[X]) ^ 2).roots = 2 • ({0} : Multiset ℝ) ∧
    ((X : ℝ[X]) ^ 2).Splits ∧
    Tendsto (fun _ : ℕ => largestRealRoot ((X : ℝ[X]) ^ 2)) atTop
      (𝓝 (largestRealRoot ((X : ℝ[X]) ^ 2))) := by
  refine ⟨roots_X_pow 2, ?_⟩
  apply rootOrderContinuity (d := 2) (by decide)
  · intro i; exact monic_X_pow 2
  · exact monic_X_pow 2
  · intro i; simp
  · simp
  · intro i; exact Splits.X_pow 2
  · intro k; exact tendsto_const_nhds

/-- The two roots of `X * (X - C t)` merge as `t → 0`. -/
example : Tendsto (fun t : ℝ => largestRealRoot (X * (X - C t))) (𝓝 0)
    (𝓝 (largestRealRoot ((X : ℝ[X]) ^ 2))) := by
  let p : ℝ → ℝ[X] := fun t => X * (X - C t)
  have hc (k : ℕ) : Tendsto (fun t : ℝ => (p t).coeff k) (𝓝 0)
      (𝓝 (((X : ℝ[X]) ^ 2).coeff k)) := by
    have h : ∀ t : ℝ, p t = X ^ 2 - C t * X := by
      intro t
      dsimp [p]
      ring
    simp_rw [h, coeff_sub]
    cases k with
    | zero => simp
    | succ k =>
      simp only [coeff_mul_X]
      cases k with
      | zero => simpa using ((tendsto_id : Tendsto (fun t : ℝ => t) (𝓝 0) (𝓝 0)).neg)
      | succ k => simp
  have h := rootOrderContinuity (ι := ℝ) (l := 𝓝 0) (p := p)
    (q := X ^ 2) (d := 2) (by decide)
    (fun t => monic_X.mul (monic_X_sub_C t)) (monic_X_pow 2)
    (by
      intro t
      change (X * (X - C t) : ℝ[X]).natDegree = 2
      rw [monic_X.natDegree_mul (monic_X_sub_C t)]
      simp)
    (by simp) (fun t => Splits.X.mul (Splits.X_sub_C t)) hc
  exact h.2

end AnisotropicBarriers
