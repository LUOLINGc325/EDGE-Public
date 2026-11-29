import MatrixDiscrepancyVarianceBoundForThePSDIncidenceCoefficients
import MatrixDiscrepancyARadialTestForEveryGroupedTreeSigning
import Mathlib.Analysis.SpecialFunctions.Pow.Continuity
import Mathlib.Analysis.SpecificLimits.Basic

open scoped BigOperators
open Matrix Filter
open scoped Matrix.Norms.L2Operator Topology

namespace AnisotropicBarriers

noncomputable section

def endpointNormalizedBound (n : ℕ) : ℝ :=
  2 * ((n : ℝ) / ((n : ℝ) + 1)) ^ (5 / 2 : ℝ)

lemma endpointNormalized_radial_arithmetic (n : ℕ) :
    2 * Real.sqrt (((n ^ 3 * ((n + 1) - 1) : ℕ) : ℝ)) * (n : ℝ) /
        ((n : ℝ) + 1) =
      2 * (n : ℝ) ^ 3 / ((n : ℝ) + 1) := by
  have hsub : n + 1 - 1 = n := Nat.add_sub_cancel n 1
  rw [hsub]
  have hsqrt : Real.sqrt (((n ^ 3 * n : ℕ) : ℝ)) = (n : ℝ) ^ 2 := by
    have hcast : (((n ^ 3 * n : ℕ) : ℝ)) = ((n : ℝ) ^ 2) ^ 2 := by
      push_cast
      ring
    rw [hcast]
    exact Real.sqrt_sq (sq_nonneg (n : ℝ))
  rw [hsqrt]
  ring

lemma endpointNormalized_variance_arithmetic (n : ℕ) :
    Real.sqrt ((n : ℝ) + 1) *
        (Real.sqrt (((n ^ 3 : ℕ) : ℝ)) + Real.sqrt (n : ℝ)) =
      Real.sqrt ((n : ℝ) + 1) * ((n : ℝ) + 1) * Real.sqrt (n : ℝ) := by
  have hnn : 0 ≤ (n : ℝ) := by exact_mod_cast Nat.zero_le n
  have hsqrt3 : Real.sqrt (((n ^ 3 : ℕ) : ℝ)) =
      (n : ℝ) * Real.sqrt (n : ℝ) := by
    have hcast : (((n ^ 3 : ℕ) : ℝ)) = (n : ℝ) ^ 2 * (n : ℝ) := by
      push_cast
      ring
    rw [hcast]
    rw [Real.sqrt_mul (sq_nonneg (n : ℝ))]
    rw [Real.sqrt_sq hnn]
  rw [hsqrt3]
  ring

