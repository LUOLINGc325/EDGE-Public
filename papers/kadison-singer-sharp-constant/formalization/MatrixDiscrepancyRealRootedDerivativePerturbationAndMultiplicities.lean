import Mathlib.Algebra.Polynomial.FieldDivision
import Mathlib.Analysis.Complex.Polynomial.Basic
import Mathlib.Analysis.Calculus.Deriv.Inv
import Mathlib.Analysis.Calculus.Deriv.Polynomial
import Mathlib.Tactic

open Polynomial

namespace AnisotropicBarriers

/-- Constant-coefficient first derivative perturbation. -/
noncomputable def derivativePerturbation (p : ℝ[X]) (c : ℝ) : ℝ[X] :=
  p + C c * p.derivative

private theorem derivativeTerm_degree_lt (p : ℝ[X]) (c : ℝ) (hp : 0 < p.natDegree) :
    (C c * p.derivative).natDegree < p.natDegree :=
  (natDegree_C_mul_le _ _).trans_lt (natDegree_derivative_lt hp.ne')

theorem derivativePerturbation_natDegree (p : ℝ[X]) (c : ℝ) (hp : 0 < p.natDegree) :
    (derivativePerturbation p c).natDegree = p.natDegree :=
  natDegree_add_eq_left_of_natDegree_lt (derivativeTerm_degree_lt p c hp)

theorem derivativePerturbation_monic {p : ℝ[X]} (hp : p.Monic) (hc : 0 < p.natDegree)
    (c : ℝ) : (derivativePerturbation p c).Monic := by
  unfold Monic leadingCoeff
  rw [derivativePerturbation_natDegree _ _ hc, derivativePerturbation, coeff_add,
    coeff_eq_zero_of_natDegree_lt (derivativeTerm_degree_lt p c hc), add_zero]
  exact hp

theorem derivativePerturbation_oldMultiplicity {p : ℝ[X]} (hp : p.Monic)
    (hd : 0 < p.natDegree) {c x : ℝ} (hc : c ≠ 0) (hx : p.IsRoot x) :
    (derivativePerturbation p c).rootMultiplicity x = p.rootMultiplicity x - 1 := by
  let q := C c * p.derivative
  have hq : q ≠ 0 := mul_ne_zero (C_ne_zero.mpr hc) (derivative_ne_zero.mpr hd.ne')
  have hsum : p + q ≠ 0 := (derivativePerturbation_monic hp hd c).ne_zero
  have hqm : q.rootMultiplicity x = p.rootMultiplicity x - 1 := by
    rw [rootMultiplicity_mul hq, rootMultiplicity_C, zero_add,
      derivative_rootMultiplicity_of_root hx]
  have hlt : q.rootMultiplicity x < p.rootMultiplicity x := by
    rw [hqm]
    exact Nat.sub_lt (rootMultiplicity_pos hp.ne_zero |>.mpr hx) (by decide)
  change (p + q).rootMultiplicity x = _
  rw [← hqm]
  apply le_antisymm _ (by simpa [min_eq_right hlt.le] using rootMultiplicity_add x hsum)
  rw [rootMultiplicity_le_iff hsum]
  intro hdiv
  have hpdiv : (X - C x) ^ (q.rootMultiplicity x + 1) ∣ p :=
    (le_rootMultiplicity_iff hp.ne_zero).mp (Nat.succ_le_of_lt hlt)
  have hqdiv := dvd_sub hdiv hpdiv
  rw [add_sub_cancel_left] at hqdiv
  exact pow_rootMultiplicity_not_dvd hq x hqdiv

private theorem multiset_sum_map_pos {α : Type*} (s : Multiset α) (h : s ≠ 0)
    (f : α → ℝ) (hf : ∀ a ∈ s, 0 < f a) : 0 < (s.map f).sum := by
  induction s using Multiset.induction with
  | empty => exact (h rfl).elim
  | cons a s ih =>
    rw [Multiset.map_cons, Multiset.sum_cons]
    have ha := hf a (Multiset.mem_cons_self _ _)
    by_cases hs : s = 0
    · simpa [hs] using ha
    · exact add_pos ha (ih hs fun b hb => hf b (Multiset.mem_cons_of_mem hb))


private theorem complex_im_multiset_sum (s : Multiset ℂ) :
    s.sum.im = (s.map Complex.im).sum := by
  induction s using Multiset.induction with
  | empty => simp
  | cons a s ih => simp [ih]

theorem derivativePerturbation_splits {p : ℝ[X]} (hp : p.Monic)
    (hd : 0 < p.natDegree) (hs : p.Splits) {c : ℝ} (hc : c ≠ 0) :
    (derivativePerturbation p c).Splits := by
  let i : ℝ →+* ℂ := Complex.ofRealHom
  let P := p.map i
  have splitP : P.Splits := hs.map i
  have hn : p.roots ≠ 0 := by
    intro h
    have hz := hs.natDegree_eq_card_roots
    rw [h, Multiset.card_zero] at hz
    exact hd.ne' hz
  refine (IsAlgClosed.splits ((derivativePerturbation p c).map i)).of_splits_map i ?_
  intro z hz
  suffices hi : z.im = 0 by
    refine ⟨z.re, ?_⟩
    apply Complex.ext <;> simp [i, hi]
  by_contra hi
  have sub_ne (a : ℝ) : z - (a : ℂ) ≠ 0 := by
    intro h
    have h' := congrArg Complex.im (sub_eq_zero.mp h)
    exact hi (by simpa using h')
  have hP : P.eval z ≠ 0 := by
    intro hr
    have hm := (mem_roots (map_monic_ne_zero hp)).mpr (show P.IsRoot z from hr)
    rw [show P.roots = p.roots.map i from hs.roots_map_of_injective i.injective] at hm
    obtain ⟨r, _, hrz⟩ := Multiset.mem_map.mp hm
    exact sub_ne r (sub_eq_zero.mpr hrz.symm)
  have hq : ((derivativePerturbation p c).map i).eval z = 0 :=
    (mem_roots (map_monic_ne_zero (derivativePerturbation_monic hp hd c))).mp hz
  have heq : P.eval z + (c : ℂ) * P.derivative.eval z = 0 := by
    change P.eval z + i c * P.derivative.eval z = 0
    simpa only [derivativePerturbation, Polynomial.map_add, Polynomial.map_mul,
      Polynomial.map_C, ← Polynomial.derivative_map, eval_add, eval_mul, eval_C, P, i] using hq
  have hsum := splitP.eval_derivative_div_eval_of_ne_zero hP
  have hvalue : P.derivative.eval z / P.eval z = -(c : ℂ)⁻¹ := by
    have hc' : (c : ℂ) ≠ 0 := Complex.ofReal_ne_zero.mpr hc
    field_simp [hP, hc']
    linear_combination heq
  rw [hvalue, show P.roots = p.roots.map i from hs.roots_map_of_injective i.injective] at hsum
  change -(c : ℂ)⁻¹ = ((p.roots.map fun r : ℝ => (r : ℂ)).map
    (fun w : ℂ => 1 / (z - w))).sum at hsum
  have him := congrArg Complex.im hsum
  have hpos : 0 < (p.roots.map (fun r : ℝ => (Complex.normSq (z - (r : ℂ)))⁻¹)).sum :=
    multiset_sum_map_pos _ hn _ fun r _ => inv_pos.mpr (Complex.normSq_pos.mpr (sub_ne r))
  have him' :
      0 = -z.im * (p.roots.map (fun r : ℝ => (Complex.normSq (z - (r : ℂ)))⁻¹)).sum := by
    simpa only [Complex.neg_im, Complex.inv_im, Complex.ofReal_im, neg_zero, zero_div,
      one_div, complex_im_multiset_sum, Multiset.map_map, Function.comp_def,
      Complex.sub_im, sub_zero, div_eq_mul_inv, zero_mul, one_mul,
      Multiset.sum_map_mul_left, i] using him
  exact hi (neg_eq_zero.mp ((mul_eq_zero.mp him'.symm).resolve_right hpos.ne'))

private theorem hasDerivAt_sum_rootReciprocals (s : Multiset ℝ) (x : ℝ)
    (h : ∀ a ∈ s, x ≠ a) :
    HasDerivAt (fun y => (s.map (fun a => (y - a)⁻¹)).sum)
      (-(s.map (fun a => ((x - a) ^ 2)⁻¹)).sum) x := by
  induction s using Multiset.induction with
  | empty => simpa using (hasDerivAt_const x (0 : ℝ))
  | cons a s ih =>
    have hxa := sub_ne_zero.mpr (h a (Multiset.mem_cons_self _ _))
    have ha : HasDerivAt (fun y : ℝ => (y - a)⁻¹) (-((x - a) ^ 2)⁻¹) x := by
      simpa [Function.comp_def] using
        (hasDerivAt_inv hxa).comp x ((hasDerivAt_id x).sub_const a)
    simpa only [Multiset.map_cons, Multiset.sum_cons, neg_add] using
      ha.fun_add (ih fun b hb => h b (Multiset.mem_cons_of_mem hb))

theorem derivativePerturbation_newMultiplicity {p : ℝ[X]} (hp : p.Monic)
    (hd : 0 < p.natDegree) (hs : p.Splits) {c x : ℝ} (hc : c ≠ 0)
    (hx : ¬p.IsRoot x) (hq : (derivativePerturbation p c).IsRoot x) :
    (derivativePerturbation p c).rootMultiplicity x = 1 := by
  let q := derivativePerturbation p c
  have hx' : p.eval x ≠ 0 := hx
  have hne : ∀ a ∈ p.roots, x ≠ a := by
    rintro a ha rfl
    exact hx ((mem_roots hp.ne_zero).mp ha)
  have hnear : ∀ᶠ y in nhds x, p.eval y ≠ 0 :=
    p.continuous.continuousAt.eventually_ne hx'
  let S := (p.roots.map (fun a => ((x - a) ^ 2)⁻¹)).sum
  have hS : S > 0 := by
    apply multiset_sum_map_pos
    · intro h
      have hz := hs.natDegree_eq_card_roots
      rw [h, Multiset.card_zero] at hz
      exact hd.ne' hz
    · intro a ha
      exact inv_pos.mpr (sq_pos_of_ne_zero (sub_ne_zero.mpr (hne a ha)))
  have hform : (fun y => q.eval y / p.eval y) =ᶠ[nhds x]
      (fun y => 1 + c * (p.roots.map (fun a => (y - a)⁻¹)).sum) := by
    filter_upwards [hnear] with y hy
    have heval := hs.eval_derivative_div_eval_of_ne_zero hy
    simp only [q, derivativePerturbation, eval_add, eval_mul, eval_C, add_div,
      div_self hy, mul_div_assoc, heval, one_div]
  have hnew : HasDerivAt (fun y => q.eval y / p.eval y) (c * -S) x := by
    apply HasDerivAt.congr_of_eventuallyEq _ hform
    exact ((hasDerivAt_sum_rootReciprocals _ _ hne).const_mul c).const_add 1
  have heq := ((q.hasDerivAt x).div (p.hasDerivAt x) hx').unique hnew
  have hqd : ¬q.derivative.IsRoot x := by
    intro hh
    have hq0 : q.eval x = 0 := hq
    have hh0 : q.derivative.eval x = 0 := hh
    have hbad : 0 = c * -S := by simpa [hq0, hh0] using heq
    exact (mul_ne_zero hc (neg_ne_zero.mpr hS.ne')) hbad.symm
  have hm := derivative_rootMultiplicity_of_root hq
  rw [rootMultiplicity_eq_zero hqd] at hm
  have hqp := (rootMultiplicity_pos (derivativePerturbation_monic hp hd c).ne_zero).mpr hq
  omega

/-- Derivative perturbation preserves real-rootedness and lowers every old multiplicity
by one. Every zero away from the old roots is simple. -/
theorem rootDerivativePerturbation {p : ℝ[X]} (hp : p.Monic)
    (hd : 0 < p.natDegree) (hs : p.Splits) {c : ℝ} (hc : c ≠ 0) :
    (derivativePerturbation p c).Monic ∧ (derivativePerturbation p c).Splits ∧
      (derivativePerturbation p c).natDegree = p.natDegree ∧
      (∀ x, p.IsRoot x →
        (derivativePerturbation p c).rootMultiplicity x = p.rootMultiplicity x - 1) ∧
      (∀ x, ¬p.IsRoot x → (derivativePerturbation p c).IsRoot x →
        (derivativePerturbation p c).rootMultiplicity x = 1) :=
  ⟨derivativePerturbation_monic hp hd c, derivativePerturbation_splits hp hd hs hc,
    derivativePerturbation_natDegree p c hd,
    fun _ hx => derivativePerturbation_oldMultiplicity hp hd hc hx,
    fun _ hx hx' => derivativePerturbation_newMultiplicity hp hd hs hc hx hx'⟩


end AnisotropicBarriers
