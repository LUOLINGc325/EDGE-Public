import MatrixDiscrepancyNonnegativeMixedPolarizations
import MatrixDiscrepancyExactPolynomialDirections
import MatrixDiscrepancyConePreservingHyperplaneRestriction
import Mathlib.Analysis.InnerProductSpace.Adjoint

open Matrix
open scoped BigOperators ComplexOrder

namespace AnisotropicBarriers

noncomputable section

variable {ι : Type*} [Fintype ι] [DecidableEq ι]

/-- The directional derivative of the trace-dual gradient, taken before evaluation. -/
def matrixGradientDirectional (A M : Matrix ι ι ℂ) (p : CoordinatePolynomial ι) :
    Matrix ι ι ℂ :=
  fun i j => coordinateEval A (directional M (MvPolynomial.pderiv (j,i) p))

/-- The sum of the indicated columns of the differentiated gradient. -/
def matrixGradientContraction (A : Matrix ι ι ℂ) (p : CoordinatePolynomial ι)
    (M : ι → Matrix ι ι ℂ) : ι → ℂ :=
  fun i => ∑ j, matrixGradientDirectional A (M j) p i j

omit [DecidableEq ι] in
private theorem directional_rankOne_trace (A : Matrix ι ι ℂ) (z : ι → ℂ)
    (p : CoordinatePolynomial ι) :
    coordinateEval A (directional (Matrix.vecMulVec z (star z)) p) =
      star z ⬝ᵥ (matrixGradient A p *ᵥ z) := by
  rw [directional_trace, Matrix.mul_vecMulVec, Matrix.trace_vecMulVec, dotProduct_comm]

omit [DecidableEq ι] in
/-- A cone containing the positive semidefinite directions has a positive semidefinite
gradient at every interior point. -/
theorem matrixGradient_posSemidef (h : coneModel ι)
    (hPSD : ∀ Z : matrixModel ι, Z.val.PosSemidef → Z ∈ hyperbolicClosedCone h)
    (X : matrixModel ι) (hX : X ∈ hyperbolicOpenCone h) :
    (matrixGradient X.val h.polynomial).PosSemidef := by
  refine Matrix.PosSemidef.of_dotProduct_mulVec_nonneg
    (matrixGradient_isHermitian X h.polynomial h.realRestriction) ?_
  intro z
  let Q := Matrix.vecMulVec z (star z)
  have hQ : Q.PosSemidef := Matrix.posSemidef_vecMulVec_self_star z
  let Z : matrixModel ι := ⟨Q,hQ.isHermitian⟩
  have hz := hPSD Z hQ
  have hn : 0 ≤ (coordinateEval X.val (directional Q h.polynomial)).re := by
    classical
    rcases (gardDerivative (ι := ι)).1 h Z hz with hzero | ⟨k,hk,_,_,hsub,_⟩
    · change directional Q h.polynomial = 0 at hzero
      simp [hzero]
    · change k.polynomial = directional Q h.polynomial at hk
      have hXk : X ∈ hyperbolicClosedCone k := subset_closure (hsub hX)
      have hnonneg := (gardPolar k).1 (fun _ => X) (fun _ => hXk)
      rw [(gardPolar k).2.2.1 X,hk] at hnonneg
      exact hnonneg
  have hr := directional_real_of_hermitian X Z h.polynomial h.realRestriction
  change star (coordinateEval X.val (directional Q h.polynomial)) =
    coordinateEval X.val (directional Q h.polynomial) at hr
  rw [← directional_rankOne_trace]
  exact RCLike.nonneg_iff.mpr ⟨hn, Complex.conj_eq_iff_im.mp hr⟩

private theorem matrixGradient_common_kernel (h : coneModel ι)
    (hPSD : ∀ Z : matrixModel ι, Z.val.PosSemidef → Z ∈ hyperbolicClosedCone h)
    (X : matrixModel ι) (hX : X ∈ hyperbolicOpenCone h) (z : ι → ℂ)
    (hz : matrixGradient X.val h.polynomial *ᵥ z = 0) :
    ∀ Y ∈ hyperbolicOpenCone h, matrixGradient Y.val h.polynomial *ᵥ z = 0 := by
  let Q := Matrix.vecMulVec z (star z)
  have hQ : Q.PosSemidef := Matrix.posSemidef_vecMulVec_self_star z
  let Z : matrixModel ι := ⟨Q,hQ.isHermitian⟩
  have hZ := hPSD Z hQ
  have hp0 : directional Q h.polynomial = 0 := by
    by_contra hp
    have hpos := gardIteratedInterior_pos h [Q] (by
      intro A hA
      rw [List.mem_singleton] at hA
      subst A
      exact ⟨Z,rfl,hZ⟩) hp X hX
    rw [iteratedDirectional_cons, iteratedDirectional_nil, directional_rankOne_trace, hz] at hpos
    simp at hpos
  intro Y hY
  apply (matrixGradient_posSemidef h hPSD Y hY).dotProduct_mulVec_zero_iff.mp
  rw [← directional_rankOne_trace]
  change coordinateEval Y.val (directional Q h.polynomial) = 0
  simp [hp0]

