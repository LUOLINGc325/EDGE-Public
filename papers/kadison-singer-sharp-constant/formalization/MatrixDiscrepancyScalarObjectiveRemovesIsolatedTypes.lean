import MatrixDiscrepancyRawDirectedVarianceCapsAndThePrunedScalarObjective
import Mathlib.Logic.Equiv.Sum
import Mathlib.Algebra.BigOperators.Group.Finset.Basic

open scoped BigOperators
open scoped NNReal

namespace AnisotropicBarriers


theorem profileRestrictedSum {T : Type*} [Fintype T] (p : T → Prop) [DecidablePred p]
    (k : T → T → ℝ≥0) (hcolumn : ∀ u v, ¬ p v → k u v = 0)
    (u : T) (g : T → ℝ≥0) :
    (∑ v : {v // p v}, k u v * g v) = ∑ v, k u v * g v := by
  classical
  change (∑ v : {v // p v}, (fun x : T => k u x * g x) v) = ∑ v, k u v * g v
  rw [← Finset.sum_subtype (Finset.univ.filter p) (by simp) (fun x : T => k u x * g x)]
  rw [Finset.sum_filter]
  refine Finset.sum_congr rfl ?_
  intro v hv
  by_cases hp : p v
  · simp [hp]
  · have hk : k u v = 0 := hcolumn u v hp
    simp [hp, hk]

theorem profileRestriction_le {T : Type*} [Fintype T]
    (p : T → Prop) [DecidablePred p] (k : T → T → ℝ≥0)
    (hcolumn : ∀ u v, ¬ p v → k u v = 0) (g : ProfileProbe T) :
    profileObjective (fun (u v : {t // p t}) => k (u : T) (v : T))
      (⟨fun u => g.val (u : T), fun u => g.property (u : T)⟩ : ProfileProbe {t // p t}) ≤
    profileObjective k g := by
  classical
  dsimp [profileObjective]
  refine Finset.sup_le ?_
  intro u hu
  have hsum := profileRestrictedSum (p := p) (k := k) hcolumn (u := (u : T)) (g := g.val)
  rw [hsum]
  exact Finset.le_sup (f := fun t : T => (g.val t)⁻¹ + ∑ v, k t v * g.val v)
    (Finset.mem_univ (u : T))

noncomputable def extendProfileProbe {T : Type*} (p : T → Prop) [DecidablePred p]
    (g : ProfileProbe {u // p u}) (e : ℝ≥0) (he : 0 < e) : ProfileProbe T :=
  ⟨fun u => if hu : p u then g.val ⟨u, hu⟩ else e⁻¹, by
    intro u
    by_cases hu : p u
    · simpa [dite_eq_left hu] using g.property ⟨u, hu⟩
    · simpa [dite_eq_right hu] using inv_pos.mpr he⟩

theorem profileExtension_le {T : Type*} [Fintype T]
    (p : T → Prop) [DecidablePred p] (k : T → T → ℝ≥0)
    (hrow : ∀ u v, ¬ p u → k u v = 0)
    (hcolumn : ∀ u v, ¬ p v → k u v = 0)
    (g : ProfileProbe {u // p u}) (e : ℝ≥0) (he : 0 < e) :
    profileObjective k (extendProfileProbe p g e he) ≤
      max (profileObjective (fun (u v : {t // p t}) => k (u : T) (v : T)) g) e := by
  classical
  dsimp [profileObjective]
  refine Finset.sup_le ?_
  intro u _
  by_cases hu : p u
  · have hsum :
        (∑ v : T, k u v * (extendProfileProbe p g e he).val v) =
          ∑ v : {t // p t}, k u (v : T) * g.val v := by
      rw [← profileRestrictedSum (p := p) (k := k) (hcolumn := hcolumn) (u := u)
        (g := (extendProfileProbe p g e he).val)]
      refine Finset.sum_congr rfl ?_
      intro v _
      have hv : (extendProfileProbe p g e he).val (v : T) = g.val v := by
        calc
          (extendProfileProbe p g e he).val (v : T)
              = g.val ⟨(v : T), v.property⟩ := by
                dsimp [extendProfileProbe]
                rw [dite_eq_left v.property]
          _ = g.val v := congrArg g.val (Subtype.ext rfl)
      rw [hv]
    have hinv : (extendProfileProbe p g e he).val u = g.val ⟨u, hu⟩ := by
      dsimp [extendProfileProbe]
      rw [dite_eq_left hu]
    rw [hinv, hsum]
    refine le_trans ?_ (le_max_left _ _)
    simpa using
      (Finset.le_sup (s := Finset.univ)
        (f := fun u : {t // p t} =>
          (g.val u)⁻¹ + ∑ v : {t // p t}, k (u : T) (v : T) * g.val v)
        (Finset.mem_univ (⟨u, hu⟩ : {t // p t})))
  · have hsum :
        (∑ v : T, k u v * (extendProfileProbe p g e he).val v) = 0 := by
      refine Finset.sum_eq_zero ?_
      intro v _
      simp [hrow u v hu]
    have hinv : ((extendProfileProbe p g e he).val u)⁻¹ = e := by
      dsimp [extendProfileProbe]
      rw [dite_eq_right hu]
      simp
    rw [hinv, hsum, add_zero]
    exact le_max_right _ _

theorem profileInfimum_restriction {T : Type*} [Fintype T]
    (p : T → Prop) [DecidablePred p] (k : T → T → ℝ≥0)
    (hrow : ∀ u v, ¬ p u → k u v = 0)
    (hcolumn : ∀ u v, ¬ p v → k u v = 0) :
    profileInfimum (fun (u v : {t // p t}) => k (u : T) (v : T)) =
      profileInfimum k := by
  classical
  have hle :
      profileInfimum (fun (u v : {t // p t}) => k (u : T) (v : T)) ≤
        profileInfimum k := by
    refine le_csInf (profileObjective_range_nonempty k) ?_
    intro y hy
    rcases hy with ⟨g, rfl⟩
    calc
      profileInfimum (fun (u v : {t // p t}) => k (u : T) (v : T))
          ≤ profileObjective (fun (u v : {t // p t}) => k (u : T) (v : T))
              (⟨fun u => g.val (u : T), fun u => g.property (u : T)⟩ :
                ProfileProbe {t // p t}) :=
            profileInfimum_le (fun (u v : {t // p t}) => k (u : T) (v : T)) _
      _ ≤ profileObjective k g :=
            profileRestriction_le (p := p) (k := k) (hcolumn := hcolumn) g
  have hge :
      profileInfimum k ≤
        profileInfimum (fun (u v : {t // p t}) => k (u : T) (v : T)) := by
    refine le_csInf
      (profileObjective_range_nonempty (fun (u v : {t // p t}) => k (u : T) (v : T))) ?_
    intro y hy
    rcases hy with ⟨g, rfl⟩
    refine le_of_forall_gt_imp_ge_of_dense ?_
    intro e hlt
    have he : 0 < e :=
      lt_of_le_of_lt
        zero_le
        hlt
    calc
      profileInfimum k
          ≤ profileObjective k (extendProfileProbe p g e he) :=
            profileInfimum_le k _
      _ ≤ max (profileObjective (fun (u v : {t // p t}) => k (u : T) (v : T)) g) e :=
            profileExtension_le (p := p) (k := k) (hrow := hrow) (hcolumn := hcolumn) g e he
      _ ≤ e := max_le (le_of_lt hlt) le_rfl
  exact le_antisymm hle hge

private def reindexProbe {T U : Type*} (e : T ≃ U) (g : ProfileProbe U) : ProfileProbe T :=
  ⟨fun t => g.val (e t), fun t => g.property (e t)⟩

private theorem profileObjective_reindex {T U : Type*} [Fintype T] [Fintype U]
    (e : T ≃ U) (k : U → U → ℝ≥0) (g : ProfileProbe U) :
    profileObjective (fun t v => k (e t) (e v)) (reindexProbe e g) = profileObjective k g := by
  let f (u : U) := (g.val u)⁻¹ + ∑ v, k u v * g.val v
  have hsum (t : T) : (∑ v, k (e t) (e v) * g.val (e v)) = ∑ v, k (e t) v * g.val v :=
    Fintype.sum_equiv e _ _ fun _ => rfl
  simp only [profileObjective, reindexProbe, hsum]
  change (Finset.univ : Finset T).sup (f ∘ e.toEmbedding) = Finset.univ.sup f
  rw [← Finset.sup_map]
  simp

private theorem profileInfimum_reindex {T U : Type*} [Fintype T] [Fintype U]
    (e : T ≃ U) (k : U → U → ℝ≥0) :
    profileInfimum (fun t v => k (e t) (e v)) = profileInfimum k := by
  unfold profileInfimum
  congr 1
  ext a
  constructor
  · rintro ⟨g, rfl⟩
    refine ⟨reindexProbe e.symm g, ?_⟩
    have h : reindexProbe e (reindexProbe e.symm g) = g := by
      apply Subtype.ext
      funext t
      simp [reindexProbe]
    rw [← profileObjective_reindex e, h]
  · rintro ⟨g, rfl⟩
    exact ⟨reindexProbe e g, profileObjective_reindex e k g⟩

def restrictProfileCaps {L R : Type*} (s : ProfileCaps L R) (p : L → Prop) (q : R → Prop) :
    ProfileCaps {l // p l} {r // q r} :=
  ⟨fun l r => s.lr l r, fun r l => s.rl r l⟩

/-- Deleting any collection of isolated types preserves the pruned scalar objective. -/
theorem profileIsolatedScalars {L R : Type*} [Fintype L] [Fintype R] (s : ProfileCaps L R)
    (p : L → Prop) (q : R → Prop) [DecidablePred p] [DecidablePred q]
    (hp : ∀ l, ¬ p l → ∀ v, ¬ s.active (Sum.inl l) v)
    (hq : ∀ r, ¬ q r → ∀ v, ¬ s.active (Sum.inr r) v) :
    profileScalars (restrictProfileCaps s p q) = profileScalars s := by
  let a : L ⊕ R → Prop := Sum.elim p q
  letI : DecidablePred a := fun x => by
    cases x with
    | inl l => exact ‹DecidablePred p› l
    | inr r => exact ‹DecidablePred q› r
  have hr : ∀ u v, ¬ a u → s.prune.cap u v = 0 := by
    rintro (l | r) v h
    · exact nonpos_iff_eq_zero.mp (not_lt.mp (hp l h v))
    · exact nonpos_iff_eq_zero.mp (not_lt.mp (hq r h v))
  have hc : ∀ u v, ¬ a v → s.prune.cap u v = 0 := by
    intro u v hv
    apply nonpos_iff_eq_zero.mp
    apply not_lt.mp
    intro h
    exact (not_lt_of_ge (le_of_eq (hr v u hv))) ((s.active_symm u v).mp h)
  let e : {v // a v} ≃ {l // p l} ⊕ {r // q r} := Equiv.subtypeSum
  have hk : (fun (u v : {x // a x}) => (restrictProfileCaps s p q).prune.cap (e u) (e v)) =
      (fun (u v : {x // a x}) => s.prune.cap u v) := by
    funext u v
    rcases u with ⟨u | u, hu⟩ <;> rcases v with ⟨v | v, hv⟩ <;> rfl
  have he := profileInfimum_reindex e (restrictProfileCaps s p q).prune.cap
  rw [hk, profileInfimum_restriction a s.prune.cap hr hc] at he
  exact congrArg (fun x : ℝ≥0 => (x : ℝ)) he.symm

theorem profileScalars_zero_of_inactive {L R : Type*} [Fintype L] [Fintype R]
    (s : ProfileCaps L R) (h : ∀ u v, ¬ s.active u v) : profileScalars s = 0 := by
  have hk : s.prune.cap = fun _ _ => 0 :=
    funext fun u => funext fun v => nonpos_iff_eq_zero.mp (not_lt.mp (h u v))
  simp only [profileScalars, hk, profileInfimum_zero, NNReal.coe_zero]

theorem profileScalars_zero_of_empty_left {L R : Type*} [Fintype L] [Fintype R] [IsEmpty L]
    (s : ProfileCaps L R) : profileScalars s = 0 := by
  apply profileScalars_zero_of_inactive
  rintro (l | r) (l' | r')
  all_goals first | exact isEmptyElim l | exact isEmptyElim l' | simp [ProfileCaps.active, ProfileCaps.cap]

theorem profileScalars_zero_of_empty_right {L R : Type*} [Fintype L] [Fintype R] [IsEmpty R]
    (s : ProfileCaps L R) : profileScalars s = 0 := by
  apply profileScalars_zero_of_inactive
  rintro (l | r) (l' | r')
  all_goals first | exact isEmptyElim r | exact isEmptyElim r' | simp [ProfileCaps.active, ProfileCaps.cap]


private def capsWithIsolatedType : ProfileCaps (Fin 2) Unit :=
  ⟨fun l _ => if l = 0 then 2 else 0, fun _ l => if l = 0 then 3 else 0⟩

example : capsWithIsolatedType.active (Sum.inl 0) (Sum.inr ()) := by
  have h2 : (0 : ℝ≥0) < 2 := zero_lt_two
  have h3 : (0 : ℝ≥0) < 3 := zero_lt_three
  simp [capsWithIsolatedType, ProfileCaps.active, ProfileCaps.cap, ProfileCaps.prune, h2, h3]

example :
    profileScalars (restrictProfileCaps capsWithIsolatedType (· = 0) (fun _ => True)) =
      profileScalars capsWithIsolatedType := by
  refine profileIsolatedScalars capsWithIsolatedType (fun l : Fin 2 => l = 0)
    (fun _ : Unit => True) ?_ ?_
  · intro l hl v
    cases v <;> simp [capsWithIsolatedType, ProfileCaps.active, ProfileCaps.cap, ProfileCaps.prune, hl]
  · simp

example (s : ProfileCaps Empty Empty) : profileScalars s = 0 :=
  profileScalars_zero_of_empty_left s

end AnisotropicBarriers
