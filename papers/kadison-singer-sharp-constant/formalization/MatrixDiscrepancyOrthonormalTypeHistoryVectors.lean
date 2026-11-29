import MatrixDiscrepancyFloorDegreesAndParentSubtraction
import MatrixDiscrepancyIdealWeightedScalarTreeAndItsHistories

open scoped BigOperators

namespace AnisotropicBarriers

variable {L R : Type} [Fintype L] [Fintype R]

def floorProfileTargets (s : ProfileCaps L R) (N h : ℕ) (root : L ⊕ R)
    (xs : List (floorTree s N h root).Step) : List (L ⊕ R) :=
  xs.map (fun e => e.2.1)

theorem floorProfileTargets_valid
    (s : ProfileCaps L R) (N h : ℕ) (root : L ⊕ R)
    (v : (floorTree s N h root).TypeLabel)
    (xs : List (floorTree s N h root).Step)
    (hx : (floorTree s N h root).Valid v xs) :
    profileHistoryValid s v.2.1 (floorProfileTargets s N h root xs) := by
  induction xs generalizing v with
  | nil =>
      cases hx
      constructor
  | cons e xs ih =>
      cases hx
      rename_i hsrc htail
      subst v
      constructor
      · simpa using floorTree_child_active s N h root e.1 e.2
      · exact ih _ htail

def floorProfileHistory (s : ProfileCaps L R) (N h : ℕ) (root : L ⊕ R) :
    (floorTree s N h root).Ball (floorRootState root h) h → profileHistoryBall s root h := by
  intro b
  refine ⟨⟨floorProfileTargets s N h root b.val.val, ?_⟩, ?_⟩
  · exact floorProfileTargets_valid s N h root (floorRootState root h) b.val.val b.val.property
  · change (b.val.val.map _).length ≤ h
    rw [List.length_map]
    exact b.property

