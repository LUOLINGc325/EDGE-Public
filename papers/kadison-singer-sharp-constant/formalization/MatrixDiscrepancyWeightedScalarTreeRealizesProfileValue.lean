import MatrixDiscrepancyIdealWeightedScalarTreeAndItsHistories
import MatrixDiscrepancyScalarObjectiveRemovesIsolatedTypes
import MatrixDiscrepancyFiniteTypeTreeVariationalTheorem
import MatrixDiscrepancyUpperSpectralEdgeAndFiniteBalls

open Matrix
open scoped BigOperators ComplexOrder NNReal
namespace AnisotropicBarriers
noncomputable section
variable {L R : Type} [Fintype L] [Fintype R] [DecidableEq L] [DecidableEq R]

/-- Each actual scalar type tree has a finite-ball exhaustion of its root edge. -/
theorem profileScalar_root_ball (s : ProfileCaps L R) (root v : L ⊕ R) :
    let T := profileScalarTreeModel s root
    let H := typeRootedTree T v
    H.resolventEdge = sSup (Set.range H.ballUpperEdge) ∧
      ∀ n, Module.End.HasEigenvalue (H.ballCompression n).toLinearMap (H.ballUpperEdge n : ℂ) := by
  let T := profileScalarTreeModel s root
  let H := typeRootedTree T v
  exact ⟨(treeRayleigh H).2.1, (treeRayleigh H).2.2⟩

/-- The genuine type-tree matrix probe infimum is the maximum of its root edges. -/
theorem profileScalar_treeVariation (s : ProfileCaps L R) (root : L ⊕ R) :
    sInf (Set.range (treeProbeMaximum (profileScalarTreeModel s root))) =
      treeMaximumEdge (profileScalarTreeModel s root) :=
  treeVariation (profileScalarTreeModel s root)

/-- A child uses the directed cap while reverse traversal uses its adjoint. -/
theorem profileScalar_directed_edge (s : ProfileCaps L R) (root v : L ⊕ R)
    (w : (profileScalarTreeModel s root).Child v) (i j : Fin 1) :
    (profileScalarTreeModel s root).edge v w i j =
      (Real.sqrt (s.prune.cap v w.val : ℝ) : ℂ) ∧
    ((profileScalarTreeModel s root).edge v w)ᴴ i j =
      (Real.sqrt (s.prune.cap v w.val : ℝ) : ℂ) :=
  ⟨profileScalarTree_edge s root v w i j, profileScalarTree_edge_adjoint s root v w i j⟩

omit [DecidableEq L] [DecidableEq R] in
/-- Inactive profiles have zero scalar variational value. -/
theorem profileScalar_inactive (s : ProfileCaps L R) (h : ∀ v w, ¬s.active v w) :
    profileScalars s = 0 := profileScalars_zero_of_inactive s h
end
end AnisotropicBarriers

open Matrix
open scoped BigOperators ComplexOrder NNReal
namespace AnisotropicBarriers.ScalarProfile
noncomputable section
local instance (p : Prop) : Decidable p := Classical.propDecidable p
set_option backward.isDefEq.respectTransparency false
variable {L R : Type} [Fintype L] [Fintype R] [DecidableEq L] [DecidableEq R]
private abbrev One := Matrix (Fin 1) (Fin 1) ℂ

/-- A real scalar acting on the one-dimensional complex fiber. -/
def scalarMatrix (x : ℝ) : One := (x : ℂ) • 1

@[simp] theorem scalarMatrix_apply (x : ℝ) (i j : Fin 1) : scalarMatrix x i j = (x : ℂ) := by
  have h : i = j := Subsingleton.elim _ _
  simp [scalarMatrix, Matrix.smul_apply, h]

theorem scalarMatrix_positive (x : ℝ) (hx : 0 < x) : (scalarMatrix x).PosDef := by
  change ((x : ℂ) • (1 : One)).PosDef
  exact Matrix.PosDef.one.smul (Complex.pos_iff.mpr ⟨hx, rfl⟩ : (0 : ℂ) < (x : ℂ))

