import MatrixDiscrepancyRawDirectedVarianceCapsAndThePrunedScalarObjective
import MatrixDiscrepancyTypedLocallyFiniteWordTree
import Mathlib.Algebra.Order.Floor.Ring
import Mathlib.Data.Fintype.Sigma

open scoped BigOperators
open scoped NNReal

namespace AnisotropicBarriers

noncomputable def finiteProfileFloor {L R : Type} [Fintype L] [Fintype R]
    (s : ProfileCaps L R) (N : ℕ) (v w : L ⊕ R) : ℕ :=
  ⌊(N : ℝ) * (s.prune.cap v w : ℝ)⌋₊

theorem finiteProfileFloor_le {L R : Type} [Fintype L] [Fintype R]
    (s : ProfileCaps L R) (N : ℕ) (v w : L ⊕ R) :
    (finiteProfileFloor s N v w : ℝ) ≤ (N : ℝ) * (s.prune.cap v w : ℝ) := by
  unfold finiteProfileFloor
  exact Nat.floor_le (by positivity)

theorem finiteProfileFloor_eventually {L R : Type} [Fintype L] [Fintype R]
    (s : ProfileCaps L R) :
    ∃ N₀ : ℕ, 0 < N₀ ∧ ∀ N ≥ N₀, ∀ v w : L ⊕ R,
      s.active v w → 2 ≤ finiteProfileFloor s N v w := by
  classical
  let t : L ⊕ R → L ⊕ R → ℕ := fun v w =>
    if s.active v w then ⌈(2 : ℝ) / (s.prune.cap v w : ℝ)⌉₊ else 0
  let N₀ : ℕ :=
    (Finset.univ : Finset ((L ⊕ R) × (L ⊕ R))).sup (fun p => t p.1 p.2) + 1
  refine ⟨N₀, by simp [N₀], ?_⟩
  intro N hN v w hvw
  have htN : t v w ≤ N := by
    have ht_sup :
        t v w ≤ (Finset.univ : Finset ((L ⊕ R) × (L ⊕ R))).sup
          (fun p : (L ⊕ R) × (L ⊕ R) => t p.1 p.2) := by
      exact Finset.le_sup (f := fun p : (L ⊕ R) × (L ⊕ R) => t p.1 p.2)
        (b := (v,w)) (Finset.mem_univ _)
    have hsup_le :
        (Finset.univ : Finset ((L ⊕ R) × (L ⊕ R))).sup
          (fun p : (L ⊕ R) × (L ⊕ R) => t p.1 p.2) ≤ N := by
      dsimp [N₀] at hN
      exact le_trans (Nat.le_succ _) hN
    exact le_trans ht_sup hsup_le
  have ht_eq : t v w = ⌈(2 : ℝ) / (s.prune.cap v w : ℝ)⌉₊ := by
    simp [t, hvw]
  have hceil : (2 : ℝ) / (s.prune.cap v w : ℝ) ≤ (t v w : ℝ) := by
    rw [ht_eq]
    exact Nat.le_ceil _
  have ht_le : (t v w : ℝ) ≤ (N : ℝ) := by
    exact_mod_cast htN
  have hdiv : (2 : ℝ) / (s.prune.cap v w : ℝ) ≤ (N : ℝ) :=
    le_trans hceil ht_le
  have hcap : 0 < s.prune.cap v w := hvw
  have hs : (0 : ℝ) < (s.prune.cap v w : ℝ) := by
    exact_mod_cast hcap
  have hmul : (2 : ℝ) ≤ (N : ℝ) * (s.prune.cap v w : ℝ) :=
    (div_le_iff₀ hs).mp hdiv
  unfold finiteProfileFloor
  exact Nat.le_floor (by simpa using hmul)

abbrev FloorState (T : Type) (h : ℕ) := Option T × T × Fin (h + 1)

noncomputable def floorParentSlot {T : Type} (parent : Option T) (w : T) : ℕ := by
  classical
  exact if parent = some w then 1 else 0

noncomputable def floorChildCount {L R : Type} [Fintype L] [Fintype R]
    (s : ProfileCaps L R) (N : ℕ) {h : ℕ}
    (v : FloorState (L ⊕ R) h) (w : L ⊕ R) : ℕ := by
  classical
  exact if v.2.2.val = 0 then 0
    else finiteProfileFloor s N v.2.1 w -
      floorParentSlot v.1 w

def floorRootState {L R : Type} (root : L ⊕ R) (h : ℕ) :
    FloorState (L ⊕ R) h :=
  (none, root, ⟨h, by omega⟩)

