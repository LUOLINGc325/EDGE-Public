import MatrixDiscrepancyWordFockAndLeftCreation
import Mathlib.LinearAlgebra.Finsupp.LinearCombination
import Mathlib.Algebra.Polynomial.AlgebraMap



open scoped BigOperators
namespace AnisotropicBarriers
noncomputable section
local instance (α : Type*) : DecidableEq α := Classical.decEq α

/-- The genuine semicircular field associated to a labelled one-letter basis vector. -/
def fockSemiOperator {ι : Type*} (a : FockLetter ι) : fockModel ι →L[ℂ] fockModel ι :=
  fockCreation a + (fockCreation a).adjoint

/-- The normalized vacuum expectation on the actual word Hilbert space. -/
def fockVacuumExpectation {ι : Type*} (A : fockModel ι →L[ℂ] fockModel ι) : ℂ :=
  (A fockVacuum) []

theorem fockSemiOperator_adjoint {ι : Type*} (a : FockLetter ι) :
    (fockSemiOperator a).adjoint = fockSemiOperator a := by
  simp [fockSemiOperator, add_comm]

@[simp] theorem fockSemi_vacuum {ι : Type*} (a : FockLetter ι) :
    fockSemiOperator a fockVacuum = fockDelta [a] := by
  simp only [fockSemiOperator, ContinuousLinearMap.add_apply, fockAdjoint_vacuum, add_zero]
  exact fockCreation_delta a []

theorem fockSemi_firstMoment {ι : Type*} (a : FockLetter ι) :
    fockVacuumExpectation (fockSemiOperator a) = 0 := by
  simp [fockVacuumExpectation, fockDelta, lp.single_apply]

theorem fockSemi_secondMoment {ι : Type*} (a b : FockLetter ι) :
    fockVacuumExpectation ((fockSemiOperator a).comp (fockSemiOperator b)) =
      if a = b then 1 else 0 := by
  rw [fockVacuumExpectation, ContinuousLinearMap.comp_apply, fockSemi_vacuum]
  simp only [fockSemiOperator, ContinuousLinearMap.add_apply, fockCreation_delta,
    fockAdjoint_delta, lp.coeFn_add, Pi.add_apply]
  by_cases h : a = b <;> simp [h, fockDelta, lp.single_apply]


theorem fockSemi_delta {ι : Type*} (a b : FockLetter ι) (w : FockWord ι) :
    fockSemiOperator a (fockDelta (b :: w)) =
      fockDelta (a :: b :: w) + if a = b then fockDelta w else 0 := by
  simp [fockSemiOperator, fockAdjoint_delta]

/-- A repeated-letter fourth moment exhibits the two nested/noncrossing pairings. -/
theorem fockSemi_fourthMoment {ι : Type*} (a : FockLetter ι) :
    fockVacuumExpectation ((fockSemiOperator a).comp ((fockSemiOperator a).comp
      ((fockSemiOperator a).comp (fockSemiOperator a)))) = 2 := by
  rw [fockVacuumExpectation]
  simp only [ContinuousLinearMap.comp_apply, fockSemi_vacuum, fockSemi_delta, if_pos,
    map_add, lp.coeFn_add, Pi.add_apply]
  change fockDelta [a,a,a,a] [] + fockDelta [a,a] [] +
    (fockDelta [a,a] [] + fockDelta [] []) +
      (fockSemiOperator a (fockSemiOperator a fockVacuum)) [] = 2
  rw [fockSemi_vacuum, fockSemi_delta]
  norm_num [fockDelta, lp.single_apply]


variable {κ : Type*}

/-- The color-compatibility factor of a pair. -/
def fockColor (a b : κ) : ℕ := if a = b then 1 else 0

/-- Number of legal push/pop histories ending at the vacuum, from the indicated stack. -/
def fockStackCount : List κ → List κ → ℕ
  | [], [] => 1
  | [], _::_ => 0
  | a::w, [] => fockStackCount w [a]
  | a::w,b::t => fockStackCount w (a::b::t) + fockColor a b * fockStackCount w t

