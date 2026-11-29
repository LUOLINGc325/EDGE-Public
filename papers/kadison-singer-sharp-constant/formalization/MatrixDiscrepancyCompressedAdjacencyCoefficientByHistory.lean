import MatrixDiscrepancyOrthonormalTypeHistoryVectors
import MatrixDiscrepancySignedMatrixUnitsObeyDirectedCaps

open scoped BigOperators
namespace AnisotropicBarriers
noncomputable section
variable {L R : Type} [Fintype L] [Fintype R]
local instance (α : Type*) : DecidableEq α := Classical.decEq _

/-- The unsigned weighted adjacency of the actual finite labelled floor tree.
Each term is an actual directed child edge, counted in either orientation. -/
def floorUnsignedAdjacency (D : FloorProfileData L R)
    (x y : D.tree.Ball D.rootState D.height) : ℝ :=
  ∑ e : D.Edge, if (e.1 = x.val ∧ D.tip e = y.val) ∨
      (e.1 = y.val ∧ D.tip e = x.val)
    then (Real.sqrt D.N)⁻¹ else 0



def floorHistoryCompression (D : FloorProfileData L R)
    (a b : profileHistoryBall D.caps D.root D.height) : ℝ :=
  ∑ x : D.tree.Ball D.rootState D.height,
    ∑ y : D.tree.Ball D.rootState D.height,
      (floorHistoryIndicator D.caps D.N D.height D.root a) x *
        floorUnsignedAdjacency D x y *
          (floorHistoryIndicator D.caps D.N D.height D.root b) y

theorem floorUnsignedAdjacency_symm (D : FloorProfileData L R)
    (x y : D.tree.Ball D.rootState D.height) :
    floorUnsignedAdjacency D x y = floorUnsignedAdjacency D y x := by
  unfold floorUnsignedAdjacency
  apply Finset.sum_congr rfl
  intro e _
  exact if_congr or_comm rfl rfl

theorem floorHistoryCompression_symm (D : FloorProfileData L R)
    (a b : profileHistoryBall D.caps D.root D.height) :
    floorHistoryCompression D a b = floorHistoryCompression D b a := by
  unfold floorHistoryCompression
  rw [Finset.sum_comm]
  apply Finset.sum_congr rfl
  intro x _
  apply Finset.sum_congr rfl
  intro y _
  rw [floorUnsignedAdjacency_symm D x y]
  ring

/-- With no actual edge joining two history classes their compressed coefficient vanishes. -/
theorem floorHistoryCompression_eq_zero_of_no_edge (D : FloorProfileData L R)
    (a b : profileHistoryBall D.caps D.root D.height)
    (h : ∀ (x y : D.tree.Ball D.rootState D.height),
      x ∈ floorHistoryClass D.caps D.N D.height D.root a →
      y ∈ floorHistoryClass D.caps D.N D.height D.root b →
      ∀ e : D.Edge, ¬ ((e.1 = x.val ∧ D.tip e = y.val) ∨
        (e.1 = y.val ∧ D.tip e = x.val))) :
    floorHistoryCompression D a b = 0 := by
  unfold floorHistoryCompression
  apply Finset.sum_eq_zero
  intro x _
  apply Finset.sum_eq_zero
  intro y _
  by_cases hx : x ∈ floorHistoryClass D.caps D.N D.height D.root a
  · by_cases hy : y ∈ floorHistoryClass D.caps D.N D.height D.root b
    · have hz : floorUnsignedAdjacency D x y = 0 := by
        unfold floorUnsignedAdjacency
        apply Finset.sum_eq_zero
        intro e _
        simp [h x y hx hy e]
      simp [hz]
    · simp [floorHistoryIndicator, hy]
  · simp [floorHistoryIndicator, hx]

/-- Exact root branching has no parent subtraction. -/
theorem history_root_child_count (s : ProfileCaps L R) (N h : ℕ)
    (root w : L ⊕ R) (hh : 0 < h) :
    floorChildCount s N (floorRootState root h) w = finiteProfileFloor s N root w :=
  floorTree_childCount_root s N h root w hh

