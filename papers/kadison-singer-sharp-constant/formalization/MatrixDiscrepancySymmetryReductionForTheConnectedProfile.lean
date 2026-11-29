import MatrixDiscrepancyRawDirectedVarianceCapsAndThePrunedScalarObjective
import Mathlib.Data.Fintype.Sum
import Mathlib.Algebra.BigOperators.Fin
import Mathlib.Tactic.FinCases

open scoped BigOperators
open scoped NNReal

namespace AnisotropicBarriers

def connectedExampleCaps : ProfileCaps (Fin 2) (Fin 2) where
  lr u v := if u = 1 ∧ v = 1 then 0 else 1
  rl v u := if v = 1 ∧ u = 1 then 0 else 1

theorem positiveInv_average {a b : ℝ} (ha : 0 < a) (hb : 0 < b) :
    ((a+b)/2)⁻¹ ≤ (a⁻¹+b⁻¹)/2 := by
  have hab : 0 < a + b := add_pos ha hb
  have h2 : (0 : ℝ) < 2 := by norm_num
  have hmain : (4 : ℝ) * a * b ≤ (a + b)^2 := by
    have hsq : 0 ≤ (a - b)^2 := sq_nonneg (a - b)
    nlinarith [hsq]
  rw [le_div_iff₀ h2]
  have hleft : ((a + b) / 2)⁻¹ * 2 = 4 / (a + b) := by
    field_simp [hab.ne', h2.ne']; ring
  rw [hleft]
  rw [div_le_iff₀ hab]
  rw [show (a⁻¹ + b⁻¹) * (a + b) = (a + b)^2 / (a * b) by
    field_simp [ha.ne', hb.ne', mul_ne_zero ha.ne' hb.ne']; ring]
  rw [le_div_iff₀ (mul_pos ha hb)]
  simpa [mul_assoc] using hmain

noncomputable def connectedSymmetricProbe (g : ProfileProbe (Fin 2)) :
    ProfileProbe (Fin 2 ⊕ Fin 2) :=
  ⟨Sum.elim g.val g.val, by
    intro x
    cases x with
    | inl i => exact g.2 i
    | inr i => exact g.2 i⟩

noncomputable def connectedAverageProbe (g : ProfileProbe (Fin 2 ⊕ Fin 2)) :
    ProfileProbe (Fin 2) :=
  ⟨fun i => (g.val (Sum.inl i) + g.val (Sum.inr i)) / 2, by
    intro i
    exact div_pos (add_pos (g.2 (Sum.inl i)) (g.2 (Sum.inr i))) (by norm_num)⟩

theorem connectedExampleCaps_prune :
    connectedExampleCaps.prune = connectedExampleCaps := by
  apply ProfileCaps.ext
  · funext u v
    fin_cases u <;> fin_cases v <;>
      simp [ProfileCaps.prune, connectedExampleCaps]
  · funext v u
    fin_cases v <;> fin_cases u <;>
      simp [ProfileCaps.prune, connectedExampleCaps]

theorem connectedSymmetricObjective (g : ProfileProbe (Fin 2)) :
    profileObjective connectedExampleCaps.cap (connectedSymmetricProbe g) =
      max ((g.val 0)⁻¹ + g.val 0 + g.val 1) ((g.val 1)⁻¹ + g.val 0) := by
  apply le_antisymm
  · unfold profileObjective
    refine Finset.sup_le ?_
    intro x hx
    rcases x with i | i <;> fin_cases i <;>
      simp [connectedSymmetricProbe, connectedExampleCaps, ProfileCaps.cap,
        Fintype.sum_sum_type, Fin.sum_univ_two, add_assoc, le_max_iff]
  · apply max_le
    · have h := Finset.le_sup (s := Finset.univ)
          (f := fun x : Fin 2 ⊕ Fin 2 =>
            ((connectedSymmetricProbe g).val x)⁻¹ +
              ∑ y : Fin 2 ⊕ Fin 2,
                connectedExampleCaps.cap x y * (connectedSymmetricProbe g).val y)
          (by simp : (Sum.inl 0 : Fin 2 ⊕ Fin 2) ∈
            (Finset.univ : Finset (Fin 2 ⊕ Fin 2)))
      simpa [profileObjective, connectedSymmetricProbe, connectedExampleCaps,
        ProfileCaps.cap, Fintype.sum_sum_type, Fin.sum_univ_two, add_assoc] using h
    · have h := Finset.le_sup (s := Finset.univ)
          (f := fun x : Fin 2 ⊕ Fin 2 =>
            ((connectedSymmetricProbe g).val x)⁻¹ +
              ∑ y : Fin 2 ⊕ Fin 2,
                connectedExampleCaps.cap x y * (connectedSymmetricProbe g).val y)
          (by simp : (Sum.inl 1 : Fin 2 ⊕ Fin 2) ∈
            (Finset.univ : Finset (Fin 2 ⊕ Fin 2)))
      simpa [profileObjective, connectedSymmetricProbe, connectedExampleCaps,
        ProfileCaps.cap, Fintype.sum_sum_type, Fin.sum_univ_two, add_assoc] using h