/-- Removing the designated bottom letter for the first time separates its interior from
the remaining word. The first stack u is protected from the suffix b::t before that return. -/
theorem fockFirstReturn (w u : List κ) (b : κ) (t : List κ) :
    fockStackCount w (u ++ b::t) = ∑ j : Fin w.length,
      fockColor w[j] b * fockStackCount (w.take j) u *
        fockStackCount (w.drop (j.val+1)) t := by
  induction w generalizing u with
  | nil => cases u <;> simp [fockStackCount]
  | cons a w ih =>
    simp only [List.length_cons]
    rw [Fin.sum_univ_succ]
    cases u with
    | nil =>
      simp only [List.nil_append,fockStackCount,Fin.val_zero,
        List.take_zero,List.drop_succ_cons,List.drop_zero,mul_one,Fin.val_succ,
        List.take_succ_cons]
      rw [show a :: b :: t = [a] ++ b::t from rfl, ih [a]]
      simp [add_comm]
    | cons c u =>
      simp only [List.cons_append,fockStackCount,Fin.val_zero,
        List.take_zero,Fin.val_succ,List.drop_succ_cons,List.drop_zero,
        List.take_succ_cons,mul_zero,zero_mul,zero_add]
      change fockStackCount w ((a::c::u) ++ b::t) + fockColor a c * fockStackCount w (u ++ b::t) = _
      rw [ih (a::c::u), ih u, Finset.mul_sum]
      rw [← Finset.sum_add_distrib]
      apply Finset.sum_congr rfl
      intro j _
      rw [show (a::w)[j.succ] = w[j] from rfl]
      ring

theorem fockVacuum_firstReturn (a : κ) (w : List κ) :
    fockStackCount (a::w) [] = ∑ j : Fin w.length, fockColor w[j] a *
      fockStackCount (w.take j) [] * fockStackCount (w.drop (j.val+1)) [] :=
  fockFirstReturn w [] a []

/-- The partner of position zero, the matching of its interior, and the matching
of its exterior. A mismatched color gives the empty type. -/
def FockPairingAt : ℕ → List κ → Type
  | 0, [] => Unit
  | 0, _::_ => Empty
  | _+1, [] => Unit
  | n+1, a::w => Σ j : Fin w.length, Fin (fockColor w[j] a) ×
      FockPairingAt n (w.take j) × FockPairingAt n (w.drop (j.val+1))

noncomputable instance fockPairingAt_fintype (n : ℕ) (w : List κ) : Fintype (FockPairingAt n w) := by
  induction n generalizing w with
  | zero => cases w <;> dsimp [FockPairingAt] <;> infer_instance
  | succ n ih =>
    cases w with
    | nil => exact inferInstanceAs (Fintype Unit)
    | cons a w =>
      letI (v : List κ) : Fintype (FockPairingAt n v) := ih v
      unfold FockPairingAt
      infer_instance

/-- Equal-label noncrossing perfect pairings, encoded by the unique partner of the
first remaining position and its disjoint inside and outside pairings. -/
abbrev FockNoncrossingPairing (w : List κ) := FockPairingAt w.length w

theorem fockPairingAt_card (n : ℕ) (w : List κ) (hlen : w.length ≤ n) :
    Fintype.card (FockPairingAt n w) = fockStackCount w [] := by
  induction n generalizing w with
  | zero =>
    have hw : w = [] := List.length_eq_zero_iff.mp (by omega)
    subst w
    exact Fintype.card_unit
  | succ n ih =>
    cases w with
    | nil => exact Fintype.card_unit
    | cons a w =>
      change Fintype.card (Σ j : Fin w.length, Fin (fockColor w[j] a) ×
        FockPairingAt n (w.take j) × FockPairingAt n (w.drop (j.val+1))) = _
      rw [Fintype.card_sigma, fockVacuum_firstReturn]
      apply Finset.sum_congr rfl
      intro j _
      have hw : w.length ≤ n := by simpa using hlen
      have h1 : (w.take j.val).length ≤ n := by simp; omega
      have h2 : (w.drop (j.val+1)).length ≤ n := by simp; omega
      simp [Fintype.card_prod,ih _ h1,ih _ h2,mul_assoc]

open scoped ComplexConjugate
variable {ι : Type*}

/-- The one-particle Hilbert space, including arbitrary square-summable superpositions. -/
abbrev fockOne (ι : Type*) := lp (fun _ : FockLetter ι => ℂ) 2

