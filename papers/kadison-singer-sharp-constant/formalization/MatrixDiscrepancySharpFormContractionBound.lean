import MatrixDiscrepancyPrimitiveWeakSignAtBidegree21
import Mathlib.Tactic.FieldSimp
import MatrixDiscrepancyGradientRangeUnderContractions
import MatrixDiscrepancyPositivePseudoinverseAndRange
import MatrixDiscrepancyFirstWedgeDerivativeIdentity
import MatrixDiscrepancySecondWedgeDerivativeIdentity
import MatrixDiscrepancyThirdWedgeDerivativeIdentity
import MatrixDiscrepancyPseudoinversePrimitiveProjection
import MatrixDiscrepancyAnnihilatorExteriorQuotient
import MatrixDiscrepancyPureLowerPullbackAndPrimitiveComplement

open Matrix Module
open scoped ComplexOrder BigOperators

namespace AnisotropicBarriers
noncomputable section
open RankOneRestriction

set_option maxHeartbeats 1700000

private def contractionPair {d : ℕ} (Ω x y : FormAlgebra d) : ℂ :=
  formTopCoefficient d ((Complex.I • (x * formConj d y)) * Ω)

private theorem contractionEven_comm {d p q r : ℕ} {Ω x : FormAlgebra d}
    (hΩ : Ω ∈ forms d r r) (hx : x ∈ forms d p q) : Ω*x=x*Ω := by
  have h : Even ((p+q)*(r+r)) := (show Even (r+r) from ⟨r,rfl⟩).mul_left _
  simpa only [h.neg_one_pow,one_smul] using forms_graded_comm hΩ hx

private theorem contractionPair_rep {d r : ℕ} (Ω : forms d r r) (x y : forms d 2 1) :
    contractionPair Ω.val x.val y.val = -hrRepresentative Ω.val 1 x y := by
  change formTopCoefficient d ((Complex.I • (x.val*formConj d y.val))*Ω.val) =
    -(liHRSign 2 1 * formTopCoefficient d (Ω.val*x.val*formConj d y.val*1))
  have hc := contractionEven_comm Ω.property (wedge_mem_forms x.property (formConj_mem_forms y.property))
  rw [smul_mul_assoc,map_smul,smul_eq_mul,←hc,←mul_assoc,mul_one,liHRSign_two_one,neg_mul,neg_neg]

private theorem contractionPair_herm {d r : ℕ} (Ω : forms d r r)
    (hΩ : formConj d Ω.val=Ω.val) (x y : forms d 2 1) :
    star (contractionPair Ω.val x.val y.val) = contractionPair Ω.val y.val x.val := by
  rw [contractionPair_rep,contractionPair_rep,star_neg,
    hrRepresentative_hermitian hΩ (map_one _) x y]

private theorem contractionPair_sub {d : ℕ} (Ω x y : FormAlgebra d) :
    contractionPair Ω (x-y) (x-y) =
      contractionPair Ω x x - contractionPair Ω x y -
        contractionPair Ω y x + contractionPair Ω y y := by
  unfold contractionPair
  simp only [map_sub,sub_mul,mul_sub,smul_sub]
  ring

private theorem contractionAlpha_mem {d : ℕ} (c : Fin d → ℂ) :
    formAlpha c ∈ forms d 1 0 :=
  Submodule.sum_mem _ fun i _ => Submodule.smul_mem _ _ (dz_mem_forms i)

