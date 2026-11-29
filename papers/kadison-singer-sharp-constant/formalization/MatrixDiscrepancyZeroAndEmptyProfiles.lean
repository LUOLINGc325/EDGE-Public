import MatrixDiscrepancyPruningOneWayZeroCaps
import MatrixDiscrepancyDirectedProfileAndFeasibleInstances
import MatrixDiscrepancyZeroMarginalVarianceRigidity
import MatrixDiscrepancyRawDirectedVarianceCapsAndThePrunedScalarObjective

open Matrix
open scoped BigOperators NNReal ComplexOrder MatrixOrder
namespace AnisotropicBarriers
noncomputable section
variable {L R ι : Type*} [Fintype L] [Fintype R] [Fintype ι]

/-- The coordinate projections of all retained types sum to the identity,
including the empty family and zero-dimensional fibres. -/
theorem profileTypeProjection_sum {T : Type*} [Fintype T] [DecidableEq T] (n : T → ℕ) :
    (∑ u : T, profileTypeProjection n u) = 1 := by
  classical
  ext i j
  by_cases h : i = j
  · subst j
    simp [Matrix.sum_apply, profileTypeProjection_apply, Matrix.one_apply]
  · simp [Matrix.sum_apply, profileTypeProjection_apply, Matrix.one_apply, h]

/-- No active edge means every pruned cap is zero. -/
theorem profileNoActive_caps (s : ProfileCaps L R)
    (h : ∀ u v, ¬ s.active u v) :
    (∀ u v, s.prune.lr u v = 0) ∧ (∀ u v, s.prune.rl v u = 0) := by
  constructor
  · intro u v
    have hn := h (Sum.inl u) (Sum.inr v)
    change ¬ 0 < s.prune.lr u v at hn
    exact le_antisymm (not_lt.mp hn) (zero_le)
  · intro u v
    have hn := h (Sum.inr v) (Sum.inl u)
    change ¬ 0 < s.prune.rl v u at hn
    exact le_antisymm (not_lt.mp hn) (zero_le)

/-- Each projected input has zero forward covariance under a zero pruned profile. -/
theorem profileNoActive_eachForward {nL : L → ℕ} {nR : R → ℕ}
    (s : ProfileCaps L R) (M : rectangleModel ι (profileFiberIndex nL) (profileFiberIndex nR))
    (hf : profileFeasible s M) (h : ∀ u v, ¬ s.active u v) (v : R) :
    rectanglePhi M (profileTypeProjection nR v) = 0 := by
  have hs := (profileNoActive_caps s h).1
  have hp := (profilePrune s M).1 hf |>.1 v
  have hn : (-(rectanglePhi M (profileTypeProjection nR v))).PosSemidef := by
    simpa [hs] using hp
  apply le_antisymm
  · exact neg_nonneg.mp hn.nonneg
  · exact (rectanglePhi_positive M (profileTypeProjection_psd nR v)).nonneg


