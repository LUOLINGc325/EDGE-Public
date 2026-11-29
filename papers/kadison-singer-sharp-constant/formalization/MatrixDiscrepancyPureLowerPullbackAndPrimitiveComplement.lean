import MatrixDiscrepancyPerfectExteriorCoefficientPairing
import MatrixDiscrepancyAnnihilatorExteriorQuotient
import MatrixDiscrepancyPureTypePairingAndRadical
import MatrixDiscrepancyInertiaAfterDualAnnihilatorRestriction

open Matrix
open scoped BigOperators ComplexOrder
namespace AnisotropicBarriers
noncomputable section

/-- In all mixed bidegrees of total degree at most three, wedging a pure
lower form by a real (1,1)-form reverses Li's Hodge sign. -/
theorem pureLower_sign {p q : ℕ} (h : p + q ≤ 1) :
    liHRSign (p+1) (q+1) = -liHRSign p q := by
  have hp : p ≤ 1 := by omega
  have hq : q ≤ 1 := by omega
  interval_cases p <;> interval_cases q <;> norm_num [liHRSign, Complex.I_sq] at *

/-- Every (1,1)-form commutes with every homogeneous form. -/
theorem pureLower_even_comm {d p q : ℕ} (eta : forms d 1 1) (x : forms d p q) :
    eta.val * x.val = x.val * eta.val := by
  simpa using forms_graded_comm eta.property x.property

/-- Exact negative pullback on homogeneous representatives. -/
theorem pureLower_raw_pullback {d p q : ℕ} (h : p + q ≤ 1)
    (Ω : FormAlgebra d) (eta : forms d 1 1) (heta : formConj d eta.val = eta.val)
    (x y : forms d p q) :
    liHRRaw d (p+1) (q+1) Ω (eta.val * x.val) (eta.val * y.val) =
      -liHRRaw d p q (Ω * eta.val ^ 2) x.val y.val := by
  have hc := pureLower_even_comm eta x
  have halg : Ω * (eta.val * x.val) * (eta.val * formConj d y.val) =
      (Ω * eta.val ^ 2) * x.val * formConj d y.val := by
    calc
      _ = Ω * eta.val * (x.val * eta.val) * formConj d y.val := by noncomm_ring
      _ = _ := by rw [← hc]; noncomm_ring
  simp only [liHRRaw, map_mul, heta]
  rw [halg, pureLower_sign h]
  ring

/-- Pure lower forms are strictly positive on the actual quotient. -/
theorem pureLower_quotient_positive {d p q k : ℕ} {Θ : FormAlgebra d}
    (C : forms d k k) (hΘ : formConj d Θ = Θ) (hC : formConj d C.val = C.val)
    (h : LiPurePairing d p q (Θ*C.val) Θ) (x : quotientHR d p q Θ) (hx : x ≠ 0) :
    0 < (quotientSignedPair Θ C.val hΘ hC x x).re :=
  h.quotient_positive C hΘ hC x hx

namespace PurePullback

open RankOneRestriction

def twoSlots {d k : ℕ} (C : forms d k k) (η : forms d 1 1) : forms d (k+2) (k+2) :=
  ⟨C.val * η.val ^ 2, wedge_mem_forms C.property (formPower11_mem η 2)⟩

theorem twoSlots_real {d k : ℕ} {C : forms d k k} {η : forms d 1 1}
    (hC : formConj d C.val = C.val) (hη : formConj d η.val = η.val) :
    formConj d (twoSlots C η).val = (twoSlots C η).val := by
  simp [twoSlots, hC, hη]

/-- The pullback identity on the descended forms, on arbitrary classes. -/
theorem pullback {d p q k : ℕ} (h : p+q≤1) (Θ : FormAlgebra d)
    (C : forms d k k) (η : forms d 1 1) (hΘ : formConj d Θ = Θ)
    (hC : formConj d C.val = C.val) (hη : formConj d η.val = η.val)
    (x y : quotientHR d p q Θ) :
    quotientSignedPair Θ C.val hΘ hC (quotientWedgeRight Θ η x) (quotientWedgeRight Θ η y) =
      -quotientSignedPair Θ (twoSlots C η).val hΘ (twoSlots_real hC hη) x y := by
  induction x using Submodule.Quotient.induction_on with
  | _ x =>
    induction y using Submodule.Quotient.induction_on with
    | _ y =>
      rw [quotientWedgeRight_mk, quotientWedgeRight_mk, quotientSignedPair_eq_liHRRaw hΘ hC C.property,
        quotientSignedPair_eq_liHRRaw hΘ (twoSlots_real hC hη) (twoSlots C η).property]
      change liHRRaw d (p+1) (q+1) (Θ*C.val) (x.val*η.val) (y.val*η.val) =
        -liHRRaw d p q (Θ*(C.val*η.val^2)) x.val y.val
      rw [← pureLower_even_comm η x, ← pureLower_even_comm η y, ← mul_assoc]
      exact pureLower_raw_pullback h _ η hη x y

