import MatrixDiscrepancyLastBoundaryFactorBecomesStrictUnderPerturbation
import MatrixDiscrepancyStrictContinuationIsInjectiveOnThePureLowerQuotient
import MatrixDiscrepancyAnnihilatorExteriorQuotient
import Mathlib.LinearAlgebra.Dimension.RankNullity
import Mathlib.LinearAlgebra.Isomorphisms

open Matrix
open scoped BigOperators ComplexOrder

namespace AnisotropicBarriers
noncomputable section
set_option backward.isDefEq.respectTransparency false

/-- The actual map on the original Θ₀ quotient, induced by the boundary (1,1) form. -/
def boundaryLayerMap {d p q : ℕ} (Θ₀ : FormAlgebra d) (η : matrixModel (Fin d)) :
    quotientHR d p q Θ₀ →ₗ[ℂ] quotientHR d (p+1) (q+1) Θ₀ :=
  quotientWedgeRight Θ₀ ⟨matrixForm η.val, matrixForm_mem_forms η.val⟩

/-- B₁ is the true kernel in M_{Θ₀}, not the kernel of η on representatives. -/
def boundaryLayerKernel {d p q : ℕ} (Θ₀ : FormAlgebra d) (η : matrixModel (Fin d)) :
    Submodule ℂ (quotientHR d p q Θ₀) := (boundaryLayerMap (p:=p) (q:=q) Θ₀ η).ker

/-- Exact representative-level kernel condition, with Θ₀ retained. -/
theorem boundaryLayerKernel_mk {d p q : ℕ} (Θ₀ : FormAlgebra d) (η : matrixModel (Fin d))
    (x : forms d p q) :
    Submodule.Quotient.mk x ∈ boundaryLayerKernel Θ₀ η ↔
      (Θ₀ * matrixForm η.val) * x.val = 0 := by
  have hc : matrixForm η.val * x.val = x.val * matrixForm η.val := by
    have he : Even ((p+q)*(1+1)) := (show Even (1+1) from ⟨1,rfl⟩).mul_left _
    simpa only [he.neg_one_pow, one_smul] using forms_graded_comm (matrixForm_mem_forms η.val) x.property
  change quotientWedgeRight Θ₀ ⟨matrixForm η.val, matrixForm_mem_forms η.val⟩
    (Submodule.Quotient.mk x) = 0 ↔ _
  rw [quotientWedgeRight_mk, Submodule.Quotient.mk_eq_zero]
  change Θ₀ * (x.val * matrixForm η.val) = 0 ↔ _
  rw [← hc, ← mul_assoc]

/-- The Θ₀-annihilator is contained in the annihilator after the boundary factor. -/
theorem boundaryLayer_ann_le {d p q : ℕ} (Θ₀ : FormAlgebra d) (η : matrixModel (Fin d)) :
    thetaAnnihilator d p q Θ₀ ≤ thetaAnnihilator d p q (Θ₀ * matrixForm η.val) := by
  intro x hx
  have hc : matrixForm η.val * x.val = x.val * matrixForm η.val := by
    have he : Even ((p+q)*(1+1)) := (show Even (1+1) from ⟨1,rfl⟩).mul_left _
    simpa only [he.neg_one_pow, one_smul] using forms_graded_comm (matrixForm_mem_forms η.val) x.property
  change (Θ₀ * matrixForm η.val) * x.val = 0
  rw [mul_assoc, hc, ← mul_assoc, (thetaAnnihilator_mem d p q Θ₀ x).mp hx, zero_mul]

/-- The kernel is exactly the image of the larger annihilator in the true quotient. -/
theorem boundaryLayerKernel_eq_map {d p q : ℕ} (Θ₀ : FormAlgebra d) (η : matrixModel (Fin d)) :
    boundaryLayerKernel (p:=p) (q:=q) Θ₀ η =
      (thetaAnnihilator d p q (Θ₀ * matrixForm η.val)).map (thetaAnnihilator d p q Θ₀).mkQ := by
  have he : (boundaryLayerKernel (p:=p) (q:=q) Θ₀ η).comap
      (thetaAnnihilator d p q Θ₀).mkQ = thetaAnnihilator d p q (Θ₀ * matrixForm η.val) := by
    ext x
    change Submodule.Quotient.mk x ∈ boundaryLayerKernel Θ₀ η ↔ _
    rw [boundaryLayerKernel_mk, thetaAnnihilator_mem]
  rw [← he]
  symm
  apply Submodule.map_comap_eq_self
  rw [LinearMap.range_eq_top.mpr (Submodule.mkQ_surjective _)]
  exact le_top

