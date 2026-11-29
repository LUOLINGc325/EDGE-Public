import MatrixDiscrepancyRectangularVariationalSupportBound
import MatrixDiscrepancyPruningOneWayZeroCaps
import MatrixDiscrepancyZeroAndEmptyProfiles
import MatrixDiscrepancyScalarObjectiveRemovesIsolatedTypes

namespace AnisotropicBarriers
open Matrix
open scoped BigOperators NNReal ComplexOrder
noncomputable section
variable {L R ι : Type} [Fintype L] [Fintype R] [Fintype ι]

def blockProbe {T : Type} [Fintype T] (n : T → ℕ) (g : T → ℝ) :
    Matrix (profileFiberIndex n) (profileFiberIndex n) ℂ :=
  ∑ t, g t • profileTypeProjection n t

theorem blockProbe_forward {nL : L → ℕ} {nR : R → ℕ}
    (s : ProfileCaps L R) (M : profileModel ι nL nR s)
    (g : R → ℝ) (hg : ∀ v, 0 ≤ g v) :
    (∑ v, g v • (∑ u, (s.prune.lr u v : ℝ) • profileTypeProjection nL u) -
       rectanglePhi M.val (blockProbe nR g)).PosSemidef := by
  classical
  have hp := profilePrune_feasible_from_raw s M.val M.property
  have hh : (∑ v, g v • ((∑ u, (s.prune.lr u v : ℝ) • profileTypeProjection nL u) -
       rectanglePhi M.val (profileTypeProjection nR v))).PosSemidef :=
    Matrix.posSemidef_sum _ (fun v _ => (hp.1 v).smul (hg v))
  have hmap : rectanglePhi M.val (blockProbe nR g) =
      ∑ v, g v • rectanglePhi M.val (profileTypeProjection nR v) := by
    unfold blockProbe
    simp only [rectanglePhi, Matrix.mul_sum, Matrix.sum_mul, Matrix.mul_smul,
      Matrix.smul_mul, Finset.smul_sum, smul_smul]
    rw [Finset.sum_comm]
    congr 1
    funext v
    apply Finset.sum_congr rfl
    intro i hi
    rw [mul_comm]
  rw [hmap]
  simpa only [smul_sub, Finset.sum_sub_distrib] using hh
theorem blockProbe_reverse {nL : L → ℕ} {nR : R → ℕ}
    (s : ProfileCaps L R) (M : profileModel ι nL nR s)
    (g : L → ℝ) (hg : ∀ u, 0 ≤ g u) :
    (∑ u, g u • (∑ v, (s.prune.rl v u : ℝ) • profileTypeProjection nR v) -
       rectanglePhiAdjoint M.val (blockProbe nL g)).PosSemidef := by
  classical
  have hp := profilePrune_feasible_from_raw s M.val M.property
  have hh : (∑ u, g u • ((∑ v, (s.prune.rl v u : ℝ) • profileTypeProjection nR v) -
       rectanglePhiAdjoint M.val (profileTypeProjection nL u))).PosSemidef :=
    Matrix.posSemidef_sum _ (fun u _ => (hp.2 u).smul (hg u))
  have hmap : rectanglePhiAdjoint M.val (blockProbe nL g) =
      ∑ u, g u • rectanglePhiAdjoint M.val (profileTypeProjection nL u) := by
    unfold blockProbe
    simp only [rectanglePhiAdjoint, Matrix.mul_sum, Matrix.sum_mul, Matrix.mul_smul,
      Matrix.smul_mul, Finset.smul_sum, smul_smul]
    rw [Finset.sum_comm]
    congr 1
    funext u
    apply Finset.sum_congr rfl
    intro i hi
    rw [mul_comm]
  rw [hmap]
  simpa only [smul_sub, Finset.sum_sub_distrib] using hh

theorem blockProbe_diagonal {T : Type} [Fintype T] [DecidableEq T] (n : T → ℕ) (g : T → ℝ) :
    blockProbe n g = Matrix.diagonal (fun i => (g i.1 : ℂ)) := by
  classical
  ext i j
  by_cases h : i = j
  · subst j
    simp [blockProbe, profileTypeProjection, Matrix.sum_apply, Matrix.smul_apply]
  · simp [blockProbe, profileTypeProjection, Matrix.sum_apply, Matrix.smul_apply, h]

