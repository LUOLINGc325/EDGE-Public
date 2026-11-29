import MatrixDiscrepancyIncidenceMatricesAndTheirThreeCovarianceParts
import Mathlib.Analysis.Matrix.Order

open Matrix
open scoped BigOperators Matrix.Norms.L2Operator

namespace AnisotropicBarriers
noncomputable section
local instance (α : Type*) : DecidableEq α := Classical.decEq α

variable {m k h : ℕ}

 
theorem endpointChildren_disjoint (x y z : endpointVertices m k h)
    (hyz : y ≠ z) :
    endpointChildrenMatrix m k h x y * endpointChildrenMatrix m k h x z = 0 := by
  unfold endpointChildrenMatrix
  split_ifs with hxy hxz
  · rcases hxy with ⟨hy,a,ha⟩
    rcases hxz with ⟨hz,b,hb⟩
    exact (hyz (endpointChild_unique y z hy hz a b (ha.trans hb.symm)).1).elim
  · simp_all
  · simp_all
  · simp_all

/-- All columns indexed by leaves vanish, including a tree of depth zero. -/
theorem endpointChildren_leaf (y : endpointVertices m k h)
    (hy : (endpointTree m k).level y.val = h) :
    ∀ x, endpointChildrenMatrix m k h x y = 0 := by
  intro x
  unfold endpointChildrenMatrix
  split_ifs with hex
  · rcases hex with ⟨hy',a,ha⟩
    omega
  · rfl

/-- For an internal vertex the support of its column is the injectively labelled child set. -/
theorem endpointChildren_support (y : endpointVertices m k h)
    (hy : (endpointTree m k).level y.val < h) :
    (Finset.univ.filter (fun x => endpointChildrenMatrix m k h x y ≠ 0)) =
      Finset.univ.image (endpointChild y hy) := by
  ext x
  simp only [Finset.mem_filter, Finset.mem_univ, true_and, Finset.mem_image]
  constructor
  · intro hx
    unfold endpointChildrenMatrix at hx
    split_ifs at hx with hc
    · obtain ⟨hy',a,ha⟩ := hc
      exact ⟨a, by simpa using ha⟩
    · exact (hx rfl).elim
  · rintro ⟨a,rfl⟩
    unfold endpointChildrenMatrix
    rw [if_pos ⟨hy,a,rfl⟩]
    norm_num

/-- An internal child column has exactly m(k−1) nonzero entries. -/
theorem endpointChildren_support_card (y : endpointVertices m k h)
    (hy : (endpointTree m k).level y.val < h) :
    (Finset.univ.filter (fun x => endpointChildrenMatrix m k h x y ≠ 0)).card = m*(k-1) := by
  rw [endpointChildren_support y hy, Finset.card_image_of_injective _ (endpointChild_injective y hy)]
  simp

/-- The diagonal projection onto internal vertices of the finite ball. -/
def endpointInternalProjection (m k h : ℕ) :
    Matrix (endpointVertices m k h) (endpointVertices m k h) ℝ :=
  Matrix.diagonal (fun y => if (endpointTree m k).level y.val < h then 1 else 0)

/-- The Gram matrix of the child shift is exactly b times the internal projection. -/
theorem endpointChildren_gram (m k h : ℕ) :
    (endpointChildrenMatrix m k h)ᵀ * endpointChildrenMatrix m k h =
      ((m*(k-1) : ℕ) : ℝ) • endpointInternalProjection m k h := by
  ext y z
  by_cases he : y = z
  · subst z
    by_cases hy : (endpointTree m k).level y.val < h
    · have hsum : (∑ x : endpointVertices m k h,
          endpointChildrenMatrix m k h x y * endpointChildrenMatrix m k h x y) =
          (((Finset.univ : Finset (endpointVertices m k h)).filter
            (fun x => endpointChildrenMatrix m k h x y ≠ 0)).card : ℝ) := by
        rw [Finset.natCast_card_filter]
        apply Finset.sum_congr rfl
        intro x hx
        by_cases hh : ∃ (hy : (endpointTree m k).level y.val < h)
            (a : Fin m × Fin (k-1)), endpointChild y hy a = x <;>
          simp [endpointChildrenMatrix, hh]
      simp only [Matrix.mul_apply, Matrix.transpose_apply]
      rw [hsum, endpointChildren_support_card y hy]
      simp [endpointInternalProjection, hy]
    · have hlevel : (endpointTree m k).level y.val = h := by
        have hle := y.property
        omega
      simp [Matrix.mul_apply, endpointChildren_leaf y hlevel, endpointInternalProjection, hy]
  · simp only [Matrix.mul_apply, Matrix.transpose_apply]
    have hz : (∑ x : endpointVertices m k h,
        endpointChildrenMatrix m k h x y * endpointChildrenMatrix m k h x z) = 0 := by
      apply Finset.sum_eq_zero
      intro x hx
      exact endpointChildren_disjoint x y z he
    rw [hz]
    simp [endpointInternalProjection, Matrix.diagonal_apply, he]

