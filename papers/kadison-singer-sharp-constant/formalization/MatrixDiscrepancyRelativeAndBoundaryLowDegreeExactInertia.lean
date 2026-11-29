import MatrixDiscrepancyOneRescaledBoundaryNegativeGramBlock
import MatrixDiscrepancyRelativeStrictPrefixRadicalAndPrimitiveSign
import MatrixDiscrepancyClassicalHermitianLefschetzSign
import MatrixDiscrepancyPureTypePairingAndRadical
import MatrixDiscrepancyPureLowerPullbackAndPrimitiveComplement
import MatrixDiscrepancyLastBoundaryFactorBecomesStrictUnderPerturbation
import MatrixDiscrepancyBoundaryOneLayerFiltrationAndPureRankDrop
import MatrixDiscrepancyPositivityOfTheOneBoundaryLayer

open Matrix Module
open scoped ComplexOrder InnerProductSpace

namespace AnisotropicBarriers

noncomputable section
open RankOneRestriction HyperbolicSplit

set_option maxHeartbeats 1600000

/-- The exact boundary count ignores the initial semipositive factor. -/
def liBoundaryTailCount {d : ℕ} (E : matrixModel (Fin d)) :
    List (matrixModel (Fin d)) → ℕ
  | [] => 0
  | H::S => liBoundaryStepCount E [H] S

/-- A strict list of testers in the original cone can be appended in order;
the intervening strict derivative cones contain the original cone. -/
theorem liBoundaryStrictTesters {d : ℕ} (E : matrixModel (Fin d)) (hE : E.val.PosDef)
    (P C : List (matrixModel (Fin d))) (hP : liAlmostGoodPrefix E P)
    (hn : (factors P).val≠0)
    (hC : ∀ A ∈ C, A ∈ liPrefixCone E P) (hDeg : P.length+C.length≤d) :
    liStrictContinuation E P C := by
  induction C using List.reverseRecOn with
  | nil => exact (liStrictContinuation_empty E P).mpr (by simpa using hDeg)
  | append_singleton C A ih =>
    have hLen : P.length+C.length<d := by
      simp only [List.length_append,List.length_singleton] at hDeg
      omega
    have hs := ih (fun V hv => hC V (List.mem_append_left _ hv)) hLen.le
    exact (liStrictContinuation_snoc E P C A).mpr ⟨hs,hLen,
      (PurePullback.cone_after_continuation E hE P C hP hn hs) (hC A (by simp))⟩

private theorem boundarySplitLast {d : ℕ} (E : matrixModel (Fin d))
    (P S : List (matrixModel (Fin d))) (hd : P.length+S.length≤d) :
    liStrictContinuation E P S ∨
    ∃ (T : List (matrixModel (Fin d))) (η : matrixModel (Fin d)) (U : List (matrixModel (Fin d))),
      S=T++[η]++U ∧ η ∉ liPrefixCone E (P++T) ∧ liStrictContinuation E ((P++T)++[η]) U := by
  induction S using List.reverseRecOn with
  | nil => exact Or.inl ((liStrictContinuation_empty E P).mpr (by simpa using hd))
  | append_singleton S A ih =>
    have hLen : P.length + S.length < d := by
      simp only [List.length_append,List.length_singleton] at hd
      omega
    by_cases hA : A∈liPrefixCone E (P++S)
    · rcases ih hLen.le with hS | ⟨T,η,U,he,hb,hs⟩
      · exact Or.inl ((liStrictContinuation_snoc E P S A).mpr ⟨hS,hLen,hA⟩)
      · refine Or.inr ⟨T,η,U++[A],?_,hb,?_⟩
        · rw [he,List.append_assoc]
        · have hL : ((P++T)++[η]).length+U.length<d := by
            rw [he] at hLen
            simp only [List.length_append,List.length_singleton] at hLen ⊢
            omega
          exact (liStrictContinuation_snoc E ((P++T)++[η]) U A).mpr
            ⟨hs,hL,by simpa only [he,List.append_assoc] using hA⟩
    · exact Or.inr ⟨S,A,[],by simp,hA,
        (liStrictContinuation_empty E ((P++S)++[A])).mpr (by simp; omega)⟩