theorem blockProbe_posDef {T : Type} [Fintype T] [DecidableEq T] (n : T → ℕ) (g : T → ℝ)
    (hg : ∀ t, 0 < g t) : (blockProbe n g).PosDef := by
  classical
  rw [blockProbe_diagonal, Matrix.posDef_diagonal_iff]
  intro i
  exact_mod_cast hg i.1

theorem blockProbe_inv {T : Type} [Fintype T] [DecidableEq T] (n : T → ℕ) (g : T → ℝ)
    (hg : ∀ t, 0 < g t) :
    (blockProbe n g)⁻¹ = blockProbe n (fun t => (g t)⁻¹) := by
  classical
  apply Matrix.inv_eq_right_inv
  rw [blockProbe_diagonal, blockProbe_diagonal, Matrix.diagonal_mul_diagonal, ← Matrix.diagonal_one]
  congr 1
  funext i
  simp only [Complex.ofReal_inv]
  apply mul_inv_cancel₀
  exact_mod_cast (ne_of_gt (hg i.1))

end
end AnisotropicBarriers
namespace AnisotropicBarriers
noncomputable section
variable {L R ι : Type} [Fintype L] [Fintype R] [Fintype ι]

theorem profileUpper_from_probe {nL : L → ℕ} {nR : R → ℕ}
    (s : ProfileCaps L R) (M : profileModel ι nL nR s)
    (h : ∀ g : ProfileProbe (L ⊕ R),
      profileDiscrepancy M ≤ (profileObjective s.prune.cap g : ℝ)) :
    profileDiscrepancy M ≤ profileScalars s := by
  rw [profileScalars_eq_sInf]
  apply le_csInf
  · obtain ⟨x, hx⟩ := profileObjective_range_nonempty s.prune.cap
    exact ⟨(x : ℝ), x, hx, rfl⟩
  · rintro _ ⟨x, ⟨g, rfl⟩, rfl⟩
    exact h g
end
end AnisotropicBarriers

namespace AnisotropicBarriers
open Matrix
open scoped BigOperators ComplexOrder
noncomputable section
variable {T : Type} [Fintype T] [DecidableEq T]

theorem blockProbe_scalar_bound (n : T → ℕ) (f : T → ℝ) (t : ℝ)
    (h : ∀ u, f u ≤ t) :
    (t • (1 : Matrix (profileFiberIndex n) (profileFiberIndex n) ℂ) -
      blockProbe n f).PosSemidef := by
  classical
  have he : t • (1 : Matrix (profileFiberIndex n) (profileFiberIndex n) ℂ) -
      blockProbe n f = Matrix.diagonal (fun i => ((t - f i.1 : ℝ) : ℂ)) := by
    rw [blockProbe_diagonal]
    ext i j
    by_cases hij : i = j
    · subst j; simp [Matrix.diagonal_apply]
    · simp [Matrix.diagonal_apply, hij]
  rw [he]
  apply Matrix.PosSemidef.diagonal
  intro i
  change (0 : ℂ) ≤ ((t - f i.1 : ℝ) : ℂ)
  exact_mod_cast sub_nonneg.mpr (h i.1)
end
end AnisotropicBarriers



namespace AnisotropicBarriers
open Matrix
open scoped BigOperators NNReal ComplexOrder
noncomputable section
variable {L R ι : Type} [Fintype L] [Fintype R] [Fintype ι] [DecidableEq L] [DecidableEq R]

theorem blockProbe_left_cost {nL : L → ℕ} {nR : R → ℕ}
    (s : ProfileCaps L R) (M : profileModel ι nL nR s)
    (gL : L → ℝ) (gR : R → ℝ) (hgR : ∀ v, 0 ≤ gR v) :
    (blockProbe nL (fun u => (gL u)⁻¹ + ∑ v, gR v * (s.prune.lr u v : ℝ)) -
      (blockProbe nL (fun u => (gL u)⁻¹) + rectanglePhi M.val (blockProbe nR gR))).PosSemidef := by
  have hh := blockProbe_forward s M gR hgR
  have he : blockProbe nL (fun u => (gL u)⁻¹ + ∑ v, gR v * (s.prune.lr u v : ℝ)) =
     blockProbe nL (fun u => (gL u)⁻¹) + ∑ v, gR v • (∑ u, (s.prune.lr u v : ℝ) • profileTypeProjection nL u) := by
    simp only [blockProbe, add_smul, Finset.sum_add_distrib, Finset.sum_smul, Finset.smul_sum, smul_smul]
    rw [Finset.sum_comm]
  rw [he]
  convert hh using 1 <;> abel

