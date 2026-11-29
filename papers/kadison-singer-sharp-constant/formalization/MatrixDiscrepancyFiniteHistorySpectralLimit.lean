import MatrixDiscrepancyCompressedAdjacencyCoefficientByHistory
import MatrixDiscrepancyIdealWeightedScalarTreeAndItsHistories
import Mathlib.Analysis.SpecificLimits.Basic
import Mathlib.Analysis.InnerProductSpace.Rayleigh

open Filter
open scoped Topology
namespace AnisotropicBarriers
noncomputable section
variable {L R : Type} [Fintype L] [Fintype R]

/-- The actual directed floor divided by the common denominator tends to its pruned cap. -/
theorem finiteProfileFloor_ratio (s : ProfileCaps L R) (v w : L ⊕ R) :
    Tendsto (fun N : ℕ => (finiteProfileFloor s N v w : ℝ) / N) atTop
      (𝓝 (s.prune.cap v w : ℝ)) := by
  have hcap : 0 ≤ (s.prune.cap v w : ℝ) := by positivity
  have h := (tendsto_nat_floor_mul_div_atTop hcap).comp
    (tendsto_natCast_atTop_atTop : Tendsto (fun N : ℕ => (N : ℝ)) atTop atTop)
  simpa only [finiteProfileFloor, mul_comm, Function.comp_def] using h

/-- The removed parent slot is either zero or one. -/
theorem historyParentSlot_le_one {T : Type} (p : Option T) (w : T) :
    floorParentSlot p w ≤ 1 := by
  classical
  unfold floorParentSlot
  split <;> omega

/-- Parent deletion changes the normalized floor by at most one over the denominator,
even when the floor itself is zero. -/
theorem finiteProfileFloor_sub_ratio (s : ProfileCaps L R) (v w : L ⊕ R)
    (p : Option (L ⊕ R)) :
    Tendsto (fun N : ℕ => ((finiteProfileFloor s N v w - floorParentSlot p w : ℕ) : ℝ) / N)
      atTop (𝓝 (s.prune.cap v w : ℝ)) := by
  have hfloor := finiteProfileFloor_ratio s v w
  have hinv : Tendsto (fun N : ℕ => (1 : ℝ) / N) atTop (𝓝 0) :=
    tendsto_one_div_atTop_nhds_zero_nat
  have hlo : Tendsto (fun N : ℕ => (finiteProfileFloor s N v w : ℝ) / N - 1 / N)
      atTop (𝓝 (s.prune.cap v w : ℝ)) := by
    simpa using hfloor.sub hinv
  apply tendsto_of_tendsto_of_tendsto_of_le_of_le' hlo hfloor
  · filter_upwards [eventually_ge_atTop 1] with N hN
    have hn : (0 : ℝ) < N := by exact_mod_cast (show 0 < N by omega)
    have hs := historyParentSlot_le_one p w
    have hnat : finiteProfileFloor s N v w ≤
        (finiteProfileFloor s N v w - floorParentSlot p w) + 1 := by omega
    have hr : (finiteProfileFloor s N v w : ℝ) ≤
        ((finiteProfileFloor s N v w - floorParentSlot p w : ℕ) : ℝ) + 1 := by exact_mod_cast hnat
    rw [← sub_div]
    apply div_le_div_of_nonneg_right _ hn.le
    linarith
  · filter_upwards [eventually_ge_atTop 1] with N hN
    apply div_le_div_of_nonneg_right _ (by positivity)
    exact_mod_cast Nat.sub_le (finiteProfileFloor s N v w) (floorParentSlot p w)

/-- Square-root continuity gives the actual parent-corrected edge-weight limit. -/
theorem finiteProfileFloor_sqrt_ratio (s : ProfileCaps L R) (v w : L ⊕ R)
    (p : Option (L ⊕ R)) :
    Tendsto (fun N : ℕ => Real.sqrt (((finiteProfileFloor s N v w - floorParentSlot p w : ℕ) : ℝ) / N))
      atTop (𝓝 (Real.sqrt (s.prune.cap v w : ℝ))) :=
  Real.continuous_sqrt.continuousAt.tendsto.comp (finiteProfileFloor_sub_ratio s v w p)

