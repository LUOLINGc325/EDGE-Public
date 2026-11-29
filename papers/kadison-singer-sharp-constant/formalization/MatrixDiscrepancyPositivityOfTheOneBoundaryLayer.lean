import MatrixDiscrepancyBoundaryOneLayerFiltrationAndPureRankDrop
import MatrixDiscrepancyPureTypePairingAndRadical
import MatrixDiscrepancyStrictContinuationIsInjectiveOnThePureLowerQuotient
import MatrixDiscrepancyPureLowerPullbackAndPrimitiveComplement

open Matrix
open AnisotropicBarriers.RankOneRestriction
open scoped BigOperators ComplexOrder

namespace AnisotropicBarriers
noncomputable section

/-- A linear section of the actual quotient map, restricted to B₁. -/
def boundaryLayerSection {d p q : ℕ} (Θ₀ : FormAlgebra d) (η : matrixModel (Fin d)) :
    boundaryLayerKernel (p:=p) (q:=q) Θ₀ η →ₗ[ℂ] forms d p q := by
  let N := thetaAnnihilator d p q Θ₀
  let f := N.mkQ
  exact (Classical.choose (f.exists_rightInverse_of_surjective
    (LinearMap.range_eq_top.mpr N.mkQ_surjective))).comp
      (boundaryLayerKernel (p:=p) (q:=q) Θ₀ η).subtype

/-- The section really represents each original quotient class. -/
theorem boundaryLayerSection_mk {d p q : ℕ} (Θ₀ : FormAlgebra d) (η : matrixModel (Fin d))
    (x : boundaryLayerKernel (p:=p) (q:=q) Θ₀ η) :
    (Submodule.Quotient.mk (boundaryLayerSection Θ₀ η x) : quotientHR d p q Θ₀) = x.val := by
  have hs := Classical.choose_spec ((thetaAnnihilator d p q Θ₀).mkQ.exists_rightInverse_of_surjective
    (LinearMap.range_eq_top.mpr (thetaAnnihilator d p q Θ₀).mkQ_surjective))
  exact LinearMap.congr_fun hs x.val

/-- Every section representative satisfies the true Θ₀η annihilation identity. -/
theorem boundaryLayerSection_annihilated {d p q : ℕ} (Θ₀ : FormAlgebra d)
    (η : matrixModel (Fin d)) (x : boundaryLayerKernel (p:=p) (q:=q) Θ₀ η) :
    (Θ₀ * matrixForm η.val) * (boundaryLayerSection Θ₀ η x).val = 0 := by
  apply (boundaryLayerKernel_mk Θ₀ η _).mp
  rw [boundaryLayerSection_mk]
  exact x.property

/-- The same quotient-kernel identity holds for every representative of a layer class. -/
theorem boundaryLayer_anyRepresentative {d p q : ℕ} (Θ₀ : FormAlgebra d)
    (η : matrixModel (Fin d)) (x : boundaryLayerKernel (p:=p) (q:=q) Θ₀ η)
    (β : forms d p q) (hβ : (Submodule.Quotient.mk β : quotientHR d p q Θ₀) = x.val) :
    (Θ₀ * matrixForm η.val) * β.val = 0 := by
  apply (boundaryLayerKernel_mk Θ₀ η β).mp
  rw [hβ]
  exact x.property

/-- Any actual layer representative is killed by the complete boundary prefix. -/
theorem boundaryLayer_original_kills {d p q : ℕ} (T S : List (matrixModel (Fin d)))
    (η : matrixModel (Fin d)) (β : forms d p q)
    (hβ : Submodule.Quotient.mk β ∈ boundaryLayerKernel (wedgePrefix (T.map Subtype.val)) η) :
    wedgePrefix ((T ++ [η] ++ S).map Subtype.val) * β.val = 0 := by
  have hkill := (boundaryLayerKernel_mk (wedgePrefix (T.map Subtype.val)) η β).mp hβ
  have hc : wedgePrefix (S.map Subtype.val) * β.val = β.val * wedgePrefix (S.map Subtype.val) := by
    have he : Even ((p+q)*(S.length+S.length)) :=
      (show Even (S.length+S.length) from ⟨S.length,rfl⟩).mul_left _
    simpa only [factors, he.neg_one_pow, one_smul] using forms_graded_comm (factors S).property β.property
  have hw : wedgePrefix ((T ++ [η] ++ S).map Subtype.val) =
      (wedgePrefix (T.map Subtype.val) * matrixForm η.val) * wedgePrefix (S.map Subtype.val) := by
    simp [wedgePrefix,List.map_append,List.prod_append,mul_assoc]
  rw [hw,mul_assoc,hc,← mul_assoc,hkill,zero_mul]

