import MatrixDiscrepancyRelativeAndBoundaryLowDegreeExactInertia
import MatrixDiscrepancyRelativeStrictPrefixRadicalAndPrimitiveSign
import MatrixDiscrepancyPureTypePairingAndRadical
import MatrixDiscrepancyClassicalHermitianLefschetzSign
import MatrixDiscrepancyPureLowerPullbackAndPrimitiveComplement
import MatrixDiscrepancyConePreservingHyperplaneRestriction
import MatrixDiscrepancyFixedIndexAffineRadicalTest
import MatrixDiscrepancyDetectionOnGenericHyperplanes

open Matrix Module Filter Topology
open scoped ComplexOrder InnerProductSpace BigOperators

namespace AnisotropicBarriers

noncomputable section
open RankOneRestriction HyperbolicSplit

set_option maxHeartbeats 1800000

/-- Keep the original prefix and a finite list of strict testers in the cone of
its restriction, on a single open dense set of hyperplanes. -/
theorem boundaryRestrict_testers {n : ℕ} (E : matrixModel (Fin (n+1))) (hE : E.val.PosDef)
    (T C : List (matrixModel (Fin (n+1)))) (hT : liAlmostGoodPrefix E T)
    (hn : (factors T).val≠0) (hLen : T.length+1≤n)
    (hC : ∀ A ∈ C, A ∈ liPrefixCone E T) :
    ∃ Ω : Set (FormHyperplane (n+1)), IsOpen Ω ∧ Dense Ω ∧
      ∀ W ∈ Ω, ∀ U : LiRestrictionFrame n, U.adaptedTo W →
        liAlmostGoodPrefix (U.hermitian E) (T.map U.hermitian) ∧
        (factors (T.map U.hermitian)).val ≠ 0 ∧
        ∀ A ∈ C, U.hermitian A ∈ liPrefixCone (U.hermitian E) (T.map U.hermitian) := by
  induction C with
  | nil =>
    let P : liPrefixModel (n+1) := ⟨E,hE,T,by omega⟩
    obtain ⟨Ω,hopen,hdense,hΩ⟩ := (liRestrict P (by simpa [P] using (show T.length≤n by omega))).1 hT
    refine ⟨Ω,hopen,hdense,fun W hW U hU => ?_⟩
    obtain ⟨hg,hp,_⟩ := (hΩ W hW).2 U hU
    have hnn := hp P.factors.length le_rfl (by rw [List.take_length]; exact hn)
    have htake : (P.factors.map U.hermitian).take P.factors.length = P.factors.map U.hermitian := by
      rw [← List.length_map (f:=U.hermitian) (as:=P.factors),List.take_length]
    rw [htake] at hnn
    exact ⟨hg,hnn,by simp⟩
  | cons A C ih =>
    have ha : A ∈ liPrefixCone E T := hC A (by simp)
    have hCd : ∀ B ∈ C, B ∈ liPrefixCone E T :=
      fun B hb => hC B (List.mem_cons_of_mem A hb)
    obtain ⟨G,hG,hdG,hIn⟩ := ih hCd
    have hs : liStrictContinuation E T [A] := by
      apply (boundaryStrict_cons E A T []).mpr
      exact ⟨ha,(liStrictContinuation_empty E (T++[A])).mpr (by simp; omega)⟩
    have hg := liAlmostGoodPrefix_append_strict E T [A] hT hs
    let P : liPrefixModel (n+1) := ⟨E,hE,T++[A],by simp; omega⟩
    obtain ⟨F,hF,hdF,hFelt⟩ := (liRestrict P (by simpa [P] using hLen)).1 hg
    refine ⟨G∩F,hG.inter hF,hdG.inter_of_isOpen_left hdF hG,fun W hW U hU => ?_⟩
    obtain ⟨hGU,hnU,hCU⟩ := hIn W hW.1 U hU
    refine ⟨hGU,hnU,fun B hb => ?_⟩
    rcases List.mem_cons.mp hb with he | hmem
    · subst B
      have hStep := (hFelt W hW.2).2 U hU
      have hl : T.length < P.factors.length := by simp [P]
      have hTake : P.factors.take T.length = T := by
        change (T++[A]).take T.length = T
        rw [List.take_append_of_le_length le_rfl,List.take_length]
      have hGet : P.factors[T.length] = A := by
        change (T++[A])[T.length] = A
        simp [List.getElem_append_right]
      have hStrict : P.factors[T.length] ∈ liPrefixCone P.reference (P.factors.take T.length) := by
        rw [hGet,hTake]
        exact ha
      have hNew := hStep.2.2 T.length hl hStrict
      rw [hGet,← List.map_take,hTake] at hNew
      exact hNew
    · exact hCU B hmem

