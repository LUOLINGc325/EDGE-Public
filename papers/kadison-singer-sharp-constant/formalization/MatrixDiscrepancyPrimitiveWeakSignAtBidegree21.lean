import MatrixDiscrepancyAdmissiblePrefixesForLiSTheorem
import MatrixDiscrepancyLiMixedPrimitiveQuotientSignInTheExactLowDegreeRange
import MatrixDiscrepancyAnnihilatorExteriorQuotient

open Matrix
open scoped BigOperators ComplexOrder

namespace AnisotropicBarriers

theorem liSign_replicate {d n : ℕ} (X : matrixModel (Fin d)) :
  (RankOneRestriction.factors (List.replicate n X)).val = matrixForm X.val ^ n := by
  simp [RankOneRestriction.factors, wedgePrefix]

open RankOneRestriction

private theorem liSign_balanced_mul {d p q r : ℕ} {Ω x : FormAlgebra d}
    (hΩ : Ω ∈ forms d r r) (hx : x ∈ forms d p q) : Ω*x=x*Ω := by
  have h : Even ((p+q)*(r+r)) := (show Even (r+r) from ⟨r,rfl⟩).mul_left _
  simpa only [h.neg_one_pow,one_smul] using forms_graded_comm hΩ hx

private theorem liSign_real_raw {d r : ℕ} (Ω : forms d r r) (γ : forms d 2 1) :
    (liHRRaw d 2 1 Ω.val γ.val γ.val).re =
      -(formTopCoefficient d ((Complex.I • (γ.val*formConj d γ.val))*Ω.val)).re := by
  have hc := liSign_balanced_mul Ω.property
    (wedge_mem_forms γ.property (formConj_mem_forms γ.property))
  rw [liHRRaw,liHRSign_two_one,smul_mul_assoc,map_smul,smul_eq_mul,
    ←hc,←mul_assoc,neg_mul,Complex.neg_re]

/-- The mixed (2,1) primitive form has the weak signed top-coefficient inequality
for every point in the original mixed-determinant cone. -/
theorem liSign {d n : ℕ} (E X : matrixModel (Fin d)) (hE : E.val.PosDef)
    (T : List (matrixModel (Fin d))) (hT : ∀ A∈T, A.val.PosSemidef)
    (hn : (factors T).val≠0) (hd : T.length+(n+3)=d)
    (hX : X∈liPrefixCone E T) (γ : forms d 2 1)
    (hγ : γ.val*((factors T).val*matrixForm X.val^n)*matrixForm X.val=0) :
    (formTopCoefficient d ((Complex.I • (γ.val*formConj d γ.val))*
      ((factors T).val*matrixForm X.val^n))).re≤0 := by
  let C := List.replicate n X
  let Θ := factors T
  let F := factors C
  let ω := matrix11 X
  let Ω : forms d (T.length+C.length) (T.length+C.length) :=
    ⟨Θ.val*F.val,wedge_mem_forms Θ.property F.property⟩
  have hh : F.val=matrixForm X.val^n := liSign_replicate X
  have hP := (liPrefix T (by omega) hT hn E hE).1
  have hC : ∀ A∈C, A∈liPrefixCone E T := by
    intro A ha
    simpa [(List.mem_replicate.mp ha).2] using hX
  have hD : T.length+C.length+2+1=d := by
    simp only [C,List.length_replicate]
    omega
  have hH := liBoundaryTheorem (p:=2) (q:=1) E hE T C hP hn hC hD (by decide)
  let x : quotientHR d 2 1 Θ.val := Submodule.Quotient.mk γ
  have hPrim : x∈quotientMixedPrimitive Θ.val F ω := by
    apply (quotientMixedPrimitive_mk Θ.val F ω γ).mpr
    change Ω.val*ω.val*γ.val=0
    rw [mul_assoc,pureLower_even_comm ω γ,←mul_assoc,liSign_balanced_mul Ω.property γ.property]
    change γ.val*(Θ.val*F.val)*matrixForm X.val=0
    rw [hh]
    exact hγ
  have hnonneg : 0≤(quotientSignedPair Θ.val F.val (factors_real T) (factors_real C) x x).re := by
    by_cases hx : x=0
    · rw [hx,map_zero]
      simp
    · exact (hH.primitive X hX x hPrim hx).le
  have hpair : quotientSignedPair Θ.val F.val (factors_real T) (factors_real C) x x =
      liHRRaw d 2 1 Ω.val γ.val γ.val :=
    quotientSignedPair_eq_liHRRaw _ _ F.property γ γ
  rw [hpair,liSign_real_raw Ω γ,neg_nonneg] at hnonneg
  change (formTopCoefficient d ((Complex.I • (γ.val*formConj d γ.val))*(Θ.val*F.val))).re≤0 at hnonneg
  rw [hh] at hnonneg
  exact hnonneg

/-- At degree three no continuation copy is needed, and the primitive test can be nonzero. -/
theorem liSign_middle_witness :
    let I : matrixModel (Fin 3) := ⟨1,Matrix.isHermitian_one⟩
    ∃ γ : forms 3 2 1, γ.val≠0 ∧ γ.val*matrixForm I.val=0 ∧
      (formTopCoefficient 3 (Complex.I • (γ.val*formConj 3 γ.val))).re≤0 := by
  let I : matrixModel (Fin 3) := ⟨1,Matrix.isHermitian_one⟩
  have hp : I.val.PosDef := Matrix.PosDef.one
  obtain ⟨x,hx,hP,hV⟩ := lefschetzOrdinary_middle_two_one
  let γ : forms 3 2 1 := ⟨x,hx⟩
  have hz : matrixForm I.val*γ.val=0 := by
    unfold lefschetzPrimitive at hP
    rw [lefschetzWedge_pow_apply] at hP
    simpa only [show 3-(2+1)+1=1 by decide,pow_one] using hP
  have hzero : γ.val*matrixForm I.val=0 := by
    have hc : matrixForm I.val*γ.val=γ.val*matrixForm I.val :=
      pureLower_even_comm (matrix11 I) γ
    rw [←hc]
    exact hz
  have hval := liSign (n:=0) I I hp [] (by simp)
    (by change (1:FormAlgebra 3)≠0; exact one_ne_zero) (by decide)
    ((rankOneEmptyCone I I hp).mpr hp) γ
    (by change γ.val*(1*matrixForm I.val^0)*matrixForm I.val=0; simpa using hzero)
  refine ⟨γ,?_,hzero,?_⟩
  · intro hz
    change x=0 at hz
    simp [hz,liHRRaw] at hV
  · change (formTopCoefficient 3 ((Complex.I • (γ.val*formConj 3 γ.val))*
      (1*matrixForm I.val^0))).re≤0 at hval
    simpa only [pow_zero,mul_one] using hval

end AnisotropicBarriers
