import MatrixDiscrepancyNormOfTheGroupedTreeChildShift
import MatrixDiscrepancyParityExtractsTheSignedParentChildTree
import MatrixDiscrepancyGaugeInvarianceForEveryTreeSigning

open Matrix
open scoped BigOperators Matrix.Norms.L2Operator

namespace AnisotropicBarriers
noncomputable section
local instance (α : Type*) : DecidableEq α := Classical.decEq α

 
def endpointLevelIndicator (m k h j : ℕ) : endpointVertices m k h → ℝ :=
  fun x => if (endpointTree m k).level x.val = j then 1 else 0

/-- Distinct level indicators are orthogonal, including empty levels. -/
theorem endpointLevelIndicator_orthogonal (m k h i j : ℕ) (hij : i ≠ j) :
    endpointLevelIndicator m k h i ⬝ᵥ endpointLevelIndicator m k h j = 0 := by
  rw [dotProduct]
  apply Finset.sum_eq_zero
  intro x hx
  by_cases hi : (endpointTree m k).level x.val = i
  · have hj : (endpointTree m k).level x.val ≠ j := by
      intro he
      exact hij (hi.symm.trans he)
    simp [endpointLevelIndicator, hi, hij]
  · simp [endpointLevelIndicator, hi]

/-- Nonzero child-shift matrix entries raise level by exactly one. -/
theorem endpointChild_entry_level {m k h : ℕ} (x y : endpointVertices m k h)
    (hxy : endpointChildrenMatrix m k h x y ≠ 0) :
    (endpointTree m k).level x.val = (endpointTree m k).level y.val + 1 := by
  unfold endpointChildrenMatrix at hxy
  split_ifs at hxy with hc
  · obtain ⟨hy, a, rfl⟩ := hc
    exact treeModel.level_child _ _ _
  · exact (hxy rfl).elim

/-- A level-j input is sent only to level j+1 by the true child shift. -/
theorem endpointChild_level_support {m k h j : ℕ} (x : endpointVertices m k h)
    (hx : (endpointTree m k).level x.val ≠ j+1) :
    (endpointChildrenMatrix m k h *ᵥ endpointLevelIndicator m k h j) x = 0 := by
  rw [Matrix.mulVec, dotProduct]
  apply Finset.sum_eq_zero
  intro y hy
  by_cases he : endpointChildrenMatrix m k h x y = 0
  · simp [he]
  · have hl := endpointChild_entry_level x y he
    have hne : (endpointTree m k).level y.val ≠ j := by
      intro hh
      exact hx (by omega)
    simp [endpointLevelIndicator, hne]

/-- The actual child shift carries the unnormalised level indicator exactly
onto the next level whenever j is below the truncation depth. -/
theorem endpointChild_level_shift {m k h j : ℕ} (hj : j < h) :
    endpointChildrenMatrix m k h *ᵥ endpointLevelIndicator m k h j =
      endpointLevelIndicator m k h (j+1) := by
  ext x
  by_cases hx : (endpointTree m k).level x.val = j+1
  · have hroot : x ≠ endpointRoot m k h := by
      intro he
      rw [he] at hx
      change 0 = j+1 at hx
      omega
    obtain ⟨w,hw,a,ha⟩ := endpointChild_exists x hroot
    have hl : (endpointTree m k).level w.val = j := by
      have hh := congrArg (fun z : endpointVertices m k h =>
        (endpointTree m k).level z.val) ha
      simp only [endpointChild, treeModel.level_child] at hh
      omega
    have hed : endpointChildrenMatrix m k h x w = 1 := by
      unfold endpointChildrenMatrix
      exact ite_eq_left ⟨hl.trans_lt hj,a,ha⟩
    rw [Matrix.mulVec, dotProduct, Finset.sum_eq_single w]
    · simp [hed, endpointLevelIndicator, hl, hx]
    · intro y hy hyne
      have hd := endpointChildren_disjoint x w y (Ne.symm hyne)
      rw [hed, one_mul] at hd
      simp [hd]
    · intro hh
      exact (hh (Finset.mem_univ w)).elim
  · rw [endpointChild_level_support x hx]
    simp [endpointLevelIndicator, hx]