/-- The internal-vertex diagonal has maximum b because the root is internal. -/
theorem endpointChildren_gram_norm (m k h : ℕ) (hh : 0 < h) :
    ‖((m*(k-1) : ℕ) : ℝ) • endpointInternalProjection m k h‖ =
      ((m*(k-1) : ℕ) : ℝ) := by
  let b : ℝ := (m*(k-1) : ℕ)
  let f : endpointVertices m k h → ℝ := fun y =>
    b * if (endpointTree m k).level y.val < h then 1 else 0
  have hdiag : b • endpointInternalProjection m k h = Matrix.diagonal f := by
    ext i j
    by_cases hij : i = j <;> simp [endpointInternalProjection, f, hij, smul_eq_mul]
  change ‖b • endpointInternalProjection m k h‖ = b
  rw [hdiag, Matrix.l2_opNorm_diagonal]
  have hb : 0 ≤ b := by dsimp [b]; positivity
  apply le_antisymm
  · apply (pi_norm_le_iff_of_nonneg hb).2
    intro y
    dsimp [f]
    split_ifs <;> simp [Real.norm_eq_abs, abs_of_nonneg hb, hb]
  · have hv := norm_le_pi_norm f (endpointRoot m k h)
    have hr : (endpointTree m k).level (endpointRoot m k h).val < h := by
      simpa [endpointRoot] using hh
    simpa [f, hr, Real.norm_eq_abs, abs_of_nonneg hb] using hv

/-- The exact Hilbert-space operator norm of the finite child shift. -/
theorem endpointChildren_norm (m k h : ℕ) (hh : 0 < h) :
    ‖endpointChildrenMatrix m k h‖ = Real.sqrt ((m*(k-1) : ℕ) : ℝ) := by
  let T := endpointChildrenMatrix m k h
  have hstar : Tᴴ = Tᵀ := by
    ext x y
    simp [Matrix.conjTranspose_apply]
  have hn := CStarRing.norm_star_mul_self (x := T)
  change ‖Tᴴ * T‖ = ‖T‖ * ‖T‖ at hn
  rw [hstar, endpointChildren_gram, endpointChildren_gram_norm m k h hh] at hn
  have hs := Real.sq_sqrt (show (0 : ℝ) ≤ ((m*(k-1) : ℕ) : ℝ) by positivity)
  nlinarith [norm_nonneg T, Real.sqrt_nonneg ((m*(k-1) : ℕ) : ℝ)]

/-- The undirected parent-child adjacency has norm at most twice the shift norm. -/
theorem endpointChildren_selfAdjoint_norm (m k h : ℕ) (hh : 0 < h) :
    ‖endpointChildrenMatrix m k h + (endpointChildrenMatrix m k h)ᵀ‖ ≤
      2 * Real.sqrt ((m*(k-1) : ℕ) : ℝ) := by
  let T := endpointChildrenMatrix m k h
  have hstar : Tᴴ = Tᵀ := by ext x y; simp [Matrix.conjTranspose_apply]
  calc
    ‖T + Tᵀ‖ ≤ ‖T‖ + ‖Tᵀ‖ := norm_add_le _ _
    _ = 2 * Real.sqrt ((m*(k-1) : ℕ) : ℝ) := by
      rw [← hstar, Matrix.l2_opNorm_conjTranspose, endpointChildren_norm m k h hh]
      ring

 
theorem endpointChildNorm (m k h : ℕ) (hh : 0 < h) :
    (endpointChildrenMatrix m k h)ᵀ * endpointChildrenMatrix m k h =
      ((m*(k-1) : ℕ) : ℝ) • endpointInternalProjection m k h ∧
    ‖endpointChildrenMatrix m k h‖ = Real.sqrt ((m*(k-1) : ℕ) : ℝ) ∧
    (endpointChildrenMatrix m k h + (endpointChildrenMatrix m k h)ᵀ).IsHermitian ∧
    ‖endpointChildrenMatrix m k h + (endpointChildrenMatrix m k h)ᵀ‖ ≤
      2 * Real.sqrt ((m*(k-1) : ℕ) : ℝ) ∧
    (∀ y : endpointVertices m k h, (endpointTree m k).level y.val = h →
      ∀ x, endpointChildrenMatrix m k h x y = 0) := by
  refine ⟨endpointChildren_gram m k h, endpointChildren_norm m k h hh, ?_,
    endpointChildren_selfAdjoint_norm m k h hh, endpointChildren_leaf⟩
  apply Matrix.IsHermitian.ext
  intro i j
  simp [Matrix.transpose_apply, add_comm]

/-- A concrete nonzero child column and exact nonzero shift norm. -/
theorem endpointChildNorm_witness :
    ‖endpointChildrenMatrix 1 2 1‖ = 1 ∧
    ∃ x : endpointVertices 1 2 1, endpointChildrenMatrix 1 2 1 x (endpointRoot 1 2 1) = 1 := by
  constructor
  · simpa using endpointChildren_norm 1 2 1 (by decide)
  · let root : endpointVertices 1 2 1 := endpointRoot 1 2 1
    have hr : (endpointTree 1 2).level root.val < 1 := by
      change 0 < 1
      decide
    refine ⟨endpointChild root hr (0,0), ?_⟩
    change endpointChildrenMatrix 1 2 1 (endpointChild root hr (0,0)) root = 1
    unfold endpointChildrenMatrix
    exact if_pos ⟨hr,(0,0),rfl⟩

end
end AnisotropicBarriers