noncomputable def floorTree {L R : Type} [Fintype L] [Fintype R]
    (s : ProfileCaps L R) (N h : ℕ) (root : L ⊕ R) : treeModel := by
  classical
  letI : Nonempty (FloorState (L ⊕ R) h) := ⟨floorRootState root h⟩
  exact {
    TypeLabel := FloorState (L ⊕ R) h
    Child := fun v => Σ w : L ⊕ R, Fin (floorChildCount s N v w)
    target := fun v e =>
      (some v.2.1, e.1, ⟨v.2.2.val - 1, by
        have hv := v.2.2.isLt
        omega⟩)
    dim := fun _ => 1
    dim_pos := fun _ => by decide
    edge := fun _ _ => 1
  }

theorem floorTree_step_remaining {L R : Type} [Fintype L] [Fintype R]
    (s : ProfileCaps L R) (N h : ℕ) (root : L ⊕ R)
    (v : (floorTree s N h root).TypeLabel)
    (e : (floorTree s N h root).Child v) :
    v.2.2.val = ((floorTree s N h root).target v e).2.2.val + 1 := by
  classical
  have hi : e.2.val < floorChildCount s N v e.1 := e.2.isLt
  have hvpos : 0 < v.2.2.val := by
    by_contra hzero
    have hz : v.2.2.val = 0 := by omega
    have hi0 : e.2.val < 0 := by simpa [floorChildCount, hz] using hi
    omega
  change v.2.2.val = (v.2.2.val - 1) + 1
  omega

theorem floorTree_valid_length {L R : Type} [Fintype L] [Fintype R]
    (s : ProfileCaps L R) (N h : ℕ) (root : L ⊕ R)
    (v : (floorTree s N h root).TypeLabel)
    (xs : List (floorTree s N h root).Step)
    (hv : (floorTree s N h root).Valid v xs) :
    xs.length ≤ v.2.2.val := by
  classical
  induction xs generalizing v with
  | nil =>
      simp
  | cons e xs ih =>
      simp [treeModel.Valid] at hv
      rcases hv with ⟨he, hvtail⟩
      subst v
      have htail : xs.length ≤
          ((floorTree s N h root).target e.1 e.2).2.2.val :=
        ih ((floorTree s N h root).target e.1 e.2) hvtail
      have hstep : e.1.2.2.val =
          ((floorTree s N h root).target e.1 e.2).2.2.val + 1 :=
        floorTree_step_remaining s N h root e.1 e.2
      simp only [List.length_cons]
      omega

theorem finiteProfileFloor_inactive {L R : Type} [Fintype L] [Fintype R]
    (s : ProfileCaps L R) (N : ℕ) {v w : L ⊕ R} (h : ¬ s.active v w) :
    finiteProfileFloor s N v w = 0 := by
  have hz : s.prune.cap v w = 0 := le_antisymm (le_of_not_gt h) bot_le
  simp [finiteProfileFloor, hz]

theorem floorTree_child_active {L R : Type} [Fintype L] [Fintype R]
    (s : ProfileCaps L R) (N h : ℕ) (root : L ⊕ R)
    (v : (floorTree s N h root).TypeLabel) (e : (floorTree s N h root).Child v) :
    s.active v.2.1 e.1 := by
  classical
  by_contra hne
  have hi : e.2.val < floorChildCount s N v e.1 := e.2.isLt
  simp [floorChildCount, finiteProfileFloor_inactive s N hne] at hi

theorem floorTree_leaf_no_child {L R : Type} [Fintype L] [Fintype R]
    (s : ProfileCaps L R) (N h : ℕ) (root : L ⊕ R)
    (v : (floorTree s N h root).TypeLabel) (hv : v.2.2.val = 0) :
    IsEmpty ((floorTree s N h root).Child v) := by
  constructor
  intro e
  have he : e.2.val < floorChildCount s N v e.1 := e.2.isLt
  simp [floorChildCount, hv] at he