/-- The true child shift kills the terminal level, also at depth zero. -/
theorem endpointChild_terminal_level (m k h : ℕ) :
    endpointChildrenMatrix m k h *ᵥ endpointLevelIndicator m k h h = 0 := by
  ext x
  simp only [Matrix.mulVec, dotProduct, Pi.zero_apply]
  apply Finset.sum_eq_zero
  intro y hy
  by_cases hh : (endpointTree m k).level y.val = h
  · simp [endpointChildren_leaf y hh x]
  · simp [endpointLevelIndicator, hh]

/-- The level-zero indicator is nonzero because it contains the genuine root. -/
theorem endpointLevelIndicator_zero_ne_zero (m k h : ℕ) :
    endpointLevelIndicator m k h 0 ≠ 0 := by
  intro hz
  have hh := congrFun hz (endpointRoot m k h)
  simp [endpointLevelIndicator, endpointRoot] at hh

 
theorem endpointRadial_parity_bound {m k h : ℕ}
    (ε : EndpointGroupIndex m k h → ℝ) :
    ‖endpointSignedAdjacency ε‖ ≤ ‖endpointSignedCovariance ε‖ :=
  (endpointParity ε).2

variable {m k h : ℕ}

section Levels

 
abbrev endpointLevel (m k h j : ℕ) := {x : endpointVertices m k h // (endpointTree m k).level x.val = j}

private def endpointLevelNext {j : ℕ} (hj : j < h) :
    endpointLevel m k h j × (Fin m × Fin (k-1)) ≃ endpointLevel m k h (j+1) :=
  Equiv.ofBijective (fun p => ⟨endpointChild p.1.val (p.1.property.trans_lt hj) p.2,
    (treeModel.level_child _ _ _).trans (congrArg (·+1) p.1.property)⟩) (by
    constructor
    · rintro ⟨x,a⟩ ⟨y,b⟩ hh
      obtain ⟨hxy,hab⟩ := endpointChild_unique x.val y.val (x.property.trans_lt hj) (y.property.trans_lt hj) a b (congrArg Subtype.val hh)
      exact Prod.ext (Subtype.ext hxy) hab
    · intro x
      have hn : x.val ≠ endpointRoot m k h := by
        intro hh
        have hl := x.property
        rw [hh] at hl
        exact Nat.zero_ne_add_one _ hl
      obtain ⟨y,hy,a,he⟩ := endpointChild_exists x.val hn
      have hl : (endpointTree m k).level y.val = j := by
        have := (congrArg (fun z : endpointVertices m k h => (endpointTree m k).level z.val) he).trans x.property
        exact Nat.add_right_cancel ((treeModel.level_child _ _ _).symm.trans this)
      exact ⟨(⟨y,hl⟩,a),Subtype.ext he⟩)

theorem endpointLevel_card (m k h j : ℕ) (hj : j ≤ h) :
    Fintype.card (endpointLevel m k h j) = (m*(k-1))^j := by
  induction j with
  | zero =>
    rw [pow_zero,Fintype.card_eq_one_iff]
    refine ⟨⟨endpointRoot m k h,rfl⟩,fun x => ?_⟩
    exact Subtype.ext (Subtype.ext (((endpointTree m k).level_eq_zero_iff x.val.val).mp x.property))
  | succ j ih =>
    rw [← Fintype.card_congr (endpointLevelNext (m:=m) (k:=k) (Nat.lt_of_succ_le hj)),
      Fintype.card_prod,ih (by omega),pow_succ]
    exact congrArg (_ * ·) (endpointChild_count m k)

private theorem endpointLevelIndicator_self (j : ℕ) (hj : j ≤ h) :
    endpointLevelIndicator m k h j ⬝ᵥ endpointLevelIndicator m k h j = (((m*(k-1))^j : ℕ) : ℝ) := by
  rw [← endpointLevel_card m k h j hj]
  rw [dotProduct]
  change _ = ((Fintype.card {x : endpointVertices m k h // (endpointTree m k).level x.val = j} : ℕ) : ℝ)
  rw [Fintype.card_subtype,Finset.natCast_card_filter]
  apply Finset.sum_congr rfl
  intro x _
  by_cases hx : (endpointTree m k).level x.val = j <;> simp [endpointLevelIndicator,hx]

def endpointRadialLevel (m k h j : ℕ) : endpointVertices m k h → ℝ :=
  (Real.sqrt ((m*(k-1) : ℕ) : ℝ)^j)⁻¹ • endpointLevelIndicator m k h j

theorem endpointRadialLevel_dot (hb : 0 < m*(k-1)) {i j : ℕ} (hi : i ≤ h) :
    endpointRadialLevel m k h i ⬝ᵥ endpointRadialLevel m k h j = if i=j then 1 else 0 := by
  simp only [endpointRadialLevel,smul_dotProduct,dotProduct_smul,smul_eq_mul]
  by_cases hij : i=j
  · subst j
    rw [endpointLevelIndicator_self i hi,ite_eq_left rfl,Nat.cast_pow]
    let b : ℝ := (m*(k-1) : ℕ)
    have hb' : 0 < b := by dsimp [b]; exact_mod_cast hb
    change (Real.sqrt b ^ i)⁻¹ * ((Real.sqrt b ^ i)⁻¹ * b ^ i) = 1
    have hs : (Real.sqrt b ^ i)^2 = b^i := by
      rw [← pow_mul,Nat.mul_comm, pow_mul,Real.sq_sqrt hb'.le]
    rw [← hs]
    field_simp [(Real.sqrt_pos.mpr hb').ne']
  · simp [hij,endpointLevelIndicator_orthogonal m k h i j hij]

theorem endpointRadialLevel_shift (hb : 0 < m*(k-1)) {j : ℕ} (hj : j<h) :
    endpointChildrenMatrix m k h *ᵥ endpointRadialLevel m k h j =
      Real.sqrt ((m*(k-1) : ℕ) : ℝ) • endpointRadialLevel m k h (j+1) := by
  rw [endpointRadialLevel, Matrix.mulVec_smul, endpointChild_level_shift hj,endpointRadialLevel,smul_smul]
  congr 1
  have hs : 0 < Real.sqrt ((m*(k-1) : ℕ) : ℝ) := Real.sqrt_pos.mpr (by exact_mod_cast hb)
  rw [pow_succ]
  field_simp [hs.ne']

theorem endpointRadialLevel_terminal (m k h : ℕ) :
    endpointChildrenMatrix m k h *ᵥ endpointRadialLevel m k h h = 0 := by
  simp [endpointRadialLevel,Matrix.mulVec_smul,endpointChild_terminal_level]



theorem endpointRadialLevel_shift_norm (hb : 0 < m*(k-1)) {j : ℕ} (hj : j<h) :
    endpointChildrenMatrix m k h *ᵥ endpointRadialLevel m k h j =
      ‖endpointChildrenMatrix m k h‖ • endpointRadialLevel m k h (j+1) := by
  rw [(endpointChildNorm m k h (Nat.zero_lt_of_lt hj)).2.1]
  exact endpointRadialLevel_shift hb hj

end Levels

section ParentGraph

def endpointArrow (x y : endpointVertices m k h) : Prop :=
  ∃ (hx : (endpointTree m k).level x.val < h) (a : Fin m × Fin (k-1)), endpointChild x hx a = y

theorem endpointArrow_level {x y : endpointVertices m k h} (ha : endpointArrow x y) :
    (endpointTree m k).level y.val = (endpointTree m k).level x.val + 1 := by
  obtain ⟨hx,a,rfl⟩ := ha
  exact treeModel.level_child _ _ _

def endpointForest (m k h : ℕ) : SimpleGraph (endpointVertices m k h) where
  Adj x y := endpointArrow x y ∨ endpointArrow y x
  symm := ⟨fun _ _ => Or.symm⟩
  loopless := ⟨fun x hx => by
    have hh := endpointArrow_level (hx.elim id id)
    omega⟩

private theorem endpointReachable (x : endpointVertices m k h) :
    (endpointForest m k h).Reachable (endpointRoot m k h) x := by
  induction x using (measure (fun y : endpointVertices m k h => (endpointTree m k).level y.val)).wf.induction with
  | h x ih =>
    by_cases hr : x = endpointRoot m k h
    · subst x; exact SimpleGraph.Reachable.rfl
    obtain ⟨y,hy,a,he⟩ := endpointChild_exists x hr
    have ha : endpointArrow y x := ⟨hy,a,he⟩
    have hl := endpointArrow_level ha
    exact (ih y (show (endpointTree m k).level y.val < (endpointTree m k).level x.val by omega)).trans
      ((show (endpointForest m k h).Adj y x from Or.inl ha).reachable)

private def endpointParentOf (x : {x : endpointVertices m k h // x ≠ endpointRoot m k h}) :=
  Classical.choose (endpointChild_exists x.val x.property)

private theorem endpointParentOf_arrow (x : {x : endpointVertices m k h // x ≠ endpointRoot m k h}) :
    endpointArrow (endpointParentOf x) x.val := Classical.choose_spec (endpointChild_exists x.val x.property)

private theorem endpointParentOf_eq {p c : endpointVertices m k h} (hc : c ≠ endpointRoot m k h)
    (ha : endpointArrow p c) : endpointParentOf ⟨c,hc⟩ = p := by
  obtain ⟨hp,a,hpa⟩ := endpointParentOf_arrow (⟨c,hc⟩ : {x : endpointVertices m k h // x ≠ endpointRoot m k h})
  obtain ⟨hq,b,hqb⟩ := ha
  exact (endpointChild_unique _ _ hp hq a b (hpa.trans hqb.symm)).1

private def endpointParentEdge (x : {x : endpointVertices m k h // x ≠ endpointRoot m k h}) :
    (endpointForest m k h).edgeSet :=
  ⟨s(endpointParentOf x,x.val),(endpointForest m k h).mem_edgeSet.mpr (Or.inl (endpointParentOf_arrow x))⟩

theorem endpointForest_acyclic (m k h : ℕ) : (endpointForest m k h).IsAcyclic := by
  let G := endpointForest m k h
  let : Nonempty (endpointVertices m k h) := ⟨endpointRoot m k h⟩
  have hc : G.Connected := ⟨fun x y => (endpointReachable x).symm.trans (endpointReachable y)⟩
  have hs {p c : endpointVertices m k h} (ha : endpointArrow p c) :
      ∃ x : {x : endpointVertices m k h // x ≠ endpointRoot m k h}, (endpointParentEdge x).val = s(p,c) := by
    have hne : c ≠ endpointRoot m k h := by
      intro hz
      have hl := endpointArrow_level ha
      rw [hz] at hl
      change 0 = _+1 at hl
      omega
    exact ⟨⟨c,hne⟩,congrArg (fun v => s(v,c)) (endpointParentOf_eq hne ha)⟩
  have hsurj : Function.Surjective (@endpointParentEdge m k h) := by
    rintro ⟨e,he⟩
    induction e using Sym2.inductionOn with
    | _ x y =>
      change endpointArrow x y ∨ endpointArrow y x at he
      obtain hxy | hyx := he
      · obtain ⟨v,hv⟩ := hs hxy
        exact ⟨v,Subtype.ext hv⟩
      · obtain ⟨v,hv⟩ := hs hyx
        exact ⟨v,Subtype.ext (hv.trans Sym2.eq_swap)⟩
  have hn := Nat.card_le_card_of_surjective _ hsurj
  have hcount : Nat.card {x : endpointVertices m k h // x ≠ endpointRoot m k h} + 1 =
      Nat.card (endpointVertices m k h) := by
    simp only [Nat.card_eq_fintype_card,Fintype.card_subtype_compl (· = endpointRoot m k h),
      Fintype.card_subtype_eq]
    have hh : 0 < Fintype.card (endpointVertices m k h) := Fintype.card_pos_iff.mpr ⟨endpointRoot m k h⟩
    omega
  have hl := hc.card_vert_le_card_edgeSet_add_one
  change Nat.card (endpointVertices m k h) ≤ Nat.card (endpointForest m k h).edgeSet + 1 at hl
  have heq : Nat.card (endpointForest m k h).edgeSet + 1 = Nat.card (endpointVertices m k h) := by omega
  exact (SimpleGraph.isTree_iff_connected_and_card.mpr ⟨hc,heq⟩).isAcyclic

end ParentGraph

section VertexSigns

open scoped Classical

private theorem endpointSigned_symmetric (ε : EndpointGroupIndex m k h → ℝ) (x y : endpointVertices m k h) :
    endpointSignedAdjacency ε x y = endpointSignedAdjacency ε y x := by
  simp only [endpointSignedAdjacency,Matrix.sum_apply,Matrix.smul_apply,smul_eq_mul]
  apply Finset.sum_congr rfl
  intro g _
  apply congrArg (ε g * ·)
  unfold endpointGroupAdjacency
  apply if_congr _ rfl rfl
  tauto

private theorem endpointSigned_off (ε : EndpointGroupIndex m k h → ℝ) (x y : endpointVertices m k h)
    (hxy : ¬ (endpointForest m k h).Adj x y) : endpointSignedAdjacency ε x y = 0 := by
  simp only [endpointSignedAdjacency,Matrix.sum_apply,Matrix.smul_apply,smul_eq_mul]
  apply Finset.sum_eq_zero
  intro g _
  suffices hh : endpointGroupAdjacency g x y = 0 by rw [hh,mul_zero]
  unfold endpointGroupAdjacency
  apply ite_eq_right
  rintro ⟨hor,hx,hy⟩
  apply hxy
  have hmem (v : endpointVertices m k h) (hv : v ∈ endpointGroup g.1.val g.1.property g.2)
      (hn : v ≠ g.1.val) : endpointArrow g.1.val v := by
    obtain ⟨j,hj⟩ : ∃ j : Fin (k-1), endpointChild g.1.val g.1.property (g.2,j)=v := by
      simpa [endpointGroup,hn] using hv
    exact ⟨g.1.property,(g.2,j),hj⟩
  rcases hor with ⟨rfl,hy'⟩ | ⟨rfl,hx'⟩
  · exact Or.inl (hmem y hy hy')
  · exact Or.inr (hmem x hx hx')

private theorem endpointUnsigned_entry (x y : endpointVertices m k h) :
    (endpointChildrenMatrix m k h + (endpointChildrenMatrix m k h)ᵀ) x y =
      if (endpointForest m k h).Adj x y then 1 else 0 := by
  have hv (a b : endpointVertices m k h) : endpointChildrenMatrix m k h a b =
      if endpointArrow b a then 1 else 0 := by
    by_cases he : endpointArrow b a
    · rw [ite_eq_left he]
      exact ite_eq_left he
    · rw [ite_eq_right he]
      exact ite_eq_right he
  rw [Matrix.add_apply,Matrix.transpose_apply,hv,hv]
  simp only [endpointForest]
  by_cases hxy : endpointArrow x y <;> by_cases hyx : endpointArrow y x
  · have h₁ := endpointArrow_level hxy
    have h₂ := endpointArrow_level hyx
    omega
  all_goals simp [hxy,hyx]

private def endpointEdgeSign (ε : EndpointGroupIndex m k h → ℝ) : Sym2 (endpointVertices m k h) → ℂ :=
  Sym2.lift ⟨fun x y => ((endpointSignedAdjacency ε x y : ℝ) : ℂ),
    fun x y => congrArg Complex.ofReal (endpointSigned_symmetric ε x y)⟩

private theorem endpointEdgeSign_spec (ε : EndpointGroupIndex m k h → ℝ)
    (hε : ∀ g, ε g = 1 ∨ ε g = -1) (e : Sym2 (endpointVertices m k h))
    (he : e ∈ (endpointForest m k h).edgeSet) : endpointEdgeSign ε e = 1 ∨ endpointEdgeSign ε e = -1 := by
  induction e using Sym2.inductionOn with
  | _ x y =>
    have hf {a b : endpointVertices m k h} (ha : endpointArrow a b) :
        endpointSignedAdjacency ε b a = 1 ∨ endpointSignedAdjacency ε b a = -1 := by
      obtain ⟨ha,l,rfl⟩ := ha
      rw [endpointSignedAdjacency_edge]
      exact hε _
    change endpointArrow x y ∨ endpointArrow y x at he
    change (endpointSignedAdjacency ε x y : ℂ) = 1 ∨ (endpointSignedAdjacency ε x y : ℂ) = -1
    have hval : endpointSignedAdjacency ε x y = 1 ∨ endpointSignedAdjacency ε x y = -1 := by
      rcases he with ha | ha
      · rw [endpointSigned_symmetric]
        exact hf ha
      · exact hf ha
    rcases hval with hh | hh <;> simp [hh]

/-- Path signs on the actual parent-child forest remove every group sign. -/
theorem endpointRadial_gauge (ε : EndpointGroupIndex m k h → ℝ)
    (hε : ∀ g, ε g = 1 ∨ ε g = -1) :
    ∃ d : endpointVertices m k h → ℝ, (∀ x, d x = 1 ∨ d x = -1) ∧
      Matrix.diagonal d * endpointSignedAdjacency ε * Matrix.diagonal d =
        endpointChildrenMatrix m k h + (endpointChildrenMatrix m k h)ᵀ := by
  let G := endpointForest m k h
  obtain ⟨d,hd,hm⟩ := treeSignGauge G (endpointForest_acyclic m k h) (fun _ => 1)
    (endpointEdgeSign ε) (endpointEdgeSign_spec ε hε)
  refine ⟨fun x => (d x).re,fun x => ?_,?_⟩
  · rcases hd x with hh | hh <;> simp [hh]
  · ext x y
    rw [Matrix.mul_diagonal,Matrix.diagonal_mul,endpointUnsigned_entry]
    by_cases ha : G.Adj x y
    · have hx := congrArg (fun Z : Matrix _ _ ℂ => Z x y) hm
      rw [Matrix.mul_diagonal,Matrix.diagonal_mul] at hx
      simp only [signedForestAdjacency,forestAdjacency,Matrix.of_apply,ite_eq_left ha,
        Complex.ofReal_one,mul_one] at hx
      change d x * (endpointSignedAdjacency ε x y : ℂ) * d y = 1 at hx
      rw [ite_eq_left ha]
      rcases hd x with hx' | hx' <;> rcases hd y with hy' | hy' <;>
        simpa [hx',hy'] using congrArg Complex.re hx
    · rw [endpointSigned_off ε x y ha,ite_eq_right ha,mul_zero,zero_mul]

theorem endpointRadial_gauge_bound (ε : EndpointGroupIndex m k h → ℝ)
    (hε : ∀ g, ε g = 1 ∨ ε g = -1) :
    ‖endpointChildrenMatrix m k h + (endpointChildrenMatrix m k h)ᵀ‖ ≤ ‖endpointSignedAdjacency ε‖ := by
  obtain ⟨d,hd,hm⟩ := endpointRadial_gauge ε hε
  have hs : ‖Matrix.diagonal d‖ ≤ 1 := by
    rw [Matrix.l2_opNorm_diagonal]
    apply (pi_norm_le_iff_of_nonneg (by norm_num)).mpr
    intro x
    rcases hd x with hh | hh <;> simp [hh]
  rw [← hm]
  calc
    _ ≤ ‖Matrix.diagonal d * endpointSignedAdjacency ε‖ * ‖Matrix.diagonal d‖ := Matrix.l2_opNorm_mul _ _
    _ ≤ (‖Matrix.diagonal d‖ * ‖endpointSignedAdjacency ε‖) * ‖Matrix.diagonal d‖ := by
      gcongr; exact Matrix.l2_opNorm_mul _ _
    _ ≤ (1 * ‖endpointSignedAdjacency ε‖) * 1 := by gcongr
    _ = _ := by ring

end VertexSigns

section RayleighTest

def endpointRadialVector (m k h : ℕ) : endpointVertices m k h → ℝ :=
  ∑ i : Fin (h+1), endpointRadialLevel m k h i.val

private theorem endpointVector_dot_level (hb : 0<m*(k-1)) {j : ℕ} (hj : j ≤ h) :
    endpointRadialVector m k h ⬝ᵥ endpointRadialLevel m k h j = 1 := by
  unfold endpointRadialVector
  rw [sum_dotProduct]
  simp only [endpointRadialLevel_dot hb (Nat.le_of_lt_succ (Fin.isLt _))]
  change (∑ i : Fin (h+1), if i.val=j then (1:ℝ) else 0) = 1
  have he (i : Fin (h+1)) : i.val = j ↔ i = ⟨j,Nat.lt_succ_of_le hj⟩ := ⟨fun hh => Fin.ext hh, fun hh => congrArg Fin.val hh⟩
  simp [he]

theorem endpointRadialVector_normsq (hb : 0<m*(k-1)) :
    endpointRadialVector m k h ⬝ᵥ endpointRadialVector m k h = h+1 := by
  nth_rw 2 [endpointRadialVector]
  rw [dotProduct_sum]
  simp [fun i : Fin (h+1) => endpointVector_dot_level (h:=h) hb (Nat.le_of_lt_succ i.isLt)]

private theorem endpointVector_shift (hb : 0<m*(k-1)) :
    endpointRadialVector m k h ⬝ᵥ (endpointChildrenMatrix m k h *ᵥ endpointRadialVector m k h) =
      (h:ℝ) * Real.sqrt ((m*(k-1) : ℕ) : ℝ) := by
  let u := endpointRadialVector m k h
  change u ⬝ᵥ (endpointChildrenMatrix m k h *ᵥ ∑ i : Fin (h+1), endpointRadialLevel m k h i.val) = _
  rw [Matrix.mulVec_sum,dotProduct_sum,Fin.sum_univ_castSucc]
  have hj (i : Fin h) : u ⬝ᵥ (endpointChildrenMatrix m k h *ᵥ endpointRadialLevel m k h i.castSucc.val) =
      Real.sqrt ((m*(k-1) : ℕ) : ℝ) := by
    change endpointRadialVector m k h ⬝ᵥ (endpointChildrenMatrix m k h *ᵥ endpointRadialLevel m k h i.val) = _
    rw [endpointRadialLevel_shift_norm hb i.isLt, (endpointChildNorm m k h (Nat.zero_lt_of_lt i.isLt)).2.1,
      dotProduct_smul,smul_eq_mul,endpointVector_dot_level hb i.isLt,mul_one]
  simp only [hj, Fin.val_last, endpointRadialLevel_terminal, dotProduct_zero,add_zero,Finset.sum_const,
    Finset.card_univ,Fintype.card_fin,nsmul_eq_mul]

theorem endpointRadialVector_energy (hb : 0<m*(k-1)) :
    endpointRadialVector m k h ⬝ᵥ
      ((endpointChildrenMatrix m k h + (endpointChildrenMatrix m k h)ᵀ) *ᵥ endpointRadialVector m k h) =
      2 * Real.sqrt ((m*(k-1) : ℕ) : ℝ) * h := by
  rw [Matrix.add_mulVec, dotProduct_add, Matrix.dotProduct_transpose_mulVec,endpointVector_shift hb]
  ring

private theorem endpointQuot_bound {V : Type} [Fintype V] [DecidableEq V]
    (A : Matrix V V ℝ) (f : V → ℝ) : f ⬝ᵥ (A *ᵥ f) ≤ ‖A‖ * (f ⬝ᵥ f) := by
  let x : EuclideanSpace ℝ V := WithLp.toLp 2 f
  have hi : inner ℝ x x = f ⬝ᵥ f := by rw [EuclideanSpace.inner_eq_star_dotProduct]; change f ⬝ᵥ star f = _; rw [star_trivial]
  rw [← Matrix.inner_toEuclideanCLM A x x, ← hi, real_inner_self_eq_norm_sq]
  calc
    _ ≤ ‖x‖ * ‖Matrix.toEuclideanCLM (𝕜:=ℝ) (n:=V) A x‖ := real_inner_le_norm _ _
    _ ≤ ‖x‖ * (‖Matrix.toEuclideanCLM (𝕜:=ℝ) (n:=V) A‖ * ‖x‖) := by gcongr; exact (Matrix.toEuclideanCLM (𝕜:=ℝ) (n:=V) A).le_opNorm x
    _ = ‖A‖ * ‖x‖^2 := by rw [Matrix.l2_opNorm_toEuclideanCLM]; ring

/-- The uniform normalized sum of the genuine unit level indicators. -/
def endpointRadialTest (m k h : ℕ) : endpointVertices m k h → ℝ :=
  (Real.sqrt ((h:ℝ)+1))⁻¹ • endpointRadialVector m k h

theorem endpointRadialTest_values (hb : 0 < m*(k-1)) :
    let u := endpointRadialTest m k h
    u ⬝ᵥ u = 1 ∧
      u ⬝ᵥ ((endpointChildrenMatrix m k h + (endpointChildrenMatrix m k h)ᵀ) *ᵥ u) =
        2 * Real.sqrt ((m*(k-1) : ℕ) : ℝ) * h / (h+1) := by
  intro u
  have hp : 0 < (h:ℝ)+1 := by positivity
  have hs := Real.sq_sqrt hp.le
  have hne := (Real.sqrt_pos.mpr hp).ne'
  dsimp only [u,endpointRadialTest]
  simp only [smul_dotProduct,Matrix.mulVec_smul,dotProduct_smul,smul_eq_mul,
    endpointRadialVector_normsq hb,endpointRadialVector_energy hb]
  constructor
  · field_simp [hne]
    nlinarith
  · field_simp [hne,hp.ne']
    ring_nf at *
    nlinarith

theorem endpointRadial_unsigned (m k h : ℕ) :
    2 * Real.sqrt ((m*(k-1) : ℕ) : ℝ) * h / (h+1) ≤
      ‖endpointChildrenMatrix m k h + (endpointChildrenMatrix m k h)ᵀ‖ := by
  by_cases hb : 0 < m*(k-1)
  · have he := endpointQuot_bound (endpointChildrenMatrix m k h + (endpointChildrenMatrix m k h)ᵀ)
      (endpointRadialTest m k h)
    obtain ⟨hn,hq⟩ := endpointRadialTest_values (h:=h) hb
    rwa [hq,hn,mul_one] at he
  · have hz : m*(k-1)=0 := Nat.eq_zero_of_not_pos hb
    simp [hz]

end RayleighTest

section SigningBound

/-- Every group signing of the actual finite incidence sum has the radial lower bound. -/
theorem endpointRadial {m k h : ℕ} (ε : EndpointGroupIndex m k h → ℝ)
    (hε : ∀ g, ε g = 1 ∨ ε g = -1) :
    2 * Real.sqrt ((m*(k-1) : ℕ) : ℝ) * h / (h+1) ≤ ‖endpointSignedCovariance ε‖ :=
  (endpointRadial_unsigned m k h).trans
    ((endpointRadial_gauge_bound ε hε).trans (endpointRadial_parity_bound ε))

/-- At height one, two oppositely signed groups of two children attain a
positive radial quotient of two on the unsigned four-child star. -/
theorem endpointRadial_depth_one :
    let ε := fun g : EndpointGroupIndex 2 3 1 => if g.2.val = 0 then (-1:ℝ) else 1
    let u := endpointRadialTest 2 3 1
    u ⬝ᵥ u = 1 ∧ u ⬝ᵥ ((endpointChildrenMatrix 2 3 1 + (endpointChildrenMatrix 2 3 1)ᵀ) *ᵥ u) = 2 ∧
    (2:ℝ) ≤ ‖endpointSignedCovariance ε‖ := by
  intro ε u
  obtain ⟨hu,he⟩ := endpointRadialTest_values (m:=2) (k:=3) (h:=1) (by decide)
  have hg := endpointRadial ε (by intro g; dsimp [ε]; split <;> simp)
  norm_num [Real.sqrt_eq_iff_mul_self_eq] at he hg
  have h4 : Real.sqrt 4 = 2 := by
    nlinarith [Real.sq_sqrt (by norm_num : (0:ℝ) ≤ 4), Real.sqrt_nonneg (4:ℝ)]
  rw [h4] at he hg
  exact ⟨hu,he,hg⟩

end SigningBound

end
end AnisotropicBarriers
