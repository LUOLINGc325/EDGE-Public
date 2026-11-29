import MatrixDiscrepancyContinuityOfLargestRealRoot
import MatrixDiscrepancyFiniteOriginalSupportLawInterface
import Mathlib.Algebra.Polynomial.Degree.IsMonicOfDegree
import Mathlib.Algebra.Polynomial.Splits

open scoped BigOperators
open Polynomial Filter
namespace AnisotropicBarriers
noncomputable section

/-- A monic split polynomial is positive to the right of its largest root. -/
theorem rootDescent_eval_pos {p : ℝ[X]} (hm : p.Monic) (hs : p.Splits)
    (hd : 0 < p.natDegree) {x : ℝ} (hx : largestRealRoot p < x) : 0 < p.eval x := by
  rw [hs.eval_eq_prod_roots_of_monic hm]
  apply Multiset.prod_pos
  intro y hy
  obtain ⟨r, hr, rfl⟩ := Multiset.mem_map.mp hy
  have hroot : p.IsRoot r := (mem_roots hm.ne_zero).mp hr
  have hle := (largestRealRoot_spec hm hs hd).2 r hroot
  linarith


/-- A positive-degree split monic segment has continuous largest root. -/
theorem rootDescent_segment_continuous (p q : ℝ[X]) (d : ℕ) (hd : 0 < d)
    (hmon : ∀ t ∈ Set.Icc (0 : ℝ) 1, ((1-t) • p + t • q).Monic)
    (hdeg : ∀ t ∈ Set.Icc (0 : ℝ) 1, ((1-t) • p + t • q).natDegree = d)
    (hsplit : ∀ t ∈ Set.Icc (0 : ℝ) 1, ((1-t) • p + t • q).Splits) :
    ContinuousOn (fun t : ℝ => largestRealRoot ((1-t) • p + t • q)) (Set.Icc 0 1) := by
  rw [continuousOn_iff_continuous_restrict]
  apply continuous_iff_continuousAt.mpr
  intro t
  have h := rootOrderContinuity (ι := Set.Icc (0 : ℝ) 1) (l := nhds t) (d := d) hd
    (fun u => hmon u u.property) (hmon t t.property)
    (fun u => hdeg u u.property) (hdeg t t.property)
    (fun u => hsplit u u.property) (by
      intro k
      change Tendsto (fun u : Set.Icc (0 : ℝ) 1 =>
        (1-(u : ℝ)) * p.coeff k + (u : ℝ) * q.coeff k) _ _
      exact ((continuous_const.sub continuous_subtype_val).mul continuous_const |>.add
        (continuous_subtype_val.mul continuous_const)).continuousAt.tendsto)
  exact h.2


/-- When a segment crosses a root level to the right of the parent, the
child has negative value there, regardless of multiplicities. -/
theorem rootDescent_segment_negative (p q : ℝ[X]) (d : ℕ) (hd : 0 < d)
    (hmon : ∀ t ∈ Set.Icc (0 : ℝ) 1, ((1-t) • p + t • q).Monic)
    (hdeg : ∀ t ∈ Set.Icc (0 : ℝ) 1, ((1-t) • p + t • q).natDegree = d)
    (hsplit : ∀ t ∈ Set.Icc (0 : ℝ) 1, ((1-t) • p + t • q).Splits)
    (x : ℝ) (hp : largestRealRoot p < x) (hq : x < largestRealRoot q) :
    p.eval x > 0 ∧ q.eval x < 0 := by
  have hcont := rootDescent_segment_continuous p q d hd hmon hdeg hsplit
  let f : ℝ → ℝ := fun t => largestRealRoot ((1-t) • p + t • q)
  have h0 : f 0 = largestRealRoot p := by simp [f]
  have h1 : f 1 = largestRealRoot q := by simp [f]
  have hx : x ∈ Set.Icc (f 0) (f 1) := by rw [h0, h1]; exact ⟨hp.le, hq.le⟩
  obtain ⟨t, ht, he⟩ := intermediate_value_Icc (show (0:ℝ) ≤ 1 by norm_num) hcont hx
  have ht0 : 0 < t := by
    have : t ≠ 0 := by intro h; subst t; change f 0 = x at he; rw [h0] at he; linarith
    exact lt_of_le_of_ne ht.1 (Ne.symm this)
  have hm := hmon 0 (by simp)
  have hs := hsplit 0 (by simp)
  have hpd := hdeg 0 (by simp)
  simp only [sub_zero, one_smul, zero_smul, add_zero] at hm hs hpd
  have hpos := rootDescent_eval_pos hm hs (by rw [hpd]; exact hd) hp
  have hz : ((1-t) • p + t • q).eval x = 0 := by
    have hspec := largestRealRoot_spec (hmon t ht) (hsplit t ht) (by rw [hdeg t ht]; exact hd)
    change largestRealRoot ((1-t) • p + t • q) = x at he
    rw [he] at hspec
    exact hspec.1
  simp only [eval_add, eval_smul, smul_eq_mul] at hz
  have ht1 : 0 < 1-t := by
    have : t ≠ 1 := by intro h; subst t; change f 1 = x at he; rw [h1] at he; linarith
    have : t < 1 := lt_of_le_of_ne ht.2 this
    linarith
  constructor
  · exact hpos
  · nlinarith