private theorem boundarySplit_count {d : ℕ} (E H η : matrixModel (Fin d))
    (T U : List (matrixModel (Fin d))) (hb : η ∉ liPrefixCone E (H::T))
    (hs : liStrictContinuation E ((H::T)++[η]) U)
    (ε : ℝ) (hsε : liStrictContinuation E (H::T) (strictLinePoint η E ε :: U)) :
    liBoundaryTailCount E (H::(T++[strictLinePoint η E ε]++U)) + 1 =
      liBoundaryTailCount E (H::(T++[η]++U)) := by
  simpa only [liBoundaryTailCount,List.append_assoc,List.singleton_append] using
    boundaryShift_count_after E η (strictLinePoint η E ε) [H] T U hb hs hsε

end
end AnisotropicBarriers

namespace AnisotropicBarriers

noncomputable section
open RankOneRestriction HyperbolicSplit

set_option maxHeartbeats 1700000

local instance finiteBoundaryIndexAlgebra (d : ℕ) : FiniteDimensional ℂ (FormAlgebra d) :=
  Module.Finite.of_basis (exteriorFormBasis d)

/-- The real negative index of the signed mixed form on representatives. -/
def liBoundaryNegativeIndex {d : ℕ} (P C : List (matrixModel (Fin d))) (p q : ℕ) : ℕ :=
  EndpointSchur.index (hrRepresentative (p:=p) (q:=q) ((factors P).val*(factors C).val) 1)

private theorem boundaryFactors_append {d : ℕ} (P C : List (matrixModel (Fin d))) :
    (factors (P++C)).val = (factors P).val*(factors C).val := by
  simp [factors,wedgePrefix,List.map_append,List.prod_append]

theorem liBoundaryNegativeIndex_quotient {d p q : ℕ} (P C : List (matrixModel (Fin d))) :
    liBoundaryNegativeIndex P C p q =
      EndpointSchur.index (quotientSignedPair (p:=p) (q:=q) (factors P).val (factors C).val
        (factors_real P) (factors_real C)) := by
  unfold liBoundaryNegativeIndex
  apply EndpointSchur.index_of_surjective _ _ (Submodule.mkQ _) (Submodule.mkQ_surjective _)
  intro x
  change _ = quotientSignedPair (factors P).val (factors C).val (factors_real P)
    (factors_real C) (Submodule.Quotient.mk x) (Submodule.Quotient.mk x)
  rw [quotientSignedPair_eq_liHRRaw _ _ (factors C).property]
  simp [hrRepresentative,liHRRaw]

theorem liBoundary_strict_concat {d : ℕ} (E : matrixModel (Fin d))
    (T S C : List (matrixModel (Fin d)))
    (hs : liStrictContinuation E T S) (hC : liStrictContinuation E (T++S) C) :
    liStrictContinuation E T (S++C) := by
  induction C using List.reverseRecOn with
  | nil => simpa using hs
  | append_singleton C A ih =>
    obtain ⟨hc,hlen,ha⟩ := (liStrictContinuation_snoc E (T++S) C A).mp hC
    rw [← List.append_assoc]
    apply (liStrictContinuation_snoc E T (S++C) A).mpr
    exact ⟨ih hc,by simpa only [List.length_append,Nat.add_assoc] using hlen,
      by simpa only [List.append_assoc] using ha⟩

private theorem boundaryIndex_bdd {V : Type*} [AddCommGroup V] [Module ℂ V] [FiniteDimensional ℂ V]
    (F : Form V) : BddAbove (EndpointSchur.negDims F) := by
  use finrank ℂ V
  rintro _ ⟨N,rfl,-⟩
  exact N.finrank_le

private theorem boundaryIndex_nonempty {V : Type*} [AddCommGroup V] [Module ℂ V] (F : Form V) :
    (EndpointSchur.negDims F).Nonempty := by
  refine ⟨0,⊥,by simp,?_⟩
  exact fun _ h => (h (Subsingleton.elim _ _)).elim

