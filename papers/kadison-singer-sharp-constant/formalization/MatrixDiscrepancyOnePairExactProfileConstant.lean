import MatrixDiscrepancyExactDirectedProfileDiscrepancyValue
import MatrixDiscrepancyZeroAndEmptyProfiles
import MatrixDiscrepancyScalarObjectiveRemovesIsolatedTypes
import Mathlib.Analysis.Real.Sqrt

open scoped BigOperators NNReal

namespace AnisotropicBarriers
noncomputable section
theorem profileAMGM {a b x : ℝ} (ha : 0 ≤ a) (hb : 0 ≤ b) (hx : 0 < x) :
    2 * Real.sqrt (a*b) ≤ a / x + b*x := by
  rw [Real.sqrt_mul ha]
  have hrhs : a / x + b * x = (a + b * x ^ 2) / x := by
    field_simp [hx.ne']
  rw [hrhs, le_div_iff₀ hx]
  have hsq : 0 ≤ (Real.sqrt b * x - Real.sqrt a) ^ 2 := sq_nonneg _
  calc
    2 * (Real.sqrt a * Real.sqrt b) * x
        = (Real.sqrt b) ^ 2 * x ^ 2 + (Real.sqrt a) ^ 2
            - (Real.sqrt b * x - Real.sqrt a) ^ 2 := by ring
    _ = b * x ^ 2 + a - (Real.sqrt b * x - Real.sqrt a) ^ 2 := by
          rw [Real.sq_sqrt hb, Real.sq_sqrt ha]
    _ ≤ b * x ^ 2 + a := by linarith [hsq]
    _ = a + b * x ^ 2 := by ring

def twoCaps (a b : ℝ≥0) : ProfileCaps Unit Unit :=
  ⟨fun _ _ => a, fun _ _ => b⟩

theorem twoCaps_zero (a b : ℝ≥0) (h : a = 0 ∨ b = 0) :
    profileScalars (twoCaps a b) = 0 := by
  have hz : (twoCaps a b).prune.cap = 0 := by
    funext u v
    rcases h with rfl | rfl <;> cases u <;> cases v <;>
      simp [twoCaps, ProfileCaps.prune, ProfileCaps.cap]
  rw [profileScalars, hz]
  change ((profileInfimum (fun (_ _ : Unit ⊕ Unit) => 0) : ℝ≥0) : ℝ) = 0
  rw [profileInfimum_zero]
  rfl

theorem twoCaps_objective (a b : ℝ≥0) (ha : 0 < a) (hb : 0 < b)
    (g : ProfileProbe (Unit ⊕ Unit)) :
    (profileObjective (twoCaps a b).prune.cap g : ℝ) =
      max ((g.val (Sum.inl ()) : ℝ)⁻¹ + (a : ℝ) * (g.val (Sum.inr ()) : ℝ))
        ((g.val (Sum.inr ()) : ℝ)⁻¹ + (b : ℝ) * (g.val (Sum.inl ()) : ℝ)) := by
  have hc : (twoCaps a b).prune = twoCaps a b := by
    apply ProfileCaps.ext <;> funext u v <;>
      simp [twoCaps, ProfileCaps.prune, ha, hb]
  rw [hc]
  have huniv : (Finset.univ : Finset (Unit ⊕ Unit)) = {Sum.inl (), Sum.inr ()} := by
    ext x
    cases x <;> simp
  unfold profileObjective
  simp [huniv, Finset.sup_insert, Finset.sup_singleton, twoCaps, ProfileCaps.cap]

theorem twoCaps_positive (a b : ℝ≥0) (ha : 0 < a) (hb : 0 < b) :
    profileScalars (twoCaps a b) = Real.sqrt a + Real.sqrt b := by
  rw [profileScalars_eq_sInf]
  let S := (fun x : ℝ≥0 => (x : ℝ)) '' Set.range (profileObjective (twoCaps a b).prune.cap)
  change sInf S = _
  have sa : 0 < Real.sqrt (a : ℝ) := Real.sqrt_pos.2 (by exact_mod_cast ha)
  have sb : 0 < Real.sqrt (b : ℝ) := Real.sqrt_pos.2 (by exact_mod_cast hb)
  let g : ProfileProbe (Unit ⊕ Unit) :=
    ⟨Sum.elim (fun _ => ⟨(Real.sqrt b)⁻¹, (inv_pos.mpr sb).le⟩)
       (fun _ => ⟨(Real.sqrt a)⁻¹, (inv_pos.mpr sa).le⟩),
      fun t => by
        cases t with
        | inl _ => exact (NNReal.coe_pos.mp (inv_pos.mpr sb))
        | inr _ => exact (NNReal.coe_pos.mp (inv_pos.mpr sa))⟩
  have hmem (h : ProfileProbe (Unit ⊕ Unit)) :
      (profileObjective (twoCaps a b).prune.cap h : ℝ) ∈ S := ⟨_,⟨h,rfl⟩,rfl⟩
  have hne : S.Nonempty := ⟨_, hmem g⟩
  have hbd : BddBelow S := by
    refine ⟨0,?_⟩
    rintro _ ⟨x,_,rfl⟩
    exact x.property
  have hs (z : ℝ) (hz : 0 < z) : z * (Real.sqrt z)⁻¹ = Real.sqrt z := by
    conv_lhs => lhs; rw [← Real.mul_self_sqrt hz.le]
    rw [mul_assoc, mul_inv_cancel₀ (Real.sqrt_ne_zero'.mpr hz), mul_one]
  apply le_antisymm
  · refine (csInf_le hbd (hmem g)).trans_eq ?_
    rw [twoCaps_objective a b ha hb]
    change max ((Real.sqrt b)⁻¹⁻¹ + (a : ℝ)*(Real.sqrt a)⁻¹)
      ((Real.sqrt a)⁻¹⁻¹ + (b : ℝ)*(Real.sqrt b)⁻¹) = _
    rw [inv_inv, inv_inv, hs _ (by exact_mod_cast ha), hs _ (by exact_mod_cast hb),
      add_comm (Real.sqrt (b:ℝ)), max_self]
  · apply le_csInf hne
    rintro _ ⟨_,⟨h,rfl⟩,rfl⟩
    change _ ≤ (profileObjective (twoCaps a b).prune.cap h : ℝ)
    rw [twoCaps_objective a b ha hb]
    let x : ℝ := h.val (Sum.inl ())
    let y : ℝ := h.val (Sum.inr ())
    have hx : 0 < x := by exact_mod_cast h.property (Sum.inl ())
    have hy : 0 < y := by exact_mod_cast h.property (Sum.inr ())
    change Real.sqrt a + Real.sqrt b ≤ max (x⁻¹ + (a:ℝ)*y) (y⁻¹ + (b:ℝ)*x)
    have hleft := le_max_left (x⁻¹ + (a:ℝ)*y) (y⁻¹ + (b:ℝ)*x)
    have hright := le_max_right (x⁻¹ + (a:ℝ)*y) (y⁻¹ + (b:ℝ)*x)
    have hx' := profileAMGM (a:=1) (b:=(b:ℝ)) (x:=x) (by norm_num) b.property hx
    have hy' := profileAMGM (a:=1) (b:=(a:ℝ)) (x:=y) (by norm_num) a.property hy
    rw [one_mul, one_div] at hx' hy'
    linarith


/-- Exact one-type directed profile constant, including a pruned zero pair. -/
theorem exampleTwoCaps (a b : ℝ≥0) :
    let s := twoCaps a b
    let value := if 0 < a ∧ 0 < b then Real.sqrt a + Real.sqrt b else 0
    profileScalars s = value ∧ sSup (profileFeasibleValues s) = value ∧
      sSup (profileFairTreeValues s) = value := by
  dsimp only
  have h : profileScalars (twoCaps a b) =
      if 0 < a ∧ 0 < b then Real.sqrt a + Real.sqrt b else 0 := by
    by_cases hpos : 0 < a ∧ 0 < b
    · simp only [if_pos hpos]
      exact twoCaps_positive a b hpos.1 hpos.2
    · simp only [if_neg hpos]
      push_neg at hpos
      exact twoCaps_zero a b (by
        by_cases ha : 0 < a
        · exact Or.inr (le_antisymm (hpos ha) bot_le)
        · exact Or.inl (le_antisymm (le_of_not_gt ha) bot_le))
  exact ⟨h,(profileTheorem (twoCaps a b)).1.trans h,(profileTheorem (twoCaps a b)).2.trans h⟩

end
end AnisotropicBarriers
