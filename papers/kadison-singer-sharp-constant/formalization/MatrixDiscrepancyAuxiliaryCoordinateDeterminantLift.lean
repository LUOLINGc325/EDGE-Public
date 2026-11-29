import MatrixDiscrepancyPairedDeterminantAndCovariance
import MatrixDiscrepancyRankOneAffineDeterminant
import Mathlib.Algebra.Polynomial.Degree.SmallDegree
import Mathlib.Analysis.SpecialFunctions.Sqrt

open Matrix
open scoped BigOperators

namespace AnisotropicBarriers.AuxLiftCore
noncomputable section
variable {ι Λ : Type*} [Fintype ι] [DecidableEq ι] [Fintype Λ] [DecidableEq Λ]

def blockAt (A : Matrix ι ι ℂ) (z : Λ → ℂ) : Matrix (ι ⊕ Λ) (ι ⊕ Λ) ℂ :=
  Matrix.fromBlocks A 0 0 (Matrix.diagonal z)

def lifted (B : Λ → Matrix ι ι ℂ) (i : Λ) : Matrix (ι ⊕ Λ) (ι ⊕ Λ) ℂ :=
  Matrix.fromBlocks (B i) 0 0 (Matrix.single i i 1)

def physOp (B : Λ → Matrix ι ι ℂ) (s : List Λ) : CoordinatePolynomial ι :=
  s.foldr (fun i p => p + directional (B i) p) coordinateDeterminant

omit [Fintype ι] [DecidableEq ι] [Fintype Λ] in
theorem block_var (A : Matrix ι ι ℂ) (B : Λ → Matrix ι ι ℂ) (z : Λ → ℂ)
    (i : Λ) (hi : z i = 1) (t : ℂ) :
    blockAt A z + t • lifted B i =
      blockAt (A + t • B i) (fun j => z j * (if j = i then 1 + t else 1)) := by
  ext u v
  rcases u with u | u <;> rcases v with v | v
  · rfl
  · simp [blockAt, lifted]
  · simp [blockAt, lifted]
  · by_cases huv : u = v
    · subst v
      by_cases hui : u = i
      · subst u
        simp [blockAt, lifted, hi]
      · simp [blockAt, lifted, hui, Ne.symm hui]
    · simp [blockAt, lifted, Matrix.single_apply, huv]
      exact fun hu hv => (huv (hu.symm.trans hv)).elim

