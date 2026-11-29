import MatrixDiscrepancySymmetryReductionForTheConnectedProfile
import MatrixDiscrepancyExactDirectedProfileDiscrepancyValue
import MatrixDiscrepancyOnePairExactProfileConstant

open scoped BigOperators NNReal

namespace AnisotropicBarriers
noncomputable section
theorem connected_objective_lower (p q : ℝ) (hp : 0 < p) (hq : 0 < q) :
    3 * Real.sqrt 3 / 2 ≤ max (p⁻¹ + p + q) (q⁻¹ + p) := by
  let s := Real.sqrt 3
  have hs : s^2 = 3 := Real.sq_sqrt (by norm_num)
  have he₁ : s ≤ (3/4:ℝ) / p + p := by
    have h : s*p ≤ 3/4+p^2 := by nlinarith [sq_nonneg (p-s/2)]
    have hidentity : (3/4:ℝ)/p+p = (3/4+p^2)/p := by
      field_simp [hp.ne']
    rw [hidentity, le_div_iff₀ hp]
    exact h
  have he₂ : s/2 ≤ (1/4:ℝ) / q + (3/4:ℝ)*q := by
    have h : s/2*q ≤ 1/4+(3/4)*q^2 := by
      have hh : (s*q)^2 = 3*q^2 := by rw [mul_pow,hs]
      nlinarith [sq_nonneg (s*q-1)]
    have hidentity : (1/4:ℝ)/q+(3/4)*q = (1/4+(3/4)*q^2)/q := by
      field_simp [hq.ne']
    rw [hidentity, le_div_iff₀ hq]
    exact h
  have hleft := le_max_left (p⁻¹+p+q) (q⁻¹+p)
  have hright := le_max_right (p⁻¹+p+q) (q⁻¹+p)
  simp only [div_eq_mul_inv] at he₁ he₂
  change 3*s/2 ≤ _
  linarith

theorem connected_objective_attains :
    let s := Real.sqrt 3
    max ((s/2)⁻¹ + s/2 + s⁻¹) ((s⁻¹)⁻¹ + s/2) =
      3*s/2 := by
  let s := Real.sqrt 3
  have hs : 0 < s := Real.sqrt_pos.2 (by norm_num)
  have hs2 : s^2 = 3 := Real.sq_sqrt (by norm_num)
  change max ((s/2)⁻¹ + s/2 + s⁻¹) ((s⁻¹)⁻¹ + s/2) = 3*s/2
  have h1 : (s/2)⁻¹ + s/2 + s⁻¹ = 3*s/2 := by
    field_simp [hs.ne']
    nlinarith
  have h2 : (s⁻¹)⁻¹ + s/2 = 3*s/2 := by rw [inv_inv]; ring
  rw [h1,h2,max_self]

theorem connectedScalars_value :
    profileScalars connectedExampleCaps = 3 * Real.sqrt 3 / 2 := by
  rw [exampleConnectedSymmetry]
  let funCost := fun g : ProfileProbe (Fin 2) =>
    max ((g.val 0)⁻¹ + g.val 0 + g.val 1) ((g.val 1)⁻¹ + g.val 0)
  let s := Real.sqrt 3
  have hs : 0 < s := Real.sqrt_pos.2 (by norm_num)
  let c : ℝ≥0 := ⟨3*s/2,by positivity⟩
  change ((sInf (Set.range funCost) : ℝ≥0) : ℝ) = (c : ℝ)
  apply congrArg NNReal.toReal
  let g : ProfileProbe (Fin 2) := ⟨![⟨s/2,by positivity⟩,⟨s⁻¹,by positivity⟩], by
    intro i
    fin_cases i
    · exact_mod_cast div_pos hs (by norm_num : (0:ℝ)<2)
    · exact_mod_cast inv_pos.mpr hs⟩
  have hg : funCost g ∈ Set.range funCost := ⟨g,rfl⟩
  apply le_antisymm
  · refine (csInf_le (OrderBot.bddBelow _) hg).trans_eq ?_
    apply NNReal.eq
    change ((max ((g.val 0)⁻¹ + g.val 0 + g.val 1) ((g.val 1)⁻¹ + g.val 0) : ℝ≥0) : ℝ) = 3*s/2
    push_cast
    change max ((s/2)⁻¹ + s/2 + s⁻¹) ((s⁻¹)⁻¹ + s/2) = 3*s/2
    exact connected_objective_attains
  · apply le_csInf (show (Set.range funCost).Nonempty from ⟨_, hg⟩)
    rintro _ ⟨h,rfl⟩
    exact_mod_cast (connected_objective_lower (h.val 0) (h.val 1)
       (by exact_mod_cast h.property 0) (by exact_mod_cast h.property 1))

theorem connectedScalars_strict :
    profileScalars connectedExampleCaps < 2 * Real.sqrt 2 := by
  rw [connectedScalars_value]
  have ha := Real.sq_sqrt (by norm_num : (0:ℝ) ≤ 3)
  have hb := Real.sq_sqrt (by norm_num : (0:ℝ) ≤ 2)
  have hs : (3*Real.sqrt 3/2)^2 < (2*Real.sqrt 2)^2 := by nlinarith
  exact (sq_lt_sq₀ (by positivity) (by positivity)).mp hs

/-- The connected caps and the coarser two-cap specification have distinct sharp constants. -/
theorem exampleConnectedValue :
    profileScalars connectedExampleCaps = 3 * Real.sqrt 3 / 2 ∧
      sSup (profileFeasibleValues connectedExampleCaps) = 3 * Real.sqrt 3 / 2 ∧
      sSup (profileFairTreeValues connectedExampleCaps) = 3 * Real.sqrt 3 / 2 ∧
      sSup (profileFeasibleValues (twoCaps 2 2)) = 2 * Real.sqrt 2 ∧
      sSup (profileFairTreeValues (twoCaps 2 2)) = 2 * Real.sqrt 2 ∧
      3 * Real.sqrt 3 / 2 < 2 * Real.sqrt 2 := by
  have h := profileTheorem connectedExampleCaps
  have h2 := exampleTwoCaps 2 2
  have hcoarse : (if (0:ℝ≥0) < 2 ∧ (0:ℝ≥0) < 2 then
      Real.sqrt (2:ℝ≥0) + Real.sqrt (2:ℝ≥0) else 0) = 2 * Real.sqrt 2 := by
    rw [if_pos ⟨by norm_num, by norm_num⟩, two_mul]
    norm_cast
  refine ⟨connectedScalars_value,h.1.trans connectedScalars_value,h.2.trans connectedScalars_value,
    h2.2.1.trans hcoarse,h2.2.2.trans hcoarse,?_⟩
  simpa only [connectedScalars_value] using connectedScalars_strict

end
end AnisotropicBarriers
