import Mathlib.Basic.NNReal.Basic
import Mathlib.Data.Finset.Lattice.Fold
import Mathlib.Data.Fintype.Sum
import Mathlib.Algebra.Order.BigOperators.GroupWithZero.Finset
import Mathlib.Algebra.BigOperators.Group.Finset.Basic

open scoped BigOperators NNReal

namespace AnisotropicBarriers

@[ext] structure ProfileCaps (L R : Type*) where
  lr : L → R → ℝ≥0
  rl : R → L → ℝ≥0

def ProfileCaps.cap {L R : Type*} (s : ProfileCaps L R) :
    (L ⊕ R) → (L ⊕ R) → ℝ≥0
  | Sum.inl l, Sum.inr r => s.lr l r
  | Sum.inr r, Sum.inl l => s.rl r l
  | _, _ => 0

noncomputable def ProfileCaps.prune {L R : Type*} (s : ProfileCaps L R) : ProfileCaps L R where
  lr l r := if 0 < s.lr l r ∧ 0 < s.rl r l then s.lr l r else 0
  rl r l := if 0 < s.lr l r ∧ 0 < s.rl r l then s.rl r l else 0

def ProfileCaps.active {L R : Type*} (s : ProfileCaps L R)
    (u v : L ⊕ R) : Prop :=
  0 < s.prune.cap u v

theorem ProfileCaps.prune_idempotent {L R : Type*} (s : ProfileCaps L R) :
    s.prune.prune = s.prune := by
  cases s with
  | mk lr rl =>
    apply ProfileCaps.ext
    · funext l r
      by_cases h : 0 < lr l r ∧ 0 < rl r l
      · simp [ProfileCaps.prune, h, h.1, h.2]
      · simp [ProfileCaps.prune, h]
    · funext r l
      by_cases h : 0 < lr l r ∧ 0 < rl r l
      · simp [ProfileCaps.prune, h, h.1, h.2]
      · simp [ProfileCaps.prune, h]

theorem ProfileCaps.active_symm {L R : Type*} (s : ProfileCaps L R)
    (u v : L ⊕ R) : s.active u v ↔ s.active v u := by
  cases u with
  | inl l =>
    cases v with
    | inl l' =>
      simp [ProfileCaps.active, ProfileCaps.cap]
    | inr r =>
      by_cases h : 0 < s.lr l r ∧ 0 < s.rl r l
      · simp [ProfileCaps.active, ProfileCaps.cap, ProfileCaps.prune, h, h.1, h.2]
      · simp [ProfileCaps.active, ProfileCaps.cap, ProfileCaps.prune, h]
  | inr r =>
    cases v with
    | inl l =>
      by_cases h : 0 < s.lr l r ∧ 0 < s.rl r l
      · simp [ProfileCaps.active, ProfileCaps.cap, ProfileCaps.prune, h, h.1, h.2]
      · simp [ProfileCaps.active, ProfileCaps.cap, ProfileCaps.prune, h]
    | inr r' =>
      simp [ProfileCaps.active, ProfileCaps.cap]

def exampleProfileCaps : ProfileCaps Unit Unit :=
  { lr := fun _ _ => 2
    rl := fun _ _ => 3 }

theorem exampleProfileCaps_survives :
    exampleProfileCaps.prune.lr () () = 2 ∧
    exampleProfileCaps.prune.rl () () = 3 := by
  have h2 : (0 : ℝ≥0) < 2 := zero_lt_two
  have h3 : (0 : ℝ≥0) < 3 := zero_lt_three
  simp [exampleProfileCaps, ProfileCaps.prune, h2, h3]

