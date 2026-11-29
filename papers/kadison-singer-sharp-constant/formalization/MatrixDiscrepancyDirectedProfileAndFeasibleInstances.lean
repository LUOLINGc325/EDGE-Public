import MatrixDiscrepancyRectangularRankOneVarianceInterface
import MatrixDiscrepancyRawDirectedVarianceCapsAndThePrunedScalarObjective
import Mathlib.Data.Fintype.Sigma

open Matrix
open scoped BigOperators NNReal ComplexOrder

namespace AnisotropicBarriers

universe u w

variable {L R ι : Type*} [Fintype L] [Fintype R] [Fintype ι]

abbrev profileFiberIndex {α : Type u} (n : α → ℕ) : Type u :=
  Σ a : α, Fin (n a)

noncomputable def profileTypeProjection {α : Type*}
    (n : α → ℕ) (u : α) :
    Matrix (profileFiberIndex n) (profileFiberIndex n) ℂ := by
  classical
  exact Matrix.diagonal (fun j : profileFiberIndex n =>
    if j.1 = u then (1 : ℂ) else 0)

@[simp]
theorem profileTypeProjection_apply {α : Type*} [DecidableEq α]
    (n : α → ℕ) (u : α) (i j : profileFiberIndex n) :
    profileTypeProjection n u i j =
      if i = j then (if i.1 = u then (1 : ℂ) else 0) else 0 := by
  classical
  by_cases h : i = j
  · subst j; simp [profileTypeProjection]
  · simp [profileTypeProjection, h]

noncomputable def profileFeasible
    {nL : L → ℕ} {nR : R → ℕ}
    (s : ProfileCaps L R)
    (M : rectangleModel ι (profileFiberIndex nL) (profileFiberIndex nR)) : Prop :=
  (∀ v : R,
    ((∑ u : L, (s.lr u v : ℝ) • profileTypeProjection nL u) -
      rectanglePhi M (profileTypeProjection nR v)).PosSemidef) ∧
  (∀ u : L,
    ((∑ v : R, (s.rl v u : ℝ) • profileTypeProjection nR v) -
      rectanglePhiAdjoint M (profileTypeProjection nL u)).PosSemidef)

noncomputable def profileModel
    (ι : Type w) [Fintype ι] (nL : L → ℕ) (nR : R → ℕ) (s : ProfileCaps L R) : Type _ :=
  { M : rectangleModel ι (profileFiberIndex nL) (profileFiberIndex nR) //
      profileFeasible (nL := nL) (nR := nR) s M }

theorem profileTypeProjection_psd {α : Type*} (n : α → ℕ) (u : α) :
    (profileTypeProjection n u).PosSemidef := by
  classical
  unfold profileTypeProjection
  apply Matrix.PosSemidef.diagonal
  intro j
  change (0 : ℂ) ≤ (if j.1 = u then 1 else 0)
  by_cases h : j.1 = u <;> simp [h]

theorem profileTypeProjection_hermitian {α : Type*} (n : α → ℕ) (u : α) :
    (profileTypeProjection n u).IsHermitian := (profileTypeProjection_psd n u).isHermitian

theorem profileTypeProjection_mul_self {α : Type*} [Fintype α] (n : α → ℕ) (u : α) :
    profileTypeProjection n u * profileTypeProjection n u = profileTypeProjection n u := by
  classical
  unfold profileTypeProjection
  rw [Matrix.diagonal_mul_diagonal]
  congr 1
  funext j
  by_cases hj : j.1 = u <;> simp [hj]

theorem profileTypeProjection_mul_of_ne {α : Type*} [Fintype α] (n : α → ℕ) {u v : α}
    (h : u ≠ v) : profileTypeProjection n u * profileTypeProjection n v = 0 := by
  classical
  unfold profileTypeProjection
  rw [Matrix.diagonal_mul_diagonal, ← Matrix.diagonal_zero]
  congr 1
  funext j
  by_cases hj : j.1 = u
  · simp [hj, h]
  · simp [hj]

/-- The objective is the shared pruned profile scalar, while feasibility uses the raw caps. -/
noncomputable def profileModelObjective (s : ProfileCaps L R) : ℝ := profileScalars s

noncomputable def profileDiscrepancy {nL : L → ℕ} {nR : R → ℕ}
    {s : ProfileCaps L R} (M : profileModel ι nL nR s) : ℝ := by
  classical
  exact rectangleMinNorm M.val

theorem profileDiscrepancy_attains {nL : L → ℕ} {nR : R → ℕ}
    {s : ProfileCaps L R} (M : profileModel ι nL nR s) :
    ∃ x : rectangleChoices M.val,
      rectangleNorm M.val x = profileDiscrepancy M ∧
        ∀ y : rectangleChoices M.val, profileDiscrepancy M ≤ rectangleNorm M.val y := by
  classical
  exact ⟨rectangleMinChoice M.val, rfl, rectangleMinNorm_le M.val⟩

noncomputable def profileZeroInstance (s : ProfileCaps L R) (nL : L → ℕ) (nR : R → ℕ) :
    profileModel Unit nL nR s := by
  classical
  let M : rectangleModel Unit (profileFiberIndex nL) (profileFiberIndex nR) :=
    ⟨fun _ _ => 0, fun _ _ => 0, fun _ => Convexity.StdSimplex.single 0⟩
  have hcoeff (i : Unit) : rectangleCoefficient M i = 0 := by
    ext j k
    simp [M, rectangleCoefficient]
  refine ⟨M, ?_⟩
  unfold profileFeasible
  constructor
  · intro v
    rw [show rectanglePhi M (profileTypeProjection nR v) = 0 by simp [rectanglePhi, hcoeff], sub_zero]
    exact Matrix.posSemidef_sum _ fun u _ => (profileTypeProjection_psd nL u).smul (s.lr u v).2
  · intro u
    rw [show rectanglePhiAdjoint M (profileTypeProjection nL u) = 0 by
      simp [rectanglePhiAdjoint, hcoeff], sub_zero]
    exact Matrix.posSemidef_sum _ fun v _ => (profileTypeProjection_psd nR v).smul (s.rl v u).2

theorem profileExample_directed : Nonempty
    (profileModel Unit (fun _ : Unit => 1) (fun _ : Unit => 2) exampleProfileCaps) :=
  ⟨profileZeroInstance _ _ _⟩

theorem profileExample_emptyLeft : Nonempty
    (profileModel Unit (fun _ : Unit => 0) (fun _ : Unit => 1) exampleProfileCaps) :=
  ⟨profileZeroInstance _ _ _⟩

end AnisotropicBarriers
