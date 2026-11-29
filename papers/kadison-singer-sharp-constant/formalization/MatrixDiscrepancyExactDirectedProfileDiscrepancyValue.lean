import MatrixDiscrepancyBlockProbeUpperBoundForEveryProfile
import MatrixDiscrepancyFiniteFairSignTreesApproachProfileValue

open Set
namespace AnisotropicBarriers
noncomputable section
variable {L R : Type} [Fintype L] [Fintype R] (s : ProfileCaps L R)

 
theorem profileTheorem_of_upperBound
    (upper : ∀ (ι : Type) [Fintype ι] (nL : L → ℕ) (nR : R → ℕ)
      (M : profileModel ι nL nR s), profileDiscrepancy M ≤ profileScalars s) :
    sSup (profileFeasibleValues s) = profileScalars s ∧
    sSup (profileFairTreeValues s) = profileScalars s := by
  have hbound : BddAbove (profileFeasibleValues s) := by
    refine ⟨profileScalars s, ?_⟩
    rintro t ⟨ι, fi, nL, nR, M, rfl⟩
    letI : Fintype ι := fi
    exact upper ι nL nR M
  have hnon : (profileFeasibleValues s).Nonempty := by
    exact ⟨_, Empty, inferInstance, _, _, ProfileFloor.emptyForest s, rfl⟩
  have hupper : sSup (profileFeasibleValues s) ≤ profileScalars s := by
    apply csSup_le hnon
    rintro t ⟨ι, fi, nL, nR, M, rfl⟩
    letI : Fintype ι := fi
    exact upper ι nL nR M
  have hlower : profileScalars s ≤ sSup (profileFeasibleValues s) :=
    (profileLower s).realSupremum _ (profileFairTreeValues_subset s) hbound
  have htreeupper : sSup (profileFairTreeValues s) ≤ profileScalars s := by
    apply csSup_le
    · exact ⟨_, Set.mem_insert _ _⟩
    · intro t ht
      exact le_trans (le_csSup hbound (profileFairTreeValues_subset s ht)) hupper
  exact ⟨le_antisymm hupper hlower,
    le_antisymm htreeupper (profileFairTreeValues_lower s)⟩
end
end AnisotropicBarriers

namespace AnisotropicBarriers
noncomputable section
variable {L R : Type} [Fintype L] [Fintype R]
theorem profileTheorem (s : ProfileCaps L R) :
    sSup (profileFeasibleValues s) = profileScalars s ∧
    sSup (profileFairTreeValues s) = profileScalars s := by
  apply profileTheorem_of_upperBound s
  intro ι _ nL nR M
  exact profileUpper s M
end
end AnisotropicBarriers
