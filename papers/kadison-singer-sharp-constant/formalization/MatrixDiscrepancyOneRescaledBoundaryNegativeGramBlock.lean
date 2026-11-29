import MatrixDiscrepancyEndpointRadicalsAndSchurInertia
import MatrixDiscrepancyBoundaryOneLayerFiltrationAndPureRankDrop
import MatrixDiscrepancyPositivityOfTheOneBoundaryLayer

open Matrix Filter Topology Set Module
open AnisotropicBarriers.HyperbolicSplit
open AnisotropicBarriers.RankOneRestriction
open scoped BigOperators ComplexOrder

namespace AnisotropicBarriers.BoundaryStability
noncomputable section

variable {V W : Type*} [AddCommGroup V] [Module ℂ V] [AddCommGroup W] [Module ℂ W]

private theorem real_smul_diag (F : Form V) (r : ℝ) (v : V) :
    (F ((r : ℂ) • v) ((r : ℂ) • v)).re = r ^ 2 * (F v v).re := by
  rw [F.map_smul, LinearMap.smul_apply, LinearMap.map_smulₛₗ, smul_eq_mul, smul_eq_mul]
  simp [Complex.mul_re,pow_two,mul_assoc]

/-- Strict diagonal negativity is locally stable for a quadratic pencil, even for an
abstract finite-dimensional space carrying no topology. -/
theorem eventually_negative [FiniteDimensional ℂ V] (F₀ F₁ F₂ : Form V)
    (h₀ : ∀ x : V, x ≠ 0 → (F₀ x x).re < 0) :
    ∀ᶠ t : ℝ in 𝓝 0, ∀ x : V, x ≠ 0 →
      (F₀ x x).re + t * (F₁ x x).re + t ^ 2 * (F₂ x x).re < 0 := by
  classical
  let b := Module.finBasis ℂ V
  let X := Fin (finrank ℂ V) → ℂ
  let e : X ≃ₗ[ℂ] V := b.equivFun.symm
  let q (F : Form V) (v : X) : ℝ := (F (e v) (e v)).re
  have hq (F : Form V) : Continuous (q F) := by
    have hc : Continuous (fun v : X =>
        (star v ⬝ᵥ (LinearMap.toMatrix₂ b b F.flip) *ᵥ v).re) :=
      Complex.continuous_re.comp
        (continuous_id.star.dotProduct (continuous_const.matrix_mulVec continuous_id))
    convert hc using 1
    funext v
    exact congrArg Complex.re (star_dotProduct_toMatrix₂_mulVec (B := F.flip) b v v).symm
  let P (t : ℝ) (v : X) := q F₀ v + t * q F₁ v + t ^ 2 * q F₂ v
  have hc : Continuous (fun z : ℝ × X => P z.1 z.2) :=
    ((hq F₀).comp continuous_snd).add (continuous_fst.mul ((hq F₁).comp continuous_snd)) |>.add
      ((continuous_fst.pow 2).mul ((hq F₂).comp continuous_snd))
  have hunif : ∀ᶠ t : ℝ in 𝓝 0, ∀ v ∈ Metric.sphere (0 : X) 1, P t v < 0 := by
    apply (isCompact_sphere (0 : X) 1).eventually_forall_of_forall_eventually
    intro v hv
    have hvn : v ≠ 0 := by
      rintro rfl
      simpa using mem_sphere_zero_iff_norm.mp hv
    have he : e v ≠ 0 := (map_ne_zero_iff e e.injective).mpr hvn
    exact hc.continuousAt.eventually_lt continuousAt_const
      (by simpa [P,q] using h₀ (e v) he)
  filter_upwards [hunif] with t ht x hx
  let v := e.symm x
  have hv : v ≠ 0 := (map_ne_zero_iff e.symm e.symm.injective).mpr hx
  let r : ℝ := ‖v‖⁻¹
  have hr : 0 < r := inv_pos.mpr (norm_pos_iff.mpr hv)
  have hs : (r : ℂ) • v ∈ Metric.sphere (0 : X) 1 := by
    rw [mem_sphere_zero_iff_norm, norm_smul]
    rw [Complex.norm_real, Real.norm_eq_abs, abs_of_pos hr]
    exact inv_mul_cancel₀ (norm_ne_zero_iff.mpr hv)
  have hn := ht _ hs
  have he : e ((r : ℂ) • v) = (r : ℂ) • x := by rw [e.map_smul, LinearEquiv.apply_symm_apply]
  simp only [P,q,he,real_smul_diag] at hn
  have hz : r^2 * ((F₀ x x).re + t * (F₁ x x).re + t ^ 2 * (F₂ x x).re) < 0 := by
    convert hn using 1
    ring
  exact neg_of_mul_neg_right hz (sq_nonneg _)