end
end AnisotropicBarriers

namespace AnisotropicBarriers

noncomputable section
open RankOneRestriction HyperbolicSplit

set_option maxHeartbeats 1600000

local instance finiteBoundaryRadicalAlgebra (d : ℕ) : FiniteDimensional ℂ (FormAlgebra d) :=
  Module.Finite.of_basis (exteriorFormBasis d)

private theorem boundaryWedge_append {d : ℕ} (T C : List (matrixModel (Fin d))) :
    (factors (T++C)).val = (factors T).val*(factors C).val := by
  simp [factors,wedgePrefix,List.map_append,List.prod_append]

private theorem boundaryWedge_snoc {d : ℕ} (T : List (matrixModel (Fin d))) (A : matrixModel (Fin d)) :
    (factors (T++[A])).val = (factors T).val*matrixForm A.val := by
  rw [boundaryWedge_append]
  simp [factors,wedgePrefix]

/-- At complementary degree the real radical of the signed form comes from the
actual exterior annihilator of its balanced factor. -/
theorem boundaryRaw_ker {d p q r : ℕ} (Θ : forms d r r) (hd : r+p+q=d) :
    (hrRepresentative Θ.val 1 : Form (forms d p q)).ker = thetaAnnihilator d p q Θ.val := by
  ext x
  rw [LinearMap.mem_ker]
  constructor
  · intro h
    apply (thetaAnnihilator_iff_topTests Θ.val Θ.property x).mpr
    rw [show d-(r+p)=q by omega,show d-(r+q)=p by omega]
    intro y hy
    let z : forms d p q := ⟨formConj d y,formConj_mem_forms hy⟩
    have hzero := LinearMap.congr_fun h z
    change liHRSign p q * formTopCoefficient d (Θ.val*x.val*formConj d z.val*1)=0 at hzero
    rw [show formConj d z.val=y from formConj_involutive d y,mul_one] at hzero
    exact (mul_eq_zero.mp hzero).resolve_left (PurePullback.sign_ne_zero p q)
  · intro h
    have hx := (thetaAnnihilator_mem d p q Θ.val x).mp h
    ext y
    change liHRSign p q * formTopCoefficient d (Θ.val*x.val*formConj d y.val*1)=0
    simp [hx]

private theorem boundaryRaw_ann_le {d p q a b : ℕ} (Θ : forms d a a) (C : forms d b b) :
    thetaAnnihilator d p q Θ.val ≤ thetaAnnihilator d p q (Θ.val*C.val) := by
  intro x hx
  rw [thetaAnnihilator_mem] at hx ⊢
  have h : Even ((p+q)*(b+b)) := (show Even (b+b) from ⟨b,rfl⟩).mul_left _
  have he : C.val*x.val=x.val*C.val := by
    simpa only [h.neg_one_pow,one_smul] using forms_graded_comm C.property x.property
  rw [mul_assoc,he,←mul_assoc,hx,zero_mul]

private theorem boundaryNormal_diag {n p q : ℕ} (U : LiRestrictionFrame n)
    (T C : List (matrixModel (Fin (n+1)))) (hd : T.length+C.length+p+q=n)
    (x : forms (n+1) p q) :
    liHRRaw (n+1) p q ((factors T).val*(factors C).val*matrixForm U.normalForm.val) x.val x.val =
      liHRRaw n p q ((factors (T.map U.hermitian)).val*(factors (C.map U.hermitian)).val)
        (grade U p q x).val (grade U p q x).val := by
  let Θ := factors (T++C)
  let K := matrixForm U.normalForm.val
  let z := Θ.val*x.val*formConj (n+1) x.val
  have hz : z ∈ forms (n+1) n n := by
    have h := wedge_mem_forms (wedge_mem_forms Θ.property x.property) (formConj_mem_forms x.property)
    convert h using 2 <;> simp <;> omega
  have hcomm : Θ.val*K=K*Θ.val := (pureLower_even_comm (matrix11 U.normalForm) Θ).symm
  have he : formTopCoefficient (n+1) (K*z) = formTopCoefficient n (restrict U z) := by
    simpa only [Complex.ofReal_one,one_mul] using
      restrict_top U U.normalForm (by norm_num : 0<(1:ℝ)) (by simp) z hz
  rw [← boundaryWedge_append]
  unfold liHRRaw
  change liHRSign p q * formTopCoefficient (n+1) (Θ.val*K*x.val*formConj (n+1) x.val) = _
  rw [hcomm,show K*Θ.val*x.val*formConj (n+1) x.val = K*z by simp [z,mul_assoc],he]
  change liHRSign p q * formTopCoefficient n (restrict U z) =
    liHRSign p q * formTopCoefficient n
      ((factors (T.map U.hermitian)).val*(factors (C.map U.hermitian)).val *
        restrict U x.val * formConj n (restrict U x.val))
  have hR : restrict U Θ.val = (factors ((T++C).map U.hermitian)).val := restrict_factors U _
  unfold z
  rw [map_mul (restrict U) (Θ.val*x.val) (formConj (n+1) x.val),
    map_mul (restrict U) Θ.val x.val,hR,List.map_append,boundaryWedge_append,
    show restrict U (formConj (n+1) x.val) = formConj n (restrict U x.val) from pull_conj U.tailᴴ x.val]