omit [DecidableEq ι] in
/-- A polynomial vanishing on an open set of Hermitian matrices has zero first
derivative there in every complex matrix direction. -/
private theorem directional_eval_zero_on_open (p : CoordinatePolynomial ι)
    (s : Set (matrixModel ι)) (hs : IsOpen s)
    (X : matrixModel ι) (hX : X ∈ s)
    (hp : ∀ Y ∈ s, coordinateEval Y.val p = 0) (M : Matrix ι ι ℂ) :
    coordinateEval X.val (directional M p) = 0 := by
  have hHermitian (Y : matrixModel ι) :
      coordinateEval X.val (directional Y.val p) = 0 := by
    let line (t : ℝ) : matrixModel ι :=
      ⟨X.val + (t : ℂ) • Y.val,
        X.property.add (Y.property.smul (by simp [IsSelfAdjoint]))⟩
    have hline : Continuous line := by
      apply Continuous.subtype_mk
      exact continuous_const.add (Complex.continuous_ofReal.smul continuous_const)
    have hzero : line 0 = X := by
      apply Subtype.ext
      simp [line]
    have hmem : (0 : ℝ) ∈ line ⁻¹' s := by simpa only [Set.mem_preimage,hzero] using hX
    obtain ⟨ε,hε,hball⟩ := Metric.isOpen_iff.mp (hs.preimage hline) 0 hmem
    have heq : coordinateLine X.val Y.val p = 0 := by
      apply Polynomial.eq_of_infinite_eval_eq
      refine ((Set.Ioo_infinite (show -ε < ε by linarith)).image
        Complex.ofReal_injective.injOn).mono ?_
      rintro _ ⟨t,ht,rfl⟩
      have ht' : t ∈ Metric.ball (0 : ℝ) ε := by
        rw [Metric.mem_ball, Real.dist_eq, sub_zero, abs_lt]
        exact ht
      change (coordinateLine X.val Y.val p).eval (t : ℂ) = (0 : Polynomial ℂ).eval (t : ℂ)
      rw [coordinateLine_eval, Polynomial.eval_zero]
      exact hp (line t) (hball ht')
    rw [← directional_coeff_one, heq, Polynomial.coeff_zero]
  let A : matrixModel ι := ⟨M + Mᴴ, by simp [Matrix.IsHermitian, add_comm]⟩
  let B : matrixModel ι := ⟨Complex.I • (M - Mᴴ), by
    change (Complex.I • (M - Mᴴ))ᴴ = _
    rw [Matrix.conjTranspose_smul, Matrix.conjTranspose_sub, Matrix.conjTranspose_conjTranspose,
      show star Complex.I = -Complex.I from Complex.conj_I, ← neg_sub M Mᴴ, smul_neg, neg_smul]
    simp⟩
  have hM : (1/2:ℂ) • A.val + (-(Complex.I)/2) • B.val = M := by
    change (1/2:ℂ) • (M + Mᴴ) + (-(Complex.I)/2) • (Complex.I • (M - Mᴴ)) = M
    rw [smul_smul, show -(Complex.I)/2 * Complex.I = (1/2:ℂ) by
      rw [div_mul_eq_mul_div, neg_mul, Complex.I_mul_I, neg_neg]]
    module
  rw [← hM, directional_add_direction, directional_smul_direction,
    directional_smul_direction, map_add, map_mul, map_mul, hHermitian A, hHermitian B]
  simp

private theorem matrixGradientDirectional_row_zero (h : coneModel ι)
    (hPSD : ∀ Z : matrixModel ι, Z.val.PosSemidef → Z ∈ hyperbolicClosedCone h)
    (X : matrixModel ι) (hX : X ∈ hyperbolicOpenCone h) (z : ι → ℂ)
    (hz : matrixGradient X.val h.polynomial *ᵥ z = 0) (M : Matrix ι ι ℂ) (j : ι) :
    ∑ i, star (z i) * matrixGradientDirectional X.val M h.polynomial i j = 0 := by
  let q : CoordinatePolynomial ι :=
    ∑ i, MvPolynomial.C (star (z i)) * MvPolynomial.pderiv (j,i) h.polynomial
  have hC (A : Matrix ι ι ℂ) (c : ℂ) : coordinateEval A (MvPolynomial.C c) = c := by
    simp [coordinateEval]
  have hq (Y : matrixModel ι) (hY : Y ∈ hyperbolicOpenCone h) :
      coordinateEval Y.val q = 0 := by
    have hzy := matrixGradient_common_kernel h hPSD X hX z hz Y hY
    have hH := matrixGradient_isHermitian Y h.polynomial h.realRestriction
    have hleft : star z ᵥ* matrixGradient Y.val h.polynomial = 0 := by
      rw [← hH.eq, ← Matrix.star_mulVec, hzy, star_zero]
    have he := congrFun hleft j
    rw [show coordinateEval Y.val q = ∑ i, star (z i) *
        coordinateEval Y.val (MvPolynomial.pderiv (j,i) h.polynomial) by
      simp only [q, map_sum, map_mul, hC]]
    exact he
  have hd := directional_eval_zero_on_open q (hyperbolicOpenCone h)
    (gardOpen_isOpen h) X hX hq M
  have hsum (s : Finset ι) (f : ι → CoordinatePolynomial ι) :
      directional M (∑ i ∈ s, f i) = ∑ i ∈ s, directional M (f i) := by
    induction s using Finset.induction_on with
    | empty => simp [directional]
    | insert a s ha ih => simp only [Finset.sum_insert ha, directional_add, ih]
  have hmul (c : ℂ) (a : CoordinatePolynomial ι) :
      directional M (MvPolynomial.C c * a) = MvPolynomial.C c * directional M a := by
    rw [directional_mul, directional_C, zero_mul, zero_add]
  simp only [q, hsum, hmul, map_sum, map_mul, hC] at hd
  exact hd

private theorem mem_range_of_hermitian_kernel (A : Matrix ι ι ℂ) (hA : A.IsHermitian)
    (v : ι → ℂ) (hv : ∀ z : ι → ℂ, A *ᵥ z = 0 → star z ⬝ᵥ v = 0) :
    v ∈ LinearMap.range A.mulVecLin := by
  let F : EuclideanSpace ℂ ι →ₗ[ℂ] EuclideanSpace ℂ ι := A.toEuclideanLin
  have hadj : F.adjoint = F := by
    rw [← Matrix.toEuclideanLin_conjTranspose_eq_adjoint, hA.eq]
  have hF (u : EuclideanSpace ℂ ι) : F u = WithLp.toLp 2 (A *ᵥ WithLp.ofLp u) := rfl
  have hker : F.kerᗮ = F.range := by rw [LinearMap.orthogonal_ker, hadj]
  have horth : WithLp.toLp 2 v ∈ F.kerᗮ := by
    rw [Submodule.mem_orthogonal]
    intro z hz
    have hz' : A *ᵥ WithLp.ofLp z = 0 := by
      rw [LinearMap.mem_ker, hF] at hz
      exact congrArg WithLp.ofLp hz
    rw [EuclideanSpace.inner_eq_star_dotProduct, dotProduct_comm]
    exact hv (WithLp.ofLp z) hz'
  obtain ⟨y,hy⟩ := LinearMap.mem_range.mp (hker ▸ horth)
  refine LinearMap.mem_range.mpr ⟨WithLp.ofLp y, ?_⟩
  rw [hF] at hy
  exact congrArg WithLp.ofLp hy

/-- Positivity and the range assertion for the actual gradient contraction. -/
theorem gradientRange (h : coneModel ι)
    (hPSD : ∀ Z : matrixModel ι, Z.val.PosSemidef → Z ∈ hyperbolicClosedCone h)
    (X : matrixModel ι) (hX : X ∈ hyperbolicOpenCone h)
    (M : ι → Matrix ι ι ℂ) :
    (matrixGradient X.val h.polynomial).PosSemidef ∧
    matrixGradientContraction X.val h.polynomial M ∈
      LinearMap.range (matrixGradient X.val h.polynomial).mulVecLin := by
  have hG := matrixGradient_posSemidef h hPSD X hX
  refine ⟨hG, mem_range_of_hermitian_kernel _ hG.isHermitian _ ?_⟩
  intro z hz
  simp only [matrixGradientContraction, dotProduct, Pi.star_apply, Finset.mul_sum]
  rw [Finset.sum_comm]
  exact Finset.sum_eq_zero (fun j _ => matrixGradientDirectional_row_zero h hPSD X hX z hz (M j) j)

/-- The cone and the range assertion for the nonzero mixed determinant in the manuscript. -/
theorem gradientRange_mixedDeterminant (T : List (Matrix ι ι ℂ))
    (hT : ∀ A ∈ T, A.PosSemidef) (hn : iteratedDirectional T determinantPolynomial ≠ 0) :
    ∃ h : coneModel ι, h.polynomial = iteratedDirectional T determinantPolynomial ∧
      h.direction = determinantDirection ∧ h.degree = Fintype.card ι - T.length ∧
      ∀ (X : matrixModel ι), X ∈ hyperbolicOpenCone h → ∀ M : ι → Matrix ι ι ℂ,
        (matrixGradient X.val h.polynomial).PosSemidef ∧
        matrixGradientContraction X.val h.polynomial M ∈
          LinearMap.range (matrixGradient X.val h.polynomial).mulVecLin := by
  rcases (gardDerivative (ι := ι)).2 T hT with hzero | ⟨h,hp,hd,he,_,hpsd,_⟩
  · exact (hn hzero).elim
  exact ⟨h,hp,he,hd,fun X hX M => gradientRange h hpsd X hX M⟩

/-- A rank-one first direction in dimension four gives a degree-three mixed determinant
whose gradient annihilates the first coordinate. -/
theorem gradientRange_singular_witness :
    ∃ h : coneModel (Fin 4),
      h.polynomial = directional (Matrix.single 0 0 1) determinantPolynomial ∧
      h.degree = 3 ∧ determinantDirection ∈ hyperbolicOpenCone h ∧
      (Pi.single 0 1 : Fin 4 → ℂ) ≠ 0 ∧
      matrixGradient determinantDirection.val h.polynomial *ᵥ Pi.single 0 1 = 0 ∧
      ∀ M : Fin 4 → Matrix (Fin 4) (Fin 4) ℂ,
        matrixGradientContraction determinantDirection.val h.polynomial M ∈
          LinearMap.range (matrixGradient determinantDirection.val h.polynomial).mulVecLin := by
  let U : LiRestrictionFrame 3 := ⟨1,by simp,by simp⟩
  let K := U.normalForm.val
  have hK : K = Matrix.single 0 0 1 := by
    change (1 : Matrix (Fin 4) (Fin 4) ℂ) * _ * 1ᴴ = _
    simp
    rfl
  have hcut (A : Matrix (Fin 4) (Fin 4) ℂ) :
      coordinateEval A (directional K determinantPolynomial) =
        (A.submatrix Fin.succ Fin.succ : Matrix (Fin 3) (Fin 3) ℂ).det := by
    have hh := U.determinant_derivative A
    rw [coordinateDeterminant_eval] at hh
    simpa [U, K, LiRestrictionFrame.compress, determinantPolynomial, coordinateDeterminant,
      Matrix.mvPolynomialX] using hh
  have hb : iteratedDirectional [K] determinantPolynomial ≠ 0 := by
    intro hz
    rw [iteratedDirectional_cons, iteratedDirectional_nil] at hz
    have hh := hcut 1
    rw [hz, map_zero, Matrix.submatrix_one Fin.succ (Fin.succ_injective 3), Matrix.det_one] at hh
    exact zero_ne_one hh
  obtain ⟨h, hp, he, hd, hgrad⟩ := gradientRange_mixedDeterminant [K]
    (by intro A hA; rw [List.mem_singleton] at hA; subst A; exact U.normalForm_psd) hb
  have hX : determinantDirection ∈ hyperbolicOpenCone h := he ▸ gardDirection_mem h
  have hp' : h.polynomial = directional K determinantPolynomial := hp
  have hzero : matrixGradient determinantDirection.val h.polynomial *ᵥ Pi.single 0 1 = 0 := by
    funext i
    rw [Matrix.mulVec_single]
    simp only [MulOpposite.op_one, one_smul]
    change matrixGradient determinantDirection.val h.polynomial i 0 = 0
    rw [← directional_entry, ← directional_coeff_one]
    have hline : coordinateLine determinantDirection.val (Matrix.single 0 i 1) h.polynomial =
        Polynomial.C 1 := by
      apply Polynomial.funext
      intro t
      rw [coordinateLine_eval, hp', hcut, Polynomial.eval_C]
      have he : ((determinantDirection : matrixModel (Fin 4)).val +
          t • Matrix.single 0 i 1).submatrix Fin.succ Fin.succ =
          (1 : Matrix (Fin 3) (Fin 3) ℂ) := by
        apply Matrix.ext
        intro a b
        have hne : (0 : Fin 4) ≠ a.succ := (Fin.succ_ne_zero a).symm
        simp [determinantDirection, Matrix.submatrix_apply, Matrix.single, Matrix.one_apply, hne]
      rw [he, Matrix.det_one]
    rw [hline, Polynomial.coeff_C, ite_eq_right (by decide : 1 ≠ 0)]
  refine ⟨h, by simp only [hp',hK], by simpa using hd, hX, ?_, hzero,
    fun M => (hgrad determinantDirection hX M).2⟩
  intro hz
  have hh := congrFun hz (0 : Fin 4)
  simp at hh

end
end AnisotropicBarriers