lemma endpointNormalized_arithmetic (n : ℕ) (hn : 0 < n) :
    (2 * (n : ℝ)^3 / ((n : ℝ)+1)) /
      (Real.sqrt ((n : ℝ)+1) * ((n : ℝ)+1) * Real.sqrt (n : ℝ)) =
        endpointNormalizedBound n := by
  let x := (n:ℝ)
  let y := x+1
  have hx : 0 < x := by
    change 0 < (n:ℝ)
    exact_mod_cast hn
  have hy : 0 < y := by dsimp [y]; positivity
  have hsx := Real.sqrt_pos.2 hx
  have hsy := Real.sqrt_pos.2 hy
  have hp (a : ℝ) (ha : 0 < a) :
      a^(5/2:ℝ) = a^2 * Real.sqrt a := by
    rw [show (5/2:ℝ) = (2:ℝ)+(1/2:ℝ) by norm_num, Real.rpow_add ha,
      ← Real.sqrt_eq_rpow, show (2:ℝ) = ((2:ℕ):ℝ) by norm_num, Real.rpow_natCast]
  have hpow : (x/y)^(5/2:ℝ) = (x^2*Real.sqrt x)/(y^2*Real.sqrt y) := by
    rw [Real.div_rpow hx.le hy.le,hp x hx,hp y hy]
  change (2*x^3/y)/(Real.sqrt y*y*Real.sqrt x) = 2*(x/y)^(5/2:ℝ)
  rw [hpow]
  have hmul : x^3 = x^2 * Real.sqrt x * Real.sqrt x := by
    calc
      x^3 = x^2*x := by ring
      _ = x^2 * (Real.sqrt x)^2 := by rw [Real.sq_sqrt hx.le]
      _ = _ := by ring
  rw [hmul]
  field_simp [hy.ne',hsx.ne',hsy.ne']
  <;> ring

end

noncomputable section

local instance (α : Type*) : DecidableEq α := Classical.decEq α

theorem endpointNormalized_ratio
    (n : ℕ) (hn : 0 < n)
    (ε : EndpointGroupIndex (n ^ 3) (n + 1) n → ℝ)
    (hε : ∀ g, ε g = 1 ∨ ε g = -1) :
    endpointNormalizedBound n ≤
      ‖endpointSignedCovariance ε‖ / endpointVarianceValue (n ^ 3) (n + 1) n := by
  have hm : 0 < n ^ 3 := pow_pos hn 3
  have hk : 2 ≤ n + 1 := by omega
  have hh : 0 < n := hn
  have hvar := (endpointVariance (n^3) (n+1) n hm hk hh).2.2
  have hD_sq_pos := hvar.1
  have hD_pos : 0 < endpointVarianceValue (n ^ 3) (n + 1) n := by
    change 0 < Real.sqrt (endpointVarianceSquared (n ^ 3) (n + 1) n)
    exact Real.sqrt_pos.2 hD_sq_pos
  have hD_le_B : endpointVarianceValue (n ^ 3) (n + 1) n ≤
      Real.sqrt ((n : ℝ) + 1) * ((n : ℝ) + 1) * Real.sqrt (n : ℝ) := by
    have hvar' : endpointVarianceValue (n ^ 3) (n + 1) n ≤
        Real.sqrt ((n : ℝ) + 1) *
          (Real.sqrt (((n ^ 3 : ℕ) : ℝ)) + Real.sqrt (n : ℝ)) := by
      simpa [Nat.add_sub_cancel, Nat.cast_add, Nat.cast_one] using hvar.2
    calc
      endpointVarianceValue (n ^ 3) (n + 1) n
          ≤ Real.sqrt ((n : ℝ) + 1) *
              (Real.sqrt (((n ^ 3 : ℕ) : ℝ)) + Real.sqrt (n : ℝ)) := hvar'
      _ = Real.sqrt ((n : ℝ) + 1) * ((n : ℝ) + 1) * Real.sqrt (n : ℝ) :=
        endpointNormalized_variance_arithmetic n
  have hA_le_s : 2 * (n : ℝ) ^ 3 / ((n : ℝ) + 1) ≤
      ‖endpointSignedCovariance ε‖ := by
    have hs := endpointRadial ε hε
    rwa [endpointNormalized_radial_arithmetic n] at hs
  have hB_pos : 0 < Real.sqrt ((n : ℝ) + 1) * ((n : ℝ) + 1) * Real.sqrt (n : ℝ) := by
    have hn_real : 0 < (n : ℝ) := by exact_mod_cast hn
    have hnp1_pos : 0 < (n : ℝ) + 1 := by positivity
    have hsqrt_n_pos : 0 < Real.sqrt (n : ℝ) := Real.sqrt_pos.2 hn_real
    have hsqrt_np1_pos : 0 < Real.sqrt ((n : ℝ) + 1) := Real.sqrt_pos.2 hnp1_pos
    exact mul_pos (mul_pos hsqrt_np1_pos hnp1_pos) hsqrt_n_pos
  have h1 : (2 * (n : ℝ) ^ 3 / ((n : ℝ) + 1)) /
        (Real.sqrt ((n : ℝ) + 1) * ((n : ℝ) + 1) * Real.sqrt (n : ℝ)) ≤
      ‖endpointSignedCovariance ε‖ /
        (Real.sqrt ((n : ℝ) + 1) * ((n : ℝ) + 1) * Real.sqrt (n : ℝ)) :=
    div_le_div_of_nonneg_right hA_le_s hB_pos.le
  have h2 : ‖endpointSignedCovariance ε‖ /
        (Real.sqrt ((n : ℝ) + 1) * ((n : ℝ) + 1) * Real.sqrt (n : ℝ)) ≤
      ‖endpointSignedCovariance ε‖ / endpointVarianceValue (n ^ 3) (n + 1) n :=
    div_le_div_of_nonneg_left (norm_nonneg _) hD_pos hD_le_B
  calc
    endpointNormalizedBound n =
        (2 * (n : ℝ) ^ 3 / ((n : ℝ) + 1)) /
          (Real.sqrt ((n : ℝ) + 1) * ((n : ℝ) + 1) * Real.sqrt (n : ℝ)) :=
      (endpointNormalized_arithmetic n hn).symm
    _ ≤ ‖endpointSignedCovariance ε‖ /
          (Real.sqrt ((n : ℝ) + 1) * ((n : ℝ) + 1) * Real.sqrt (n : ℝ)) := h1
    _ ≤ ‖endpointSignedCovariance ε‖ /
          endpointVarianceValue (n ^ 3) (n + 1) n := h2

lemma endpointNormalizedBound_one_example :
    endpointNormalizedBound 1 ≤
      ‖endpointSignedCovariance
        (fun _ : EndpointGroupIndex (1 ^ 3) (1 + 1) 1 => (1 : ℝ))‖ /
        endpointVarianceValue (1 ^ 3) (1 + 1) 1 := by
  exact endpointNormalized_ratio
    (n := 1) (hn := by norm_num)
    (ε := fun _ : EndpointGroupIndex (1 ^ 3) (1 + 1) 1 => (1 : ℝ))
    (hε := by
      intro g
      left
      rfl)

end

noncomputable section

local instance (α : Type*) : DecidableEq α := Classical.decEq α

theorem tendsto_endpointNormalizedBound :
    Tendsto endpointNormalizedBound atTop (𝓝 2) := by
  have h_add : Tendsto (fun n : ℕ => (n : ℝ) + 1) atTop atTop := by
    have hnat : Tendsto (fun n : ℕ => n + 1) atTop atTop := by
      simpa [Nat.add_comm] using tendsto_add_atTop_nat 1
    have hreal : Tendsto (fun n : ℕ => ((n + 1 : ℕ) : ℝ)) atTop atTop :=
      tendsto_natCast_atTop_atTop.comp hnat
    simpa [Nat.cast_add, Nat.cast_one] using hreal
  have h_inv : Tendsto (fun n : ℕ => ((n : ℝ) + 1)⁻¹) atTop (𝓝 0) :=
    tendsto_inv_atTop_zero.comp h_add
  have h_base : Tendsto (fun n : ℕ => (n : ℝ) / ((n : ℝ) + 1)) atTop (𝓝 1) := by
    have h_eq : ∀ n : ℕ, (n : ℝ) / ((n : ℝ) + 1) = 1 - ((n : ℝ) + 1)⁻¹ := by
      intro n
      have hpos : (n : ℝ) + 1 ≠ 0 := by
        have : 0 < (n : ℝ) + 1 := by positivity
        exact ne_of_gt this
      field_simp [hpos]
      ring
    have h_sub : Tendsto (fun n : ℕ => 1 - ((n : ℝ) + 1)⁻¹) atTop (𝓝 1) := by
      simpa using (tendsto_const_nhds.sub h_inv :
        Tendsto (fun n : ℕ => (1 : ℝ) - ((n : ℝ) + 1)⁻¹) atTop (𝓝 (1 - 0)))
    convert h_sub using 1
    ext n
    exact h_eq n
  have hpow_cont : ContinuousAt (fun x : ℝ => x ^ (5 / 2 : ℝ)) 1 := by
    exact Real.continuousAt_rpow_const 1 (5/2) (Or.inl (by norm_num))
  have h_rpow : Tendsto (fun n : ℕ => ((n : ℝ) / ((n : ℝ) + 1)) ^ (5 / 2 : ℝ))
      atTop (𝓝 1) := by
    simpa only [Function.comp_def,Real.one_rpow] using hpow_cont.tendsto.comp h_base
  have h_const : Tendsto (fun _ : ℕ => (2 : ℝ)) atTop (𝓝 2) := tendsto_const_nhds
  have h_mul : Tendsto (fun n : ℕ => 2 * ((n : ℝ) / ((n : ℝ) + 1)) ^ (5 / 2 : ℝ))
      atTop (𝓝 (2 * 1)) := by
    simpa using h_const.mul h_rpow
  change Tendsto (fun n : ℕ => 2 * ((n:ℝ)/((n:ℝ)+1))^(5/2:ℝ)) atTop (𝓝 2)
  simpa only [mul_one] using h_mul

theorem endpointNormalized :
    (∀ (n : ℕ) (_hn : 0 < n)
      (ε : EndpointGroupIndex (n ^ 3) (n + 1) n → ℝ),
      (∀ g, ε g = 1 ∨ ε g = -1) →
      endpointNormalizedBound n ≤
        ‖endpointSignedCovariance ε‖ / endpointVarianceValue (n ^ 3) (n + 1) n) ∧
    (∀ (n : ℕ) (_hn : 0 < n),
      0 < endpointVarianceValue (n ^ 3) (n + 1) n) ∧
    Tendsto endpointNormalizedBound atTop (𝓝 2) := by
  constructor
  · intro n hn ε hε
    exact endpointNormalized_ratio n hn ε hε
  constructor
  · intro n hn
    have hm : 0 < n ^ 3 := pow_pos hn 3
    have hk : 2 ≤ n + 1 := by omega
    have hvar_sq_pos : 0 < endpointVarianceSquared (n ^ 3) (n + 1) n :=
      endpointVarianceSquared_pos (n ^ 3) (n + 1) n hm hk hn
    change 0 < Real.sqrt (endpointVarianceSquared (n ^ 3) (n + 1) n)
    exact Real.sqrt_pos.2 hvar_sq_pos
  · exact tendsto_endpointNormalizedBound

end

end AnisotropicBarriers
