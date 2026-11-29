import MatrixDiscrepancyIncidenceMatricesAndTheirThreeCovarianceParts
import Mathlib.Analysis.CStarAlgebra.Matrix

open scoped BigOperators
open Matrix
open scoped Matrix.Norms.L2Operator

namespace AnisotropicBarriers

noncomputable section

local instance (α : Type*) : DecidableEq α := Classical.decEq α

def endpointSignedCovariance {m k h : ℕ}
    (ε : EndpointGroupIndex m k h → ℝ) :
    Matrix (endpointVertices m k h) (endpointVertices m k h) ℝ :=
  ∑ g : EndpointGroupIndex m k h, ε g • endpointIncidenceMatrix g

def endpointLevelSign {m k h : ℕ} (x : endpointVertices m k h) : ℝ :=
  (-1 : ℝ) ^ ((endpointTree m k).level x.val)

def endpointParityMatrix (m k h : ℕ) :
    Matrix (endpointVertices m k h) (endpointVertices m k h) ℝ :=
  Matrix.diagonal (fun x => endpointLevelSign x)

lemma endpointLevelSign_mul_self {m k h : ℕ} (x : endpointVertices m k h) :
    endpointLevelSign x * endpointLevelSign x = 1 := by
  unfold endpointLevelSign
  rw [← pow_add]
  have hlevel :
      (endpointTree m k).level x.val + (endpointTree m k).level x.val =
        2 * (endpointTree m k).level x.val := by
    ring
  rw [hlevel, pow_mul]
  norm_num

lemma endpointParity_conjugate {m k h : ℕ}
    (A : Matrix (endpointVertices m k h) (endpointVertices m k h) ℝ)
    (x y : endpointVertices m k h) :
    (endpointParityMatrix m k h * A * endpointParityMatrix m k h) x y =
      endpointLevelSign x * A x y * endpointLevelSign y := by
  simp only [endpointParityMatrix]
  rw [Matrix.mul_diagonal, Matrix.diagonal_mul]

end

noncomputable section

local instance (α : Type*) : DecidableEq α := Classical.decEq α

private abbrev parityGroup {m k h : ℕ} (g : EndpointGroupIndex m k h) :=
  endpointGroup g.1.val g.1.property g.2

private lemma parityGroup_mem_child {m k h : ℕ}
    (g : EndpointGroupIndex m k h) {x : endpointVertices m k h}
    (hx : x ∈ parityGroup g) (hne : x ≠ g.1.val) :
    ∃ j : Fin (k - 1),
      endpointChild g.1.val g.1.property (g.2, j) = x := by
  simpa [parityGroup, endpointGroup, hne] using hx

private lemma endpointLevelSign_eq_neg_of_mem_parityGroup {m k h : ℕ}
    (g : EndpointGroupIndex m k h) {x : endpointVertices m k h}
    (hx : x ∈ parityGroup g) (hne : x ≠ g.1.val) :
    endpointLevelSign x = - endpointLevelSign g.1.val := by
  obtain ⟨j, rfl⟩ := parityGroup_mem_child g hx hne
  unfold endpointLevelSign
  have hl : (endpointTree m k).level (endpointChild g.1.val g.1.property (g.2, j)).val =
      (endpointTree m k).level g.1.val.val + 1 :=
    treeModel.level_child _ _ _
  rw [hl, pow_succ]
  ring

def endpointGroupAdjacency {m k h : ℕ} (g : EndpointGroupIndex m k h) :
    Matrix (endpointVertices m k h) (endpointVertices m k h) ℝ :=
  fun x y =>
    if (((x = g.1.val ∧ y ≠ g.1.val) ∨
          (y = g.1.val ∧ x ≠ g.1.val)) ∧
        x ∈ parityGroup g ∧ y ∈ parityGroup g) then (1 : ℝ) else 0