/-- Quotienting the original lower space by B₁ is precisely the lower space for Θ₀η. -/
def boundaryLayerQuotientEquiv {d p q : ℕ} (Θ₀ : FormAlgebra d) (η : matrixModel (Fin d)) :
    (quotientHR d p q Θ₀ ⧸ boundaryLayerKernel Θ₀ η) ≃ₗ[ℂ]
      quotientHR d p q (Θ₀ * matrixForm η.val) := by
  rw [boundaryLayerKernel_eq_map]
  exact Submodule.quotientQuotientEquivQuotient _ _ (boundaryLayer_ann_le Θ₀ η)

/-- Exact single-layer rank drop, before any strict continuation. -/
theorem boundaryLayer_rank_drop {d p q : ℕ} (Θ₀ : FormAlgebra d) (η : matrixModel (Fin d)) :
    Module.finrank ℂ (quotientHR d p q (Θ₀ * matrixForm η.val)) +
      Module.finrank ℂ (boundaryLayerKernel (p:=p) (q:=q) Θ₀ η) =
        Module.finrank ℂ (quotientHR d p q Θ₀) := by
  letI : FiniteDimensional ℂ (FormAlgebra d) := Module.Finite.of_basis (exteriorFormBasis d)
  have he := (boundaryLayerQuotientEquiv (p:=p) (q:=q) Θ₀ η).finrank_eq
  have hn := (boundaryLayerKernel (p:=p) (q:=q) Θ₀ η).finrank_quotient_add_finrank
  rw [he] at hn
  exact hn

/-- In total degree two or three, every bidegree with both components positive has one pure lower side. -/
theorem boundaryLayer_pure_degree (p q m : ℕ) (hp : 0 < p) (hq : 0 < q)
    (hm : m=2 ∨ m=3) (hpq : p+q=m) : p-1=0 ∨ q-1=0 := by
  omega

/-- Strict continuations preserve both conjugate pure quotients' actual annihilators. -/
theorem boundaryLayer_strict_pure {d r : ℕ} (E : matrixModel (Fin d)) (hE : E.val.PosDef)
    (T S : List (matrixModel (Fin d))) (hT : liAlmostGoodPrefix E T)
    (hn : wedgePrefix (T.map Subtype.val) ≠ 0) (hS : liStrictContinuation E T S)
    (hd : T.length + S.length + r ≤ d) :
    thetaAnnihilator d r 0 (wedgePrefix ((T++S).map Subtype.val)) =
      thetaAnnihilator d r 0 (wedgePrefix (T.map Subtype.val)) ∧
    thetaAnnihilator d 0 r (wedgePrefix ((T++S).map Subtype.val)) =
      thetaAnnihilator d 0 r (wedgePrefix (T.map Subtype.val)) :=
  pureContinuationInjective E hE T S hT hn hS hd