theorem rootChoice_expect_reweight {α : Type*} (μ : finiteLaw α)
    (q : finiteLaw ↥μ.weights.support) (F : α → ℝ[X]) :
    finiteLawExpect (finiteLawReweight μ q) F = ∑ b : μ.weights.support, q.weights b • F b := by
  classical
  unfold finiteLawExpect finiteLawSupport
  rw [finiteLawReweight_support, Finset.sum_map]
  change (∑ b ∈ q.weights.support, (finiteLawReweight μ q).weights b.val • F b.val) = _
  simp_rw [finiteLawReweight_weights]
  exact Finsupp.sum_fintype q.weights (fun b r => r • F b.val) (by simp)

theorem rootChoice_segment_reweight {α : Type*} (μ : finiteLaw α) (F : α → ℝ[X])
    (a : ↥μ.weights.support) (t : ℝ) (ht : t ∈ Set.Icc (0 : ℝ) 1) :
    ∃ q : finiteLaw ↥μ.weights.support,
      finiteLawExpect (finiteLawReweight μ q) F = (1 - t) • finiteLawExpect μ F + t • F a := by
  classical
  let u (b : ↥μ.weights.support) : ℝ := (1 - t) * μ.weights b.val + if b = a then t else 0
  have hu (b) : 0 ≤ u b := by
    apply add_nonneg (mul_nonneg (sub_nonneg.mpr ht.2) (μ.nonneg b.val))
    by_cases h : b = a <;> simp [h, ht.1]
  have htot : (∑ b : μ.weights.support, μ.weights b.val) = 1 := by
    rw [Finset.sum_coe_sort]
    exact μ.total
  have hsum : ∑ b, u b = 1 := by
    simp only [u, Finset.sum_add_distrib, ← Finset.mul_sum, htot, mul_one,
      Finset.sum_ite_eq', Finset.mem_univ, ite_true]
    ring
  refine ⟨finiteLawFromWeights u hu hsum, ?_⟩
  rw [rootChoice_expect_reweight]
  change ∑ b : μ.weights.support, u b • F b.val = _
  simp only [u, add_smul, Finset.sum_add_distrib, mul_smul, ← Finset.smul_sum,
    ite_smul, zero_smul, Finset.sum_ite_eq', Finset.mem_univ, ite_true]
  have e : (∑ b : μ.weights.support, μ.weights b.val • F b.val) = finiteLawExpect μ F :=
    Finset.sum_coe_sort μ.weights.support (fun i => μ.weights i • F i)
  rw [e]

theorem rootChoice_sum_monic {S : Type*} [Fintype S] (u : S → ℝ) (F : S → ℝ[X]) (d : ℕ)
    (hu : ∑ s, u s = 1) (hF : ∀ s, (F s).IsMonicOfDegree d) :
    (∑ s, u s • F s).IsMonicOfDegree d := by
  rw [isMonicOfDegree_iff]
  constructor
  · apply natDegree_le_iff_coeff_eq_zero.mpr
    intro k hk
    simp only [finsetSum_coeff, coeff_smul, smul_eq_mul]
    apply Finset.sum_eq_zero
    intro s _
    rw [coeff_eq_zero_of_natDegree_lt (by rw [(hF s).natDegree_eq]; exact hk), mul_zero]
  · have hc (s : S) : (F s).coeff d = 1 := (isMonicOfDegree_iff _ _ |>.mp (hF s)).2
    simpa only [finsetSum_coeff, coeff_smul, hc, smul_eq_mul, mul_one] using hu

/-- For all convex combinations of a finite family of monic real-rooted children
on the original atoms, an atom of positive parent mass has largest root no greater
than that of the parent. -/
theorem mixtureRootDescent {α : Type*} (μ : finiteLaw α) (F : α → ℝ[X]) (d : ℕ) (hd : 0 < d)
    (hmon : ∀ a ∈ finiteLawSupport μ, (F a).Monic)
    (hdeg : ∀ a ∈ finiteLawSupport μ, (F a).natDegree = d)
    (hsplit : ∀ q : finiteLaw ↥μ.weights.support, (finiteLawExpect (finiteLawReweight μ q) F).Splits) :
    ∃ a ∈ finiteLawSupport μ,
      largestRealRoot (F a) ≤ largestRealRoot (finiteLawExpect μ F) := by
  classical
  let P := finiteLawExpect μ F
  have hsegment (a : α) (ha : a ∈ finiteLawSupport μ) (t : ℝ) (ht : t ∈ Set.Icc (0:ℝ) 1) :
      ((1-t) • P + t • F a).IsMonicOfDegree d ∧ ((1-t) • P + t • F a).Splits := by
    obtain ⟨q, hq⟩ := rootChoice_segment_reweight μ F ⟨a, ha⟩ t ht
    change finiteLawExpect (finiteLawReweight μ q) F = (1-t) • P + t • F a at hq
    rw [← hq]
    refine ⟨?_, hsplit q⟩
    rw [rootChoice_expect_reweight]
    exact rootChoice_sum_monic _ _ d q.total_of_fintype
      (fun s => ⟨hdeg s.val s.property, hmon s.val s.property⟩)
  by_contra hfail
  push Not at hfail
  obtain ⟨a, ha, hmin⟩ := (finiteLawSupport μ).exists_min_image
    (fun i => largestRealRoot (F i)) μ.support_weights_nonempty
  obtain ⟨x, hpx, hxa⟩ := exists_between (hfail a ha)
  have hsign (i : α) (hi : i ∈ finiteLawSupport μ) :
      0 < P.eval x ∧ (F i).eval x < 0 :=
    rootDescent_segment_negative P (F i) d hd
      (fun t ht => (hsegment i hi t ht).1.monic)
      (fun t ht => (hsegment i hi t ht).1.natDegree_eq)
      (fun t ht => (hsegment i hi t ht).2)
      x hpx (hxa.trans_le (hmin i hi))
  have hnonpos : P.eval x ≤ 0 := by
    simp only [P, finiteLawExpect, eval_finsetSum, eval_smul, smul_eq_mul]
    exact Finset.sum_nonpos fun i hi => mul_nonpos_of_nonneg_of_nonpos (μ.nonneg i) (hsign i hi).2.le
  exact (not_lt_of_ge hnonpos) (hsign a ha).1

theorem rootChoice_identical_const {α : Type*} (μ : finiteLaw α) (p : ℝ[X]) :
    finiteLawExpect μ (fun _ => p) = p := by
  unfold finiteLawExpect
  rw [← Finset.sum_smul, show (∑ x ∈ finiteLawSupport μ, μ.weights x) = 1 from μ.total, one_smul]

/-- Two distinct atoms with repeated and tied largest roots. -/
private theorem rootChoice_tiedRepeatedWitness :
    let μ : finiteLaw Bool :=
      Convexity.StdSimplex.duple false true (s := 1 / 2) (t := 1 / 2)
        (by norm_num) (by norm_num) (by norm_num)
    let F : Bool → ℝ[X] := fun _ => X ^ 2
    ∃ a ∈ finiteLawSupport μ,
      largestRealRoot (F a) ≤ largestRealRoot (finiteLawExpect μ F) := by
  dsimp only
  apply mixtureRootDescent _ _ 2 (by norm_num)
  · intro _ _
    exact monic_X_pow 2
  · intro _ _
    exact natDegree_X_pow 2
  · intro q
    rw [rootChoice_identical_const]
    exact (Polynomial.Splits.X (R := ℝ)).pow _

end
end AnisotropicBarriers