/-- A maximizer of the complex negative dimension exists. -/
theorem index_attained [FiniteDimensional ℂ V] (F : Form V) :
    EndpointSchur.index F ∈ EndpointSchur.negDims F := by
  have hb : BddAbove (EndpointSchur.negDims F) := by
    refine ⟨finrank ℂ V, ?_⟩
    rintro _ ⟨N,rfl,-⟩
    exact N.finrank_le
  apply Nat.sSup_mem _ hb
  refine ⟨0,⊥,by simp,?_⟩
  exact fun _ hx => (hx (Subsingleton.elim _ _)).elim

/-- A strictly negative pullback gives an injective copy of its full dimension. -/
theorem finrank_le_index [FiniteDimensional ℂ V] (F : Form V) (f : W →ₗ[ℂ] V)
    (hn : ∀ x ≠ 0, (F (f x) (f x)).re < 0) : finrank ℂ W ≤ EndpointSchur.index F := by
  have hi : Function.Injective f := by
    apply LinearMap.ker_eq_bot.mp
    apply LinearMap.ker_eq_bot'.mpr
    intro x hx
    by_contra h
    simpa [hx] using hn x h
  have hb : BddAbove (EndpointSchur.negDims F) := by
    refine ⟨finrank ℂ V, ?_⟩
    rintro _ ⟨N,rfl,-⟩
    exact N.finrank_le
  apply le_csSup hb
  refine ⟨_,(LinearEquiv.ofInjective f hi).finrank_eq.symm,?_⟩
  rintro ⟨_,x,rfl⟩ hx
  apply hn
  rintro rfl
  apply hx
  exact Subtype.ext (map_zero _)

end
end AnisotropicBarriers.BoundaryStability

namespace AnisotropicBarriers
noncomputable section
set_option maxHeartbeats 600000

/-- The true λ-times-layer representative in the mixed bidegree. -/
def boundaryMixedLift {d p q : ℕ} (Θ₀ : FormAlgebra d)
    (η lam : matrixModel (Fin d)) :
    boundaryLayerKernel (p:=p) (q:=q) Θ₀ η →ₗ[ℂ] forms d (p+1) (q+1) :=
  (formWedgeRight (matrix11 lam)).comp (boundaryLayerSection Θ₀ η)

/-- The balanced λ-factor commutes with both possible pure layer bidegrees. -/
theorem boundaryMixedLift_apply {d p q : ℕ} (Θ₀ : FormAlgebra d)
    (η lam : matrixModel (Fin d)) (x : boundaryLayerKernel (p:=p) (q:=q) Θ₀ η) :
    (boundaryMixedLift Θ₀ η lam x).val =
      matrixForm lam.val * (boundaryLayerSection Θ₀ η x).val := by
  change (boundaryLayerSection Θ₀ η x).val * matrixForm lam.val = _
  have he : Even ((p+q)*(1+1)) := (show Even (1+1) from ⟨1,rfl⟩).mul_left _
  have hc := forms_graded_comm (matrixForm_mem_forms lam.val) (boundaryLayerSection Θ₀ η x).property
  simpa only [he.neg_one_pow,one_smul] using hc.symm