private theorem boundaryIndex_of_negative_map {U V : Type*}
    [AddCommGroup U] [Module ℂ U] [AddCommGroup V] [Module ℂ V] [FiniteDimensional ℂ V]
    (F : Form V) (f : U →ₗ[ℂ] V) (hn : ∀ u ≠ 0, (F (f u) (f u)).re < 0) :
    finrank ℂ U ≤ EndpointSchur.index F := by
  have hf : Function.Injective f := by
    apply LinearMap.ker_eq_bot.mp
    apply LinearMap.ker_eq_bot'.mpr
    intro x hx
    by_contra hx0
    simpa [hx] using hn x hx0
  apply le_csSup (boundaryIndex_bdd F)
  refine ⟨LinearMap.range f,(LinearEquiv.ofInjective f hf).finrank_eq.symm,?_⟩
  rintro ⟨_,x,rfl⟩ hx
  apply hn
  rintro rfl
  exact hx (Subtype.ext (map_zero _))

private theorem boundaryIndex_of_positive_complement {U V : Type*}
    [AddCommGroup U] [Module ℂ U] [FiniteDimensional ℂ U]
    [AddCommGroup V] [Module ℂ V] [FiniteDimensional ℂ V]
    (F : Form V) (f : U →ₗ[ℂ] V) (hn : ∀ u ≠ 0, (F (f u) (f u)).re < 0)
    (hp : ∀ v, (∀ u, F v (f u)=0) → 0 ≤ (F v v).re) :
    EndpointSchur.index F = finrank ℂ U := by
  classical
  apply le_antisymm _ (boundaryIndex_of_negative_map F f hn)
  let b := Module.finBasis ℂ U
  let L : V →ₗ[ℂ] (Fin (finrank ℂ U) → ℂ) := LinearMap.pi fun i => F.flip (f (b i))
  apply csSup_le (boundaryIndex_nonempty F)
  rintro _ ⟨N,rfl,hN⟩
  have hi : Function.Injective (L.comp N.subtype) := by
    apply LinearMap.ker_eq_bot.mp
    apply LinearMap.ker_eq_bot'.mpr
    intro x hx
    by_contra hx0
    have hp' : 0 ≤ (F x.val x.val).re := by
      apply hp
      let g := (F x.val).comp f
      have hk : g.ker=⊤ := by
        apply top_unique
        rw [← b.span_eq]
        apply Submodule.span_le.mpr
        rintro _ ⟨i,rfl⟩
        change g (b i)=0
        exact congrFun hx i
      intro u
      exact LinearMap.mem_ker.mp (show u∈g.ker by rw [hk]; exact Submodule.mem_top)
    exact (not_lt_of_ge hp') (hN x hx0)
  simpa only [Module.finrank_fintype_fun_eq_card,Fintype.card_fin] using
    LinearMap.finrank_le_finrank_of_injective hi

private theorem boundaryPure_ann {d p q : ℕ} (hm : p+q≤1)
    (E : matrixModel (Fin d)) (hE : E.val.PosDef) (T C : List (matrixModel (Fin d)))
    (hT : liAlmostGoodPrefix E T) (hne : (factors T).val≠0)
    (hC : liStrictContinuation E T C) (hd : T.length+C.length+p+q≤d) :
    thetaAnnihilator d p q (factors (T++C)).val = thetaAnnihilator d p q (factors T).val := by
  rcases (show p=0 ∨ q=0 by omega) with h|h
  · subst p
    exact (boundaryLayer_strict_pure E hE T C hT hne hC (by omega)).2
  · subst q
    exact (boundaryLayer_strict_pure E hE T C hT hne hC (by omega)).1

private theorem boundaryOrdinaryMiddle {d p q : ℕ} (hm : p+q≤1) (hd : (p+1)+(q+1)=d) :
    liBoundaryNegativeIndex ([] : List (matrixModel (Fin d))) [] (p+1) (q+1) =
      finrank ℂ (quotientHR d p q 1) := by
  let I : matrixModel (Fin d) := ⟨1,Matrix.isHermitian_one⟩
  have hI : I.val.PosDef := Matrix.PosDef.one
  let T : List (matrixModel (Fin d)) := []
  let Θ := (factors T).val
  let C := factors T
  have hΘ : Θ=1 := rfl
  have hc : C.val=1 := rfl
  have hcomp : d-((p+1)+(q+1))=0 := by omega
  have hunit : Θ≠0 := one_ne_zero
  have hhs : liStrictContinuation I T T := (liStrictContinuation_empty I T).mpr (by simp [T])
  have hl : I ∈ liPrefixCone I (T++T) := (rankOneEmptyCone I I hI).mpr hI
  have hPull := pureLefschetzPullback hm I hI T T I (liAlmostGoodPrefix_empty I) hunit hhs hl
    (by simpa [T] using hd)
  let u := quotientWedgeRight (p:=p) (q:=q) Θ (matrix11 I)
  let Q := quotientSignedPair (p:=p+1) (q:=q+1) Θ C.val (factors_real T) (factors_real T)
  have hPos (x : quotientHR d (p+1) (q+1) Θ) (hx : ∀ z, Q x (u z)=0) :
      0 ≤ (Q x x).re := by
    have hP := (hPull.2.2.2.2.1 x).mpr hx
    induction x using Submodule.Quotient.induction_on with
    | _ x =>
      by_cases hzero : x.val=0
      · have h : x=0 := Subtype.ext hzero
        subst x
        change 0 ≤ (Q (Submodule.Quotient.mk 0) (Submodule.Quotient.mk 0)).re
        simp
      · rw [quotientMixedPrimitive_mk] at hP
        change (Θ*C.val*(matrix11 I).val)*x.val=0 at hP
        rw [hΘ,hc,one_mul,one_mul] at hP
        have hPrim : lefschetzPrimitive I.val (p+1) (q+1) x.val := by
          unfold lefschetzPrimitive
          rw [lefschetzWedge_pow_apply,hcomp,zero_add,pow_one]
          exact hP
        have hgood := (lefschetzOrdinary hI hd.le).2.1 x.val x.property hPrim hzero
        rw [hcomp,pow_zero] at hgood
        change 0 ≤ (quotientSignedPair Θ C.val (factors_real T) (factors_real T)
          (Submodule.Quotient.mk x) (Submodule.Quotient.mk x)).re
        rw [quotientSignedPair_eq_liHRRaw _ _ C.property,hΘ,hc,mul_one]
        exact hgood.le
  rw [liBoundaryNegativeIndex_quotient]
  exact boundaryIndex_of_positive_complement Q u hPull.2.2.2.1 hPos

end
end AnisotropicBarriers

namespace AnisotropicBarriers

noncomputable section
open RankOneRestriction HyperbolicSplit

set_option maxHeartbeats 1500000
local instance finiteBoundaryBaseAlgebra (d : ℕ) : FiniteDimensional ℂ (FormAlgebra d) :=
  Module.Finite.of_basis (exteriorFormBasis d)

private theorem boundaryHeadFactor {d : ℕ} (H : matrixModel (Fin d)) :
    (factors [H]).val = matrixForm H.val := by
  change matrixForm H.val * 1 = _
  exact mul_one _

private theorem boundaryStrictIndex_cons {d p q : ℕ} (E H : matrixModel (Fin d)) (hE : E.val.PosDef)
    (T C : List (matrixModel (Fin d))) (hP : liAlmostGoodPrefix E (H::T)) (hn : (factors (H::T)).val≠0)
    (hT : liStrictContinuation E [H] T) (hC : liStrictContinuation E (H::T) C)
    (hd : (H::T).length+C.length+(p+1)+(q+1)=d) (hm : p+q≤1) :
    liBoundaryNegativeIndex (H::T) C (p+1) (q+1) =
      finrank ℂ (quotientHR d p q (factors (H::T)).val) := by
  have hHead : liAlmostGoodPrefix E [H] := boundaryPrefix_of_append E [H] T hP
  have hNhead : (factors [H]).val ≠ 0 := by
    intro he
    apply hn
    have hfact := boundaryFactors_append [H] T
    change (factors (H::T)).val = _ at hfact
    rw [hfact,he,zero_mul]
  have hPSD : H.val.PosSemidef := by
    have hh := (hHead.2 0 (by simp)).2
    change H ∈ closure (liPrefixCone E []) at hh
    have hCone : liPrefixCone E [] = hyperbolicOpenCone (determinantCone (ι:=Fin d)) := by
      rw [determinant_openCone]
      exact Set.ext (fun A => rankOneEmptyCone E A hE)
    rw [hCone,← hyperbolicClosedCone,determinant_closedCone] at hh
    exact hh
  have hHne : H.val≠0 := by
    intro he
    apply hNhead
    rw [boundaryHeadFactor,he]
    simp [matrixForm]
  have hTC := liBoundary_strict_concat E [H] T C hT hC
  have hG := (liRelativeGood_iff_continuation E H _).mpr ⟨hPSD,hHne,hTC⟩
  have hDeg : (T++C).length+1+(p+1)+(q+1)=d := by
    simp only [List.length_cons,List.length_append] at hd ⊢
    omega
  have hRes := liInteriorRadical E H hE (T++C) hG hDeg (by omega)
  have hA := boundaryPure_ann (p:=p) (q:=q) hm E hE [H] T hHead hNhead hT (by
    change 1+T.length+p+q≤d
    have hbare : (T.length+1)+C.length+(p+1)+(q+1)=d := hd
    omega)
  change thetaAnnihilator d p q (factors (H::T)).val = _ at hA
  rw [boundaryHeadFactor] at hA
  have hInd := hRes.index
  rw [ite_eq_right (by omega : ¬ (p+1=0 ∨ q+1=0)),
    show p+1-1=p by omega,show q+1-1=q by omega] at hInd
  unfold liBoundaryNegativeIndex
  rw [← boundaryFactors_append]
  change liRelativeIndex H (T++C) (p+1) (q+1) =
    finrank ℂ (quotientHR d p q (factors (H::T)).val)
  rw [hInd]
  unfold quotientHR
  rw [hA]

private theorem boundaryAnnOne_bot (d p q : ℕ) :
    thetaAnnihilator d p q (1 : FormAlgebra d) = ⊥ := by
  ext x
  rw [thetaAnnihilator_mem,one_mul,Submodule.mem_bot]
  exact ⟨fun h => Subtype.ext h,fun h => congrArg Subtype.val h⟩

private theorem boundaryStrictIndex_nil {d p q : ℕ} (E : matrixModel (Fin d)) (hE : E.val.PosDef)
    (C : List (matrixModel (Fin d))) (hC : liStrictContinuation E [] C)
    (hd : C.length+(p+1)+(q+1)=d) (hm : p+q≤1) :
    liBoundaryNegativeIndex [] C (p+1) (q+1) = finrank ℂ (quotientHR d p q (1 : FormAlgebra d)) := by
  cases C with
  | nil => exact boundaryOrdinaryMiddle hm (by simpa using hd)
  | cons H T =>
    obtain ⟨hH,hG⟩ := first_positive E H hE T hC
    have hDeg : T.length+1+(p+1)+(q+1)=d := by simpa using hd
    have hRes := liInteriorRadical E H hE T hG hDeg (by omega)
    have hInd := hRes.index
    rw [ite_eq_right (by omega : ¬ (p+1=0 ∨ q+1=0)),
      show p+1-1=p by omega,show q+1-1=q by omega] at hInd
    have hAnn : thetaAnnihilator d p q (matrixForm H.val) = ⊥ := by
      have hh := (lefschetzOrdinary (p:=p) (q:=q) hH (by omega)).2.2.1 1 (by omega)
      simpa only [pow_one] using hh
    unfold liBoundaryNegativeIndex
    rw [← boundaryFactors_append]
    change liRelativeIndex H T (p+1) (q+1) = _
    rw [hInd]
    unfold quotientHR
    rw [hAnn,boundaryAnnOne_bot]

private theorem boundaryIndex_lower {d p q : ℕ} (E L : matrixModel (Fin d)) (hE : E.val.PosDef)
    (P C : List (matrixModel (Fin d))) (hP : liAlmostGoodPrefix E P) (hn : (factors P).val≠0)
    (hS : liStrictContinuation E P C) (hL : L ∈ liPrefixCone E P)
    (hd : P.length+C.length+(p+1)+(q+1)=d) (hm : p+q≤1) :
    finrank ℂ (quotientHR d p q (factors P).val) ≤ liBoundaryNegativeIndex P C (p+1) (q+1) := by
  have hLam := (PurePullback.cone_after_continuation E hE P C hP hn hS) hL
  have hPull := pureLefschetzPullback hm E hE P C L hP hn hS hLam hd
  rw [liBoundaryNegativeIndex_quotient]
  exact boundaryIndex_of_negative_map _ (quotientWedgeRight (factors P).val (matrix11 L)) hPull.2.2.2.1

end
end AnisotropicBarriers

namespace AnisotropicBarriers

noncomputable section
open RankOneRestriction HyperbolicSplit

set_option maxHeartbeats 2200000



private def BoundaryAsymptoticInput : Prop :=
  ∀ {d p q : ℕ}, p+q≤1 →
    ∀ (E η lam : matrixModel (Fin d)) (T S C : List (matrixModel (Fin d))),
      E.val.PosDef → liAlmostGoodPrefix E (T++[η]++S) →
      (factors (T++[η]++S)).val≠0 → η ∉ liPrefixCone E T →
      liStrictContinuation E (T++[η]) S →
      (∀ A ∈ C, A ∈ liPrefixCone E (T++[η]++S)) →
      lam ∈ liPrefixCone E (T++[η]++S) →
      (T++[η]++S).length + C.length + (p+1) + (q+1) = d →
      ∃ δ : ℝ, 0<δ ∧ ∀ ε : ℝ, 0<ε → ε<δ →
        liBoundaryNegativeIndex (T++[η]++S) C (p+1) (q+1) +
          finrank ℂ (boundaryLayerKernel (p:=p) (q:=q) (factors T).val η) ≤
        liBoundaryNegativeIndex (T++[strictLinePoint η E ε]++S) C (p+1) (q+1)

private theorem boundaryInertia_step {d p q : ℕ} (hAsym : BoundaryAsymptoticInput)
    (E L H η : matrixModel (Fin d)) (hE : E.val.PosDef)
    (T S C : List (matrixModel (Fin d))) (hm : p+q≤1)
    (hP : liAlmostGoodPrefix E ((H::T)++[η]++S))
    (hn : (factors ((H::T)++[η]++S)).val≠0)
    (hb : η ∉ liPrefixCone E (H::T)) (hs : liStrictContinuation E ((H::T)++[η]) S)
    (hC : ∀ A ∈ C, A ∈ liPrefixCone E ((H::T)++[η]++S))
    (hL : L ∈ liPrefixCone E ((H::T)++[η]++S))
    (hd : ((H::T)++[η]++S).length+C.length+(p+1)+(q+1)=d)
    (previous : ∀ P : List (matrixModel (Fin d)),
      liBoundaryTailCount E P < liBoundaryTailCount E ((H::T)++[η]++S) →
      liAlmostGoodPrefix E P → (factors P).val≠0 →
      (∀ A ∈ C, A ∈ liPrefixCone E P) → L ∈ liPrefixCone E P →
      P.length+C.length+(p+1)+(q+1)=d →
      liBoundaryNegativeIndex P C (p+1) (q+1) =
        finrank ℂ (quotientHR d p q (factors P).val)) :
    liBoundaryNegativeIndex ((H::T)++[η]++S) C (p+1) (q+1) ≤
      finrank ℂ (quotientHR d p q (factors ((H::T)++[η]++S)).val) := by
  let J := H::T
  let Θ := (factors (J++[η]++S)).val
  let K := boundaryLayerKernel (p:=p) (q:=q) (factors J).val η
  obtain ⟨dA,ha,admissible⟩ := liBoundaryAdmissible E η L J S C hE hP hn hb hs hC hL
  obtain ⟨_,dK,hk,kernels⟩ := liBoundaryKernels (p:=p+1) (q:=q+1) (m:=(p+1)+(q+1))
    E η L J S C hE hP hn hb hs hC hL (by omega) (by omega) (by omega) rfl (by
      have hBare : (J++[η]++S).length+C.length+(p+1)+(q+1)=d := hd
      omega)
  obtain ⟨dS,ht,stability⟩ := hAsym hm E η L J S C hE hP hn hb hs hC hL hd
  let ε := min dA (min dK dS) / 2
  have hmin : 0<min dA (min dK dS) := lt_min ha (lt_min hk ht)
  have he : 0<ε := half_pos hmin
  have heA : ε<dA := (half_lt_self hmin).trans_le (min_le_left _ _)
  have heK : ε<dK := (half_lt_self hmin).trans_le ((min_le_right _ _).trans (min_le_left _ _))
  have heS : ε<dS := (half_lt_self hmin).trans_le ((min_le_right _ _).trans (min_le_right _ _))
  let P := J++[strictLinePoint η E ε]++S
  obtain ⟨hLen,hNew,hall,hstrict,_,hNewC,hNewL,_⟩ := admissible ε he heA
  change P.length = (J++[η]++S).length at hLen
  change ∀ j ≤ P.length, wedgePrefix ((P.take j).map Subtype.val) ≠ 0 at hall
  have hpN := hall P.length le_rfl
  rw [List.take_length] at hpN
  have count := boundarySplit_count E H η T S hb hs ε hstrict
  have hcount : liBoundaryTailCount E P < liBoundaryTailCount E (J++[η]++S) := by
    change liBoundaryTailCount E P+1=liBoundaryTailCount E (J++[η]++S) at count
    omega
  have hdN : P.length+C.length+(p+1)+(q+1)=d := by rw [hLen]; exact hd
  have ih := previous P hcount hNew hpN hNewC hNewL hdN
  obtain ⟨_,_,_,_,_,_,_,hNewDim,hOldDim⟩ := kernels ε he heK
  rw [show p+1-1=p by omega,show q+1-1=q by omega] at hNewDim hOldDim
  change finrank ℂ (quotientHR d p q (factors P).val) =
    finrank ℂ (quotientHR d p q (factors J).val) at hNewDim
  change finrank ℂ (quotientHR d p q Θ) + finrank ℂ K =
    finrank ℂ (quotientHR d p q (factors J).val) at hOldDim
  have hSt := stability ε he heS
  change liBoundaryNegativeIndex (J++[η]++S) C (p+1) (q+1) + finrank ℂ K ≤
    liBoundaryNegativeIndex P C (p+1) (q+1) at hSt
  rw [ih,hNewDim,←hOldDim] at hSt
  change liBoundaryNegativeIndex (J++[η]++S) C (p+1) (q+1) ≤
    finrank ℂ (quotientHR d p q Θ)
  omega

private theorem boundaryInertia_core (hAsym : BoundaryAsymptoticInput) {d p q : ℕ}
    (E L : matrixModel (Fin d)) (hE : E.val.PosDef)
    (P C : List (matrixModel (Fin d))) (hP : liAlmostGoodPrefix E P) (hn : (factors P).val≠0)
    (hC : ∀ A ∈ C, A ∈ liPrefixCone E P) (hL : L ∈ liPrefixCone E P)
    (hd : P.length+C.length+(p+1)+(q+1)=d) (hm : p+q≤1) :
    liBoundaryNegativeIndex P C (p+1) (q+1) = finrank ℂ (quotientHR d p q (factors P).val) := by
  have main : ∀ b : ℕ, ∀ P : List (matrixModel (Fin d)), liBoundaryTailCount E P=b →
      liAlmostGoodPrefix E P → (factors P).val≠0 →
      (∀ A ∈ C, A ∈ liPrefixCone E P) → L ∈ liPrefixCone E P →
      P.length+C.length+(p+1)+(q+1)=d →
      liBoundaryNegativeIndex P C (p+1) (q+1) = finrank ℂ (quotientHR d p q (factors P).val) := by
    intro b
    induction b using Nat.strong_induction_on with
    | h b ih =>
      intro P hcnt hP hn hC hL hd
      have hStrict := liBoundaryStrictTesters E hE P C hP hn hC (by omega)
      cases P with
      | nil =>
        exact boundaryStrictIndex_nil E hE C hStrict (by simpa using hd) hm
      | cons H T =>
        obtain hT | ⟨B,η,S,hEq,hb,hs⟩ := boundarySplitLast E [H] T (by
          change 1+T.length≤d
          have hbare : (T.length+1)+C.length+(p+1)+(q+1)=d := hd
          omega)
        · exact boundaryStrictIndex_cons E H hE T C hP hn hT hStrict hd hm
        · subst T
          apply le_antisymm _ (boundaryIndex_lower E L hE _ C hP hn hStrict hL hd hm)
          apply boundaryInertia_step hAsym E L H η hE B S C hm hP hn hb hs hC hL hd
          intro P hlt hPg hPn hPC hPL hPd
          exact ih (liBoundaryTailCount E P) (hlt.trans_eq hcnt) P rfl hPg hPn hPC hPL hPd
  exact main (liBoundaryTailCount E P) P rfl hP hn hC hL hd

end
end AnisotropicBarriers

namespace AnisotropicBarriers

noncomputable section
open RankOneRestriction

private theorem boundaryInertia_unit_example (hAsym : BoundaryAsymptoticInput) :
    liBoundaryNegativeIndex ([] : List (matrixModel (Fin 2))) [] 1 1 = 1 := by
  let I : matrixModel (Fin 2) := ⟨1,Matrix.isHermitian_one⟩
  have hI : I.val.PosDef := Matrix.PosDef.one
  have hL : I ∈ liPrefixCone I [] := (rankOneEmptyCone I I hI).mpr hI
  have hi := boundaryInertia_core hAsym (p:=0) (q:=0) I I hI [] []
    (liAlmostGoodPrefix_empty I) (by change (1:FormAlgebra 2)≠0; exact one_ne_zero)
    (by simp) hL (by decide) (by decide)
  change liBoundaryNegativeIndex [] [] 1 1 = finrank ℂ (quotientHR 2 0 0 (1:FormAlgebra 2)) at hi
  have hbot : thetaAnnihilator 2 0 0 (matrixForm I.val) = ⊥ := by
    have h := (lefschetzOrdinary (p:=0) (q:=0) hI (by decide)).2.2.1 1 (by decide)
    simpa only [pow_one] using h
  have hNe : I.val≠0 := by
    intro h
    have he := congrFun (congrFun h (0:Fin 2)) (0:Fin 2)
    change (1:ℂ)=0 at he
    exact one_ne_zero he
  have hDim := (liLowIndexTargets I hI.posSemidef hNe).1
  unfold quotientHR at hDim hi
  rw [boundaryAnnOne_bot,← hbot] at hi
  exact hi.trans hDim

end
end AnisotropicBarriers

namespace AnisotropicBarriers

noncomputable section
open RankOneRestriction

/-- The exact relative and boundary inertia for mixed total degree two or three.
Only noninterior factors after the first factor are counted by the induction. -/
theorem liBoundaryInertia {d p q : ℕ} (E L : matrixModel (Fin d)) (hE : E.val.PosDef)
    (P C : List (matrixModel (Fin d))) (hP : liAlmostGoodPrefix E P) (hn : (factors P).val≠0)
    (hC : ∀ A∈C, A∈liPrefixCone E P) (hL : L∈liPrefixCone E P)
    (hd : P.length+C.length+(p+1)+(q+1)=d) (hm : p+q≤1) :
    liBoundaryNegativeIndex P C (p+1) (q+1) = finrank ℂ (quotientHR d p q (factors P).val) :=
  boundaryInertia_core (show BoundaryAsymptoticInput from liBoundaryAsymptotic)
    E L hE P C hP hn hC hL hd hm

/-- The empty product at the middle (1,1) degree in dimension two has one negative direction. -/
theorem liBoundaryInertia_unit_witness :
    liBoundaryNegativeIndex ([] : List (matrixModel (Fin 2))) [] 1 1 = 1 :=
  boundaryInertia_unit_example (show BoundaryAsymptoticInput from liBoundaryAsymptotic)

end
end AnisotropicBarriers