theorem connectedAverageObjective_le (g : ProfileProbe (Fin 2 ⊕ Fin 2)) :
    profileObjective connectedExampleCaps.cap (connectedSymmetricProbe (connectedAverageProbe g)) ≤
      profileObjective connectedExampleCaps.cap g := by
  have hleft0 :
      (g.val (Sum.inl 0))⁻¹ + g.val (Sum.inr 0) + g.val (Sum.inr 1) ≤
        profileObjective connectedExampleCaps.cap g := by
    have h := Finset.le_sup (s := Finset.univ)
      (f := fun x : Fin 2 ⊕ Fin 2 =>
        (g.val x)⁻¹ +
          ∑ y : Fin 2 ⊕ Fin 2,
            connectedExampleCaps.cap x y * g.val y)
      (by simp : (Sum.inl 0 : Fin 2 ⊕ Fin 2) ∈
        (Finset.univ : Finset (Fin 2 ⊕ Fin 2)))
    simpa [profileObjective, connectedExampleCaps, ProfileCaps.cap,
      Fintype.sum_sum_type, Fin.sum_univ_two, add_assoc] using h
  have hleft1 :
      (g.val (Sum.inl 1))⁻¹ + g.val (Sum.inr 0) ≤
        profileObjective connectedExampleCaps.cap g := by
    have h := Finset.le_sup (s := Finset.univ)
      (f := fun x : Fin 2 ⊕ Fin 2 =>
        (g.val x)⁻¹ +
          ∑ y : Fin 2 ⊕ Fin 2,
            connectedExampleCaps.cap x y * g.val y)
      (by simp : (Sum.inl 1 : Fin 2 ⊕ Fin 2) ∈
        (Finset.univ : Finset (Fin 2 ⊕ Fin 2)))
    simpa [profileObjective, connectedExampleCaps, ProfileCaps.cap,
      Fintype.sum_sum_type, Fin.sum_univ_two, add_assoc] using h
  have hright0 :
      (g.val (Sum.inr 0))⁻¹ + g.val (Sum.inl 0) + g.val (Sum.inl 1) ≤
        profileObjective connectedExampleCaps.cap g := by
    have h := Finset.le_sup (s := Finset.univ)
      (f := fun x : Fin 2 ⊕ Fin 2 =>
        (g.val x)⁻¹ +
          ∑ y : Fin 2 ⊕ Fin 2,
            connectedExampleCaps.cap x y * g.val y)
      (by simp : (Sum.inr 0 : Fin 2 ⊕ Fin 2) ∈
        (Finset.univ : Finset (Fin 2 ⊕ Fin 2)))
    simpa [profileObjective, connectedExampleCaps, ProfileCaps.cap,
      Fintype.sum_sum_type, Fin.sum_univ_two, add_assoc] using h
  have hright1 :
      (g.val (Sum.inr 1))⁻¹ + g.val (Sum.inl 0) ≤
        profileObjective connectedExampleCaps.cap g := by
    have h := Finset.le_sup (s := Finset.univ)
      (f := fun x : Fin 2 ⊕ Fin 2 =>
        (g.val x)⁻¹ +
          ∑ y : Fin 2 ⊕ Fin 2,
            connectedExampleCaps.cap x y * g.val y)
      (by simp : (Sum.inr 1 : Fin 2 ⊕ Fin 2) ∈
        (Finset.univ : Finset (Fin 2 ⊕ Fin 2)))
    simpa [profileObjective, connectedExampleCaps, ProfileCaps.cap,
      Fintype.sum_sum_type, Fin.sum_univ_two, add_assoc] using h
  rw [connectedSymmetricObjective]
  apply max_le
  · apply NNReal.coe_le_coe.mp
    simp only [connectedAverageProbe, NNReal.coe_add, NNReal.coe_div,
      NNReal.coe_inv, NNReal.coe_ofNat]
    have hp0 := positiveInv_average
      (a := (g.val (Sum.inl 0) : ℝ))
      (b := (g.val (Sum.inr 0) : ℝ))
      (by exact_mod_cast (g.2 (Sum.inl 0)))
      (by exact_mod_cast (g.2 (Sum.inr 0)))
    have hleft0R :
        (g.val (Sum.inl 0) : ℝ)⁻¹ + (g.val (Sum.inr 0) : ℝ) +
            (g.val (Sum.inr 1) : ℝ) ≤
          (profileObjective connectedExampleCaps.cap g : ℝ) := by
      simpa only [NNReal.coe_add, NNReal.coe_inv] using
        (NNReal.coe_le_coe.mpr hleft0)
    have hright0R :
        (g.val (Sum.inr 0) : ℝ)⁻¹ + (g.val (Sum.inl 0) : ℝ) +
            (g.val (Sum.inl 1) : ℝ) ≤
          (profileObjective connectedExampleCaps.cap g : ℝ) := by
      simpa only [NNReal.coe_add, NNReal.coe_inv] using
        (NNReal.coe_le_coe.mpr hright0)
    linarith [hp0, hleft0R, hright0R]
  · apply NNReal.coe_le_coe.mp
    simp only [connectedAverageProbe, NNReal.coe_add, NNReal.coe_div,
      NNReal.coe_inv, NNReal.coe_ofNat]
    have hp1 := positiveInv_average
      (a := (g.val (Sum.inl 1) : ℝ))
      (b := (g.val (Sum.inr 1) : ℝ))
      (by exact_mod_cast (g.2 (Sum.inl 1)))
      (by exact_mod_cast (g.2 (Sum.inr 1)))
    have hleft1R :
        (g.val (Sum.inl 1) : ℝ)⁻¹ + (g.val (Sum.inr 0) : ℝ) ≤
          (profileObjective connectedExampleCaps.cap g : ℝ) := by
      simpa only [NNReal.coe_add, NNReal.coe_inv] using
        (NNReal.coe_le_coe.mpr hleft1)
    have hright1R :
        (g.val (Sum.inr 1) : ℝ)⁻¹ + (g.val (Sum.inl 0) : ℝ) ≤
          (profileObjective connectedExampleCaps.cap g : ℝ) := by
      simpa only [NNReal.coe_add, NNReal.coe_inv] using
        (NNReal.coe_le_coe.mpr hright1)
    linarith [hp1, hleft1R, hright1R]

