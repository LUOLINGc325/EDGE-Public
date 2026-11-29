import MatrixDiscrepancySchurDerivativeOperatorInterface
import MatrixDiscrepancyIndependentRowBlockDeterminant
import MatrixDiscrepancyAdjugateDeterminantDerivative
import MatrixDiscrepancyRankOneAffineDeterminant

open Matrix
open scoped BigOperators

namespace AnisotropicBarriers

noncomputable section

variable {n Λ : Type*} [Fintype n] [DecidableEq n] [Fintype Λ]

/-- Apply the physical paired operators to an arbitrary polynomial. -/
def schurPhysicalApplyOn (D : SchurOperators n Λ) (labels : List Λ)
    (p : CoordinatePolynomial n) : CoordinatePolynomial n :=
  labels.foldr (fun i => pairStep (D.left i) (D.right i) (D.weight i)) p

/-- The actual physical polynomial q, not an independent symbol. -/
def schurPhysicalQ (D : SchurOperators n Λ) : CoordinatePolynomial n :=
  pairPolynomial D.left D.right D.weight

/-- Independent block entries are retained until the row and column are specialized. -/
def schurIndependentDeterminant : CoordinatePolynomial (Unit ⊕ n) :=
  coordinateDeterminant

/-- The independent-row/column determinant formula holds even at singular B. -/
theorem schurIndependentDeterminant_eval (a : ℂ) (y z : n → ℂ) (B : Matrix n n ℂ) :
    coordinateEval (independentBlock a y z B) (schurIndependentDeterminant : CoordinatePolynomial (Unit ⊕ n)) =
      a * B.det - y ⬝ᵥ B.adjugate *ᵥ z := by
  rw [schurIndependentDeterminant, coordinateDeterminant_eval, blockDeterminant]

/-- A physical partial derivative commutes with the exact paired step. -/
theorem schurPderiv_pairStep (l r : n → ℂ) (w : ℝ) (p : CoordinatePolynomial n) (ij : n × n) :
    MvPolynomial.pderiv ij (pairStep l r w p) = pairStep l r w (MvPolynomial.pderiv ij p) := by
  simp only [pairStep, map_sub, MvPolynomial.pderiv_C_mul, pderiv_directional_comm]

omit [Fintype Λ] in
/-- A physical partial derivative commutes with every finite paired product. -/
theorem schurPderiv_physicalApply (D : SchurOperators n Λ) (labels : List Λ)
    (p : CoordinatePolynomial n) (ij : n × n) :
    MvPolynomial.pderiv ij (schurPhysicalApplyOn D labels p) =
      schurPhysicalApplyOn D labels (MvPolynomial.pderiv ij p) := by
  induction labels with
  | nil => rfl
  | cons a as ih =>
    change MvPolynomial.pderiv ij (pairStep (D.left a) (D.right a) (D.weight a)
      (schurPhysicalApplyOn D as p)) = _
    rw [schurPderiv_pairStep, ih]
    rfl

omit [Fintype Λ] in
/-- Every physical direction commutes with the full physical paired product. -/
theorem schurDirectional_physicalApply (D : SchurOperators n Λ) (labels : List Λ)
    (p : CoordinatePolynomial n) (H : Matrix n n ℂ) :
    directional H (schurPhysicalApplyOn D labels p) =
      schurPhysicalApplyOn D labels (directional H p) := by
  induction labels with
  | nil => rfl
  | cons a as ih =>
    change directional H (pairStep (D.left a) (D.right a) (D.weight a)
      (schurPhysicalApplyOn D as p)) = _
    rw [directional_pairStep, ih]
    rfl

/-- The pure-B coefficient is exactly the gradient Q of the actual q. -/
theorem schurPhysicalGradient (D : SchurOperators n Λ) (B : Matrix n n ℂ) (a b : n) :
    matrixGradient B (schurPhysicalQ D) a b =
      coordinateEval B (schurPhysicalApplyOn D Finset.univ.toList
        (MvPolynomial.pderiv (b,a) coordinateDeterminant)) := by
  change coordinateEval B (MvPolynomial.pderiv (b,a)
    (schurPhysicalApplyOn D Finset.univ.toList coordinateDeterminant)) = _
  rw [schurPderiv_physicalApply]

/-- For zero physical paired operators, Q is exactly the classical adjugate,
including at singular B. -/
theorem schurPhysicalGradient_empty (D : SchurOperators n Λ) [IsEmpty Λ]
    (B : Matrix n n ℂ) : matrixGradient B (schurPhysicalQ D) = B.adjugate := by
  rw [schurPhysicalQ, pairPolynomial_no_labels, detGradient]