lemma floorProfileTargets_exists
    (s : ProfileCaps L R) (N h : ℕ) (root : L ⊕ R)
    (hN : ∀ a b, s.active a b → 2 ≤ finiteProfileFloor s N a b)
    (v : (floorTree s N h root).TypeLabel)
    (xs : List (L ⊕ R))
    (hx : profileHistoryValid s v.2.1 xs)
    (hlen : xs.length ≤ v.2.2.val) :
    ∃ ys : List (floorTree s N h root).Step,
      (floorTree s N h root).Valid v ys ∧
        floorProfileTargets s N h root ys = xs := by
  induction xs generalizing v with
  | nil =>
      refine ⟨[], by constructor, by simp [floorProfileTargets]⟩
  | cons w xs ih =>
      change s.active v.2.1 w ∧ profileHistoryValid s w xs at hx
      simp only [List.length_cons] at hlen
      have hpos : 0 < v.2.2.val := by omega
      have hslot : floorParentSlot v.1 w ≤ 1 := by
        classical
        unfold floorParentSlot
        split <;> omega
      have hcount : 0 < floorChildCount s N v w := by
        unfold floorChildCount
        rw [ite_eq_right hpos.ne']
        have hfloor : 2 ≤ finiteProfileFloor s N v.2.1 w := hN v.2.1 w hx.1
        omega
      let e : (floorTree s N h root).Child v := ⟨w, ⟨0, hcount⟩⟩
      let u := (floorTree s N h root).target v e
      have hstep := floorTree_step_remaining s N h root v e
      have hx' : profileHistoryValid s u.2.1 xs := hx.2
      have hlen_tail : xs.length ≤ u.2.2.val := by
        change v.2.2.val = u.2.2.val + 1 at hstep
        omega
      obtain ⟨ys, hvalid, hprojection⟩ := ih u hx' hlen_tail
      refine ⟨⟨v, e⟩ :: ys, ⟨rfl, hvalid⟩, ?_⟩
      change w :: floorProfileTargets s N h root ys = w :: xs
      rw [hprojection]

theorem floorProfileHistory_surjective
    (s : ProfileCaps L R) (N h : ℕ) (root : L ⊕ R)
    (hN : ∀ v w, s.active v w → 2 ≤ finiteProfileFloor s N v w) :
    Function.Surjective (floorProfileHistory s N h root) := by
  intro x
  obtain ⟨ys, hvalid, hprojection⟩ :=
    floorProfileTargets_exists s N h root hN (floorRootState root h) x.val.val
      x.val.property x.property
  have hlen_ys : ys.length ≤ h := by
    have hlen_eq := congrArg List.length hprojection
    simp only [floorProfileTargets, List.length_map] at hlen_eq
    rw [hlen_eq]
    exact x.property
  refine ⟨⟨⟨ys, hvalid⟩, hlen_ys⟩, ?_⟩
  apply Subtype.ext
  apply Subtype.ext
  exact hprojection

noncomputable instance floorProfileBallFintype (s : ProfileCaps L R) (N h : ℕ)
    (root : L ⊕ R) :
    Fintype ((floorTree s N h root).Ball (floorRootState root h) h) := by
  letI := (floorTree s N h root).ballFinite (floorRootState root h) h
  exact Fintype.ofFinite _

noncomputable def floorHistoryClass (s : ProfileCaps L R) (N h : ℕ) (root : L ⊕ R)
    (x : profileHistoryBall s root h) :
    Finset ((floorTree s N h root).Ball (floorRootState root h) h) := by
  classical
  exact Finset.univ.filter (fun v => floorProfileHistory s N h root v = x)

noncomputable def floorHistoryIndicator (s : ProfileCaps L R) (N h : ℕ) (root : L ⊕ R)
    (x : profileHistoryBall s root h) :
    EuclideanSpace ℝ ((floorTree s N h root).Ball (floorRootState root h) h) := by
  classical
  exact WithLp.toLp 2 (fun v =>
    if v ∈ floorHistoryClass s N h root x then
      (Real.sqrt ((floorHistoryClass s N h root x).card : ℝ))⁻¹
    else 0)

theorem floorHistoryClass_nonempty (s : ProfileCaps L R) (N h : ℕ) (root : L ⊕ R)
    (hN : ∀ v w, s.active v w → 2 ≤ finiteProfileFloor s N v w)
    (x : profileHistoryBall s root h) :
    (floorHistoryClass s N h root x).Nonempty := by
  classical
  obtain ⟨v, hv⟩ := floorProfileHistory_surjective s N h root hN x
  exact ⟨v, by simp [floorHistoryClass, hv]⟩

lemma floorHistoryIndicator_self
    (s : ProfileCaps L R) (N h : ℕ) (root : L ⊕ R)
    (hN : ∀ v w, s.active v w → 2 ≤ finiteProfileFloor s N v w)
    (x : profileHistoryBall s root h) :
    inner ℝ (floorHistoryIndicator s N h root x)
      (floorHistoryIndicator s N h root x) = 1 := by
  classical
  let C := floorHistoryClass s N h root x
  let a := (Real.sqrt (C.card : ℝ))⁻¹
  have hCcard : 0 < C.card := by
    dsimp [C]
    exact Finset.card_pos.mpr (floorHistoryClass_nonempty s N h root hN x)
  have hCpos : 0 < (C.card : ℝ) := by
    exact_mod_cast hCcard
  have hInd :
      floorHistoryIndicator s N h root x =
        WithLp.toLp 2 (fun v => if v ∈ C then a else 0) := by
    simp [floorHistoryIndicator, C, a]
  rw [hInd]
  rw [EuclideanSpace.inner_toLp_toLp]
  simp only [dotProduct, star_trivial]
  have hsum :
      (∑ v, (if v ∈ C then a else 0) * (if v ∈ C then a else 0)) =
        ∑ v, if v ∈ C then a * a else 0 := by
    refine Finset.sum_congr rfl ?_
    intro v _
    by_cases hv : v ∈ C <;> simp [hv]
  rw [hsum]
  rw [← Finset.sum_filter]
  have hfilter : (Finset.univ.filter (fun v => v ∈ C)) = C := by
    ext v
    simp
  rw [hfilter]
  simp only [Finset.sum_const, nsmul_eq_mul]
  have ha2 : a * a = 1 / (C.card : ℝ) := by
    calc
      a * a = ((Real.sqrt (C.card : ℝ))⁻¹) ^ 2 := by
        simp [a, pow_two]
      _ = ((Real.sqrt (C.card : ℝ)) ^ 2)⁻¹ := by
        simp [inv_pow]
      _ = (C.card : ℝ)⁻¹ := by
        rw [Real.sq_sqrt (show 0 ≤ (C.card : ℝ) from hCpos.le)]
      _ = 1 / (C.card : ℝ) := by
        rw [one_div]
  rw [ha2]
  field_simp [hCpos.ne']

theorem floorHistoryIndicator_orthonormal
    (s : ProfileCaps L R) (N h : ℕ) (root : L ⊕ R)
    (hN : ∀ v w, s.active v w → 2 ≤ finiteProfileFloor s N v w) :
    Orthonormal ℝ (floorHistoryIndicator s N h root) := by
  classical
  rw [orthonormal_iff_ite]
  intro x y
  by_cases hxy : x = y
  · subst y
    simpa using floorHistoryIndicator_self s N h root hN x
  · rw [if_neg hxy]
    unfold floorHistoryIndicator
    rw [EuclideanSpace.inner_toLp_toLp]
    simp only [dotProduct, star_trivial]
    apply Finset.sum_eq_zero
    intro v hv
    by_cases hx : v ∈ floorHistoryClass s N h root x
    · by_cases hy : v ∈ floorHistoryClass s N h root y
      · exfalso
        have hx' : floorProfileHistory s N h root v = x := by
          simpa [floorHistoryClass] using hx
        have hy' : floorProfileHistory s N h root v = y := by
          simpa [floorHistoryClass] using hy
        exact hxy (hx'.symm.trans hy')
      · simp [hx, hy]
    · simp [hx]

theorem historySpace (s : ProfileCaps L R) (root : L ⊕ R) (h : ℕ) :
    ∃ N₀ : ℕ, 0 < N₀ ∧ ∀ N ≥ N₀,
      Function.Surjective (floorProfileHistory s N h root) ∧
        Orthonormal ℝ (floorHistoryIndicator s N h root) := by
  obtain ⟨N₀, hN₀pos, hN₀⟩ := finiteProfileFloor_eventually s
  refine ⟨N₀, hN₀pos, ?_⟩
  intro N hN
  have hbound : ∀ v w, s.active v w → 2 ≤ finiteProfileFloor s N v w :=
    hN₀ N hN
  exact ⟨floorProfileHistory_surjective s N h root hbound,
    floorHistoryIndicator_orthonormal s N h root hbound⟩

theorem floorProfileHistory_depth_zero (s : ProfileCaps L R) (N : ℕ)
    (root : L ⊕ R)
    (x : (floorTree s N 0 root).Ball (floorRootState root 0) 0) :
    (floorProfileHistory s N 0 root x).val.val = [] := by
  have hlen : (floorProfileHistory s N 0 root x).val.val.length = 0 :=
    Nat.le_zero.mp (floorProfileHistory s N 0 root x).property
  simpa [List.length_eq_zero_iff] using hlen

theorem floorProfileHistory_same_terminal :
    let s : ProfileCaps (Fin 2) Unit := ⟨fun _ _ => 1, fun _ _ => 1⟩;
    let root : Fin 2 ⊕ Unit := .inr ();
    ∃ N : ℕ, ∃ x y : (floorTree s N 2 root).Ball (floorRootState root 2) 2,
      floorProfileHistory s N 2 root x ≠ floorProfileHistory s N 2 root y ∧
      (floorProfileHistory s N 2 root x).val.val.getLast? = some root ∧
      (floorProfileHistory s N 2 root y).val.val.getLast? = some root := by
  dsimp only
  let s : ProfileCaps (Fin 2) Unit := ⟨fun _ _ => 1, fun _ _ => 1⟩
  let root : Fin 2 ⊕ Unit := .inr ()
  have hmain :
      ∃ N : ℕ, ∃ x y : (floorTree s N 2 root).Ball (floorRootState root 2) 2,
        floorProfileHistory s N 2 root x ≠ floorProfileHistory s N 2 root y ∧
        (floorProfileHistory s N 2 root x).val.val.getLast? = some root ∧
        (floorProfileHistory s N 2 root y).val.val.getLast? = some root := by
    have hval0 : profileHistoryValid s root [Sum.inl (0 : Fin 2), root] := by
      simp [profileHistoryValid, ProfileCaps.active, ProfileCaps.prune,
        ProfileCaps.cap, s, root]
    have hval1 : profileHistoryValid s root [Sum.inl (1 : Fin 2), root] := by
      simp [profileHistoryValid, ProfileCaps.active, ProfileCaps.prune,
        ProfileCaps.cap, s, root]
    let x0 : profileHistoryBall s root 2 :=
      ⟨⟨[Sum.inl (0 : Fin 2), root], hval0⟩, by simp⟩
    let y0 : profileHistoryBall s root 2 :=
      ⟨⟨[Sum.inl (1 : Fin 2), root], hval1⟩, by simp⟩
    have hne : x0 ≠ y0 := by
      intro h
      have hlist := congrArg (fun t : profileHistoryBall s root 2 => t.val.val) h
      simpa [x0, y0] using hlist
    obtain ⟨N₀, _hN₀pos, hN₀⟩ := historySpace s root 2
    have hsurj : Function.Surjective (floorProfileHistory s N₀ 2 root) :=
      (hN₀ N₀ le_rfl).1
    obtain ⟨x, hx⟩ := hsurj x0
    obtain ⟨y, hy⟩ := hsurj y0
    refine ⟨N₀, x, y, ?_, ?_, ?_⟩
    · rw [hx, hy]
      exact hne
    · rw [hx]
      simp [x0, root]
    · rw [hy]
      simp [y0, root]
  simpa [s, root] using hmain

end AnisotropicBarriers