/-- The unperturbed original prefix annihilates every lifted layer direction. -/
theorem boundaryMixedLift_original_annihilator {d p q : ℕ}
    (T S : List (matrixModel (Fin d))) (η lam : matrixModel (Fin d))
    (x : boundaryLayerKernel (p:=p) (q:=q) (factors T).val η) :
    (factors (T++[η]++S)).val * (boundaryMixedLift (factors T).val η lam x).val = 0 := by
  let β := boundaryLayerSection (factors T).val η x
  have hb : Submodule.Quotient.mk β ∈ boundaryLayerKernel (wedgePrefix (T.map Subtype.val)) η := by
    change (Submodule.Quotient.mk β : quotientHR d p q (factors T).val) ∈ _
    rw [boundaryLayerSection_mk]
    exact x.property
  have hz := boundaryLayer_original_kills T S η β hb
  change wedgePrefix ((T++[η]++S).map Subtype.val) * (β.val * matrixForm lam.val) = 0
  rw [← mul_assoc,hz,zero_mul]

/-- Every original mixed cross pairing with a lifted layer direction vanishes. -/
theorem boundaryMixedLift_original_pair_zero {d p q : ℕ}
    (T S C : List (matrixModel (Fin d))) (η lam : matrixModel (Fin d))
    (x : boundaryLayerKernel (p:=p) (q:=q) (factors T).val η)
    (y : forms d (p+1) (q+1)) :
    liHRRaw d (p+1) (q+1) ((factors (T++[η]++S)).val * (factors C).val)
      (boundaryMixedLift (factors T).val η lam x).val y.val = 0 := by
  let Θ := (factors (T++[η]++S)).val
  let X := boundaryMixedLift (factors T).val η lam x
  have hX : X ∈ thetaAnnihilator d (p+1) (q+1) Θ :=
    (thetaAnnihilator_mem _ _ _ _ _).2 (boundaryMixedLift_original_annihilator T S η lam x)
  have hz : (Submodule.Quotient.mk X : quotientHR d (p+1) (q+1) Θ) = 0 :=
    (Submodule.Quotient.mk_eq_zero _).2 hX
  rw [← quotientSignedPair_eq_liHRRaw (factors_real (T++[η]++S)) (factors_real C)
    (factors C).property X y, hz]
  simp

/-- The opposite unperturbed cross term also vanishes, by the descended Hermitian pairing. -/
theorem boundaryMixedLift_original_pair_zero_right {d p q : ℕ}
    (T S C : List (matrixModel (Fin d))) (η lam : matrixModel (Fin d))
    (x : boundaryLayerKernel (p:=p) (q:=q) (factors T).val η)
    (y : forms d (p+1) (q+1)) :
    liHRRaw d (p+1) (q+1) ((factors (T++[η]++S)).val * (factors C).val)
      y.val (boundaryMixedLift (factors T).val η lam x).val = 0 := by
  let Θ := (factors (T++[η]++S)).val
  let X := boundaryMixedLift (factors T).val η lam x
  have hX : X ∈ thetaAnnihilator d (p+1) (q+1) Θ :=
    (thetaAnnihilator_mem _ _ _ _ _).2 (boundaryMixedLift_original_annihilator T S η lam x)
  have hz : (Submodule.Quotient.mk X : quotientHR d (p+1) (q+1) Θ) = 0 :=
    (Submodule.Quotient.mk_eq_zero _).2 hX
  rw [← quotientSignedPair_eq_liHRRaw (factors_real (T++[η]++S)) (factors_real C)
    (factors C).property y X, hz]
  simp

/-- The actual signed form is affine in its exterior weight. -/
theorem boundaryHRRaw_add {d p q : ℕ} (A B x y : FormAlgebra d) :
    liHRRaw d p q (A+B) x y = liHRRaw d p q A x y + liHRRaw d p q B x y := by
  simp [liHRRaw,add_mul,map_add,mul_add]

theorem boundaryHRRaw_smul {d p q : ℕ} (c : ℂ) (A x y : FormAlgebra d) :
    liHRRaw d p q (c • A) x y = c * liHRRaw d p q A x y := by
  simp [liHRRaw,smul_mul_assoc,map_smul,smul_eq_mul,mul_left_comm]