/-- Every realized directed history extension has the correct scalar edge limit.
The finite history and the root/depth are fixed before the denominator varies. -/
theorem historyExtension_limit (s : ProfileCaps L R) (root : L ⊕ R) (h : ℕ)
    (a b : profileHistoryBall s root h) (w : L ⊕ R)
    (hab : b.val.val = a.val.val ++ [w]) :
    Tendsto (fun N : ℕ => floorHistoryCompression ⟨s,N,h,root⟩ a b) atTop
      (𝓝 (Real.sqrt (s.prune.cap (floorHistoryState ⟨s,0,h,root⟩ a).2.1 w : ℝ))) := by
  obtain ⟨N₀, _, hN₀⟩ := historyCompression s root h
  have he : ∀ᶠ N : ℕ in atTop,
      floorHistoryCompression ⟨s,N,h,root⟩ a b =
        Real.sqrt (((finiteProfileFloor s N (floorHistoryState ⟨s,0,h,root⟩ a).2.1 w -
          floorParentSlot (floorHistoryState ⟨s,0,h,root⟩ a).1 w : ℕ) : ℝ) / N) := by
    filter_upwards [eventually_ge_atTop N₀] with N hN
    exact ((hN₀ N hN).2.2.2.1 a b w hab).2.2.1
  exact (finiteProfileFloor_sqrt_ratio s (floorHistoryState ⟨s,0,h,root⟩ a).2.1 w
    (floorHistoryState ⟨s,0,h,root⟩ a).1).congr' (by
      filter_upwards [he] with N hN
      exact hN.symm)

 
theorem historyExtension_actualScalarEdge [DecidableEq L] [DecidableEq R]
    (s : ProfileCaps L R) (root : L ⊕ R) (h : ℕ)
    (a b : profileHistoryBall s root h) (w : L ⊕ R)
    (hab : b.val.val = a.val.val ++ [w])
    (hw : s.active (floorHistoryState ⟨s,0,h,root⟩ a).2.1 w) :
    Tendsto (fun N : ℕ => (floorHistoryCompression ⟨s,N,h,root⟩ a b : ℂ)) atTop
      (𝓝 ((profileScalarTreeModel s root).edge (floorHistoryState ⟨s,0,h,root⟩ a).2.1 ⟨w,hw⟩ ⟨0, by change 0 < 1; decide⟩ ⟨0, by change 0 < 1; decide⟩)) := by
  simpa [profileScalarTreeModel, Function.comp_def] using
    (Complex.continuous_ofReal.continuousAt.tendsto.comp (historyExtension_limit s root h a b w hab))

/-- Reverse orientations have the same finite and limiting coefficient. -/
theorem historyExtension_reverse_limit (s : ProfileCaps L R) (root : L ⊕ R) (h : ℕ)
    (a b : profileHistoryBall s root h) (w : L ⊕ R)
    (hab : b.val.val = a.val.val ++ [w]) :
    Tendsto (fun N : ℕ => floorHistoryCompression ⟨s,N,h,root⟩ b a) atTop
      (𝓝 (Real.sqrt (s.prune.cap (floorHistoryState ⟨s,0,h,root⟩ a).2.1 w : ℝ))) := by
  simpa only [floorHistoryCompression_symm] using historyExtension_limit s root h a b w hab

/-- The off-extension entries are zero already at every denominator. -/
theorem historyUnrelated_limit (s : ProfileCaps L R) (root : L ⊕ R) (h : ℕ)
    (a b : profileHistoryBall s root h) (hab : ¬ historyOneStep a b) :
    Tendsto (fun N : ℕ => floorHistoryCompression ⟨s,N,h,root⟩ a b) atTop (𝓝 0) := by
  have he : (fun N : ℕ => floorHistoryCompression ⟨s,N,h,root⟩ a b) = fun _ => 0 := by
    funext N
    exact floorHistoryCompression_zero_unrelated ⟨s,N,h,root⟩ a b hab
  rw [he]
  exact tendsto_const_nhds