/-- The target translation with independent upper row y and lower column z.
Every physical derivative acts on the actual Q = ∇q before evaluating at B. -/
def schurIndependentTranslation (D : SchurOperators n Λ)
    (a : ℂ) (y z : n → ℂ) (B : Matrix n n ℂ) : ℂ :=
  let q := schurPhysicalQ D
  a * coordinateEval B q - coordinateEval B (D.C q) +
    Matrix.trace (matrixGradient B q * D.J) -
    (∑ i, ∑ j, y i * matrixGradient B q i j * z j) +
    (∑ i, ∑ j, y i * coordinateEval B
      (directional (D.M j) (MvPolynomial.pderiv (j,i) q))) +
    (∑ i, ∑ j, z j * coordinateEval B
      (directional ((D.M i)ᴴ) (MvPolynomial.pderiv (j,i) q))) -
    (∑ i, ∑ j, coordinateEval B
      (directional ((D.M i)ᴴ) (directional (D.M j) (MvPolynomial.pderiv (j,i) q))))

/-- Nonreal independent row and column remain meaningful at singular B. -/
theorem schurIndependent_nonreal_test (a : ℂ) :
    coordinateEval (independentBlock a (fun _ : Fin 1 => Complex.I)
      (fun _ : Fin 1 => (2 : ℂ)) (0 : Matrix (Fin 1) (Fin 1) ℂ))
        (schurIndependentDeterminant : CoordinatePolynomial (Unit ⊕ Fin 1)) = -2 * Complex.I := by
  rw [schurIndependentDeterminant, coordinateDeterminant_eval]
  exact blockDeterminant_singularWitness a

end
end AnisotropicBarriers

open scoped BigOperators
namespace AnisotropicBarriers.SchurCalc
noncomputable section
variable {V W : Type*} [AddCommGroup V] [Module ℂ V] [AddCommGroup W] [Module ℂ W]

/-- Truncation through order N of a constant-coefficient operator exponential. -/
def expN (T : Module.End ℂ V) (N : ℕ) : Module.End ℂ V :=
  ∑ k ∈ Finset.range (N+1), ((k.factorial : ℂ)⁻¹) • (T^k)

theorem expN_zero (T : Module.End ℂ V) (x : V) : expN T 0 x = x := by simp [expN]
theorem expN_succ (T : Module.End ℂ V) (N : ℕ) (x : V) :
    expN T (N+1) x = expN T N x + (((N+1).factorial : ℂ)⁻¹) • ((T^(N+1)) x) := by
  simp only [expN, Finset.sum_range_succ _ (N+1), LinearMap.add_apply, LinearMap.smul_apply]

theorem inv_fact_times (k : ℕ) :
    (((k+1).factorial : ℂ)⁻¹) * ((k+1:ℕ):ℂ) = (k.factorial : ℂ)⁻¹ := by
  rw [Nat.factorial_succ,Nat.cast_mul,_root_.mul_inv_rev, mul_assoc, inv_mul_cancel₀
    (Nat.cast_ne_zero.mpr (Nat.succ_ne_zero _)), mul_one]

theorem power_slide (T : Module.End ℂ W) (U : Module.End ℂ V) (F G : V →ₗ[ℂ] W)
    (x : V)
    (hf : ∀ k, T (F ((U^k) x)) = F ((U^(k+1)) x) + G ((U^k) x))
    (hg : ∀ k, T (G ((U^k) x)) = G ((U^(k+1)) x)) (k : ℕ) :
    (T^(k+1)) (F x) = F ((U^(k+1)) x) + ((k+1:ℕ):ℂ) • G ((U^k) x) := by
  induction k with
  | zero => simpa using hf 0
  | succ k ih =>
    rw [pow_succ', Module.End.mul_apply, ih, map_add, map_smul, hf, hg,
      Nat.cast_succ (k+1), add_smul, one_smul]
    abel

theorem exp_slide (T : Module.End ℂ W) (U : Module.End ℂ V) (F G : V →ₗ[ℂ] W)
    (x : V)
    (hf : ∀ k, T (F ((U^k) x)) = F ((U^(k+1)) x) + G ((U^k) x))
    (hg : ∀ k, T (G ((U^k) x)) = G ((U^(k+1)) x)) (N : ℕ) :
    expN T (N+1) (F x) = F (expN U (N+1) x) + G (expN U N x) := by
  induction N with
  | zero =>
    rw [expN_succ, expN_succ, expN_zero, expN_zero, map_add, map_smul,
      power_slide T U F G x hf hg 0]
    simp [add_assoc]
  | succ k ih =>
    rw [expN_succ T (k+1), expN_succ U (k+1), ih,
      power_slide T U F G x hf hg (k+1), expN_succ U k,
      map_add, map_add, map_smul, map_smul, smul_add, smul_smul, inv_fact_times]
    simp only [map_add, map_smul]
    abel

theorem pow_kill_above (T : Module.End ℂ V) (x : V) {j k : ℕ} (hjk : j ≤ k)
    (hj : (T^j) x = 0) : (T^k) x = 0 := by
  obtain ⟨l, rfl⟩ := Nat.exists_eq_add_of_le hjk
  rw [Nat.add_comm, pow_add, Module.End.mul_apply, hj, map_zero]

theorem commute_sum_list {I : Type*} (u : I → Module.End ℂ V)
    (hc : ∀ i j, Commute (u i) (u j)) (i : I) (s : List I) :
    Commute (u i) (s.map u).sum := by
  induction s with
  | nil => simp
  | cons a s ih => simpa using (hc i a).add_right ih