private theorem boundaryTester_open {d : ℕ} (E A K : matrixModel (Fin d)) (hE : E.val.PosDef)
    (T : List (matrixModel (Fin d))) (hT : liAlmostGoodPrefix E T) (hn : (factors T).val≠0)
    (hA : A ∈ liPrefixCone E T) :
    ∀ᶠ t : ℝ in 𝓝 0, strictLinePoint A K t ∈ liPrefixCone E T := by
  obtain ⟨C,hC,_,he,_⟩ := closedPrefix_cone_model E hE T hT T.length le_rfl
    (by rwa [List.take_length])
  have hCone := liPrefixCone_eq_hyperbolic E T hT.1 C (by simpa using hC) he
  have hA' : A ∈ hyperbolicOpenCone C := hCone ▸ hA
  have hAt0 : strictLinePoint A K 0 = A := by
    apply Subtype.ext
    simp [strictLinePoint]
  rw [hCone]
  exact (gardLinePoint_continuous A K).continuousAt ((gardOpen_isOpen C).mem_nhds
    (by rw [hAt0]; exact hA'))

private theorem boundaryTester_affine {d p q : ℕ} (A K : matrixModel (Fin d))
    (T C : List (matrixModel (Fin d))) (t : ℝ) :
    (hrRepresentative ((factors T).val*(factors (C++[strictLinePoint A K t])).val) 1 : Form (forms d p q)) =
      hrRepresentative ((factors T).val*(factors (C++[A])).val) 1 +
        (t:ℂ) • hrRepresentative ((factors T).val*(factors C).val*matrixForm K.val) 1 := by
  ext x y
  have hK : matrixForm (strictLinePoint A K t).val =
      matrixForm A.val + (t:ℂ) • matrixForm K.val := by
    change matrixForm (A.val+(t:ℂ) • K.val) = _
    rw [matrixForm_add,matrixForm_smul]
  change hrRepresentative ((factors T).val*(factors (C++[strictLinePoint A K t])).val) 1 x y =
    hrRepresentative ((factors T).val*(factors (C++[A])).val) 1 x y +
      (t:ℂ)*hrRepresentative ((factors T).val*(factors C).val*matrixForm K.val) 1 x y
  rw [boundaryWedge_snoc,boundaryWedge_snoc,hK]
  simp only [hrRepresentative,LinearMap.mk₂'ₛₗ_apply, mul_add, mul_smul_comm, add_mul, smul_mul_assoc, map_add,
    map_smul,smul_eq_mul,mul_one]
  noncomm_ring
  ring

end
end AnisotropicBarriers

namespace AnisotropicBarriers

noncomputable section
open RankOneRestriction HyperbolicSplit

set_option maxHeartbeats 2100000

local instance finiteMixedBoundaryAlgebra (d : ℕ) : FiniteDimensional ℂ (FormAlgebra d) :=
  Module.Finite.of_basis (exteriorFormBasis d)

private def BoundaryExactIndexInput : Prop :=
  ∀ {d p q : ℕ} (E L : matrixModel (Fin d)), E.val.PosDef →
    ∀ T C : List (matrixModel (Fin d)),
      liAlmostGoodPrefix E T → (factors T).val≠0 →
      (∀ A ∈ C, A ∈ liPrefixCone E T) → L ∈ liPrefixCone E T →
      T.length+C.length+(p+1)+(q+1)=d → p+q≤1 →
      EndpointSchur.index (hrRepresentative (p:=p+1) (q:=q+1) ((factors T).val*(factors C).val) 1) =
        finrank ℂ (quotientHR d p q (factors T).val)

/-- Exact inertia, radical and sign on the genuine primitive quotient. -/
structure LiBoundaryHodge {d : ℕ} (E : matrixModel (Fin d))
    (T C : List (matrixModel (Fin d))) (p q : ℕ) : Prop where
  annihilator : thetaAnnihilator d p q ((factors T).val*(factors C).val) =
    thetaAnnihilator d p q (factors T).val
  index : EndpointSchur.index (hrRepresentative (p:=p) (q:=q) ((factors T).val*(factors C).val) 1) =
    if p=0 ∨ q=0 then 0 else finrank ℂ (quotientHR d (p-1) (q-1) (factors T).val)
  primitive : ∀ L : matrixModel (Fin d), L ∈ liPrefixCone E T →
    ∀ x : quotientHR d p q (factors T).val,
      x ∈ quotientMixedPrimitive (factors T).val (factors C) (matrix11 L) → x≠0 →
      0 < (quotientSignedPair (factors T).val (factors C).val (factors_real T) (factors_real C) x x).re

private theorem boundaryTester_zero (hIndex : BoundaryExactIndexInput)
    {d p q : ℕ} (E A K L : matrixModel (Fin d)) (hE : E.val.PosDef)
    (T C : List (matrixModel (Fin d))) (hT : liAlmostGoodPrefix E T) (hn : (factors T).val≠0)
    (hC : ∀ B ∈ C++[A], B ∈ liPrefixCone E T) (hL : L ∈ liPrefixCone E T)
    (hd : T.length+(C++[A]).length+(p+1)+(q+1)=d) (hm : p+q≤1)
    (x : forms d (p+1) (q+1))
    (hx : x ∈ thetaAnnihilator d (p+1) (q+1) ((factors T).val*(factors (C++[A])).val)) :
    (liHRRaw d (p+1) (q+1) ((factors T).val*(factors C).val*matrixForm K.val) x.val x.val).re=0 := by
  let F : Form (forms d (p+1) (q+1)) :=
    hrRepresentative ((factors T).val*(factors (C++[A])).val) 1
  let D : Form (forms d (p+1) (q+1)) :=
    hrRepresentative ((factors T).val*(factors C).val*matrixForm K.val) 1
  have hF : EndpointSchur.Herm F := hrRepresentative_hermitian
    (by rw [map_mul,factors_real,factors_real]) (map_one _)
  have hD : EndpointSchur.Herm D := hrRepresentative_hermitian
    (by rw [map_mul,map_mul,factors_real,factors_real,formConj_matrixForm_hermitian]) (map_one _)
  have hA := hC A (by simp)
  have he : ∀ᶠ t : ℝ in 𝓝 0, EndpointSchur.index (F+(t:ℂ) • D) = EndpointSchur.index F := by
    filter_upwards [boundaryTester_open E A K hE T hT hn hA] with t ht
    have hCt : ∀ B∈C++[strictLinePoint A K t], B∈liPrefixCone E T := by
      intro B hB
      rcases List.mem_append.mp hB with hb | hb
      · exact hC B (List.mem_append_left _ hb)
      · rw [List.mem_singleton.mp hb]
        exact ht
    have hdt : T.length+(C++[strictLinePoint A K t]).length+(p+1)+(q+1)=d := by
      simpa only [List.length_append,List.length_singleton] using hd
    have hi := (hIndex E L hE T _ hT hn hCt hL hdt hm).trans
      (hIndex E L hE T _ hT hn hC hL hd hm).symm
    rw [boundaryTester_affine] at hi
    exact hi
  have hker : x ∈ F.ker := by
    change x ∈ (hrRepresentative ((factors T).val*(factors (C++[A])).val) 1
      : Form (forms d (p+1) (q+1))).ker
    rw [← boundaryWedge_append,boundaryRaw_ker _ (by simpa only [List.length_append] using hd),
      boundaryWedge_append]
    exact hx
  simpa [D,hrRepresentative,liHRRaw] using
    relativeAffineRadical F D hF hD he x (LinearMap.mem_ker.mp hker)

private theorem boundaryMixedRadical (hIndex : BoundaryExactIndexInput)
    {n p q : ℕ} (E L : matrixModel (Fin (n+1))) (hE : E.val.PosDef)
    (T C : List (matrixModel (Fin (n+1)))) (hT : liAlmostGoodPrefix E T) (hn : (factors T).val≠0)
    (hC : ∀ B ∈ C, B ∈ liPrefixCone E T) (hL : L ∈ liPrefixCone E T)
    (hd : T.length+C.length+(p+1)+(q+1)=n+1) (hm : p+q≤1)
    (previous : ∀ E' : matrixModel (Fin n), E'.val.PosDef →
      ∀ T' C' : List (matrixModel (Fin n)), liAlmostGoodPrefix E' T' → (factors T').val≠0 →
      (∀ B∈C', B∈liPrefixCone E' T') →
      T'.length+C'.length+(p+1)+(q+1)=n →
      LiBoundaryHodge E' T' C' (p+1) (q+1)) :
    thetaAnnihilator (n+1) (p+1) (q+1) ((factors T).val*(factors C).val) =
      thetaAnnihilator (n+1) (p+1) (q+1) (factors T).val := by
  apply le_antisymm _ (boundaryRaw_ann_le (factors T) (factors C))
  induction C using List.reverseRecOn with
  | nil =>
    change thetaAnnihilator (n+1) (p+1) (q+1) ((factors T).val*1) ≤ _
    rw [mul_one]
  | append_singleton C A _ =>
    have len : T.length+1≤n := by
      simp only [List.length_append,List.length_singleton] at hd
      omega
    obtain ⟨G,_,hG,hAll⟩ := boundaryRestrict_testers E hE T (C++[A]) hT hn len hC
    intro x hx
    rw [thetaAnnihilator_mem]
    apply formRestrictionDetect (wedge_mem_forms (factors T).property x.property)
      (by omega) (by omega) hG
    intro W hW
    obtain ⟨U,hU⟩ := exists_hyperplane_restrictionFrame W
    obtain ⟨hT',hn',hAll'⟩ := hAll W hW U hU
    let E' := U.hermitian E
    let T' := T.map U.hermitian
    let C' := C.map U.hermitian
    let A' := U.hermitian A
    have hE' : E'.val.PosDef := U.compress_posDef hE
    have hC' : ∀ B∈C', B∈liPrefixCone E' T' := by
      intro B hB
      obtain ⟨V,hV,rfl⟩ := List.mem_map.mp hB
      exact hAll' V (List.mem_append_left _ hV)
    have hA' : A' ∈ liPrefixCone E' T' := hAll' A (by simp)
    have hdR : T.length+C.length+(p+1)+(q+1)=n := by
      simp only [List.length_append,List.length_singleton] at hd
      omega
    have hd' : T'.length+C'.length+(p+1)+(q+1)=n := by simpa [T',C'] using hdR
    have hRec := previous E' hE' T' C' hT' hn' hC' hd'
    let y := grade U (p+1) (q+1) x
    let yq : quotientHR n (p+1) (q+1) (factors T').val := Submodule.Quotient.mk y
    have hzero := boundaryTester_zero hIndex E A U.normalForm L hE T C hT hn hC hL hd hm x hx
    rw [boundaryNormal_diag U T C hdR x] at hzero
    have hx0 := (thetaAnnihilator_mem _ _ _ _ x).mp hx
    have hRest := congrArg (restrict U) hx0
    rw [map_zero,map_mul (restrict U),boundaryWedge_snoc,map_mul (restrict U),
      map_mul (restrict U),restrict_factors,restrict_factors,restrict_matrix] at hRest
    have hyPrim : yq ∈ quotientMixedPrimitive (factors T').val (factors C') (matrix11 A') := by
      apply (quotientMixedPrimitive_mk _ _ _ y).mpr
      change (factors T').val*(factors C').val*matrixForm A'.val*y.val = 0
      rw [mul_assoc (factors T').val (factors C').val (matrixForm A'.val)]
      exact hRest
    have hyDiag : (quotientSignedPair (factors T').val (factors C').val (factors_real T')
        (factors_real C') yq yq).re=0 := by
      change (quotientSignedPair (factors T').val (factors C').val (factors_real T') (factors_real C')
        (Submodule.Quotient.mk y) (Submodule.Quotient.mk y)).re=0
      rw [quotientSignedPair_eq_liHRRaw _ _ (factors C').property]
      exact hzero
    have hy0 : yq=0 := by
      by_contra hne
      have hpos := hRec.primitive A' hA' yq hyPrim hne
      linarith
    have hyΘ := (thetaAnnihilator_mem _ _ _ _ y).mp ((Submodule.Quotient.mk_eq_zero _).mp hy0)
    apply ((intrinsic U W hU U.normalForm 1 (by simp)).1 _).mpr
    rw [map_mul,restrict_factors]
    exact hyΘ

end
end AnisotropicBarriers

namespace AnisotropicBarriers

noncomputable section
open RankOneRestriction HyperbolicSplit

set_option maxHeartbeats 2100000

local instance finiteBoundaryHodgeAlgebra (d : ℕ) : FiniteDimensional ℂ (FormAlgebra d) :=
  Module.Finite.of_basis (exteriorFormBasis d)

private theorem boundaryReference_mem {d : ℕ} (E : matrixModel (Fin d))
    (hE : E.val.PosDef) (T : List (matrixModel (Fin d)))
    (hT : liAlmostGoodPrefix E T) (hn : (factors T).val≠0) : E ∈ liPrefixCone E T := by
  obtain ⟨C,hC,_,he,hP⟩ := closedPrefix_cone_model E hE T hT T.length le_rfl
    (by rwa [List.take_length])
  rw [liPrefixCone_eq_hyperbolic E T hT.1 C (by simpa using hC) he]
  exact hP E hE

private theorem boundaryForm_index_eq_quotient {d p q : ℕ}
    (T C : List (matrixModel (Fin d))) :
    EndpointSchur.index (hrRepresentative (p:=p) (q:=q) ((factors T).val*(factors C).val) 1) =
      PurePullback.negativeIndex (quotientSignedPair (p:=p) (q:=q) (factors T).val (factors C).val
        (factors_real T) (factors_real C)) (quotientSignedPair_hermitian (factors_real T) (factors_real C)) := by
  let F := quotientSignedPair (p:=p) (q:=q) (factors T).val (factors C).val (factors_real T) (factors_real C)
  let hF := quotientSignedPair_hermitian (p:=p) (q:=q) (factors_real T) (factors_real C)
  change liBoundaryNegativeIndex T C p q = _
  rw [liBoundaryNegativeIndex_quotient]
  exact EndpointSchur.index_eq_spectral F PurePullback.coordinates (PurePullback.operator_symmetric F hF)
    (fun x => (PurePullback.operator_quad F hF x).symm)

private theorem boundaryPureHodge {d p q : ℕ} (E : matrixModel (Fin d))
    (hE : E.val.PosDef) (T C : List (matrixModel (Fin d)))
    (hT : liAlmostGoodPrefix E T) (hn : (factors T).val≠0) (hC : liStrictContinuation E T C)
    (hd : T.length+C.length+p+q=d) (hpure : p=0 ∨ q=0) : LiBoundaryHodge E T C p q := by
  have hp : LiPurePairing d p q ((factors T).val*(factors C).val) (factors T).val := by
    rw [← boundaryWedge_append]
    rcases hpure with he|he
    · subst p
      exact ((liPure E hE).2.1 (p:=q) T C hT hn hC (by omega)).2
    · subst q
      exact ((liPure E hE).2.1 (p:=p) T C hT hn hC (by omega)).1
  refine ⟨?_,?_,fun L hL x hx hx0 => hp.quotient_positive (factors C) (factors_real T) (factors_real C) x hx0⟩
  · have hker : (hrRepresentative ((factors T).val*(factors C).val) 1 : Form (forms d p q)).ker =
      thetaAnnihilator d p q ((factors T).val*(factors C).val) := by
      rw [← boundaryWedge_append]
      exact boundaryRaw_ker _ (by simpa only [List.length_append] using hd)
    rw [← hker]
    ext x
    rw [LinearMap.mem_ker,LinearMap.ext_iff]
    change (∀ y : forms d p q, hrRepresentative ((factors T).val*(factors C).val) 1 x y=0) ↔ _
    simpa [hrRepresentative,liHRRaw] using (hp x).2.2
  · rw [ite_eq_left hpure]
    apply Nat.le_antisymm _ (Nat.zero_le _)
    apply csSup_le
    · refine ⟨0,⊥,by simp,?_⟩
      exact fun _ h => (h (Subsingleton.elim _ _)).elim
    · rintro _ ⟨N,rfl,hN⟩
      have hb : N=⊥ := by
        apply eq_bot_iff.mpr
        intro x hx
        apply (Submodule.mem_bot ℂ).mpr
        by_contra hne
        have hneg := hN ⟨x,hx⟩ (fun h => hne (congrArg Subtype.val h))
        have hp' := (hp x).1
        simp only [hrRepresentative,LinearMap.mk₂'ₛₗ_apply,mul_one,liHRRaw] at hneg hp'
        linarith
      rw [hb,finrank_bot]

private theorem boundaryMixedHodge (hExact : BoundaryExactIndexInput)
    {n p q : ℕ} (E : matrixModel (Fin (n+1))) (hE : E.val.PosDef)
    (T C : List (matrixModel (Fin (n+1)))) (hT : liAlmostGoodPrefix E T) (hn : (factors T).val≠0)
    (hC : ∀ B ∈ C, B ∈ liPrefixCone E T)
    (hd : T.length+C.length+(p+1)+(q+1)=n+1) (hm : p+q≤1)
    (previous : ∀ E' : matrixModel (Fin n), E'.val.PosDef →
      ∀ T' C' : List (matrixModel (Fin n)), liAlmostGoodPrefix E' T' → (factors T').val≠0 →
      (∀ B∈C', B∈liPrefixCone E' T') →
      T'.length+C'.length+(p+1)+(q+1)=n →
      LiBoundaryHodge E' T' C' (p+1) (q+1)) :
    LiBoundaryHodge E T C (p+1) (q+1) := by
  have hEcone := boundaryReference_mem E hE T hT hn
  have hAnn := boundaryMixedRadical hExact E E hE T C hT hn hC hEcone hd hm previous
  have hidx := hExact E E hE T C hT hn hC hEcone hd hm
  refine ⟨hAnn,?_,?_⟩
  · rw [ite_eq_right (by omega : ¬ (p+1=0 ∨ q+1=0)),
      show p+1-1=p by omega,show q+1-1=q by omega]
    exact hidx
  · intro L hL x hx hx0
    have hs := liBoundaryStrictTesters E hE T C hT hn hC (by omega)
    have hLC := (PurePullback.cone_after_continuation E hE T C hT hn hs) hL
    have hPull := pureLefschetzPullback hm E hE T C L hT hn hs hLC hd
    have hKer : (hrRepresentative (p:=p+1) (q:=q+1) ((factors T).val*(factors C).val) 1).ker =
        thetaAnnihilator (n+1) (p+1) (q+1) (factors T).val := by
      rw [← hAnn,← boundaryWedge_append]
      exact boundaryRaw_ker _ (by simpa only [List.length_append] using hd)
    have hRep (z : forms (n+1) (p+1) (q+1)) :
        (∀ y : forms (n+1) (p+1) (q+1), liHRRaw (n+1) (p+1) (q+1)
          ((factors T).val*(factors C).val) z.val y.val=0) ↔
        z ∈ thetaAnnihilator (n+1) (p+1) (q+1) (factors T).val := by
      rw [← hKer,LinearMap.mem_ker,LinearMap.ext_iff]
      simp [hrRepresentative,liHRRaw]
    rw [boundaryForm_index_eq_quotient] at hidx
    exact hPull.2.2.2.2.2 hRep hidx x hx hx0

private theorem boundaryHodge_core (hExact : BoundaryExactIndexInput) {d p q : ℕ}
    (E : matrixModel (Fin d)) (hE : E.val.PosDef) (T C : List (matrixModel (Fin d)))
    (hT : liAlmostGoodPrefix E T) (hn : (factors T).val≠0) (hC : ∀ A∈C, A∈liPrefixCone E T)
    (hd : T.length+C.length+p+q=d) (hm : p+q≤3) : LiBoundaryHodge E T C p q := by
  have hAll : ∀ d : ℕ, ∀ E : matrixModel (Fin d), E.val.PosDef →
      ∀ T C : List (matrixModel (Fin d)),
        liAlmostGoodPrefix E T → (factors T).val≠0 →
        (∀ A∈C, A∈liPrefixCone E T) →
        T.length+C.length+p+q=d → LiBoundaryHodge E T C p q := by
    intro d
    induction d using Nat.strong_induction_on with
    | h d ih =>
      intro E hE T C hT hn hC hd
      by_cases hpure : p=0∨q=0
      · exact boundaryPureHodge E hE T C hT hn
          (liBoundaryStrictTesters E hE T C hT hn hC (by omega)) hd hpure
      · cases p with
        | zero => exact (hpure (Or.inl rfl)).elim
        | succ p =>
          cases q with
          | zero => exact (hpure (Or.inr rfl)).elim
          | succ q =>
            cases d with
            | zero => omega
            | succ n => exact boundaryMixedHodge hExact E hE T C hT hn hC hd (by omega) (ih n (by omega))
  exact hAll d E hE T C hT hn hC hd

end
end AnisotropicBarriers

namespace AnisotropicBarriers

noncomputable section
open RankOneRestriction

private theorem boundaryHodge_middle_example (hIndex : BoundaryExactIndexInput) :
    let I : matrixModel (Fin 3) := ⟨1,Matrix.isHermitian_one⟩
    let P : List (matrixModel (Fin 3)) := []
    LiBoundaryHodge I P P 2 1 ∧
      ∃ x : quotientHR 3 2 1 (factors P).val,
        x≠0 ∧ x∈quotientMixedPrimitive (factors P).val (factors P) (matrix11 I) ∧
        0<(quotientSignedPair (factors P).val (factors P).val
          (factors_real P) (factors_real P) x x).re := by
  let I : matrixModel (Fin 3) := ⟨1,Matrix.isHermitian_one⟩
  let P : List (matrixModel (Fin 3)) := []
  have hI : I.val.PosDef := Matrix.PosDef.one
  have hcone : I ∈ liPrefixCone I P := (rankOneEmptyCone I I hI).mpr hI
  have h := boundaryHodge_core hIndex (p:=2) (q:=1) I hI P P (liAlmostGoodPrefix_empty I)
    (by change (1:FormAlgebra 3)≠0; exact one_ne_zero) (by simp [P]) (by decide) (by decide)
  obtain ⟨γ,hγ,hprim,hval⟩ := lefschetzOrdinary_middle_two_one
  let x : forms 3 2 1 := ⟨γ,hγ⟩
  let y : quotientHR 3 2 1 (factors P).val := Submodule.Quotient.mk x
  have hy : y ≠ 0 := by
    intro hzero
    have hx := (Submodule.Quotient.mk_eq_zero _).mp hzero
    change (1:FormAlgebra 3)*γ=0 at hx
    rw [one_mul] at hx
    simp [hx,liHRRaw] at hval
  have hyprim : y ∈ quotientMixedPrimitive (factors P).val (factors P) (matrix11 I) := by
    apply (quotientMixedPrimitive_mk _ _ _ x).mpr
    change 1*1*matrixForm I.val*γ=0
    simp only [one_mul]
    unfold lefschetzPrimitive at hprim
    rw [lefschetzWedge_pow_apply] at hprim
    simpa only [show 3-(2+1)+1=1 by decide,pow_one] using hprim
  exact ⟨h,y,hy,hyprim,h.primitive I hcone y hyprim hy⟩

end
end AnisotropicBarriers

namespace AnisotropicBarriers

noncomputable section
open RankOneRestriction

/-- Exact boundary inertia and primitive positivity in all exterior bidegrees
of total degree at most three, in unrestricted ambient dimension. -/
theorem liBoundaryTheorem {d p q : ℕ} (E : matrixModel (Fin d)) (hE : E.val.PosDef)
    (T C : List (matrixModel (Fin d))) (hT : liAlmostGoodPrefix E T) (hn : (factors T).val≠0)
    (hC : ∀ A∈C, A∈liPrefixCone E T)
    (hd : T.length+C.length+p+q=d) (hm : p+q≤3) : LiBoundaryHodge E T C p q :=
  boundaryHodge_core (show BoundaryExactIndexInput from liBoundaryInertia) E hE T C hT hn hC hd hm

/-- The empty product has a nonzero primitive positive quotient class in (2,1). -/
theorem liBoundaryTheorem_middle_witness :
    let I : matrixModel (Fin 3) := ⟨1,Matrix.isHermitian_one⟩
    let P : List (matrixModel (Fin 3)) := []
    LiBoundaryHodge I P P 2 1 ∧
      ∃ x : quotientHR 3 2 1 (factors P).val,
        x≠0 ∧ x∈quotientMixedPrimitive (factors P).val (factors P) (matrix11 I) ∧
        0<(quotientSignedPair (factors P).val (factors P).val
          (factors_real P) (factors_real P) x x).re :=
  boundaryHodge_middle_example (show BoundaryExactIndexInput from liBoundaryInertia)

end
end AnisotropicBarriers