theorem sign_ne_zero (p q : ℕ) : liHRSign p q ≠ 0 := by
  exact mul_ne_zero (zpow_ne_zero _ Complex.I_ne_zero) (pow_ne_zero _ (by norm_num))

theorem cross {d p q k : ℕ} {Θ : FormAlgebra d}
    (C : forms d k k) (η : forms d 1 1) (hΘ : formConj d Θ = Θ)
    (hC : formConj d C.val = C.val) (hη : formConj d η.val = η.val)
    (x : forms d (p+1) (q+1)) (y : forms d p q) :
    quotientSignedPair Θ C.val hΘ hC (Submodule.Quotient.mk x)
      (quotientWedgeRight Θ η (Submodule.Quotient.mk y)) =
    liHRSign (p+1) (q+1) * formTopCoefficient d
      (((Θ*C.val*η.val)*x.val) * formConj d y.val) := by
  rw [quotientWedgeRight_mk, quotientSignedPair_eq_liHRRaw hΘ hC C.property]
  change liHRSign _ _ * formTopCoefficient d ((Θ*C.val*x.val)*formConj d (y.val*η.val)) = _
  rw [map_mul (formConj d),hη]
  congr 2
  have hy := pureLower_even_comm η (⟨formConj d y.val, formConj_mem_forms y.property⟩ : forms d q p)
  change η.val * formConj d y.val = formConj d y.val * η.val at hy
  rw [← hy]
  calc
    _ = (Θ*C.val)*(x.val*η.val)*formConj d y.val := by noncomm_ring
    _ = _ := by rw [← pureLower_even_comm η x]; noncomm_ring



private theorem dual_test {d a b : ℕ} {v : FormAlgebra d} (hv : v ∈ forms d a b)
    (ht : ∀ z ∈ forms d (d-a) (d-b), formTopCoefficient d (v*z) = 0) : v=0 := by
  by_cases near : a=d ∧ b=d-1 ∧ 0<d
  · obtain ⟨rfl,rfl,hd⟩ := near
    apply (formDual hd hv).2
    simpa only [Nat.sub_self, show a-(a-1)=1 by omega] using ht
  · exact formDual_left hv ht

/-- Perfect exterior duality identifies the entire kernel on the quotient. -/
theorem primitive_iff {d p q a k : ℕ} {Θ : FormAlgebra d} (hbal : Θ ∈ forms d a a)
    (hd : a+k+(p+1)+(q+1)=d) (C : forms d k k) (η : forms d 1 1)
    (hΘ : formConj d Θ = Θ) (hC : formConj d C.val = C.val)
    (hη : formConj d η.val = η.val) (x : quotientHR d (p+1) (q+1) Θ) :
    x ∈ quotientMixedPrimitive Θ C η ↔
      ∀ y : quotientHR d p q Θ, quotientSignedPair Θ C.val hΘ hC x (quotientWedgeRight Θ η y)=0 := by
  induction x using Submodule.Quotient.induction_on with
  | _ x =>
    rw [quotientMixedPrimitive_mk]
    constructor
    · intro hx y
      induction y using Submodule.Quotient.induction_on with
      | _ y => rw [cross C η hΘ hC hη x y, hx, zero_mul, map_zero, mul_zero]
    · intro hz
      apply dual_test (wedge_mem_forms (wedge_mem_forms (wedge_mem_forms hbal C.property)
        η.property) x.property)
      intro t ht
      have ht' : t ∈ forms d q p := by
        convert ht using 2 <;> omega
      let y : forms d p q := ⟨formConj d t, formConj_mem_forms ht'⟩
      have hh := hz (Submodule.Quotient.mk y)
      rw [cross C η hΘ hC hη x y] at hh
      have he := (mul_eq_zero.mp hh).resolve_left (sign_ne_zero _ _)
      simpa only [y, formConj_involutive d t] using he