/-- No retained edge forces both covariance maps and all original support
outcomes to vanish, and the profile scalar is zero. -/
theorem profileDegenerate {nL : L → ℕ} {nR : R → ℕ}
    (s : ProfileCaps L R) (M : rectangleModel ι (profileFiberIndex nL) (profileFiberIndex nR))
    (hf : profileFeasible s M) (h : ∀ u v, ¬ s.active u v) :
    (∀ V, rectanglePhi M V = 0) ∧
    (∀ U, rectanglePhiAdjoint M U = 0) ∧
    (∀ i, rectangleCoefficient M i ≠ 0 →
      ∀ z ∈ finiteLawSupport (M.law i), z = rectangleMean M i) ∧
    (∀ x : rectangleChoices M, rectangleZ M x = 0) ∧
    profileScalars s = 0 := by
  classical
  let f : Matrix (profileFiberIndex nR) (profileFiberIndex nR) ℂ →ₗ[ℝ]
      Matrix (profileFiberIndex nL) (profileFiberIndex nL) ℂ :=
    { toFun := rectanglePhi M
      map_add' := rectanglePhi_add M
      map_smul' := rectanglePhi_smul M }
  have hsum : ∑ v : R, f (profileTypeProjection nR v) = 0 := by
    apply Finset.sum_eq_zero
    intro v _
    exact profileNoActive_eachForward s M hf h v
  have hid : rectanglePhi M 1 = 0 := by
    change f 1 = 0
    rw [← profileTypeProjection_sum nR, map_sum]
    exact hsum
  have hn : matrixOperatorNorm (rectanglePhi M 1) = 0 := by
    simp [hid, matrixOperatorNorm]
  obtain ⟨hφ,hφa,hc,hz⟩ := zeroMarginals M (Or.inl hn)
  refine ⟨hφ,hφa,hc,hz,?_⟩
  have hcap : s.prune.cap = 0 := by
    funext u v
    have hn := h u v
    change ¬ 0 < s.prune.cap u v at hn
    exact le_antisymm (not_lt.mp hn) zero_le
  rw [profileScalars, hcap]
  change ((profileInfimum (fun (_ _ : L ⊕ R) => 0) : ℝ≥0) : ℝ) = 0
  rw [profileInfimum_zero]
  rfl


/-- If one type side is empty then no edge survives pruning. -/
theorem profileNoActive_of_left_empty [IsEmpty L] (s : ProfileCaps L R) :
    ∀ u v, ¬ s.active u v := by
  intro u v
  cases u with
  | inl u => exact isEmptyElim u
  | inr u =>
    cases v with
    | inl v => exact isEmptyElim v
    | inr v => simp [ProfileCaps.active, ProfileCaps.cap]

theorem profileNoActive_of_right_empty [IsEmpty R] (s : ProfileCaps L R) :
    ∀ u v, ¬ s.active u v := by
  intro u v
  cases u with
  | inl u =>
    cases v with
    | inl v => simp [ProfileCaps.active, ProfileCaps.cap]
    | inr v => exact isEmptyElim v
  | inr u => exact isEmptyElim u

/-- All original support tuples vanish when either type side is empty. -/
theorem profileDegenerate_empty_side {nL : L → ℕ} {nR : R → ℕ}
    (s : ProfileCaps L R) (M : rectangleModel ι (profileFiberIndex nL) (profileFiberIndex nR))
    (hf : profileFeasible s M) (hempty : IsEmpty L ∨ IsEmpty R) :
    (∀ V, rectanglePhi M V = 0) ∧ (∀ U, rectanglePhiAdjoint M U = 0) ∧
      (∀ x : rectangleChoices M, rectangleZ M x = 0) ∧ profileScalars s = 0 := by
  have hn : ∀ u v, ¬ s.active u v := by
    rcases hempty with hl | hr
    · letI := hl
      exact profileNoActive_of_left_empty s
    · letI := hr
      exact profileNoActive_of_right_empty s
  obtain ⟨ha,hb,_,hz,hr⟩ := profileDegenerate s M hf hn
  exact ⟨ha,hb,hz,hr⟩

/-- One-way positive cap, with nonreal supported atom, has no active edge,
while every original support choice still satisfies the conclusion. -/
theorem profileDegenerate_asymmetric_witness :
    ∃ M : rectangleModel Unit (profileFiberIndex (fun _ : Unit => 1))
        (profileFiberIndex (fun _ : Unit => 1)),
      profileFeasible (oneWayProfile 1) M ∧ 0 < (M.law ()).weights Complex.I ∧
      (∀ x : rectangleChoices M, rectangleZ M x = 0) ∧
      profileScalars (oneWayProfile 1) = 0 := by
  obtain ⟨M, _, _, hf, _, _, hi⟩ := profilePrune_asymmetric_support_witness
  have hn : ∀ u v, ¬ (oneWayProfile 1).active u v := by
    intro u v
    cases u <;> cases v <;> simp [ProfileCaps.active, ProfileCaps.prune, ProfileCaps.cap, oneWayProfile]
  exact ⟨M, hf, hi, (profileDegenerate _ M hf hn).2.2.2.1,
    (profileDegenerate _ M hf hn).2.2.2.2⟩

/-- A nonempty isolated type with an actual positive-dimensional fibre. -/
theorem profileDegenerate_isolated_witness :
    ∃ (s : ProfileCaps Unit PEmpty)
      (M : rectangleModel Unit (profileFiberIndex (fun _ : Unit => 1))
        (profileFiberIndex (fun _ : PEmpty => 0))),
      profileFeasible s M ∧ (∀ x : rectangleChoices M, rectangleZ M x = 0) ∧
      profileScalars s = 0 := by
  let s : ProfileCaps Unit PEmpty := ⟨fun _ v => isEmptyElim v, fun v _ => isEmptyElim v⟩
  let N := profileZeroInstance s (fun _ => 1) (fun _ => 0)
  have hh := profileDegenerate_empty_side s N.val N.property (Or.inr inferInstance)
  exact ⟨s, N.val, N.property, hh.2.2.1, hh.2.2.2⟩


/-- Both type sets may be empty, with an inhabited original product law. -/
theorem profileDegenerate_both_empty_witness :
    ∃ (s : ProfileCaps PEmpty PEmpty)
      (M : rectangleModel Unit (profileFiberIndex (fun _ : PEmpty => 0))
        (profileFiberIndex (fun _ : PEmpty => 0))),
      profileFeasible s M ∧ (∀ x : rectangleChoices M, rectangleZ M x = 0) ∧
      profileScalars s = 0 := by
  let s : ProfileCaps PEmpty PEmpty := ⟨fun x _ => isEmptyElim x, fun x _ => isEmptyElim x⟩
  let N := profileZeroInstance s (fun _ => 0) (fun _ => 0)
  have hh := profileDegenerate_empty_side s N.val N.property (Or.inl inferInstance)
  exact ⟨s,N.val,N.property,hh.2.2.1,hh.2.2.2⟩

/-- Both fibre dimensions may be zero even when the type sets are nonempty. -/
theorem profileDegenerate_zero_fibres_witness :
    ∃ M : rectangleModel Unit (profileFiberIndex (fun _ : Unit => 0))
        (profileFiberIndex (fun _ : Unit => 0)),
      profileFeasible (oneWayProfile 1) M ∧
      (∀ x : rectangleChoices M, rectangleZ M x = 0) ∧
      profileScalars (oneWayProfile 1) = 0 := by
  obtain ⟨M,hf,_⟩ := profilePrune_zero_dim_witness (oneWayProfile 1)
  have hn : ∀ u v, ¬ (oneWayProfile 1).active u v := by
    intro u v
    cases u <;> cases v <;> simp [ProfileCaps.active, ProfileCaps.prune, ProfileCaps.cap, oneWayProfile]
  have hh := profileDegenerate _ M hf hn
  exact ⟨M,hf,hh.2.2.2.1,hh.2.2.2.2⟩


/-- The other one-sided case retains a nonempty right type and fibre. -/
theorem profileDegenerate_empty_left_witness :
    ∃ (s : ProfileCaps PEmpty Unit)
      (M : rectangleModel Unit (profileFiberIndex (fun _ : PEmpty => 0))
        (profileFiberIndex (fun _ : Unit => 1))),
      profileFeasible s M ∧ (∀ x : rectangleChoices M, rectangleZ M x = 0) ∧
      profileScalars s = 0 := by
  let s : ProfileCaps PEmpty Unit := ⟨fun u _ => isEmptyElim u, fun _ u => isEmptyElim u⟩
  let N := profileZeroInstance s (fun _ => 0) (fun _ => 1)
  have hh := profileDegenerate_empty_side s N.val N.property (Or.inl inferInstance)
  exact ⟨s,N.val,N.property,hh.2.2.1,hh.2.2.2⟩


/-- The same result on the actual subtype of feasible profile models. -/
theorem profileDegenerate_model (nL : L → ℕ) (nR : R → ℕ) (s : ProfileCaps L R)
    (M : profileModel ι nL nR s) (h : ∀ u v, ¬ s.active u v) :
    (∀ V, rectanglePhi M.val V = 0) ∧
    (∀ U, rectanglePhiAdjoint M.val U = 0) ∧
    (∀ x : rectangleChoices M.val, rectangleZ M.val x = 0) ∧
    profileScalars s = 0 := by
  have hh := profileDegenerate s M.val M.property h
  exact ⟨hh.1,hh.2.1,hh.2.2.2.1,hh.2.2.2.2⟩

end
end AnisotropicBarriers