theorem blockProbe_right_cost {nL : L → ℕ} {nR : R → ℕ}
    (s : ProfileCaps L R) (M : profileModel ι nL nR s)
    (gL : L → ℝ) (gR : R → ℝ) (hgL : ∀ u, 0 ≤ gL u) :
    (blockProbe nR (fun v => (gR v)⁻¹ + ∑ u, gL u * (s.prune.rl v u : ℝ)) -
      (blockProbe nR (fun v => (gR v)⁻¹) + rectanglePhiAdjoint M.val (blockProbe nL gL))).PosSemidef := by
  have hh := blockProbe_reverse s M gL hgL
  have he : blockProbe nR (fun v => (gR v)⁻¹ + ∑ u, gL u * (s.prune.rl v u : ℝ)) =
     blockProbe nR (fun v => (gR v)⁻¹) + ∑ u, gL u • (∑ v, (s.prune.rl v u : ℝ) • profileTypeProjection nR v) := by
    simp only [blockProbe, add_smul, Finset.sum_add_distrib, Finset.sum_smul, Finset.smul_sum, smul_smul]
    rw [Finset.sum_comm]
  rw [he]
  convert hh using 1 <;> abel
end
end AnisotropicBarriers
namespace AnisotropicBarriers
open Matrix
open scoped BigOperators NNReal ComplexOrder
noncomputable section
variable {L R ι : Type} [Fintype L] [Fintype R] [Fintype ι] [DecidableEq L] [DecidableEq R]

theorem profileObjective_left (s : ProfileCaps L R) (g : ProfileProbe (L ⊕ R)) (u : L) :
    ((g.val (Sum.inl u) : ℝ)⁻¹ + ∑ v : R, (g.val (Sum.inr v) : ℝ) * (s.prune.lr u v : ℝ)) ≤
      (profileObjective s.prune.cap g : ℝ) := by
  have h : (g.val (Sum.inl u))⁻¹ + ∑ v : R, s.prune.lr u v * g.val (Sum.inr v) ≤
      profileObjective s.prune.cap g := by
    unfold profileObjective
    have hh := Finset.le_sup (f := fun x => (g.val x)⁻¹ + ∑ y, s.prune.cap x y * g.val y)
      (Finset.mem_univ (Sum.inl u))
    simpa [Fintype.sum_sum_type, ProfileCaps.cap] using hh
  exact_mod_cast (show (g.val (Sum.inl u))⁻¹ + ∑ v : R, g.val (Sum.inr v) * s.prune.lr u v ≤
      profileObjective s.prune.cap g by simpa only [mul_comm] using h)

theorem profileObjective_right (s : ProfileCaps L R) (g : ProfileProbe (L ⊕ R)) (v : R) :
    ((g.val (Sum.inr v) : ℝ)⁻¹ + ∑ u : L, (g.val (Sum.inl u) : ℝ) * (s.prune.rl v u : ℝ)) ≤
      (profileObjective s.prune.cap g : ℝ) := by
  have h : (g.val (Sum.inr v))⁻¹ + ∑ u : L, s.prune.rl v u * g.val (Sum.inl u) ≤
      profileObjective s.prune.cap g := by
    unfold profileObjective
    have hh := Finset.le_sup (f := fun x => (g.val x)⁻¹ + ∑ y, s.prune.cap x y * g.val y)
      (Finset.mem_univ (Sum.inr v))
    simpa [Fintype.sum_sum_type, ProfileCaps.cap] using hh
  exact_mod_cast (show (g.val (Sum.inr v))⁻¹ + ∑ u : L, g.val (Sum.inl u) * s.prune.rl v u ≤
      profileObjective s.prune.cap g by simpa only [mul_comm] using h)
end
end AnisotropicBarriers
namespace AnisotropicBarriers
open Matrix
open scoped BigOperators NNReal ComplexOrder
noncomputable section
variable {L R ι : Type} [Fintype L] [Fintype R] [Fintype ι] [DecidableEq L] [DecidableEq R]

def profileRectangleProbe (nL : L → ℕ) (nR : R → ℕ) (g : ProfileProbe (L ⊕ R)) :
    RectangleProbe (profileFiberIndex nL) (profileFiberIndex nR) := by
  let gl : L → ℝ := fun u => g.val (Sum.inl u)
  let gr : R → ℝ := fun v => g.val (Sum.inr v)
  have hl : ∀ u, 0 < gl u := fun u => by exact_mod_cast g.property (Sum.inl u)
  have hr : ∀ v, 0 < gr v := fun v => by exact_mod_cast g.property (Sum.inr v)
  exact ⟨⟨⟨blockProbe nL gl, (blockProbe_posDef nL gl hl).isHermitian⟩, blockProbe_posDef nL gl hl⟩,
         ⟨⟨blockProbe nR gr, (blockProbe_posDef nR gr hr).isHermitian⟩, blockProbe_posDef nR gr hr⟩⟩