private theorem semiOrth : OrthogonalFamily ℂ (fun _ : FockLetter ι => fockModel ι) fockCreationIsometry :=
  fun _ _ h x y => fockCreation_orthogonal h x y

private def semiTensor (v : fockOne ι) (x : fockModel ι) :
    lp (fun _ : FockLetter ι => fockModel ι) 2 :=
  ⟨fun a => v a • x, by
    apply memℓp_gen
    have hv := (lp.memℓp v).summable (by norm_num : 0 < (2 : ENNReal).toReal)
    simpa [norm_smul, mul_pow] using hv.mul_right (‖x‖^2)⟩

private theorem semiTensor_inner (u v : fockOne ι) (x y : fockModel ι) :
    inner ℂ (semiTensor u x) (semiTensor v y) = inner ℂ u v * inner ℂ x y := by
  rw [lp.inner_eq_tsum,lp.inner_eq_tsum u v,← tsum_mul_right]
  congr 1
  funext a
  change inner ℂ (u a • x) (v a • y) = inner ℂ (u a) (v a) * inner ℂ x y
  rw [inner_smul_left,inner_smul_right]
  simp [RCLike.inner_apply]
  ring

private theorem semiTensor_norm (v : fockOne ι) (x : fockModel ι) :
    ‖semiTensor v x‖ = ‖v‖ * ‖x‖ := by
  have h := semiTensor_inner v v x x
  simp only [inner_self_eq_norm_sq_to_K] at h
  have e : ‖semiTensor v x‖^2 = ‖v‖^2 * ‖x‖^2 := by exact_mod_cast h
  exact (sq_eq_sq₀ (norm_nonneg _) (mul_nonneg (norm_nonneg v) (norm_nonneg x))).mp
    (by simpa [mul_pow] using e)