/-- Every entry of the actual perturbed mixed form is affine in ε. -/
theorem boundaryMixedForm_affine {d p q : ℕ}
    (E η : matrixModel (Fin d)) (T S C : List (matrixModel (Fin d))) (ε : ℝ)
    (x y : forms d p q) :
    liHRRaw d p q ((factors (T++[strictLinePoint η E ε]++S)).val * (factors C).val)
      x.val y.val =
    liHRRaw d p q ((factors (T++[η]++S)).val * (factors C).val) x.val y.val +
      (ε : ℂ) * liHRRaw d p q ((factors (T++[E]++S)).val * (factors C).val) x.val y.val := by
  have ha := boundaryShift_wedge E η T S ε
  have hw : (factors (T++[strictLinePoint η E ε]++S)).val * (factors C).val =
      (factors (T++[η]++S)).val * (factors C).val +
      (ε:ℂ) • ((factors (T++[E]++S)).val * (factors C).val) := by
    change wedgePrefix ((T++[strictLinePoint η E ε]++S).map Subtype.val) * _ = _
    rw [ha]
    simp only [factors,add_mul,smul_mul_assoc]
  rw [hw,boundaryHRRaw_add,boundaryHRRaw_smul]

/-- The mixed λ-layer cross terms vanish at ε=0 and hence are exactly O(ε). -/
theorem boundaryMixedLift_cross_affine {d p q : ℕ}
    (E η lam : matrixModel (Fin d)) (T S C : List (matrixModel (Fin d))) (ε : ℝ)
    (x : boundaryLayerKernel (p:=p) (q:=q) (factors T).val η)
    (y : forms d (p+1) (q+1)) :
    liHRRaw d (p+1) (q+1)
      ((factors (T++[strictLinePoint η E ε]++S)).val * (factors C).val)
      (boundaryMixedLift (factors T).val η lam x).val y.val =
    (ε : ℂ) * liHRRaw d (p+1) (q+1)
      ((factors (T++[E]++S)).val * (factors C).val)
      (boundaryMixedLift (factors T).val η lam x).val y.val := by
  have ha := boundaryShift_wedge E η T S ε
  have hw : (factors (T++[strictLinePoint η E ε]++S)).val * (factors C).val =
      (factors (T++[η]++S)).val * (factors C).val +
      (ε:ℂ) • ((factors (T++[E]++S)).val * (factors C).val) := by
    change wedgePrefix ((T++[strictLinePoint η E ε]++S).map Subtype.val) * _ = _
    rw [ha]
    simp only [factors,add_mul,smul_mul_assoc]
  rw [hw,boundaryHRRaw_add,boundaryHRRaw_smul,
    boundaryMixedLift_original_pair_zero T S C η lam x y,zero_add]