end
end AnisotropicBarriers

open Filter Matrix
open scoped Topology
namespace AnisotropicBarriers.HistoryBall
noncomputable section
set_option backward.isDefEq.respectTransparency false
variable {L R : Type} [Fintype L] [Fintype R] [DecidableEq L] [DecidableEq R]
variable (s : ProfileCaps L R) (root : L ⊕ R) (h : ℕ)

/-- The scalar tree of the fixed root type. -/
abbrev T := profileScalarTreeModel s root
abbrev Ball := (T s root).Ball root h

instance ballFintype : Fintype (Ball s root h) := @Fintype.ofFinite _ ((T s root).ballFinite root h)
instance ballInhabited : Nonempty (Ball s root h) := ⟨⟨(T s root).root root, Nat.zero_le h⟩⟩

abbrev history (a : Ball s root h) := (profileHistoryBallEquiv s root h).symm a

def Child (a b : Ball s root h) : Prop :=
  ∃ e : (T s root).Child ((T s root).vertexType a.val), (T s root).child a.val e = b.val

private def lastType (v : L ⊕ R) (xs : List (L ⊕ R)) := xs.foldl (fun _ w => w) v

private theorem endpoint (v : L ⊕ R) (xs : List (T s root).Step) :
    (T s root).endpoint v xs = lastType v (profileWordTargets s root xs) := by
  induction xs generalizing v with
  | nil => rfl
  | cons x xs ih => exact ih x.2.val

omit [Fintype L] [Fintype R] [DecidableEq L] [DecidableEq R] in
private theorem slot (q : FloorState (L ⊕ R) h) (xs : List (L ⊕ R)) :
    (xs.foldl floorHistoryStep q).2.1 = lastType q.2.1 xs := by
  induction xs generalizing q with
  | nil => rfl
  | cons x xs ih => exact ih (floorHistoryStep q x)

theorem state (a : Ball s root h) :
    (floorHistoryState ⟨s, 0, h, root⟩ (history s root h a)).2.1 = (T s root).vertexType a.val :=
  (slot h (floorRootState root h) _).trans (endpoint s root root a.val.val).symm

omit [Fintype L] [Fintype R] [DecidableEq L] [DecidableEq R] in
private theorem active_end (v w : L ⊕ R) (xs : List (L ⊕ R)) (hv : profileHistoryValid s v (xs ++ [w])) :
    s.active (lastType v xs) w := by
  induction xs generalizing v with
  | nil => exact hv.1
  | cons x xs ih => exact ih x hv.2

theorem to_history_child (a b : Ball s root h) (e : (T s root).Child ((T s root).vertexType a.val))
    (he : (T s root).child a.val e = b.val) :
    (history s root h b).val.val = (history s root h a).val.val ++ [e.val] := by
  change profileWordTargets s root b.val.val = profileWordTargets s root a.val.val ++ [e.val]
  rw [← he]
  simp [profileWordTargets, treeModel.child]

theorem of_history_child (a b : Ball s root h) (w : L ⊕ R)
    (he : (history s root h b).val.val = (history s root h a).val.val ++ [w]) :
    ∃ e : (T s root).Child ((T s root).vertexType a.val), e.val = w ∧ (T s root).child a.val e = b.val := by
  have hv := (history s root h b).val.property
  rw [he] at hv
  have ha : s.active ((T s root).vertexType a.val) w := by
    change s.active ((T s root).endpoint root a.val.val) w
    rw [endpoint]
    exact active_end s root w _ hv
  let e : (T s root).Child ((T s root).vertexType a.val) := ⟨w, ha⟩
  refine ⟨e, rfl, ?_⟩
  apply (profileHistoryEquiv s root).symm.injective
  apply Subtype.ext
  change profileWordTargets s root ((T s root).child a.val e).val = (history s root h b).val.val
  rw [he]
  change profileWordTargets s root ((T s root).child a.val e).val = profileWordTargets s root a.val.val ++ [w]
  simp [profileWordTargets, treeModel.child, e]