/-- Left creation by an arbitrary one-particle vector on the original Fock space. -/
def fockCreationVector (v : fockOne ι) : fockModel ι →L[ℂ] fockModel ι :=
  semiOrth.linearIsometry.toContinuousLinearMap.comp
    (({ toFun := semiTensor v
        map_add' := fun x y => by apply lp.ext; funext i; exact smul_add _ _ _
        map_smul' := fun c x => by apply lp.ext; funext i; exact smul_comm _ _ _ } :
      fockModel ι →ₗ[ℂ] lp (fun _ : FockLetter ι => fockModel ι) 2).mkContinuous ‖v‖
        (fun x => (semiTensor_norm v x).le))

theorem fockCreationVector_add (u v : fockOne ι) :
    fockCreationVector (u+v) = fockCreationVector u + fockCreationVector v := by
  ext x : 1
  change semiOrth.linearIsometry (semiTensor (u+v) x) =
    semiOrth.linearIsometry (semiTensor u x) + semiOrth.linearIsometry (semiTensor v x)
  rw [← map_add]
  apply congrArg
  apply lp.ext
  funext i
  exact add_smul _ _ _

theorem fockCreationVector_smul (c : ℂ) (u : fockOne ι) :
    fockCreationVector (c • u) = c • fockCreationVector u := by
  ext x : 1
  change semiOrth.linearIsometry (semiTensor (c • u) x) = c • semiOrth.linearIsometry (semiTensor u x)
  rw [← map_smul]
  apply congrArg
  apply lp.ext
  funext i
  exact mul_smul _ _ _

theorem fockCreationVector_basis (a : FockLetter ι) :
    fockCreationVector (lp.single 2 a 1) = fockCreation a := by
  ext x : 1
  have ht : semiTensor (lp.single 2 a 1) x = lp.single 2 a x := by
    apply lp.ext
    funext b
    change lp.single (E := fun _ : FockLetter ι => ℂ) 2 a (1:ℂ) b • x = lp.single (E := fun _ : FockLetter ι => fockModel ι) 2 a x b
    by_cases h : a=b <;> simp [lp.single_apply,h,eq_comm]
  change semiOrth.linearIsometry (semiTensor (lp.single 2 a 1) x) = fockCreationIsometry a x
  rw [ht, OrthogonalFamily.linearIsometry_apply_single]

theorem fockCreationVector_contraction (u v : fockOne ι) (x : fockModel ι) :
    (fockCreationVector u).adjoint (fockCreationVector v x) = (inner ℂ u v) • x := by
  apply ext_inner_left ℂ
  intro y
  rw [ContinuousLinearMap.adjoint_inner_right, inner_smul_right]
  change inner ℂ (semiOrth.linearIsometry (semiTensor u y)) (semiOrth.linearIsometry (semiTensor v x)) = _
  rw [semiOrth.linearIsometry.inner_map_map,semiTensor_inner]

theorem fockCreationVector_vacuum_coefficient (v : fockOne ι) (x : fockModel ι) :
    (fockCreationVector v x) [] = 0 := by
  let e := lp.evalCLM ℂ (fun _ : FockWord ι => ℂ) 2 []
  have hh := e.hasSum (semiOrth.hasSum_linearIsometry (semiTensor v x))
  have hz (a : FockLetter ι) : e (fockCreationIsometry a ((semiTensor v x) a)) = 0 :=
    fockCreation_vacuum_coefficient a _
  simp only [hz] at hh
  exact hh.unique hasSum_zero

theorem fockCreationVector_adjoint_vacuum (v : fockOne ι) :
    (fockCreationVector v).adjoint fockVacuum = 0 := by
  apply ext_inner_left ℂ
  intro x
  rw [ContinuousLinearMap.adjoint_inner_right,inner_zero_right]
  change inner ℂ (fockCreationVector v x) (lp.single 2 [] 1) = _
  simp [lp.inner_single_right, fockCreationVector_vacuum_coefficient]

variable {ι κ : Type*}

def fockSemiVector (v : fockOne ι) : fockModel ι →L[ℂ] fockModel ι :=
  fockCreationVector v + (fockCreationVector v).adjoint

theorem fockSemiVector_adjoint (v : fockOne ι) : (fockSemiVector v).adjoint = fockSemiVector v := by
  simp [fockSemiVector,add_comm]

def fockOperatorWord (S : κ → fockModel ι →L[ℂ] fockModel ι) :
    List κ → fockModel ι →L[ℂ] fockModel ι
  | [] => ContinuousLinearMap.id ℂ _
  | a::w => (S a).comp (fockOperatorWord S w)

def fockTensorWord (v : κ → fockOne ι) : List κ → fockModel ι
  | [] => fockVacuum
  | a::w => fockCreationVector (v a) (fockTensorWord v w)

theorem fockVac_inner (x : fockModel ι) : inner ℂ fockVacuum x = x [] := by
  simp [fockVacuum,fockDelta,lp.inner_single_left,RCLike.inner_apply]

theorem fockTensorWord_nilCoord (v : κ → fockOne ι) (s : List κ) :
    (fockTensorWord v s) [] = if s = [] then 1 else 0 := by
  cases s with
  | nil => simp [fockTensorWord,fockVacuum,fockDelta,lp.single_apply]
  | cons a t => exact fockCreationVector_vacuum_coefficient _ _

theorem fockSemiVector_empty (v : κ → fockOne ι) (a : κ) :
    fockSemiVector (v a) (fockTensorWord v []) = fockTensorWord v [a] := by
  simp [fockSemiVector,fockTensorWord,fockCreationVector_adjoint_vacuum]

theorem fockSemiVector_cons (v : κ → fockOne ι) (h : Orthonormal ℂ v) (a b : κ) (s : List κ) :
    fockSemiVector (v a) (fockTensorWord v (b::s)) = fockTensorWord v (a::b::s) +
      if a=b then fockTensorWord v s else 0 := by
  simp only [fockSemiVector,fockTensorWord,add_apply,
    fockCreationVector_contraction,orthonormal_iff_ite.mp h]
  split <;> simp

theorem fockStackAmplitude (v : κ → fockOne ι) (h : Orthonormal ℂ v) (w s : List κ) :
    inner ℂ (fockTensorWord v s) ((fockOperatorWord (fun a => fockSemiVector (v a)) w) fockVacuum) =
      (fockStackCount w s : ℂ) := by
  induction w generalizing s with
  | nil =>
    cases s with
    | nil =>
      simp only [fockTensorWord,fockOperatorWord,ContinuousLinearMap.id_apply,fockStackCount,
        Nat.cast_one,fockVac_inner]
      simp [fockVacuum,fockDelta,lp.single_apply]
    | cons a s =>
      simp only [fockTensorWord,fockOperatorWord,ContinuousLinearMap.id_apply,fockStackCount,Nat.cast_zero]
      rw [← ContinuousLinearMap.adjoint_inner_right,fockCreationVector_adjoint_vacuum,inner_zero_right]
  | cons a w ih =>
    let x := (fockOperatorWord (fun a => fockSemiVector (v a)) w) fockVacuum
    have H (t : List κ) : inner ℂ (fockTensorWord v t) x = (fockStackCount w t : ℂ) := ih t
    change inner ℂ _ (fockSemiVector (v a) x) = _
    rw [← ContinuousLinearMap.adjoint_inner_left,fockSemiVector_adjoint]
    cases s with
    | nil => rw [fockSemiVector_empty,H]; rfl
    | cons b s =>
      rw [fockSemiVector_cons v h,inner_add_left,H]
      by_cases he : a=b
      · simp only [ite_eq_left he,H,fockStackCount,fockColor,one_mul,Nat.cast_add]
      · simp only [ite_eq_right he,inner_zero_left,fockStackCount,fockColor,zero_mul,add_zero]

theorem fockOrthonormalWick (v : κ → fockOne ι) (h : Orthonormal ℂ v) (w : List κ) :
    fockVacuumExpectation (fockOperatorWord (fun a => fockSemiVector (v a)) w) =
      (Fintype.card (FockNoncrossingPairing w) : ℂ) := by
  rw [fockVacuumExpectation,← fockVac_inner, fockPairingAt_card _ _ (le_refl _)]
  exact fockStackAmplitude v h w []

theorem fockLetterVectors_orthonormal :
    Orthonormal ℂ (fun a : FockLetter ι => (lp.single 2 a 1 : fockOne ι)) := by
  rw [orthonormal_iff_ite]
  intro a b
  by_cases h : a=b <;> simp [lp.inner_single_left,lp.single_apply,h,RCLike.inner_apply]

theorem fockSemiVector_basis (a : FockLetter ι) :
    fockSemiVector (lp.single 2 a 1) = fockSemiOperator a := by
  simp [fockSemiVector,fockSemiOperator,fockCreationVector_basis]

open Polynomial
variable {ι κ : Type*}

/-- Vanishing vacuum expectations for all nonempty alternating products of centered
complex polynomials in the individual fields. -/
def FockJointlyFree (S : κ → fockModel ι →L[ℂ] fockModel ι) : Prop :=
  ∀ w : List (κ × ℂ[X]), w ≠ [] → w.IsChain (fun x y => x.1 ≠ y.1) →
    (∀ b ∈ w, fockVacuumExpectation (aeval (S b.1) b.2) = 0) →
    fockVacuumExpectation ((w.map (fun b => aeval (S b.1) b.2)).prod) = 0

private abbrev Coeffs := ℕ →₀ ℂ

private def ladder : Module.End ℂ Coeffs := Finsupp.linearCombination ℂ (fun k =>
  match k with
  | 0 => Finsupp.single 1 1
  | n+1 => Finsupp.single (n+2) 1 + Finsupp.single n 1)

private def ray (v : κ → fockOne ι) (a : κ) (s : List κ) : Coeffs →ₗ[ℂ] fockModel ι :=
  Finsupp.linearCombination ℂ (fun k => fockTensorWord v (List.replicate k a ++ s))

private theorem semi_tail (v : κ → fockOne ι) (hv : Orthonormal ℂ v) (a : κ) (s : List κ)
    (hs : s.head? ≠ some a) :
    fockSemiVector (v a) (fockTensorWord v s) = fockTensorWord v (a::s) := by
  cases s with
  | nil => exact fockSemiVector_empty v a
  | cons b s =>
    have hab : a ≠ b := by simpa [eq_comm] using hs
    rw [fockSemiVector_cons v hv,ite_eq_right hab,add_zero]

private theorem ray_ladder (v : κ → fockOne ι) (hv : Orthonormal ℂ v) (a : κ) (s : List κ)
    (hs : s.head? ≠ some a) (f : Coeffs) :
    fockSemiVector (v a) (ray v a s f) = ray v a s (ladder f) := by
  have e : (fockSemiVector (v a)).toLinearMap.comp (ray v a s) = (ray v a s).comp ladder := by
    apply Finsupp.lhom_ext
    intro k c
    cases k with
    | zero =>
      simp [LinearMap.comp_apply,ray,ladder,Finsupp.linearCombination_single,semi_tail v hv a s hs]
    | succ k =>
      simp [LinearMap.comp_apply,ray,ladder,Finsupp.linearCombination_single,List.replicate_succ,
        fockSemiVector_cons v hv,smul_add]
  exact LinearMap.congr_fun e f

private theorem polynomial_ray (v : κ → fockOne ι) (hv : Orthonormal ℂ v) (a : κ) (s : List κ)
    (hs : s.head? ≠ some a) (p : ℂ[X]) (f : Coeffs) :
    (aeval (fockSemiVector (v a)) p) (ray v a s f) = ray v a s ((aeval ladder p) f) := by
  have hpow (k : ℕ) : (fockSemiVector (v a)^k) (ray v a s f) = ray v a s ((ladder^k) f) := by
    induction k with
    | zero => simp
    | succ k ih =>
      rw [pow_succ',pow_succ' ladder,mul_apply_eq_comp,Module.End.mul_apply,ih,
        ray_ladder v hv a s hs]
  induction p using Polynomial.induction_on' with
  | add p q hp hq => simp [map_add,hp,hq]
  | monomial k z =>
    simp [Polynomial.aeval_monomial,Algebra.algebraMap_eq_smul_one,hpow]

private theorem ray_vacuum (v : κ → fockOne ι) (a : κ) (f : Coeffs) :
    (ray v a [] f) [] = f 0 := by
  induction f using Finsupp.induction_linear with
  | zero => simp
  | add f g hf hg => simp [map_add,hf,hg]
  | single k c =>
    cases k <;> simp [ray,Finsupp.linearCombination_single,lp.coeFn_smul,
      fockTensorWord_nilCoord,List.replicate_succ]

private def headSpan (v : κ → fockOne ι) (a : κ) : Submodule ℂ (fockModel ι) :=
  Submodule.span ℂ (Set.range (fun s => fockTensorWord v (a::s)))

private theorem ray_positive (v : κ → fockOne ι) (a : κ) (s : List κ) (f : Coeffs) (hf : f 0 = 0) :
    ray v a s f ∈ headSpan v a := by
  change (∑ k ∈ f.support, f k • fockTensorWord v (List.replicate k a ++ s)) ∈ _
  apply Submodule.sum_mem
  intro k hk
  apply Submodule.smul_mem
  cases k with
  | zero => exact False.elim ((Finsupp.mem_support_iff.mp hk) hf)
  | succ k =>
    apply Submodule.subset_span
    exact ⟨List.replicate k a ++ s, by simp [List.replicate_succ]⟩

private theorem centered_ray (v : κ → fockOne ι) (hv : Orthonormal ℂ v) (a : κ) (p : ℂ[X])
    (hp : fockVacuumExpectation (aeval (fockSemiVector (v a)) p) = 0)
    (s : List κ) (hs : s.head? ≠ some a) :
    (aeval (fockSemiVector (v a)) p) (fockTensorWord v s) ∈ headSpan v a := by
  let e : Coeffs := Finsupp.single 0 1
  let f := (aeval ladder p) e
  have hact (t : List κ) (ht : t.head? ≠ some a) :
      (aeval (fockSemiVector (v a)) p) (fockTensorWord v t) = ray v a t f := by
    have he : ray v a t e = fockTensorWord v t := by simp [e,ray,Finsupp.linearCombination_single]
    rw [← he,polynomial_ray v hv a t ht]
  have hz := hact [] (by simp)
  change ((aeval (fockSemiVector (v a)) p) (fockTensorWord v [])) [] = 0 at hp
  rw [hz,ray_vacuum] at hp
  rw [hact s hs]
  exact ray_positive v a s f hp

private theorem centered_span (v : κ → fockOne ι) (hv : Orthonormal ℂ v) {a b : κ} (hab : a ≠ b)
    (p : ℂ[X]) (hp : fockVacuumExpectation (aeval (fockSemiVector (v a)) p) = 0) :
    headSpan v b ≤ (headSpan v a).comap (aeval (fockSemiVector (v a)) p).toLinearMap := by
  apply Submodule.span_le.mpr
  rintro _ ⟨s,rfl⟩
  exact centered_ray v hv a p hp (b::s) (by simpa [eq_comm] using hab)

private theorem head_vacuum (v : κ → fockOne ι) (a : κ) {x : fockModel ι} (hx : x ∈ headSpan v a) :
    x [] = 0 := by
  let e := lp.evalCLM ℂ (fun _ : FockWord ι => ℂ) 2 []
  have hspan : headSpan v a ≤ LinearMap.ker e.toLinearMap := by
    apply Submodule.span_le.mpr
    rintro _ ⟨s,rfl⟩
    exact fockCreationVector_vacuum_coefficient (v a) (fockTensorWord v s)
  exact hspan hx

private theorem alternating_fold {I K E : Type*} (P : I → Prop) (color : I → K)
    (O : I → E → E) (x : E) (U : K → Set E)
    (start : ∀ b, P b → O b x ∈ U (color b))
    (step : ∀ b c, color b ≠ color c → P b → ∀ z ∈ U (color c), O b z ∈ U (color b))
    (t : List I) (b : I) (chain : (b::t).IsChain (fun c d => color c ≠ color d))
    (hc : ∀ c ∈ b::t, P c) : (b::t).foldr O x ∈ U (color b) := by
  induction t generalizing b with
  | nil => exact start b (hc b (by simp))
  | cons c t ih =>
    obtain ⟨hbc,hchain⟩ := List.isChain_cons_cons.mp chain
    exact step b c hbc (hc b (by simp)) _ (ih c hchain (fun d hd => hc d (List.mem_cons_of_mem b hd)))

private theorem fockWord_prod_apply {I : Type*} (O : I → fockModel ι →L[ℂ] fockModel ι)
    (w : List I) (x : fockModel ι) : ((w.map O).prod) x = w.foldr (fun a y => O a y) x := by
  induction w with
  | nil => rfl
  | cons a w ih =>
    simp only [List.map_cons,List.prod_cons,mul_apply_eq_comp,List.foldr_cons,ih]

theorem fockOrthonormalFree (v : κ → fockOne ι) (hv : Orthonormal ℂ v) :
    FockJointlyFree (fun a => fockSemiVector (v a)) := by
  let O (b : κ × ℂ[X]) : fockModel ι →L[ℂ] fockModel ι := aeval (fockSemiVector (v b.1)) b.2
  let P (b : κ × ℂ[X]) := fockVacuumExpectation (O b) = 0
  let U (a : κ) : Set (fockModel ι) := headSpan v a
  have start (b : κ × ℂ[X]) (hb : P b) : O b fockVacuum ∈ U b.1 :=
    centered_ray v hv b.1 b.2 hb [] (by simp)
  have step (b c : κ × ℂ[X]) (hd : b.1 ≠ c.1) (hb : P b)
      (x : fockModel ι) (hx : x ∈ U c.1) : O b x ∈ U b.1 :=
    centered_span v hv hd b.2 hb hx
  intro w hw ht hc
  cases w with
  | nil => exact (hw rfl).elim
  | cons b t =>
    change ((((b::t).map O).prod) fockVacuum) [] = 0
    rw [fockWord_prod_apply]
    apply head_vacuum v b.1
    exact alternating_fold P Prod.fst (fun c y => O c y) fockVacuum U start step t b ht hc

variable {ι κ : Type*}

/-- The variance-one joint semicircular law in the vacuum state, together with the
alternating-centered-polynomial definition of freeness. -/
def FockSemicircularFamily (S : κ → fockModel ι →L[ℂ] fockModel ι) : Prop :=
  (∀ a, (S a).adjoint = S a) ∧
  (∀ w : List κ, fockVacuumExpectation (fockOperatorWord S w) =
    (Fintype.card (FockNoncrossingPairing w) : ℂ)) ∧ FockJointlyFree S

theorem fockSemi_orthonormal (v : κ → fockOne ι) (hv : Orthonormal ℂ v) :
    FockSemicircularFamily (fun a => fockSemiVector (v a)) :=
  ⟨fun a => fockSemiVector_adjoint (v a),fockOrthonormalWick v hv,fockOrthonormalFree v hv⟩

/-- The actual fields on all Fock words form a variance-one free semicircular family. -/
theorem fockSemi (ι : Type*) : FockSemicircularFamily (fockSemiOperator (ι := ι)) := by
  simpa only [fockSemiVector_basis] using
    fockSemi_orthonormal (fun a : FockLetter ι => (lp.single 2 a 1 : fockOne ι))
      fockLetterVectors_orthonormal

/-- Real orthonormal changes are realized inside complex one-particle space. -/
def fockComplexify (v : lp (fun _ : FockLetter ι => ℝ) 2) : fockOne ι :=
  ⟨fun a => (v a : ℂ), by
    apply memℓp_gen
    simpa using (lp.memℓp v).summable (by norm_num : 0 < (2:ENNReal).toReal)⟩

theorem fockComplexify_inner (u v : lp (fun _ : FockLetter ι => ℝ) 2) :
    inner ℂ (fockComplexify u) (fockComplexify v) = (inner ℝ u v : ℂ) := by
  rw [lp.inner_eq_tsum,lp.inner_eq_tsum,Complex.ofReal_tsum]
  congr 1
  funext a
  change inner ℂ ((u a : ℝ):ℂ) ((v a : ℝ):ℂ) = (inner ℝ (u a) (v a) : ℂ)
  simp [RCLike.inner_apply]

theorem fockSemi_real_orthonormal (v : κ → lp (fun _ : FockLetter ι => ℝ) 2)
    (hv : Orthonormal ℝ v) : FockSemicircularFamily (fun a => fockSemiVector (fockComplexify (v a))) := by
  apply fockSemi_orthonormal (fun a => fockComplexify (v a))
  rw [orthonormal_iff_ite]
  intro a b
  rw [fockComplexify_inner,orthonormal_iff_ite.mp hv]
  split <;> simp

@[simp] theorem fockVacuumExpectation_one :
    fockVacuumExpectation (1 : fockModel ι →L[ℂ] fockModel ι) = 1 := by
  simp [fockVacuumExpectation,fockVacuum,fockDelta,lp.single_apply]

theorem fockDistinctCenteredCovariance (a b : FockLetter ι) (hab : a ≠ b) :
    fockVacuumExpectation ((fockSemiOperator a - fockVacuumExpectation (fockSemiOperator a) • 1) *
      (fockSemiOperator b - fockVacuumExpectation (fockSemiOperator b) • 1)) = 0 := by
  have hz : (0 : ℂ) • (1 : fockModel ι →L[ℂ] fockModel ι) = 0 := by
    ext x : 1
    simp
  rw [fockSemi_firstMoment,fockSemi_firstMoment,hz,sub_zero,sub_zero]
  change fockVacuumExpectation ((fockSemiOperator a).comp (fockSemiOperator b)) = 0
  simp only [fockSemi_secondMoment, ite_eq_right hab]

theorem fockWick_crossing_example (a b : FockLetter ι) (h : a ≠ b) :
    fockVacuumExpectation (fockOperatorWord fockSemiOperator [a,b,a,b]) = 0 ∧
    fockVacuumExpectation (fockOperatorWord fockSemiOperator [a,b,b,a]) = 1 ∧
    fockVacuumExpectation (fockOperatorWord fockSemiOperator [a,a,a,a,a,a]) = 5 := by
  simp only [(fockSemi ι).2.1, fockPairingAt_card _ _ (le_refl _)]
  norm_num [fockStackCount,fockColor,h,Ne.symm h]

/-- Two distinct actual one-letter basis vectors witness the mixed and repeated moments. -/
theorem fockSemi_twoLetter_witness : ∃ a b : FockLetter Unit, a ≠ b ∧
    fockVacuumExpectation (fockOperatorWord fockSemiOperator [a,b,a,b]) = 0 ∧
    fockVacuumExpectation (fockOperatorWord fockSemiOperator [a,b,b,a]) = 1 ∧
    fockVacuumExpectation (fockOperatorWord fockSemiOperator [a,a,a,a,a,a]) = 5 := by
  let a : FockLetter Unit := ((),0)
  let b : FockLetter Unit := ((),1)
  have h : a ≠ b := fun e => (by norm_num : (0 : Fin 2) ≠ 1) (congrArg Prod.snd e)
  exact ⟨a,b,h,fockWick_crossing_example a b h⟩

end
end AnisotropicBarriers