theorem lift_eval_list (B : Λ → Matrix ι ι ℂ) (s : List Λ) (hs : s.Nodup)
    (A : Matrix ι ι ℂ) (z : Λ → ℂ) (hsz : ∀ j ∈ s, z j = 1) :
    coordinateEval (blockAt A z)
        (iteratedDirectional (s.map (lifted B)) coordinateDeterminant) =
      coordinateEval A (physOp B s) * ∏ j, z j := by
  induction s generalizing A z with
  | nil =>
    change coordinateEval (blockAt A z) coordinateDeterminant =
      coordinateEval A coordinateDeterminant * ∏ j, z j
    rw [coordinateDeterminant_eval, coordinateDeterminant_eval, blockAt,
      Matrix.det_fromBlocks_zero₂₁, Matrix.det_diagonal]
  | cons i s ih =>
    have hi := (List.nodup_cons.mp hs).1
    have hs' := (List.nodup_cons.mp hs).2
    have hz : z i = 1 := hsz _ (by simp)
    let P : CoordinatePolynomial (ι ⊕ Λ) := iteratedDirectional (s.map (lifted B)) coordinateDeterminant
    let Q : CoordinatePolynomial ι := physOp B s
    have line : coordinateLine (blockAt A z) (lifted B i) P =
        (coordinateLine A (B i) Q * (1 + Polynomial.X)) * Polynomial.C (∏ j, z j) := by
      apply Polynomial.funext
      intro t
      rw [coordinateLine_eval, block_var A B z i hz t]
      rw [show coordinateEval _ P = _ from ih hs' (A + t • B i)
        (fun j => z j * (if j = i then 1 + t else 1)) (by
          intro j hj
          have hji : j ≠ i := fun h => hi (h ▸ hj)
          simp [hji, hsz j (by simp [hj])])]
      rw [Finset.prod_mul_distrib]
      simp only [Q, coordinateLine_eval, Finset.prod_ite_eq', Finset.mem_univ, ite_true, Polynomial.eval_mul, Polynomial.eval_add, Polynomial.eval_one, Polynomial.eval_X, Polynomial.eval_C]
      ring
    change coordinateEval (blockAt A z) (directional (lifted B i) P) =
      coordinateEval A (Q + directional (B i) Q) * ∏ j, z j
    rw [← directional_coeff_one]
    rw [line, Polynomial.coeff_mul_C, Polynomial.mul_coeff_one]
    simp [map_add, coordinateLine_coeff_zero, directional_coeff_one, Polynomial.coeff_one, add_comm]
end
end AnisotropicBarriers.AuxLiftCore

namespace AnisotropicBarriers.AuxLiftCore
noncomputable section
variable {ι Λ : Type*} [Fintype ι] [DecidableEq ι]

theorem square_affine_eval (A H : Matrix ι ι ℂ) (p : CoordinatePolynomial ι)
    (h : directional H (directional H p) = 0) (t : ℂ) :
    coordinateEval (A + t • H) p = coordinateEval A p + t * coordinateEval A (directional H p) := by
  let P := coordinateLine A H p
  have hd : P.derivative.derivative = 0 := by simp [P, coordinateLine_derivative, h]
  have hz := Polynomial.derivative_eq_zero.mp hd
  rw [Polynomial.natDegree_derivative] at hz
  have hdeg : P.natDegree ≤ 1 := by omega
  have he := congrArg (Polynomial.eval t) (Polynomial.eq_X_add_C_of_natDegree_le_one hdeg)
  simp only [P, coordinateLine_eval, coordinateLine_coeff_zero, directional_coeff_one, Polynomial.eval_add, Polynomial.eval_mul, Polynomial.eval_C, Polynomial.eval_X] at he
  rw [he]
  ring

theorem square_after_deriv (H K : Matrix ι ι ℂ) (p : CoordinatePolynomial ι)
    (h : directional H (directional H p) = 0) :
    directional H (directional H (directional K p)) = 0 := by
  rw [directional_comm H K p, directional_comm H K (directional H p), h, directional_zero_polynomial]

theorem square_pairOn (x : ι → ℂ) (s : List Λ) (l r : Λ → ι → ℂ) (w : Λ → ℝ) :
    directional (rankOneMatrix x x) (directional (rankOneMatrix x x) (pairPolynomialOn s l r w)) = 0 := by
  induction s with
  | nil => exact (rankOneAffine x x).2 []
  | cons i s ih =>
    change directional (rankOneMatrix x x) (directional (rankOneMatrix x x) (pairStep (l i) (r i) (w i) (pairPolynomialOn s l r w))) = 0
    rw [directional_pairStep, directional_pairStep, ih]
    simp [pairStep]

theorem shift_pair_step (A : Matrix ι ι ℂ) (l r : ι → ℂ) (a : ℝ) (c : ℂ)
    (hc : c*c = (a : ℂ)) (p : CoordinatePolynomial ι)
    (hl : directional (rankOneMatrix l l) (directional (rankOneMatrix l l) p) = 0)
    (hr : directional (rankOneMatrix r r) (directional (rankOneMatrix r r) p) = 0) :
    coordinateEval A (p + directional (c • (rankOneMatrix l l + rankOneMatrix r r)) p) =
      coordinateEval (A + c • (rankOneMatrix l l + rankOneMatrix r r)) (pairStep l r a p) := by
  let L := rankOneMatrix l l
  let R := rankOneMatrix r r
  let q := pairStep l r a p
  have hllr := square_after_deriv L R p hl
  have hrlr : directional R (directional L (directional R p)) = 0 := by
    rw [directional_comm R L (directional R p), hr, directional_zero_polynomial]
  have hlq : directional L q = directional L p := by
    change directional L (p - MvPolynomial.C (a : ℂ) * directional L (directional R p)) = _
    rw [directional_sub, directional_C_mul, hllr, mul_zero, sub_zero]
  have hrq : directional R q = directional R p := by
    change directional R (p - MvPolynomial.C (a : ℂ) * directional L (directional R p)) = _
    rw [directional_sub, directional_C_mul, hrlr, mul_zero, sub_zero]
  have hllq : directional L (directional L q) = 0 := by rw [hlq]; exact hl
  have hrrq : directional R (directional R q) = 0 := by rw [hrq]; exact hr
  have hllrq := square_after_deriv L R q hllq
  change coordinateEval A (p + directional (c • (L + R)) p) = coordinateEval (A + c • (L + R)) q
  rw [directional_smul_direction, directional_add_direction, smul_add, ← add_assoc, square_affine_eval (A + c • L) R q hrrq,
      square_affine_eval A L q hllq, square_affine_eval A L (directional R q) hllrq,
      hlq, hrq]
  change _ = coordinateEval A (p - MvPolynomial.C (a : ℂ) * directional L (directional R p)) +
    c * coordinateEval A (directional L p) + c * (coordinateEval A (directional R p) +
      c * coordinateEval A (directional L (directional R p)))
  simp only [map_add, map_sub, map_mul, coordinateEval, MvPolynomial.eval_C]
  rw [← hc]
  ring

omit [DecidableEq ι] in
theorem eval_transfer_directional (H K : Matrix ι ι ℂ) (p q : CoordinatePolynomial ι)
    (h : ∀ A, coordinateEval A p = coordinateEval (A + K) q) (A : Matrix ι ι ℂ) :
    coordinateEval A (directional H p) = coordinateEval (A + K) (directional H q) := by
  rw [← directional_coeff_one, ← directional_coeff_one]
  apply congrArg (fun f : Polynomial ℂ => f.coeff 1)
  apply Polynomial.funext
  intro t
  rw [coordinateLine_eval, coordinateLine_eval, h]
  congr 1
  ac_rfl

end
end AnisotropicBarriers.AuxLiftCore


namespace AnisotropicBarriers.AuxLiftCore
noncomputable section
variable {ι Λ : Type*} [Fintype ι] [DecidableEq ι]

def physDir (l r : Λ → ι → ℂ) (c : Λ → ℂ) (i : Λ) : Matrix ι ι ℂ :=
  c i • (rankOneMatrix (l i) (l i) + rankOneMatrix (r i) (r i))

theorem physOp_translate (l r : Λ → ι → ℂ) (w : Λ → ℝ) (c : Λ → ℂ)
    (hc : ∀ i, c i * c i = (w i : ℂ)) (s : List Λ) (A : Matrix ι ι ℂ) :
    coordinateEval A (physOp (physDir l r c) s) =
      coordinateEval (A + (s.map (physDir l r c)).sum) (pairPolynomialOn s l r w) := by
  induction s generalizing A with
  | nil => simp [physOp, pairPolynomialOn]
  | cons i s ih =>
    let B := physDir l r c
    let H := B i
    let K := (s.map B).sum
    let P := physOp B s
    let Q := pairPolynomialOn s l r w
    have hval (A : Matrix ι ι ℂ) : coordinateEval A P = coordinateEval (A + K) Q := ih A
    have hdir := eval_transfer_directional H K P Q hval A
    change coordinateEval A (P + directional H P) = coordinateEval (A + (H + K)) (pairStep (l i) (r i) (w i) Q)
    rw [map_add, hval, hdir, ← map_add]
    replace hshift : A + (H + K) = (A + K) + H := by abel
    rw [hshift]
    exact shift_pair_step (A + K) (l i) (r i) (w i) (c i) (hc i) Q
      (square_pairOn (l i) s l r w) (square_pairOn (r i) s l r w)

variable [Fintype Λ] [DecidableEq Λ]

theorem lift_det_eq (l r : Λ → ι → ℂ) (w : Λ → ℝ) (c : Λ → ℂ)
    (hc : ∀ i, c i * c i = (w i : ℂ)) (A : Matrix ι ι ℂ) :
    let B := physDir l r c
    coordinateEval (blockAt (A - ∑ i, B i) (fun _ : Λ => 1))
        (iteratedDirectional (Finset.univ.toList.map (lifted B)) coordinateDeterminant) =
      coordinateEval A (pairPolynomial l r w) := by
  dsimp only
  let B := physDir l r c
  rw [lift_eval_list B Finset.univ.toList Finset.univ.nodup_toList _ _ (fun _ _ => rfl),
      physOp_translate l r w c hc, Finset.sum_map_toList]
  simp [pairPolynomial]
end
end AnisotropicBarriers.AuxLiftCore

open Matrix
open scoped BigOperators ComplexOrder

namespace AnisotropicBarriers
noncomputable section
local instance (α : Type*) : DecidableEq α := Classical.decEq α

variable {ι Λ : Type*} [Fintype ι] [DecidableEq ι] [Fintype Λ] [DecidableEq Λ]

/-- Embed a physical vector into the physical–auxiliary direct sum. -/
def liftPhysical (v : ι → ℂ) : ι ⊕ Λ → ℂ := Sum.elim v (fun _ => 0)

/-- The labelled auxiliary coordinate vector. -/
def liftAuxiliary (i : Λ) : ι ⊕ Λ → ℂ := Sum.elim (fun _ => 0) (Pi.single i 1)

/-- The genuine positive semidefinite mixed-determinant direction Tᵢ. -/
def liftDirection (l r : Λ → ι → ℂ) (w : Λ → ℝ) (i : Λ) :
    Matrix (ι ⊕ Λ) (ι ⊕ Λ) ℂ :=
  Real.sqrt (w i) •
    (rankOneMatrix (liftPhysical (Λ := Λ) (l i)) (liftPhysical (Λ := Λ) (l i)) +
     rankOneMatrix (liftPhysical (Λ := Λ) (r i)) (liftPhysical (Λ := Λ) (r i))) +
  rankOneMatrix (liftAuxiliary (ι := ι) i) (liftAuxiliary (ι := ι) i)

/-- Background X(A) on the physical and auxiliary spaces. -/
def liftPoint (A : Matrix ι ι ℂ) (l r : Λ → ι → ℂ) (w : Λ → ℝ) :
    Matrix (ι ⊕ Λ) (ι ⊕ Λ) ℂ :=
  Matrix.fromBlocks
    (A - ∑ i, Real.sqrt (w i) • (rankOneMatrix (l i) (l i) + rankOneMatrix (r i) (r i)))
    0 0 1

/-- The mixed directional derivative of the actual determinant. -/
def liftPolynomial (l r : Λ → ι → ℂ) (w : Λ → ℝ) : CoordinatePolynomial (ι ⊕ Λ) :=
  iteratedDirectional (Finset.univ.toList.map (liftDirection l r w)) coordinateDeterminant

theorem liftDirection_positive (l r : Λ → ι → ℂ) (w : Λ → ℝ) (i : Λ) :
    (liftDirection l r w i).PosSemidef := by
  have hL := Matrix.posSemidef_vecMulVec_self_star (liftPhysical (Λ := Λ) (l i))
  have hR := Matrix.posSemidef_vecMulVec_self_star (liftPhysical (Λ := Λ) (r i))
  have hE := Matrix.posSemidef_vecMulVec_self_star (liftAuxiliary (ι := ι) i)
  exact ((hL.add hR).smul (Real.sqrt_nonneg _)).add hE

theorem liftDirection_blocks (l r : Λ → ι → ℂ) (w : Λ → ℝ) (i : Λ) :
    liftDirection l r w i = Matrix.fromBlocks
      (Real.sqrt (w i) • (rankOneMatrix (l i) (l i) + rankOneMatrix (r i) (r i)))
      0 0 (Matrix.single i i 1) := by
  apply Matrix.ext
  intro a b
  cases a with
  | inl a =>
    cases b with
    | inl b => simp [liftDirection, liftPhysical, liftAuxiliary, rankOneMatrix,
        Matrix.vecMulVec_apply, Pi.star_apply, Matrix.fromBlocks_apply₁₁]
    | inr b => simp [liftDirection, liftPhysical, liftAuxiliary, rankOneMatrix,
        Matrix.vecMulVec_apply, Pi.star_apply, Matrix.fromBlocks_apply₁₂]
  | inr a =>
    cases b with
    | inl b => simp [liftDirection, liftPhysical, liftAuxiliary, rankOneMatrix,
        Matrix.vecMulVec_apply, Pi.star_apply, Matrix.fromBlocks_apply₂₁]
    | inr b =>
      simp [liftDirection, liftPhysical, liftAuxiliary, rankOneMatrix,
        Matrix.vecMulVec_apply, Pi.star_apply, Matrix.fromBlocks_apply₂₂,
        Pi.single_apply, Matrix.single_apply]
      by_cases ha : a = i <;> by_cases hb : b = i <;> aesop

theorem lift_zero_weight (l r : Λ → ι → ℂ) (i : Λ) :
    liftDirection l r (fun _ => 0) i = Matrix.fromBlocks 0 0 0 (Matrix.single i i 1) := by
  rw [liftDirection_blocks]
  simp

theorem lift_empty_labels [IsEmpty Λ] (A : Matrix ι ι ℂ)
    (l r : Λ → ι → ℂ) (w : Λ → ℝ) :
    coordinateEval (liftPoint A l r w) (liftPolynomial l r w) = A.det := by
  simp only [liftPolynomial, Finset.univ_eq_empty, Finset.toList_empty, List.map_nil,
    iteratedDirectional_nil, coordinateDeterminant_eval, liftPoint, Finset.sum_empty, sub_zero]
  simpa using Matrix.det_fromBlocks_zero₂₁ (A := A) (D := (1 : Matrix Λ Λ ℂ)) (B := 0)

/-- Along any block-diagonal affine line, the actual determinant polynomial
factors into the physical and auxiliary determinant polynomials. -/
theorem lift_blockLine_factor (B H : Matrix ι ι ℂ) (U K : Matrix Λ Λ ℂ) :
    coordinateLine (Matrix.fromBlocks B 0 0 U) (Matrix.fromBlocks H 0 0 K)
      (coordinateDeterminant : CoordinatePolynomial (ι ⊕ Λ)) =
    coordinateLine B H coordinateDeterminant * coordinateLine U K coordinateDeterminant := by
  apply Polynomial.funext
  intro t
  rw [Polynomial.eval_mul, coordinateLine_eval, coordinateLine_eval, coordinateLine_eval,
    coordinateDeterminant_eval, coordinateDeterminant_eval, coordinateDeterminant_eval]
  have h : Matrix.fromBlocks B 0 0 U + t • Matrix.fromBlocks H 0 0 K =
      Matrix.fromBlocks (B + t • H) 0 0 (U + t • K) := by
    apply Matrix.ext
    intro a b
    cases a <;> cases b <;> simp
  rw [h]
  exact Matrix.det_fromBlocks_zero₂₁ _ _ _

/-- Exact product rule for one block-diagonal determinant derivative. -/
theorem lift_blockDirectional (B H : Matrix ι ι ℂ) (U K : Matrix Λ Λ ℂ) :
    coordinateEval (Matrix.fromBlocks B 0 0 U)
      (directional (Matrix.fromBlocks H 0 0 K) coordinateDeterminant) =
    coordinateEval B (directional H coordinateDeterminant) * U.det +
      B.det * coordinateEval U (directional K coordinateDeterminant) := by
  rw [← directional_coeff_one, lift_blockLine_factor, Polynomial.mul_coeff_one,
    coordinateLine_coeff_zero, coordinateLine_coeff_zero, directional_coeff_one,
    directional_coeff_one, coordinateDeterminant_eval, coordinateDeterminant_eval]
  ring

/-- First and second directions commute with all further mixed derivatives. -/
theorem lift_rankOne_square (a b : ι → ℂ) (K : List (Matrix ι ι ℂ)) :
    directional (Matrix.vecMulVec a (star b))
      (directional (Matrix.vecMulVec a (star b))
        (iteratedDirectional K (coordinateDeterminant : CoordinatePolynomial ι))) = 0 := by
  exact (rankOneAffine a b).2 K

/-- On any mixed determinant derivative, the square of a sum of two rank-one
updates contains exactly the two equal cross terms. -/
theorem lift_sum_square (a b : ι → ℂ) (K : List (Matrix ι ι ℂ)) :
    let L := rankOneMatrix a a
    let R := rankOneMatrix b b
    let p := iteratedDirectional K (coordinateDeterminant : CoordinatePolynomial ι)
    directional (L + R) (directional (L + R) p) =
      directional L (directional R p) + directional L (directional R p) := by
  dsimp only
  have hL := lift_rankOne_square a a K
  have hR := lift_rankOne_square b b K
  change directional (rankOneMatrix a a) (directional (rankOneMatrix a a) _) = 0 at hL
  change directional (rankOneMatrix b b) (directional (rankOneMatrix b b) _) = 0 at hR
  simp only [directional_add_direction, directional_add, hL, hR, zero_add, add_zero]
  rw [directional_comm (rankOneMatrix b b) (rankOneMatrix a a)]

theorem lift_sum_cube (a b : ι → ℂ) (K : List (Matrix ι ι ℂ)) :
    let H := rankOneMatrix a a + rankOneMatrix b b
    let p := iteratedDirectional K (coordinateDeterminant : CoordinatePolynomial ι)
    directional H (directional H (directional H p)) = 0 := by
  dsimp only
  rw [lift_sum_square a b K]
  simp only [directional_add, directional_add_direction]
  have hL := lift_rankOne_square a a K
  have hR := lift_rankOne_square b b K
  change directional (rankOneMatrix a a) (directional (rankOneMatrix a a) _) = 0 at hL
  change directional (rankOneMatrix b b) (directional (rankOneMatrix b b) _) = 0 at hR
  rw [directional_comm (rankOneMatrix b b) (rankOneMatrix a a)]
  have hLL := congrArg (directional (rankOneMatrix b b)) hL
  rw [directional_comm (rankOneMatrix b b) (rankOneMatrix a a),
    directional_comm (rankOneMatrix b b) (rankOneMatrix a a)] at hLL
  simp [directional_zero_polynomial] at hLL
  simp [hLL, hR, directional_zero_polynomial]

/-- The elementary cubic-nilpotent translation identity used for each label. -/
theorem lift_quadratic_translation (P : Polynomial ℂ) (c : ℂ)
    (hP : P.derivative.derivative.derivative = 0) :
    P.eval (-c) + c * P.derivative.eval (-c) =
      P.eval 0 - (c ^ 2 / 2) * P.derivative.derivative.eval 0 := by
  let d := P.derivative.derivative.coeff 0
  have hd : P.derivative.derivative = Polynomial.C d := by
    exact Polynomial.eq_C_of_derivative_eq_zero hP
  let e := P.derivative.coeff 0
  have he : P.derivative = Polynomial.C e + Polynomial.C d * Polynomial.X := by
    have hzero : (P.derivative - (Polynomial.C e + Polynomial.C d * Polynomial.X)).derivative = 0 := by
      simp [hd]
    have hh := Polynomial.eq_C_of_derivative_eq_zero hzero
    have hcoeff : (P.derivative - (Polynomial.C e + Polynomial.C d * Polynomial.X)).coeff 0 = 0 := by
      simp [e]
    rw [hcoeff] at hh
    apply sub_eq_zero.mp
    simpa using hh
  let f := P.coeff 0
  have hf : P = Polynomial.C f + Polynomial.C e * Polynomial.X +
      Polynomial.C (d / 2) * Polynomial.X ^ 2 := by
    have hzero : (P - (Polynomial.C f + Polynomial.C e * Polynomial.X +
        Polynomial.C (d / 2) * Polynomial.X ^ 2)).derivative = 0 := by
      rw [map_sub]
      simp only [Polynomial.derivative_add, Polynomial.derivative_mul, Polynomial.derivative_C,
        Polynomial.derivative_X, Polynomial.derivative_pow, zero_mul, zero_add, mul_one]
      rw [he]
      have hc : Polynomial.C (d / 2) * Polynomial.C (2 : ℂ) = Polynomial.C d := by
        rw [← map_mul]
        congr 1
        ring
      rw [← hc]
      ring
    have hh := Polynomial.eq_C_of_derivative_eq_zero hzero
    have hcoeff : (P - (Polynomial.C f + Polynomial.C e * Polynomial.X +
        Polynomial.C (d / 2) * Polynomial.X ^ 2)).coeff 0 = 0 := by
      simp [f]
    rw [hcoeff] at hh
    apply sub_eq_zero.mp
    simpa using hh
  rw [hd, he, hf]
  simp only [Polynomial.eval_add, Polynomial.eval_mul, Polynomial.eval_C, Polynomial.eval_X,
    Polynomial.eval_pow]
  ring

/-- One physical translation cancels the first directional derivative and
leaves exactly the paired second derivative, also at singular matrices. -/
theorem lift_one_translation (a b : ι → ℂ) (K : List (Matrix ι ι ℂ))
    (A : Matrix ι ι ℂ) (c : ℂ) :
    let L := rankOneMatrix a a
    let R := rankOneMatrix b b
    let H := L + R
    let p := iteratedDirectional K (coordinateDeterminant : CoordinatePolynomial ι)
    coordinateEval (A - c • H) p + c * coordinateEval (A - c • H) (directional H p) =
      coordinateEval A p - c ^ 2 * coordinateEval A (directional L (directional R p)) := by
  dsimp only
  let H := rankOneMatrix a a + rankOneMatrix b b
  let p := iteratedDirectional K (coordinateDeterminant : CoordinatePolynomial ι)
  let P := coordinateLine A H p
  have hP : P.derivative.derivative.derivative = 0 := by
    dsimp only [P]
    rw [coordinateLine_derivative, coordinateLine_derivative, coordinateLine_derivative]
    change coordinateLine A H (directional H (directional H (directional H p))) = 0
    rw [lift_sum_cube a b K]
    exact map_zero _
  have h := lift_quadratic_translation P c hP
  dsimp only [P] at h
  rw [coordinateLine_derivative, coordinateLine_derivative] at h
  rw [coordinateLine_eval, coordinateLine_eval, coordinateLine_eval, coordinateLine_eval] at h
  simp only [zero_smul, add_zero, neg_smul, ← sub_eq_add_neg] at h
  rw [lift_sum_square a b K, map_add] at h
  linear_combination h

end
end AnisotropicBarriers

open scoped ComplexOrder
namespace AnisotropicBarriers
open AuxLiftCore
noncomputable section
variable {ι Λ : Type*} [Fintype ι] [DecidableEq ι] [Fintype Λ] [DecidableEq Λ]

theorem mixedLift (l r : Λ → ι → ℂ) (w : Λ → ℝ) (hw : ∀ i, 0 ≤ w i)
    (A : Matrix ι ι ℂ) :
    (∀ i, (liftDirection l r w i).PosSemidef) ∧
    coordinateEval (liftPoint A l r w) (liftPolynomial l r w) =
      coordinateEval A (pairPolynomial l r w) := by
  refine ⟨liftDirection_positive l r w, ?_⟩
  let c : Λ → ℂ := fun i => (Real.sqrt (w i) : ℂ)
  have hc (i : Λ) : c i * c i = (w i : ℂ) := by
    change (Real.sqrt (w i) : ℂ) * (Real.sqrt (w i) : ℂ) = (w i : ℂ)
    rw [← Complex.ofReal_mul, Real.mul_self_sqrt (hw i)]
  have hd (i : Λ) : liftDirection l r w i = lifted (physDir l r c) i := by
    rw [liftDirection_blocks]
    rfl
  have he := lift_det_eq l r w c hc A
  unfold liftPolynomial
  rw [show liftDirection l r w = lifted (physDir l r c) from funext hd]
  have hs : (∑ i, Real.sqrt (w i) • (rankOneMatrix (l i) (l i) +
      rankOneMatrix (r i) (r i))) = ∑ i, physDir l r c i :=
    Finset.sum_congr rfl (fun _ _ => rfl)
  rw [liftPoint, hs]
  simpa only [blockAt, Matrix.diagonal_one] using he

end
end AnisotropicBarriers

namespace AnisotropicBarriers
noncomputable section
open scoped BigOperators ComplexOrder

/-- Empty physical space still has determinant one, even with auxiliary labels. -/
theorem mixedLift_empty_physical {ι Λ : Type*} [Fintype ι] [DecidableEq ι]
    [IsEmpty ι] [Fintype Λ] [DecidableEq Λ]
    (l r : Λ → ι → ℂ) (w : Λ → ℝ) (hw : ∀ i, 0 ≤ w i)
    (A : Matrix ι ι ℂ) :
    coordinateEval (liftPoint A l r w) (liftPolynomial l r w) = 1 := by
  rw [(mixedLift l r w hw A).2]
  have hpoly (s : List Λ) : pairPolynomialOn s l r w = coordinateDeterminant := by
    induction s with
    | nil => rfl
    | cons i s ih =>
      have hl : l i = 0 := Subsingleton.elim _ _
      change pairStep (l i) (r i) (w i) (pairPolynomialOn s l r w) = _
      rw [hl, pairStep_zero_left, ih]
  rw [pairPolynomial, hpoly, coordinateDeterminant_eval, Matrix.det_isEmpty]

example :
    coordinateEval (liftPoint (1 : Matrix (Fin 1) (Fin 1) ℂ)
      (fun i : Fin 0 => Fin.elim0 i) (fun i : Fin 0 => Fin.elim0 i)
      (fun i : Fin 0 => Fin.elim0 i))
      (liftPolynomial (fun i : Fin 0 => Fin.elim0 i) (fun i : Fin 0 => Fin.elim0 i)
        (fun i : Fin 0 => Fin.elim0 i)) = 1 := by
  simpa using lift_empty_labels (1 : Matrix (Fin 1) (Fin 1) ℂ)
    (fun i : Fin 0 => Fin.elim0 i) (fun i : Fin 0 => Fin.elim0 i)
    (fun i : Fin 0 => Fin.elim0 i)

example :
    coordinateEval (liftPoint (0 : Matrix (Fin 0) (Fin 0) ℂ)
      (fun _ : Fin 2 => 0) (fun _ : Fin 2 => 0) (fun _ => 1))
      (liftPolynomial (fun _ : Fin 2 => 0) (fun _ : Fin 2 => 0) (fun _ => 1)) = 1 :=
  mixedLift_empty_physical _ _ _ (fun _ => by norm_num) _

/-- Two distinct labels may carry the same nonzero pair. -/
example :
    let l : Fin 2 → Fin 1 → ℂ := fun _ _ => 1
    let r : Fin 2 → Fin 1 → ℂ := fun _ _ => Complex.I
    let w : Fin 2 → ℝ := fun _ => 1
    l 0 = l 1 ∧ r 0 = r 1 ∧ l 0 ≠ 0 ∧
      (∀ i, (liftDirection l r w i).PosSemidef) ∧
      coordinateEval (liftPoint (0 : Matrix (Fin 1) (Fin 1) ℂ) l r w)
        (liftPolynomial l r w) =
      coordinateEval (0 : Matrix (Fin 1) (Fin 1) ℂ) (pairPolynomial l r w) := by
  dsimp only
  refine ⟨rfl, rfl, ?_, mixedLift _ _ _ (fun _ => by norm_num) _⟩
  intro h
  have hc := congrFun h 0
  norm_num at hc

/-- The result includes zero weights and nonzero, distinct pair members. -/
example :
    let l : Unit → Fin 1 → ℂ := fun _ _ => 1
    let r : Unit → Fin 1 → ℂ := fun _ _ => Complex.I
    let w : Unit → ℝ := fun _ => 0
    liftDirection l r w () = Matrix.fromBlocks 0 0 0 (Matrix.single () () 1) ∧
      coordinateEval (liftPoint (1 : Matrix (Fin 1) (Fin 1) ℂ) l r w)
        (liftPolynomial l r w) =
      coordinateEval (1 : Matrix (Fin 1) (Fin 1) ℂ) (pairPolynomial l r w) := by
  exact ⟨lift_zero_weight _ _ _, (mixedLift _ _ _ (fun _ => le_refl 0) _).2⟩

end
end AnisotropicBarriers