def ProfileProbe (T : Type*) := {g : T → ℝ≥0 // ∀ t, 0 < g t}

noncomputable def profileObjective {T : Type*} [Fintype T]
    (k : T → T → ℝ≥0) (g : ProfileProbe T) : ℝ≥0 :=
  Finset.univ.sup (fun u => (g.val u)⁻¹ + ∑ v, k u v * g.val v)

noncomputable def profileInfimum {T : Type*} [Fintype T]
    (k : T → T → ℝ≥0) : ℝ≥0 :=
  sInf (Set.range (profileObjective k))

noncomputable def profileScalars {L R : Type*} [Fintype L] [Fintype R]
    (s : ProfileCaps L R) : ℝ :=
  ↑(profileInfimum s.prune.cap)

theorem profileObjective_range_nonempty {T : Type*} [Fintype T]
    (k : T → T → ℝ≥0) :
    (Set.range (profileObjective k)).Nonempty := by
  let g : ProfileProbe T := ⟨fun _ => 1, by intro t; exact zero_lt_one⟩
  exact ⟨profileObjective k g, ⟨g, rfl⟩⟩

theorem profileObjective_bddBelow {T : Type*} [Fintype T]
    (k : T → T → ℝ≥0) :
    BddBelow (Set.range (profileObjective k)) :=
  OrderBot.bddBelow _

theorem profileInfimum_le {T : Type*} [Fintype T]
    (k : T → T → ℝ≥0) (g : ProfileProbe T) :
    profileInfimum k ≤ profileObjective k g := by
  unfold profileInfimum
  exact csInf_le (profileObjective_bddBelow k) ⟨g, rfl⟩

theorem profileScalars_eq_sInf {L R : Type*} [Fintype L] [Fintype R]
    (s : ProfileCaps L R) :
    profileScalars s =
      sInf ((fun x : ℝ≥0 => (x : ℝ)) '' Set.range (profileObjective s.prune.cap)) := by
  unfold profileScalars profileInfimum
  rw [NNReal.coe_sInf]

theorem profileObjective_empty {T : Type*} [Fintype T] [IsEmpty T]
    (k : T → T → ℝ≥0) (g : ProfileProbe T) :
    profileObjective k g = 0 := by
  simp [profileObjective, Finset.sup_empty]

theorem profileInfimum_zero {T : Type*} [Fintype T] :
    profileInfimum (fun (_ : T) (_ : T) => (0 : ℝ≥0)) = 0 := by
  apply bot_unique
  apply le_of_forall_gt_imp_ge_of_dense
  intro e he
  let g : ProfileProbe T := ⟨fun _ => e⁻¹, fun _ => inv_pos.mpr he⟩
  refine (profileInfimum_le (fun (_ : T) (_ : T) => (0 : ℝ≥0)) g).trans ?_
  unfold profileObjective
  apply Finset.sup_le
  intro u hu
  simp [g]


/-- A one-way cap does not leave a two-way active pair after pruning. -/
def oneWayProfile (a : ℝ≥0) : ProfileCaps Unit Unit :=
  ⟨fun _ _ => a, fun _ _ => 0⟩

theorem oneWayProfile_pruned (a : ℝ≥0) :
    profileScalars (oneWayProfile a) = 0 := by
  have h : (oneWayProfile a).prune.cap = 0 := by
    funext u v
    cases u <;> cases v <;> simp [oneWayProfile, ProfileCaps.prune, ProfileCaps.cap]
  rw [profileScalars, h]
  change ((profileInfimum (fun (_ _ : Unit ⊕ Unit) => 0) : ℝ≥0) : ℝ) = 0
  rw [profileInfimum_zero]
  rfl

/-- The corresponding unpruned infimum is strictly positive for a positive one-way cap. -/
theorem oneWayProfile_raw_positive (a : ℝ≥0) (ha : 0 < a) :
    0 < profileInfimum (oneWayProfile a).cap := by
  apply (lt_min ha zero_lt_one).trans_le
  unfold profileInfimum
  apply le_csInf (profileObjective_range_nonempty _)
  rintro _ ⟨g, rfl⟩
  let u : Unit ⊕ Unit := Sum.inl ()
  let v : Unit ⊕ Unit := Sum.inr ()
  have hrow (t : Unit ⊕ Unit) :
      (g.val t)⁻¹ + ∑ z, (oneWayProfile a).cap t z * g.val z ≤
        profileObjective (oneWayProfile a).cap g := by
    unfold profileObjective
    exact Finset.le_sup (f := fun z => (g.val z)⁻¹ + ∑ q, (oneWayProfile a).cap z q * g.val q)
      (Finset.mem_univ t)
  by_cases hy : g.val v ≤ 1
  · have hinv : 1 ≤ (g.val v)⁻¹ := (one_le_inv₀ (g.property v)).mpr hy
    have h := hinv.trans ((le_add_of_nonneg_right (by exact zero_le)).trans (hrow v))
    exact (min_le_right _ _).trans h
  · have hsum : a * g.val v ≤
        ∑ z, (oneWayProfile a).cap u z * g.val z := by
      simpa [u, v, oneWayProfile, ProfileCaps.cap] using
        (Finset.single_le_sum
          (f := fun z => (oneWayProfile a).cap u z * g.val z)
          (fun z _ => zero_le _) (Finset.mem_univ v))
    have ha' : a ≤ a * g.val v := by
      simpa using mul_le_mul_of_nonneg_left (le_of_lt (lt_of_not_ge hy)) (show 0 ≤ a from zero_le)
    exact (min_le_left _ _).trans (ha'.trans (hsum.trans
      ((le_add_of_nonneg_left (by exact zero_le)).trans (hrow u))))

end AnisotropicBarriers