/-- The actual boundary pairing is exactly ε times its coefficient on all layer representatives. -/
theorem boundaryLayer_affine_raw {d p q r : ℕ} (E η : matrixModel (Fin d))
    (T S : List (matrixModel (Fin d))) (ε : ℝ) (β γ : forms d p q)
    (hβ : Submodule.Quotient.mk β ∈ boundaryLayerKernel (wedgePrefix (T.map Subtype.val)) η)
    (C : FormAlgebra d) (hC : C ∈ forms d r r) :
    liHRRaw d p q (wedgePrefix ((T ++ [strictLinePoint η E ε] ++ S).map Subtype.val) * C)
      β.val γ.val = (ε : ℂ) *
      liHRRaw d p q (wedgePrefix ((T ++ [E] ++ S).map Subtype.val) * C) β.val γ.val := by
  have hk := boundaryLayer_original_kills T S η β hβ
  have ha := boundaryShift_wedge E η T S ε
  unfold liHRRaw
  rw [ha]
  simp only [add_mul, smul_mul_assoc, mul_smul_comm, map_add, map_smul, smul_eq_mul]
  have hz : wedgePrefix ((T ++ [η] ++ S).map Subtype.val) * C * β.val = 0 := by
    have he : Even ((p+q)*(r+r)) := (show Even (r+r) from ⟨r,rfl⟩).mul_left _
    have hc : C * β.val = β.val * C := by
      simpa only [he.neg_one_pow, one_smul] using forms_graded_comm hC β.property
    rw [mul_assoc,hc,← mul_assoc,hk,zero_mul]
  rw [hz,zero_mul,map_zero,zero_add]
  ring

/-- Once the genuine pure pairing is available for the perturbed product,
its linear ε-coefficient is positive on every nonzero boundary-layer class. -/
theorem boundaryLayer_coefficient_positive {d p q r : ℕ} (E η : matrixModel (Fin d))
    (T S : List (matrixModel (Fin d))) (ε : ℝ) (hε : 0 < ε)
    (C : FormAlgebra d) (hC : C ∈ forms d r r)
    (hpure : LiPurePairing d p q
      (wedgePrefix ((T ++ [strictLinePoint η E ε] ++ S).map Subtype.val) * C)
      (wedgePrefix (T.map Subtype.val)))
    (x : boundaryLayerKernel (p:=p) (q:=q) (wedgePrefix (T.map Subtype.val)) η)
    (hx : x ≠ 0) :
    0 < (liHRRaw d p q (wedgePrefix ((T ++ [E] ++ S).map Subtype.val) * C)
      (boundaryLayerSection (wedgePrefix (T.map Subtype.val)) η x).val
      (boundaryLayerSection (wedgePrefix (T.map Subtype.val)) η x).val).re := by
  let β := boundaryLayerSection (wedgePrefix (T.map Subtype.val)) η x
  have hβ : Submodule.Quotient.mk β ∈
      boundaryLayerKernel (wedgePrefix (T.map Subtype.val)) η := by
    rw [boundaryLayerSection_mk]
    exact x.property
  have hβn : β ∉ thetaAnnihilator d p q (wedgePrefix (T.map Subtype.val)) := by
    intro hh
    apply hx
    apply Subtype.ext
    have hz := (Submodule.Quotient.mk_eq_zero (thetaAnnihilator d p q (wedgePrefix (T.map Subtype.val)))).mpr hh
    rw [boundaryLayerSection_mk] at hz
    exact hz
  have hpos : 0 < (liHRRaw d p q
      (wedgePrefix ((T ++ [strictLinePoint η E ε] ++ S).map Subtype.val) * C)
      β.val β.val).re := by
    exact lt_of_le_of_ne (hpure β).1 (fun hh => hβn ((hpure β).2.1.mp hh.symm))
  rw [boundaryLayer_affine_raw E η T S ε β β hβ C hC] at hpos
  have he : 0 < ε * (liHRRaw d p q (wedgePrefix ((T ++ [E] ++ S).map Subtype.val) * C)
      β.val β.val).re := by simpa using hpos
  exact (mul_pos_iff_of_pos_left hε).mp he

