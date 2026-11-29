import MatrixDiscrepancyConePreservingHyperplaneRestriction
import MatrixDiscrepancyContinuityOfLargestRealRoot
import Mathlib.Topology.Order.IntermediateValue
import Mathlib.RingTheory.Nilpotent.Basic

open Matrix Polynomial Filter
open scoped BigOperators Topology ComplexOrder MatrixOrder

namespace AnisotropicBarriers

noncomputable section

/-- In a connected family of split lines with a nonzero constant coefficient, no root
can cross zero. The lines need not have a constant leading coefficient. -/
private theorem rankSplit_negativeRoots {I : Type*} [TopologicalSpace I] [PreconnectedSpace I]
    (p : I → Polynomial ℝ) (d : ℕ) (hd : 0 < d)
    (hdeg : ∀ t, (p t).natDegree = d)
    (hlead : ∀ t, 0 < (p t).leadingCoeff) (hsplit : ∀ t, (p t).Splits)
    (hc : ∀ k, Continuous (fun t => (p t).coeff k))
    (hzero : ∀ t, (p t).coeff 0 ≠ 0)
    (t₀ : I) (h₀ : ∀ x : ℝ, (p t₀).IsRoot x → x < 0) :
    ∀ t x, (p t).IsRoot x → x < 0 := by
  let l (t : I) := (p t).leadingCoeff
  let q (t : I) := Polynomial.C (l t)⁻¹ * p t
  have hl : Continuous l := by simpa only [l, leadingCoeff, hdeg] using hc d
  have hdq (t : I) : (q t).natDegree = d := by
    unfold q
    rw [natDegree_C_mul (inv_ne_zero (hlead t).ne'), hdeg]
  have hmon (t : I) : (q t).Monic := by
    change (q t).coeff (q t).natDegree = 1
    rw [hdq, show (q t).coeff d = (l t)⁻¹ * (p t).coeff d from
      coeff_C_mul _, ← hdeg t, coeff_natDegree, inv_mul_cancel₀ (hlead t).ne']
  have hsq (t : I) : (q t).Splits := (hsplit t).C_mul _
  have hcq (k : ℕ) : Continuous (fun t => (q t).coeff k) := by
    have hi : Continuous (fun t => (l t)⁻¹) := hl.inv₀ (fun t => (hlead t).ne')
    simp only [q, coeff_C_mul]
    exact hi.mul (hc k)
  have hroots (t : I) (x : ℝ) : (q t).IsRoot x ↔ (p t).IsRoot x := by
    have hn : l t ≠ 0 := (hlead t).ne'
    simp only [q, IsRoot, eval_mul, eval_C, mul_eq_zero, inv_eq_zero, hn, false_or]
  let r (t : I) := largestRealRoot (q t)
  have hspec (t : I) : (q t).IsRoot (r t) ∧ ∀ x, (q t).IsRoot x → x ≤ r t :=
    largestRealRoot_spec (hmon t) (hsq t) (hdq t ▸ hd)
  have hr : Continuous r := by
    apply continuous_iff_continuousAt.mpr
    intro t
    exact (rootOrderContinuity hd hmon (hmon t) hdq (hdq t) hsq
      (fun k => (hcq k).continuousAt)).2
  have hn (t : I) : r t ≠ 0 := by
    intro hz
    have hp0 := (hroots t (r t)).mp (hspec t).1
    rw [hz, IsRoot, ← coeff_zero_eq_eval_zero] at hp0
    exact hzero t hp0
  have hneg : r t₀ < 0 := h₀ _ ((hroots _ _).mp (hspec _).1)
  have himage : IsPreconnected (r '' (Set.univ : Set I)) :=
    isPreconnected_univ.image r hr.continuousOn
  intro t x hx
  have ht : r t < 0 := by
    by_contra! ht
    have hz : (0 : ℝ) ∈ r '' (Set.univ : Set I) :=
      himage.ordConnected.out ⟨t₀,Set.mem_univ _,rfl⟩ ⟨t,Set.mem_univ _,rfl⟩ ⟨hneg.le,ht⟩
    obtain ⟨s,_,hs⟩ := hz
    exact hn s hs
  exact ((hspec t).2 x ((hroots t x).mpr hx)).trans_lt ht

/-- Move a Hermitian form along a fixed Hermitian direction with a real parameter. -/
def liRankSplitMove {d : ℕ} (A K : matrixModel (Fin d)) (t : ℝ) :
    matrixModel (Fin d) :=
  ⟨A.val + (t : ℂ) • K.val,
    A.property.add (K.property.smul (by simp [IsSelfAdjoint]))⟩

private theorem rankSplit_move_zero {d : ℕ} (A K : matrixModel (Fin d)) :
    liRankSplitMove A K 0 = A := by
  apply Subtype.ext
  simp [liRankSplitMove]

private theorem rankSplit_form_move {d : ℕ} (A K : matrixModel (Fin d)) (t : ℝ) :
    matrixForm (liRankSplitMove A K t).val = matrixForm A.val + (t:ℂ) • matrixForm K.val := by
  exact (matrixForm_add A.val _).trans (by rw [matrixForm_smul])

private theorem rankSplit_power {d : ℕ} (A K : FormAlgebra d)
    (hc : Commute A K) (hK : K * K = 0) (c : ℂ) (n : ℕ) :
    (A + c • K) ^ (n+1) = A ^ (n+1) + (((n+1 : ℕ):ℂ) * c) • (A ^ n * K) := by
  induction n with
  | zero => simp
  | succ n ih =>
    have hKA : A ^ n * K * A = A ^ (n+1) * K := by
      rw [mul_assoc, ← hc.eq, ← mul_assoc, pow_succ]
    have hKK : A ^ n * K * K = 0 := by rw [mul_assoc, hK, mul_zero]
    rw [show n+1+1 = (n+1)+1 by omega, pow_succ (A + c • K), ih,
      add_mul, mul_add (A ^ (n+1)), mul_add (_ • _), mul_smul_comm, smul_mul_assoc,
      hKA, mul_smul_comm, smul_mul_assoc, hKK, smul_zero, smul_zero, add_zero,
      ← pow_succ]
    push_cast
    module

private theorem rankSplit_affine_step {d : ℕ}
    (Θ Δ B K : FormAlgebra d) (hΔ : Δ * K = 0)
    (t a : ℂ) :
    (Θ + t • Δ) * (B + (t*a) • K) =
      Θ * B + t • (Δ * B + a • (Θ * K)) := by
  simp only [add_mul, mul_add, smul_mul_assoc, mul_smul_comm, hΔ, smul_zero, add_zero,
    smul_add, smul_smul]
  abel

private theorem rankSplit_tangent_step {d : ℕ} (Θ Δ B K : FormAlgebra d)
    (hc : Commute B K) (hΔ : Δ * K = 0) (hK : K * K = 0) (a : ℂ) :
    (Δ * B + a • (Θ * K)) * K = 0 := by
  rw [add_mul, mul_assoc Δ, hc.eq, ← mul_assoc Δ, hΔ, zero_mul,
    smul_mul_assoc, mul_assoc Θ, hK, mul_zero, smul_zero, add_zero]

private theorem rankSplit_wedgeValue_affine {d : ℕ} (Θ Δ : FormAlgebra d)
    (A K : Matrix (Fin d) (Fin d) ℂ) (hΔ : Δ * matrixForm K = 0)
    (hK : matrixForm K * matrixForm K = 0) (n : ℕ) (t a : ℂ) :
    wedgeValue (Θ + t • Δ) (n+1) (A + (t*a) • K) =
      wedgeValue Θ (n+1) A +
        t * (wedgeValue Δ (n+1) A + a * wedgeValue (Θ * matrixForm K) n A) := by
  let B := matrixForm A
  let Q := matrixForm K
  have hc : Commute (B^n) Q := (matrixForms_commute A K).pow_left n
  have hθ : Θ * (B^n * Q) = (Θ * Q) * B^n := by rw [hc.eq, ← mul_assoc]
  have hz : Δ * (B^n * Q) = 0 := by rw [hc.eq, ← mul_assoc, hΔ, zero_mul]
  have hprod : (Θ + t • Δ) * (B + (t*a) • Q)^(n+1) =
      Θ * B^(n+1) + t • (Δ * B^(n+1)) +
        (((n+1:ℕ):ℂ) * (t*a)) • ((Θ * Q) * B^n) := by
    rw [rankSplit_power B Q (matrixForms_commute A K) hK]
    simp only [add_mul, mul_add, smul_mul_assoc, mul_smul_comm, hθ, hz, smul_zero, add_zero]
  have hB : matrixForm (A+(t*a) • K) = B + (t*a) • Q := by
    rw [matrixForm_add, matrixForm_smul]
  simp only [wedgeValue, hB, ← show matrixForm A = B from rfl,
    ← show matrixForm K = Q from rfl]
  change formTopCoefficient d ((Θ + t • Δ) * (B + (t*a) • Q)^(n+1)) / _ =
    formTopCoefficient d (Θ * B^(n+1)) / _ +
      t * (formTopCoefficient d (Δ * B^(n+1)) / _ +
        a * (formTopCoefficient d ((Θ * Q) * B^n) / _))
  rw [hprod]
  simp only [map_add, map_smul, smul_eq_mul, Nat.factorial_succ, Nat.cast_mul]
  have h₁ : (((n+1:ℕ):ℂ)) ≠ 0 := Nat.cast_ne_zero.mpr (Nat.succ_ne_zero n)
  have h₂ : ((n.factorial : ℕ) : ℂ) ≠ 0 := Nat.cast_ne_zero.mpr (Nat.factorial_ne_zero n)
  field_simp [h₁,h₂]
  ring

private theorem rankSplit_wedgeLine_affine {d : ℕ} (Θ Δ : FormAlgebra d)
    (A E K : Matrix (Fin d) (Fin d) ℂ) (hΔ : Δ * matrixForm K = 0)
    (hK : matrixForm K * matrixForm K = 0) (n : ℕ) (t a : ℂ) :
    liWedgeLine (Θ + t • Δ) (n+1) (A + (t*a) • K) E =
      liWedgeLine Θ (n+1) A E + Polynomial.C t *
        (liWedgeLine Δ (n+1) A E + Polynomial.C a * liWedgeLine (Θ * matrixForm K) n A E) := by
  apply Polynomial.funext
  intro z
  simp only [Polynomial.eval_add, Polynomial.eval_mul, Polynomial.eval_C, liWedgeLine_eval]
  rw [add_right_comm A]
  exact rankSplit_wedgeValue_affine Θ Δ _ K hΔ hK n t a

private theorem rankSplit_strict_family {d : ℕ} (E B K : matrixModel (Fin d))
    (T : Set.Icc (-1 : ℝ) 1 → List (matrixModel (Fin d)))
    (n : ℕ) (hlen : ∀ t, (T t).length + (n+1) = d)
    (Θ Δ : FormAlgebra d)
    (hΘ : ∀ t, wedgePrefix ((T t).map Subtype.val) = Θ + ((t.val : ℝ) : ℂ) • Δ)
    (hΔ : Δ * matrixForm K.val = 0)
    (hK : matrixForm K.val * matrixForm K.val = 0)
    (hCone : ∀ t, ∃ C : coneModel (Fin d), C.polynomial = liPrefixPolynomial (T t) ∧
      C.degree = n+1 ∧ C.direction = E)
    (hB : B ∈ liPrefixCone E (T ⟨0,by constructor <;> norm_num⟩))
    (hg : 0 < (wedgeValue (Θ * matrixForm K.val) n B.val).re) :
    ∃ a : ℝ, ∀ t, liRankSplitMove B K (t.val*a) ∈ liPrefixCone E (T t) := by
  let I := Set.Icc (-1 : ℝ) 1
  let t₀ : I := ⟨0,by constructor <;> norm_num⟩
  let a := -(wedgeValue Δ (n+1) B.val).re / (wedgeValue (Θ * matrixForm K.val) n B.val).re
  let M (t : I) := liRankSplitMove B K (t.val*a)
  let P (t : I) := realCoordinateLine (liPrefixPolynomial (T t)) (M t) E
  let q := liWedgeLine Θ (n+1) B.val E
  let q' := liWedgeLine Δ (n+1) B.val E +
    Polynomial.C (a : ℂ) * liWedgeLine (Θ * matrixForm K.val) n B.val E
  have hP (t : I) (j : ℕ) : (P t).coeff j = (q.coeff j).re + t.val * (q'.coeff j).re := by
    change (realCoordinateLine _ _ _).coeff j = _
    rw [realCoordinateLine_coeff, liPrefixLine_eq_wedge _ (by have := hlen t; omega),
      show d-(T t).length = n+1 by have := hlen t; omega, hΘ]
    have hh := rankSplit_wedgeLine_affine Θ Δ B.val E.val K.val hΔ hK n (t.val : ℂ) (a : ℂ)
    change ((liWedgeLine (Θ + (t.val:ℂ) • Δ) (n+1)
      (B.val + ((t.val*a : ℝ) : ℂ) • K.val) E.val).coeff j).re = _
    rw [Complex.ofReal_mul, hh, Polynomial.coeff_add, Polynomial.coeff_C_mul, Complex.add_re,
      Complex.mul_re]
    simp only [q,q',Complex.ofReal_re, Complex.ofReal_im, zero_mul, sub_zero]
  have hc (j : ℕ) : Continuous (fun t : I => (P t).coeff j) := by
    simp_rw [hP]
    exact continuous_const.add (continuous_subtype_val.mul continuous_const)
  have hconst : (q'.coeff 0).re = 0 := by
    dsimp only [q']
    rw [Polynomial.coeff_add, Polynomial.coeff_C_mul]
    simp only [Complex.add_re, Complex.mul_re, Complex.ofReal_re, Complex.ofReal_im,
      zero_mul, sub_zero]
    have he (x : FormAlgebra d) (k : ℕ) :
        (liWedgeLine x k B.val E.val).coeff 0 = wedgeValue x k B.val := by
      rw [Polynomial.coeff_zero_eq_eval_zero, liWedgeLine_eval, zero_smul, add_zero]
    rw [he,he]
    dsimp only [a]
    field_simp [hg.ne']
    ring
  have hPP (t : I) :
      (P t).natDegree = n+1 ∧ 0 < (P t).leadingCoeff ∧ (P t).Splits := by
    obtain ⟨C,hC,hCd,hCe⟩ := hCone t
    have hline : P t = realCoordinateLine C.polynomial (M t) C.direction := by
      simp only [P,hC,hCe]
    have hd := nuijLineDegree C (M t)
    exact ⟨hline ▸ hCd ▸ hd.1, hline ▸ hd.2 ▸ C.direction_positive,
      hline ▸ C.line_splits (M t)⟩
  have hzero (t : I) : (P t).coeff 0 ≠ 0 := by
    have hh : P t₀ = realCoordinateLine (liPrefixPolynomial (T t₀)) B E := by
      have hmove : M t₀ = B := by
        change liRankSplitMove B K (0*a) = B
        rw [zero_mul,rankSplit_move_zero]
      simp [P,hmove]
    have hpos := hB.2 0 (Nat.zero_le _)
    change 0 < (realCoordinateLine (liPrefixPolynomial (T t₀)) B E).coeff 0 at hpos
    rw [← hh, hP, hconst, mul_zero, add_zero] at hpos
    rw [hP,hconst,mul_zero,add_zero]
    exact hpos.ne'
  have hB₀ : M t₀ ∈ liPrefixCone E (T t₀) := by
    change liRankSplitMove B K (0*a) ∈ _
    rwa [zero_mul,rankSplit_move_zero]
  have kh (t : I) : ∃ C : coneModel (Fin d), P t =
      realCoordinateLine C.polynomial (M t) C.direction ∧
      liPrefixCone E (T t) = hyperbolicOpenCone C := by
    obtain ⟨C,hC,hCd,hCe⟩ := hCone t
    refine ⟨C, by simp only [P,hC,hCe], ?_⟩
    exact liPrefixCone_eq_hyperbolic E (T t) (by have := hlen t; omega) C hC hCe
  have h₀ (x : ℝ) (hx : (P t₀).IsRoot x) : x < 0 := by
    obtain ⟨C,hC,hCcone⟩ := kh t₀
    rw [hCcone,mem_hyperbolicOpenCone_iff] at hB₀
    have hn : P t₀ ≠ 0 := fun hz => hzero t₀ (by simp [hz])
    have hx' := (Polynomial.mem_roots hn).mpr hx
    rw [hC] at hx'
    exact hB₀ x hx'
  let _ : PreconnectedSpace I := Subtype.preconnectedSpace isPreconnected_Icc
  have hnegative := rankSplit_negativeRoots P (n+1) (Nat.succ_pos _)
    (fun t => (hPP t).1) (fun t => (hPP t).2.1) (fun t => (hPP t).2.2) hc hzero t₀ h₀
  refine ⟨a,fun t => ?_⟩
  obtain ⟨C,hC,hCcone⟩ := kh t
  change M t ∈ _
  rw [hCcone,mem_hyperbolicOpenCone_iff]
  intro x hx
  rw [← hC] at hx
  have hn : P t ≠ 0 := fun hz => hzero t (by simp [hz])
  exact hnegative t x ((Polynomial.mem_roots hn).mp hx)

private theorem rankSplit_diagonal_mul_single {d : ℕ} (eigs : Fin d → ℂ) (i j : Fin d) (z : ℂ) :
    Matrix.diagonal eigs * Matrix.single i j z = Matrix.single i j (eigs i*z) := by
  apply Matrix.ext
  intro a b
  rw [Matrix.diagonal_mul]
  by_cases ha : i = a
  · subst a
    by_cases hb : j = b <;> simp [Matrix.single,hb]
  · simp [Matrix.single,ha]

private theorem rankSplit_single_mul_diagonal {d : ℕ} (eigs : Fin d → ℂ) (i j : Fin d) (z : ℂ) :
    Matrix.single i j z * Matrix.diagonal eigs = Matrix.single i j (z*eigs j) := by
  apply Matrix.ext
  intro a b
  rw [Matrix.mul_diagonal]
  by_cases hb : j = b
  · subst b
    by_cases ha : i = a <;> simp [Matrix.single,ha]
  · simp [Matrix.single,hb]

private theorem rankSplit_diagonal_update {d : ℕ} (eigs : Fin d → ℂ) (j : Fin d) (c : ℂ) :
    Matrix.diagonal (Function.update eigs j (eigs j-c)) + Matrix.single j j c =
      Matrix.diagonal eigs := by
  apply Matrix.ext
  intro a b
  by_cases hab : a = b
  · subst b
    by_cases haj : a = j
    · subst a
      simp [Matrix.single]
    · simp [Matrix.single,haj,Ne.symm haj]
  · by_cases hja : j = a
    · simp [Matrix.single,hja,hab]
    · simp [Matrix.diagonal_apply_ne _ hab, Matrix.single,hja]

/-- The two active coordinates have Schur complement b(1−t²). This identity holds even
when the remaining diagonal entries vanish. -/
private theorem rankSplit_diagonal_factor {d : ℕ} (eigs : Fin d → ℝ) (i j : Fin d) (hij : i ≠ j)
    (hi : 0 < eigs i) (hj : 0 < eigs j) (t : ℝ) :
    let c := t * (Real.sqrt (eigs i) * Real.sqrt (eigs j))
    let b := c / eigs i
    let L : Matrix (Fin d) (Fin d) ℂ := 1 + Matrix.single j i (b : ℂ)
    let e : Fin d → ℝ := Function.update eigs j (eigs j * (1-t^2))
    IsUnit L ∧
    Matrix.diagonal (fun x => (eigs x : ℂ)) + Matrix.single j i (c:ℂ) + Matrix.single i j (c:ℂ) =
      L * Matrix.diagonal (fun x => (e x : ℂ)) * Lᴴ := by
  dsimp only
  let c := t * (Real.sqrt (eigs i) * Real.sqrt (eigs j))
  let b := c / eigs i
  let L : Matrix (Fin d) (Fin d) ℂ := 1 + Matrix.single j i (b : ℂ)
  let e : Fin d → ℝ := Function.update eigs j (eigs j * (1-t^2))
  change IsUnit L ∧ Matrix.diagonal _ + Matrix.single j i (c:ℂ) + Matrix.single i j (c:ℂ) =
    L * Matrix.diagonal (fun x => (e x : ℂ)) * Lᴴ
  have hunit : IsUnit L := by
    apply IsNilpotent.isUnit_one_add
    refine ⟨2, ?_⟩
    rw [pow_two]
    exact Matrix.single_mul_single_of_ne (b:ℂ) j i j hij (b:ℂ)
  refine ⟨hunit, ?_⟩
  let D := Matrix.diagonal (fun x => (e x : ℂ))
  have hei : e i = eigs i := by simp [e,hij]
  have hc : b * eigs i = c := div_mul_cancel₀ _ hi.ne'
  have hcsq : c^2 = t^2 * eigs i * eigs j := by
    dsimp [c]
    rw [mul_pow, mul_pow, Real.sq_sqrt hi.le, Real.sq_sqrt hj.le]
    ring
  have hb2 : c*b = eigs j * t^2 := by
    change c * (c / eigs i) = _
    rw [← mul_div_assoc]
    apply (div_eq_iff hi.ne').mpr
    nlinarith [hcsq]
  have hD : D + Matrix.single j j ((eigs j * t^2 : ℝ) : ℂ) =
      Matrix.diagonal (fun x => (eigs x : ℂ)) := by
    have he : (fun x => (e x : ℂ)) =
        Function.update (fun x => (eigs x : ℂ)) j ((eigs j : ℂ) - ((eigs j*t^2 : ℝ) : ℂ)) := by
      funext x
      by_cases hx : x = j
      · subst x
        simp only [e, Function.update_self, Complex.ofReal_mul, Complex.ofReal_sub, Complex.ofReal_one,
          Complex.ofReal_pow]
        ring
      · simp [e,Function.update_of_ne hx]
    rw [show D = Matrix.diagonal (fun x => (e x : ℂ)) from rfl,he]
    exact rankSplit_diagonal_update _ j _
  symm
  change (1 + Matrix.single j i (b:ℂ)) * D * (1 + Matrix.single j i (b:ℂ))ᴴ = _
  rw [Matrix.conjTranspose_add, Matrix.conjTranspose_one, Matrix.conjTranspose_single]
  have hstar : star (b : ℂ) = (b : ℂ) := Complex.conj_ofReal b
  simp only [hstar, add_mul, mul_add, one_mul, mul_one]
  have hbC : (b:ℂ) * (eigs i:ℂ) = (c:ℂ) := by exact_mod_cast hc
  have hb2C : (c:ℂ) * (b:ℂ) = ((eigs j*t^2 : ℝ):ℂ) := by exact_mod_cast hb2
  have hrC : (eigs i:ℂ) * (b:ℂ) = (c:ℂ) := by rw [mul_comm,hbC]
  simp only [D, rankSplit_single_mul_diagonal, rankSplit_diagonal_mul_single,
    Matrix.single_mul_single_same, hei, hbC, hrC, hb2C]
  rw [← hD]
  abel

private theorem rankSplit_diagonal_path {d : ℕ} (eigs : Fin d → ℝ) (hpsd : ∀ x, 0 ≤ eigs x)
    (i j : Fin d) (hij : i ≠ j) (hi : 0 < eigs i) (hj : 0 < eigs j)
    (t : ℝ) (ht : t ∈ Set.Icc (-1 : ℝ) 1) :
    let c := t * (Real.sqrt (eigs i) * Real.sqrt (eigs j))
    let D := Matrix.diagonal (fun x => (eigs x : ℂ))
    let A := D + Matrix.single j i (c:ℂ) + Matrix.single i j (c:ℂ)
    A.PosSemidef ∧ A ≠ 0 ∧ ((t = -1 ∨ t = 1) → A.rank + 1 = D.rank) := by
  classical
  dsimp only
  let c := t * (Real.sqrt (eigs i) * Real.sqrt (eigs j))
  let A := Matrix.diagonal (fun x => (eigs x : ℂ)) + Matrix.single j i (c:ℂ) + Matrix.single i j (c:ℂ)
  let L : Matrix (Fin d) (Fin d) ℂ := 1 + Matrix.single j i ((c/eigs i : ℝ):ℂ)
  let e := Function.update eigs j (eigs j*(1-t^2))
  let D := Matrix.diagonal (fun x => (e x : ℂ))
  have hfac : IsUnit L ∧ A = L*D*Lᴴ := rankSplit_diagonal_factor eigs i j hij hi hj t
  have he_nonneg (x : Fin d) : 0 ≤ e x := by
    by_cases hx : x = j
    · subst x
      have hp : 0 ≤ 1-t := by linarith [ht.2]
      have hm : 0 ≤ 1+t := by linarith [ht.1]
      have hsq : t^2 ≤ 1 := by nlinarith [mul_nonneg hp hm]
      simpa [e] using mul_nonneg (hpsd j) (sub_nonneg.mpr hsq)
    · rw [show e x = eigs x from Function.update_of_ne hx _ _]
      exact hpsd x
  have hD : D.PosSemidef := Matrix.PosSemidef.diagonal (fun x =>
    RCLike.nonneg_iff.mpr (by simpa using he_nonneg x))
  have hLdet := (Matrix.isUnit_iff_isUnit_det L).mp hfac.1
  have hLdet' := (Matrix.isUnit_iff_isUnit_det Lᴴ).mp hfac.1.star
  have hr : A.rank = D.rank := by
    rw [hfac.2, Matrix.rank_mul_eq_left_of_isUnit_det _ _ hLdet',
      Matrix.rank_mul_eq_right_of_isUnit_det _ _ hLdet]
  have hiD : (e i : ℂ) ≠ 0 := by
    have hi' : e i = eigs i := by simp [e,hij]
    rw [hi']
    exact_mod_cast hi.ne'
  have hrpos : 0 < A.rank := by
    rw [hr, show D = Matrix.diagonal (fun x => (e x : ℂ)) from rfl, Matrix.rank_diagonal]
    exact Fintype.card_pos_iff.mpr ⟨⟨i, hiD⟩⟩
  have hA : A.PosSemidef := by
    rw [hfac.2]
    exact hD.mul_mul_conjTranspose_same L
  change A.PosSemidef ∧ A ≠ 0 ∧ _
  refine ⟨hA, fun hz => by simp [hz] at hrpos, ?_⟩
  intro hEnd
  have ht2 : t^2 = 1 := by rcases hEnd with ht | ht <;> rw [ht] <;> norm_num
  have e_zero : e j = 0 := by simp [e,ht2]
  have hs : Finset.univ.filter (fun x : Fin d => (e x : ℂ) ≠ 0) =
      (Finset.univ.filter (fun x : Fin d => (eigs x : ℂ) ≠ 0)).erase j := by
    ext x
    by_cases hx : x=j
    · subst x
      simp [e_zero]
    · simp [e,hx]
  have hjmem : j ∈ Finset.univ.filter (fun x : Fin d => (eigs x : ℂ) ≠ 0) := by
    simpa using hj.ne'
  change A.rank + 1 = _
  rw [hr, show D = Matrix.diagonal (fun x => (e x : ℂ)) from rfl, Matrix.rank_diagonal,
    Matrix.rank_diagonal, Fintype.card_subtype, Fintype.card_subtype, hs]
  exact Finset.card_erase_add_one hjmem

private theorem rankSplit_eigenframe {n : ℕ} (H : matrixModel (Fin (n+1)))
    (hH : H.val.PosSemidef) (hrank : 2 ≤ H.val.rank) :
    ∃ (U : LiRestrictionFrame n) (eigs : Fin (n+1) → ℝ) (j : Fin (n+1)),
      j ≠ 0 ∧ (∀ i, 0 ≤ eigs i) ∧ 0 < eigs 0 ∧ 0 < eigs j ∧
      U.matrixᴴ * H.val * U.matrix = Matrix.diagonal (fun i => (eigs i : ℂ)) := by
  classical
  let p := hH.isHermitian
  have hc : 1 < Fintype.card {i // p.eigenvalues i ≠ 0} := by
    rw [← p.rank_eq_card_non_zero_eigs]
    omega
  obtain ⟨i,j,hij⟩ := Fintype.exists_pair_of_one_lt_card hc
  have hne : i.val ≠ j.val := fun h => hij (Subtype.ext h)
  let e : Fin (n+1) ≃ Fin (n+1) := Equiv.swap 0 i.val
  let l : Fin (n+1) := e.symm j.val
  have he0 : e 0 = i.val := Equiv.swap_apply_left _ _
  have hel : e l = j.val := e.apply_symm_apply _
  have hl : l ≠ 0 := by
    intro h
    rw [h,he0] at hel
    exact hne hel
  let eigs (k : Fin (n+1)) := p.eigenvalues (e k)
  let W : Matrix (Fin (n+1)) (Fin (n+1)) ℂ := p.eigenvectorUnitary
  have hW : Wᴴ*W = 1 := Unitary.star_mul_self_of_mem p.eigenvectorUnitary.property
  have hspec : H.val = W * Matrix.diagonal (fun i => (p.eigenvalues i : ℂ)) * Wᴴ := by
    have hh := p.spectral_theorem
    rw [Unitary.conjStarAlgAut_apply] at hh
    change H.val = W * Matrix.diagonal (fun i => (p.eigenvalues i : ℂ)) * Wᴴ at hh
    exact hh
  let C := W.submatrix id e
  have hC : Cᴴ*C = 1 := by
    change (Wᴴ*W).submatrix e e = 1
    rw [hW, Matrix.submatrix_one e e.injective]
  let U : LiRestrictionFrame n := ⟨C,hC,mul_eq_one_comm.mp hC⟩
  refine ⟨U,eigs,l,hl,fun k => hH.eigenvalues_nonneg (e k),?_,?_,?_⟩
  · change 0 < p.eigenvalues (e 0)
    rw [he0]
    exact lt_of_le_of_ne (hH.eigenvalues_nonneg i.val) i.property.symm
  · change 0 < p.eigenvalues (e l)
    rw [hel]
    exact lt_of_le_of_ne (hH.eigenvalues_nonneg j.val) j.property.symm
  · have hback : Wᴴ * H.val * W = Matrix.diagonal (fun i => (p.eigenvalues i : ℂ)) := by
      let D := Matrix.diagonal (fun i => (p.eigenvalues i : ℂ))
      have hh := congrArg (fun M => Wᴴ*M*W) hspec
      change Wᴴ*H.val*W = Wᴴ*(W*D*Wᴴ)*W at hh
      have ha : Wᴴ * (W * D * Wᴴ) * W = ((Wᴴ*W) * D) * (Wᴴ*W) := by
        simp only [Matrix.mul_assoc]
      rw [ha,hW,one_mul,mul_one] at hh
      exact hh
    change (Wᴴ*H.val*W).submatrix e e = _
    rw [hback,Matrix.submatrix_diagonal _ e e.injective]
    rfl

private theorem rankSplit_rotate_rank {n : ℕ} (U : LiRestrictionFrame n)
    (A : Matrix (Fin (n+1)) (Fin (n+1)) ℂ) :
    (U.matrix*A*U.matrixᴴ).rank = A.rank := by
  rw [Matrix.rank_mul_eq_left_of_isUnit_det _ _ (Matrix.isUnit_det_of_left_inverse U.right),
    Matrix.rank_mul_eq_right_of_isUnit_det _ _ (Matrix.isUnit_det_of_left_inverse U.left)]

private theorem rankSplit_compress_rotate {n : ℕ} (U : LiRestrictionFrame n)
    (A : Matrix (Fin (n+1)) (Fin (n+1)) ℂ) :
    U.compress (U.matrix*A*U.matrixᴴ) = A.submatrix Fin.succ Fin.succ := by
  change (U.matrixᴴ * (U.matrix*A*U.matrixᴴ) * U.matrix).submatrix Fin.succ Fin.succ = _
  have hh : U.matrixᴴ * (U.matrix*A*U.matrixᴴ) * U.matrix =
      ((U.matrixᴴ*U.matrix)*A)*(U.matrixᴴ*U.matrix) := by simp only [Matrix.mul_assoc]
  rw [hh,U.left,one_mul,mul_one]

private theorem rankSplit_rankOne_wedge_zero {n : ℕ} (hn : 0 < n) (U : LiRestrictionFrame n)
    (R : matrixModel (Fin (n+1))) (hR : U.compress R.val = 0) :
    matrixForm R.val * matrixForm U.normalForm.val = 0 := by
  have hp : liPrefixPolynomial [R,U.normalForm] = 0 := by
    rw [show [R,U.normalForm] = [R]++[U.normalForm] from rfl, liPrefixPolynomial_snoc]
    apply MvPolynomial.funext
    intro f
    let A : Matrix (Fin (n+1)) (Fin (n+1)) ℂ := Matrix.of (fun i j => f (i,j))
    change coordinateEval A (directional U.normalForm.val (liPrefixPolynomial [R])) = 0
    rw [U.prefix_derivative]
    have hh : (U.hermitian R).val = 0 := hR
    simp [liPrefixPolynomial, hh, directional]
  simpa [wedgePrefix] using (liPrefixPolynomial_eq_zero_iff [R,U.normalForm]
    (by simp; omega)).mp hp

private theorem rankSplit_head {n : ℕ} (H : matrixModel (Fin (n+1)))
    (hH : H.val.PosSemidef) (hrank : 2 ≤ H.val.rank) :
    ∃ (U : LiRestrictionFrame n) (R : matrixModel (Fin (n+1))),
      U.normalForm.val.rank = 1 ∧
      matrixForm R.val * matrixForm U.normalForm.val = 0 ∧
      matrixForm U.normalForm.val * matrixForm U.normalForm.val = 0 ∧
      (U.hermitian H).val ≠ 0 ∧
      (∀ t ∈ Set.Icc (-1 : ℝ) 1, (liRankSplitMove H R t).val.PosSemidef ∧
        (liRankSplitMove H R t).val ≠ 0) ∧
      (liRankSplitMove H R (-1)).val.rank + 1 = H.val.rank ∧
      (liRankSplitMove H R 1).val.rank + 1 = H.val.rank := by
  have hn : 0 < n := by
    have hh := Matrix.rank_le_card_width H.val
    rw [Fintype.card_fin] at hh
    omega
  obtain ⟨U,eigs,j,hj0,hpos,hi,hj,hU⟩ := rankSplit_eigenframe H hH hrank
  let c := Real.sqrt (eigs 0) * Real.sqrt (eigs j)
  let S : Matrix (Fin (n+1)) (Fin (n+1)) ℂ :=
    Matrix.single j 0 (c:ℂ) + Matrix.single 0 j (c:ℂ)
  have hS : S.IsHermitian := by
    change Sᴴ = S
    rw [show Sᴴ = (Matrix.single j 0 (c:ℂ) + Matrix.single 0 j (c:ℂ))ᴴ from rfl]
    simp [S, Matrix.conjTranspose_add, Matrix.conjTranspose_single, Complex.conj_ofReal, add_comm]
  let R : matrixModel (Fin (n+1)) := ⟨U.matrix*S*U.matrixᴴ,
    Matrix.isHermitian_mul_mul_conjTranspose U.matrix hS⟩
  have hKcut : U.compress U.normalForm.val = 0 := by
    change (U.matrixᴴ * U.normalForm.val * U.matrix).submatrix Fin.succ Fin.succ = _
    rw [U.normalForm_adapted]
    change (Matrix.single 0 0 (1:ℂ)).submatrix Fin.succ Fin.succ = 0
    apply Matrix.ext
    intro a b
    simp [Matrix.submatrix_apply,Matrix.single,Ne.symm (Fin.succ_ne_zero a)]
  have hRcut : U.compress R.val = 0 := by
    change U.compress (U.matrix*S*U.matrixᴴ) = 0
    rw [rankSplit_compress_rotate]
    apply Matrix.ext
    intro a b
    simp [S,Matrix.submatrix_apply,Matrix.single,Ne.symm (Fin.succ_ne_zero a),
      Ne.symm (Fin.succ_ne_zero b)]
  have hHcut : U.compress H.val ≠ 0 := by
    intro hz
    let b : Fin n := j.pred hj0
    have he : b.succ = j := Fin.succ_pred j hj0
    have hentry := congrArg (fun A : Matrix (Fin n) (Fin n) ℂ => A b b) hz
    change ((U.matrixᴴ*H.val*U.matrix).submatrix Fin.succ Fin.succ) b b = 0 at hentry
    rw [hU,Matrix.submatrix_apply,he,Matrix.diagonal_apply_eq] at hentry
    exact hj.ne' (by exact_mod_cast hentry)
  have hKrank : U.normalForm.val.rank = 1 := by
    change (U.matrix * Matrix.single 0 0 (1:ℂ) * U.matrixᴴ).rank = _
    rw [rankSplit_rotate_rank, ← Matrix.diagonal_single, Matrix.rank_diagonal]
    let f : Fin (n+1) → ℂ := Pi.single 0 1
    change Fintype.card {i // f i ≠ 0} = 1
    have hh : {i // f i ≠ 0} ≃ {i : Fin (n+1) // i = 0} :=
      Equiv.subtypeEquivRight fun i => by by_cases hi : i=0 <;> simp [f,hi]
    rw [Fintype.card_congr hh, Fintype.card_subtype_eq]
  let D : Matrix (Fin (n+1)) (Fin (n+1)) ℂ := Matrix.diagonal (fun i => (eigs i : ℂ))
  have hback : H.val = U.matrix*D*U.matrixᴴ := by
    have he := congrArg (fun A => U.matrix*A*U.matrixᴴ) hU
    change U.matrix*(U.matrixᴴ*H.val*U.matrix)*U.matrixᴴ = U.matrix*D*U.matrixᴴ at he
    have he' : U.matrix*(U.matrixᴴ*H.val*U.matrix)*U.matrixᴴ =
        ((U.matrix*U.matrixᴴ)*H.val)*(U.matrix*U.matrixᴴ) := by simp only [Matrix.mul_assoc]
    rw [he',U.right,one_mul,mul_one] at he
    exact he
  have ha (t : ℝ) : (liRankSplitMove H R t).val =
      U.matrix*(D + Matrix.single j 0 ((t*c:ℝ):ℂ) + Matrix.single 0 j ((t*c:ℝ):ℂ))*U.matrixᴴ := by
    change H.val + (t:ℂ) • (U.matrix*S*U.matrixᴴ) = _
    rw [hback, ← Matrix.smul_mul, ← Matrix.mul_smul, ← Matrix.add_mul, ← Matrix.mul_add]
    simp only [S, smul_add, Matrix.smul_single, smul_eq_mul, Complex.ofReal_mul, add_assoc]
  have path (t : ℝ) (ht : t ∈ Set.Icc (-1 : ℝ) 1) :=
    rankSplit_diagonal_path eigs hpos 0 j (Ne.symm hj0) hi hj t ht
  have hRank (t : ℝ) (ht : t ∈ Set.Icc (-1 : ℝ) 1) (he : t = -1 ∨ t = 1) :
      (liRankSplitMove H R t).val.rank + 1 = H.val.rank := by
    have hr := (path t ht).2.2 he
    rw [ha,rankSplit_rotate_rank,hback,rankSplit_rotate_rank]
    exact hr
  refine ⟨U,R,hKrank,rankSplit_rankOne_wedge_zero hn U R hRcut,
    rankSplit_rankOne_wedge_zero hn U U.normalForm hKcut,hHcut,?_,
    hRank (-1) (by constructor <;> norm_num) (Or.inl rfl),
    hRank 1 (by constructor <;> norm_num) (Or.inr rfl)⟩
  intro t ht
  rw [ha]
  have hA := path t ht
  refine ⟨hA.1.mul_mul_conjTranspose_same U.matrix,?_⟩
  intro hz
  apply hA.2.1
  have hh := congrArg (fun M => U.matrixᴴ*M*U.matrix) hz
  simp only [Matrix.mul_zero, Matrix.zero_mul] at hh
  have hh' : U.matrixᴴ *
      (U.matrix * ((D + Matrix.single j 0 ((t*c:ℝ):ℂ)) + Matrix.single 0 j ((t*c:ℝ):ℂ)) *
        U.matrixᴴ) * U.matrix =
      ((U.matrixᴴ*U.matrix)*((D + Matrix.single j 0 ((t*c:ℝ):ℂ)) +
        Matrix.single 0 j ((t*c:ℝ):ℂ)))*(U.matrixᴴ*U.matrix) := by simp only [Matrix.mul_assoc]
  rw [hh',U.left,one_mul,mul_one] at hh
  exact hh

private def rankSplitModels {d : ℕ} (E : matrixModel (Fin d)) (T : List (matrixModel (Fin d))) : Prop :=
  ∃ C : coneModel (Fin d), C.polynomial = liPrefixPolynomial T ∧
    C.degree = d-T.length ∧ C.direction = E ∧
    ∀ V : matrixModel (Fin d), V.val.PosSemidef → V ∈ hyperbolicClosedCone C

private theorem rankSplit_head_model {d : ℕ} (hd : 1 ≤ d) (E H : matrixModel (Fin d))
    (hE : E.val.PosDef) (hH : H.val.PosSemidef) (hne : H.val ≠ 0) : rankSplitModels E [H] := by
  have hpol : liPrefixPolynomial [H] ≠ 0 := fun h =>
    liHeadWedge_ne_zero hd hH hne ((liPrefixPolynomial_eq_zero_iff [H] (by simpa)).mp h)
  rcases (gardDerivative (ι := Fin d)).2 [H.val] (by
    intro V hV
    rw [List.mem_singleton] at hV
    rwa [hV]) with hz | ⟨C,hp,hCd,_,ho,hcl,_,_⟩
  · exact (hpol hz).elim
  have he := ho E hE
  refine ⟨gardReorient C E he,hp,?_,rfl,?_⟩
  · change C.degree = d - [H].length
    simpa using hCd
  · intro V hV
    change V ∈ closure (hyperbolicOpenCone (gardReorient C E he))
    rw [gardReorient_same]
    exact hcl V hV

private theorem rankSplit_normal_head_nonzero {n : ℕ} (hn : 0 < n)
    (U : LiRestrictionFrame n) (E H : matrixModel (Fin (n+1))) (hE : E.val.PosDef)
    (hH : H.val.PosSemidef) (hh : (U.hermitian H).val ≠ 0) :
    directional U.normalForm.val (liPrefixPolynomial [H]) ≠ 0 := by
  obtain ⟨C,hC,_,he,_⟩ := rankSplit_head_model (Nat.one_le_iff_ne_zero.mpr hn.ne')
    (U.hermitian E) (U.hermitian H) (U.compress_posDef hE) (U.compress_posSemidef hH) hh
  have hpos := C.direction_positive
  rw [he,hC] at hpos
  intro hz
  have hval := U.prefix_derivative [H] E.val
  rw [hz,map_zero] at hval
  change 0 = coordinateEval (U.hermitian E).val (liPrefixPolynomial [U.hermitian H]) at hval
  rw [← hval] at hpos
  exact (lt_irrefl 0) hpos

private theorem rankSplit_append_model {d : ℕ} (E B : matrixModel (Fin d))
    (T : List (matrixModel (Fin d))) (hT : T.length < d)
    (hM : rankSplitModels E T) (hB : B ∈ liPrefixCone E T) :
    rankSplitModels E (T ++ [B]) := by
  obtain ⟨C,hC,hCd,hCe,hPSD⟩ := hM
  have hCcone := liPrefixCone_eq_hyperbolic E T hT.le C hC hCe
  rw [hCcone] at hB
  have hdeg : 0 < C.degree := by omega
  have hdnz : directional B.val C.polynomial ≠ 0 := by
    intro hz
    have hpos := (interiorDerivativeHyperbolic C hdeg B hB).1 C.direction (gardDirection_mem C)
    simp [hz] at hpos
  rcases (gardDerivative (ι := Fin d)).1 C B (subset_closure hB) with hz |
      ⟨D,hD,hDd,hDe,hsub,_⟩
  · exact (hdnz hz).elim
  refine ⟨D,by rw [hD,hC,liPrefixPolynomial_snoc],?_,hDe.trans hCe,?_⟩
  · rw [hDd,hCd,List.length_append,List.length_singleton]
    omega
  · intro V hV
    exact closure_mono hsub (hPSD V hV)

private theorem rankSplit_normal_positive {d : ℕ} (E B K : matrixModel (Fin d))
    (T : List (matrixModel (Fin d))) (hlen : T.length < d)
    (hM : rankSplitModels E T) (hK : K.val.PosSemidef)
    (hn : directional K.val (liPrefixPolynomial T) ≠ 0)
    (hB : B ∈ liPrefixCone E T) :
    0 < (coordinateEval B.val (directional K.val (liPrefixPolynomial T))).re := by
  obtain ⟨C,hC,_,hCe,hPSD⟩ := hM
  have hCcone := liPrefixCone_eq_hyperbolic E T hlen.le C hC hCe
  rw [hCcone] at hB
  rcases (gardDerivative (ι := Fin d)).1 C K (hPSD K hK) with hz |
      ⟨D,hD,_,_,hsub,_⟩
  · exact (hn (hC ▸ hz)).elim
  rw [hC] at hD
  simpa only [hD] using gardOpen_positive D B (hsub hB)

private theorem rankSplit_relative_model {d : ℕ} (E H : matrixModel (Fin d))
    (hE : E.val.PosDef) (B : List (matrixModel (Fin d))) (h : liRelativeGood E H B) :
    rankSplitModels E (H::B) := by
  induction B using List.reverseRecOn with
  | nil => exact rankSplit_head_model h.1 E H hE h.2.1 h.2.2.1
  | append_singleton B V ih =>
    obtain ⟨hPSD,hne,hstrict⟩ := (liRelativeGood_iff_continuation E H _).mp h
    obtain ⟨hinit,hlen,hV⟩ := (liStrictContinuation_snoc E [H] B V).mp hstrict
    have hM := ih ((liRelativeGood_iff_continuation E H B).mpr ⟨hPSD,hne,hinit⟩)
    rw [← List.cons_append]
    exact rankSplit_append_model E V (H::B) (by simpa [Nat.add_comm] using hlen) hM hV

private theorem rankSplit_normal_suffices {n : ℕ} (U : LiRestrictionFrame n)
    (E H : matrixModel (Fin (n+1))) (hE : E.val.PosDef)
    (hn : directional U.normalForm.val (liPrefixPolynomial [H]) ≠ 0)
    (B : List (matrixModel (Fin (n+1)))) (hB : liRelativeGood E H B) (hL : B.length+1 < n+1) :
    directional U.normalForm.val (liPrefixPolynomial (H::B)) ≠ 0 := by
  have hnormal : U.normal ≠ 0 := by
    intro hz
    have hc (i : Fin (n+1)) : U.matrix i 0 = 0 := congrFun hz i
    have hu := congrArg (fun A : Matrix (Fin (n+1)) (Fin (n+1)) ℂ => A 0 0) U.left
    simp [Matrix.mul_apply, Matrix.conjTranspose_apply,hc] at hu
  let W := formHyperplaneOfNormal ⟨U.normal,hnormal⟩
  have hU : U.adaptedTo W := rfl
  have h1 : ([H] : List (matrixModel (Fin (n+1)))).length ≤ n := by simp; omega
  have hgood : hyperplaneRestriction W.carrier (matrixForm H.val) ≠ 0 := by
    simpa [wedgePrefix] using (U.restriction_ne_zero_iff W hU [H] h1).mpr hn
  let P : liPrefixModel (n+1) := ⟨E,hE,[H],by simp⟩
  obtain ⟨V,hV,hrelative⟩ := (liRestrict P h1).2 H B (by omega) hB W hgood
  obtain ⟨C,hC,_,hCe,_⟩ := rankSplit_relative_model (V.hermitian E) (V.hermitian H)
    (V.compress_posDef hE) (B.map V.hermitian) hrelative
  have hnV : directional V.normalForm.val (liPrefixPolynomial (H::B)) ≠ 0 := by
    intro hz
    have hval := V.prefix_derivative (H::B) E.val
    have hp := C.direction_positive
    rw [hCe,hC] at hp
    rw [hz,map_zero] at hval
    change 0 = coordinateEval (V.hermitian E).val
      (liPrefixPolynomial (V.hermitian H :: B.map V.hermitian)) at hval
    rw [← hval] at hp
    exact (lt_irrefl 0) hp
  have hlen : (H::B).length ≤ n := by simp; omega
  exact (U.restriction_ne_zero_iff W hU _ hlen).mp
    ((V.restriction_ne_zero_iff W hV _ hlen).mpr hnV)

/-- The suffix with a single fixed rank-one direction and one slope per factor. -/
def liRankSplitSuffix {d : ℕ} (B : List (matrixModel (Fin d))) (a : List ℝ)
    (K : matrixModel (Fin d)) (t : ℝ) : List (matrixModel (Fin d)) :=
  B.zipWith (fun V c => liRankSplitMove V K (t*c)) a

private theorem rankSplit_suffix_length {d : ℕ} (B : List (matrixModel (Fin d)))
    (a : List ℝ) (K : matrixModel (Fin d)) (t : ℝ) (ha : a.length = B.length) :
    (liRankSplitSuffix B a K t).length = B.length := by
  simp [liRankSplitSuffix,ha]

private theorem rankSplit_suffix_zero {d : ℕ} (B : List (matrixModel (Fin d)))
    (a : List ℝ) (K : matrixModel (Fin d)) (ha : a.length = B.length) :
    liRankSplitSuffix B a K 0 = B := by
  induction B generalizing a with
  | nil => rfl
  | cons V B ih =>
    cases a with
    | nil => simp at ha
    | cons c a =>
      have hlen : a.length = B.length := by simpa using ha
      simpa only [liRankSplitSuffix,List.zipWith_cons_cons,zero_mul,rankSplit_move_zero]
        using congrArg (List.cons V) (ih a hlen)

private theorem rankSplit_suffix_snoc {d : ℕ} (B : List (matrixModel (Fin d)))
    (a : List ℝ) (K V : matrixModel (Fin d)) (t c : ℝ) (ha : a.length = B.length) :
    liRankSplitSuffix (B++[V]) (a++[c]) K t =
      liRankSplitSuffix B a K t ++ [liRankSplitMove V K (t*c)] := by
  rw [liRankSplitSuffix,List.zipWith_append ha.symm]
  rfl

private theorem rankSplit_wedge_snoc {d : ℕ} (T : List (matrixModel (Fin d)))
    (K : matrixModel (Fin d)) :
    wedgePrefix ((T++[K]).map Subtype.val) =
      wedgePrefix (T.map Subtype.val) * matrixForm K.val := by
  simp [wedgePrefix,List.prod_append]

private structure RankSplitFamily {d : ℕ} (E H R K : matrixModel (Fin d))
    (B : List (matrixModel (Fin d))) where
  slopes : List ℝ
  slopes_length : slopes.length = B.length
  tangent : FormAlgebra d
  tangent_mul : tangent * matrixForm K.val = 0
  affine : ∀ t : ℝ,
    wedgePrefix ((liRankSplitMove H R t :: liRankSplitSuffix B slopes K t).map Subtype.val) =
      wedgePrefix ((H :: B).map Subtype.val) + (t:ℂ) • tangent
  partial_affine : ∀ j < B.length, ∃ D : FormAlgebra d, ∀ t : ℝ,
    wedgePrefix ((liRankSplitMove H R t :: (liRankSplitSuffix B slopes K t).take j).map Subtype.val) =
      wedgePrefix ((H :: B.take j).map Subtype.val) + (t:ℂ) • D
  good : ∀ t ∈ Set.Icc (-1 : ℝ) 1,
    liRelativeGood E (liRankSplitMove H R t) (liRankSplitSuffix B slopes K t) ∧
      rankSplitModels E (liRankSplitMove H R t :: liRankSplitSuffix B slopes K t)

private theorem rankSplit_build_family {d : ℕ} (E H R K : matrixModel (Fin d))
    (hE : E.val.PosDef)
    (hhead : ∀ t ∈ Set.Icc (-1 : ℝ) 1, (liRankSplitMove H R t).val.PosSemidef ∧
      (liRankSplitMove H R t).val ≠ 0)
    (hK : K.val.PosSemidef)
    (hKK : matrixForm K.val * matrixForm K.val = 0)
    (hRK : matrixForm R.val * matrixForm K.val = 0)
    (hKnz : ∀ B, liRelativeGood E H B → B.length+1 < d →
      directional K.val (liPrefixPolynomial (H::B)) ≠ 0)
    (B : List (matrixModel (Fin d))) (hB : liRelativeGood E H B) :
    Nonempty (RankSplitFamily E H R K B) := by
  induction B using List.reverseRecOn with
  | nil =>
    have hlen : 1 ≤ d := hB.1
    refine ⟨⟨[],rfl,matrixForm R.val,hRK,?_,by simp,?_⟩⟩
    · intro t
      simpa [liRankSplitSuffix,wedgePrefix] using rankSplit_form_move H R t
    · intro t ht
      obtain ⟨hpsd,hne⟩ := hhead t ht
      change liRelativeGood E (liRankSplitMove H R t) [] ∧ rankSplitModels E [liRankSplitMove H R t]
      exact ⟨⟨hlen,hpsd,hne,fun j hj => (Nat.not_lt_zero j hj).elim⟩,
        rankSplit_head_model hlen E _ hE hpsd hne⟩
  | append_singleton B V ih =>
    obtain ⟨hHpsd,hHne,hb⟩ := (liRelativeGood_iff_continuation E H _).mp hB
    obtain ⟨hb₀,hlen,hV⟩ := (liStrictContinuation_snoc E [H] B V).mp hb
    change V ∈ liPrefixCone E (H::B) at hV
    have hlen' : B.length+1 < d := by simpa [Nat.add_comm] using hlen
    have hbGood := (liRelativeGood_iff_continuation E H B).mpr ⟨hHpsd,hHne,hb₀⟩
    obtain ⟨F⟩ := ih hbGood
    let I := Set.Icc (-1 : ℝ) 1
    let t₀ : I := ⟨0,by constructor <;> norm_num⟩
    let N := d-(B.length+1)-1
    let S (t : ℝ) := liRankSplitSuffix B F.slopes K t
    let T (t : I) := liRankSplitMove H R t.val :: S t.val
    let Θ := wedgePrefix ((H::B).map Subtype.val)
    have hsize (t : ℝ) : (S t).length = B.length :=
      rankSplit_suffix_length _ _ _ _ F.slopes_length
    have hlenT (t : I) : (T t).length+(N+1) = d := by
      change (liRankSplitMove H R t.val :: S t.val).length+(N+1) = d
      simp only [List.length_cons,hsize]
      dsimp [N]
      omega
    have hT₀ : T t₀ = H::B := by
      change liRankSplitMove H R 0 :: liRankSplitSuffix B F.slopes K 0 = _
      rw [rankSplit_move_zero,rankSplit_suffix_zero _ _ _ F.slopes_length]
    have hM₀ : rankSplitModels E (H::B) := by
      have hh := (F.good t₀.val t₀.property).2
      change rankSplitModels E (T t₀) at hh
      rwa [hT₀] at hh
    have hKn := hKnz B hbGood hlen'
    have hnormal := rankSplit_normal_positive E V K (H::B) (by simpa) hM₀ hK hKn hV
    have hdenom : 0 < (wedgeValue (Θ * matrixForm K.val) N V.val).re := by
      have heq := liPrefixPolynomial_value ((H::B)++[K]) (by simp; omega) V
      rw [liPrefixPolynomial_snoc,liPrefixValue,rankSplit_wedge_snoc] at heq
      have hindex : d-((H::B)++[K]).length = N := by
        simp only [List.length_append,List.length_cons]
        dsimp [N]
        omega
      rw [hindex] at heq
      exact heq ▸ hnormal
    have hCone (t : I) : ∃ C : coneModel (Fin d), C.polynomial = liPrefixPolynomial (T t) ∧
        C.degree = N+1 ∧ C.direction = E := by
      obtain ⟨C,hc,hdegree,hdir,_⟩ := (F.good t.val t.property).2
      have hl := hlenT t
      change (T t).length+(N+1)=d at hl
      change C.degree = d-(T t).length at hdegree
      exact ⟨C,hc,by omega,hdir⟩
    obtain ⟨a,ha⟩ := rankSplit_strict_family E V K T N hlenT Θ F.tangent
      (fun t => F.affine t.val) F.tangent_mul hKK hCone (by change V ∈ liPrefixCone E (T t₀); rwa [hT₀]) hdenom
    let D := F.tangent * matrixForm V.val + (a:ℂ) • (Θ * matrixForm K.val)
    have hD : D * matrixForm K.val = 0 :=
      rankSplit_tangent_step Θ F.tangent _ _ (matrixForms_commute V.val K.val) F.tangent_mul hKK _
    have hfull (t : ℝ) :
        wedgePrefix ((liRankSplitMove H R t ::
          liRankSplitSuffix (B++[V]) (F.slopes++[a]) K t).map Subtype.val) =
        wedgePrefix ((H::(B++[V])).map Subtype.val) + (t:ℂ) • D := by
      rw [rankSplit_suffix_snoc _ _ _ _ _ _ F.slopes_length, ← List.cons_append,
        rankSplit_wedge_snoc, ← List.cons_append, rankSplit_wedge_snoc,
        F.affine t, rankSplit_form_move, Complex.ofReal_mul]
      exact rankSplit_affine_step Θ F.tangent (matrixForm V.val) (matrixForm K.val)
        F.tangent_mul _ _
    refine ⟨⟨F.slopes++[a],by simp [F.slopes_length],D,hD,hfull,?_,?_⟩⟩
    · intro j hj
      have hj' : j ≤ B.length := by simp at hj; omega
      obtain ⟨W,hW⟩ : ∃ W : FormAlgebra d, ∀ t : ℝ,
        wedgePrefix ((liRankSplitMove H R t :: (S t).take j).map Subtype.val) =
          wedgePrefix ((H::B.take j).map Subtype.val) + (t:ℂ) • W := by
        rcases hj'.lt_or_eq with hlt | heq
        · exact F.partial_affine j hlt
        · subst j
          refine ⟨F.tangent,fun t => ?_⟩
          have hp : (S t).take B.length = S t := List.take_of_length_le (by rw [hsize])
          rw [hp,List.take_length]
          exact F.affine t
      refine ⟨W,fun t => ?_⟩
      rw [rankSplit_suffix_snoc _ _ _ _ _ _ F.slopes_length,
        List.take_append_of_le_length (by rw [hsize]; exact hj'),
        List.take_append_of_le_length hj']
      exact hW t
    · intro t ht
      have ne : liRankSplitMove V K (t*a) ∈ liPrefixCone E (liRankSplitMove H R t :: S t) :=
        ha ⟨t,ht⟩
      have htlen : (liRankSplitMove H R t :: S t).length < d := by
        simp only [List.length_cons,hsize]
        exact hlen'
      rw [rankSplit_suffix_snoc _ _ _ _ _ _ F.slopes_length]
      refine ⟨?_,?_⟩
      · obtain ⟨hcomp,hnz,hgood⟩ := (liRelativeGood_iff_continuation E _ _).mp (F.good t ht).1
        refine (liRelativeGood_iff_continuation E _ _).mpr ⟨hcomp,hnz,?_⟩
        exact (liStrictContinuation_snoc E [liRankSplitMove H R t] (S t) _).mpr
          ⟨hgood,by simpa [Nat.add_comm] using htlen,ne⟩
      · rw [← List.cons_append]
        exact rankSplit_append_model E _ _ htlen (F.good t ht).2 ne
/-- The rank-lowering real segment for a relatively good tuple, with a single
positive rank-one direction for the entire strict suffix. -/
theorem liRankSplit {d : ℕ} (E H : matrixModel (Fin d)) (hE : E.val.PosDef)
    (B : List (matrixModel (Fin d))) (h : liRelativeGood E H B) (hrank : 2 ≤ H.val.rank) :
    ∃ (R K : matrixModel (Fin d)) (a : List ℝ),
      a.length = B.length ∧ K.val.PosSemidef ∧ K.val.rank = 1 ∧
      matrixForm K.val * matrixForm K.val = 0 ∧ matrixForm R.val * matrixForm K.val = 0 ∧
      (∀ t ∈ Set.Icc (-1 : ℝ) 1, liRelativeGood E (liRankSplitMove H R t) (liRankSplitSuffix B a K t)) ∧
      (liRankSplitMove H R (-1)).val.rank = H.val.rank-1 ∧
      (liRankSplitMove H R 1).val.rank = H.val.rank-1 ∧
      (∀ j ≤ B.length, ∃ Δ : FormAlgebra d, ∀ t : ℝ,
        wedgePrefix ((liRankSplitMove H R t :: (liRankSplitSuffix B a K t).take j).map Subtype.val) =
          wedgePrefix ((H::B.take j).map Subtype.val) + (t:ℂ) • Δ) ∧
      wedgePrefix ((H::B).map Subtype.val) =
        (1/2:ℂ) • (wedgePrefix ((liRankSplitMove H R (-1) :: liRankSplitSuffix B a K (-1)).map Subtype.val) +
          wedgePrefix ((liRankSplitMove H R 1 :: liRankSplitSuffix B a K 1).map Subtype.val)) := by
  cases d with
  | zero => have := h.1; omega
  | succ n =>
    obtain ⟨U,R,hKrank,hRK,hKK,hcut,hhead,hminus,hplus⟩ := rankSplit_head H h.2.1 hrank
    have hn : 0 < n := by
      have hh := Matrix.rank_le_card_width H.val
      rw [Fintype.card_fin] at hh
      omega
    have hKn := rankSplit_normal_head_nonzero hn U E H hE h.2.1 hcut
    obtain ⟨F⟩ := rankSplit_build_family E H R U.normalForm hE hhead U.normalForm_psd hKK hRK
      (rankSplit_normal_suffices U E H hE hKn) B h
    refine ⟨R,U.normalForm,F.slopes,F.slopes_length,U.normalForm_psd,hKrank,hKK,hRK,
      fun t ht => (F.good t ht).1,by omega,by omega,?_,?_⟩
    · intro j hj
      rcases hj.lt_or_eq with hj | hj
      · exact F.partial_affine j hj
      · subst j
        refine ⟨F.tangent,fun t => ?_⟩
        have hlen := rankSplit_suffix_length B F.slopes U.normalForm t F.slopes_length
        rw [List.take_of_length_le hlen.le,List.take_length]
        exact F.affine t
    · rw [F.affine (-1),F.affine 1]
      push_cast
      module

/-- A full length tuple with a rank-two head and one strict direction. Both endpoint
heads have rank one, while the terminal product remains nonzero. -/
theorem liRankSplit_terminal_witness :
    let E : matrixModel (Fin 2) := determinantDirection
    ∃ (R K : matrixModel (Fin 2)) (a : List ℝ),
      (liRankSplitMove E R (-1)).val.rank = 1 ∧
      (liRankSplitMove E R 1).val.rank = 1 ∧
      ∀ t ∈ Set.Icc (-1 : ℝ) 1,
        liRelativeGood E (liRankSplitMove E R t) (liRankSplitSuffix [E] a K t) ∧
        wedgePrefix ((liRankSplitMove E R t :: liRankSplitSuffix [E] a K t).map Subtype.val) ≠ 0 := by
  dsimp only
  let E : matrixModel (Fin 2) := determinantDirection
  have hE : E.val.PosDef := Matrix.PosDef.one
  have hE' : E.val ≠ 0 := by
    change (1 : Matrix (Fin 2) (Fin 2) ℂ) ≠ 0
    exact one_ne_zero
  obtain ⟨C,hC,_,he,_⟩ := rankSplit_head_model (by decide) E E hE hE.posSemidef hE'
  have hstep : E ∈ liPrefixCone E [E] := by
    rw [liPrefixCone_eq_hyperbolic E [E] (by decide) C hC he, ← he]
    exact gardDirection_mem C
  have hrel : liRelativeGood E E [E] := by
    refine ⟨by decide,hE.posSemidef,hE',fun j hj => ?_⟩
    have hz : j = 0 := by simpa using hj
    subst j
    exact hstep
  have hr : E.val.rank = 2 := by
    change (1 : Matrix (Fin 2) (Fin 2) ℂ).rank = 2
    simp
  obtain ⟨R,K,a,_,_,_,_,_,hgood,hm,hp,_,_⟩ := liRankSplit E E hE [E] hrel (by rw [hr])
  rw [hr] at hm hp
  refine ⟨R,K,a,by simpa using hm,by simpa using hp,fun t ht => ?_⟩
  have h := hgood t ht
  have hw := liRelativeGood_partial_ne_zero h _ (le_refl _)
  rw [List.take_length] at hw
  exact ⟨h,hw⟩

end
end AnisotropicBarriers