lemma endpointGroup_parity_entry {m k h : ℕ}
    (g : EndpointGroupIndex m k h)
    (x y : endpointVertices m k h) :
    (1 / 2 : ℝ) *
      (endpointIncidenceMatrix g x y -
        endpointLevelSign x * endpointIncidenceMatrix g x y * endpointLevelSign y) =
      endpointGroupAdjacency g x y := by
  by_cases hx : x ∈ parityGroup g
  · by_cases hy : y ∈ parityGroup g
    · rw [endpointIncidenceMatrix, Matrix.vecMulVec_apply]
      simp [endpointIndicator, hx, hy]
      by_cases hxp : x = g.1.val
      · by_cases hyp : y = g.1.val
        · have h_adj : endpointGroupAdjacency g x y = 0 := by
            simp [endpointGroupAdjacency, hxp, hyp]
          rw [h_adj, hxp, hyp]
          have hs : endpointLevelSign g.1.val * endpointLevelSign g.1.val = 1 :=
            endpointLevelSign_mul_self g.1.val
          nlinarith [hs]
        · have hxpar : g.1.val ∈ parityGroup g := by
            simpa [hxp] using hx
          have hysign : endpointLevelSign y = - endpointLevelSign g.1.val :=
            endpointLevelSign_eq_neg_of_mem_parityGroup g hy hyp
          have h_adj : endpointGroupAdjacency g x y = 1 := by
            simp [endpointGroupAdjacency, hxp, hyp, hxpar, hy]
          rw [h_adj, hxp, hysign]
          have hs : endpointLevelSign g.1.val * endpointLevelSign g.1.val = 1 :=
            endpointLevelSign_mul_self g.1.val
          nlinarith [hs]
      · by_cases hyp : y = g.1.val
        · have hyparent : g.1.val ∈ parityGroup g := by
            simpa [hyp] using hy
          have hxsign : endpointLevelSign x = - endpointLevelSign g.1.val :=
            endpointLevelSign_eq_neg_of_mem_parityGroup g hx hxp
          have h_adj : endpointGroupAdjacency g x y = 1 := by
            simp [endpointGroupAdjacency, hxp, hyp, hx, hyparent]
          rw [h_adj, hxsign, hyp]
          have hs : endpointLevelSign g.1.val * endpointLevelSign g.1.val = 1 :=
            endpointLevelSign_mul_self g.1.val
          nlinarith [hs]
        · have h_adj : endpointGroupAdjacency g x y = 0 := by
            simp [endpointGroupAdjacency, hxp, hyp]
          have hxsign : endpointLevelSign x = - endpointLevelSign g.1.val :=
            endpointLevelSign_eq_neg_of_mem_parityGroup g hx hxp
          have hysign : endpointLevelSign y = - endpointLevelSign g.1.val :=
            endpointLevelSign_eq_neg_of_mem_parityGroup g hy hyp
          rw [h_adj, hxsign, hysign]
          have hs : endpointLevelSign g.1.val * endpointLevelSign g.1.val = 1 :=
            endpointLevelSign_mul_self g.1.val
          nlinarith [hs]
    · rw [endpointIncidenceMatrix, Matrix.vecMulVec_apply]
      simp [endpointIndicator, hy, endpointGroupAdjacency]
  · rw [endpointIncidenceMatrix, Matrix.vecMulVec_apply]
    simp [endpointIndicator, hx, endpointGroupAdjacency]

end

noncomputable section

local instance (α : Type*) : DecidableEq α := Classical.decEq α

def endpointSignedAdjacency {m k h : ℕ}
    (ε : EndpointGroupIndex m k h → ℝ) :
    Matrix (endpointVertices m k h) (endpointVertices m k h) ℝ :=
  ∑ g : EndpointGroupIndex m k h, ε g • endpointGroupAdjacency g