private theorem cone_step {d : ℕ} (E : matrixModel (Fin d)) (hE : E.val.PosDef)
    (T : List (matrixModel (Fin d))) (hT : liAlmostGoodPrefix E T)
    (hn : wedgePrefix (T.map Subtype.val)≠0) (A : matrixModel (Fin d)) (hl : T.length<d)
    (ha : A ∈ liPrefixCone E T) : liPrefixCone E T ⊆ liPrefixCone E (T++[A]) := by
  obtain ⟨K,hK,hD,he,_⟩ := closedPrefix_cone_model E hE T hT T.length le_rfl (by simpa using hn)
  simp only [List.take_length] at hK hD
  obtain ⟨K',hK',_,he',hsub⟩ := boundaryPrefixModel_step E T hl K hK hD he A
    (subset_closure ha) (liPrefix_snoc_nonzero hl ha)
  rw [liPrefixCone_eq_hyperbolic E T hl.le K hK he,
    liPrefixCone_eq_hyperbolic E (T++[A]) (by simp; omega) K' hK' he']
  exact hsub

/-- In particular, every polarizer from the original prefix cone is an admissible
polarizer after any strict continuation. -/
theorem cone_after_continuation {d : ℕ} (E : matrixModel (Fin d)) (hE : E.val.PosDef)
    (T C : List (matrixModel (Fin d))) (hT : liAlmostGoodPrefix E T)
    (hn : wedgePrefix (T.map Subtype.val)≠0) (hs : liStrictContinuation E T C) :
    liPrefixCone E T ⊆ liPrefixCone E (T++C) := by
  induction C using List.reverseRecOn with
  | nil => simp
  | append_singleton C A ih =>
    obtain ⟨hC,hl,hA⟩ := (liStrictContinuation_snoc E T C A).mp hs
    have hg := liAlmostGoodPrefix_append_strict E T C hT hC
    have hnC : wedgePrefix ((T++C).map Subtype.val)≠0 := by
      simpa using liStrictContinuation_partial_ne_zero hC hn C.length le_rfl
    simpa only [List.append_assoc] using (ih hC).trans
      (cone_step E hE (T++C) hg hnC A (by simpa using hl) hA)

/-- The given primitive reference is strict in both successive slots. The second
membership follows from actual derivative-cone inclusion. -/
theorem two_slots_strict {d : ℕ} (E : matrixModel (Fin d)) (hE : E.val.PosDef)
    (T C : List (matrixModel (Fin d))) (hT : liAlmostGoodPrefix E T)
    (hn : wedgePrefix (T.map Subtype.val)≠0) (hs : liStrictContinuation E T C)
    (ell : matrixModel (Fin d)) (hell : ell ∈ liPrefixCone E (T++C))
    (hd : T.length+C.length+2≤d) : liStrictContinuation E T (C++[ell,ell]) := by
  have h₁ := (liStrictContinuation_snoc E T C ell).2 ⟨hs,by omega,hell⟩
  have hg := liAlmostGoodPrefix_append_strict E T C hT hs
  have hC : wedgePrefix ((T++C).map Subtype.val)≠0 := by
    simpa using liStrictContinuation_partial_ne_zero hs hn C.length le_rfl
  have h₂ := cone_step E hE (T++C) hg hC ell (by simp; omega) hell hell
  simpa only [List.append_assoc,List.singleton_append] using
    (liStrictContinuation_snoc E T (C++[ell]) ell).2
      ⟨h₁,by simp; omega,by simpa only [List.append_assoc] using h₂⟩

 
theorem lower_pure {d p q : ℕ} (hm : p+q≤1) (E : matrixModel (Fin d)) (hE : E.val.PosDef)
    (T C : List (matrixModel (Fin d))) (ell : matrixModel (Fin d))
    (hT : liAlmostGoodPrefix E T) (hn : (factors T).val ≠ 0)
    (hs : liStrictContinuation E T (C++[ell,ell]))
    (hd : T.length+C.length+(p+1)+(q+1)=d) :
    LiPurePairing d p q ((factors T).val * (twoSlots (factors C) (matrix11 ell)).val) (factors T).val := by
  have hdeg : T.length+(C++[ell,ell]).length+(p+q)=d := by simp; omega
  have H := (liPure E hE).2.1 (p:=p+q) T (C++[ell,ell]) hT hn hs hdeg
  have he : wedgePrefix ((T++(C++[ell,ell])).map Subtype.val) =
      (factors T).val * (twoSlots (factors C) (matrix11 ell)).val := by
    simp [factors, twoSlots, matrix11, wedgePrefix, List.prod_append, pow_two]
  rw [he] at H
  rcases (show p=0 ∨ q=0 by omega) with h|h
  · subst p
    simpa [factors] using H.2
  · subst q
    simpa [factors] using H.1

section Inertia

open scoped InnerProductSpace
open DualInertia

variable {V U : Type*} [AddCommGroup V] [Module ℂ V] [FiniteDimensional ℂ V]
  [AddCommGroup U] [Module ℂ U] [FiniteDimensional ℂ U]

abbrev HilbertCoordinates (V : Type*) [AddCommGroup V] [Module ℂ V] :=
  EuclideanSpace ℂ (Fin (Module.finrank ℂ V))

def coordinates : V ≃ₗ[ℂ] HilbertCoordinates V :=
  (Module.finBasis ℂ V).equivFun.trans (WithLp.linearEquiv 2 ℂ _).symm

/-- The Riesz operator of the actual sesquilinear form in finite Hilbert coordinates. -/
def operator (B : V →ₗ[ℂ] V →ₗ⋆[ℂ] ℂ) : HilbertCoordinates V →ₗ[ℂ] HilbertCoordinates V :=
  (riesz (E := HilbertCoordinates V)).symm.toLinearMap.comp
    ({ toFun := fun x ↦ (B.flip (coordinates.symm x)).comp coordinates.symm.toLinearMap
       map_add' := by intro x y; ext z; simp
       map_smul' := by intro c x; ext z; simp } :
      HilbertCoordinates V →ₗ⋆[ℂ] Module.Dual ℂ (HilbertCoordinates V))

theorem operator_inner (B : V →ₗ[ℂ] V →ₗ⋆[ℂ] ℂ) (x y : HilbertCoordinates V) :
    inner ℂ (operator B x) y = B (coordinates.symm y) (coordinates.symm x) := by
  change riesz (operator B x) y = _
  simp [operator]

theorem operator_symmetric (B : V →ₗ[ℂ] V →ₗ⋆[ℂ] ℂ) (hs : ∀ x y, star (B x y) = B y x) :
    (operator B).IsSymmetric := by
  intro x y
  rw [operator_inner, ← inner_conj_symm x (operator B y), operator_inner]
  exact (hs _ _).symm

theorem operator_quad (B : V →ₗ[ℂ] V →ₗ⋆[ℂ] ℂ) (hs : ∀ x y, star (B x y) = B y x) (v : V) :
    qr (operator B) (coordinates v) = (B v v).re := by
  simp only [qr, ← operator_symmetric B hs (coordinates v) (coordinates v),
    operator_inner, LinearEquiv.symm_apply_apply]

/-- The negative index counts the strictly negative eigenvalues of the Riesz operator. -/
def negativeIndex (B : V →ₗ[ℂ] V →ₗ⋆[ℂ] ℂ) (hs : ∀ x y, star (B x y) = B y x) : ℕ :=
  idx (operator_symmetric B hs) (-1)

/-- For a nonsingular form, a maximal-dimensional negative copy has positive orthogonal
complement. A nonpositive orthogonal line, the copy and the positive eigenspace violate
the finite-dimensional sign bound. -/
theorem positive_orthogonal (B : V →ₗ[ℂ] V →ₗ⋆[ℂ] ℂ) (hs : ∀ x y, star (B x y) = B y x)
    (hsep : ∀ x, (∀ y, B x y=0) → x=0) (f : U →ₗ[ℂ] V)
    (hneg : ∀ u ≠ 0, (B (f u) (f u)).re < 0) (hi : negativeIndex B hs = Module.finrank ℂ U)
    (v : V) (hv : v≠0) (hperp : ∀ u, B v (f u)=0) : 0 < (B v v).re := by
  classical
  by_contra! hvq
  let H := operator B
  let hH : H.IsSymmetric := operator_symmetric B hs
  have hinj : Function.Injective H := by
    apply LinearMap.ker_eq_bot.mp
    apply LinearMap.ker_eq_bot'.mpr
    intro x hx
    have hz : coordinates.symm x = (0 : V) := by
      apply hsep
      intro y
      have hxy := operator_inner B x (coordinates y)
      change H x = 0 at hx
      change inner ℂ (H x) (coordinates y) = _ at hxy
      simp only [hx,inner_zero_left,LinearEquiv.symm_apply_apply] at hxy
      rw [← hs, ← hxy, star_zero]
    simpa using congrArg coordinates hz
  let a : ℂ →ₗ[ℂ] HilbertCoordinates V := coordinates.toLinearMap.comp (LinearMap.toSpanSingleton ℂ V v)
  let b := coordinates.toLinearMap.comp f
  let P := espace hH (sel hH 1)
  have ha : Function.Injective a := by
    apply LinearMap.ker_eq_bot.mp
    apply LinearMap.ker_eq_bot'.mpr
    intro c hc
    change coordinates (c • v) = 0 at hc
    exact (smul_eq_zero.mp (coordinates.map_eq_zero_iff.mp hc)).resolve_right hv
  have hadd (c : ℂ) (u : U) : qr H (a c+b u)=qr H (a c)+qr H (b u) := by
    change qr (operator B) (coordinates (c • v)+coordinates (f u)) =
      qr (operator B) (coordinates (c • v))+qr (operator B) (coordinates (f u))
    rw [← map_add, operator_quad B hs, operator_quad B hs, operator_quad B hs]
    have h₁ : B (c • v) (f u) = 0 := by simp [hperp]
    have h₂ : B (f u) (c • v) = 0 := by rw [← hs, h₁, star_zero]
    simp only [map_add, LinearMap.add_apply, h₁, h₂, zero_add, add_zero, Complex.add_re]
  have hline (c : ℂ) : qr H (a c) ≤ 0 := by
    change qr (operator B) (coordinates (c • v)) ≤ 0
    rw [operator_quad B hs]
    have he : B (c • v) (c • v) = (Complex.normSq c : ℂ) * B v v := by
      simp only [map_smul, LinearMap.smul_apply, map_smulₛₗ, starRingEnd_apply,
        smul_eq_mul, ← mul_assoc]
      rw [mul_comm (star c) c]
      exact congrArg (fun z : ℂ ↦ z * B v v) (Complex.mul_conj c)
    rw [he, Complex.re_ofReal_mul]
    exact mul_nonpos_of_nonneg_of_nonpos (Complex.normSq_nonneg _) hvq
  have hb (u : U) (hu : u≠0) : qr H (b u)<0 := by
    change qr (operator B) (coordinates (f u)) < 0
    rw [operator_quad B hs]
    exact hneg u hu
  have hpos (z : P) (hz : z ≠ 0) : 0 < qr H (P.subtype z) := by
    simpa [qr] using strict hH 1 z.property (by simpa using hz)
  have hbound := signbound a b P.subtype ha (qr H) (qr0 H) hadd hline hb hpos
  have hsum := ambient_dim hH hinj
  change idx hH (-1) = _ at hi
  change Module.finrank ℂ ℂ + Module.finrank ℂ U + Module.finrank ℂ (espace hH (sel hH 1)) ≤
    Module.finrank ℂ (HilbertCoordinates V) at hbound
  rw [Module.finrank_self, dimspace] at hbound
  change 1 + Module.finrank ℂ U + idx hH 1 ≤ _ at hbound
  omega

end Inertia

scoped instance finiteQuotient {d p q : ℕ} (Θ : FormAlgebra d) :
    FiniteDimensional ℂ (quotientHR d p q Θ) := by
  let : Module.Finite ℂ (FormAlgebra d) := Module.Finite.of_basis (exteriorFormBasis d)
  infer_instance

theorem separating_of_radical {d p q k : ℕ} {Θ : FormAlgebra d} (C : forms d k k)
    (hΘ : formConj d Θ = Θ) (hC : formConj d C.val = C.val)
    (hrad : ∀ x : forms d p q, (∀ y : forms d p q, liHRRaw d p q (Θ*C.val) x.val y.val=0) ↔
      x ∈ thetaAnnihilator d p q Θ)
    (x : quotientHR d p q Θ) (hx : ∀ y, quotientSignedPair Θ C.val hΘ hC x y=0) : x=0 := by
  induction x using Submodule.Quotient.induction_on with
  | _ x =>
    apply (Submodule.Quotient.mk_eq_zero _).mpr
    apply (hrad x).mp
    intro y
    rw [← quotientSignedPair_eq_liHRRaw hΘ hC C.property]
    exact hx _

end PurePullback

open PurePullback RankOneRestriction
open scoped PurePullback

/-- In each of the three mixed bidegrees of total degree at most three, the two actual
strict slots give a negative isometric copy of the pure quotient. Its orthogonal
complement is exactly the primitive quotient. With the stated radical and negative
index, the signed form is strictly positive there. -/
theorem pureLefschetzPullback {d p q : ℕ} (hm : p+q≤1) (E : matrixModel (Fin d))
    (hE : E.val.PosDef) (T C : List (matrixModel (Fin d))) (ell : matrixModel (Fin d))
    (hT : liAlmostGoodPrefix E T) (hn : (factors T).val≠0)
    (hs : liStrictContinuation E T C) (hell : ell ∈ liPrefixCone E (T++C))
    (hd : T.length+C.length+(p+1)+(q+1)=d) :
    let Θ := (factors T).val
    let c := factors C
    let η := matrix11 ell
    let hη : formConj d η.val=η.val := formConj_matrixForm_hermitian ell
    let f := quotientWedgeRight (p:=p) (q:=q) Θ η
    let Q := quotientSignedPair (p:=p+1) (q:=q+1) Θ c.val (factors_real T) (factors_real C)
    let L := quotientSignedPair (p:=p) (q:=q) Θ (twoSlots c η).val (factors_real T)
      (twoSlots_real (factors_real C) hη)
    (∀ x y, Q (f x) (f y) = -L x y) ∧
    (∀ x ≠ 0, 0 < (L x x).re) ∧ Function.Injective f ∧
    (∀ x ≠ 0, (Q (f x) (f x)).re < 0) ∧
    (∀ x, x ∈ quotientMixedPrimitive Θ c η ↔ ∀ y, Q x (f y)=0) ∧
    ((∀ x : forms d (p+1) (q+1),
      (∀ y : forms d (p+1) (q+1), liHRRaw d (p+1) (q+1) (Θ*c.val) x.val y.val=0) ↔
        x ∈ thetaAnnihilator d (p+1) (q+1) Θ) →
      negativeIndex Q (quotientSignedPair_hermitian (factors_real T) (factors_real C)) =
        Module.finrank ℂ (quotientHR d p q Θ) →
      ∀ x ∈ quotientMixedPrimitive Θ c η, x ≠ 0 → 0 < (Q x x).re) := by
  dsimp only
  let Θ := (factors T).val
  let c := factors C
  let η := matrix11 ell
  have hη : formConj d η.val=η.val := formConj_matrixForm_hermitian ell
  let f := quotientWedgeRight (p:=p) (q:=q) Θ η
  let Q := quotientSignedPair (p:=p+1) (q:=q+1) Θ c.val (factors_real T) (factors_real C)
  have slots := two_slots_strict E hE T C hT hn hs ell hell (by omega)
  have hp := pullback hm Θ c η (factors_real T) (factors_real C) hη
  have hL := pureLower_quotient_positive (twoSlots c η) (factors_real T)
    (twoSlots_real (factors_real C) hη) (lower_pure hm E hE T C ell hT hn slots hd)
  have hneg (x : quotientHR d p q Θ) (hx : x≠0) : (Q (f x) (f x)).re<0 := by
    rw [show Q (f x) (f x) = _ from hp x x, Complex.neg_re]
    exact neg_lt_zero.mpr (hL x hx)
  have hf : Function.Injective f := by
    apply LinearMap.ker_eq_bot.mp
    apply LinearMap.ker_eq_bot'.mpr
    intro x hx
    by_contra hnz
    have hh := hneg x hnz
    simp [hx] at hh
  have hortho := primitive_iff (factors T).property hd c η (factors_real T) (factors_real C) hη
  refine ⟨hp,hL,hf,hneg,hortho,?_⟩
  intro hrad hindex x hx hne
  exact positive_orthogonal Q (quotientSignedPair_hermitian (factors_real T) (factors_real C))
    (separating_of_radical c (factors_real T) (factors_real C) hrad) f hneg hindex x hne
    ((hortho x).mp hx)

namespace PurePullback

open DualInertia
open scoped InnerProductSpace

set_option maxHeartbeats 900000 in
/-- A negative copy with positive orthogonal complement has precisely the spectral
negative index of its dimension. This also certifies the singular-prefix example. -/
private theorem index_of_positive_complement {V U : Type*}
    [AddCommGroup V] [Module ℂ V] [FiniteDimensional ℂ V]
    [AddCommGroup U] [Module ℂ U] [FiniteDimensional ℂ U]
    (B : V →ₗ[ℂ] V →ₗ⋆[ℂ] ℂ) (hs : ∀ x y, star (B x y) = B y x)
    (f : U →ₗ[ℂ] V) (hf : Function.Injective f)
    (hn : ∀ u ≠ 0, (B (f u) (f u)).re<0)
    (hp : ∀ x ≠ 0, (∀ u, B x (f u)=0) → 0<(B x x).re) :
    negativeIndex B hs = Module.finrank ℂ U := by
  classical
  let H := operator B
  let hH : H.IsSymmetric := operator_symmetric B hs
  let N := espace hH (sel hH (-1))
  let W := espace hH (sel hH (-1))ᶜ
  let b := coordinates.toLinearMap.comp f
  have hb : Function.Injective b := coordinates.injective.comp hf
  have hdis : Disjoint (LinearMap.range b) W := by
    rw [Submodule.disjoint_def]
    rintro _ ⟨u,rfl⟩ hw
    by_contra hne
    have hu : u ≠ 0 := fun e ↦ hne (by simp [e])
    have hh := weak hH (-1) hw
    change (-1) * qr (operator B) (coordinates (f u)) ≤ 0 at hh
    rw [operator_quad B hs] at hh
    linarith [hn u hu]
  have hbound := Submodule.finrank_add_finrank_le_of_disjoint hdis
  rw [LinearMap.finrank_range_of_inj hb] at hbound
  have hdim := dimsplit hH (-1)
  change idx hH (-1) + Module.finrank ℂ W = _ at hdim
  change idx hH (-1) = _
  apply le_antisymm _ (by omega)
  let obs : HilbertCoordinates V →ₗ⋆[ℂ] Module.Dual ℂ (HilbertCoordinates U) :=
    { toFun := fun x ↦ (B.flip (coordinates.symm x)).comp (f.comp coordinates.symm.toLinearMap)
      map_add' := by intro x y; ext z; simp
      map_smul' := by intro c x; ext z; simp }
  let test : N →ₗ[ℂ] HilbertCoordinates U :=
    (riesz (E := HilbertCoordinates U)).symm.toLinearMap.comp (obs.comp N.subtype)
  have ht : Function.Injective test := by
    apply LinearMap.ker_eq_bot.mp
    apply LinearMap.ker_eq_bot'.mpr
    intro z hz
    by_contra hne
    have hne' : (z : HilbertCoordinates V) ≠ 0 := by simpa using hne
    have htest : obs z = 0 := (riesz (E:=HilbertCoordinates U)).symm.map_eq_zero_iff.mp hz
    have horth (u : U) : B (coordinates.symm z) (f u)=0 := by
      rw [← hs]
      have he := congrArg (fun l : Module.Dual ℂ (HilbertCoordinates U) ↦ l (coordinates u)) htest
      have : B (f u) (coordinates.symm z)=0 := by simpa [obs] using he
      rw [this,star_zero]
    have hpos := hp _ (fun h ↦ hne' (coordinates.symm.map_eq_zero_iff.mp h)) horth
    have hneg := strict hH (-1) z.property hne'
    change 0 < (-1) * qr (operator B) z at hneg
    have he := operator_quad B hs (coordinates.symm z)
    rw [LinearEquiv.apply_symm_apply] at he
    linarith
  have hr := LinearMap.finrank_le_finrank_of_injective ht
  change Module.finrank ℂ (espace hH (sel hH (-1))) ≤ Module.finrank ℂ (EuclideanSpace ℂ
    (Fin (Module.finrank ℂ U))) at hr
  simpa [dimspace, idx] using hr

/-- For a middle-degree continuation with no additional factors, exterior
duality reads off the raw radical exactly. -/
private theorem middle_radical {d p q a : ℕ} (Θ : forms d a a) (hd : a+p+q=d)
    (x : forms d p q) :
    (∀ y : forms d p q, liHRRaw d p q Θ.val x.val y.val=0) ↔
      x ∈ thetaAnnihilator d p q Θ.val := by
  rw [thetaAnnihilator_mem]
  constructor
  · intro h
    apply formDual_left (wedge_mem_forms Θ.property x.property)
    intro z hz
    have hz' : z ∈ forms d q p := by convert hz using 2 <;> omega
    let y : forms d p q := ⟨formConj d z, formConj_mem_forms hz'⟩
    have he := (mul_eq_zero.mp (h y)).resolve_left (sign_ne_zero p q)
    simpa only [y,formConj_involutive d z] using he
  · intro h y
    simp [liHRRaw,h]

/-- Positive definiteness of the reference puts it in the cone at every retained
nonzero almost-good prefix. -/
private theorem reference_strict {d : ℕ} (E : matrixModel (Fin d)) (hE : E.val.PosDef)
    (T : List (matrixModel (Fin d))) (hg : liAlmostGoodPrefix E T)
    (hn : wedgePrefix (T.map Subtype.val) ≠ 0) : E ∈ liPrefixCone E T := by
  obtain ⟨K,hK,_,he,hcone⟩ := closedPrefix_cone_model E hE T hg T.length le_rfl (by simpa using hn)
  rw [liPrefixCone_eq_hyperbolic E T hg.1 K (by simpa using hK) he]
  exact hcone E hE

end PurePullback

/-- A coordinate rank-one boundary prefix in dimension four has a genuine annihilator in
the lower bidegree, a surviving negative wedge class and a nonzero positive primitive
class in bidegree (2,1). Both conditional hypotheses hold for this same prefix. -/
theorem pureLefschetzPullback_witness :
    ∃ E H : matrixModel (Fin 4), E.val.PosDef ∧ H.val.det=0 ∧ H.val≠0 ∧
      liAlmostGoodPrefix E [H] ∧ (factors [H]).val≠0 ∧ liStrictContinuation E [H] [E,E] ∧
      let Θ := (factors [H]).val
      let C := factors ([] : List (matrixModel (Fin 4)))
      let f := quotientWedgeRight (p:=1) (q:=0) Θ (matrix11 E)
      let Q := quotientSignedPair (p:=2) (q:=1) Θ C.val (factors_real [H]) (factors_real [])
      (∃ x ∈ thetaAnnihilator 4 1 0 Θ, x≠0) ∧
      (∀ x : forms 4 2 1, (∀ y : forms 4 2 1, liHRRaw 4 2 1 (Θ*C.val) x.val y.val=0) ↔
        x ∈ thetaAnnihilator 4 2 1 Θ) ∧
      negativeIndex Q (quotientSignedPair_hermitian (factors_real [H]) (factors_real [])) =
        Module.finrank ℂ (quotientHR 4 1 0 Θ) ∧
      (∃ x : quotientHR 4 1 0 Θ, x≠0 ∧ (Q (f x) (f x)).re<0) ∧
      ∃ z ∈ quotientMixedPrimitive Θ C (matrix11 E), z≠0 ∧ 0<(Q z z).re := by
  let U : LiRestrictionFrame 3 := ⟨1,by simp,by simp⟩
  let H := U.normalForm
  let E := determinantDirection (ι:=Fin 4)
  have hE : E.val.PosDef := Matrix.PosDef.one
  have hc : H.val = (1:ℂ) • U.normalForm.val := by simp [H]
  have hH : H.val = Matrix.single 0 0 1 := by
    have he := U.normalForm_adapted
    change U.matrixᴴ * U.normalForm.val * U.matrix = Matrix.single 0 0 1 at he
    simpa [H,U] using he
  have hn : H.val ≠ 0 := by
    intro hz
    have h := congrFun (congrFun (hH.symm.trans hz) (0:Fin 4)) (0:Fin 4)
    simp at h
  have hdet : H.val.det=0 := by
    rw [hH]
    apply Matrix.det_eq_zero_of_row_eq_zero (1 : Fin 4)
    intro j
    simp
  have hw := liHeadWedge_ne_zero (by decide : 1≤4) U.normalForm_psd hn
  have hg : liAlmostGoodPrefix E [H] := by
    refine ⟨by decide,?_⟩
    intro j hj
    have hj0 : j=0 := by simpa using hj
    subst j
    refine ⟨by simp,?_⟩
    change H ∈ closure (liPrefixCone E [])
    rw [liPrefixCone_eq_hyperbolic E [] (by decide) determinantCone rfl rfl,
      ← hyperbolicClosedCone,determinant_closedCone]
    exact U.normalForm_psd
  have hstep := PurePullback.reference_strict E hE [H] hg hw
  have he₀ := (liStrictContinuation_empty E [H]).mpr (by decide)
  have hs : liStrictContinuation E [H] [E,E] :=
    two_slots_strict E hE [H] [] hg hw he₀ E (by simpa using hstep) (by decide)
  refine ⟨E,H,hE,hdet,hn,hg,hw,hs,?_⟩
  let Θ := (factors [H]).val
  let C := factors ([] : List (matrixModel (Fin 4)))
  let η := matrix11 E
  let Q := quotientSignedPair (p:=2) (q:=1) Θ C.val (factors_real [H]) (factors_real [])
  let f := quotientWedgeRight (p:=1) (q:=0) Θ η
  have ht : Θ = matrixForm H.val := by simp [Θ,factors,wedgePrefix]
  have hk (z : FormAlgebra 4) : restrict U z=0 ↔ Θ*z=0 := by
    rw [ht]; exact restrict_kernel U H (c:=1) (by norm_num) hc z
  have hcomp : U.compress E.val = 1 := by
    change U.tailᴴ * (1 : Matrix (Fin 4) (Fin 4) ℂ) * U.tail = 1
    simpa using U.tail_isometry
  have he := pureLefschetzPullback (p:=1) (q:=0) (by decide) E hE [H] [] E hg hw he₀ (by simpa using hstep) (by decide)
  have horth : ∀ z : quotientHR 4 2 1 Θ, z ∈ quotientMixedPrimitive Θ C η ↔
      ∀ u, Q z (f u)=0 := he.2.2.2.2.1
  have hpos : listPositive 2 1 [H] [] E :=
    (listPositive_iff (p:=2) (q:=1) U H (c:=1) (by norm_num) hc [] [] E (by decide)).mpr
      (terminal _ (U.compress_posDef hE) (by decide))
  have hrad (x : forms 4 2 1) :
      (∀ y : forms 4 2 1, liHRRaw 4 2 1 (Θ*C.val) x.val y.val=0) ↔
        x ∈ thetaAnnihilator 4 2 1 Θ := by
    change (∀ y : forms 4 2 1, liHRRaw 4 2 1 (Θ*1) x.val y.val=0) ↔ _
    rw [mul_one]
    exact PurePullback.middle_radical (factors [H]) (by decide) x
  have hindex := PurePullback.index_of_positive_complement Q
    (quotientSignedPair_hermitian (factors_real [H]) (factors_real [])) f he.2.2.1 he.2.2.2.1
    (fun x hx h ↦ hpos x ((horth x).2 h) hx)
  refine ⟨?_,hrad,hindex,?_,?_⟩
  · let x : forms 4 1 0 := ⟨dz 0,dz_mem_forms _⟩
    have hx : restrict U (dz 0)=0 := by
      change pull U.tailᴴ (dz 0) = _
      rw [pull_dz]
      simp [U,LiRestrictionFrame.tail,Matrix.conjTranspose_apply,
        fun i : Fin 3 ↦ Ne.symm (Fin.succ_ne_zero i)]
    refine ⟨x,(thetaAnnihilator_mem _ _ _ _ _).2 ((hk _).1 hx),?_⟩
    intro hz
    have hv := congrArg Subtype.val hz
    simp [x,dz] at hv
  · let a : forms 4 1 0 := ⟨pull U.tail (dz (0:Fin 3)),pull_mem U.tail (dz_mem_forms _)⟩
    let u : quotientHR 4 1 0 Θ := Submodule.Quotient.mk a
    have hu : u≠0 := by
      intro hu
      have h := (hk a.val).2 ((thetaAnnihilator_mem _ _ _ _ _).1 ((Submodule.Quotient.mk_eq_zero _).1 hu))
      rw [show restrict U a.val = dz (0:Fin 3) from restrict_section U _] at h
      simp [dz] at h
    exact ⟨u,hu,he.2.2.2.1 u hu⟩
  · obtain ⟨y,hy,hpy,hyy⟩ := lefschetzOrdinary_middle_two_one
    let a : forms 4 2 1 := ⟨pull U.tail y, pull_mem U.tail hy⟩
    let z : quotientHR 4 2 1 Θ := Submodule.Quotient.mk a
    have hr : restrict U a.val = y := restrict_section U y
    have hpy' : matrixForm (1 : Matrix (Fin 3) (Fin 3) ℂ) * y=0 := by
      unfold lefschetzPrimitive at hpy
      rw [lefschetzWedge_pow_apply] at hpy
      simpa using hpy
    have hpz : z ∈ quotientMixedPrimitive Θ C η := by
      apply (quotientMixedPrimitive_mk Θ C η a).2
      change Θ * 1 * matrixForm E.val * a.val=0
      rw [mul_one,mul_assoc,← hk,map_mul (restrict U),restrict_matrix,hcomp,hr,hpy']
    have hnz : z≠0 := by
      intro h
      have hz := (hk a.val).2 ((thetaAnnihilator_mem _ _ _ _ _).1 ((Submodule.Quotient.mk_eq_zero _).1 h))
      rw [hr] at hz
      simp [hz,liHRRaw] at hyy
    exact ⟨z,hpz,hnz,he.2.2.2.2.2 hrad hindex z hpz hnz⟩

end
end AnisotropicBarriers