/-- The true lower quotient has exactly one boundary layer, while every sufficiently
small admissible perturbation has the same lower dimension as Θ₀. -/
theorem liBoundaryKernels {d p q m : ℕ} (E η lam : matrixModel (Fin d))
    (T S C : List (matrixModel (Fin d))) (hE : E.val.PosDef)
    (hg : liAlmostGoodPrefix E (T ++ [η] ++ S))
    (hn : wedgePrefix ((T ++ [η] ++ S).map Subtype.val) ≠ 0)
    (hb : η ∉ liPrefixCone E T) (hs : liStrictContinuation E (T ++ [η]) S)
    (hC : ∀ A ∈ C, A ∈ liPrefixCone E (T ++ [η] ++ S))
    (hLam : lam ∈ liPrefixCone E (T ++ [η] ++ S))
    (hp : 0 < p) (hq : 0 < q) (hm : m = 2 ∨ m = 3) (hpq : p+q=m)
    (hdeg : (T ++ [η] ++ S).length + (p-1) + (q-1) ≤ d) :
    let Θ₀ := wedgePrefix (T.map Subtype.val)
    let Θ := wedgePrefix ((T ++ [η] ++ S).map Subtype.val)
    let K := boundaryLayerKernel (p:=p-1) (q:=q-1) Θ₀ η
    (∀ x : forms d (p-1) (q-1), Submodule.Quotient.mk x ∈ K ↔
      (Θ₀ * matrixForm η.val) * x.val = 0) ∧
    ∃ δ : ℝ, 0 < δ ∧ ∀ ε : ℝ, 0 < ε → ε < δ →
      let L := T ++ [strictLinePoint η E ε] ++ S
      let Θε := wedgePrefix (L.map Subtype.val)
      liAlmostGoodPrefix E L ∧
      (∀ j ≤ L.length, wedgePrefix ((L.take j).map Subtype.val) ≠ 0) ∧
      liStrictContinuation E T (strictLinePoint η E ε :: S) ∧
      liBoundaryStepCount E [] L + 1 = liBoundaryStepCount E [] (T ++ [η] ++ S) ∧
      (∀ A ∈ C, A ∈ liPrefixCone E L) ∧ lam ∈ liPrefixCone E L ∧
      Θε = Θ + (ε : ℂ) • wedgePrefix ((T ++ [E] ++ S).map Subtype.val) ∧
      Module.finrank ℂ (quotientHR d (p-1) (q-1) Θε) =
        Module.finrank ℂ (quotientHR d (p-1) (q-1) Θ₀) ∧
      Module.finrank ℂ (quotientHR d (p-1) (q-1) Θ) + Module.finrank ℂ K =
        Module.finrank ℂ (quotientHR d (p-1) (q-1) Θ₀) := by
  dsimp only
  refine ⟨fun x => boundaryLayerKernel_mk _ _ x, ?_⟩
  have hT : liAlmostGoodPrefix E T := boundaryPrefix_of_append E T (η :: S)
    (by simpa [List.append_assoc] using hg)
  have hTη : liAlmostGoodPrefix E (T ++ [η]) :=
    boundaryPrefix_of_append E (T ++ [η]) S hg
  have hTηn : wedgePrefix ((T ++ [η]).map Subtype.val) ≠ 0 := by
    intro hz
    apply hn
    simp only [wedgePrefix, List.map_append, List.prod_append] at hz ⊢
    rw [hz, zero_mul]
  have hTn : wedgePrefix (T.map Subtype.val) ≠ 0 := by
    intro hz
    apply hTηn
    simp only [wedgePrefix, List.map_append, List.prod_append] at hz ⊢
    rw [hz, zero_mul]
  have hw : wedgePrefix ((T ++ [η]).map Subtype.val) =
      wedgePrefix (T.map Subtype.val) * matrixForm η.val := by
    simp [wedgePrefix,List.map_append,List.prod_append]
  have hdeg' : (T ++ [η]).length + S.length + ((p-1)+(q-1)) ≤ d := by
    simp only [List.length_append, List.length_singleton] at hdeg ⊢
    omega
  have horig := boundaryLayer_strict_pure E hE (T++[η]) S hTη hTηn hs hdeg'
  have hdrop := boundaryLayer_rank_drop (p:=p-1) (q:=q-1) (wedgePrefix (T.map Subtype.val)) η
  obtain ⟨δ,hδ,hδprop⟩ := liBoundaryAdmissible E η lam T S C hE hg hn hb hs hC hLam
  refine ⟨δ,hδ,fun ε hε hεδ => ?_⟩
  obtain ⟨hl,hgood,hnall,hstrict,hcount,hct,hlam,haff⟩ := hδprop ε hε hεδ
  have hnewdeg : T.length + (strictLinePoint η E ε :: S).length + ((p-1)+(q-1)) ≤ d := by
    simp only [List.length_cons, List.length_append, List.length_singleton] at hdeg ⊢
    omega
  have hnew := boundaryLayer_strict_pure E hE T (strictLinePoint η E ε :: S) hT hTn hstrict hnewdeg
  refine ⟨hgood,hnall,hstrict,hcount,hct,hlam,haff,?_⟩
  rcases boundaryLayer_pure_degree p q m hp hq hm hpq with hp0 | hq0
  · have hp1 : p = 1 := by omega
    subst p
    have hr : (1-1)+(q-1) = q-1 := by omega
    rw [hr] at hnew horig
    simp only [Nat.reduceSub, Nat.zero_add] at hdrop ⊢
    have hnsub : thetaAnnihilator d 0 (q-1)
        (wedgePrefix ((T ++ [strictLinePoint η E ε] ++ S).map Subtype.val)) =
        thetaAnnihilator d 0 (q-1) (wedgePrefix (T.map Subtype.val)) := by
      simpa only [Nat.reduceSub,Nat.zero_add,List.append_assoc,List.singleton_append] using hnew.2
    have hosub : thetaAnnihilator d 0 (q-1)
        (wedgePrefix ((T ++ [η] ++ S).map Subtype.val)) =
        thetaAnnihilator d 0 (q-1) (wedgePrefix ((T ++ [η]).map Subtype.val)) := by
      simpa only [Nat.reduceSub,Nat.zero_add,List.append_assoc,List.singleton_append] using horig.2
    simp only [quotientHR] at hdrop ⊢
    constructor
    · rw [hnsub]
    · rw [hosub,hw]
      exact hdrop
  · have hq1 : q = 1 := by omega
    subst q
    simp only [Nat.reduceSub, Nat.add_zero] at hdrop ⊢
    have hnsub : thetaAnnihilator d (p-1) 0
        (wedgePrefix ((T ++ [strictLinePoint η E ε] ++ S).map Subtype.val)) =
        thetaAnnihilator d (p-1) 0 (wedgePrefix (T.map Subtype.val)) := by
      simpa only [Nat.reduceSub,Nat.add_zero,List.append_assoc,List.singleton_append] using hnew.1
    have hosub : thetaAnnihilator d (p-1) 0
        (wedgePrefix ((T ++ [η] ++ S).map Subtype.val)) =
        thetaAnnihilator d (p-1) 0 (wedgePrefix ((T ++ [η]).map Subtype.val)) := by
      simpa only [Nat.reduceSub,Nat.add_zero,List.append_assoc,List.singleton_append] using horig.1
    simp only [quotientHR] at hdrop ⊢
    constructor
    · rw [hnsub]
    · rw [hosub,hw]
      exact hdrop