theorem child_asymm {a b : Ball s root h} (hab : Child s root h a b) : ¬Child s root h b a := by
  rintro ⟨e, he⟩
  obtain ⟨f, hf⟩ := hab
  have h1 := (T s root).level_child a.val f
  have h2 := (T s root).level_child b.val e
  rw [hf] at h1
  rw [he] at h2
  omega

 
def oriented (a b : Ball s root h) : ℝ := by
  classical
  exact if Child s root h a b then
    Real.sqrt (s.prune.cap ((T s root).vertexType a.val) ((T s root).vertexType b.val) : ℝ) else 0

 
def rootBallMatrix : Matrix (Ball s root h) (Ball s root h) ℂ :=
  Matrix.of fun a b => ((oriented s root h a b + oriented s root h b a : ℝ) : ℂ)

theorem rootBallMatrix_hermitian : (rootBallMatrix s root h).IsHermitian := by
  apply Matrix.IsHermitian.ext
  intro a b
  simp [rootBallMatrix, add_comm]

theorem scalar_entry (a b : Ball s root h) (e : (T s root).Child ((T s root).vertexType a.val))
    (he : (T s root).child a.val e = b.val) :
    rootBallMatrix s root h a b = (Real.sqrt (s.prune.cap ((T s root).vertexType a.val) e.val : ℝ) : ℂ) := by
  have hc : Child s root h a b := ⟨e, he⟩
  have hv := (T s root).vertexType_child a.val e
  rw [he] at hv
  change (T s root).vertexType b.val = e.val at hv
  simp [rootBallMatrix, oriented, hc, child_asymm s root h hc, hv]

theorem actual_edge (a b : Ball s root h) (e : (T s root).Child ((T s root).vertexType a.val))
    (he : (T s root).child a.val e = b.val) (i j : Fin 1) :
    rootBallMatrix s root h b a = (T s root).edge ((T s root).vertexType a.val) e i j ∧
    rootBallMatrix s root h a b = ((T s root).edge ((T s root).vertexType a.val) e)ᴴ i j := by
  have hv := scalar_entry s root h a b e he
  have hsym : rootBallMatrix s root h b a = rootBallMatrix s root h a b := by
    simp [rootBallMatrix, add_comm]
  exact ⟨hsym.trans (hv.trans (profileScalarTree_edge s root _ e i j).symm),
    hv.trans (profileScalarTree_edge_adjoint s root _ e i j).symm⟩

theorem unconnected (a b : Ball s root h) (hab : ¬Child s root h a b) (hba : ¬Child s root h b a) :
    rootBallMatrix s root h a b = 0 := by simp [rootBallMatrix, oriented, hab, hba]

 
def compressed (N : ℕ) : Matrix (Ball s root h) (Ball s root h) ℂ :=
  Matrix.of fun a b => (floorHistoryCompression ⟨s, N, h, root⟩ (history s root h a) (history s root h b) : ℂ)

theorem compressed_hermitian (N : ℕ) : (compressed s root h N).IsHermitian := by
  apply Matrix.IsHermitian.ext
  intro a b
  simp only [compressed, Matrix.of_apply, Complex.star_def, Complex.conj_ofReal]
  exact congrArg Complex.ofReal (floorHistoryCompression_symm _ _ _)