/-- Interior branching subtracts precisely the matching parent label. -/
theorem history_nonroot_child_count (s : ProfileCaps L R) (N h : ℕ)
    (parent v w : L ⊕ R) (k : Fin (h + 1)) (hk : k.val ≠ 0) :
    floorChildCount s N (some parent, v, k) w =
      finiteProfileFloor s N v w - floorParentSlot (some parent) w := by
  simp [floorChildCount, hk]

/-- Histories are neighbours only if one is obtained by appending one type. -/
def historyOneStep (a b : profileHistoryBall s root h) : Prop :=
  (∃ w, b.val.val = a.val.val ++ [w]) ∨ (∃ w, a.val.val = b.val.val ++ [w])

/-- The actual child edge appends its target type to the full projected history. -/
theorem floorHistory_tip (D : FloorProfileData L R) (e : D.Edge)
    (x y : D.tree.Ball D.rootState D.height)
    (hx : e.1 = x.val) (hy : D.tip e = y.val) :
    (floorProfileHistory D.caps D.N D.height D.root y).val.val =
      (floorProfileHistory D.caps D.N D.height D.root x).val.val ++ [e.2.1] := by
  change floorProfileTargets D.caps D.N D.height D.root y.val.val =
    floorProfileTargets D.caps D.N D.height D.root x.val.val ++ [e.2.1]
  rw [← hy, ← hx]
  simp [floorProfileTargets, FloorProfileData.tip, treeModel.child]

/-- Histories unrelated by a one-step extension have no compressed adjacency. -/
theorem floorHistoryCompression_zero_unrelated (D : FloorProfileData L R)
    (a b : profileHistoryBall D.caps D.root D.height) (hab : ¬ historyOneStep a b) :
    floorHistoryCompression D a b = 0 := by
  apply floorHistoryCompression_eq_zero_of_no_edge
  intro x y hx hy e he
  have hxa : floorProfileHistory D.caps D.N D.height D.root x = a := by
    simpa [floorHistoryClass] using hx
  have hyb : floorProfileHistory D.caps D.N D.height D.root y = b := by
    simpa [floorHistoryClass] using hy
  apply hab
  rcases he with ⟨hx', hy'⟩ | ⟨hy', hx'⟩
  · left
    refine ⟨e.2.1, ?_⟩
    have hp := floorHistory_tip D e x y hx' hy'
    simpa only [hxa, hyb] using hp
  · right
    refine ⟨e.2.1, ?_⟩
    have hp := floorHistory_tip D e y x hy' hx'
    simpa only [hxa, hyb] using hp

set_option backward.isDefEq.respectTransparency false

/-- The current type, preceding type and remaining depth after reading one target label. -/
def floorHistoryStep {α : Type} {h : ℕ} (v : FloorState α h) (w : α) : FloorState α h :=
  (some v.2.1,w,⟨v.2.2.val-1,by have := v.2.2.isLt; omega⟩)

def floorHistoryState (D : FloorProfileData L R) (a : profileHistoryBall D.caps D.root D.height) :=
  a.val.val.foldl floorHistoryStep D.rootState

namespace FloorHistoryCount

variable (D : FloorProfileData L R)

abbrev BallWord := D.tree.Ball D.rootState D.height
abbrev History := profileHistoryBall D.caps D.root D.height
abbrev project := floorProfileHistory D.caps D.N D.height D.root
abbrev members := floorHistoryClass D.caps D.N D.height D.root
abbrev fiber (a : History D) := ↥(members D a)

def asBall (v : D.Vertex) : BallWord D :=
  ⟨v, floorTree_valid_length D.caps D.N D.height D.root D.rootState v.val v.property⟩

theorem mem_iff {a : History D} {x : BallWord D} : x ∈ members D a ↔ project D x = a := by
  simp [members,floorHistoryClass,project]