theorem scalarMatrix_inverse (x : ℝ) (hx : 0 < x) : (scalarMatrix x)⁻¹ = scalarMatrix x⁻¹ := by
  apply Matrix.inv_eq_left_inv
  ext i j
  have hij : i = j := Subsingleton.elim _ _
  simp [Matrix.mul_apply, Matrix.one_apply, hij, hx.ne']

private theorem entry_positive (A : matrixModel (Fin 1)) (ha : A.val.PosDef) : 0 < A.val 0 0 := by
  simpa [Matrix.det_fin_one] using ha.det_pos

def lift (s : ProfileCaps L R) (root : L ⊕ R) (g : ProfileProbe (L ⊕ R)) :
    treeTypeProbes (profileScalarTreeModel s root) := fun v =>
  let hp := scalarMatrix_positive (g.val v) (g.property v)
  ⟨⟨scalarMatrix (g.val v), hp.isHermitian⟩, hp⟩

def read (s : ProfileCaps L R) (root : L ⊕ R) (G : treeTypeProbes (profileScalarTreeModel s root)) :
    ProfileProbe (L ⊕ R) :=
  ⟨fun v => ⟨((G v).val.val (0 : Fin 1) (0 : Fin 1)).re,
      (Complex.pos_iff.mp (entry_positive (G v).val (G v).property)).1.le⟩,
    fun v => (Complex.pos_iff.mp (entry_positive (G v).val (G v).property)).1⟩

theorem read_lift (s : ProfileCaps L R) (root : L ⊕ R) (g : ProfileProbe (L ⊕ R)) :
    read s root (lift s root g) = g := by
  apply Subtype.ext
  funext v
  apply NNReal.eq
  change (scalarMatrix (g.val v) 0 0).re = _
  simp

theorem lift_read (s : ProfileCaps L R) (root : L ⊕ R) (G : treeTypeProbes (profileScalarTreeModel s root)) :
    lift s root (read s root G) = G := by
  funext v
  apply Subtype.ext
  apply Subtype.ext
  apply Matrix.ext
  intro i j
  change Fin 1 at i j
  have hi : i = 0 := Subsingleton.elim _ _
  have hj : j = 0 := Subsingleton.elim _ _
  subst i
  subst j
  change scalarMatrix ((G v).val.val (0 : Fin 1) (0 : Fin 1)).re 0 0 = _
  rw [scalarMatrix_apply]
  apply Complex.ext
  · rfl
  · exact (Complex.pos_iff.mp (entry_positive (G v).val (G v).property)).2

 
def probeEquiv (s : ProfileCaps L R) (root : L ⊕ R) :
    ProfileProbe (L ⊕ R) ≃ treeTypeProbes (profileScalarTreeModel s root) :=
  ⟨lift s root, read s root, read_lift s root, lift_read s root⟩

 
def row (s : ProfileCaps L R) (g : ProfileProbe (L ⊕ R)) (v : L ⊕ R) : ℝ≥0 :=
  (g.val v)⁻¹ + ∑ w, s.prune.cap v w * g.val w

theorem activeSum (s : ProfileCaps L R) (root v : L ⊕ R) (g : ProfileProbe (L ⊕ R)) :
    (∑ w : (profileScalarTreeModel s root).Child v, s.prune.cap v w.val * g.val w.val) =
      ∑ w, s.prune.cap v w * g.val w := by
  classical
  apply profileRestrictedSum (s.active v) (fun _ w => s.prune.cap v w) _ v g.val
  intro _ w hw
  exact nonpos_iff_eq_zero.mp (not_lt.mp hw)

theorem cost (s : ProfileCaps L R) (root v : L ⊕ R) (g : ProfileProbe (L ⊕ R)) :
    (treeProbeCost (profileScalarTreeModel s root) (lift s root g) v).val = scalarMatrix (row s g v) := by
  let T := profileScalarTreeModel s root
  let E (w : T.Child v) : One := T.edge v w
  have hedge (w : T.Child v) (i j : Fin 1) :
      ((E w)ᴴ * scalarMatrix (g.val w.val) * E w) i j =
        ((s.prune.cap v w.val * g.val w.val : ℝ≥0) : ℂ) := by
    rw [Matrix.mul_apply, Fin.sum_univ_one, Matrix.mul_apply, Fin.sum_univ_one,
      scalarMatrix_apply]
    dsimp only [E, T]
    rw [profileScalarTree_edge_adjoint, profileScalarTree_edge]
    have hsq := profileScalarTree_edge_square s root v w (0 : Fin 1) (0 : Fin 1)
    rw [profileScalarTree_edge] at hsq
    push_cast
    linear_combination (g.val w.val : ℂ) * hsq
  ext i j
  change Fin 1 at i j
  change ((scalarMatrix (g.val v))⁻¹ + ∑ w : T.Child v,
      (E w)ᴴ * scalarMatrix (g.val w.val) * E w) i j = _
  erw [Matrix.add_apply, scalarMatrix_inverse _ (g.property v), scalarMatrix_apply, scalarMatrix_apply,
    Matrix.sum_apply]
  simp only [hedge]
  unfold row
  rw [← activeSum s root v g]
  push_cast
  rfl

theorem eigenvalue (s : ProfileCaps L R) (root v : L ⊕ R) (g : ProfileProbe (L ⊕ R)) :
    treeProbeEigenvalue (profileScalarTreeModel s root) (lift s root g) v = (row s g v : ℝ) := by
  let A : matrixModel (Fin 1) := treeProbeCost (profileScalarTreeModel s root) (lift s root g) v
  have h := (matrixLargestEigenvalue_isGreatest A).1
  have he : A.val = algebraMap ℝ One (row s g v : ℝ) := by
    rw [cost, Algebra.algebraMap_eq_smul_one]
    exact (RCLike.real_smul_eq_coe_smul (K := ℂ) (row s g v : ℝ) (1 : One)).symm
  rw [he, spectrum.scalar_eq] at h
  exact h

end
end AnisotropicBarriers.ScalarProfile

open Matrix
open scoped BigOperators ComplexOrder NNReal
namespace AnisotropicBarriers.ScalarProfile
noncomputable section
variable {L R : Type} [Fintype L] [Fintype R] [DecidableEq L] [DecidableEq R]

private theorem sup_real {I : Type*} [Fintype I] [Nonempty I] (f : I → ℝ≥0) :
    sSup (Set.range fun i => (f i : ℝ)) = (Finset.univ.sup f : ℝ≥0) := by
  apply le_antisymm
  · apply csSup_le (Set.range_nonempty _)
    rintro y ⟨i, rfl⟩
    exact_mod_cast (Finset.le_sup (s := Finset.univ) (f := f) (Finset.mem_univ i))
  · obtain ⟨i, _, hi⟩ := Finset.exists_mem_eq_sup Finset.univ Finset.univ_nonempty f
    rw [hi]
    exact le_csSup (Set.finite_range _).bddAbove ⟨i, rfl⟩

theorem maximum (s : ProfileCaps L R) (root : L ⊕ R) (g : ProfileProbe (L ⊕ R)) :
    treeProbeMaximum (profileScalarTreeModel s root) (lift s root g) = (profileObjective s.prune.cap g : ℝ) := by
  let : Nonempty (L ⊕ R) := ⟨root⟩
  exact (congrArg (fun f : (L ⊕ R) → ℝ => sSup (Set.range f))
    (funext fun v => eigenvalue s root v g)).trans (sup_real (row s g))

theorem objective_range (s : ProfileCaps L R) (root : L ⊕ R) :
    Set.range (treeProbeMaximum (profileScalarTreeModel s root)) =
      (fun x : ℝ≥0 => (x : ℝ)) '' Set.range (profileObjective s.prune.cap) := by
  ext y
  constructor
  · rintro ⟨G, rfl⟩
    let g := read s root G
    refine ⟨_, ⟨g, rfl⟩, ?_⟩
    calc
      _ = treeProbeMaximum (profileScalarTreeModel s root) (lift s root g) := (maximum s root g).symm
      _ = _ := congrArg _ (lift_read s root G)
  · rintro ⟨_, ⟨g, rfl⟩, rfl⟩
    exact ⟨lift s root g, maximum s root g⟩

theorem maximumEdge (s : ProfileCaps L R) (root : L ⊕ R) :
    treeMaximumEdge (profileScalarTreeModel s root) = profileScalars s := by
  rw [← treeVariation, objective_range, ← profileScalars_eq_sInf]

/-- The actual rooted model with its type as the root, including isolated types. -/
abbrev rooted (s : ProfileCaps L R) (v : L ⊕ R) : treeHilbertModel :=
  typeRootedTree (profileScalarTreeModel s v) v

theorem edge_supremum (s : ProfileCaps L R) :
    profileScalars s = sSup (Set.range fun v : L ⊕ R => (rooted s v).resolventEdge) := by
  rcases isEmpty_or_nonempty (L ⊕ R) with h | hn
  · have := h
    rw [profileScalars_zero_of_inactive s (fun u => isEmptyElim u)]
    rw [Set.range_eq_empty, Real.sSup_empty]
  · exact (maximumEdge s hn.some).symm

theorem attained (s : ProfileCaps L R) (root : L ⊕ R) :
    ∃ v : L ⊕ R, (rooted s v).resolventEdge = profileScalars s := by
  have : Nonempty (L ⊕ R) := ⟨root⟩
  rw [edge_supremum]
  exact (Set.range_nonempty _).csSup_mem (Set.finite_range _)

theorem ball_edge (s : ProfileCaps L R) (v : L ⊕ R) (n : ℕ) :
    (rooted s v).ballUpperEdge n ≤ (rooted s v).resolventEdge := by
  let H := rooted s v
  have hb : BddAbove (Set.range H.ballUpperEdge) := by
    refine ⟨‖H.treeAdjacency‖, ?_⟩
    rintro _ ⟨k, rfl⟩
    exact H.ballUpperEdge_bound k
  exact (le_csSup hb ⟨n, rfl⟩).trans_eq (profileScalar_root_ball s v v).1.symm

theorem edge_bound (s : ProfileCaps L R) (v : L ⊕ R) : (rooted s v).resolventEdge ≤ profileScalars s := by
  rw [edge_supremum]
  exact le_csSup (Set.finite_range _).bddAbove ⟨v, rfl⟩

theorem ball_supremum (s : ProfileCaps L R) :
    profileScalars s = sSup (Set.range fun p : (L ⊕ R) × ℕ => (rooted s p.1).ballUpperEdge p.2) := by
  rcases isEmpty_or_nonempty (L ⊕ R) with h | hn
  · have := h
    rw [profileScalars_zero_of_inactive s (fun u => isEmptyElim u)]
    rw [Set.range_eq_empty, Real.sSup_empty]
  have : Nonempty (L ⊕ R) := hn
  let root := hn.some
  let S := Set.range fun p : (L ⊕ R) × ℕ => (rooted s p.1).ballUpperEdge p.2
  have upper : ∀ y ∈ S, y ≤ profileScalars s := by
    rintro _ ⟨⟨v, k⟩, rfl⟩
    exact (ball_edge s v k).trans (edge_bound s v)
  have hb : BddAbove S := ⟨_, upper⟩
  apply le_antisymm _ (csSup_le (Set.range_nonempty _) upper)
  obtain ⟨v, hv⟩ := attained s root
  rw [← hv, (profileScalar_root_ball s v v).1]
  apply csSup_le (Set.range_nonempty _)
  rintro _ ⟨k, rfl⟩
  exact le_csSup hb ⟨(v, k), rfl⟩

end
end AnisotropicBarriers.ScalarProfile

open Matrix
open scoped BigOperators ComplexOrder NNReal
namespace AnisotropicBarriers
noncomputable section
open ScalarProfile
variable {L R : Type} [Fintype L] [Fintype R] [DecidableEq L] [DecidableEq R]

theorem profileScalarTree_child_iff (s : ProfileCaps L R) (root v w : L ⊕ R) :
    (∃! e : (profileScalarTreeModel s root).Child v,
      (profileScalarTreeModel s root).target v e = w) ↔ s.active v w := by
  constructor
  · rintro ⟨e, he, _⟩
    change e.val = w at he
    rw [← he]
    exact e.property
  · intro hw
    refine ⟨⟨w, hw⟩, rfl, ?_⟩
    intro e he
    exact Subtype.ext he

theorem profileScalarTree_isolated (s : ProfileCaps L R) (v : L ⊕ R)
    (h : ∀ w, ¬s.active v w) : (rooted s v).resolventEdge = 0 :=
  (rooted s v).treeUpperEdge_isolated_root ⟨fun e => h e.val e.property⟩

/-- Deleting arbitrary isolated types preserves the maximum of the genuine rooted edges,
including when deletion leaves an empty alphabet. -/
theorem profileScalarTree_delete_isolated (s : ProfileCaps L R)
    (p : L → Prop) (q : R → Prop) [DecidablePred p] [DecidablePred q]
    (hp : ∀ l, ¬p l → ∀ v, ¬s.active (Sum.inl l) v)
    (hq : ∀ r, ¬q r → ∀ v, ¬s.active (Sum.inr r) v) :
    sSup (Set.range fun v => (rooted (restrictProfileCaps s p q) v).resolventEdge) =
      sSup (Set.range fun v => (rooted s v).resolventEdge) := by
  rw [← edge_supremum, ← edge_supremum, profileIsolatedScalars s p q hp hq]

/-- Spectral and scalar variational realizations of the pruned profile (13). -/
structure ProfileScalarTreeRealization (s : ProfileCaps L R) : Prop where
  maximum : profileScalars s = sSup (Set.range fun v => (rooted s v).resolventEdge)
  finiteBalls : profileScalars s =
    sSup (Set.range fun t : (L ⊕ R) × ℕ => (rooted s t.1).ballUpperEdge t.2)
  attained : ∀ _root : L ⊕ R, ∃ v, (rooted s v).resolventEdge = profileScalars s
  variation : ∀ root, sInf (Set.range (treeProbeMaximum (profileScalarTreeModel s root))) =
    profileScalars s ∧ treeMaximumEdge (profileScalarTreeModel s root) = profileScalars s
  probeCosts : ∀ root v g, (treeProbeCost (profileScalarTreeModel s root)
    (probeEquiv s root g) v).val = scalarMatrix (row s g v)
  probeMaximum : ∀ root g, treeProbeMaximum (profileScalarTreeModel s root) (probeEquiv s root g) =
    (profileObjective s.prune.cap g : ℝ)
  rootBalls : ∀ v, (rooted s v).resolventEdge = sSup (Set.range (rooted s v).ballUpperEdge) ∧
    ∀ n, Module.End.HasEigenvalue ((rooted s v).ballCompression n).toLinearMap
      ((rooted s v).ballUpperEdge n : ℂ)
  children : ∀ root v w, (∃! e : (profileScalarTreeModel s root).Child v,
    (profileScalarTreeModel s root).target v e = w) ↔ s.active v w
  directed : ∀ root v (w : (profileScalarTreeModel s root).Child v) (i j : Fin 1),
    (profileScalarTreeModel s root).edge v w i j = (Real.sqrt (s.prune.cap v w.val : ℝ) : ℂ) ∧
    ((profileScalarTreeModel s root).edge v w)ᴴ i j = (Real.sqrt (s.prune.cap v w.val : ℝ) : ℂ)
  reverseTransfer : ∀ v,
    let H := rooted s v
    ∀ w e, (H.edgeTransfer w e).adjoint = H.edgeTransferBack w e
  isolatedRoot : ∀ v, (∀ w, ¬s.active v w) → (rooted s v).resolventEdge = 0
  isolatedTypes : ∀ (p : L → Prop) (q : R → Prop) [DecidablePred p] [DecidablePred q],
    (∀ l, ¬p l → ∀ v, ¬s.active (Sum.inl l) v) → (∀ r, ¬q r → ∀ v, ¬s.active (Sum.inr r) v) →
    sSup (Set.range fun v => (rooted (restrictProfileCaps s p q) v).resolventEdge) =
      sSup (Set.range fun v => (rooted s v).resolventEdge)
  inactive : (∀ v w, ¬s.active v w) → profileScalars s = 0

/-- The directed scalar type trees realize ρ as their maximal spectral edge and as
the supremum of the top eigenvalues of their finite root balls. -/
theorem profileScalarTree (s : ProfileCaps L R) : ProfileScalarTreeRealization s where
  maximum := edge_supremum s
  finiteBalls := ball_supremum s
  attained := ScalarProfile.attained s
  variation root := ⟨(profileScalar_treeVariation s root).trans (maximumEdge s root), maximumEdge s root⟩
  probeCosts := cost s
  probeMaximum := ScalarProfile.maximum s
  rootBalls v := profileScalar_root_ball s v v
  children := profileScalarTree_child_iff s
  directed := profileScalar_directed_edge s
  reverseTransfer v := (rooted s v).edgeTransfer_adjoint
  isolatedRoot := profileScalarTree_isolated s
  isolatedTypes p q _ _ hp hq := profileScalarTree_delete_isolated s p q hp hq
  inactive := profileScalar_inactive s

end
end AnisotropicBarriers

open Matrix
open scoped BigOperators ComplexOrder NNReal
namespace AnisotropicBarriers
noncomputable section

/-- With caps 1 and 4, the two parent-to-child amplitudes are 1 and 2. Traversing
either existing edge backwards uses the adjoint of its own amplitude. -/
theorem profileScalarTree_asymmetric_witness :
    let s : ProfileCaps Unit Unit := ⟨fun _ _ => 1, fun _ _ => 4⟩
    let l : Unit ⊕ Unit := Sum.inl ()
    let r : Unit ⊕ Unit := Sum.inr ()
    let T := profileScalarTreeModel s l
    ∃ e : T.Child l, ∃ f : T.Child r,
      T.target l e = r ∧ T.target r f = l ∧
      T.edge l e (0 : Fin 1) (0 : Fin 1) = 1 ∧ (T.edge l e)ᴴ (0 : Fin 1) (0 : Fin 1) = 1 ∧
      T.edge r f (0 : Fin 1) (0 : Fin 1) = 2 ∧ (T.edge r f)ᴴ (0 : Fin 1) (0 : Fin 1) = 2 := by
  dsimp only
  let s : ProfileCaps Unit Unit := ⟨fun _ _ => 1, fun _ _ => 4⟩
  let l : Unit ⊕ Unit := Sum.inl ()
  let r : Unit ⊕ Unit := Sum.inr ()
  have h : s.active l r := by norm_num [s, l, r, ProfileCaps.active, ProfileCaps.prune, ProfileCaps.cap]
  let e : (profileScalarTreeModel s l).Child l := ⟨r, h⟩
  let f : (profileScalarTreeModel s l).Child r := ⟨l, (s.active_symm l r).mp h⟩
  obtain ⟨he, hea⟩ := profileScalar_directed_edge s l l e 0 0
  obtain ⟨hf, hfa⟩ := profileScalar_directed_edge s l r f 0 0
  have hl : (Real.sqrt (s.prune.cap l e.val : ℝ) : ℂ) = 1 := by
    norm_num [e, s, l, r, ProfileCaps.prune, ProfileCaps.cap]
  have hfour : Real.sqrt 4 = 2 := (Real.sqrt_eq_iff_eq_sq (by norm_num) (by norm_num)).2 (by norm_num)
  have hr : (Real.sqrt (s.prune.cap r f.val : ℝ) : ℂ) = 2 := by
    norm_num [f, s, l, r, ProfileCaps.prune, ProfileCaps.cap, hfour]
  exact ⟨e, f, rfl, rfl, he.trans hl, hea.trans hl, hf.trans hr, hfa.trans hr⟩

end
end AnisotropicBarriers