/-- An actual singular boundary line satisfies the hypotheses in mixed bidegree (1,1). -/
theorem liBoundaryKernels_witness :
    let E := determinantDirection (ι := Fin 2)
    ∃ δ : ℝ, 0 < δ ∧ ∀ ε : ℝ, 0 < ε → ε < δ →
      liAlmostGoodPrefix E [strictLinePoint liE11 E ε] ∧
      Module.finrank ℂ (quotientHR 2 0 0
        (wedgePrefix ([strictLinePoint liE11 E ε].map Subtype.val))) =
        Module.finrank ℂ (quotientHR 2 0 0 (wedgePrefix ([] : List (Matrix (Fin 2) (Fin 2) ℂ)))) := by
  let E := determinantDirection (ι := Fin 2)
  have hE : E.val.PosDef := Matrix.PosDef.one
  have hc := liPrefixCone_eq_hyperbolic E [] (Nat.zero_le _) (determinantCone (ι := Fin 2)) rfl rfl
  have hclosed : liE11 ∈ liPrefixClosedCone E [] := by
    change liE11 ∈ closure (liPrefixCone E [])
    rw [hc, ← hyperbolicClosedCone, determinant_closedCone]
    exact liE11_psd
  have hg : liAlmostGoodPrefix E [liE11] := by
    refine ⟨by decide, ?_⟩
    intro j hj
    have hj0 : j=0 := by simpa using hj
    subst j
    exact ⟨by simp,hclosed⟩
  have hn : wedgePrefix ([liE11].map Subtype.val) ≠ 0 :=
    liHeadWedge_ne_zero (by decide) liE11_psd liE11_ne_zero
  have hb : liE11 ∉ liPrefixCone E [] := by
    rw [hc,determinant_openCone]
    intro hp
    exact hp.det_pos.ne' liE11_singular
  have hs : liStrictContinuation E [liE11] [] :=
    (liStrictContinuation_empty E [liE11]).2 (by decide)
  have hlam : E ∈ liPrefixCone E [liE11] := by
    rw [liE11_actual_cone]
    simp [E,determinantDirection]
  have hh := liBoundaryKernels (p:=1) (q:=1) (m:=2) E liE11 E [] [] [] hE
    (by simpa using hg) (by simpa using hn) hb (by simpa using hs)
    (by simp) (by simpa using hlam) (by decide) (by decide) (Or.inl rfl) rfl (by decide)
  obtain ⟨_,δ,hδ,hprop⟩ := hh
  refine ⟨δ,hδ,fun ε hε hεδ => ?_⟩
  obtain ⟨hgood,_,_,_,_,_,_,hrank,_⟩ := hprop ε hε hεδ
  exact ⟨by simpa using hgood, hrank⟩

end
end AnisotropicBarriers
