import MatrixDiscrepancyHermitianSpacesAndLoewnerOrder
import Mathlib.Data.Set.Finite.List

open Matrix

namespace AnisotropicBarriers

/-- A finite collection of types, with finitely many separately labelled child
copies at each type, positive internal dimensions, and a rectangular map on
every oriented edge. Distinct labels remain distinct even when targets agree. -/
structure treeModel where
  TypeLabel : Type
  [typeFintype : Fintype TypeLabel]
  [typeDecidableEq : DecidableEq TypeLabel]
  [typeNonempty : Nonempty TypeLabel]
  Child : TypeLabel → Type
  [childFintype : ∀ v, Fintype (Child v)]
  [childDecidableEq : ∀ v, DecidableEq (Child v)]
  target : (v : TypeLabel) → Child v → TypeLabel
  dim : TypeLabel → ℕ
  dim_pos : ∀ v, 0 < dim v
  edge : (v : TypeLabel) → (e : Child v) →
    Matrix (Fin (dim (target v e))) (Fin (dim v)) ℂ

attribute [instance] treeModel.typeFintype treeModel.typeDecidableEq treeModel.typeNonempty
attribute [instance] treeModel.childFintype treeModel.childDecidableEq

namespace treeModel

variable (T : treeModel)

/-- An edge label remembers its source, not merely its target. -/
abbrev Step := Σ v : T.TypeLabel, T.Child v

/-- Type reached after reading the edges, on well-typed words. -/
def endpoint (v : T.TypeLabel) : List T.Step → T.TypeLabel
  | [] => v
  | e :: es => endpoint (T.target e.1 e.2) es

/-- Consecutive source and target types must match, starting at the root type. -/
def Valid (v : T.TypeLabel) : List T.Step → Prop
  | [] => True
  | e :: es => e.1 = v ∧ Valid (T.target e.1 e.2) es

