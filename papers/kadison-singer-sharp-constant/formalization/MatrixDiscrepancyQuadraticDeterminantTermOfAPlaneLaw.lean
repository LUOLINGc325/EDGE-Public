import MatrixDiscrepancyHermitianAffinePlaneSupport
import MatrixDiscrepancyPlaneVarianceAndIndependentCopyFormula
import MatrixDiscrepancyExactPolynomialDirections
import Mathlib.LinearAlgebra.Matrix.SchurComplement
import Mathlib.LinearAlgebra.Matrix.GeneralLinearGroup.MvPolynomial

open Matrix
open scoped BigOperators

namespace AnisotropicBarriers

variable {ι : Type*} [Fintype ι] [DecidableEq ι]

/-- Averaging the directional derivative of any coordinate polynomial over
actual centered support values eliminates its linear term. -/
theorem planeCentered_expect_directional (L : planeLaw ι) (X : Matrix ι ι ℂ)
    (p : CoordinatePolynomial ι) :
    finiteLawExpect L.law (fun Y => coordinateEval X (directional (planeCentered L Y) p)) = 0 := by
  have hmean := planeCentered_expect_zero L
  unfold finiteLawExpect at hmean
  unfold finiteLawExpect
  change (∑ Y ∈ finiteLawSupport L.law, (L.law.weights Y : ℂ) *
    coordinateEval X (directional (planeCentered L Y) p)) = 0
  simp only [directional, map_sum, map_mul, coordinateEval, MvPolynomial.eval_C,
    Finset.mul_sum]
  rw [Finset.sum_comm]
  apply Finset.sum_eq_zero
  intro ij hij
  have he := congrFun (congrFun hmean ij.1) ij.2
  simp only [Matrix.sum_apply, Matrix.smul_apply, Matrix.zero_apply] at he
  simp only [Algebra.smul_def] at he
  simp only [← Finset.sum_mul, ← mul_assoc]
  have he' : (∑ Y ∈ finiteLawSupport L.law, (L.law.weights Y : ℂ) *
      planeCentered L Y ij.1 ij.2) = 0 := by
    change (∑ Y ∈ finiteLawSupport L.law, (algebraMap ℝ ℂ) (L.law.weights Y) *
      planeCentered L Y ij.1 ij.2) = 0
    exact he
  rw [he', zero_mul]

/-- The compressed determinant of every centered value is real. -/
theorem planeCentered_restricted_det_real (L : planeLaw ι) (Y : matrixModel ι) :
    star (planeRestrict L (planeCentered L Y)).det =
      (planeRestrict L (planeCentered L Y)).det := by
  rw [← Matrix.det_conjTranspose, (planeRestrict_centered_hermitian L Y).eq]

/-- The averaged complex determinant is exactly the negative actual variance. -/
theorem planeCentered_det_expect (L : planeLaw ι) (hd : L.dimension = 2) :
    finiteLawExpect L.law (fun Y => (planeRestrict L (planeCentered L Y)).det) =
      -(planeVarianceValue L : ℂ) := by
  have hreal : finiteLawExpect L.law (fun Y => (planeRestrict L (planeCentered L Y)).det) =
      ((finiteLawExpect L.law (fun Y => (planeRestrict L (planeCentered L Y)).det.re) : ℝ) : ℂ) := by
    unfold finiteLawExpect
    push_cast
    apply Finset.sum_congr rfl
    intro Y hY
    have hdet := planeCentered_restricted_det_real L Y
    have him := Complex.conj_eq_iff_im.mp hdet
    simp only [Algebra.smul_def, Complex.ofReal_mul]
    congr 1
    apply Complex.ext <;> simp [him]
  rw [hreal]
  simp [planeVarianceValue, hd]

/-- The two genuine plane-frame vectors. -/
noncomputable def planeDetAxis (L : planeLaw ι) (hd : L.dimension = 2) (a : Fin 2) : ι → ℂ :=
  fun i => L.frame i ((finCongr hd).symm a)

/-- The ambient determinant as an exact polynomial in all matrix entries. -/
noncomputable def planeDetPolynomial : CoordinatePolynomial ι :=
  Matrix.det (Matrix.of (fun i j : ι => MvPolynomial.X (i,j)))

theorem planeDetPolynomial_eval (X : Matrix ι ι ℂ) :
    coordinateEval X planeDetPolynomial = X.det := by
  rw [planeDetPolynomial, RingHom.map_det]
  congr 1
  ext i j
  simp [coordinateEval]

/-- The exact mixed diagonal cofactor for the two chosen frame columns. -/
noncomputable def planeMixedCofactor (L : planeLaw ι) (hd : L.dimension = 2)
    (X : Matrix ι ι ℂ) : ℂ :=
  let l := planeDetAxis L hd 0
  let r := planeDetAxis L hd 1
  coordinateEval X (directional (Matrix.vecMulVec l (star l))
    (directional (Matrix.vecMulVec r (star r)) planeDetPolynomial))

/-- Once the pointwise rank-two determinant expansion is available, averaging
uses the actual positive support and produces exactly the variance coefficient. -/
theorem planeDetTwo_of_expansion (L : planeLaw ι) (hd : L.dimension = 2)
    (X : Matrix ι ι ℂ)
    (hexp : ∀ Y ∈ finiteLawSupport L.law,
      (X - planeCentered L Y).det = X.det -
        coordinateEval X (directional (planeCentered L Y) planeDetPolynomial) +
        (planeRestrict L (planeCentered L Y)).det * planeMixedCofactor L hd X) :
    finiteLawExpect L.law (fun Y => (X - planeCentered L Y).det) =
      X.det - (planeVarianceValue L : ℂ) * planeMixedCofactor L hd X := by
  have ht : (∑ Y ∈ finiteLawSupport L.law, (L.law.weights Y : ℂ)) = 1 := by
    have ht' : (∑ Y ∈ finiteLawSupport L.law, L.law.weights Y) = 1 := by
      simpa [finiteLawSupport, Finsupp.sum] using L.law.total
    exact_mod_cast ht'
  have hlin := planeCentered_expect_directional L X planeDetPolynomial
  have hquad := planeCentered_det_expect L hd
  unfold finiteLawExpect at hlin hquad ⊢
  simp only [Algebra.smul_def] at hlin hquad ⊢
  change (∑ Y ∈ finiteLawSupport L.law, (L.law.weights Y : ℂ) *
    coordinateEval X (directional (planeCentered L Y) planeDetPolynomial)) = 0 at hlin
  change (∑ Y ∈ finiteLawSupport L.law, (L.law.weights Y : ℂ) *
    (planeRestrict L (planeCentered L Y)).det) = -(planeVarianceValue L : ℂ) at hquad
  change (∑ Y ∈ finiteLawSupport L.law, (L.law.weights Y : ℂ) *
    (X - planeCentered L Y).det) = _
  have heval : (∑ Y ∈ finiteLawSupport L.law, (L.law.weights Y : ℂ) *
      (X - planeCentered L Y).det) =
      (∑ Y ∈ finiteLawSupport L.law, (L.law.weights Y : ℂ) *
        (X.det - coordinateEval X (directional (planeCentered L Y) planeDetPolynomial) +
          (planeRestrict L (planeCentered L Y)).det * planeMixedCofactor L hd X)) := by
    apply Finset.sum_congr rfl
    intro Y hY
    rw [hexp Y hY]
  rw [heval]
  simp only [mul_add, mul_sub, Finset.sum_add_distrib, Finset.sum_sub_distrib,
    ← Finset.sum_mul, ← mul_assoc, ht, one_mul, hlin, hquad]
  ring


/-- The mixed diagonal cofactor for any two columns, independently of the law. -/
noncomputable def planeFrameCofactor (X : Matrix ι ι ℂ) (J : Matrix ι (Fin 2) ℂ) : ℂ :=
  let l := fun i => J i 0
  let r := fun i => J i 1
  coordinateEval X (directional (Matrix.vecMulVec l (star l))
    (directional (Matrix.vecMulVec r (star r)) planeDetPolynomial))

private theorem plane_two_det_one_add (M : Matrix (Fin 2) (Fin 2) ℂ) :
    (1 + M).det = 1 + M.trace + M.det := by
  simp [Matrix.det_fin_two, Matrix.trace, Fin.sum_univ_two, Matrix.add_apply]
  ring

private theorem plane_det_unit (X : Matrix ι ι ℂ) (hX : IsUnit X.det)
    (J : Matrix ι (Fin 2) ℂ) (B : Matrix (Fin 2) (Fin 2) ℂ) :
    (X + J*B*Jᴴ).det = X.det * (1 + ((Jᴴ*X⁻¹*J)*B).trace + (Jᴴ*X⁻¹*J).det * B.det) := by
  rw [Matrix.det_add_mul (J*B) Jᴴ hX, ← Matrix.mul_assoc (Jᴴ*X⁻¹),
    plane_two_det_one_add, Matrix.det_mul]

private theorem plane_det_line_unit (X : Matrix ι ι ℂ) (hX : IsUnit X.det)
    (J : Matrix ι (Fin 2) ℂ) (B : Matrix (Fin 2) (Fin 2) ℂ) (t : ℂ) :
    (X + t • (J*B*Jᴴ)).det =
      X.det + (X.det * ((Jᴴ*X⁻¹*J)*B).trace)*t + (X.det * (Jᴴ*X⁻¹*J).det * B.det)*t^2 := by
  have ht := plane_det_unit X hX J (t • B)
  simp only [Matrix.mul_smul, Matrix.smul_mul, Matrix.trace_smul, Matrix.det_smul,
    Fintype.card_fin, smul_eq_mul] at ht
  rw [ht]
  ring

omit [DecidableEq ι] in
private theorem plane_directional_of_quadratic (X H : Matrix ι ι ℂ)
    (p : CoordinatePolynomial ι) (c₀ c₁ c₂ : ℂ)
    (h : ∀ t : ℂ, coordinateEval (X + t • H) p = c₀ + c₁*t + c₂*t^2) :
    coordinateEval X (directional H p) = c₁ := by
  have hpoly : coordinateLine X H p =
      Polynomial.C c₀ + Polynomial.C c₁ * Polynomial.X + Polynomial.C c₂ * Polynomial.X^2 := by
    apply Polynomial.funext
    intro t
    simpa only [coordinateLine_eval, Polynomial.eval_add, Polynomial.eval_mul,
      Polynomial.eval_C, Polynomial.eval_X, Polynomial.eval_pow] using h t
  rw [← directional_coeff_one, hpoly]
  simp [Polynomial.coeff_add, Polynomial.coeff_C_mul]

omit [Fintype ι] [DecidableEq ι] in
private theorem plane_diag_push (J : Matrix ι (Fin 2) ℂ) (s t : ℂ) :
    J * Matrix.diagonal ![s,t] * Jᴴ =
      s • Matrix.vecMulVec (fun i => J i 0) (star (fun i => J i 0)) +
      t • Matrix.vecMulVec (fun i => J i 1) (star (fun i => J i 1)) := by
  ext i j
  simp [Matrix.mul_apply, Fin.sum_univ_two, Matrix.diagonal_apply, Matrix.vecMulVec,
    Matrix.conjTranspose_apply, smul_eq_mul]
  ring

private theorem plane_cofactor_unit (X : Matrix ι ι ℂ) (hX : IsUnit X.det)
    (J : Matrix ι (Fin 2) ℂ) : planeFrameCofactor X J = X.det * (Jᴴ * X⁻¹ * J).det := by
  let G := Jᴴ * X⁻¹ * J
  let P := Matrix.vecMulVec (fun i => J i 0) (star (fun i => J i 0))
  let Q := Matrix.vecMulVec (fun i => J i 1) (star (fun i => J i 1))
  have hdiag (s t : ℂ) : (X + s • P + t • Q).det =
      X.det * (1 + G 0 0*s + G 1 1*t + G.det*s*t) := by
    have h := plane_det_unit X hX J (Matrix.diagonal ![s,t])
    rw [plane_diag_push, ← add_assoc] at h
    change (X + s • P + t • Q).det = X.det * (1 + (G*Matrix.diagonal ![s,t]).trace +
      G.det * (Matrix.diagonal ![s,t]).det) at h
    rw [h, Matrix.det_diagonal, Fin.prod_univ_two]
    apply congrArg (fun z : ℂ => X.det * z)
    simp [Matrix.trace, Fin.sum_univ_two, Matrix.mul_apply, Matrix.diagonal_apply]
    ring
  have hfirst (s : ℂ) : coordinateEval (X + s • P) (directional Q planeDetPolynomial) =
      X.det * (G 1 1 + G.det * s) := by
    apply plane_directional_of_quadratic _ _ _ (X.det*(1+G 0 0*s)) _ 0
    intro t
    rw [planeDetPolynomial_eval, hdiag]
    ring
  change coordinateEval X (directional P (directional Q planeDetPolynomial)) = X.det * G.det
  apply plane_directional_of_quadratic _ _ _ (X.det*G 1 1) _ 0
  intro s
  rw [hfirst]
  ring

private theorem plane_expansion_unit (X : Matrix ι ι ℂ) (hX : IsUnit X.det)
    (J : Matrix ι (Fin 2) ℂ) (B : Matrix (Fin 2) (Fin 2) ℂ) :
    (X - J*B*Jᴴ).det = X.det - coordinateEval X (directional (J*B*Jᴴ) planeDetPolynomial)
      + B.det * planeFrameCofactor X J := by
  have hfirst : coordinateEval X (directional (J*B*Jᴴ) planeDetPolynomial) =
      X.det * ((Jᴴ*X⁻¹*J)*B).trace := by
    apply plane_directional_of_quadratic _ _ _ X.det _ (X.det * (Jᴴ*X⁻¹*J).det * B.det)
    intro t
    rw [planeDetPolynomial_eval]
    exact plane_det_line_unit X hX J B t
  rw [hfirst, plane_cofactor_unit X hX J]
  have h := plane_det_line_unit X hX J B (-1)
  rw [neg_one_smul, ← sub_eq_add_neg] at h
  rw [h]
  ring

private noncomputable def planeShiftedDet (H : Matrix ι ι ℂ) : CoordinatePolynomial ι :=
  Matrix.det (Matrix.of (fun i j : ι => MvPolynomial.X (i,j) - MvPolynomial.C (H i j)))

private theorem planeShiftedDet_eval (X H : Matrix ι ι ℂ) :
    coordinateEval X (planeShiftedDet H) = (X-H).det := by
  rw [planeShiftedDet, RingHom.map_det]
  congr 1
  ext i j
  simp [coordinateEval]

/-- The rank-two update identity holds for arbitrary complex backgrounds, frames, and
two-by-two coefficient matrices, including singular matrices in all three positions. -/
theorem planeDetPointwise (X : Matrix ι ι ℂ) (J : Matrix ι (Fin 2) ℂ)
    (B : Matrix (Fin 2) (Fin 2) ℂ) :
    (X - J*B*Jᴴ).det = X.det - coordinateEval X (directional (J*B*Jᴴ) planeDetPolynomial)
      + B.det * planeFrameCofactor X J := by
  let H := J*B*Jᴴ
  let l := fun i => J i 0
  let r := fun i => J i 1
  let M := directional (Matrix.vecMulVec l (star l))
    (directional (Matrix.vecMulVec r (star r)) planeDetPolynomial)
  have heval (Z : Matrix ι ι ℂ) :
      coordinateEval Z (planeDetPolynomial - directional H planeDetPolynomial + MvPolynomial.C B.det * M) =
        Z.det - coordinateEval Z (directional H planeDetPolynomial) + B.det * planeFrameCofactor Z J := by
    rw [map_add, map_sub, map_mul, planeDetPolynomial_eval]
    have hc : coordinateEval Z (MvPolynomial.C B.det) = B.det := by simp [coordinateEval]
    rw [hc]
    rfl
  have hid : planeShiftedDet H =
      planeDetPolynomial - directional H planeDetPolynomial + MvPolynomial.C B.det * M := by
    apply MvPolynomial.eq_of_eval_eq_on_gl
    intro g
    change coordinateEval (g : Matrix ι ι ℂ) (planeShiftedDet H) = coordinateEval _ _
    rw [planeShiftedDet_eval, heval]
    exact plane_expansion_unit _ (isUnit_iff_ne_zero.mpr g.det_ne_zero) J B
  rw [← heval X, ← hid, planeShiftedDet_eval]

theorem planeCentered_det_expansion (L : planeLaw ι) (hd : L.dimension=2) (X : Matrix ι ι ℂ)
    (Y : matrixModel ι) (hY : Y ∈ finiteLawSupport L.law) :
    (X - planeCentered L Y).det = X.det -
      coordinateEval X (directional (planeCentered L Y) planeDetPolynomial) +
      (planeRestrict L (planeCentered L Y)).det * planeMixedCofactor L hd X := by
  cases L with
  | mk law k hk J hJ hs =>
    change k = 2 at hd
    subst k
    let L : planeLaw ι := ⟨law, 2, hk, J, hJ, hs⟩
    have hr := planeCentered_reconstruct L Y hY
    have hp := planeDetPointwise X J (planeRestrict L (planeCentered L Y))
    change J * planeRestrict L (planeCentered L Y) * Jᴴ = planeCentered L Y at hr
    rw [hr] at hp
    exact hp

/-- The determinant identity for a centered two-plane law, for every complex background. -/
theorem planeDetTwo (L : planeLaw ι) (hd : L.dimension = 2) (X : Matrix ι ι ℂ) :
    finiteLawExpect L.law (fun Y => (X - planeCentered L Y).det) =
      X.det - (planeVarianceValue L : ℂ) * planeMixedCofactor L hd X :=
  planeDetTwo_of_expansion L hd X (planeCentered_det_expansion L hd X)

/-- The two-column matrix containing the original frame in the `Fin 2` coordinates. -/
noncomputable def planeDetFrame (L : planeLaw ι) (hd : L.dimension = 2) : Matrix ι (Fin 2) ℂ :=
  fun i a => planeDetAxis L hd a i

theorem planeDetFrame_projection (L : planeLaw ι) (hd : L.dimension = 2) :
    planeDetFrame L hd * (planeDetFrame L hd)ᴴ = planeProjection L := by
  cases L with
  | mk law k hk J hJ hs =>
    change k = 2 at hd
    subst k
    rfl

/-- Specializing to B=I reads off the intrinsic cofactor from the projection update. -/
theorem planeFrameCofactor_eq_of_projection (X : Matrix ι ι ℂ) (J K : Matrix ι (Fin 2) ℂ)
    (h : J*Jᴴ = K*Kᴴ) : planeFrameCofactor X J = planeFrameCofactor X K := by
  have hJ := planeDetPointwise X J 1
  have hK := planeDetPointwise X K 1
  simp only [Matrix.mul_one, Matrix.det_one, one_mul] at hJ hK
  rw [h] at hJ
  exact add_left_cancel (hJ.symm.trans hK)

/-- Any orthonormal basis for the same plane gives the same averaged identity. -/
theorem planeDetTwo_anyFrame (L : planeLaw ι) (hd : L.dimension = 2) (X : Matrix ι ι ℂ)
    (K : Matrix ι (Fin 2) ℂ) (hK : K*Kᴴ = planeProjection L) :
    finiteLawExpect L.law (fun Y => (X - planeCentered L Y).det) =
      X.det - (planeVarianceValue L : ℂ) * planeFrameCofactor X K := by
  rw [planeDetTwo L hd]
  change X.det - _ * planeFrameCofactor X (planeDetFrame L hd) = _
  rw [planeFrameCofactor_eq_of_projection X _ K ((planeDetFrame_projection L hd).trans hK.symm)]

/-- Reweighting is unrestricted on the old support, including weights equal to zero. -/
theorem planeDetTwo_reweight (L : planeLaw ι) (hd : L.dimension = 2)
    (q : finiteLaw ↥L.law.weights.support) (X : Matrix ι ι ℂ) :
    finiteLawExpect (planeReweight L q).law (fun Y => (X - planeCentered (planeReweight L q) Y).det) =
      X.det - (planeVarianceValue (planeReweight L q) : ℂ) * planeMixedCofactor (planeReweight L q) hd X :=
  planeDetTwo (planeReweight L q) hd X

private theorem plane_zero_directional (H : Matrix (Fin 2) (Fin 2) ℂ) :
    coordinateEval 0 (directional H planeDetPolynomial) = 0 := by
  apply plane_directional_of_quadratic _ _ _ 0 0 H.det
  intro t
  simp [planeDetPolynomial_eval, mul_comm]

theorem planeFrameCofactor_two_identity :
    planeFrameCofactor (0 : Matrix (Fin 2) (Fin 2) ℂ) 1 = 1 := by
  have h := planeDetPointwise (0 : Matrix (Fin 2) (Fin 2) ℂ) 1 1
  simpa [plane_zero_directional, Matrix.det_neg] using h.symm

/-- At the singular background X=0 the fair Hermitian law on opposite, genuinely
off-diagonal matrices has variance 1 and mean determinant -1.  Deleting its second atom
gives variance 0 and mean determinant 0. -/
theorem planeDetTwo_offDiagonal_witness :
    ∃ (L : planeLaw (Fin 2)) (a b : ↥L.law.weights.support), L.dimension = 2 ∧ planeCondition L ∧
      a ≠ b ∧ planeCentered L a.val 0 1 = 1 ∧ planeCentered L b.val 0 1 = -1 ∧
      planeVarianceValue L = 1 ∧
      finiteLawExpect L.law (fun Y => ((0 : Matrix (Fin 2) (Fin 2) ℂ) - planeCentered L Y).det) = -1 ∧
      (planeReweight L (Convexity.StdSimplex.single a)).law.weights b.val = 0 ∧
      planeVarianceValue (planeReweight L (Convexity.StdSimplex.single a)) = 0 ∧
      finiteLawExpect (planeReweight L (Convexity.StdSimplex.single a)).law
        (fun Y => ((0 : Matrix (Fin 2) (Fin 2) ℂ) -
          planeCentered (planeReweight L (Convexity.StdSimplex.single a)) Y).det) = 0 := by
  classical
  let D : Matrix (Fin 2) (Fin 2) ℂ := !![0,1;1,0]
  have hD : D.IsHermitian := by
    ext i j
    fin_cases i <;> fin_cases j <;> simp [D, Matrix.conjTranspose_apply]
  let A : matrixModel (Fin 2) := ⟨D, hD⟩
  let B : matrixModel (Fin 2) := ⟨-D, hD.neg⟩
  have hne : A ≠ B := by
    intro h
    have h' := congrArg (fun w : matrixModel (Fin 2) => w.val 0 1) h
    norm_num [A,B,D] at h'
  let p : finiteLaw (matrixModel (Fin 2)) := Convexity.StdSimplex.duple A B
    (by norm_num : (0:ℝ) ≤ 1/2) (by norm_num : (0:ℝ) ≤ 1/2) (by norm_num)
  have hs : finiteLawSupport p = {A,B} := finiteLawDuple_support hne (by norm_num) (by norm_num) (by norm_num)
  let L : planeLaw (Fin 2) := ⟨p, 2, by decide, 1, by simp, by intros; simp⟩
  let a : ↥L.law.weights.support := ⟨A, by change A ∈ finiteLawSupport p; simp [hs]⟩
  let b : ↥L.law.weights.support := ⟨B, by change B ∈ finiteLawSupport p; simp [hs]⟩
  have havg {M : Type} [AddCommMonoid M] [Module ℝ M] (f : matrixModel (Fin 2) → M) :
      finiteLawExpect p f = (1/2 : ℝ) • f A + (1/2 : ℝ) • f B := by
    rw [finiteLawExpect, hs]
    simp [p, Convexity.StdSimplex.duple, Finsupp.single_apply, hne, hne.symm]
  have hm : planeMean L = 0 := by
    change finiteLawExpect p Subtype.val = 0
    rw [havg]
    change (1/2 : ℝ) • D + (1/2 : ℝ) • (-D) = 0
    simp
  have hA : planeCentered L A = D := by simp [planeCentered, hm, A]
  have hB : planeCentered L B = -D := by simp [planeCentered, hm, B]
  have hr (T : Matrix (Fin 2) (Fin 2) ℂ) : planeRestrict L T = T := by
    change (1 : Matrix (Fin 2) (Fin 2) ℂ)ᴴ * T * 1 = T
    simp
  have hd : D.det = -1 := by norm_num [D, Matrix.det_fin_two]
  have hvar : planeVarianceValue L = 1 := by
    change -finiteLawExpect p (fun Y => (planeRestrict L (planeCentered L Y)).det.re) = 1
    rw [havg, hA, hB, hr, hr]
    norm_num [Matrix.det_neg, hd]
  have hcondition : planeCondition L := by
    intro _ Y hY Z hZ
    have hy : Y=A ∨ Y=B := by simpa [L, hs] using hY
    have hz : Z=A ∨ Z=B := by simpa [L, hs] using hZ
    rw [hr, Matrix.det_fin_two]
    rcases hy with rfl | rfl <;> rcases hz with rfl | rfl <;>
      norm_num [A, B, D, Matrix.sub_apply]
  let R := planeReweight L (Convexity.StdSimplex.single a)
  have hR : R.law = Convexity.StdSimplex.single A := finiteLawReweight_single L.law a
  have hmu : planeMean R = A.val := by rw [planeMean, hR, finiteLawExpect_single]
  have hc : planeCentered R A = 0 := by simp [planeCentered, hmu]
  refine ⟨L, a, b, rfl, hcondition, fun h => hne (congrArg Subtype.val h),
    ?_, ?_, hvar, ?_, ?_, ?_, ?_⟩
  · change planeCentered L A 0 1 = 1
    rw [hA]
    simp [D]
  · change planeCentered L B 0 1 = -1
    rw [hB]
    simp [D]
  · rw [planeDetTwo L rfl, hvar]
    change (0 : Matrix (Fin 2) (Fin 2) ℂ).det - (↑(1:ℝ) : ℂ) * planeFrameCofactor 0 1 = -1
    simp [planeFrameCofactor_two_identity]
  · change R.law.weights B = 0
    rw [hR]
    simp [Convexity.StdSimplex.single, hne]
  · change -finiteLawExpect R.law (fun Y => (planeRestrict R (planeCentered R Y)).det.re) = 0
    rw [hR, finiteLawExpect_single, hc]
    change -(((1 : Matrix (Fin 2) (Fin 2) ℂ)ᴴ * 0 * 1).det.re) = 0
    simp
  · change finiteLawExpect R.law (fun Y => ((0 : Matrix (Fin 2) (Fin 2) ℂ) - planeCentered R Y).det) = 0
    rw [hR, finiteLawExpect_single, hc]
    simp

/-- A genuinely nonreal Hermitian off-diagonal update at a singular background. -/
theorem planeDetTwo_nonreal_witness :
    ∃ B : Matrix (Fin 2) (Fin 2) ℂ, B.IsHermitian ∧ B 0 1 = Complex.I ∧ B.det = -1 ∧
      ((0 : Matrix (Fin 2) (Fin 2) ℂ) - B).det =
        (0 : Matrix (Fin 2) (Fin 2) ℂ).det -
          coordinateEval (0 : Matrix (Fin 2) (Fin 2) ℂ) (directional B planeDetPolynomial) +
            B.det * planeFrameCofactor (0 : Matrix (Fin 2) (Fin 2) ℂ) 1 := by
  let B : Matrix (Fin 2) (Fin 2) ℂ := !![0, Complex.I; -Complex.I, 0]
  have hb : B.IsHermitian := by
    ext i j
    fin_cases i <;> fin_cases j <;> simp [B, Matrix.conjTranspose_apply]
  refine ⟨B, hb, ?_, ?_, ?_⟩
  · simp [B]
  · simp [B, Matrix.det_fin_two]
  · simpa using planeDetPointwise (0 : Matrix (Fin 2) (Fin 2) ℂ) 1 B

end AnisotropicBarriers