/-- Each repeated label annihilates x. The factorial series of the sum agrees
with the complete paired product on x. -/
theorem exp_product {I : Type*} (u : I → Module.End ℂ V) (x : V)
    (hc : ∀ i j, Commute (u i) (u j)) (hz : ∀ i, u i (u i x) = 0) (s : List I) :
    (((s.map u).sum)^(s.length+1)) x = 0 ∧
    ∀ N ≥ s.length, expN (s.map u).sum N x =
      s.foldr (fun i y => y + u i y) x := by
  induction s with
  | nil =>
    refine ⟨by simp, fun N _ => ?_⟩
    induction N with
    | zero => simp [expN_zero]
    | succ N ih => simpa [expN_succ] using ih
  | cons i s ih =>
    set T := (s.map u).sum
    let L := u i
    have hcomm : Commute L T := commute_sum_list u hc i s
    have hg (k : ℕ) : (L+T) (L ((T^k) x)) = L ((T^(k+1)) x) := by
      have hL (z : V) : L ((T^k) z) = (T^k) (L z) :=
        LinearMap.congr_fun (hcomm.pow_right k).eq z
      have hLT (z : V) : T (L z) = L (T z) := LinearMap.congr_fun hcomm.symm.eq z
      rw [LinearMap.add_apply, hL, hL, hz, map_zero, zero_add, ← hL, hLT, pow_succ', Module.End.mul_apply]
    have hf (k : ℕ) : (L+T) ((LinearMap.id : Module.End ℂ V) ((T^k) x)) =
        (LinearMap.id : Module.End ℂ V) ((T^(k+1)) x) + L ((T^k) x) := by
      simp [pow_succ', add_comm]
    have hpow := power_slide (L+T) T LinearMap.id L x hf hg (s.length+1)
    have hzero : (T^(s.length+1)) x = 0 := ih.1
    refine ⟨?_, ?_⟩
    · change ((L+T)^((s.length+1)+1)) x = 0
      simpa only [LinearMap.id_apply, pow_succ' T (s.length+1), Module.End.mul_apply, hzero,
        map_zero, smul_zero, add_zero] using hpow
    · intro N hN
      cases N with
      | zero => simp at hN
      | succ N =>
        have hn : s.length ≤ N := by simpa using hN
        change expN (L+T) (N+1) x = _
        have he := exp_slide (L+T) T LinearMap.id L x hf hg N
        simpa only [LinearMap.id_apply, ih.2 N hn, ih.2 (N+1) (by omega), List.foldr_cons] using he

end
end AnisotropicBarriers.SchurCalc

open scoped BigOperators
namespace AnisotropicBarriers.SchurCalc
noncomputable section
variable {V W : Type*} [AddCommGroup V] [Module ℂ V] [AddCommGroup W] [Module ℂ W]

theorem exp_intertwine (T : Module.End ℂ W) (U : Module.End ℂ V) (F : V →ₗ[ℂ] W)
    (hf : ∀ x, T (F x) = F (U x)) (N : ℕ) (x : V) : expN T N (F x) = F (expN U N x) := by
  have hp (k : ℕ) : (T^k) (F x) = F ((U^k) x) := by
    induction k with
    | zero => simp
    | succ k ih => rw [pow_succ',pow_succ' U,Module.End.mul_apply,Module.End.mul_apply,ih,hf]
  simp only [expN,LinearMap.sum_apply,LinearMap.smul_apply,map_sum,map_smul,hp]

variable {n Λ : Type*} [Fintype n]

def dir (H : Matrix n n ℂ) : Module.End ℂ (CoordinatePolynomial n) where
  toFun := directional H
  map_add' := directional_add H
  map_smul' := fun c p => by classical simp only [RingHom.id_apply,MvPolynomial.smul_eq_C_mul,directional_C_mul]

theorem dir_apply (H : Matrix n n ℂ) (p : CoordinatePolynomial n) : dir H p = directional H p := rfl

def op (l r : n → ℂ) (w : ℝ) : Module.End ℂ (CoordinatePolynomial n) :=
  (-(w:ℂ)) • (dir (rankOneMatrix l l) * dir (rankOneMatrix r r))

theorem dir_comm (H K : Matrix n n ℂ) : Commute (dir H) (dir K) :=
  LinearMap.ext (fun p => directional_comm H K p)

theorem op_dir_comm (l r : n → ℂ) (w : ℝ) (H : Matrix n n ℂ) : Commute (op l r w) (dir H) :=
  ((dir_comm _ _).mul_left (dir_comm _ _)).smul_left _

theorem op_comm (l r l' r' : n → ℂ) (w w' : ℝ) : Commute (op l r w) (op l' r' w') :=
  ((op_dir_comm _ _ _ _).mul_right (op_dir_comm _ _ _ _)).smul_right _

theorem step_op (l r : n → ℂ) (w : ℝ) (p : CoordinatePolynomial n) :
    p + (op l r w) p = pairStep l r w p := by
  simp [op,dir_apply,pairStep,MvPolynomial.smul_eq_C_mul,sub_eq_add_neg]

theorem repeated_paired_derivative [DecidableEq n] (l r : n → ℂ) (w : ℝ)
    (L : List (Matrix n n ℂ)) :
    op l r w (op l r w (iteratedDirectional L coordinateDeterminant)) = 0 := by
  let H := rankOneMatrix l l
  let K := rankOneMatrix r r
  let p := iteratedDirectional L coordinateDeterminant
  have hkill : directional H (directional K (directional H (directional K p))) = 0 := by
    rw [directional_comm K H (directional K p)]
    exact (rankOneAffine l l).2 (K :: K :: L)
  simp only [op,LinearMap.smul_apply,Module.End.mul_apply,map_smul,dir_apply]
  rw [hkill,smul_zero,smul_zero]

variable [Fintype Λ]

def gen (l r : Λ → n → ℂ) (w : Λ → ℝ) : Module.End ℂ (CoordinatePolynomial n) :=
  ∑ i, op (l i) (r i) (w i)

theorem gen_dir_comm (l r : Λ → n → ℂ) (w : Λ → ℝ) (H : Matrix n n ℂ) :
    Commute (gen l r w) (dir H) := Commute.sum_left _ _ _ (fun _ _ => op_dir_comm _ _ _ _)

theorem pair_exp [DecidableEq n] (l r : Λ → n → ℂ) (w : Λ → ℝ) (N : ℕ) (hN : Fintype.card Λ ≤ N) :
    expN (gen l r w) N coordinateDeterminant = pairPolynomial l r w := by
  let u (i : Λ) := op (l i) (r i) (w i)
  have hs (i : Λ) : u i (u i (coordinateDeterminant : CoordinatePolynomial n)) = 0 :=
    repeated_paired_derivative (l i) (r i) (w i) []
  have he := (exp_product u coordinateDeterminant (fun i j => op_comm ..) hs
    (Finset.univ : Finset Λ).toList).2 N (by simpa using hN)
  simpa [u,gen, Finset.sum_map_toList, step_op, pairPolynomial, pairPolynomialOn] using he

/-- First commutator of the quadratic generator with a coordinate multiplication. -/
def velocity (l r : Λ → n → ℂ) (w : Λ → ℝ) (ij : n × n) : Matrix n n ℂ :=
  ∑ i, (-(w i : ℂ)) •
    ((rankOneMatrix (l i) (l i) ij.1 ij.2) • rankOneMatrix (r i) (r i) +
     (rankOneMatrix (r i) (r i) ij.1 ij.2) • rankOneMatrix (l i) (l i))

theorem dir_sum {I : Type*} (s : Finset I) (f : I → Matrix n n ℂ) (p : CoordinatePolynomial n) :
    directional (∑ i ∈ s, f i) p = ∑ i ∈ s, directional (f i) p := by
  classical
  induction s using Finset.induction_on with
  | empty => simp [directional]
  | insert i s hi ih => simp [hi, directional_add_direction, ih]

theorem gen_X (l r : Λ → n → ℂ) (w : Λ → ℝ) (ij : n × n) (p : CoordinatePolynomial n) :
    gen l r w (MvPolynomial.X ij * p) =
      MvPolynomial.X ij * gen l r w p + dir (velocity l r w ij) p := by
  simp only [gen,LinearMap.sum_apply,dir_apply,velocity,dir_sum,Finset.mul_sum,← Finset.sum_add_distrib]
  apply Finset.sum_congr rfl
  intro i _
  simp only [op,LinearMap.smul_apply,Module.End.mul_apply,dir_apply,
    directional_mul,directional_X,directional_add,directional_C,zero_mul,zero_add,
    MvPolynomial.smul_eq_C_mul,directional_add_direction,directional_smul_direction]
  ring

theorem exp_X (l r : Λ → n → ℂ) (w : Λ → ℝ) (ij : n × n) (p : CoordinatePolynomial n) (N : ℕ) :
    expN (gen l r w) (N+1) (MvPolynomial.X ij * p) =
      MvPolynomial.X ij * expN (gen l r w) (N+1) p +
        directional (velocity l r w ij) (expN (gen l r w) N p) := by
  let T := gen l r w
  let K := dir (velocity l r w ij)
  apply exp_slide T T (LinearMap.mulLeft ℂ (MvPolynomial.X ij)) K p
  · intro k
    rw [pow_succ',Module.End.mul_apply]
    exact gen_X l r w ij _
  · intro k
    rw [pow_succ',Module.End.mul_apply]
    exact LinearMap.congr_fun (gen_dir_comm l r w (velocity l r w ij)).eq _

end
end AnisotropicBarriers.SchurCalc

open Matrix
open scoped BigOperators
namespace AnisotropicBarriers.SchurCalc
noncomputable section
variable {n Λ : Type*} [Fintype n] [DecidableEq n] [Fintype Λ]

abbrev FI (n : Type*) := Unit ⊕ n
abbrev P (n : Type*) := CoordinatePolynomial n
def ac : FI n × FI n := (Sum.inl (), Sum.inl ())
def yc (i : n) : FI n × FI n := (Sum.inl (), Sum.inr i)
def zc (i : n) : FI n × FI n := (Sum.inr i, Sum.inl ())
def embed : P n →ₐ[ℂ] P (FI n) :=
  MvPolynomial.rename (fun ij => (Sum.inr ij.1,Sum.inr ij.2))

omit [DecidableEq n] in
theorem dir_embed (H : Matrix (FI n) (FI n) ℂ) (p : P n) :
    directional H (embed p) = embed (directional (H.submatrix Sum.inr Sum.inr) p) := by
  induction p using MvPolynomial.induction_on with
  | C a => simp [embed,directional_C]
  | add p q hp hq => simp only [map_add,directional_add,hp,hq]
  | mul_X p i hp =>
    simp only [map_mul,directional_mul,hp,map_add]
    simp [embed,directional_X,Matrix.submatrix_apply]

abbrev GT (D : SchurOperators n Λ) := gen D.fullLeft D.fullRight D.weight
abbrev GP (D : SchurOperators n Λ) := gen D.left D.right D.weight
abbrev K (D : SchurOperators n Λ) := velocity D.fullLeft D.fullRight D.weight

omit [DecidableEq n] in
theorem gen_embed (D : SchurOperators n Λ) (p : P n) : GT D (embed p) = embed (GP D p) := by
  simp only [GT,GP,gen,op,LinearMap.sum_apply,LinearMap.smul_apply,Module.End.mul_apply,
    dir_apply,dir_embed,map_sum,map_smul]
  rfl

theorem exp_embed (D : SchurOperators n Λ) (N : ℕ) (p : P n) :
    expN (GT D) N (embed p) = embed (expN (GP D) N p) :=
  exp_intertwine _ _ embed.toLinearMap (gen_embed D) N p

theorem exp_phys_det (D : SchurOperators n Λ) (N : ℕ) (hN : Fintype.card Λ ≤ N) :
    expN (GT D) N (embed coordinateDeterminant) = embed (schurPhysicalQ D) := by
  rw [exp_embed, pair_exp _ _ _ _ hN]
  rfl

theorem gen_pd (D : SchurOperators n Λ) (ij : n × n) (p : P n) :
    GP D (MvPolynomial.pderiv ij p) = MvPolynomial.pderiv ij (GP D p) := by
  simp only [GP,gen,op,LinearMap.sum_apply,LinearMap.smul_apply,Module.End.mul_apply,
    dir_apply,map_sum,MvPolynomial.smul_eq_C_mul,MvPolynomial.pderiv_C_mul,pderiv_directional_comm]

theorem exp_phys_grad (D : SchurOperators n Λ) (N : ℕ) (hN : Fintype.card Λ ≤ N) (ij : n × n) :
    expN (GT D) N (embed (MvPolynomial.pderiv ij coordinateDeterminant)) =
      embed (MvPolynomial.pderiv ij (schurPhysicalQ D)) := by
  rw [exp_embed]
  apply congrArg embed
  have he := exp_intertwine (GP D) (GP D) (MvPolynomial.pderiv ij).toLinearMap (gen_pd D ij) N coordinateDeterminant
  rw [show expN (GP D) N coordinateDeterminant = schurPhysicalQ D from pair_exp _ _ _ _ hN] at he
  exact he

omit [DecidableEq n] in
theorem dir_neg (H : Matrix n n ℂ) (p : P n) : directional (-H) p = -directional H p := by
  simp [directional,Matrix.neg_apply,Finset.sum_neg_distrib]

theorem vel_z (D : SchurOperators n Λ) (j : n) :
    (K D (zc j)).submatrix Sum.inr Sum.inr = -(D.M j) := by
  ext a b
  simp [K,velocity,zc,SchurOperators.M,D.left_blocks,D.right_blocks,Matrix.submatrix_apply,
    Matrix.sum_apply,Matrix.smul_apply,Matrix.add_apply,Matrix.fromBlocks,← Finset.sum_neg_distrib]

omit [Fintype n] [DecidableEq n] in
theorem vel_y (D : SchurOperators n Λ) (i : n) :
    (K D (yc i)).submatrix Sum.inr Sum.inr = -(D.M i)ᴴ := by
  ext a b
  simp [K,velocity,yc,SchurOperators.M,Matrix.submatrix_apply,
    Matrix.sum_apply,Matrix.smul_apply,Matrix.add_apply,Matrix.conjTranspose_sum,
    Matrix.conjTranspose_smul,
    SchurOperators.leftRank,SchurOperators.rightRank,rankOneMatrix,Matrix.vecMulVec_apply,
    SchurOperators.fullLeft,SchurOperators.fullRight,SchurOperators.h,SchurOperators.k,
    ← Finset.sum_neg_distrib]
  apply Finset.sum_congr rfl
  intro u _
  ring

theorem vel_yz (D : SchurOperators n Λ) (i j : n) :
    K D (yc i) (zc j).1 (zc j).2 = -D.J j i := by
  simp [K, velocity, yc, zc,D.left_blocks,D.right_blocks, SchurOperators.J,
    Matrix.sum_apply,Matrix.smul_apply,Matrix.add_apply,Matrix.vecMulVec_apply,Pi.star_apply,
    Matrix.fromBlocks,← Finset.sum_neg_distrib]
  apply Finset.sum_congr rfl
  intro u _
  ring

theorem vel_a (D : SchurOperators n Λ) :
    (K D ac).submatrix Sum.inr Sum.inr =
      ∑ i, (-(D.weight i:ℂ)) • ((Complex.normSq (D.alpha i):ℂ) • D.rightRank i +
        (Complex.normSq (D.delta i):ℂ) • D.leftRank i) := by
  ext a b
  simp [K,velocity,ac,D.left_blocks,D.right_blocks,Matrix.submatrix_apply,Matrix.sum_apply,
    Matrix.smul_apply,Matrix.add_apply,Matrix.fromBlocks,add_comm]

theorem act_a (D : SchurOperators n Λ) (p : P n) :
    directional (K D ac) (embed p) = -embed (D.C p) := by
  rw [dir_embed,vel_a,dir_sum,← map_neg]
  apply congrArg embed
  simp only [SchurOperators.C, directional_smul_direction,directional_add_direction,
    Complex.ofReal_mul,map_mul,map_neg,neg_mul,← Finset.sum_neg_distrib]
  apply Finset.sum_congr rfl
  intro i _
  ring
omit [DecidableEq n] in
theorem act_y (D : SchurOperators n Λ) (i : n) (p : P n) :
    directional (K D (yc i)) (embed p) = -embed (directional (D.M i)ᴴ p) := by
  rw [dir_embed,vel_y,dir_neg,map_neg]
theorem act_z (D : SchurOperators n Λ) (j : n) (p : P n) :
    directional (K D (zc j)) (embed p) = -embed (directional (D.M j) p) := by
  rw [dir_embed,vel_z,dir_neg,map_neg]

end
end AnisotropicBarriers.SchurCalc

open Matrix
open scoped BigOperators
namespace AnisotropicBarriers.SchurCalc
noncomputable section
variable {n Λ : Type*} [Fintype n] [DecidableEq n] [Fintype Λ]

omit [Fintype n] [DecidableEq n] in
theorem eval_embed (a : ℂ) (y z : n → ℂ) (B : Matrix n n ℂ) (p : P n) :
    coordinateEval (independentBlock a y z B) (embed p) = coordinateEval B p := by
  simp only [coordinateEval,embed,MvPolynomial.eval_rename]
  rfl

omit [Fintype n] [DecidableEq n] in
theorem eval_a (a : ℂ) (y z : n → ℂ) (B : Matrix n n ℂ) :
    coordinateEval (independentBlock a y z B) (MvPolynomial.X ac) = a := by
  simp [coordinateEval, ac, independentBlock, Matrix.fromBlocks]
omit [Fintype n] [DecidableEq n] in
theorem eval_y (a : ℂ) (y z : n → ℂ) (B : Matrix n n ℂ) (i : n) :
    coordinateEval (independentBlock a y z B) (MvPolynomial.X (yc i)) = y i := by
  simp [coordinateEval,yc,independentBlock,Matrix.fromBlocks,Matrix.replicateRow]
omit [Fintype n] [DecidableEq n] in
theorem eval_z (a : ℂ) (y z : n → ℂ) (B : Matrix n n ℂ) (j : n) :
    coordinateEval (independentBlock a y z B) (MvPolynomial.X (zc j)) = z j := by
  simp [coordinateEval,zc,independentBlock,Matrix.fromBlocks,Matrix.replicateCol]

omit [Fintype n] [DecidableEq n] in
theorem block_poly_ext (p q : P (FI n)) (h : ∀ a y z (B : Matrix n n ℂ),
    coordinateEval (independentBlock a y z B) p = coordinateEval (independentBlock a y z B) q) :
    p = q := by
  apply MvPolynomial.funext
  intro v
  let a := v ac
  let y (i : n) := v (yc i)
  let z (j : n) := v (zc j)
  let B : Matrix n n ℂ := fun i j => v (Sum.inr i,Sum.inr j)
  have hh : (fun ij : FI n × FI n => independentBlock a y z B ij.1 ij.2) = v := by
    funext ⟨i,j⟩
    rcases i with ⟨⟩ | i <;> rcases j with ⟨⟩ | j <;> rfl
  simpa only [coordinateEval,hh] using h a y z B

def g (p : P n) (i j : n) : P n := MvPolynomial.pderiv (j,i) p

theorem det_poly :
    (coordinateDeterminant : P (FI n)) =
    MvPolynomial.X ac * embed coordinateDeterminant -
      ∑ i, ∑ j, MvPolynomial.X (yc i) * (MvPolynomial.X (zc j) * embed (g coordinateDeterminant i j)) := by
  apply block_poly_ext
  intro a y z B
  have hg (i j : n) : coordinateEval B (g coordinateDeterminant i j) = B.adjugate i j :=
    congrFun (congrFun (detGradient B) i) j
  simp only [coordinateDeterminant_eval,blockDeterminant,map_sub,map_mul,map_sum,
    eval_a,eval_y,eval_z,eval_embed,hg]
  simp only [dotProduct, Matrix.mulVec, Finset.mul_sum]
  congr 1
  apply Finset.sum_congr rfl
  intro i _
  apply Finset.sum_congr rfl
  intro j _
  ring

def term (D : SchurOperators n Λ) (p : P n) (i j : n) : P (FI n) :=
  MvPolynomial.X (yc i) * (MvPolynomial.X (zc j) * embed p) -
    MvPolynomial.X (yc i) * embed (directional (D.M j) p) -
    MvPolynomial.C (D.J j i) * embed p -
    MvPolynomial.X (zc j) * embed (directional (D.M i)ᴴ p) +
    embed (directional (D.M i)ᴴ (directional (D.M j) p))

set_option maxHeartbeats 800000 in
theorem exp_yz (D : SchurOperators n Λ) (i j : n) (m : ℕ) (hm : Fintype.card Λ ≤ m) :
    expN (GT D) (m+2) (MvPolynomial.X (yc i) * (MvPolynomial.X (zc j) *
      embed (g coordinateDeterminant i j))) = term D (g (schurPhysicalQ D) i j) i j := by
  let P0 := g (coordinateDeterminant : P n) i j
  let Q0 := g (schurPhysicalQ D) i j
  have he (k : ℕ) (hk : m ≤ k) : expN (GT D) k (embed P0) = embed Q0 :=
    exp_phys_grad D k (hm.trans hk) (j,i)
  have hz (k : ℕ) (hk : m ≤ k) :
      expN (GT D) (k+1) (MvPolynomial.X (zc j) * embed P0) =
        MvPolynomial.X (zc j) * embed Q0 - embed (directional (D.M j) Q0) := by
    rw [exp_X,he (k+1) (by omega),he k hk,act_z,sub_eq_add_neg]
  change expN (GT D) ((m+1)+1) (MvPolynomial.X (yc i) * (MvPolynomial.X (zc j) * embed P0)) =
    term D Q0 i j
  rw [exp_X,hz (m+1) (by omega),hz m le_rfl,directional_sub,directional_mul,directional_X]
  let U : Matrix (FI n) (FI n) ℂ := K D (yc i)
  have hentry : U (Sum.inr j) (Sum.inl ()) = -D.J j i := vel_yz D i j
  have hU (v : P n) : directional U (embed v) = -embed (directional (D.M i)ᴴ v) := act_y D i v
  change _ + (MvPolynomial.C (U (Sum.inr j) (Sum.inl ())) * embed Q0 +
    MvPolynomial.X (zc j) * directional U (embed Q0) - directional U (embed (directional (D.M j) Q0))) = _
  rw [hentry,hU Q0,hU (directional (D.M j) Q0),term,map_neg]
  ring

end
end AnisotropicBarriers.SchurCalc

namespace AnisotropicBarriers
open SchurCalc
noncomputable section
variable {n Λ : Type*} [Fintype n] [DecidableEq n] [Fintype Λ]

/-- The finite exponential of the actual negative paired generator on the determinant. -/
theorem pairedDeterminant_exponential {m : Type*} [Fintype m] [DecidableEq m]
    (l r : Λ → m → ℂ) (w : Λ → ℝ) (N : ℕ) (hN : Fintype.card Λ ≤ N) :
    pairPolynomial l r w = expN (gen l r w) N coordinateDeterminant :=
  (pair_exp l r w N hN).symm

/-- All row and column coordinates remain independent indeterminates. -/
def schurTranslatedPolynomial (D : SchurOperators n Λ) : P (FI n) :=
  MvPolynomial.X ac * embed (schurPhysicalQ D) - embed (D.C (schurPhysicalQ D)) -
    ∑ i, ∑ j, term D (g (schurPhysicalQ D) i j) i j

theorem schurPaired_polynomial (D : SchurOperators n Λ) :
    pairPolynomial D.fullLeft D.fullRight D.weight = schurTranslatedPolynomial D := by
  let m := Fintype.card Λ
  rw [pairedDeterminant_exponential _ _ _ (m+2) (by dsimp [m]; omega),det_poly,map_sub,map_sum]
  simp only [map_sum,exp_yz D _ _ m le_rfl]
  change expN (GT D) ((m+1)+1) (MvPolynomial.X ac * embed coordinateDeterminant) - _ = _
  rw [exp_X,exp_phys_det D _ (by dsimp [m]; omega),exp_phys_det D _ (by dsimp [m]; omega),act_a]
  simp only [schurTranslatedPolynomial,sub_eq_add_neg]

theorem schurTranslatedPolynomial_eval (D : SchurOperators n Λ) (a : ℂ)
    (y z : n → ℂ) (B : Matrix n n ℂ) :
    coordinateEval (independentBlock a y z B) (schurTranslatedPolynomial D) =
      schurIndependentTranslation D a y z B := by
  let q := schurPhysicalQ D
  have hg (i j : n) : coordinateEval B (g q i j) = matrixGradient B q i j := rfl
  simp only [schurTranslatedPolynomial,map_sub,map_sum,map_mul,eval_a,eval_embed,term,
    map_add,eval_y,eval_z]
  change _ = schurIndependentTranslation D a y z B
  simp only [schurIndependentTranslation,Matrix.trace,Matrix.diag,Matrix.mul_apply,
    Finset.sum_add_distrib,Finset.sum_sub_distrib]
  have hC (c : ℂ) :
      coordinateEval (independentBlock a y z B) (MvPolynomial.C c) = c := by simp [coordinateEval]
  simp only [hC]
  change a * coordinateEval B q - coordinateEval B (D.C q) -
    (((((∑ i, ∑ j, y i * (z j * coordinateEval B (g q i j))) -
      (∑ i, ∑ j, y i * coordinateEval B (directional (D.M j) (g q i j)))) -
      (∑ i, ∑ j, D.J j i * coordinateEval B (g q i j))) -
      (∑ i, ∑ j, z j * coordinateEval B (directional (D.M i)ᴴ (g q i j)))) +
      ∑ i, ∑ j, coordinateEval B (directional (D.M i)ᴴ (directional (D.M j) (g q i j)))) = _
  simp_rw [hg]
  simp only [← mul_assoc, mul_comm (D.J _ _),mul_right_comm (y _) (z _)]
  unfold q g
  abel

/-- Exact paired Schur translation at arbitrary complex and independent row and column. -/
theorem truncatedSchurTranslation (D : SchurOperators n Λ) (a : ℂ)
    (y z : n → ℂ) (B : Matrix n n ℂ) :
    coordinateEval (independentBlock a y z B) (pairPolynomial D.fullLeft D.fullRight D.weight) =
      schurIndependentTranslation D a y z B := by
  rw [schurPaired_polynomial, schurTranslatedPolynomial_eval]

theorem truncatedSchurTranslation_unitSplit {ι : Type*} [Fintype ι] [DecidableEq ι]
    {u : EuclideanSpace ℂ ι} (split : UnitSplit u) [DecidableEq split.Rest] (l r : Λ → ι → ℂ) (w : Λ → ℝ)
    (a : ℂ) (y z : split.Rest → ℂ) (B : Matrix split.Rest split.Rest ℂ) :
    let D := schurOperators split l r w
    coordinateEval (independentBlock a y z B) (pairPolynomial D.fullLeft D.fullRight D.weight) =
      schurIndependentTranslation D a y z B :=
  truncatedSchurTranslation _ a y z B

end
end AnisotropicBarriers


namespace AnisotropicBarriers
open SchurCalc
noncomputable section
private def translationExample : SchurOperators (Fin 3) (Fin 2) where
  alpha i := if i = 0 then 1 else 1 - Complex.I
  delta i := if i = 0 then Complex.I else 0
  left _ j := if j = 0 then 1 else 0
  right i j := if i = 0 then (if j = 1 then 1 else 0) else (if j = 2 then 1 else 0)
  weight _ := 1

/-- The two labels share their left vector. The upper-row direction is conjugated
and the mixed second translation of the physical 00 cofactor is nonzero. -/
example :
    translationExample.M 0 2 2 = 1 + Complex.I ∧
    (translationExample.M 0)ᴴ 2 2 = 1 - Complex.I ∧
    translationExample.J 1 0 = -Complex.I ∧
    directional (translationExample.M 0)ᴴ
      (directional (translationExample.M 0)
        (MvPolynomial.X (1,1) * MvPolynomial.X (2,2) -
         MvPolynomial.X (1,2) * MvPolynomial.X (2,1))) = 2 := by
  have done (H : Matrix (Fin 3) (Fin 3) ℂ) : directional H (1 : P (Fin 3)) = 0 := by
    simpa using directional_C H (1:ℂ)
  norm_num [done,translationExample,SchurOperators.M,SchurOperators.J,SchurOperators.h,SchurOperators.k,
    SchurOperators.leftRank,SchurOperators.rightRank,rankOneMatrix,Matrix.vecMulVec_apply,
    Pi.star_apply,Matrix.add_apply,Matrix.smul_apply,Matrix.sum_apply,Matrix.conjTranspose_apply,
    Fin.sum_univ_two,directional_sub,directional_add,directional_mul,directional_X,directional_C,
    Complex.star_def,Complex.conj_I]
  constructor <;> ring

end
end AnisotropicBarriers

namespace AnisotropicBarriers
open SchurCalc
noncomputable section

/-- A singular physical block with independently complex upper and lower
coordinates exercises the complete identity with the overlapping example. -/
example :
    let B : Matrix (Fin 3) (Fin 3) ℂ := !![1, Complex.I, 0; -Complex.I, 1, 0; 0, 0, 3]
    let y : Fin 3 → ℂ := ![1 + Complex.I, 2, Complex.I]
    let z : Fin 3 → ℂ := ![3 - Complex.I, -Complex.I, 2]
    B.det = 0 ∧
    coordinateEval (independentBlock (2 + Complex.I) y z B)
      (pairPolynomial translationExample.fullLeft translationExample.fullRight translationExample.weight) =
      schurIndependentTranslation translationExample (2 + Complex.I) y z B := by
  dsimp only
  constructor
  · norm_num [Matrix.det_fin_three, Complex.I_mul_I]
  · exact truncatedSchurTranslation translationExample _ _ _ _

end
end AnisotropicBarriers