theorem exampleConnectedSymmetry :
    profileScalars connectedExampleCaps =
      ((sInf (Set.range (fun g : ProfileProbe (Fin 2) =>
        max ((g.val 0)⁻¹ + g.val 0 + g.val 1) ((g.val 1)⁻¹ + g.val 0))) : ℝ≥0) : ℝ) := by
  unfold profileScalars
  rw [connectedExampleCaps_prune]
  congr 1
  apply le_antisymm
  · apply le_csInf
    · let g : ProfileProbe (Fin 2) := ⟨fun _ => 1, by intro i; norm_num⟩
      exact ⟨_, g, rfl⟩
    · rintro _ ⟨g, rfl⟩
      exact (profileInfimum_le connectedExampleCaps.cap
        (connectedSymmetricProbe g)).trans_eq (connectedSymmetricObjective g)
  · unfold profileInfimum
    apply le_csInf
    · exact profileObjective_range_nonempty connectedExampleCaps.cap
    · rintro _ ⟨h, rfl⟩
      calc
        sInf (Set.range (fun g : ProfileProbe (Fin 2) =>
            max ((g.val 0)⁻¹ + g.val 0 + g.val 1) ((g.val 1)⁻¹ + g.val 0)))
            ≤ max (((connectedAverageProbe h).val 0)⁻¹ +
                  (connectedAverageProbe h).val 0 + (connectedAverageProbe h).val 1)
                (((connectedAverageProbe h).val 1)⁻¹ +
                  (connectedAverageProbe h).val 0) :=
              csInf_le (OrderBot.bddBelow _) ⟨connectedAverageProbe h, rfl⟩
        _ = profileObjective connectedExampleCaps.cap
              (connectedSymmetricProbe (connectedAverageProbe h)) :=
              (connectedSymmetricObjective (connectedAverageProbe h)).symm
        _ ≤ profileObjective connectedExampleCaps.cap h :=
              connectedAverageObjective_le h

theorem connectedExampleCaps_missing :
    connectedExampleCaps.cap (Sum.inl (1 : Fin 2)) (Sum.inr (1 : Fin 2)) = 0 ∧
    connectedExampleCaps.cap (Sum.inr (1 : Fin 2)) (Sum.inl (1 : Fin 2)) = 0 ∧
    connectedExampleCaps.cap (Sum.inl (0 : Fin 2)) (Sum.inr (0 : Fin 2)) = 1 := by
  refine ⟨?_, ?_, ?_⟩ <;> simp [connectedExampleCaps, ProfileCaps.cap]

end AnisotropicBarriers