theorem entry (a b : Ball s root h) : Tendsto (fun N => compressed s root h N a b) atTop
    (𝓝 (rootBallMatrix s root h a b)) := by
  let A := history s root h a
  let B := history s root h b
  by_cases hab : Child s root h a b
  · obtain ⟨e, he⟩ := hab
    have hh := historyExtension_limit s root h A B e.val (to_history_child s root h a b e he)
    rw [state] at hh
    rw [scalar_entry s root h a b e he]
    exact Complex.continuous_ofReal.continuousAt.tendsto.comp hh
  by_cases hba : Child s root h b a
  · obtain ⟨e, he⟩ := hba
    have hh := historyExtension_reverse_limit s root h B A e.val (to_history_child s root h b a e he)
    rw [state] at hh
    have hsym : rootBallMatrix s root h a b = rootBallMatrix s root h b a := by
      simp [rootBallMatrix, add_comm]
    rw [hsym, scalar_entry s root h b a e he]
    exact Complex.continuous_ofReal.continuousAt.tendsto.comp hh
  have hu : ¬historyOneStep A B := by
    rintro (⟨w, hw⟩ | ⟨w, hw⟩)
    · obtain ⟨e, _, he⟩ := of_history_child s root h a b w hw
      exact hab ⟨e, he⟩
    · obtain ⟨e, _, he⟩ := of_history_child s root h b a w hw
      exact hba ⟨e, he⟩
  rw [unconnected s root h a b hab hba]
  change Tendsto ((fun x : ℝ => (x : ℂ)) ∘ fun N => floorHistoryCompression ⟨s, N, h, root⟩ A B) atTop (𝓝 0)
  simpa only [Complex.ofReal_zero] using
    Complex.continuous_ofReal.continuousAt.tendsto.comp (historyUnrelated_limit s root h A B hu)
end
end AnisotropicBarriers.HistoryBall

open Filter Matrix
open scoped Topology Matrix.Norms.L2Operator
namespace AnisotropicBarriers.HistoryBall
noncomputable section
set_option backward.isDefEq.respectTransparency false
variable {L R : Type} [Fintype L] [Fintype R] [DecidableEq L] [DecidableEq R]
variable (s : ProfileCaps L R) (root : L ⊕ R) (h : ℕ)

instance ballDecidableEq : DecidableEq (Ball s root h) := Classical.decEq _

def compressedHermitian (N : ℕ) : matrixModel (Ball s root h) :=
  ⟨compressed s root h N, compressed_hermitian s root h N⟩

def rootHermitian : matrixModel (Ball s root h) := ⟨rootBallMatrix s root h, rootBallMatrix_hermitian s root h⟩

/-- The compression acts on the Euclidean space of the fixed scalar-tree ball, using its
complete histories as coordinates for all denominators. -/
def compressedOperator (N : ℕ) :=
  Matrix.toEuclideanCLM (n := Ball s root h) (𝕜 := ℂ) (compressed s root h N)

 
def rootOperator :=
  Matrix.toEuclideanCLM (n := Ball s root h) (𝕜 := ℂ) (rootBallMatrix s root h)

theorem matrix_tendsto : Tendsto (compressed s root h) atTop (𝓝 (rootBallMatrix s root h)) :=
  tendsto_pi_nhds.mpr fun a => tendsto_pi_nhds.mpr fun b => entry s root h a b

theorem norm_tendsto : Tendsto (fun N => matrixOperatorNorm (compressed s root h N - rootBallMatrix s root h))
    atTop (𝓝 0) := by
  simp only [matrixOperatorNorm_eq_l2]
  exact tendsto_iff_norm_sub_tendsto_zero.mp (matrix_tendsto s root h)

theorem operator_tendsto : Tendsto (fun N => ‖compressedOperator s root h N - rootOperator s root h‖)
    atTop (𝓝 0) := by
  simpa only [compressedOperator, rootOperator, ← map_sub, matrixOperatorNorm] using norm_tendsto s root h

end
end AnisotropicBarriers.HistoryBall

open Matrix
namespace AnisotropicBarriers.HistoryBall
noncomputable section
variable {L R : Type} [Fintype L] [Fintype R] [DecidableEq L] [DecidableEq R]
variable (s : ProfileCaps L R) (root : L ⊕ R) (h : ℕ)