/-- Exact finite-dimensional rescaling identity: the mixed terms are linear in t,
while the new diagonal is constant after ε=t². -/
theorem boundaryRescaledGram {V : Type*} [AddCommGroup V] [Module ℂ V]
    (F : HyperbolicSplit.Form V) (t : ℝ) (ht : t ≠ 0) (v w : V)
    (a b c d e : ℂ)
    (hvv : F v v = c + (t:ℂ)^2*d)
    (hwv : F w v = (t:ℂ)^2*a)
    (hvw : F v w = (t:ℂ)^2*b)
    (hww : F w w = -((t:ℂ)^2*e)) :
    F (v + ((t:ℂ)⁻¹) • w) (v + ((t:ℂ)⁻¹) • w) =
      c + (t:ℂ)^2*d + (t:ℂ)*(a+b) - e := by
  have ht' : (t:ℂ) ≠ 0 := by exact_mod_cast ht
  simp only [map_add, LinearMap.add_apply, LinearMap.smul_apply, map_smulₛₗ,
    smul_eq_mul, Complex.star_def, Complex.conj_inv, Complex.conj_ofReal]
  rw [hvv,hwv,hvw,hww]
  simp only [RingHom.id_apply]
  field_simp [ht']
  <;> ring

/-- Algebraic Gram expansion before taking real parts. -/
theorem boundaryGram_algebra {V X Y : Type*} [AddCommGroup V] [Module ℂ V]
    [AddCommGroup X] [Module ℂ X] [AddCommGroup Y] [Module ℂ Y]
    (Q₀ Q₁ : HyperbolicSplit.Form V) (E₁ : HyperbolicSplit.Form Y)
    (a : X →ₗ[ℂ] V) (b : Y →ₗ[ℂ] V)
    (hba : ∀ x y, Q₀ (b x) (a y) = 0)
    (hab : ∀ x y, Q₀ (a y) (b x) = 0)
    (hbb : ∀ x y, Q₀ (b x) (b y) = 0)
    (hbb₁ : ∀ x y, Q₁ (b x) (b y) = -E₁ x y)
    (t : ℝ) (v : X) (w : Y) :
    (Q₀ + ((t:ℂ)^2) • Q₁) ((t:ℂ) • a v + b w) ((t:ℂ) • a v + b w) =
      (t:ℂ)^2 * (Q₀ (a v) (a v) - E₁ w w +
        (t:ℂ) * (Q₁ (a v) (b w) + Q₁ (b w) (a v)) +
        (t:ℂ)^2 * Q₁ (a v) (a v)) := by
  simp only [LinearMap.add_apply, LinearMap.smul_apply, map_add, map_smulₛₗ, smul_eq_mul,
    Complex.star_def, Complex.conj_ofReal, RingHom.id_apply]
  rw [hba,hab,hbb,hbb₁]
  ring

/-- The coefficient in the λ-layer is strictly negative for all nonzero B₁ classes. -/
theorem boundaryMixedLift_negative {d p q : ℕ} (hm : p+q≤1)
    (E η lam : matrixModel (Fin d)) (T S C : List (matrixModel (Fin d)))
    (hE : E.val.PosDef) (hg : liAlmostGoodPrefix E (T++[η]++S))
    (hn : (factors (T++[η]++S)).val≠0) (hb : η ∉ liPrefixCone E T)
    (hs : liStrictContinuation E (T++[η]) S)
    (hC : ∀ A ∈ C, A ∈ liPrefixCone E (T++[η]++S))
    (hlam : lam ∈ liPrefixCone E (T++[η]++S))
    (hd : (T++[η]++S).length + C.length + (p+1) + (q+1) = d) :
    ∃ δ : ℝ, 0<δ ∧ ∀ ε : ℝ, 0<ε → ε<δ →
      ∀ x : boundaryLayerKernel (p:=p) (q:=q) (factors T).val η, x≠0 →
      (liHRRaw d (p+1) (q+1)
        ((factors (T++[strictLinePoint η E ε]++S)).val * (factors C).val)
        (matrixForm lam.val * (boundaryLayerSection (factors T).val η x).val)
        (matrixForm lam.val * (boundaryLayerSection (factors T).val η x).val)).re < 0 := by
  obtain ⟨_, hpos, δ, hδ, hsign⟩ := liBoundaryIndex hm E η lam T S C hE hg hn hb hs hC hlam hd
  refine ⟨δ,hδ,fun ε he heδ x hx => ?_⟩
  let β := boundaryLayerSection (factors T).val η x
  have hβ : Submodule.Quotient.mk β = x.val := boundaryLayerSection_mk _ _ x
  have hp := (hsign ε he heδ x x β β hβ hβ).2
  rw [hp, Complex.neg_re, Complex.mul_re]
  simp only [Complex.ofReal_re, Complex.ofReal_im, zero_mul, sub_zero]
  exact neg_lt_zero.mpr (mul_pos he (hpos x hx))

/-- Stability of negative index for an affine form with a new null layer. -/
theorem boundaryIndexStability {V K : Type*} [AddCommGroup V] [Module ℂ V]
    [FiniteDimensional ℂ V] [AddCommGroup K] [Module ℂ K] [FiniteDimensional ℂ K]
    (Q₀ Q₁ : HyperbolicSplit.Form V) (E₁ : HyperbolicSplit.Form K) (b₀ : K →ₗ[ℂ] V)
    (hE : ∀ x : K, x ≠ 0 → 0 < (E₁ x x).re)
    (hleft : ∀ x y, Q₀ (b₀ x) y = 0) (hright : ∀ x y, Q₀ y (b₀ x) = 0)
    (hlayer : ∀ x y, Q₁ (b₀ x) (b₀ y) = -E₁ x y) :
    ∃ ρ : ℝ, 0 < ρ ∧ ∀ t : ℝ, t ≠ 0 → |t| < ρ →
      EndpointSchur.index Q₀ + Module.finrank ℂ K ≤
        EndpointSchur.index (Q₀ + ((t:ℂ)^2) • Q₁) := by
  obtain ⟨N, hNdim, hNneg⟩ := BoundaryStability.index_attained Q₀
  let W := N × K
  let a : W →ₗ[ℂ] V := N.subtype.comp (LinearMap.fst ℂ N K)
  let b : W →ₗ[ℂ] V := b₀.comp (LinearMap.snd ℂ N K)
  let L : HyperbolicSplit.Form W := EndpointSchur.direct (EndpointSchur.pull Q₀ N.subtype) (-E₁)
  let M : HyperbolicSplit.Form W := EndpointSchur.pull Q₁ (a+b) - EndpointSchur.pull Q₁ a - EndpointSchur.pull Q₁ b
  let R : HyperbolicSplit.Form W := EndpointSchur.pull Q₁ a
  have ha (z : W) : a z = z.1.val := rfl
  have hb (z : W) : b z = b₀ z.2 := rfl
  have hL : ∀ z : W, z ≠ 0 → (L z z).re < 0 := by
    rintro ⟨v,w⟩ hz
    change (Q₀ v v + (-E₁) w w).re < 0
    rw [Complex.add_re, LinearMap.neg_apply, LinearMap.neg_apply, Complex.neg_re]
    by_cases hv : v = 0
    · have hw : w ≠ 0 := by intro hw; apply hz; exact Prod.ext hv hw
      have hv0 : (v : V) = 0 := by simpa using congrArg Subtype.val hv
      simpa [hv0] using neg_lt_zero.mpr (hE w hw)
    · have hw : 0 ≤ (E₁ w w).re := by
        by_cases hw : w = 0
        · simp [hw]
        · exact (hE w hw).le
      linarith [hNneg v hv]
  have hba (z z' : W) : Q₀ (b z) (a z') = 0 := by rw [hb,ha]; exact hleft _ _
  have hab (z z' : W) : Q₀ (a z') (b z) = 0 := by rw [hb,ha]; exact hright _ _
  have hbb (z z' : W) : Q₀ (b z) (b z') = 0 := by rw [hb,hb]; exact hleft _ _
  let E₁' : HyperbolicSplit.Form W := EndpointSchur.pull E₁ (LinearMap.snd ℂ N K)
  have hbb₁ (z z' : W) : Q₁ (b z) (b z') = -E₁' z z' := by
    change Q₁ (b z) (b z') = -E₁ z.2 z'.2
    rw [hb,hb]
    exact hlayer _ _
  obtain ⟨ρ,hρ,hρprop⟩ := Metric.eventually_nhds_iff.mp
    (BoundaryStability.eventually_negative L M R hL)
  refine ⟨ρ,hρ,fun t ht htρ => ?_⟩
  let f : W →ₗ[ℂ] V := (t:ℂ) • a + b
  have hnegative : ∀ z : W, z ≠ 0 → ((Q₀ + ((t:ℂ)^2) • Q₁) (f z) (f z)).re < 0 := by
    intro z hz
    have hsneg := hρprop (show dist t 0 < ρ by simpa [Real.dist_eq] using htρ) z hz
    have hg := boundaryGram_algebra (V:=V) (X:=W) (Y:=W) Q₀ Q₁ E₁' a b hba hab hbb hbb₁ t z z
    change (Q₀ + ((t:ℂ)^2) • Q₁) (f z) (f z) = _ at hg
    have hLa : L z z = Q₀ (a z) (a z) - E₁' z z := by
      change Q₀ z.1.val z.1.val + (-E₁) z.2 z.2 = _
      rw [ha]
      rfl
    have hMa : M z z = Q₁ (a z) (b z) + Q₁ (b z) (a z) := by
      change Q₁ (a z + b z) (a z + b z) - Q₁ (a z) (a z) - Q₁ (b z) (b z) = _
      simp only [map_add,LinearMap.add_apply]
      ring
    have hRa : R z z = Q₁ (a z) (a z) := rfl
    have hgramC : (Q₀ + ((t:ℂ)^2) • Q₁) (f z) (f z) = (t:ℂ)^2 *
        (L z z + (t:ℂ) * (M z z) + (t:ℂ)^2 * (R z z)) := by
      rw [hLa,hMa,hRa]
      exact hg
    have hgram := congrArg Complex.re hgramC
    simp only [← Complex.ofReal_pow,Complex.mul_re,Complex.add_re,
      Complex.ofReal_re,Complex.ofReal_im,zero_mul,sub_zero] at hgram
    rw [← Complex.ofReal_pow]
    rw [hgram]
    exact mul_neg_of_pos_of_neg (sq_pos_of_ne_zero ht) hsneg
  have hi := BoundaryStability.finrank_le_index (Q₀ + ((t:ℂ)^2) • Q₁) f hnegative
  rw [Module.finrank_prod, hNdim] at hi
  exact hi

/-- The one-layer lower bound for the genuine perturbed mixed negative index. -/
theorem liBoundaryAsymptotic {d p q : ℕ} (hm : p+q≤1)
    (E η lam : matrixModel (Fin d)) (T S C : List (matrixModel (Fin d)))
    (hE : E.val.PosDef) (hg : liAlmostGoodPrefix E (T++[η]++S))
    (hn : (factors (T++[η]++S)).val≠0) (hb : η ∉ liPrefixCone E T)
    (hs : liStrictContinuation E (T++[η]) S)
    (hC : ∀ A ∈ C, A ∈ liPrefixCone E (T++[η]++S))
    (hlam : lam ∈ liPrefixCone E (T++[η]++S))
    (hd : (T++[η]++S).length + C.length + (p+1) + (q+1) = d) :
    ∃ δ : ℝ, 0<δ ∧ ∀ ε : ℝ, 0<ε → ε<δ →
      EndpointSchur.index
        (hrRepresentative (p:=p+1) (q:=q+1)
          ((factors (T++[η]++S)).val*(factors C).val) 1) +
        Module.finrank ℂ (boundaryLayerKernel (p:=p) (q:=q) (factors T).val η) ≤
      EndpointSchur.index
        (hrRepresentative (p:=p+1) (q:=q+1)
          ((factors (T++[strictLinePoint η E ε]++S)).val*(factors C).val) 1) := by
  letI : FiniteDimensional ℂ (FormAlgebra d) := Module.Finite.of_basis (exteriorFormBasis d)
  let V := forms d (p+1) (q+1)
  let K := boundaryLayerKernel (p:=p) (q:=q) (factors T).val η
  let Q₀ : HyperbolicSplit.Form V := hrRepresentative ((factors (T++[η]++S)).val*(factors C).val) 1
  let Q₁ : HyperbolicSplit.Form V := hrRepresentative ((factors (T++[E]++S)).val*(factors C).val) 1
  let E₁ : HyperbolicSplit.Form K := boundaryLayerEOne E η lam T S C
  let b : K →ₗ[ℂ] V := boundaryMixedLift (factors T).val η lam
  have hQ0 (v w : V) : Q₀ v w = liHRRaw d (p+1) (q+1)
      ((factors (T++[η]++S)).val * (factors C).val) v.val w.val := by
    simp [Q₀,hrRepresentative,liHRRaw]
  have hQ1 (v w : V) : Q₁ v w = liHRRaw d (p+1) (q+1)
      ((factors (T++[E]++S)).val * (factors C).val) v.val w.val := by
    simp [Q₁,hrRepresentative,liHRRaw]
  have hleft (x : K) (y : V) : Q₀ (b x) y = 0 := by
    rw [hQ0]
    exact boundaryMixedLift_original_pair_zero T S C η lam x y
  have hright (x : K) (y : V) : Q₀ y (b x) = 0 := by
    rw [hQ0]
    exact boundaryMixedLift_original_pair_zero_right T S C η lam x y
  obtain ⟨_, hEpos, δ₀, hδ₀, hsign⟩ := liBoundaryIndex hm E η lam T S C hE hg hn hb hs hC hlam hd
  let ε₀ := δ₀/2
  have hε₀ : 0 < ε₀ := half_pos hδ₀
  have hε₀δ : ε₀ < δ₀ := by dsimp [ε₀]; linarith
  have hlayer (x y : K) : Q₁ (b x) (b y) = -E₁ x y := by
    let β := boundaryLayerSection (factors T).val η x
    let γ := boundaryLayerSection (factors T).val η y
    have hβ : Submodule.Quotient.mk β = x.val := boundaryLayerSection_mk _ _ x
    have hγ : Submodule.Quotient.mk γ = y.val := boundaryLayerSection_mk _ _ y
    have hsign' := (hsign ε₀ hε₀ hε₀δ x y β γ hβ hγ).2
    have haf := boundaryMixedForm_affine E η T S C ε₀ (b x) (b y)
    rw [boundaryMixedLift_apply, boundaryMixedLift_apply] at haf
    have hz := boundaryMixedLift_original_pair_zero T S C η lam x (b y)
    rw [boundaryMixedLift_apply, boundaryMixedLift_apply] at hz
    rw [hz,zero_add] at haf
    rw [haf] at hsign'
    have hne : (ε₀:ℂ) ≠ 0 := by exact_mod_cast ne_of_gt hε₀
    apply (mul_left_cancel₀ hne)
    rw [hQ1,boundaryMixedLift_apply,boundaryMixedLift_apply]
    simpa only [mul_neg] using hsign'
  obtain ⟨ρ,hρ,hρprop⟩ := boundaryIndexStability Q₀ Q₁ E₁ b hEpos hleft hright hlayer
  refine ⟨ρ^2, sq_pos_of_pos hρ, ?_⟩
  intro ε hε hεδ
  let t := Real.sqrt ε
  have ht : 0 < t := Real.sqrt_pos.2 hε
  have ht2 : t^2 = ε := Real.sq_sqrt hε.le
  have htρ : |t| < ρ := by rw [abs_of_pos ht]; nlinarith [sq_nonneg (t+ρ)]
  have hi := hρprop t (ne_of_gt ht) htρ
  have heq : hrRepresentative (p:=p+1) (q:=q+1)
      ((factors (T++[strictLinePoint η E ε]++S)).val*(factors C).val) 1 =
      Q₀ + ((t:ℂ)^2) • Q₁ := by
    ext x y
    have hQε : hrRepresentative (p:=p+1) (q:=q+1)
        ((factors (T++[strictLinePoint η E ε]++S)).val*(factors C).val) 1 x y =
        liHRRaw d (p+1) (q+1)
          ((factors (T++[strictLinePoint η E ε]++S)).val*(factors C).val) x.val y.val := by
      simp [hrRepresentative,liHRRaw]
    rw [hQε]
    simp only [LinearMap.add_apply,LinearMap.smul_apply,smul_eq_mul,hQ0,hQ1]
    rw [boundaryMixedForm_affine E η T S C ε x y, ← ht2, Complex.ofReal_pow]
  rw [← heq] at hi
  exact hi

/-- The one-layer estimate includes a genuine nonzero singular-boundary example. -/
theorem liBoundaryAsymptotic_nonzero_witness :
    let U : LiRestrictionFrame 3 := ⟨1,by simp,by simp⟩
    let H := U.normalForm
    let E := determinantDirection (ι:=Fin 4)
    let K := boundaryLayerKernel (p:=0) (q:=1) ((factors ([] : List (matrixModel (Fin 4)))).val) H
    ∃ x : K, x≠0 ∧ 0 < (boundaryLayerEOne E H E [] [] [] x x).re ∧
      ∃ δ : ℝ, 0 < δ ∧ ∀ ε : ℝ, 0 < ε → ε < δ →
        (liHRRaw 4 1 2 (matrixForm (strictLinePoint H E ε).val)
          (matrixForm E.val * dbar 0) (matrixForm E.val * dbar 0)).re < 0 :=
  liBoundaryIndex_nonzero_witness

end
end AnisotropicBarriers