lemma endpointParity {m k h : ℕ}
    (ε : EndpointGroupIndex m k h → ℝ) :
    (1 / 2 : ℝ) •
      (endpointSignedCovariance ε -
        endpointParityMatrix m k h * endpointSignedCovariance ε *
          endpointParityMatrix m k h) =
      endpointSignedAdjacency ε ∧
    ‖endpointSignedAdjacency ε‖ ≤ ‖endpointSignedCovariance ε‖ := by
  have hmain :
      (1 / 2 : ℝ) •
        (endpointSignedCovariance ε -
          endpointParityMatrix m k h * endpointSignedCovariance ε *
            endpointParityMatrix m k h) =
        endpointSignedAdjacency ε := by
    apply Matrix.ext
    intro x y
    rw [Matrix.smul_apply, Matrix.sub_apply]
    rw [endpointParity_conjugate (endpointSignedCovariance ε) x y]
    simp only [endpointSignedCovariance, endpointSignedAdjacency,
      Matrix.sum_apply, Matrix.smul_apply, smul_eq_mul]
    rw [Finset.mul_sum, Finset.sum_mul]
    rw [← Finset.sum_sub_distrib]
    rw [Finset.mul_sum]
    apply Finset.sum_congr rfl
    intro g hg
    have hg' := endpointGroup_parity_entry g x y
    calc
      1 / 2 * (ε g * endpointIncidenceMatrix g x y -
            endpointLevelSign x * (ε g * endpointIncidenceMatrix g x y) *
              endpointLevelSign y)
          = ε g * (1 / 2 * (endpointIncidenceMatrix g x y -
              endpointLevelSign x * endpointIncidenceMatrix g x y *
                endpointLevelSign y)) := by ring
      _ = ε g * endpointGroupAdjacency g x y := by rw [hg']
  have hJ_star : star (endpointParityMatrix m k h) = endpointParityMatrix m k h := by
    ext x y
    by_cases hxy : x = y
    · subst hxy
      simp [endpointParityMatrix, Matrix.star_apply]
    · have hyx : y ≠ x := by
        intro hyx
        exact hxy hyx.symm
      simp [endpointParityMatrix, Matrix.star_apply, hxy, hyx]
  have hJ_mul : endpointParityMatrix m k h * endpointParityMatrix m k h = 1 := by
    ext x y
    rw [endpointParityMatrix, Matrix.diagonal_mul_diagonal]
    by_cases hxy : x = y
    · subst hxy
      simp [endpointLevelSign_mul_self]
    · simp [hxy]
  have hJ_unitary : endpointParityMatrix m k h ∈
      unitary (Matrix (endpointVertices m k h) (endpointVertices m k h) ℝ) := by
    simp [unitary, hJ_star, hJ_mul]
  constructor
  · exact hmain
  · rw [← hmain]
    have hJ_norm :
        ‖endpointParityMatrix m k h * endpointSignedCovariance ε *
            endpointParityMatrix m k h‖ = ‖endpointSignedCovariance ε‖ := by
      calc
        ‖endpointParityMatrix m k h * endpointSignedCovariance ε *
            endpointParityMatrix m k h‖
            = ‖endpointParityMatrix m k h * endpointSignedCovariance ε‖ :=
              CStarRing.norm_mul_mem_unitary
                (endpointParityMatrix m k h * endpointSignedCovariance ε) hJ_unitary
        _ = ‖endpointSignedCovariance ε‖ :=
              CStarRing.norm_mem_unitary_mul (endpointSignedCovariance ε) hJ_unitary
    calc
      ‖(1 / 2 : ℝ) •
          (endpointSignedCovariance ε -
            endpointParityMatrix m k h * endpointSignedCovariance ε *
              endpointParityMatrix m k h)‖
          = ‖(1 / 2 : ℝ)‖ *
              ‖endpointSignedCovariance ε -
                endpointParityMatrix m k h * endpointSignedCovariance ε *
                  endpointParityMatrix m k h‖ := by rw [norm_smul]
      _ = (1 / 2 : ℝ) *
              ‖endpointSignedCovariance ε -
                endpointParityMatrix m k h * endpointSignedCovariance ε *
                  endpointParityMatrix m k h‖ := by norm_num
      _ ≤ (1 / 2 : ℝ) *
              (‖endpointSignedCovariance ε‖ +
                ‖endpointParityMatrix m k h * endpointSignedCovariance ε *
                  endpointParityMatrix m k h‖) := by
            apply mul_le_mul_of_nonneg_left
            · exact norm_sub_le _ _
            · norm_num
      _ = (1 / 2 : ℝ) *
              (‖endpointSignedCovariance ε‖ + ‖endpointSignedCovariance ε‖) := by
            rw [hJ_norm]
      _ = ‖endpointSignedCovariance ε‖ := by ring

end

noncomputable section

local instance (α : Type*) : DecidableEq α := Classical.decEq α

lemma endpointSignedCovariance_one {m k h : ℕ} :
    endpointSignedCovariance (fun (_ : EndpointGroupIndex m k h) => (1 : ℝ)) =
      endpointIncidenceSum m k h := by
  simp [endpointSignedCovariance, endpointIncidenceSum]

lemma endpointParity_fullCovariance {m k h : ℕ} (hk : 2 ≤ k) (hh : 0 < h) :
    endpointSignedCovariance (fun (_ : EndpointGroupIndex m k h) => (1 : ℝ)) =
      Matrix.diagonal (fun x => (endpointIncidenceCount x : ℝ)) +
        endpointChildrenMatrix m k h + (endpointChildrenMatrix m k h)ᵀ +
          endpointSiblingMatrix m k h := by
  rw [endpointSignedCovariance_one]
  exact (endpointIncidence m k h hk hh).2.2.1

lemma endpointSignedAdjacency_edge {m k h : ℕ}
    (ε : EndpointGroupIndex m k h → ℝ)
    (w : endpointVertices m k h) (hw : (endpointTree m k).level w.val < h)
    (a : Fin m × Fin (k - 1)) :
    endpointSignedAdjacency ε (endpointChild w hw a) w =
      ε (⟨w, hw⟩, a.1) := by
  let x := endpointChild w hw a
  let target : EndpointGroupIndex m k h := (⟨w, hw⟩, a.1)
  change endpointSignedAdjacency ε x w = ε target
  rw [endpointSignedAdjacency]
  simp only [Matrix.sum_apply, Matrix.smul_apply, smul_eq_mul]
  rw [Finset.sum_eq_single target]
  · have hxw : x ≠ w := by
      intro hxw
      have hlev_x : (endpointTree m k).level x.val =
          (endpointTree m k).level w.val + 1 := by
        exact treeModel.level_child _ _ _
      rw [hxw] at hlev_x
      omega
    have hxmem : x ∈ parityGroup target := by
      dsimp [x, target, parityGroup]
      unfold endpointGroup
      exact Finset.mem_insert_of_mem
        (Finset.mem_image.mpr ⟨a.2, Finset.mem_univ _, by cases a; rfl⟩)
    have hwmem : w ∈ parityGroup target := by
      dsimp [target, parityGroup]
      unfold endpointGroup
      exact Finset.mem_insert_self w _
    simp [endpointGroupAdjacency, target, x, hxw, hxmem, hwmem]
  · intro g hg hgne
    have hcond_to_target :
        (((x = g.1.val ∧ w ≠ g.1.val) ∨
            (w = g.1.val ∧ x ≠ g.1.val)) ∧
          x ∈ parityGroup g ∧ w ∈ parityGroup g) → g = target := by
      intro hcond
      rcases hcond with ⟨hdisj, hxmem, hwmem⟩
      rcases hdisj with ⟨hxg, hwg⟩ | ⟨_, hxw'⟩
      · exfalso
        obtain ⟨j, hj⟩ := parityGroup_mem_child g hwmem hwg
        have hlev_w : (endpointTree m k).level w.val =
            (endpointTree m k).level (g.1.val).val + 1 := by
          rw [← hj]
          exact treeModel.level_child _ _ _
        have hlev_x : (endpointTree m k).level x.val =
            (endpointTree m k).level w.val + 1 := by
          exact treeModel.level_child _ _ _
        rw [hxg] at hlev_x
        omega
      · obtain ⟨j, hj⟩ := parityGroup_mem_child g hxmem hxw'
        have hchild_eq : endpointChild g.1.val g.1.property (g.2, j) =
            endpointChild w hw a := by
          simpa [x] using hj
        have hunique :=
          endpointChild_unique g.1.val w g.1.property hw (g.2, j) a hchild_eq
        have hparent : g.1.val = w := hunique.1
        have hpair : (g.2, j) = a := hunique.2
        have hg2 : g.2 = a.1 := congrArg Prod.fst hpair
        have hg1 : g.1 = ⟨w, hw⟩ := by
          apply Subtype.ext
          exact hparent
        exact Prod.ext hg1 hg2
    have hcond_false :
        ¬ (((x = g.1.val ∧ w ≠ g.1.val) ∨
            (w = g.1.val ∧ x ≠ g.1.val)) ∧
          x ∈ parityGroup g ∧ w ∈ parityGroup g) := by
      intro hcond
      exact hgne (hcond_to_target hcond)
    simp [endpointGroupAdjacency, hcond_false]
  · intro hnot
    exact (hnot (Finset.mem_univ target)).elim

end

/-- Two siblings in the same group inherit the same negative sign on their
respective edges from the parent. -/
theorem endpointParity_siblings_witness :
    ∃ x y : endpointVertices 1 3 1, x ≠ y ∧
      endpointSignedAdjacency (fun _ : EndpointGroupIndex 1 3 1 => (-1 : ℝ))
        x (endpointRoot 1 3 1) = -1 ∧
      endpointSignedAdjacency (fun _ : EndpointGroupIndex 1 3 1 => (-1 : ℝ))
        y (endpointRoot 1 3 1) = -1 := by
  let w := endpointRoot 1 3 1
  have hw : (endpointTree 1 3).level w.val < 1 := by
    change 0 < 1
    decide
  let a : Fin 1 × Fin (3-1) := (0,0)
  let b : Fin 1 × Fin (3-1) := (0,1)
  refine ⟨endpointChild w hw a, endpointChild w hw b, ?_,
    endpointSignedAdjacency_edge _ w hw a, endpointSignedAdjacency_edge _ w hw b⟩
  exact fun he => (show a ≠ b by decide) (endpointChild_injective w hw he)

end AnisotropicBarriers
