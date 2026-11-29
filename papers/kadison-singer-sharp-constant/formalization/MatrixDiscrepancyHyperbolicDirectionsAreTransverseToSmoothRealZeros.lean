import MatrixDiscrepancyHyperbolicityAndPolarizationInterface
import MatrixDiscrepancyClosureOfRealRootednessWhenDegreeDrops
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic

open Polynomial Filter
open scoped Topology

namespace AnisotropicBarriers

/-- The binomial x^m+1 has a nonreal root when m≥2, so is not real-split. -/
theorem binomial_X_pow_add_one_not_splits (m : ℕ) (hm : 2 ≤ m) :
    ¬ ((Polynomial.X : ℝ[X]) ^ m + 1).Splits := by
  let θ : ℝ := Real.pi / m
  let z : ℂ := Complex.exp ((θ : ℂ) * Complex.I)
  have hm0 : (m : ℝ) ≠ 0 := by exact_mod_cast (by omega : m ≠ 0)
  have hθ0 : 0 < θ := by dsimp [θ]; positivity
  have hθπ : θ < Real.pi := by
    dsimp [θ]
    have hm' : (1 : ℝ) < m := by exact_mod_cast (by omega : 1 < m)
    exact (div_lt_self Real.pi_pos hm')
  have hzim : 0 < z.im := by
    dsimp [z]
    rw [Complex.exp_mul_I]
    simpa [Complex.add_im, Complex.mul_im, Complex.sin_ofReal_re, Complex.cos_ofReal_im] using Real.sin_pos_of_pos_of_lt_pi hθ0 hθπ
  have hzpow : z ^ m = -1 := by
    dsimp [z]
    rw [← Complex.exp_nat_mul]
    have harg : (m : ℂ) * ((θ : ℂ) * Complex.I) = (Real.pi : ℂ) * Complex.I := by
      have hmC : (m : ℂ) ≠ 0 := by exact_mod_cast (by omega : m ≠ 0)
      dsimp [θ]
      push_cast
      field_simp
    rw [harg, Complex.exp_pi_mul_I]
  intro hs
  let p : ℝ[X] := Polynomial.X ^ m + 1
  have hp0 : p ≠ 0 := by
    intro h
    have hcoeff := congrArg (fun q : ℝ[X] => q.coeff 0) h
    simp [p, Polynomial.coeff_add, Polynomial.coeff_X_pow, (show 0 ≠ m by omega)] at hcoeff
  have hmap0 : p.map Complex.ofRealHom ≠ 0 := Polynomial.map_ne_zero hp0
  have hzroot : z ∈ (p.map Complex.ofRealHom).roots := by
    apply (Polynomial.mem_roots hmap0).mpr
    change (p.map Complex.ofRealHom).eval z = 0
    simp [p, hzpow]
  rw [hs.roots_map_of_injective (i := Complex.ofRealHom) Complex.ofReal_injective] at hzroot
  obtain ⟨x, hx, hxz⟩ := Multiset.mem_map.mp hzroot
  have him := congrArg Complex.im hxz
  simp at him
  linarith

/-- The transverse coefficient after the substitution ε=s^m approaches
its derivative at zero, without any fractional powers. -/
theorem polynomial_rescaled_transverse_limit (P : ℝ[X]) (m : ℕ) (hm : 0 < m)
    (hP : P.eval 0 = 0) :
    Tendsto (fun s : ℝ => P.eval (s ^ m) / s ^ m) (𝓝[≠] (0 : ℝ))
      (𝓝 (P.derivative.eval 0)) := by
  have hdiv : X ∣ P := Polynomial.X_dvd_iff.mpr (by simpa [Polynomial.coeff_zero_eq_eval_zero] using hP)
  obtain ⟨Q, rfl⟩ := hdiv
  have hder : (Polynomial.X * Q).derivative.eval 0 = Q.eval 0 := by
    simp [Polynomial.derivative_mul]
  rw [hder]
  have hs : Tendsto (fun s : ℝ => s ^ m) (𝓝[≠] (0 : ℝ)) (𝓝 0) := by
    have h := (tendsto_id : Tendsto (fun s : ℝ => s) (𝓝 0) (𝓝 0)).pow m
    simpa [zero_pow (Nat.ne_of_gt hm)] using h.mono_left nhdsWithin_le_nhds
  have hQ := Q.continuous.tendsto 0 |>.comp hs
  apply hQ.congr'
  filter_upwards [self_mem_nhdsWithin] with s hs0
  have hs0' : s ≠ 0 := by simpa using hs0
  simp [Polynomial.eval_mul, pow_ne_zero _ hs0']



theorem no_realRooted_binomial_limit {ι : Type*} {l : Filter ι} [NeBot l]
    (m d : ℕ) (hm : 2 ≤ m) (p : ι → ℝ[X])
    (hdeg : ∀ i, (p i).natDegree ≤ d) (hsplit : ∀ i, (p i).Splits)
    (hc : ∀ k, Tendsto (fun i => (p i).coeff k) l (𝓝 (((X : ℝ[X]) ^ m + 1).coeff k))) : False := by
  have hq0 : ((X : ℝ[X]) ^ m + 1) ≠ 0 := by
    intro h
    have hcoeff := congrArg (fun q : ℝ[X] => q.coeff 0) h
    simp [Polynomial.coeff_add, Polynomial.coeff_X_pow, (show 0 ≠ m by omega)] at hcoeff
  exact binomial_X_pow_add_one_not_splits m hm
    (realRootedClosedUnderDegreeDrop hdeg hsplit hq0 hc)

/-- Any extra positive power of s kills a transverse coefficient. -/
theorem polynomial_rescaled_mixed_limit (P : ℝ[X]) (m k : ℕ)
    (hm : 0 < m) (hk : 0 < k) (hP : P.eval 0 = 0) :
    Tendsto (fun s : ℝ => (P.eval (s ^ m) / s ^ m) * s ^ k)
      (𝓝[≠] (0 : ℝ)) (𝓝 0) := by
  have h := (polynomial_rescaled_transverse_limit P m hm hP).mul
    (((tendsto_id : Tendsto (fun s : ℝ => s) (𝓝 0) (𝓝 0)).pow k).mono_left nhdsWithin_le_nhds)
  simpa [zero_pow (Nat.ne_of_gt hk)] using h

/-- For degrees at or above m, the remaining scaling is the ordinary power
s^(k−m). -/
theorem polynomial_rescaled_high_limit (P : ℝ[X]) (m k : ℕ)
    (hm : 0 < m) (hk : m ≤ k) :
    Tendsto (fun s : ℝ => (P.eval (s ^ m) / s ^ m) * s ^ k)
      (𝓝[≠] (0 : ℝ)) (𝓝 (P.eval 0 * (0 : ℝ) ^ (k - m))) := by
  have hs : Tendsto (fun s : ℝ => s ^ m) (𝓝[≠] (0 : ℝ)) (𝓝 0) := by
    have h := (tendsto_id : Tendsto (fun s : ℝ => s) (𝓝 0) (𝓝 0)).pow m
    simpa [zero_pow (Nat.ne_of_gt hm)] using h.mono_left nhdsWithin_le_nhds
  have hp := P.continuous.tendsto 0 |>.comp hs
  have hkpow : Tendsto (fun s : ℝ => s ^ (k-m)) (𝓝[≠] (0 : ℝ)) (𝓝 ((0 : ℝ) ^ (k-m))) :=
    ((tendsto_id : Tendsto (fun s : ℝ => s) (𝓝 0) (𝓝 0)).pow (k-m)).mono_left nhdsWithin_le_nhds
  have h := hp.mul hkpow
  apply h.congr'
  filter_upwards [self_mem_nhdsWithin] with s hs0
  have hs0' : s ≠ 0 := by simpa using hs0
  have hpows : s ^ k = s ^ (k - m) * s ^ m := by
    conv_lhs => rw [← Nat.sub_add_cancel hk]
    rw [pow_add]
  simp only [Function.comp_apply]
  rw [hpows]
  field_simp

/-- A bivariate polynomial, rescaled using ε=s^m and t=sX. The outer
variable is the line parameter; the coefficient polynomials use ε. -/
noncomputable def transverseRescale (F : (ℝ[X])[X]) (m : ℕ) (s : ℝ) : ℝ[X] :=
  C ((s ^ m)⁻¹) * (F.map (Polynomial.evalRingHom (s ^ m))).comp (C s * X)

/-- Its coefficient is exactly the term in the rescaling argument. -/
theorem transverseRescale_coeff (F : (ℝ[X])[X]) (m k : ℕ) (s : ℝ) :
    (transverseRescale F m s).coeff k = ((F.coeff k).eval (s ^ m) / s ^ m) * s ^ k := by
  simp only [transverseRescale, Polynomial.coeff_C_mul, Polynomial.comp_C_mul_X_coeff,
    Polynomial.coeff_map, div_eq_mul_inv]
  change (s ^ m)⁻¹ * ((F.coeff k).eval (s ^ m) * s ^ k) = _
  ring

/-- Natural-power rescaling yields the coefficientwise binomial limit. -/
theorem transverseRescale_coeff_limit (F : (ℝ[X])[X]) (m : ℕ) (hm : 2 ≤ m)
    (hvanish : ∀ k < m, (F.coeff k).eval 0 = 0)
    (htrans : (F.coeff 0).derivative.eval 0 = 1)
    (hlead : (F.coeff m).eval 0 = 1) (k : ℕ) :
    Tendsto (fun s : ℝ => (transverseRescale F m s).coeff k) (𝓝[≠] (0 : ℝ))
      (𝓝 (((X : ℝ[X]) ^ m + 1).coeff k)) := by
  simp_rw [transverseRescale_coeff]
  by_cases hk0 : k = 0
  · subst k
    simpa [Polynomial.coeff_add, Polynomial.coeff_X_pow, (show 0 ≠ m by omega), htrans] using
      polynomial_rescaled_transverse_limit (F.coeff 0) m (by omega) (hvanish 0 (by omega))
  by_cases hkm : k < m
  · have ht : (((X : ℝ[X]) ^ m + 1).coeff k) = 0 := by
      simp only [Polynomial.coeff_add, Polynomial.coeff_X_pow, Polynomial.coeff_one]
      simp [hk0, (show k ≠ m by omega)]
    rw [ht]
    simpa using polynomial_rescaled_mixed_limit (F.coeff k) m k (by omega) (by omega) (hvanish k hkm)
  by_cases heq : k = m
  · subst k
    simpa [Polynomial.coeff_add, Polynomial.coeff_X_pow, Polynomial.coeff_one, (show m ≠ 0 by omega), hlead] using
      polynomial_rescaled_high_limit (F.coeff m) m m (by omega) (le_refl _)
  · have hlt : m < k := by omega
    simpa [Polynomial.coeff_add, Polynomial.coeff_X_pow, Polynomial.coeff_one, hk0, heq, (by omega : m ≠ k),
      zero_pow (show k - m ≠ 0 by omega)] using
      polynomial_rescaled_high_limit (F.coeff k) m k (by omega) (by omega)

end AnisotropicBarriers


open Polynomial Filter
open scoped Topology
noncomputable section
namespace AnisotropicBarriers

variable {ι : Type*} [Fintype ι]

private def transRealCoeffs {R S : Type*} [Semiring R] [Semiring S]
    (f : R → S) (h0 : f 0 = 0) (p : R[X]) : S[X] :=
  Polynomial.ofFinsupp ⟨Finsupp.mapRange f h0 p.toFinsupp.coeff⟩

private theorem transRealCoeffs_coeff {R S : Type*} [Semiring R] [Semiring S]
    (f : R → S) (h0 : f 0 = 0) (p : R[X]) (k : ℕ) :
    (transRealCoeffs f h0 p).coeff k = f (p.coeff k) := rfl

private def transRe (p : ℂ[X]) : ℝ[X] := transRealCoeffs Complex.re (by simp) p

private theorem transRe_eval (p : ℂ[X]) (s : ℝ) :
    (transRe p).eval s = (p.eval (s : ℂ)).re := by
  let n := max (transRe p).natDegree p.natDegree + 1
  rw [Polynomial.eval_eq_sum_range' (n := n) (by dsimp [n]; omega),
    Polynomial.eval_eq_sum_range' (p := p) (n := n) (by dsimp [n]; omega), Complex.re_sum]
  apply Finset.sum_congr rfl
  intro k _
  change (p.coeff k).re * s ^ k = (p.coeff k * (s : ℂ) ^ k).re
  simp [← Complex.ofReal_pow, Complex.mul_re]

private def transPoint (z b : matrixModel ι) (s : ℝ) : matrixModel ι :=
  ⟨z.val + (s : ℂ) • b.val, z.property.add (b.property.smul
    (by simp [IsSelfAdjoint]))⟩

private def transScalePoint (b : matrixModel ι) (s : ℝ) : matrixModel ι :=
  ⟨(s : ℂ) • b.val, b.property.smul (by simp [IsSelfAdjoint])⟩

private def transPlaneC (z b e : matrixModel ι) :
    CoordinatePolynomial ι →+* (ℂ[X])[X] :=
  MvPolynomial.eval₂Hom (Polynomial.C.comp Polynomial.C)
    (fun ij => C (C (z.val ij.1 ij.2) + C (b.val ij.1 ij.2) * X) +
      C (C (e.val ij.1 ij.2)) * X)

omit [Fintype ι] in
private theorem transPlaneC_specialize (z b e : matrixModel ι) (s : ℝ) (p : CoordinatePolynomial ι) :
    (transPlaneC z b e p).map (Polynomial.evalRingHom (s : ℂ)) =
      coordinateLine (transPoint z b s).val e.val p := by
  apply DFunLike.congr_fun (f := (Polynomial.mapRingHom (Polynomial.evalRingHom (s : ℂ))).comp
    (transPlaneC z b e)) (g := coordinateLine (transPoint z b s).val e.val) _ p
  apply MvPolynomial.ringHom_ext
  · intro c; simp [transPlaneC, coordinateLine]
  · intro ij
    simp [transPlaneC, transPoint, coordinateLine, mul_comm (s : ℂ)]

omit [Fintype ι] in
private theorem transPlaneC_zero (z b e : matrixModel ι) (p : CoordinatePolynomial ι) :
    (transPlaneC z b e p).coeff 0 = coordinateLine z.val b.val p := by
  rw [Polynomial.coeff_zero_eq_eval_zero]
  apply DFunLike.congr_fun (f := (Polynomial.evalRingHom (0 : ℂ[X])).comp (transPlaneC z b e))
    (g := coordinateLine z.val b.val) _ p
  apply MvPolynomial.ringHom_ext
  · intro c; simp [transPlaneC, coordinateLine]
  · intro ij; simp [transPlaneC, coordinateLine]

private def transRealPlane (z b e : matrixModel ι) (p : CoordinatePolynomial ι) : (ℝ[X])[X] :=
  transRealCoeffs transRe (by ext n; simp [transRe, transRealCoeffs_coeff]) (transPlaneC z b e p)

private theorem transRealPlane_specialize (z b e : matrixModel ι) (s : ℝ) (p : CoordinatePolynomial ι) :
    (transRealPlane z b e p).map (Polynomial.evalRingHom s) =
      realCoordinateLine p (transPoint z b s) e := by
  ext k
  rw [Polynomial.coeff_map, realCoordinateLine_coeff]
  change (transRe ((transPlaneC z b e p).coeff k)).eval s = _
  rw [transRe_eval, ← transPlaneC_specialize z b e s p, Polynomial.coeff_map]
  rfl

omit [Fintype ι] in
private theorem transRealPlane_zero (z b e : matrixModel ι) (p : CoordinatePolynomial ι) :
    (transRealPlane z b e p).coeff 0 = realCoordinateLine p z b := by
  change transRe ((transPlaneC z b e p).coeff 0) = _
  rw [transPlaneC_zero]
  rfl

omit [Fintype ι] in
private theorem transEval_smul {p : CoordinatePolynomial ι} {d : ℕ} (hp : p.IsHomogeneous d)
    (z : Matrix ι ι ℂ) (c : ℂ) :
    coordinateEval (c • z) p = c ^ d * coordinateEval z p := by
  classical
  induction hp using MvPolynomial.IsWeightedHomogeneous.induction_on with
  | zero => simp
  | add p q hp hq h1 h2 => simp [h1, h2, mul_add]
  | monomial v a hv =>
    have hd : ∑ i ∈ v.support, v i = d := by
      simpa [Finsupp.weight_apply, Finsupp.sum] using hv
    simp only [coordinateEval, MvPolynomial.eval_monomial, Finsupp.prod, Matrix.smul_apply,
      smul_eq_mul, mul_pow, Finset.prod_mul_distrib, Finset.prod_pow_eq_pow_sum, hd]
    ring

private theorem transverseBase_ne (h : coneModel ι) (z : matrixModel ι) :
    realCoordinateLine h.polynomial z h.direction ≠ 0 := by
  intro hzero
  have hz : coordinateLine z.val h.direction.val h.polynomial = 0 := by
    rw [← realCoordinateLine_complexification _ h.realRestriction, hzero, Polynomial.map_zero]
  have hrev : coordinateLine h.direction.val z.val h.polynomial = 0 := by
    apply Polynomial.eq_of_infinite_eval_eq
    apply (Set.finite_singleton (0 : ℂ)).infinite_compl.mono
    intro t ht
    have ht0 : t ≠ 0 := by simpa using ht
    have hh := congrArg (Polynomial.eval t⁻¹) hz
    rw [coordinateLine_eval, Polynomial.eval_zero] at hh
    change (coordinateLine _ _ _).eval t = (0 : ℂ[X]).eval t
    rw [coordinateLine_eval, Polynomial.eval_zero]
    rw [show h.direction.val + t • z.val = t • (z.val + t⁻¹ • h.direction.val) by
      simp [smul_add, smul_smul, ht0, add_comm]]
    rw [transEval_smul h.homogeneous, hh, mul_zero]
  have hv := congrArg (fun p : ℂ[X] => p.coeff 0) hrev
  simp only [coordinateLine_coeff_zero, Polynomial.coeff_zero] at hv
  have := h.direction_positive
  rw [hv] at this
  simp at this

private theorem transImpossible (F : (ℝ[X])[X]) (m : ℕ) (hm : 2 ≤ m)
    (hsplit : ∀ s : ℝ, (F.map (Polynomial.evalRingHom s)).Splits)
    (hvanish : ∀ k < m, (F.coeff k).eval 0 = 0)
    (htrans : (F.coeff 0).derivative.eval 0 = 1) (hlead : (F.coeff m).eval 0 = 1) :
    False := by
  apply no_realRooted_binomial_limit (l := 𝓝[≠] (0 : ℝ)) m F.natDegree hm
    (transverseRescale F m)
  · intro s
    apply (Polynomial.natDegree_C_mul_le _ _).trans
    rw [Polynomial.natDegree_comp]
    have h1 : (C s * X).natDegree ≤ 1 :=
      (Polynomial.natDegree_C_mul_le _ _).trans (le_of_eq Polynomial.natDegree_X)
    simpa using Nat.mul_le_mul (Polynomial.natDegree_map_le (p := F) (f := Polynomial.evalRingHom (s ^ m))) h1
  · intro s
    apply (Polynomial.Splits.C _).mul
    apply (hsplit (s ^ m)).comp_of_natDegree_le_one
    exact (Polynomial.natDegree_C_mul_le _ _).trans (le_of_eq Polynomial.natDegree_X)
  · exact transverseRescale_coeff_limit F m hm hvanish htrans hlead

/-- A hyperbolic line through a nonzero smooth real zero has a simple root there. -/
theorem hyperbolicTransverse (h : coneModel ι) (z : matrixModel ι) (_hzNonzero : z.val ≠ 0)
    (hz : coordinateEval z.val h.polynomial = 0)
    (hsmooth : ∃ b : matrixModel ι, coordinateEval z.val (directional b.val h.polynomial) ≠ 0) :
    (realCoordinateLine h.polynomial z h.direction).rootMultiplicity 0 = 1 := by
  obtain ⟨b, hb⟩ := hsmooth
  let P := realCoordinateLine h.polynomial z h.direction
  let m := P.natTrailingDegree
  let a := P.coeff m
  let d := (coordinateEval z.val (directional b.val h.polynomial)).re
  have hP : P ≠ 0 := transverseBase_ne h z
  have ha : a ≠ 0 := Polynomial.coeff_natTrailingDegree_ne_zero.mpr hP
  have hd : d ≠ 0 := by
    intro hh
    apply hb
    apply Complex.ext
    · simpa [d] using hh
    · simpa using Complex.conj_eq_iff_im.mp
        (directional_real_of_hermitian z b h.polynomial h.realRestriction)
  have hp0 : P.coeff 0 = 0 := by
    simp [P, realCoordinateLine_coeff, coordinateLine_coeff_zero, hz]
  have hm0 : m ≠ 0 := Polynomial.natTrailingDegree_ne_zero.mpr ⟨hP, hp0⟩
  rw [Polynomial.rootMultiplicity_eq_natTrailingDegree']
  change m = 1
  by_contra hm1
  have hm : 2 ≤ m := by omega
  let b' := transScalePoint b (a / d)
  let G := transRealPlane z b' h.direction h.polynomial
  let F : (ℝ[X])[X] := C (C a⁻¹) * G
  have hspec (s : ℝ) : F.map (Polynomial.evalRingHom s) =
      C a⁻¹ * realCoordinateLine h.polynomial (transPoint z b' s) h.direction := by
    simp [F, G, Polynomial.map_mul, Polynomial.map_C, transRealPlane_specialize]
  have hzero : transPoint z b' 0 = z := Subtype.ext (by simp [transPoint])
  have hcoef (k : ℕ) : (F.coeff k).eval 0 = a⁻¹ * P.coeff k := by
    have hh := congrArg (fun f : ℝ[X] => f.coeff k) (hspec 0)
    simpa only [Polynomial.coeff_map, Polynomial.coe_evalRingHom, hzero,
      Polynomial.coeff_C_mul, P] using hh
  have hdir : (realCoordinateLine h.polynomial z b').coeff 1 = (a / d) * d := by
    rw [realCoordinateLine_coeff_one]
    change (coordinateEval z.val (directional (((a / d : ℝ) : ℂ) • b.val) h.polynomial)).re = _
    rw [directional_smul_direction, map_mul]
    simp [coordinateEval, Complex.mul_re, d]
  apply transImpossible F m hm
  · intro s
    rw [hspec]
    exact (Polynomial.Splits.C _).mul (h.line_splits _)
  · intro k hk
    rw [hcoef, Polynomial.coeff_eq_zero_of_lt_natTrailingDegree (p := P) hk, mul_zero]
  · have hconstant : F.coeff 0 = C a⁻¹ * realCoordinateLine h.polynomial z b' := by
      change (C (C a⁻¹) * G).coeff 0 = _
      rw [Polynomial.coeff_C_mul, transRealPlane_zero]
    rw [← Polynomial.coeff_zero_eq_eval_zero, Polynomial.coeff_derivative, hconstant]
    simp only [Nat.cast_zero, zero_add, mul_one, Polynomial.coeff_C_mul, hdir]
    field_simp [ha, hd]
  · rw [hcoef]
    exact inv_mul_cancel₀ ha

#print axioms hyperbolicTransverse

end AnisotropicBarriers

namespace AnisotropicBarriers
open Polynomial

/-- The definite diagonal direction, the polynomial x₁x₂, and the smooth zero diag(0,1). -/
example : ∃ (h : coneModel (Fin 2)) (z : matrixModel (Fin 2)),
    z.val ≠ 0 ∧ coordinateEval z.val h.polynomial = 0 ∧
    coordinateEval z.val (directional h.direction.val h.polynomial) ≠ 0 ∧
    (realCoordinateLine h.polynomial z h.direction).rootMultiplicity 0 = 1 := by
  classical
  let h := diagonalDeterminantCone (ι := Fin 2)
  let z : matrixModel (Fin 2) := ⟨Matrix.diagonal (fun i : Fin 2 => if i = 0 then 0 else 1),
    Matrix.isHermitian_diagonal_iff.mpr (by intro i; split_ifs <;> simp [IsSelfAdjoint])⟩
  have hzn : z.val ≠ 0 := by
    intro he
    have hh := congrArg (fun A : Matrix (Fin 2) (Fin 2) ℂ => A 1 1) he
    simp [z] at hh
  have hz : coordinateEval z.val h.polynomial = 0 := by
    simp [h, z, diagonalDeterminantCone, diagonalCoordinateDeterminant, coordinateEval, Fin.prod_univ_two]
  have hline : realCoordinateLine h.polynomial z h.direction = X * (1 + X) := by
    change realCoordinateLine diagonalCoordinateDeterminant z determinantDirection = _
    rw [realCoordinateLine_diagonal]
    simp [Fin.prod_univ_two, z]
  have hder : (coordinateEval z.val (directional h.direction.val h.polynomial)).re = 1 := by
    rw [← realCoordinateLine_coeff_one, hline, Polynomial.mul_coeff_one]
    simp
  have hs : coordinateEval z.val (directional h.direction.val h.polynomial) ≠ 0 := by
    intro he
    rw [he] at hder
    norm_num at hder
  exact ⟨h, z, hzn, hz, hs, hyperbolicTransverse h z hzn hz ⟨_, hs⟩⟩

example : ¬ ((X : ℝ[X]) ^ 2 + 1).Splits := binomial_X_pow_add_one_not_splits 2 (by decide)
example : ¬ ((X : ℝ[X]) ^ 3 + 1).Splits := binomial_X_pow_add_one_not_splits 3 (by decide)
end AnisotropicBarriers
