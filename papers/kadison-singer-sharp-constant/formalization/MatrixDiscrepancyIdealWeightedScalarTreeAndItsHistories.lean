import MatrixDiscrepancyRawDirectedVarianceCapsAndThePrunedScalarObjective
import MatrixDiscrepancyTypedLocallyFiniteWordTree
import Mathlib.Analysis.SpecialFunctions.Sqrt

open Matrix
open scoped BigOperators NNReal
namespace AnisotropicBarriers
noncomputable section
local instance (α : Type*) : DecidableEq α := Classical.decEq α
local instance (p : Prop) : Decidable p := Classical.propDecidable p

variable {L R : Type} [Fintype L] [Fintype R] [DecidableEq L] [DecidableEq R]



def profileScalarTreeModel (s : ProfileCaps L R) (root : L ⊕ R) : treeModel where
  TypeLabel := L ⊕ R
  typeNonempty := ⟨root⟩
  Child := fun v => {w : L ⊕ R // s.active v w}
  childFintype := by
    intro v
    classical
    infer_instance
  childDecidableEq := by
    intro v
    classical
    infer_instance
  target := fun _ w => w.val
  dim := fun _ => 1
  dim_pos := fun _ => by decide
  edge := fun v w _ _ => (Real.sqrt (s.prune.cap v w.val : ℝ) : ℂ)

@[simp] theorem profileScalarTree_target (s : ProfileCaps L R) (root : L ⊕ R)
    (v : L ⊕ R) (w : (profileScalarTreeModel s root).Child v) :
    (profileScalarTreeModel s root).target v w = w.val := rfl

@[simp] theorem profileScalarTree_edge (s : ProfileCaps L R) (root : L ⊕ R)
    (v : L ⊕ R) (w : (profileScalarTreeModel s root).Child v) (i j : Fin 1) :
    (profileScalarTreeModel s root).edge v w i j =
      (Real.sqrt (s.prune.cap v w.val : ℝ) : ℂ) := rfl

/-- The parent-directed adjoint has the same real amplitude as that edge;
the distinct opposite directed cap is used for the opposite child type. -/
theorem profileScalarTree_edge_adjoint (s : ProfileCaps L R) (root : L ⊕ R)
    (v : L ⊕ R) (w : (profileScalarTreeModel s root).Child v) (i j : Fin 1) :
    ((profileScalarTreeModel s root).edge v w)ᴴ i j =
      (Real.sqrt (s.prune.cap v w.val : ℝ) : ℂ) := by
  change star ((Real.sqrt (s.prune.cap v w.val : ℝ) : ℝ) : ℂ) = _
  simp

/-- Edge labels are exactly active targets and hence have no multiplicity. -/
theorem profileScalarTree_children_unique (s : ProfileCaps L R) (root : L ⊕ R)
    (v : L ⊕ R) : Function.Injective ((profileScalarTreeModel s root).target v) :=
  Subtype.val_injective

theorem profileScalarTree_active_reverse (s : ProfileCaps L R) (root : L ⊕ R)
    (v : L ⊕ R) (w : (profileScalarTreeModel s root).Child v) : s.active w.val v :=
  (s.active_symm v w.val).mp w.property

/-- A history contains all successive types after the root, not just its terminal type. -/
def profileHistoryValid (s : ProfileCaps L R) : (L ⊕ R) → List (L ⊕ R) → Prop
  | _, [] => True
  | v, w :: rest => s.active v w ∧ profileHistoryValid s w rest

def profileHistory (s : ProfileCaps L R) (root : L ⊕ R) :=
  {xs : List (L ⊕ R) // profileHistoryValid s root xs}

 
def profileHistorySteps (s : ProfileCaps L R) (root : L ⊕ R) :
    (v : L ⊕ R) → (xs : List (L ⊕ R)) → profileHistoryValid s v xs →
      List (profileScalarTreeModel s root).Step
  | _, [], _ => []
  | v, w :: xs, h => ⟨v, ⟨w, h.1⟩⟩ :: profileHistorySteps s root w xs h.2

theorem profileHistorySteps_valid (s : ProfileCaps L R) (root : L ⊕ R)
    (v : L ⊕ R) (xs : List (L ⊕ R)) (h : profileHistoryValid s v xs) :
    (profileScalarTreeModel s root).Valid v (profileHistorySteps s root v xs h) := by
  induction xs generalizing v with
  | nil => trivial
  | cons a xs ih => exact ⟨rfl, ih a h.2⟩

def profileHistoryToWord (s : ProfileCaps L R) (root : L ⊕ R)
    (xs : profileHistory s root) : (profileScalarTreeModel s root).Word root :=
  ⟨profileHistorySteps s root root xs.val xs.property,
    profileHistorySteps_valid s root root xs.val xs.property⟩

/-- Extract successive target types from a source-labelled edge word. -/
def profileWordTargets (s : ProfileCaps L R) (root : L ⊕ R)
    (xs : List (profileScalarTreeModel s root).Step) : List (L ⊕ R) :=
  xs.map (fun e => e.2.val)

theorem profileWordTargets_valid (s : ProfileCaps L R) (root : L ⊕ R)
    (v : L ⊕ R) (xs : List (profileScalarTreeModel s root).Step)
    (h : (profileScalarTreeModel s root).Valid v xs) :
    profileHistoryValid s v (profileWordTargets s root xs) := by
  induction xs generalizing v with
  | nil => trivial
  | cons a xs ih =>
    rcases a with ⟨t, ⟨w, hw⟩⟩
    have ht : t = v := h.1
    subst t
    exact ⟨hw, ih w h.2⟩

def profileWordToHistory (s : ProfileCaps L R) (root : L ⊕ R)
    (w : (profileScalarTreeModel s root).Word root) : profileHistory s root :=
  ⟨profileWordTargets s root w.val, profileWordTargets_valid s root root w.val w.property⟩

@[simp] theorem profileTargets_historySteps (s : ProfileCaps L R) (root v : L ⊕ R)
    (xs : List (L ⊕ R)) (h : profileHistoryValid s v xs) :
    profileWordTargets s root (profileHistorySteps s root v xs h) = xs := by
  induction xs generalizing v with
  | nil => rfl
  | cons a xs ih =>
    change a :: profileWordTargets s root (profileHistorySteps s root a xs h.2) = a :: xs
    rw [ih]

/-- Every word is exactly its entire target-type history. -/
theorem profileSteps_wordTargets (s : ProfileCaps L R) (root v : L ⊕ R)
    (xs : List (profileScalarTreeModel s root).Step)
    (h : (profileScalarTreeModel s root).Valid v xs) :
    profileHistorySteps s root v (profileWordTargets s root xs)
      (profileWordTargets_valid s root v xs h) = xs := by
  induction xs generalizing v with
  | nil => rfl
  | cons a xs ih =>
    rcases a with ⟨t, ⟨w, hw⟩⟩
    have ht : t = v := h.1
    subst t
    change ⟨v, ⟨w, _⟩⟩ :: profileHistorySteps s root w (profileWordTargets s root xs) _ =
      ⟨v, ⟨w, hw⟩⟩ :: xs
    congr 1
    exact ih w h.2

def profileHistoryEquiv (s : ProfileCaps L R) (root : L ⊕ R) :
    profileHistory s root ≃ (profileScalarTreeModel s root).Word root where
  toFun := profileHistoryToWord s root
  invFun := profileWordToHistory s root
  left_inv xs := Subtype.ext (profileTargets_historySteps s root root xs.val xs.property)
  right_inv w := Subtype.ext (profileSteps_wordTargets s root root w.val w.property)

/-- The physical edge amplitude is the positive square root of its directed cap. -/
theorem profileScalarTree_edge_square (s : ProfileCaps L R) (root v : L ⊕ R)
    (w : (profileScalarTreeModel s root).Child v) (i j : Fin 1) :
    ((profileScalarTreeModel s root).edge v w i j) ^ 2 = (s.prune.cap v w.val : ℂ) := by
  change ((Real.sqrt (s.prune.cap v w.val : ℝ) : ℂ) ^ 2) = _
  rw [← Complex.ofReal_pow, Real.sq_sqrt (NNReal.coe_nonneg _)]

/-- Every edge changes sides of the bipartition. -/
def profileSide : L ⊕ R → Bool
  | Sum.inl _ => false
  | Sum.inr _ => true

theorem profileActive_opposite (s : ProfileCaps L R) (v w : L ⊕ R)
    (h : s.active v w) : profileSide v ≠ profileSide w := by
  cases v <;> cases w <;> simp_all [profileSide, ProfileCaps.active, ProfileCaps.cap]

theorem profileHistory_alternates (s : ProfileCaps L R) (root : L ⊕ R)
    (xs : profileHistory s root) :
    (root :: xs.val).IsChain (fun v w => profileSide v ≠ profileSide w) := by
  have h (v : L ⊕ R) (ys : List (L ⊕ R)) (hy : profileHistoryValid s v ys) :
      (v :: ys).IsChain (fun a b => profileSide a ≠ profileSide b) := by
    induction ys generalizing v with
    | nil => simp
    | cons a ys ih =>
      rw [List.isChain_cons_cons]
      exact ⟨profileActive_opposite s v a hy.1, ih a hy.2⟩
  exact h root xs.val xs.property

/-- Every truncation of a valid full history is itself a valid rooted history. -/
theorem profileHistory_valid_take (s : ProfileCaps L R) (v : L ⊕ R)
    (xs : List (L ⊕ R)) (h : profileHistoryValid s v xs) (k : ℕ) :
    profileHistoryValid s v (xs.take k) := by
  induction xs generalizing v k with
  | nil => simp [profileHistoryValid]
  | cons a xs ih =>
    cases k with
    | zero => trivial
    | succ k => exact ⟨h.1, ih a h.2 k⟩

/-- A finite-depth vertex is the full history together with its depth bound. -/
def profileHistoryBall (s : ProfileCaps L R) (root : L ⊕ R) (k : ℕ) :=
  {xs : profileHistory s root // xs.val.length ≤ k}

theorem profileHistorySteps_length (s : ProfileCaps L R) (root v : L ⊕ R)
    (xs : List (L ⊕ R)) (h : profileHistoryValid s v xs) :
    (profileHistorySteps s root v xs h).length = xs.length := by
  induction xs generalizing v with
  | nil => rfl
  | cons a xs ih => simp only [profileHistorySteps, List.length_cons, ih]



def profileHistoryBallEquiv (s : ProfileCaps L R) (root : L ⊕ R) (k : ℕ) :
    profileHistoryBall s root k ≃ (profileScalarTreeModel s root).Ball root k where
  toFun xs := ⟨profileHistoryToWord s root xs.val, by
    change (profileHistorySteps s root root xs.val.val xs.val.property).length ≤ k
    rw [profileHistorySteps_length]
    exact xs.property⟩
  invFun w := ⟨profileWordToHistory s root w.val, by
    change (profileWordTargets s root w.val.val).length ≤ k
    have hw : w.val.val.length ≤ k := w.property
    simpa only [profileWordTargets, List.length_map] using hw⟩
  left_inv xs := by
    apply Subtype.ext
    exact (profileHistoryEquiv s root).left_inv xs.val
  right_inv w := by
    apply Subtype.ext
    exact (profileHistoryEquiv s root).right_inv w.val

/-- Every history ball is finite, with no quotient by terminal type. -/
instance profileHistoryBall_finite (s : ProfileCaps L R) (root : L ⊕ R) (k : ℕ) :
    Finite (profileHistoryBall s root k) := by
  let T := profileScalarTreeModel s root
  letI : Finite (T.Ball root k) := T.ballFinite root k
  exact Finite.of_injective (profileHistoryBallEquiv s root k) (profileHistoryBallEquiv s root k).injective

 
theorem profileScalarTree_profileScalars (s : ProfileCaps L R) :
    profileScalars s = ((profileInfimum (fun v w : L ⊕ R =>
      if s.active v w then s.prune.cap v w else 0) : ℝ≥0) : ℝ) := by
  have h : (fun v w : L ⊕ R => if s.active v w then s.prune.cap v w else 0) = s.prune.cap := by
    funext v w
    by_cases ha : s.active v w
    · simp [ha]
    · change ¬ 0 < s.prune.cap v w at ha
      have hz : s.prune.cap v w = 0 := le_antisymm (not_lt.mp ha) bot_le
      simp [ha, hz]
  rw [h]
  rfl

/-- A root with no active outgoing cap has exactly the empty history. -/
theorem profileHistory_isolated (s : ProfileCaps L R) (root : L ⊕ R)
    (h : ∀ v, ¬s.active root v) (xs : profileHistory s root) : xs.val = [] := by
  cases hxs : xs.val with
  | nil => rfl
  | cons a rest =>
    have hv := xs.property
    rw [hxs] at hv
    exact (h a hv.1).elim

/-- Arbitrary unequal positive caps survive pruning in their directed order. -/
example (a b : ℝ≥0) (ha : 0 < a) (hb : 0 < b) (hne : a ≠ b) :
    let s : ProfileCaps Unit Unit := ⟨fun _ _ => a, fun _ _ => b⟩
    let root : Unit ⊕ Unit := Sum.inl ()
    ∃ e : (profileScalarTreeModel s root).Child root,
      e.val = Sum.inr () ∧ s.prune.cap root e.val = a ∧
      s.prune.cap e.val root = b ∧
      (∀ i j : Fin 1, (profileScalarTreeModel s root).edge root e i j =
        (Real.sqrt (a : ℝ) : ℂ)) := by
  dsimp only
  let s : ProfileCaps Unit Unit := ⟨fun _ _ => a, fun _ _ => b⟩
  let root : Unit ⊕ Unit := Sum.inl ()
  have h : s.active root (Sum.inr ()) := by
    simp [s, root, ProfileCaps.active, ProfileCaps.cap, ProfileCaps.prune, ha, hb]
  let e : (profileScalarTreeModel s root).Child root := ⟨Sum.inr (), h⟩
  refine ⟨e, rfl, ?_, ?_, ?_⟩
  · simp [e, s, root, ProfileCaps.cap, ProfileCaps.prune, ha, hb]
  · simp [e, s, root, ProfileCaps.cap, ProfileCaps.prune, ha, hb]
  · intro i j
    simpa [e, s, root, ProfileCaps.cap, ProfileCaps.prune, ha, hb] using
      profileScalarTree_edge s root root e i j

/-- A one-way cap is pruned, so its rooted history is necessarily empty. -/
example (a : ℝ≥0) (xs : profileHistory (oneWayProfile a) (Sum.inl ())) : xs.val = [] := by
  apply profileHistory_isolated
  intro v
  cases v <;> simp [ProfileCaps.active, ProfileCaps.cap, ProfileCaps.prune, oneWayProfile]

private def twoHistoryCaps : ProfileCaps Unit (Fin 2) where
  lr _ r := if r = 0 then 2 else 3
  rl r _ := if r = 0 then 5 else 7

private theorem twoHistory_active (r : Fin 2) :
    twoHistoryCaps.active (Sum.inl ()) (Sum.inr r) := by
  fin_cases r <;> norm_num [twoHistoryCaps, ProfileCaps.active, ProfileCaps.cap, ProfileCaps.prune]

/-- Different predecessors remain different vertices even with the same terminal type. -/
example :
    let root : Unit ⊕ Fin 2 := Sum.inl ()
    let T := profileScalarTreeModel twoHistoryCaps root
    ∃ x y : T.Word root, x ≠ y ∧ T.vertexType x = T.vertexType y ∧
      T.level x = 2 ∧ T.level y = 2 := by
  dsimp only
  let root : Unit ⊕ Fin 2 := Sum.inl ()
  let T := profileScalarTreeModel twoHistoryCaps root
  let h0 : profileHistoryValid twoHistoryCaps root [Sum.inr 0, Sum.inl ()] :=
    ⟨twoHistory_active 0, (twoHistoryCaps.active_symm _ _).mp (twoHistory_active 0), trivial⟩
  let h1 : profileHistoryValid twoHistoryCaps root [Sum.inr 1, Sum.inl ()] :=
    ⟨twoHistory_active 1, (twoHistoryCaps.active_symm _ _).mp (twoHistory_active 1), trivial⟩
  let x : profileHistory twoHistoryCaps root := ⟨_, h0⟩
  let y : profileHistory twoHistoryCaps root := ⟨_, h1⟩
  have hxy : x ≠ y := by
    intro h
    have hh := congrArg Subtype.val h
    have hh' : (0 : Fin 2) = 1 := by
      have hhead := congrArg List.head? hh
      simpa [x, y] using hhead
    exact (by decide : (0 : Fin 2) ≠ 1) hh'
  refine ⟨profileHistoryEquiv twoHistoryCaps root x, profileHistoryEquiv twoHistoryCaps root y,
    fun h => hxy ((profileHistoryEquiv twoHistoryCaps root).injective h), ?_, ?_, ?_⟩
  · rfl
  · rfl
  · rfl

end
end AnisotropicBarriers