/-- On the coordinate vector at an actual tree vertex, the root-ball operator has
exactly the entry in the other vertex's coordinate. -/
theorem rootOperator_coordinate (a b : Ball s root h) :
    rootOperator s root h (WithLp.toLp 2 (Pi.single a (1 : ℂ))) b = rootBallMatrix s root h b a := by
  change (rootBallMatrix s root h *ᵥ Pi.single a 1) b = _
  rw [Matrix.mulVec_single_one]
  rfl

end
end AnisotropicBarriers.HistoryBall

open Filter Matrix
open scoped Topology InnerProductSpace Matrix.Norms.L2Operator
namespace AnisotropicBarriers.HistoryBall
noncomputable section
section Rayleigh
variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℂ E] [Nontrivial E]

private def rayleighTop (T : E →L[ℂ] E) : ℝ :=
  ⨆ x : {x : E // x ≠ 0}, T.rayleighQuotient x.val

omit [Nontrivial E] in
private theorem rayleigh_le (T : E →L[ℂ] E) (x : E) (hx : x ≠ 0) :
    T.rayleighQuotient x ≤ rayleighTop T := by
  have hb : BddAbove (Set.range fun z : {z : E // z ≠ 0} => T.rayleighQuotient z.val) := by
    refine ⟨‖T‖, ?_⟩
    rintro y ⟨z, rfl⟩
    exact (le_abs_self _).trans (T.rayleighQuotient_le_norm z.val)
  exact le_ciSup hb ⟨x, hx⟩

private theorem rayleighTop_le (T S : E →L[ℂ] E) :
    rayleighTop T ≤ rayleighTop S + ‖T - S‖ := by
  have : Nonempty {x : E // x ≠ 0} := nonempty_subtype.mpr (exists_ne (0 : E))
  apply ciSup_le
  intro x
  have hr := rayleigh_le S x.val x.property
  have hd := (le_abs_self _).trans ((T - S).rayleighQuotient_le_norm x.val)
  rw [sub_eq_add_neg, ContinuousLinearMap.rayleighQuotient_add,
    ContinuousLinearMap.rayleighQuotient_neg_apply] at hd
  simp only [← sub_eq_add_neg] at hd
  linarith

end Rayleigh

variable {I : Type*} [Fintype I] [DecidableEq I] [Nonempty I]

private theorem rayleighTop_matrix (A : matrixModel I) :
    rayleighTop (Matrix.toEuclideanCLM (n := I) (𝕜 := ℂ) A.val) = matrixLargestEigenvalue A := by
  let K := Matrix.toEuclideanCLM (n := I) (𝕜 := ℂ) A.val
  have hs := Matrix.isSymmetric_toEuclideanLin_iff.mpr A.property
  apply le_antisymm
  · apply (matrixLargestEigenvalue_isGreatest A).2
    apply spectrum.of_algebraMap_mem ℂ
    rw [← Matrix.spectrum_toLpLin 2]
    exact hs.hasEigenvalue_iSup_of_finiteDimensional.mem_spectrum
  · have hm : Module.End.HasEigenvalue (Matrix.toEuclideanLin A.val) (matrixLargestEigenvalue A : ℂ) :=
      hs.hasEigenvalue_eigenvalues finrank_euclideanSpace ⟨0, Fintype.card_pos⟩
    obtain ⟨x, hx⟩ := hm.exists_hasEigenvector
    have he := Module.End.mem_eigenspace_iff.mp hx.1
    have hq : K.rayleighQuotient x = matrixLargestEigenvalue A := by
      change (inner ℂ (Matrix.toEuclideanLin A.val x) x).re / ‖x‖ ^ 2 = _
      rw [he, inner_smul_left, inner_self_eq_norm_sq_to_K]
      simp [← Complex.ofReal_pow, ← Complex.ofReal_mul, (norm_ne_zero_iff.mpr hx.2)]
    exact hq ▸ rayleigh_le K x hx.2

/-- The Rayleigh maximum changes by at most the actual Euclidean operator norm. -/
theorem largest_difference (A B : matrixModel I) :
    |matrixLargestEigenvalue A - matrixLargestEigenvalue B| ≤ matrixOperatorNorm (A.val - B.val) := by
  let E := Matrix.toEuclideanCLM (n := I) (𝕜 := ℂ)
  have hn : ‖E A.val - E B.val‖ = matrixOperatorNorm (A.val - B.val) := by
    change _ = ‖E (A.val - B.val)‖
    rw [map_sub]
  rw [← rayleighTop_matrix A, ← rayleighTop_matrix B]
  apply abs_le.mpr
  have hab := rayleighTop_le (E A.val) (E B.val)
  have hba := rayleighTop_le (E B.val) (E A.val)
  rw [norm_sub_rev, hn] at hba
  rw [hn] at hab
  exact ⟨by linarith, by linarith⟩

end
end AnisotropicBarriers.HistoryBall

open Filter Matrix
open scoped Topology Matrix.Norms.L2Operator
namespace AnisotropicBarriers
noncomputable section
open HistoryBall
set_option backward.isDefEq.respectTransparency false
variable {L R : Type} [Fintype L] [Fintype R] [DecidableEq L] [DecidableEq R]
variable (s : ProfileCaps L R) (root : L ⊕ R) (h : ℕ)

theorem HistoryBall.transport (N : ℕ) (a b : profileHistoryBall s root h) :
    compressed s root h N (profileHistoryBallEquiv s root h a) (profileHistoryBallEquiv s root h b) =
      (floorHistoryCompression ⟨s, N, h, root⟩ a b : ℂ) := by
  simp only [compressed, Matrix.of_apply, history, Equiv.symm_apply_apply]

theorem HistoryBall.eigenvalue_limit :
    Tendsto (fun N => matrixLargestEigenvalue (compressedHermitian s root h N)) atTop
      (𝓝 (matrixLargestEigenvalue (rootHermitian s root h))) := by
  apply tendsto_iff_norm_sub_tendsto_zero.mpr
  apply squeeze_zero' (Eventually.of_forall fun _ => norm_nonneg _) _ (norm_tendsto s root h)
  apply Eventually.of_forall
  intro N
  exact largest_difference (compressedHermitian s root h N) (rootHermitian s root h)

/-- Spectral convergence on the fixed full-history index set, identified with the actual
vertices in the scalar weighted root ball. -/
structure HistoryLimitAt : Prop where
  transport : ∀ N (a b : profileHistoryBall s root h),
    compressed s root h N (profileHistoryBallEquiv s root h a) (profileHistoryBallEquiv s root h b) =
      (floorHistoryCompression ⟨s, N, h, root⟩ a b : ℂ)
  realizedHistories : ∀ᶠ N : ℕ in atTop, Function.Surjective (floorProfileHistory s N h root) ∧
    Orthonormal ℝ (floorHistoryIndicator s N h root)
  coordinates : ∀ a b : Ball s root h,
    rootOperator s root h (WithLp.toLp 2 (Pi.single a (1 : ℂ))) b = rootBallMatrix s root h b a
  entries : ∀ a b, Tendsto (fun N => compressed s root h N a b) atTop (𝓝 (rootBallMatrix s root h a b))
  edge : ∀ (a b : Ball s root h) (e : (T s root).Child ((T s root).vertexType a.val)),
    (T s root).child a.val e = b.val → ∀ i j : Fin 1,
    rootBallMatrix s root h b a = (T s root).edge ((T s root).vertexType a.val) e i j ∧
    rootBallMatrix s root h a b = ((T s root).edge ((T s root).vertexType a.val) e)ᴴ i j
  unrelated : ∀ a b, ¬Child s root h a b → ¬Child s root h b a → rootBallMatrix s root h a b = 0
  operatorNorm : Tendsto (fun N => ‖compressedOperator s root h N - rootOperator s root h‖) atTop (𝓝 0)
  rayleighBound : ∀ N, |matrixLargestEigenvalue (compressedHermitian s root h N) -
      matrixLargestEigenvalue (rootHermitian s root h)| ≤
    matrixOperatorNorm (compressed s root h N - rootBallMatrix s root h)
  largestEigenvalue : Tendsto (fun N => matrixLargestEigenvalue (compressedHermitian s root h N))
    atTop (𝓝 (matrixLargestEigenvalue (rootHermitian s root h)))



theorem historyLimit : HistoryLimitAt s root h where
  transport := HistoryBall.transport s root h
  realizedHistories := by
    obtain ⟨N₀, _, hN₀⟩ := historyCompression s root h
    filter_upwards [eventually_ge_atTop N₀] with N hN
    exact ⟨(hN₀ N hN).2.1, (hN₀ N hN).2.2.1⟩
  coordinates := rootOperator_coordinate s root h
  entries := entry s root h
  edge := actual_edge s root h
  unrelated := unconnected s root h
  operatorNorm := operator_tendsto s root h
  rayleighBound N := largest_difference (compressedHermitian s root h N) (rootHermitian s root h)
  largestEigenvalue := eigenvalue_limit s root h

end
end AnisotropicBarriers

open Filter
open scoped Topology
namespace AnisotropicBarriers
noncomputable section
open HistoryBall
set_option backward.isDefEq.respectTransparency false

/-- On the right-rooted depth-two tree with directed caps 3 and 2, the middle
history coefficient is 1 at denominator 1 and converges to √2. -/
theorem historyLimit_witness :
    let s := exampleProfileCaps
    let root : Unit ⊕ Unit := .inr ()
    ∃ a b c : Ball s root 2,
      rootBallMatrix s root 2 a b = (Real.sqrt 3 : ℂ) ∧
      rootBallMatrix s root 2 b c = (Real.sqrt 2 : ℂ) ∧
      compressed s root 2 1 b c = 1 ∧
      Tendsto (fun N => compressed s root 2 N b c) atTop (𝓝 (Real.sqrt 2 : ℂ)) := by
  let s := exampleProfileCaps
  let r : Unit ⊕ Unit := .inr ()
  let l : Unit ⊕ Unit := .inl ()
  let E := profileHistoryBallEquiv s r 2
  obtain ⟨a, b, c, ha, hb, hc, _, _, _, _, hf, _, _⟩ := historyCompression_witness
  have hE (v : profileHistoryBall s r 2) : history s r 2 (E v) = v := E.symm_apply_apply v
  obtain ⟨e, het, he⟩ := of_history_child s r 2 (E a) (E b) l (by rw [hE, hE, ha, hb]; rfl)
  obtain ⟨f, hft, hf'⟩ := of_history_child s r 2 (E b) (E c) r (by rw [hE, hE, hb, hc]; rfl)
  have hA : (T s r).vertexType (E a).val = r := by
    rw [← state s r 2, hE]
    simp [floorHistoryState, ha, FloorProfileData.rootState, floorRootState]
  have hB : (T s r).vertexType (E b).val = l := by
    rw [← state s r 2, hE]
    simp [floorHistoryState, hb, floorHistoryStep, l]
  have hrl : s.prune.cap r l = 3 := exampleProfileCaps_survives.2
  have hlr : s.prune.cap l r = 2 := exampleProfileCaps_survives.1
  have mab : rootBallMatrix s r 2 (E a) (E b) = (Real.sqrt 3 : ℂ) := by
    rw [scalar_entry s r 2 _ _ e he, het, hA, hrl]
    norm_num
  have mbc : rootBallMatrix s r 2 (E b) (E c) = (Real.sqrt 2 : ℂ) := by
    rw [scalar_entry s r 2 _ _ f hf', hft, hB, hlr]
    norm_num
  refine ⟨E a, E b, E c, mab, mbc, ?_, ?_⟩
  · rw [HistoryBall.transport, hf]
    norm_num
  · exact mbc ▸ entry s r 2 (E b) (E c)

end
end AnisotropicBarriers