theorem floorTree_child_type_equiv {L R : Type} [Fintype L] [Fintype R]
    (s : ProfileCaps L R) (N h : ℕ) (root : L ⊕ R)
    (v : (floorTree s N h root).TypeLabel) (w : L ⊕ R) :
    Nonempty ({e : (floorTree s N h root).Child v // e.1 = w} ≃ Fin (floorChildCount s N v w)) := by
  refine ⟨{
    toFun := fun e => e.property ▸ e.val.2
    invFun := fun k => ⟨⟨w,k⟩,rfl⟩
    left_inv := ?_
    right_inv := fun _ => rfl }⟩
  rintro ⟨⟨u,j⟩,he⟩
  cases he
  rfl

theorem floorTree_childCount_root {L R : Type} [Fintype L] [Fintype R]
    (s : ProfileCaps L R) (N h : ℕ) (root child : L ⊕ R) (hh : 0 < h) :
    floorChildCount s N (floorRootState root h) child = finiteProfileFloor s N root child := by
  simp [floorChildCount, floorRootState, floorParentSlot, Nat.ne_of_gt hh]

theorem floorTree_childCount_nonroot {L R : Type} [Fintype L] [Fintype R]
    (s : ProfileCaps L R) (N h : ℕ) (root : L ⊕ R)
    (v : (floorTree s N h root).TypeLabel) (e : (floorTree s N h root).Child v)
    (w : L ⊕ R) (height : 0 < ((floorTree s N h root).target v e).2.2.val) :
    floorChildCount s N ((floorTree s N h root).target v e) w =
      finiteProfileFloor s N e.1 w - floorParentSlot (some v.2.1) w := by
  classical
  change 0 < v.2.2.val - 1 at height
  by_cases he : v.2.1 = w <;> simp [floorTree, floorChildCount, floorParentSlot, Nat.ne_of_gt height, he]

/-- The finite original root tree with direction-dependent floor degrees.
The incoming parent consumes one slot only in its own type, and depth-zero states are leaves. -/
theorem floorDegrees {L R : Type} [Fintype L] [Fintype R]
    (s : ProfileCaps L R) (h : ℕ) (root : L ⊕ R) :
    ∃ N₀ : ℕ, 0 < N₀ ∧ ∀ N ≥ N₀,
      let T := floorTree s N h root
      (∀ v w, s.active v w → 2 ≤ finiteProfileFloor s N v w) ∧
      Finite (T.Word (floorRootState root h)) ∧
      (∀ a : T.Word (floorRootState root h), T.level a ≤ h) ∧
      (∀ w, 0 < h → floorChildCount s N (floorRootState root h) w =
        finiteProfileFloor s N root w) ∧
      (∀ v (e : T.Child v), s.active v.2.1 e.1) ∧
      (∀ v, v.2.2.val = 0 → IsEmpty (T.Child v)) ∧
      (∀ v (e : T.Child v) w, 0 < (T.target v e).2.2.val →
        floorChildCount s N (T.target v e) w =
          finiteProfileFloor s N e.1 w - floorParentSlot (some v.2.1) w) := by
  classical
  obtain ⟨N₀, hpos, he⟩ := finiteProfileFloor_eventually s
  refine ⟨N₀, hpos, fun N hN => ?_⟩
  dsimp only
  let T := floorTree s N h root
  let v := floorRootState root h
  have hl (a : T.Word v) : T.level a ≤ h := floorTree_valid_length s N h root v a.1 a.2
  letI : Finite (T.Ball v h) := T.ballFinite v h
  have hf : Finite (T.Word v) := Finite.of_injective (β := T.Ball v h)
    (fun a : T.Word v => (⟨a, hl a⟩ : T.Ball v h)) (fun _ _ e => congrArg Subtype.val e)
  exact ⟨he N hN, hf, hl, floorTree_childCount_root s N h root,
    floorTree_child_active s N h root, floorTree_leaf_no_child s N h root,
    floorTree_childCount_nonroot s N h root⟩

theorem floorTree_depthZero {L R : Type} [Fintype L] [Fintype R]
    (s : ProfileCaps L R) (N : ℕ) (root : L ⊕ R) :
    IsEmpty ((floorTree s N 0 root).Child (floorRootState root 0)) :=
  floorTree_leaf_no_child s N 0 root _ rfl

theorem floorTree_asymmetric_example :
    floorChildCount exampleProfileCaps 1 (floorRootState (Sum.inl ()) 1) (Sum.inr ()) = 2 ∧
    floorChildCount exampleProfileCaps 1 (floorRootState (Sum.inr ()) 1) (Sum.inl ()) = 3 := by
  rw [floorTree_childCount_root _ _ _ _ _ (by decide),
    floorTree_childCount_root _ _ _ _ _ (by decide)]
  simp only [finiteProfileFloor, ProfileCaps.cap]
  rw [exampleProfileCaps_survives.1, exampleProfileCaps_survives.2]
  norm_num


end AnisotropicBarriers