private theorem stateAux (v : D.tree.TypeLabel) (xs : List D.tree.Step) (hx : D.tree.Valid v xs) :
    D.tree.endpoint v xs = (floorProfileTargets D.caps D.N D.height D.root xs).foldl floorHistoryStep v := by
  induction xs generalizing v with
  | nil => rfl
  | cons e xs ih =>
    rcases hx with ⟨hv,ht⟩
    subst v
    exact ih (D.tree.target e.1 e.2) ht

theorem state_of_mem {x : BallWord D} {a : History D} (hx : x ∈ members D a) :
    D.tree.vertexType x.val = floorHistoryState D a := by
  rw [← (mem_iff D).mp hx]
  exact stateAux D D.rootState x.val.val x.val.property

private theorem history_tip_make (e : D.Edge) :
    (project D (asBall D (D.tip e))).val.val =
    (project D (asBall D e.1)).val.val ++ [e.2.1] := floorHistory_tip D e _ _ rfl rfl

private theorem edge_for_extension (a b : History D) (w : L ⊕ R)
    (hab : b.val.val = a.val.val ++ [w]) (y : BallWord D) (hy : y ∈ members D b) :
    ∃ e : D.Edge, D.tip e = y.val ∧ asBall D e.1 ∈ members D a ∧ e.2.1 = w := by
  have hyp := (mem_iff D).mp hy
  rcases D.root_or_tip y.val with hr | ⟨e,he⟩
  · have hn : (project D y).val.val = [] := by
      change floorProfileTargets _ _ _ _ y.val.val = []
      rw [hr]
      rfl
    rw [hyp,hab] at hn
    simp at hn
  · have ht := floorHistory_tip D e (asBall D e.1) y rfl he
    change (project D y).val.val = (project D (asBall D e.1)).val.val ++ [e.2.1] at ht
    rw [hyp,hab] at ht
    have hp : a.val.val = (project D (asBall D e.1)).val.val := by
      simpa using congrArg List.dropLast ht
    have hw : w = e.2.1 := by simpa using congrArg List.getLast? ht
    exact ⟨e,he,(mem_iff D).mpr (Subtype.ext (Subtype.ext hp.symm)),hw.symm⟩

abbrev childLabels (a : History D) (w : L ⊕ R) :=
  Σ x : fiber D a, Fin (floorChildCount D.caps D.N (D.tree.vertexType x.val.val) w)

private def extend (a b : History D) (w : L ⊕ R) (hab : b.val.val = a.val.val ++ [w])
    (p : childLabels D a w) : fiber D b := by
  let e : D.Edge := ⟨p.1.val.val,⟨w,p.2⟩⟩
  refine ⟨asBall D (D.tip e),(mem_iff D).mpr (Subtype.ext (Subtype.ext ?_))⟩
  have ht := history_tip_make D e
  have hp : project D (asBall D e.1) = a := (mem_iff D).mp p.1.property
  exact ht.trans (by rw [hp,hab])

def extensionEquiv (a b : History D) (w : L ⊕ R) (hab : b.val.val = a.val.val ++ [w]) :
    childLabels D a w ≃ fiber D b := Equiv.ofBijective (extend D a b w hab) (by
  constructor
  · rintro ⟨x,i⟩ ⟨y,j⟩ h
    have he := D.tip_injective (congrArg (fun q : fiber D b => q.val.val) h)
    change (⟨x.val.val,⟨w,i⟩⟩ : D.Edge) = ⟨y.val.val,⟨w,j⟩⟩ at he
    have hxy : x = y := Subtype.ext (Subtype.ext (congrArg Sigma.fst he))
    subst y
    exact congrArg (Sigma.mk x) (Fin.ext (congrArg (fun edge : D.Edge => edge.2.2.val) he))
  · intro y
    obtain ⟨⟨v,⟨t,j⟩⟩,he,hv,hw⟩ := edge_for_extension D a b w hab y.val y.property
    change t=w at hw
    subst t
    refine ⟨⟨⟨asBall D v,hv⟩,j⟩,?_⟩
    exact Subtype.ext (Subtype.ext he))