private theorem contractionPair_one {d r n : ℕ} (Θ : forms d r r)
    (W : forms d 1 1) (hW : formConj d W.val=W.val) (b x : FormAlgebra d)
    (hx : formConj d x ∈ forms d 0 1) :
    contractionPair (Θ.val*W.val^n) b (W.val*x) =
      formTopCoefficient d ((Complex.I • (b*formConj d x))*(Θ.val*W.val^(n+1))) := by
  have hCW := pureLower_even_comm W Θ
  have hCX := contractionEven_comm W.property hx
  unfold contractionPair
  rw [map_mul (formConj d) W.val x,hW,hCX,←mul_assoc b,smul_mul_assoc]
  congr 1
  calc
    _ = (Complex.I • (b*formConj d x)) * (W.val*Θ.val) * W.val^n := by simp only [smul_mul_assoc,mul_assoc]
    _ = _ := by rw [hCW,pow_succ']; simp only [mul_assoc]

private theorem contractionPair_two {d r n : ℕ} (Θ : forms d r r)
    (W : forms d 1 1) (hW : formConj d W.val=W.val) (x : FormAlgebra d)
    (hx : x ∈ forms d 1 0) :
    contractionPair (Θ.val*W.val^n) (W.val*x) (W.val*x) =
      formTopCoefficient d ((Complex.I • (x*formConj d x))*(Θ.val*W.val^(n+2))) := by
  have hCW := pureLower_even_comm W Θ
  have hCX := contractionEven_comm W.property hx
  have hCY := contractionEven_comm W.property (formConj_mem_forms hx)
  have hxy : (W.val*x)*(W.val*formConj d x) =
      (x*formConj d x)*(W.val*W.val) := by
    calc
      _ = (x*W.val)*(formConj d x*W.val) := by rw [hCX,hCY]
      _ = x*(W.val*formConj d x)*W.val := by simp only [mul_assoc]
      _ = _ := by rw [hCY]; simp only [mul_assoc]
  have hww : (W.val*W.val)*Θ.val=Θ.val*(W.val*W.val) := by
    calc
      _ = W.val*(W.val*Θ.val) := mul_assoc _ _ _
      _ = W.val*(Θ.val*W.val) := congrArg (W.val*·) hCW
      _ = (W.val*Θ.val)*W.val := (mul_assoc _ _ _).symm
      _ = _ := by rw [hCW,mul_assoc]
  unfold contractionPair
  rw [map_mul (formConj d) W.val x,hW,hxy,smul_mul_assoc]
  congr 1
  calc
    _ = (Complex.I • (x*formConj d x))*((W.val*W.val)*Θ.val)*W.val^n := by simp only [smul_mul_assoc,mul_assoc]
    _ = _ := by rw [hww,pow_succ',pow_succ']; simp only [mul_assoc]

private theorem contraction_pair_real_sub {d r : ℕ} (Ω x y : FormAlgebra d)
    (hΩ : Ω ∈ forms d r r) (hr : formConj d Ω = Ω)
    (hx : x ∈ forms d 2 1) (hy : y ∈ forms d 2 1) :
    (contractionPair Ω (x-y) (x-y)).re = (contractionPair Ω x x).re -
      2 * (contractionPair Ω x y).re + (contractionPair Ω y y).re := by
  have hh := congrArg Complex.re (contractionPair_herm (d:=d) (r:=r) ⟨Ω,hΩ⟩ hr ⟨x,hx⟩ ⟨y,hy⟩)
  change (contractionPair Ω x y).re = (contractionPair Ω y x).re at hh
  rw [contractionPair_sub]
  simp only [Complex.add_re, Complex.sub_re, ← hh]
  ring

private theorem contraction_expansion_pairing {d n : ℕ} (T : List (matrixModel (Fin d)))
    (X : matrixModel (Fin d)) (M : Fin d → Matrix (Fin d) (Fin d) ℂ) (c : Fin d → ℂ) :
    let Θ := wedgePrefix (T.map Subtype.val) * matrixForm X.val ^ n
    let b := formBeta M
    let a := matrixForm X.val * formAlpha c
    (contractionPair Θ (b-a) (b-a)).re = (contractionPair Θ b b).re -
      2 * (contractionPair Θ b a).re + (contractionPair Θ a a).re := by
  intro Θ b a
  apply contraction_pair_real_sub (d:=d) (r:=T.length+n) Θ b a
  · exact wedge_mem_forms (d:=d) (p:=T.length) (q:=T.length) (r:=n) (s:=n)
      (factors T).property (formPower11_mem (matrix11 X) n)
  · change formConj d ((factors T).val * matrixForm X.val ^ n) =
      (factors T).val * matrixForm X.val ^ n
    rw [map_mul (formConj d), factors_real, map_pow (formConj d), formConj_matrixForm_hermitian X]
  · exact formBeta_mem M
  · exact wedge_mem_forms (d:=d) (p:=1) (q:=1) (r:=1) (s:=0)
      (matrixForm_mem_forms X.val) (contractionAlpha_mem c)

private theorem contraction_expansion_cross {d n : ℕ} (T : List (matrixModel (Fin d)))
    (hd : T.length+(n+3)=d) (X : matrixModel (Fin d))
    (M : Fin d → Matrix (Fin d) (Fin d) ℂ) (c : Fin d → ℂ) :
    contractionPair (wedgePrefix (T.map Subtype.val) * matrixForm X.val ^ n) (formBeta M)
      (matrixForm X.val * formAlpha c) =
      ((n+1).factorial : ℂ) * (star c ⬝ᵥ formSecondVector (T.map Subtype.val) X.val M) := by
  have he := contractionPair_one (d:=d) (r:=T.length) (n:=n) (factors T) (matrix11 X)
    (formConj_matrixForm_hermitian X) (formBeta M) (formAlpha c) (formAlpha_conj_mem c)
  have hf := formSecond (d:=d) (n:=n+1) (T.map Subtype.val)
    (by rw [List.length_map]; omega) X.val M c
  exact he.trans hf

private theorem contraction_expansion_first {d n : ℕ} (T : List (matrixModel (Fin d)))
    (hd : T.length+(n+3)=d) (X : matrixModel (Fin d)) (c : Fin d → ℂ) :
    contractionPair (wedgePrefix (T.map Subtype.val) * matrixForm X.val ^ n)
      (matrixForm X.val * formAlpha c) (matrixForm X.val * formAlpha c) =
      ((n+2).factorial : ℂ) *
        (star c ⬝ᵥ (matrixGradient X.val (iteratedDirectional (T.map Subtype.val) coordinateDeterminant) *ᵥ c)) := by
  have he := contractionPair_two (d:=d) (r:=T.length) (n:=n) (factors T) (matrix11 X)
    (formConj_matrixForm_hermitian X) (formAlpha c) (contractionAlpha_mem c)
  have hf := formFirst (d:=d) (n:=n+2) (T.map Subtype.val) (by rw [List.length_map]; omega) X.val c c
  exact he.trans hf



private theorem contraction_wedge_expansion {d n : ℕ} (T : List (matrixModel (Fin d)))
    (hd : T.length+(n+3)=d) (X : matrixModel (Fin d))
    (M : Fin d → Matrix (Fin d) (Fin d) ℂ) (c : Fin d → ℂ) :
    let A := T.map Subtype.val
    let H := matrixGradient X.val (iteratedDirectional A coordinateDeterminant)
    let v := formSecondVector A X.val M
    let Ω := wedgePrefix A * matrixForm X.val^n
    let γ := formBeta M - matrixForm X.val * formAlpha c
    (contractionPair Ω γ γ).re =
      (n.factorial:ℝ)*(formThirdScalar A X.val M).re -
        2*((n+1).factorial:ℝ)*(star c ⬝ᵥ v).re +
        ((n+2).factorial:ℝ)*(star c ⬝ᵥ H *ᵥ c).re := by
  intro A H v Ω γ
  have e := contraction_expansion_pairing (d:=d) (n:=n) T X M c
  have hbb : contractionPair Ω (formBeta M) (formBeta M) =
      (n.factorial : ℂ) * formThirdScalar A X.val M := by
    exact formThird (d:=d) (n:=n) A (by simpa only [A,List.length_map] using hd) X.val M
  have hba := contraction_expansion_cross (d:=d) (n:=n) T hd X M c
  have haa := contraction_expansion_first (d:=d) (n:=n) T hd X c
  have hRe (k : ℕ) (z : ℂ) : ((k:ℂ)*z).re = (k:ℝ)*z.re := by
    rw [← Complex.ofReal_natCast,Complex.re_ofReal_mul]
  change (contractionPair Ω γ γ).re = _
  calc
    _ = (contractionPair Ω (formBeta M) (formBeta M)).re -
        2 * (contractionPair Ω (formBeta M) (matrixForm X.val * formAlpha c)).re +
        (contractionPair Ω (matrixForm X.val * formAlpha c) (matrixForm X.val * formAlpha c)).re := e
    _ = _ := by
      rw [hbb, show contractionPair Ω (formBeta M) (matrixForm X.val * formAlpha c) =
        ((n+1).factorial:ℂ) * (star c ⬝ᵥ v) from hba,
        show contractionPair Ω (matrixForm X.val * formAlpha c) (matrixForm X.val * formAlpha c) =
          ((n+2).factorial:ℂ) * (star c ⬝ᵥ H *ᵥ c) from haa]
      simp only [hRe]
      ring

end
end AnisotropicBarriers


open Matrix
open scoped ComplexOrder

namespace AnisotropicBarriers

noncomputable section

private theorem contraction_inverse_energy {ι : Type*} [Fintype ι] [DecidableEq ι]
    (H : matrixModel ι) (v : ι → ℂ) (hRange : ∃ w, H.val*ᵥw=v) (a : ℝ) :
    let z := mpInverse H *ᵥ v
    let c := ((a⁻¹:ℝ):ℂ) • z
    let e := (star v ⬝ᵥ z).re
    (star c ⬝ᵥ v).re = a⁻¹*e ∧
      (star c ⬝ᵥ H.val *ᵥ c).re = (a⁻¹)^2*e := by
  dsimp only
  let z := mpInverse H *ᵥ v
  let c := ((a⁻¹:ℝ):ℂ) • z
  have hz : H.val *ᵥ z = v := mpInverse_range H v hRange
  have hEnergy : star z ⬝ᵥ v = star v ⬝ᵥ z := by
    have h := mpInverse_quadratic_complex H v hRange
    change star z ⬝ᵥ H.val *ᵥ z = star v ⬝ᵥ z at h
    rwa [hz] at h
  have hstar : star c = ((a⁻¹:ℝ):ℂ) • star z := by
    change star (((a⁻¹:ℝ):ℂ) • z) = _
    rw [star_smul,Complex.star_def,Complex.conj_ofReal]
  have hmul : H.val *ᵥ c = ((a⁻¹:ℝ):ℂ) • v := by
    change H.val *ᵥ (((a⁻¹:ℝ):ℂ) • z) = _
    rw [Matrix.mulVec_smul,hz]
  constructor
  · change (star c ⬝ᵥ v).re = a⁻¹*(star v ⬝ᵥ z).re
    rw [hstar,smul_dotProduct,smul_eq_mul,hEnergy,Complex.re_ofReal_mul]
  · change (star c ⬝ᵥ H.val *ᵥ c).re = (a⁻¹)^2*(star v ⬝ᵥ z).re
    rw [hstar,hmul,smul_dotProduct,dotProduct_smul,smul_eq_mul,smul_eq_mul,hEnergy,
      Complex.re_ofReal_mul,Complex.re_ofReal_mul]
    ring

private theorem contraction_factorial_ratio (n : ℕ) (S E : ℝ)
    (h : (n.factorial:ℝ)*S -
      2*((n+1).factorial:ℝ)*((n+2:ℝ)⁻¹*E) +
      ((n+2).factorial:ℝ)*(((n+2:ℝ)⁻¹)^2*E)≤0) :
    S ≤ (n+1:ℝ)/(n+2:ℝ)*E := by
  have hf : 0<(n.factorial:ℝ) := by exact_mod_cast Nat.factorial_pos n
  have ha : (n+2:ℝ)≠0 := by positivity
  have h₁ : ((n+1).factorial:ℝ)=(n+1:ℝ)*(n.factorial:ℝ) := by
    rw [Nat.factorial_succ]
    push_cast
    rfl
  have h₂ : ((n+2).factorial:ℝ)=(n+2:ℝ)*(n+1:ℝ)*(n.factorial:ℝ) := by
    rw [show (n+2).factorial = (n+2)*(n+1).factorial from Nat.factorial_succ (n+1)]
    push_cast
    rw [h₁]
    ring
  have hq : (n.factorial:ℝ)*S -
      2*((n+1).factorial:ℝ)*((n+2:ℝ)⁻¹*E) +
      ((n+2).factorial:ℝ)*(((n+2:ℝ)⁻¹)^2*E) =
        (n.factorial:ℝ)*(S-(n+1:ℝ)/(n+2:ℝ)*E) := by
    rw [h₁,h₂]
    field_simp [ha]
    ring
  rw [hq] at h
  by_contra! hS
  have hpos := mul_pos hf (sub_pos.mpr hS)
  linarith

end
end AnisotropicBarriers


namespace AnisotropicBarriers

noncomputable section
open RankOneRestriction

set_option maxHeartbeats 2200000

private def ContractionSignInput : Prop :=
  ∀ {d n : ℕ} (E X : matrixModel (Fin d)), E.val.PosDef →
    ∀ T : List (matrixModel (Fin d)),
      (∀ A∈T, A.val.PosSemidef) →
      (factors T).val≠0 → T.length+(n+3)=d → X∈liPrefixCone E T →
      ∀ γ : forms d 2 1,
        γ.val*((factors T).val*matrixForm X.val^n)*matrixForm X.val=0 →
        (formTopCoefficient d ((Complex.I • (γ.val*formConj d γ.val))*
          ((factors T).val*matrixForm X.val^n))).re≤0

private theorem contraction_gradient_directional {d : ℕ}
    (X M : Matrix (Fin d) (Fin d) ℂ) (p : CoordinatePolynomial (Fin d)) :
    matrixGradientDirectional X M p = matrixGradient X (directional M p) := by
  ext i j
  change coordinateEval X (directional M (MvPolynomial.pderiv (j,i) p)) =
    coordinateEval X (MvPolynomial.pderiv (j,i) (directional M p))
  congr 1
  simp only [directional,map_sum,MvPolynomial.pderiv_C_mul]
  apply Finset.sum_congr rfl
  intro a _
  rw [MvPolynomial.pderiv_comm]

private theorem contraction_vector_eq {d : ℕ}
    (T : List (Matrix (Fin d) (Fin d) ℂ)) (X : Matrix (Fin d) (Fin d) ℂ)
    (M : Fin d → Matrix (Fin d) (Fin d) ℂ) :
    formSecondVector T X M = matrixGradientContraction X (iteratedDirectional T coordinateDeterminant) M := by
  funext i
  rw [formSecondVector_apply]
  simp only [matrixGradientContraction,contraction_gradient_directional]

private theorem contraction_cone_closed {d : ℕ}
    (C : coneModel (Fin d)) (T : List (Matrix (Fin d) (Fin d) ℂ))
    (hT : ∀ A∈T, A.PosSemidef) (hC : C.polynomial=iteratedDirectional T coordinateDeterminant)
    (he : C.direction=determinantDirection) :
    ∀ Z : matrixModel (Fin d), Z.val.PosSemidef → Z∈hyperbolicClosedCone C := by
  have hD : determinantPolynomial (ι:=Fin d)=coordinateDeterminant := rfl
  rcases (gardDerivative (ι:=Fin d)).2 T hT with hz | ⟨D,hDp,_,hDe,_,hcl,_,_⟩
  · rw [hD,←hC] at hz
    have hp := C.direction_positive
    simp [hz] at hp
  have hCone : hyperbolicOpenCone C=hyperbolicOpenCone D := by
    ext X
    simp only [mem_hyperbolicOpenCone_iff,hC,hDp,hD,he,hDe]
  intro Z hZ
  change Z∈closure (hyperbolicOpenCone C)
  rw [hCone]
  exact hcl Z hZ

private theorem contraction_hermitian_prefix {d : ℕ}
    (T : List (Matrix (Fin d) (Fin d) ℂ)) (hT : ∀ A∈T, A.PosSemidef) :
    ∃ P : List (matrixModel (Fin d)), P.map Subtype.val=T ∧ ∀ A∈P, A.val.PosSemidef := by
  induction T with
  | nil => exact ⟨[],rfl,by simp⟩
  | cons A T ih =>
    have hA := hT A (by simp)
    obtain ⟨P,hP,hPSD⟩ := ih (fun B hB => hT B (List.mem_cons_of_mem _ hB))
    let A' : matrixModel (Fin d) := ⟨A,hA.isHermitian⟩
    refine ⟨A'::P,by simp only [List.map_cons,hP]; rfl,fun B hb => ?_⟩
    rcases List.mem_cons.mp hb with h|h
    · subst B
      exact hA
    · exact hPSD B h

private theorem contraction_core (hSign : ContractionSignInput) {d n : ℕ}
    (T : List (Matrix (Fin d) (Fin d) ℂ)) (hD : T.length+(n+3)=d)
    (hT : ∀ A∈T, A.PosSemidef)
    (C : coneModel (Fin d)) (hC : C.polynomial=iteratedDirectional T coordinateDeterminant)
    (he : C.direction=determinantDirection) (X : matrixModel (Fin d))
    (hX : X∈hyperbolicOpenCone C) (M : Fin d → Matrix (Fin d) (Fin d) ℂ) :
    let H : matrixModel (Fin d) :=
      ⟨matrixGradient X.val C.polynomial,matrixGradient_isHermitian X C.polynomial C.realRestriction⟩
    let v := formSecondVector T X.val M
    H.val.PosSemidef ∧ v ∈ LinearMap.range H.val.mulVecLin ∧
      (formThirdScalar T X.val M).re ≤
        (n+1:ℝ)/(n+2:ℝ) * (star v ⬝ᵥ mpInverse H *ᵥ v).re := by
  dsimp only
  let H : matrixModel (Fin d) :=
    ⟨matrixGradient X.val C.polynomial,matrixGradient_isHermitian X C.polynomial C.realRestriction⟩
  let v := formSecondVector T X.val M
  let c : Fin d → ℂ := (((n+2:ℕ):ℂ)⁻¹) • (mpInverse H *ᵥ v)
  have hGrad := gradientRange C (contraction_cone_closed C T hT hC he) X hX M
  have hv : v = matrixGradientContraction X.val C.polynomial M := by
    rw [hC]
    exact contraction_vector_eq T X.val M
  have hRange : v ∈ LinearMap.range H.val.mulVecLin := hv.symm ▸ hGrad.2
  refine ⟨hGrad.1,hRange,?_⟩
  have hRv : ∃ w,H.val*ᵥw=v := LinearMap.mem_range.mp hRange
  obtain ⟨P,hP,hPSD⟩ := contraction_hermitian_prefix T hT
  have hlen : P.length=T.length := by
    have h := congrArg List.length hP
    simpa only [List.length_map] using h
  have hpoly : C.polynomial=liPrefixPolynomial P := by
    unfold liPrefixPolynomial
    rw [hP]
    exact hC
  have hnonzero : (factors P).val≠0 := by
    intro hz
    have h := (liPrefixPolynomial_eq_zero_iff P (by omega)).mpr hz
    have hpos := C.direction_positive
    rw [hpoly,h] at hpos
    simp at hpos
  let E := determinantDirection (ι:=Fin d)
  have hE : E.val.PosDef := Matrix.PosDef.one
  have hXP : X∈liPrefixCone E P := by
    rw [liPrefixCone_eq_hyperbolic E P (by omega) C hpoly he]
    exact hX
  have hW : (factors P).val=wedgePrefix T := by
    change wedgePrefix (P.map Subtype.val) = _
    rw [hP]
  have hprim := primitiveSubtract T hD hT C hC he X hX M
  let γ : forms d 2 1 := ⟨formBeta M - matrixForm X.val * formAlpha c,hprim.1⟩
  have hp : γ.val * ((factors P).val*matrixForm X.val^n)*matrixForm X.val=0 := by
    rw [hW]
    exact hprim.2
  have hsign := hSign E X hE P hPSD hnonzero (by omega) hXP γ hp
  have hExpand := contraction_wedge_expansion (n:=n) P (by omega) X M c
  dsimp only at hExpand
  rw [hP,←hC] at hExpand
  change (contractionPair (wedgePrefix T*matrixForm X.val^n) γ.val γ.val).re =
    (n.factorial:ℝ)*(formThirdScalar T X.val M).re -
      2*((n+1).factorial:ℝ)*(star c ⬝ᵥ v).re +
      ((n+2).factorial:ℝ)*(star c ⬝ᵥ H.val *ᵥ c).re at hExpand
  rw [hW] at hsign
  change (contractionPair (wedgePrefix T*matrixForm X.val^n) γ.val γ.val).re≤0 at hsign
  rw [hExpand] at hsign
  have hc : c=Complex.ofReal ((n+2:ℝ)⁻¹) • (mpInverse H *ᵥ v) := by
    simp only [c,Complex.ofReal_inv,Nat.cast_add,Nat.cast_ofNat,Complex.ofReal_add,
      Complex.ofReal_natCast,Complex.ofReal_ofNat]
  have hEnergy := contraction_inverse_energy H v hRv (n+2:ℝ)
  dsimp only at hEnergy
  rw [← hc] at hEnergy
  rw [hEnergy.1, hEnergy.2] at hsign
  exact contraction_factorial_ratio n (formThirdScalar T X.val M).re
    (star v ⬝ᵥ mpInverse H *ᵥ v).re hsign

end
end AnisotropicBarriers


namespace AnisotropicBarriers

noncomputable section

open Matrix

private theorem contraction_core_witness (hSign : ContractionSignInput) :
    let T : List (Matrix (Fin 4) (Fin 4) ℂ) := [Matrix.single 0 0 1]
    let X : matrixModel (Fin 4) := determinantDirection
    ∃ C : coneModel (Fin 4),
      C.polynomial=iteratedDirectional T coordinateDeterminant ∧ C.degree=3 ∧
      X∈hyperbolicOpenCone C ∧ (Pi.single 0 1:Fin 4→ℂ)≠0 ∧
      matrixGradient X.val C.polynomial *ᵥ Pi.single 0 1=0 ∧
      ∀ M : Fin 4 → Matrix (Fin 4) (Fin 4) ℂ,
        let H : matrixModel (Fin 4) :=
          ⟨matrixGradient X.val C.polynomial,matrixGradient_isHermitian X C.polynomial C.realRestriction⟩
        let v := formSecondVector T X.val M
        (formThirdScalar T X.val M).re ≤ (1/2:ℝ)*(star v ⬝ᵥ mpInverse H *ᵥ v).re := by
  dsimp only
  let T : List (Matrix (Fin 4) (Fin 4) ℂ) := [Matrix.single 0 0 1]
  let X : matrixModel (Fin 4) := determinantDirection
  obtain ⟨D,hP,hDeg,hX,hNe,hK,_⟩ := gradientRange_singular_witness
  let C := gardReorient D X hX
  have hC : C.polynomial = iteratedDirectional T coordinateDeterminant := hP
  have hCx : X∈hyperbolicOpenCone C := gardDirection_mem C
  have hT : ∀ A ∈ T, A.PosSemidef := by
    intro A hA
    have h : A=Matrix.single (0:Fin 4) 0 1 := by simpa [T] using hA
    rw [h,← Matrix.diagonal_single]
    apply Matrix.PosSemidef.diagonal
    intro i
    by_cases he : i=0 <;> simp [he]
  refine ⟨C,hC,hDeg,hCx,hNe,hK,fun M => ?_⟩
  have h := contraction_core hSign (n:=0) T (by decide) hT C hC rfl X hCx M
  simpa only [Nat.cast_zero,zero_add] using h.2.2

end
end AnisotropicBarriers

namespace AnisotropicBarriers

noncomputable section

open Matrix

/-- The sharp degree-dependent contraction bound on the whole open cone. -/
theorem contraction {d n : ℕ}
    (T : List (Matrix (Fin d) (Fin d) ℂ)) (hD : T.length+(n+3)=d)
    (hT : ∀ A∈T, A.PosSemidef)
    (C : coneModel (Fin d)) (hC : C.polynomial=iteratedDirectional T coordinateDeterminant)
    (he : C.direction=determinantDirection) (X : matrixModel (Fin d))
    (hX : X∈hyperbolicOpenCone C) (M : Fin d → Matrix (Fin d) (Fin d) ℂ) :
    let H : matrixModel (Fin d) :=
      ⟨matrixGradient X.val C.polynomial,matrixGradient_isHermitian X C.polynomial C.realRestriction⟩
    let v := formSecondVector T X.val M
    H.val.PosSemidef ∧ v ∈ LinearMap.range H.val.mulVecLin ∧
      (formThirdScalar T X.val M).re ≤
        (n+1:ℝ)/(n+2:ℝ) * (star v ⬝ᵥ mpInverse H *ᵥ v).re :=
  contraction_core (show ContractionSignInput from liSign) T hD hT C hC he X hX M

/-- A degree-three example with an actual nontrivial gradient kernel. -/
theorem contraction_singular_witness :
    let T : List (Matrix (Fin 4) (Fin 4) ℂ) := [Matrix.single 0 0 1]
    let X : matrixModel (Fin 4) := determinantDirection
    ∃ C : coneModel (Fin 4),
      C.polynomial=iteratedDirectional T coordinateDeterminant ∧ C.degree=3 ∧
      X∈hyperbolicOpenCone C ∧ (Pi.single 0 1:Fin 4→ℂ)≠0 ∧
      matrixGradient X.val C.polynomial *ᵥ Pi.single 0 1=0 ∧
      ∀ M : Fin 4 → Matrix (Fin 4) (Fin 4) ℂ,
        let H : matrixModel (Fin 4) :=
          ⟨matrixGradient X.val C.polynomial,matrixGradient_isHermitian X C.polynomial C.realRestriction⟩
        let v := formSecondVector T X.val M
        (formThirdScalar T X.val M).re ≤ (1/2:ℝ)*(star v ⬝ᵥ mpInverse H *ᵥ v).re :=
  contraction_core_witness (show ContractionSignInput from liSign)

end
end AnisotropicBarriers