theorem profileRectangleProbe_value_le {nL : L → ℕ} {nR : R → ℕ}
    (s : ProfileCaps L R) (M : profileModel ι nL nR s) (g : ProfileProbe (L ⊕ R)) :
    rectangleProbeValue M.val (profileRectangleProbe nL nR g) ≤ (profileObjective s.prune.cap g : ℝ) := by
  let gl : L → ℝ := fun u => g.val (Sum.inl u)
  let gr : R → ℝ := fun v => g.val (Sum.inr v)
  let t : ℝ := profileObjective s.prune.cap g
  have hl : ∀ u, 0 < gl u := fun u => by exact_mod_cast g.property (Sum.inl u)
  have hr : ∀ v, 0 < gr v := fun v => by exact_mod_cast g.property (Sum.inr v)
  have hleft : (t • (1 : Matrix (profileFiberIndex nL) (profileFiberIndex nL) ℂ) -
      (rectangleLeftCost M.val (profileRectangleProbe nL nR g)).val).PosSemidef := by
    have h1 := blockProbe_scalar_bound nL (fun u => (gl u)⁻¹ + ∑ v, gr v * (s.prune.lr u v : ℝ)) t
      (fun u => profileObjective_left s g u)
    have h2 := blockProbe_left_cost s M gl gr (fun v => (hr v).le)
    have hc := h1.add h2
    change (t • (1 : Matrix (profileFiberIndex nL) (profileFiberIndex nL) ℂ) -
      ((blockProbe nL gl)⁻¹ + rectanglePhi M.val (blockProbe nR gr))).PosSemidef
    rw [blockProbe_inv nL gl hl]
    convert hc using 1 <;> abel
  have hright : (t • (1 : Matrix (profileFiberIndex nR) (profileFiberIndex nR) ℂ) -
      (rectangleRightCost M.val (profileRectangleProbe nL nR g)).val).PosSemidef := by
    have h1 := blockProbe_scalar_bound nR (fun v => (gr v)⁻¹ + ∑ u, gl u * (s.prune.rl v u : ℝ)) t
      (fun v => profileObjective_right s g v)
    have h2 := blockProbe_right_cost s M gl gr (fun u => (hl u).le)
    have hc := h1.add h2
    change (t • (1 : Matrix (profileFiberIndex nR) (profileFiberIndex nR) ℂ) -
      ((blockProbe nR gr)⁻¹ + rectanglePhiAdjoint M.val (blockProbe nL gl))).PosSemidef
    rw [blockProbe_inv nR gr hr]
    convert hc using 1 <;> abel
  unfold rectangleProbeValue
  split_ifs with he hf hf
  · letI := he; letI := hf
    exact max_le ((matrixLargestEigenvalue_le_iff _ t).2 hleft)
      ((matrixLargestEigenvalue_le_iff _ t).2 hright)
  · letI := he
    exact (matrixLargestEigenvalue_le_iff _ t).2 hleft
  · letI := hf
    exact (matrixLargestEigenvalue_le_iff _ t).2 hright
  · exact NNReal.coe_nonneg _
end
end AnisotropicBarriers
namespace AnisotropicBarriers
noncomputable section
variable {L R ι : Type} [Fintype L] [Fintype R] [Fintype ι]

theorem profileUpper {nL : L → ℕ} {nR : R → ℕ}
    (s : ProfileCaps L R) (M : profileModel ι nL nR s) :
    profileDiscrepancy M ≤ profileScalars s := by
  classical
  apply profileUpper_from_probe s M
  intro g
  by_cases hn : Nonempty (profileFiberIndex nL ⊕ profileFiberIndex nR)
  · exact le_trans (le_of_lt ((rectangleInfimum M.val).2 hn (profileRectangleProbe nL nR g)))
      (profileRectangleProbe_value_le s M g)
  · have he : IsEmpty (profileFiberIndex nL) := ⟨fun e => hn ⟨Sum.inl e⟩⟩
    letI := he
    change rectangleMinNorm M.val ≤ _
    rw [rectangleMinNorm_left_empty]
    exact NNReal.coe_nonneg _
end
end AnisotropicBarriers