/-- Balanced pure pairings are independent of both quotient representatives. -/
theorem boundaryLayer_pair_representatives {d p q r : ℕ} (Θ C : FormAlgebra d)
    (hΘ : formConj d Θ = Θ) (hC : formConj d C = C) (hCb : C ∈ forms d r r)
    (β β' γ γ' : forms d p q)
    (hβ : (Submodule.Quotient.mk β : quotientHR d p q Θ) = Submodule.Quotient.mk β')
    (hγ : (Submodule.Quotient.mk γ : quotientHR d p q Θ) = Submodule.Quotient.mk γ') :
    liHRRaw d p q (Θ*C) β.val γ.val = liHRRaw d p q (Θ*C) β'.val γ'.val := by
  rw [← quotientSignedPair_eq_liHRRaw hΘ hC hCb β γ,
    ← quotientSignedPair_eq_liHRRaw hΘ hC hCb β' γ',hβ,hγ]

/-- The empty boundary layer is covered without requiring a nonzero vector. -/
theorem boundaryLayer_zero_vacuous {d p q : ℕ} (Θ₀ : FormAlgebra d) (η : matrixModel (Fin d))
    (hzero : boundaryLayerKernel (p:=p) (q:=q) Θ₀ η = ⊥) :
    ∀ x : boundaryLayerKernel (p:=p) (q:=q) Θ₀ η, x = 0 := by
  intro x
  apply Subtype.ext
  have hx : x.val ∈ (⊥ : Submodule ℂ (quotientHR d p q Θ₀)) := by
    simpa only [hzero] using x.property
  simpa using hx

/-- A real singular rank-one boundary form gives a genuinely nonzero B₁ class. -/
theorem boundaryLayer_nonzero_witness :
    let U : LiRestrictionFrame 1 := ⟨1,by simp,by simp⟩
    let H := U.normalForm
    H.val.PosSemidef ∧ H.val.det = 0 ∧
      ∃ x : boundaryLayerKernel (p:=1) (q:=0) (1 : FormAlgebra 2) H, x ≠ 0 := by
  let U : LiRestrictionFrame 1 := ⟨1,by simp,by simp⟩
  let H := U.normalForm
  let E : matrixModel (Fin 2) := ⟨1,Matrix.isHermitian_one⟩
  have hH : H.val = Matrix.single 0 0 1 := liPure_witness.1
  have hHne : H.val ≠ 0 := by
    rw [hH]
    intro hz
    have h := congrFun (congrFun hz (0:Fin 2)) (0:Fin 2)
    simp at h
  have hg : liRelativeGood E H [] := ⟨by decide,U.normalForm_psd,hHne,by simp⟩
  let β : forms 2 1 0 := ⟨dz 0,dz_mem_forms 0⟩
  have hpure := ((liPure E Matrix.PosDef.one).2.2 (p:=1) H [] hg (by decide)).1 β
  have hz : (liHRRaw 2 1 0 (matrixForm H.val) β.val β.val).re = 0 := liPure_witness.2.1
  have hann : matrixForm H.val * β.val = 0 := by
    apply (thetaAnnihilator_mem 2 1 0 (matrixForm H.val) β).mp
    apply hpure.2.1.mp
    simpa [wedgePrefix] using hz
  have hmem : (Submodule.Quotient.mk β : quotientHR 2 1 0 (1 : FormAlgebra 2)) ∈
      boundaryLayerKernel (1 : FormAlgebra 2) H := by
    apply (boundaryLayerKernel_mk 1 H β).mpr
    simpa using hann
  refine ⟨U.normalForm_psd, ?_, ⟨⟨Submodule.Quotient.mk β,hmem⟩,?_⟩⟩
  · rw [hH, Matrix.det_fin_two]
    norm_num [Matrix.single_apply]
  · intro hx
    have hq : (Submodule.Quotient.mk β : quotientHR 2 1 0 (1 : FormAlgebra 2)) = 0 :=
      congrArg Subtype.val hx
    have ha := (Submodule.Quotient.mk_eq_zero (thetaAnnihilator 2 1 0 (1 : FormAlgebra 2))).mp hq
    change (1 : FormAlgebra 2) * β.val = 0 at ha
    have hdz : dz (0:Fin 2) = 0 := by simpa [β] using ha
    have hn := (exteriorFormBasis 2).ne_zero {dzLabel (0:Fin 2)}
    rw [exteriorFormBasis_singleton] at hn
    exact hn hdz


private theorem boundaryLayer_testers_strict {d : ℕ} (E : matrixModel (Fin d)) (hE : E.val.PosDef)
    (L C : List (matrixModel (Fin d))) (hL : liAlmostGoodPrefix E L) (hn : (factors L).val ≠ 0)
    (hC : ∀ A ∈ C, A ∈ liPrefixCone E L) (hd : L.length+C.length≤d) :
    liStrictContinuation E L C := by
  induction C using List.reverseRecOn with
  | nil => exact (liStrictContinuation_empty E L).2 (by simpa using hd)
  | append_singleton C A ih =>
    have hl : L.length + C.length < d := by simp only [List.length_append, List.length_singleton] at hd; omega
    have hs := ih (fun A h => hC A (List.mem_append_left _ h)) hl.le
    exact (liStrictContinuation_snoc E L C A).2 ⟨hs,hl,
      (PurePullback.cone_after_continuation E hE L C hL hn hs) (hC A (by simp))⟩

private theorem boundaryLayer_transport {d p q : ℕ} (hm : p+q≤1)
    (E : matrixModel (Fin d)) (hE : E.val.PosDef) (T S : List (matrixModel (Fin d)))
    (hT : liAlmostGoodPrefix E T) (hn : (factors T).val≠0) (hs : liStrictContinuation E T S)
    (hd : T.length+S.length+(p+q)≤d) :
    thetaAnnihilator d p q (factors (T++S)).val = thetaAnnihilator d p q (factors T).val := by
  rcases (show p=0 ∨ q=0 by omega) with h|h
  · subst p
    exact (pureContinuationInjective (p:=q) E hE T S hT hn hs (by omega)).2
  · subst q
    exact (pureContinuationInjective (p:=p) E hE T S hT hn hs (by omega)).1

/-- The coefficient restricted to B₁, already descended in both variables on the Θ₀ quotient. -/
def boundaryLayerEOne {d p q : ℕ} (E η lam : matrixModel (Fin d))
    (T S C : List (matrixModel (Fin d))) :
    let K := boundaryLayerKernel (p:=p) (q:=q) (factors T).val η
    K →ₗ[ℂ] K →ₗ⋆[ℂ] ℂ :=
  let K := boundaryLayerKernel (p:=p) (q:=q) (factors T).val η
  let F := quotientSignedPair (p:=p) (q:=q) (factors T).val (factors (E::(S++C++[lam,lam]))).val
    (factors_real T) (factors_real _)
  (((F.comp K.subtype).flip.comp K.subtype).flip)

theorem boundaryLayerEOne_representatives {d p q : ℕ} (E η lam : matrixModel (Fin d))
    (T S C : List (matrixModel (Fin d))) (x y : boundaryLayerKernel (p:=p) (q:=q) (factors T).val η)
    (β γ : forms d p q) (hx : Submodule.Quotient.mk β = x.val) (hy : Submodule.Quotient.mk γ = y.val) :
    liHRRaw d p q ((factors (T++[E]++S)).val * (PurePullback.twoSlots (factors C) (matrix11 lam)).val)
      β.val γ.val = boundaryLayerEOne E η lam T S C x y := by
  change _ = quotientSignedPair _ _ (factors_real T) (factors_real (E::(S++C++[lam,lam]))) x.val y.val
  rw [←hx,←hy,quotientSignedPair_eq_liHRRaw _ _ (factors _).property]
  congr 1
  simp [factors,PurePullback.twoSlots,matrix11,wedgePrefix,pow_two,List.prod_append,mul_assoc]

/-- One fixed positive definite Hermitian layer form gives the entire small-ε family in both
variables and for every choice of representatives. Here (p,q) is the lower bidegree. -/
theorem liBoundaryIndex {d p q : ℕ} (hm : p+q≤1) (E η lam : matrixModel (Fin d))
    (T S C : List (matrixModel (Fin d))) (hE : E.val.PosDef)
    (hg : liAlmostGoodPrefix E (T++[η]++S)) (hn : (factors (T++[η]++S)).val≠0)
    (hb : η ∉ liPrefixCone E T) (hs : liStrictContinuation E (T++[η]) S)
    (hC : ∀ A ∈ C, A ∈ liPrefixCone E (T++[η]++S)) (hlam : lam ∈ liPrefixCone E (T++[η]++S))
    (hd : (T++[η]++S).length + C.length + (p+1) + (q+1) = d) :
    let K := boundaryLayerKernel (p:=p) (q:=q) (factors T).val η
    let E₁ := boundaryLayerEOne (p:=p) (q:=q) E η lam T S C
    (∀ x y : K, star (E₁ x y) = E₁ y x) ∧ (∀ x : K, x≠0 → 0 < (E₁ x x).re) ∧
      ∃ δ : ℝ, 0 < δ ∧ ∀ ε : ℝ, 0 < ε → ε < δ →
        ∀ (x y : K) (β γ : forms d p q), Submodule.Quotient.mk β = x.val →
          Submodule.Quotient.mk γ = y.val →
          let Θε := (factors (T++[strictLinePoint η E ε]++S)).val
          liHRRaw d p q (Θε * (PurePullback.twoSlots (factors C) (matrix11 lam)).val)
            β.val γ.val = (ε:ℂ) * E₁ x y ∧
          liHRRaw d (p+1) (q+1) (Θε * (factors C).val)
            (matrixForm lam.val * β.val) (matrixForm lam.val * γ.val) = -((ε:ℂ) * E₁ x y) := by
  dsimp only
  let K := boundaryLayerKernel (p:=p) (q:=q) (factors T).val η
  let c := PurePullback.twoSlots (factors C) (matrix11 lam)
  have hT : liAlmostGoodPrefix E T := boundaryPrefix_of_append E T (η::S)
    (by simpa [List.append_assoc] using hg)
  have hTn : (factors T).val ≠ 0 := by
    intro hz
    apply hn
    simp only [factors,wedgePrefix,List.map_append,List.prod_append] at hz ⊢
    rw [hz,zero_mul,zero_mul]
  have hk := liBoundaryKernels (p:=p+1) (q:=q+1) (m:=(p+1)+(q+1)) E η lam T S C hE hg hn hb hs hC hlam
    (by omega) (by omega) (by omega) rfl (by omega)
  obtain ⟨_,δ,hδ,good⟩ := hk
  have strictData (ε : ℝ) (hε : 0<ε) (heδ : ε<δ) :
      let L := T++[strictLinePoint η E ε]++S
      liAlmostGoodPrefix E L ∧ (factors L).val≠0 ∧
        liStrictContinuation E T (strictLinePoint η E ε :: S) ∧
        liStrictContinuation E L C ∧ lam ∈ liPrefixCone E (L++C) ∧
        L.length+C.length+(p+1)+(q+1)=d := by
    dsimp only
    obtain ⟨hL,hall,hstr,_,hCt,hlt,_,_,_⟩ := good ε hε heδ
    let L := T++[strictLinePoint η E ε]++S
    change ∀ j ≤ L.length, wedgePrefix ((L.take j).map Subtype.val) ≠ 0 at hall
    have hLn := hall L.length le_rfl
    rw [List.take_length] at hLn
    have hlend : L.length+C.length+(p+1)+(q+1)=d := by
      simpa only [L,List.length_append,List.length_singleton] using hd
    have hsc := boundaryLayer_testers_strict E hE L C hL hLn hCt (by omega)
    have hlast := (PurePullback.cone_after_continuation E hE L C hL hLn hsc) hlt
    exact ⟨hL,hLn,hstr,hsc,hlast,hlend⟩
  let ε₀ := δ/2
  have h₀ : 0<ε₀ := half_pos hδ
  let L := T++[strictLinePoint η E ε₀]++S
  obtain ⟨hL,hLn,hstr,hsc,hlast,hlend⟩ := strictData ε₀ h₀ (half_lt_self hδ)
  change L.length+C.length+(p+1)+(q+1)=d at hlend
  have htwo := PurePullback.two_slots_strict E hE L C hL hLn hsc lam hlast (by omega)
  have hpos := PurePullback.lower_pure hm E hE L C lam hL hLn htwo hlend
  have hann : thetaAnnihilator d p q (factors L).val = thetaAnnihilator d p q (factors T).val := by
    have het := boundaryLayer_transport (p:=p) (q:=q) hm E hE T (strictLinePoint η E ε₀ :: S) hT hTn hstr
      (by simp only [L,List.length_append,List.length_singleton,List.length_cons] at hlend ⊢; omega)
    have heL : L = T ++ (strictLinePoint η E ε₀ :: S) := by
      dsimp only [L]
      rw [List.append_assoc]
      rfl
    rw [heL]
    exact het
  have htrue : LiPurePairing d p q ((factors L).val*c.val) (factors T).val := by
    simpa only [LiPurePairing,hann] using hpos
  refine ⟨fun x y => quotientSignedPair_hermitian (factors_real T)
    (factors_real (E::(S++C++[lam,lam]))) x.val y.val, ?_,δ,hδ,?_⟩
  · intro x hx
    let β := boundaryLayerSection (factors T).val η x
    have hrep : Submodule.Quotient.mk β=x.val := boundaryLayerSection_mk _ _ x
    rw [← boundaryLayerEOne_representatives E η lam T S C x x β β hrep hrep]
    exact boundaryLayer_coefficient_positive E η T S ε₀ h₀ c.val c.property htrue x hx
  · intro ε hε heδ x y β γ hx hy
    have hker : Submodule.Quotient.mk β ∈ K := by rw [hx]; exact x.property
    have first := boundaryLayer_affine_raw E η T S ε β γ hker c.val c.property
    have first' := first.trans (congrArg ((ε:ℂ) * ·)
      (boundaryLayerEOne_representatives E η lam T S C x y β γ hx hy))
    refine ⟨first',?_⟩
    let Lε := T++[strictLinePoint η E ε]++S
    obtain ⟨hLε,hLnε,_,hscε,hlastε,hlenε⟩ := strictData ε hε heδ
    have pull := (pureLefschetzPullback hm E hE Lε C lam hLε hLnε hscε hlastε hlenε).1
      (Submodule.Quotient.mk β) (Submodule.Quotient.mk γ)
    simp only [quotientWedgeRight_mk] at pull
    rw [quotientSignedPair_eq_liHRRaw _ _ (factors C).property,
      quotientSignedPair_eq_liHRRaw _ _ c.property] at pull
    change liHRRaw d (p+1) (q+1) ((factors Lε).val * (factors C).val)
      (β.val * matrixForm lam.val) (γ.val * matrixForm lam.val) =
        -liHRRaw d p q ((factors Lε).val*c.val) β.val γ.val at pull
    have hb' : matrixForm lam.val * β.val = β.val * matrixForm lam.val :=
      pureLower_even_comm (matrix11 lam) β
    have hg' : matrixForm lam.val * γ.val = γ.val * matrixForm lam.val :=
      pureLower_even_comm (matrix11 lam) γ
    rw [← hb',← hg'] at pull
    exact pull.trans (congrArg Neg.neg first')

/-- A rank-one last boundary factor in dimension four realizes a nonzero layer,
a positive coefficient, and a strictly negative perturbed mixed pairing. -/
theorem liBoundaryIndex_nonzero_witness :
    let U : LiRestrictionFrame 3 := ⟨1,by simp,by simp⟩
    let H := U.normalForm
    let E := determinantDirection (ι:=Fin 4)
    let K := boundaryLayerKernel (p:=0) (q:=1) ((factors ([] : List (matrixModel (Fin 4)))).val) H
    ∃ x : K, x≠0 ∧ 0 < (boundaryLayerEOne E H E [] [] [] x x).re ∧
      ∃ δ : ℝ, 0 < δ ∧ ∀ ε : ℝ, 0 < ε → ε < δ →
        (liHRRaw 4 1 2 (matrixForm (strictLinePoint H E ε).val)
          (matrixForm E.val * dbar 0) (matrixForm E.val * dbar 0)).re < 0 := by
  let U : LiRestrictionFrame 3 := ⟨1,by simp,by simp⟩
  let H := U.normalForm
  let E := determinantDirection (ι:=Fin 4)
  have hE : E.val.PosDef := Matrix.PosDef.one
  have ha : H.val = Matrix.single (0:Fin 4) 0 1 := by
    have h := U.normalForm_adapted
    change U.matrixᴴ * H.val * U.matrix = Matrix.single (0:Fin 4) 0 1 at h
    simpa [U] using h
  have hH : H.val ≠ 0 := by
    intro h
    have he := congrArg (fun A : Matrix (Fin 4) (Fin 4) ℂ => A 0 0) (ha.symm.trans h)
    simpa [Matrix.single_apply] using he
  have hc := liPrefixCone_eq_hyperbolic E [] (Nat.zero_le _) (determinantCone (ι:=Fin 4)) rfl rfl
  have hclosed : H ∈ liPrefixClosedCone E [] := by
    change H ∈ closure (liPrefixCone E [])
    rw [hc,←hyperbolicClosedCone,determinant_closedCone]
    exact U.normalForm_psd
  have hg : liAlmostGoodPrefix E [H] := by
    refine ⟨by decide,fun j hj => ?_⟩
    have hj0 : j=0 := by simpa using hj
    subst j
    exact ⟨by simp,hclosed⟩
  have hn := liHeadWedge_ne_zero (by decide : 1≤4) U.normalForm_psd hH
  have hb : H ∉ liPrefixCone E [] := by
    rw [hc,determinant_openCone]
    intro hh
    have hp := hh.diag_pos (i:=(1:Fin 4))
    rw [ha] at hp
    norm_num [Matrix.single_apply] at hp
  have hlam := pureContinuation_reference E hE [H] hg hn
  have hs := (liStrictContinuation_empty E [H]).2 (by decide)
  obtain ⟨_,hp,δ,hδ,hh⟩ := liBoundaryIndex (p:=0) (q:=1) (by decide) E H E [] [] [] hE
    (by simpa using hg) (by simpa [factors] using hn) hb (by simpa using hs) (by simp)
    (by simpa using hlam) (by decide)
  let β : forms 4 0 1 := ⟨dbar 0,dbar_mem_forms _⟩
  let Θ := (factors ([] : List (matrixModel (Fin 4)))).val
  change ∃ x : boundaryLayerKernel (p:=0) (q:=1) Θ H, _
  have hf : matrixForm H.val = Complex.I • (dz 0 * dbar 0) := by
    rw [ha]
    simp [matrixForm, Matrix.single_apply, ite_smul, Fin.sum_univ_succ,fun i => Ne.symm (Fin.succ_ne_zero i)]
  have hk : (Submodule.Quotient.mk β : quotientHR 4 0 1 Θ) ∈ boundaryLayerKernel Θ H := by
    apply (boundaryLayerKernel_mk Θ H β).2
    change (1 * matrixForm H.val) * dbar 0 = 0
    rw [one_mul,hf,smul_mul_assoc,mul_assoc,dbar_square_zero,mul_zero,smul_zero]
  let x : boundaryLayerKernel Θ H := ⟨Submodule.Quotient.mk β,hk⟩
  have hx : x≠0 := by
    intro hx
    have hq : (Submodule.Quotient.mk β : quotientHR 4 0 1 Θ)=0 := congrArg Subtype.val hx
    have h := (Submodule.Quotient.mk_eq_zero _).mp hq
    change (1:FormAlgebra 4) * dbar 0 = 0 at h
    rw [one_mul] at h
    have hne := (exteriorFormBasis 4).ne_zero {dbarLabel (0:Fin 4)}
    rw [exteriorFormBasis_singleton] at hne
    exact hne h
  have hpos := hp x hx
  refine ⟨x,hx,hpos,δ,hδ,?_⟩
  intro ε hε heδ
  have hneg := (hh ε hε heδ x x β β rfl rfl).2
  have hval : liHRRaw 4 1 2 (matrixForm (strictLinePoint H E ε).val)
      (matrixForm E.val * dbar 0) (matrixForm E.val * dbar 0) =
        -((ε:ℂ) * boundaryLayerEOne E H E [] [] [] x x) := by
    simpa [factors,wedgePrefix,β] using hneg
  rw [hval,Complex.neg_re,Complex.mul_re]
  simpa only [Complex.ofReal_re,Complex.ofReal_im,zero_mul,sub_zero,neg_lt_zero] using
    (show -(ε * (boundaryLayerEOne E H E [] [] [] x x).re) < 0 from neg_lt_zero.mpr (mul_pos hε hpos))


end
end AnisotropicBarriers