theorem extension_card (a b : History D) (w : L ⊕ R) (hab : b.val.val = a.val.val ++ [w]) :
    (members D b).card = (members D a).card * floorChildCount D.caps D.N (floorHistoryState D a) w := by
  have he := (Fintype.card_congr (extensionEquiv D a b w hab)).symm
  change Fintype.card (fiber D b) = Fintype.card (Σ x : fiber D a, Fin _) at he
  rw [Fintype.card_sigma] at he
  simp only [Fintype.card_coe,Fintype.card_fin] at he
  calc
    _ = ∑ x : fiber D a, floorChildCount D.caps D.N (D.tree.vertexType x.val.val) w := he
    _ = ∑ _x : fiber D a, floorChildCount D.caps D.N (floorHistoryState D a) w :=
      Finset.sum_congr rfl fun x _ => congrArg (fun s => floorChildCount D.caps D.N s w) (state_of_mem D x.property)
    _ = _ := by simp

/-- Oriented edges joining the two original finite classes. -/
abbrev edges (a b : History D) :=
  {e : D.Edge // asBall D e.1 ∈ members D a ∧ asBall D (D.tip e) ∈ members D b}

def edgeEquiv (a b : History D) (w : L ⊕ R) (hab : b.val.val = a.val.val ++ [w]) :
    edges D a b ≃ fiber D b := Equiv.ofBijective
    (fun e => ⟨asBall D (D.tip e.val),e.property.2⟩) (by
    constructor
    · intro e f hef
      exact Subtype.ext (D.tip_injective (congrArg (fun x : fiber D b => x.val.val) hef))
    · intro y
      obtain ⟨e,he,hp,_⟩ := edge_for_extension D a b w hab y.val y.property
      have ht : asBall D (D.tip e) = y.val := Subtype.ext he
      exact ⟨⟨e,hp,ht ▸ y.property⟩,Subtype.ext ht⟩)

theorem extension_edge_count (a b : History D) (w : L ⊕ R) (hab : b.val.val = a.val.val ++ [w]) :
    Fintype.card (edges D a b) = (members D a).card * floorChildCount D.caps D.N (floorHistoryState D a) w := by
  rw [Fintype.card_congr (edgeEquiv D a b w hab)]
  simpa only [fiber,Fintype.card_coe] using extension_card D a b w hab

end FloorHistoryCount

namespace FloorHistoryCount
variable (D : FloorProfileData L R)

private theorem no_back {a b : History D} {w : L ⊕ R} (hab : b.val.val = a.val.val ++ [w])
    {x y : BallWord D} (hx : x ∈ members D a) (hy : y ∈ members D b)
    (f : D.Edge) (h : f.1=y.val ∧ D.tip f=x.val) : False := by
  have ht := floorHistory_tip D f y x h.1 h.2
  change (project D x).val.val = (project D y).val.val ++ [f.2.1] at ht
  rw [(mem_iff D).mp hx,(mem_iff D).mp hy,hab] at ht
  have hl := congrArg List.length ht
  simp only [List.length_append,List.length_singleton] at hl
  omega

private theorem adjacency_at_child {a b : History D} {w : L ⊕ R} (hab : b.val.val = a.val.val ++ [w])
    {x y : BallWord D} (hx : x ∈ members D a) (hy : y ∈ members D b)
    (e : D.Edge) (he : D.tip e = y.val) :
    floorUnsignedAdjacency D x y = if e.1=x.val then (Real.sqrt D.N)⁻¹ else 0 := by
  unfold floorUnsignedAdjacency
  rw [Finset.sum_eq_single e]
  · have hz := no_back D hab hx hy e
    have hz' : ¬(e.1 = y.val ∧ y.val = x.val) := by simpa only [he] using hz
    simp [he,hz']
  · intro f _ hne
    have hforward : ¬(f.1 = x.val ∧ D.tip f = y.val) :=
      fun h => hne (D.tip_injective (h.2.trans he.symm))
    simp [hforward,show ¬(f.1=y.val ∧ D.tip f=x.val) from no_back D hab hx hy f]
  · simp

private theorem column_sum {a b : History D} {w : L ⊕ R} (hab : b.val.val = a.val.val ++ [w])
    (y : BallWord D) (hy : y ∈ members D b) :
    ∑ x : BallWord D, (floorHistoryIndicator D.caps D.N D.height D.root a) x * floorUnsignedAdjacency D x y =
      (Real.sqrt ((members D a).card : ℝ))⁻¹ * (Real.sqrt D.N)⁻¹ := by
  obtain ⟨e,he,hparent,_⟩ := edge_for_extension D a b w hab y hy
  rw [Finset.sum_eq_single (asBall D e.1)]
  · rw [adjacency_at_child D hab hparent hy e he,ite_eq_left (show e.1=(asBall D e.1).val from rfl)]
    change (if asBall D e.1 ∈ members D a then _ else _) * _ = _
    rw [ite_eq_left hparent]
  · intro x _ hne
    by_cases hx : x ∈ members D a
    · have hsrc : e.1 ≠ x.val := fun heq => hne (Subtype.ext heq.symm)
      rw [adjacency_at_child D hab hx hy e he,ite_eq_right hsrc,mul_zero]
    · change (if x ∈ members D a then _ else 0) * _ = _
      rw [ite_eq_right hx,zero_mul]
  · simp

private theorem coefficient_raw (a b : History D) (w : L ⊕ R) (hab : b.val.val = a.val.val ++ [w]) :
    floorHistoryCompression D a b = ((members D b).card : ℝ) *
      ((Real.sqrt ((members D a).card : ℝ))⁻¹ * (Real.sqrt D.N)⁻¹ *
        (Real.sqrt ((members D b).card : ℝ))⁻¹) := by
  unfold floorHistoryCompression
  rw [Finset.sum_comm]
  let c := (Real.sqrt ((members D a).card : ℝ))⁻¹ * (Real.sqrt D.N)⁻¹ * (Real.sqrt ((members D b).card : ℝ))⁻¹
  calc
    _ = ∑ y : BallWord D, if y ∈ members D b then c else 0 := by
      apply Finset.sum_congr rfl
      intro y _
      rw [← Finset.sum_mul]
      by_cases hy : y ∈ members D b
      · rw [column_sum D hab y hy,ite_eq_left hy]
        change _ * (if y ∈ members D b then _ else 0) = c
        rw [ite_eq_left hy]
      · change _ * (if y ∈ members D b then _ else 0) = if y ∈ members D b then c else 0
        simp only [ite_eq_right hy,mul_zero]
    _ = _ := by
      rw [← Finset.sum_filter]
      have hfilter : (Finset.univ.filter fun x => x ∈ members D b) = members D b := by ext; simp
      rw [hfilter,Finset.sum_const,nsmul_eq_mul]

private theorem normalize_counts (A c N : ℕ) (ha : 0 < A) :
    ((A*c : ℕ) : ℝ) * ((Real.sqrt A)⁻¹ * (Real.sqrt N)⁻¹ * (Real.sqrt ((A*c : ℕ) : ℝ))⁻¹) =
      Real.sqrt ((c : ℝ)/N) := by
  by_cases hc : c=0
  · simp [hc]
  by_cases hn : N=0
  · simp [hn]
  have hA : (0:ℝ) < A := by exact_mod_cast ha
  have hC : (0:ℝ) < c := by exact_mod_cast Nat.pos_of_ne_zero hc
  have hN : (0:ℝ) < N := by exact_mod_cast Nat.pos_of_ne_zero hn
  rw [Nat.cast_mul,Real.sqrt_mul hA.le,Real.sqrt_div hC.le]
  have hsA := Real.sq_sqrt hA.le
  have hsC := Real.sq_sqrt hC.le
  calc
    _ = (Real.sqrt A)^2*(Real.sqrt c)^2 *
      ((Real.sqrt A)⁻¹ * (Real.sqrt N)⁻¹ * (Real.sqrt A * Real.sqrt c)⁻¹) := by rw [hsA,hsC]
    _ = _ := by
      field_simp [(Real.sqrt_pos.mpr hA).ne', (Real.sqrt_pos.mpr hC).ne', (Real.sqrt_pos.mpr hN).ne']


theorem coefficient (a b : History D) (w : L ⊕ R) (hab : b.val.val = a.val.val ++ [w])
    (ha : (members D a).Nonempty) :
    floorHistoryCompression D a b = Real.sqrt ((floorChildCount D.caps D.N (floorHistoryState D a) w : ℝ)/D.N) := by
  rw [coefficient_raw D a b w hab,extension_card D a b w hab]
  exact normalize_counts _ _ _ (Finset.card_pos.mpr ha)

end FloorHistoryCount

namespace FloorHistoryCount
variable (D : FloorProfileData L R)

private theorem remainingAux {α : Type} {h : ℕ} (v : FloorState α h) (xs : List α) :
    (xs.foldl floorHistoryStep v).2.2.val = v.2.2.val - xs.length := by
  induction xs generalizing v with
  | nil => simp
  | cons x xs ih =>
    rw [List.foldl_cons, ih]
    change v.2.2.val-1-xs.length = v.2.2.val - (x::xs).length
    simp only [List.length_cons]
    omega

omit [Fintype L] [Fintype R] in
theorem remaining (a : History D) : (floorHistoryState D a).2.2.val = D.height-a.val.val.length :=
  remainingAux D.rootState a.val.val

omit [Fintype L] [Fintype R] in
theorem state_snoc {a b : History D} {w : L ⊕ R} (hab : b.val.val = a.val.val ++ [w]) :
    floorHistoryState D b = floorHistoryStep (floorHistoryState D a) w := by
  simp only [floorHistoryState,hab,List.foldl_append,List.foldl_cons,List.foldl_nil]

theorem childCount_exact (a b : History D) (w : L ⊕ R) (hab : b.val.val = a.val.val ++ [w]) :
    floorChildCount D.caps D.N (floorHistoryState D a) w =
      finiteProfileFloor D.caps D.N (floorHistoryState D a).2.1 w -
        floorParentSlot (floorHistoryState D a).1 w := by
  have hl := b.property
  change b.val.val.length ≤ D.height at hl
  rw [hab,List.length_append,List.length_singleton] at hl
  have hn : (floorHistoryState D a).2.2.val ≠ 0 := by rw [remaining]; omega
  simp [floorChildCount,hn]

theorem rootCoefficient (a b : History D) (w : L ⊕ R) (ha : a.val.val=[])
    (hb : b.val.val=[w]) (hne : (members D a).Nonempty) :
    floorHistoryCompression D a b = Real.sqrt ((finiteProfileFloor D.caps D.N D.root w : ℝ)/D.N) := by
  have he : b.val.val = a.val.val ++ [w] := by rw [ha,hb]; rfl
  rw [coefficient D a b w he hne,childCount_exact D a b w he]
  simp [floorHistoryState,ha,floorRootState,floorParentSlot]

theorem nonrootCoefficient (p a b : History D) (v w : L ⊕ R) (hp : a.val.val=p.val.val++[v])
    (hb : b.val.val=a.val.val++[w]) (hne : (members D a).Nonempty) :
    floorHistoryCompression D a b =
      Real.sqrt (((finiteProfileFloor D.caps D.N v w -
        floorParentSlot (some (floorHistoryState D p).2.1) w : ℕ) : ℝ)/D.N) := by
  rw [coefficient D a b w hb hne,childCount_exact D a b w hb,state_snoc D hp]
  rfl

end FloorHistoryCount

/-- For all sufficiently large floors the actual signed matrix-unit model and the normalized
history basis use the same finite tree. Its unsigned adjacency has the indicated coefficient
in both orientations, and vanishes between unrelated complete histories. -/
theorem historyCompression (s : ProfileCaps L R) (root : L ⊕ R) (h : ℕ) :
    ∃ N₀ : ℕ, 0<N₀ ∧ ∀ N≥N₀,
      let D : FloorProfileData L R := ⟨s,N,h,root⟩
      letI : Fintype D.Edge := D.edgeFintype
      (∃ M : profileModel D.Edge D.dimL D.dimR s, D.Realizes M) ∧
      Function.Surjective (floorProfileHistory s N h root) ∧
      Orthonormal ℝ (floorHistoryIndicator s N h root) ∧
      (∀ (a b : profileHistoryBall s root h) (w : L ⊕ R), b.val.val = a.val.val ++ [w] →
        let K := finiteProfileFloor s N (floorHistoryState D a).2.1 w - floorParentSlot (floorHistoryState D a).1 w
        (floorHistoryClass s N h root b).card = (floorHistoryClass s N h root a).card * K ∧
        Fintype.card (FloorHistoryCount.edges D a b) = (floorHistoryClass s N h root b).card ∧
        floorHistoryCompression D a b = Real.sqrt ((K:ℝ)/N) ∧
        floorHistoryCompression D b a = Real.sqrt ((K:ℝ)/N)) ∧
      (∀ a b : profileHistoryBall s root h, ¬ historyOneStep a b → floorHistoryCompression D a b = 0) := by
  obtain ⟨n₁,hn₁,hs₁⟩ := historySpace s root h
  obtain ⟨n₂,_,hs₂⟩ := treeProfileCaps s h root
  refine ⟨max n₁ n₂,hn₁.trans_le (le_max_left _ _),?_⟩
  intro N hN
  let D : FloorProfileData L R := ⟨s,N,h,root⟩
  obtain ⟨hs,ho⟩ := hs₁ N ((le_max_left _ _).trans hN)
  refine ⟨hs₂ N ((le_max_right _ _).trans hN),hs,ho,?_,floorHistoryCompression_zero_unrelated D⟩
  intro a b w hab
  obtain ⟨x,hx⟩ := hs a
  have ha : (FloorHistoryCount.members D a).Nonempty :=
    ⟨x,(FloorHistoryCount.mem_iff D).mpr hx⟩
  have hk := FloorHistoryCount.childCount_exact D a b w hab
  have hcard := FloorHistoryCount.extension_card D a b w hab
  have hcount := FloorHistoryCount.extension_edge_count D a b w hab
  have hval := FloorHistoryCount.coefficient D a b w hab ha
  exact ⟨hcard.trans (congrArg (_ * ·) hk),hcount.trans hcard.symm,
    hk ▸ hval,(floorHistoryCompression_symm D b a).trans (hk ▸ hval)⟩

namespace FloorHistoryCount
variable (D : FloorProfileData L R)

theorem root_card (a : History D) (ha : a.val.val = []) : (members D a).card = 1 := by
  let r := asBall D (D.tree.root D.rootState)
  have hr : project D r = a := by
    apply Subtype.ext
    apply Subtype.ext
    rw [ha]
    rfl
  apply Finset.card_eq_one.mpr
  refine ⟨r,?_⟩
  ext x
  rw [Finset.mem_singleton,mem_iff D]
  constructor
  · intro hx
    have hp := congrArg (fun z : History D => z.val.val) hx
    change floorProfileTargets _ _ _ _ x.val.val = a.val.val at hp
    rw [ha] at hp
    have hlen := congrArg List.length hp
    simp only [floorProfileTargets,List.length_map,List.length_nil] at hlen
    exact Subtype.ext ((D.tree.level_eq_zero_iff x.val).mp hlen)
  · rintro rfl
    exact hr

end FloorHistoryCount

/-- The right-root example branches three ways, then has just one return to its parent type.
The two off-diagonal orientations coincide, and the depth-two history has no edge to the root. -/
theorem historyCompression_witness :
    let D : FloorProfileData Unit Unit := ⟨exampleProfileCaps,1,2,.inr ()⟩
    ∃ a b c : FloorHistoryCount.History D,
      a.val.val = [] ∧ b.val.val = [Sum.inl ()] ∧ c.val.val = [Sum.inl (),Sum.inr ()] ∧
      (FloorHistoryCount.members D a).card = 1 ∧ (FloorHistoryCount.members D b).card = 3 ∧
      (FloorHistoryCount.members D c).card = 3 ∧
      floorHistoryCompression D a b = Real.sqrt 3 ∧ floorHistoryCompression D b c = 1 ∧
      floorHistoryCompression D c b = 1 ∧ floorHistoryCompression D a c = 0 := by
  let D : FloorProfileData Unit Unit := ⟨exampleProfileCaps,1,2,.inr ()⟩
  have hrl : exampleProfileCaps.active (.inr ()) (.inl ()) := by
    rw [ProfileCaps.active,ProfileCaps.cap,exampleProfileCaps_survives.2]
    norm_num
  have hlr : exampleProfileCaps.active (.inl ()) (.inr ()) := by
    rw [ProfileCaps.active,ProfileCaps.cap,exampleProfileCaps_survives.1]
    norm_num
  let a : FloorHistoryCount.History D := ⟨⟨[],trivial⟩,by decide⟩
  let b : FloorHistoryCount.History D := ⟨⟨[.inl ()],hrl,trivial⟩,by change 1 ≤ 2; decide⟩
  let c : FloorHistoryCount.History D := ⟨⟨[.inl (),.inr ()],hrl,hlr,trivial⟩,by change 2 ≤ 2; decide⟩
  have hab : b.val.val = a.val.val ++ [Sum.inl ()] := rfl
  have hbc : c.val.val = b.val.val ++ [Sum.inr ()] := rfl
  have hR : finiteProfileFloor exampleProfileCaps 1 (.inr ()) (.inl ()) = 3 := by
    simp only [finiteProfileFloor,ProfileCaps.cap,exampleProfileCaps_survives.2]
    norm_num
  have hL : finiteProfileFloor exampleProfileCaps 1 (.inl ()) (.inr ()) = 2 := by
    simp only [finiteProfileFloor,ProfileCaps.cap,exampleProfileCaps_survives.1]
    norm_num
  have hkR : floorChildCount D.caps D.N (floorHistoryState D a) (.inl ()) = 3 := by
    rw [FloorHistoryCount.childCount_exact D a b _ hab]
    simpa [a,D,floorHistoryState,floorRootState,floorParentSlot] using hR
  have hkL : floorChildCount D.caps D.N (floorHistoryState D b) (.inr ()) = 1 := by
    rw [FloorHistoryCount.childCount_exact D b c _ hbc]
    change finiteProfileFloor exampleProfileCaps 1 (.inl ()) (.inr ()) - floorParentSlot (some (Sum.inr ())) (Sum.inr ()) = 1
    simp [hL,floorParentSlot]
  have hca := FloorHistoryCount.root_card D a rfl
  have hcb := FloorHistoryCount.extension_card D a b _ hab
  rw [hca,hkR] at hcb
  have hcc := FloorHistoryCount.extension_card D b c _ hbc
  rw [hcb,hkL] at hcc
  have hna : (FloorHistoryCount.members D a).Nonempty := Finset.card_pos.mp (by omega)
  have hnb : (FloorHistoryCount.members D b).Nonempty := Finset.card_pos.mp (by omega)
  have hval := FloorHistoryCount.coefficient D a b _ hab hna
  have hval' := FloorHistoryCount.coefficient D b c _ hbc hnb
  rw [hkR] at hval
  rw [hkL] at hval'
  have hv : floorHistoryCompression D a b = Real.sqrt 3 := by simpa [D] using hval
  have hv' : floorHistoryCompression D b c = 1 := by simpa [D] using hval'
  have hac : ¬ historyOneStep a c := by simp [historyOneStep,a,c]
  exact ⟨a,b,c,rfl,rfl,rfl,hca,hcb,hcc,hv,hv',(floorHistoryCompression_symm D c b).trans hv',
    floorHistoryCompression_zero_unrelated D a c hac⟩

end
end AnisotropicBarriers