/-- A vertex is an actual prefix-coded valid finite word. -/
def Word (v : T.TypeLabel) := {w : List T.Step // T.Valid v w}

instance wordCountable (v : T.TypeLabel) : Countable (T.Word v) :=
  inferInstanceAs (Countable {w : List T.Step // T.Valid v w})

/-- Internal complex Hilbert space attached to a type. -/
abbrev Fiber (v : T.TypeLabel) := EuclideanSpace ℂ (Fin (T.dim v))

instance fiberNontrivial (v : T.TypeLabel) : Nontrivial (T.Fiber v) := by
  letI : Nonempty (Fin (T.dim v)) := ⟨⟨0, T.dim_pos v⟩⟩
  infer_instance

/-- The specified edge matrix as a bounded map between its genuine fibres. -/
noncomputable def edgeMap (v : T.TypeLabel) (e : T.Child v) :
    T.Fiber v →L[ℂ] T.Fiber (T.target v e) :=
  (Matrix.toEuclideanLin.trans LinearMap.toContinuousLinearMap) (T.edge v e)

/-- In coordinates, the edge map acts by the prescribed matrix. -/
theorem edgeMap_apply (v : T.TypeLabel) (e : T.Child v) (x : T.Fiber v) :
    WithLp.ofLp (T.edgeMap v e x) = T.edge v e *ᵥ WithLp.ofLp x := by
  change WithLp.ofLp (Matrix.toEuclideanLin (T.edge v e) x) = _
  rw [Matrix.ofLp_toLpLin]
  rfl

/-- Pull back the Hermitian probe on the child fibre along this labelled edge. -/
noncomputable def edgeProbePullback (v : T.TypeLabel) (e : T.Child v)
    (G : matrixModel (Fin (T.dim (T.target v e)))) : matrixModel (Fin (T.dim v)) :=
  ⟨(T.edge v e)ᴴ * G.val * T.edge v e,
    Matrix.isHermitian_conjTranspose_mul_mul (T.edge v e) G.property⟩

/-- The unique empty word at a chosen root. -/
def root (v : T.TypeLabel) : T.Word v := ⟨[], trivial⟩

/-- Type of the Hilbert-space fibre at a vertex. -/
def vertexType {v : T.TypeLabel} (w : T.Word v) : T.TypeLabel := T.endpoint v w.1

/-- Graph distance from the root. -/
def level {v : T.TypeLabel} (w : T.Word v) : ℕ := w.1.length

@[simp] theorem level_root (v : T.TypeLabel) : T.level (T.root v) = 0 := rfl
@[simp] theorem vertexType_root (v : T.TypeLabel) : T.vertexType (T.root v) = v := rfl

@[simp] theorem endpoint_append (v : T.TypeLabel) (xs ys : List T.Step) :
    T.endpoint v (xs ++ ys) = T.endpoint (T.endpoint v xs) ys := by
  induction xs generalizing v with
  | nil => rfl
  | cons e es ih => simpa [endpoint] using ih (T.target e.1 e.2)

theorem valid_append (v : T.TypeLabel) (xs ys : List T.Step) :
    T.Valid v (xs ++ ys) ↔ T.Valid v xs ∧ T.Valid (T.endpoint v xs) ys := by
  induction xs generalizing v with
  | nil => simp [Valid, endpoint]
  | cons e es ih => simp [Valid, endpoint, ih, and_assoc]

/-- Appending any labelled child gives the corresponding distinct child vertex. -/
def child {v : T.TypeLabel} (w : T.Word v) (e : T.Child (T.vertexType w)) : T.Word v :=
  ⟨w.1 ++ [⟨T.vertexType w, e⟩],
    (T.valid_append v w.1 _).2 ⟨w.2, by simp [Valid, vertexType]⟩⟩

@[simp] theorem level_child {v : T.TypeLabel} (w : T.Word v)
    (e : T.Child (T.vertexType w)) : T.level (T.child w e) = T.level w + 1 := by
  simp [level, child]

@[simp] theorem vertexType_child {v : T.TypeLabel} (w : T.Word v)
    (e : T.Child (T.vertexType w)) : T.vertexType (T.child w e) = T.target (T.vertexType w) e := by
  simp [vertexType, child, endpoint]

/-- Every prefix of a valid word is valid. -/
theorem valid_take (v : T.TypeLabel) (xs : List T.Step) (h : T.Valid v xs) (k : ℕ) :
    T.Valid v (xs.take k) := by
  have hp := (T.valid_append v (xs.take k) (xs.drop k)).mp (by simpa using h)
  exact hp.1

/-- The parent is obtained by deleting the final edge; the root has none. -/
def parent {v : T.TypeLabel} (w : T.Word v) : Option (T.Word v) :=
  if w.1 = [] then none
  else some ⟨w.1.dropLast, by
    simpa [List.dropLast_eq_take] using T.valid_take v w.1 w.2 (w.1.length - 1)⟩

@[simp] theorem parent_root (v : T.TypeLabel) : T.parent (T.root v) = none := by
  simp [parent, root]

@[simp] theorem parent_child {v : T.TypeLabel} (w : T.Word v)
    (e : T.Child (T.vertexType w)) : T.parent (T.child w e) = some w := by
  cases w
  simp [parent, child]

/-- Different child labels produce different vertices, even if their targets agree. -/
theorem child_injective {v : T.TypeLabel} (w : T.Word v) :
    Function.Injective (T.child w) := by
  intro e f h
  have h' := congrArg Subtype.val h
  simp only [child] at h'
  have he : (⟨T.vertexType w, e⟩ : T.Step) = ⟨T.vertexType w, f⟩ := by
    simpa using (List.append_cancel_left h')
  cases he
  rfl

/-- The parent operation is undefined precisely at the root. -/
theorem parent_eq_none_iff {v : T.TypeLabel} (w : T.Word v) :
    T.parent w = none ↔ w = T.root v := by
  by_cases h : w.1 = []
  · have hw : w = T.root v := Subtype.ext h
    simp only [hw, parent_root, iff_self]
  · have hw : w ≠ T.root v := by
      intro he
      exact h (congrArg Subtype.val he)
    simp [parent, h, hw]

/-- The degree counts child labels with multiplicity and the unique parent. -/
noncomputable def degree {v : T.TypeLabel} (w : T.Word v) : ℕ :=
  Fintype.card (T.Child (T.vertexType w)) + if w.1 = [] then 0 else 1

@[simp] theorem degree_root (v : T.TypeLabel) :
    T.degree (T.root v) = Fintype.card (T.Child v) := by
  simp [degree, root, vertexType, endpoint]

/-- Prefixing a child label embeds the full tree at the target type. -/
def prepend {v : T.TypeLabel} (e : T.Child v) (w : T.Word (T.target v e)) : T.Word v :=
  ⟨⟨v, e⟩ :: w.1, by simpa [Valid] using w.2⟩

@[simp] theorem level_prepend {v : T.TypeLabel} (e : T.Child v)
    (w : T.Word (T.target v e)) : T.level (T.prepend e w) = T.level w + 1 := by
  simp [level, prepend]

@[simp] theorem vertexType_prepend {v : T.TypeLabel} (e : T.Child v)
    (w : T.Word (T.target v e)) : T.vertexType (T.prepend e w) = T.vertexType w := rfl

/-- Prefixing one fixed child label is injective on its target-rooted tree. -/
theorem prepend_injective {v : T.TypeLabel} (e : T.Child v) :
    Function.Injective (T.prepend e) := by
  intro w₁ w₂ h
  apply Subtype.ext
  have hh := congrArg Subtype.val h
  exact (List.cons.inj hh).2

/-- The first child label in a non-root path is uniquely determined. -/
theorem prepend_label_unique {v : T.TypeLabel} {e f : T.Child v}
    (w : T.Word (T.target v e)) (z : T.Word (T.target v f))
    (h : T.prepend e w = T.prepend f z) : e = f := by
  have hh := congrArg Subtype.val h
  have hhead := (List.cons.inj hh).1
  cases hhead
  rfl

/-- Each non-root vertex has a canonical first child label and remaining path. -/
theorem exists_firstChild {v : T.TypeLabel} (w : T.Word v) (hw : w ≠ T.root v) :
    ∃ (e : T.Child v) (tail : T.Word (T.target v e)), w = T.prepend e tail := by
  obtain ⟨xs, hxs⟩ := w
  cases xs with
  | nil => exact (hw (Subtype.ext rfl)).elim
  | cons hd tl =>
    rcases hd with ⟨u, e⟩
    have hv : u = v := hxs.1
    subst u
    exact ⟨e, ⟨tl, hxs.2⟩, Subtype.ext rfl⟩

/-- The finite ball consists of the valid words of depth at most `k`. -/
def Ball (v : T.TypeLabel) (k : ℕ) := {w : T.Word v // T.level w ≤ k}

@[simp] theorem level_eq_zero_iff {v : T.TypeLabel} (w : T.Word v) :
    T.level w = 0 ↔ w = T.root v := by
  constructor
  · intro h
    apply Subtype.ext
    change w.1 = []
    simpa [level] using h
  · intro h
    simpa [h] using T.level_root v

/-- At depth zero the ball contains exactly the root. -/
theorem ball_zero_root (v : T.TypeLabel) (w : T.Ball v 0) : w.1 = T.root v :=
  (T.level_eq_zero_iff w.1).mp (Nat.eq_zero_of_le_zero w.2)

instance ballFinite (v : T.TypeLabel) (k : ℕ) : Finite (T.Ball v k) := by
  classical
  letI : Finite {xs : List T.Step // xs.length ≤ k} := (List.finite_length_le T.Step k).to_subtype
  apply Finite.of_injective (fun w : T.Ball v k =>
    (⟨w.1.1, w.2⟩ : {xs : List T.Step // xs.length ≤ k}))
  intro a b h
  cases a with
  | mk a ha =>
    cases b with
    | mk b hb =>
      apply Subtype.ext
      apply Subtype.ext
      exact congrArg (fun z : {xs : List T.Step // xs.length ≤ k} => z.1) h

end treeModel
end AnisotropicBarriers
