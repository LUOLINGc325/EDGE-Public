import MatrixDiscrepancyRelativeStrictPrefixIndexInTotalDegree3
import MatrixDiscrepancyFixedIndexAffineRadicalTest
import MatrixDiscrepancyDetectionOnGenericHyperplanes
import MatrixDiscrepancyConePreservingHyperplaneRestriction
import MatrixDiscrepancyClassicalHermitianLefschetzSign
import MatrixDiscrepancyPureLowerPullbackAndPrimitiveComplement
import MatrixDiscrepancyRankOnePrefixRestrictionToItsHyperplane

open Filter Topology Matrix Module
open scoped InnerProductSpace ComplexOrder BigOperators

namespace AnisotropicBarriers

noncomputable section
open HyperbolicSplit

set_option maxHeartbeats 1700000

variable {V : Type*} [AddCommGroup V] [Module ℂ V] [FiniteDimensional ℂ V]

private def affineGram {ι : Type*} [Fintype ι] [DecidableEq ι]
    (b : Basis ι ℂ V) (F : Form V) (hF : EndpointSchur.Herm F) : matrixModel ι :=
  ⟨LinearMap.toMatrix₂ b b F.flip,
    (LinearMap.isSymm_iff_isHermitian_toMatrix _).mp ⟨fun x y => hF y x⟩⟩

omit [FiniteDimensional ℂ V] in
private theorem affineGram_pair {ι : Type*} [Fintype ι] [DecidableEq ι]
    (b : Basis ι ℂ V) (F : Form V) (hF : EndpointSchur.Herm F) (x y : ι → ℂ) :
    star y ⬝ᵥ (affineGram b F hF).val *ᵥ x = F (b.equivFun.symm x) (b.equivFun.symm y) :=
  star_dotProduct_toMatrix₂_mulVec (B:=F.flip) b y x

private theorem affineGram_index {ι : Type*} [Fintype ι] [DecidableEq ι]
    (b : Basis ι ℂ V) (F : Form V) (hF : EndpointSchur.Herm F) :
    negativeIndex (affineGram b F hF).val = EndpointSchur.index F := by
  let M := (affineGram b F hF).val
  let P : Form (ι → ℂ) := EndpointSchur.pull F b.equivFun.symm.toLinearMap
  have hP := EndpointSchur.index_of_surjective F P b.equivFun.symm.toLinearMap
    b.equivFun.symm.surjective (fun x => rfl)
  rw [← hP]
  unfold negativeIndex EndpointSchur.index
  congr 1
  ext k
  change (∃ N : Submodule ℂ (ι → ℂ), finrank ℂ N = k ∧
      ∀ v ∈ N, v ≠ 0 → (star v ⬝ᵥ M *ᵥ v).re < 0) ↔
    (∃ N : Submodule ℂ (ι → ℂ), finrank ℂ N = k ∧
      ∀ v : N, v ≠ 0 → (P v v).re < 0)
  constructor
  · rintro ⟨N,hd,hn⟩
    refine ⟨N,hd,fun v hv => ?_⟩
    have h0 : v.val ≠ 0 := fun h => hv (Subtype.ext h)
    exact (congrArg Complex.re (affineGram_pair b F hF v.val v.val)) ▸ hn v.val v.property h0
  · rintro ⟨N,hd,hn⟩
    refine ⟨N,hd,fun v hv hv0 => ?_⟩
    rw [affineGram_pair b F hF]
    exact hn ⟨v,hv⟩ (fun he => hv0 (congrArg Subtype.val he))

omit [FiniteDimensional ℂ V] in
private theorem affineForm_herm (F D : Form V) (hF : EndpointSchur.Herm F)
    (hD : EndpointSchur.Herm D) (t : ℝ) : EndpointSchur.Herm (F+(t:ℂ) • D) := by
  intro x y
  change star (F x y + (t:ℂ)*D x y) = F y x + (t:ℂ)*D y x
  rw [star_add,star_mul',hF,hD,Complex.star_def,Complex.conj_ofReal]

omit [FiniteDimensional ℂ V] in
private theorem affineGram_affine {ι : Type*} [Fintype ι] [DecidableEq ι]
    (b : Basis ι ℂ V) (F D : Form V) (hF : EndpointSchur.Herm F)
    (hD : EndpointSchur.Herm D) (t : ℝ) :
    (affineGram b (F+(t:ℂ) • D) (affineForm_herm F D hF hD t)).val =
      (affineGram b F hF).val + (t:ℂ) • (affineGram b D hD).val := by
  ext i j
  change LinearMap.toMatrix₂ b b (F+(t:ℂ) • D).flip i j =
    LinearMap.toMatrix₂ b b F.flip i j + (t:ℂ)*LinearMap.toMatrix₂ b b D.flip i j
  simp only [LinearMap.toMatrix₂_apply]
  rfl

/-- The two-sided affine inertia lemma on the original complex form, transferred
through one basis for the original, affine, and differentiated forms. -/
theorem relativeAffineRadical (F D : Form V) (hF : EndpointSchur.Herm F)
    (hD : EndpointSchur.Herm D)
    (hidx : ∀ᶠ t : ℝ in 𝓝 0, EndpointSchur.index (F+(t:ℂ) • D) = EndpointSchur.index F)
    (x : V) (hx : F x = 0) :
    (D x x).re = 0 := by
  classical
  let b := Module.finBasis ℂ V
  let Q := affineGram b F hF
  let K := affineGram b D hD
  let x' : EuclideanSpace ℂ (Fin (finrank ℂ V)) := WithLp.toLp 2 (b.equivFun x)
  have hidx' : ∀ᶠ t : ℝ in 𝓝 0,
      negativeIndex (Q.val+(t:ℂ) • K.val) = negativeIndex Q.val := by
    filter_upwards [hidx] with t ht
    rw [← affineGram_affine b F D hF hD t,affineGram_index,affineGram_index,ht]
  have hx' : Q.val *ᵥ WithLp.ofLp x' = 0 := by
    have htest (y : Fin (finrank ℂ V) → ℂ) :
        star y ⬝ᵥ Q.val *ᵥ WithLp.ofLp x' = 0 := by
      rw [affineGram_pair b F hF]
      change F (b.equivFun.symm (b.equivFun x)) (b.equivFun.symm y) = _
      rw [LinearEquiv.symm_apply_apply, hx, LinearMap.zero_apply]
    ext i
    simpa using htest (Pi.single i (1:ℂ))
  have hz := inertiaAffine Q K hidx' x' hx'
  change (star (b.equivFun x) ⬝ᵥ K.val *ᵥ b.equivFun x).re = 0 at hz
  rw [affineGram_pair b D hD,LinearEquiv.symm_apply_apply] at hz
  exact hz

end
end AnisotropicBarriers

namespace AnisotropicBarriers

noncomputable section

open HyperbolicSplit RankOneRestriction

set_option maxHeartbeats 1700000

local instance finiteRadicalAlgebra (d : ℕ) : FiniteDimensional ℂ (FormAlgebra d) :=
  Module.Finite.of_basis (exteriorFormBasis d)

private theorem relativeSnoc_factor {d : ℕ} (H A : matrixModel (Fin d))
    (B : List (matrixModel (Fin d))) :
    (factors (H::(B++[A]))).val = (factors (H::B)).val * matrixForm A.val := by
  rw [show H::(B++[A])=(H::B)++[A] from rfl]
  simp [factors,wedgePrefix,List.map_append,List.prod_append,mul_assoc]

private theorem relativeLast_good {d : ℕ} (E H A K : matrixModel (Fin d))
    (hE : E.val.PosDef) (B : List (matrixModel (Fin d))) (hB : liRelativeGood E H (B++[A])) :
    ∀ᶠ t : ℝ in 𝓝 0, liRelativeGood E H (B++[strictLinePoint A K t]) := by
  obtain ⟨hH,hne,hs⟩ := (liRelativeGood_iff_continuation E H _).mp hB
  obtain ⟨hprev,hlen,hA⟩ := (liStrictContinuation_snoc E [H] B A).mp hs
  have hRel := (liRelativeGood_iff_continuation E H B).mpr ⟨hH,hne,hprev⟩
  have hHead : liAlmostGoodPrefix E [H] := by
    refine ⟨by simp; have := hRel.1; omega,?_⟩
    intro j hj
    have hj0 : j=0 := by simpa using hj
    subst j
    refine ⟨by simp,?_⟩
    have hCone : liPrefixCone E [] = hyperbolicOpenCone (determinantCone (ι:=Fin d)) := by
      rw [determinant_openCone]
      exact Set.ext (fun A => rankOneEmptyCone E A hE)
    change H ∈ closure (liPrefixCone E [])
    rw [hCone,← hyperbolicClosedCone,determinant_closedCone]
    exact hH
  have hAg : liAlmostGoodPrefix E (H::B) :=
    liAlmostGoodPrefix_append_strict E [H] B hHead hprev
  have hprod : wedgePrefix ((H::B).map Subtype.val) ≠ 0 := by
    simpa only [List.take_length] using liRelativeGood_partial_ne_zero hRel B.length le_rfl
  obtain ⟨C,hC,_,he,_⟩ := closedPrefix_cone_model E hE (H::B) hAg (H::B).length le_rfl
    (by rwa [List.take_length])
  have hCone := liPrefixCone_eq_hyperbolic E (H::B) hAg.1 C (by simpa using hC) he
  have hA' : A ∈ hyperbolicOpenCone C := hCone ▸ hA
  have hAt0 : strictLinePoint A K 0 = A := by
    apply Subtype.ext
    simp [strictLinePoint]
  have hnear : ∀ᶠ t : ℝ in 𝓝 0, strictLinePoint A K t ∈ hyperbolicOpenCone C :=
    (gardLinePoint_continuous A K).continuousAt ((gardOpen_isOpen C).mem_nhds (by rw [hAt0]; exact hA'))
  filter_upwards [hnear] with t ht
  apply (liRelativeGood_iff_continuation E H _).mpr
  exact ⟨hH,hne,(liStrictContinuation_snoc E [H] B (strictLinePoint A K t)).mpr
    ⟨hprev,hlen,hCone.symm ▸ ht⟩⟩

private theorem relativeLast_affine {d p q : ℕ} (H A K : matrixModel (Fin d))
    (B : List (matrixModel (Fin d))) (t : ℝ) :
    liRelativeForm H (B++[strictLinePoint A K t]) p q =
      liRelativeForm H (B++[A]) p q +
        (t:ℂ) • (hrRepresentative ((factors (H::B)).val * matrixForm K.val) 1 : Form (forms d p q)) := by
  ext x y
  have hK : matrixForm (strictLinePoint A K t).val =
      matrixForm A.val + (t:ℂ) • matrixForm K.val := by
    change matrixForm (A.val + (t:ℂ) • K.val) = _
    rw [matrixForm_add,matrixForm_smul]
  change hrRepresentative (factors (H::(B++[strictLinePoint A K t]))).val 1 x y =
    hrRepresentative (factors (H::(B++[A]))).val 1 x y +
      (t:ℂ) * hrRepresentative ((factors (H::B)).val * matrixForm K.val) 1 x y
  rw [relativeSnoc_factor,relativeSnoc_factor,hK]
  simp only [hrRepresentative,LinearMap.mk₂'ₛₗ_apply, mul_add, mul_smul_comm, add_mul, smul_mul_assoc, map_add,
    map_smul,smul_eq_mul,mul_one]
  ring

private theorem relativeLast_zero {n p q : ℕ} (E H A K : matrixModel (Fin (n+1)))
    (hE : E.val.PosDef) (B : List (matrixModel (Fin (n+1)))) (hB : liRelativeGood E H (B++[A]))
    (hd : (B++[A]).length+1+(p+1)+(q+1)=n+1) (hm : p+q≤1)
    (earlier : LiRelativeLowerInduction (n+1) ((p+1)+(q+1)))
    (x : forms (n+1) (p+1) (q+1))
    (hx : x ∈ thetaAnnihilator (n+1) (p+1) (q+1) (factors (H::(B++[A]))).val) :
    (liHRRaw (n+1) (p+1) (q+1) ((factors (H::B)).val * matrixForm K.val) x.val x.val).re = 0 := by
  let F := liRelativeForm H (B++[A]) (p+1) (q+1)
  let D : Form (forms (n+1) (p+1) (q+1)) :=
    hrRepresentative ((factors (H::B)).val * matrixForm K.val) 1
  have hermF : EndpointSchur.Herm F :=
    hrRepresentative_hermitian (factors_real (H::(B++[A]))) (map_one _)
  have hermD : EndpointSchur.Herm D := hrRepresentative_hermitian
    (by rw [map_mul,factors_real,formConj_matrixForm_hermitian]) (map_one _)
  have hIdx : ∀ᶠ t : ℝ in 𝓝 0, EndpointSchur.index (F+(t:ℂ) • D) = EndpointSchur.index F := by
    filter_upwards [relativeLast_good E H A K hE B hB] with t ht
    have hdt : (B++[strictLinePoint A K t]).length+1+(p+1)+(q+1)=n+1 := by simpa using hd
    have hA := liInteriorIndex E H hE (B++[A]) hB hd hm earlier
    have ht' := liInteriorIndex E H hE (B++[strictLinePoint A K t]) ht hdt hm earlier
    have h := ht'.trans hA.symm
    unfold liRelativeIndex at h
    rw [relativeLast_affine] at h
    exact h
  have hrad : F x = 0 := by
    have hx' : x ∈ F.ker := (liRelativeForm_ker H (B++[A]) hd).symm ▸ hx
    exact LinearMap.mem_ker.mp hx'
  simpa [D,hrRepresentative,liHRRaw] using relativeAffineRadical F D hermF hermD hIdx x hrad

end
end AnisotropicBarriers

namespace AnisotropicBarriers

noncomputable section

open HyperbolicSplit RankOneRestriction

set_option maxHeartbeats 1800000

private theorem relativeNormal_diagonal {n p q : ℕ} (U : LiRestrictionFrame n)
    (H : matrixModel (Fin (n+1))) (B : List (matrixModel (Fin (n+1))))
    (hd : B.length+1+p+q=n) (x : forms (n+1) p q) :
    liHRRaw (n+1) p q ((factors (H::B)).val * matrixForm U.normalForm.val) x.val x.val =
      liHRRaw n p q (factors ((H::B).map U.hermitian)).val (grade U p q x).val (grade U p q x).val := by
  let Θ := factors (H::B)
  let K := matrixForm U.normalForm.val
  let z := Θ.val*x.val*formConj (n+1) x.val
  have hz : z ∈ forms (n+1) n n := by
    have hm := wedge_mem_forms (wedge_mem_forms Θ.property x.property) (formConj_mem_forms x.property)
    convert hm using 2 <;> simp <;> omega
  have hcomm : Θ.val*K=K*Θ.val := pureLower_even_comm (matrix11 U.normalForm) Θ |>.symm
  have he : formTopCoefficient (n+1) (K*z) = formTopCoefficient n (restrict U z) := by
    simpa only [Complex.ofReal_one,one_mul] using
      restrict_top U U.normalForm (by norm_num : 0<(1:ℝ)) (by simp) z hz
  unfold liHRRaw
  change liHRSign p q * formTopCoefficient (n+1) (Θ.val*K*x.val*formConj (n+1) x.val) = _
  rw [hcomm,show K*Θ.val*x.val*formConj (n+1) x.val = K*z by simp [z,mul_assoc],he]
  change liHRSign p q * formTopCoefficient n (restrict U z) =
    liHRSign p q * formTopCoefficient n
      ((factors ((H::B).map U.hermitian)).val * restrict U x.val * formConj n (restrict U x.val))
  have hR : restrict U Θ.val = (factors ((H::B).map U.hermitian)).val := restrict_factors U _
  unfold z
  rw [map_mul (restrict U) (Θ.val*x.val) (formConj (n+1) x.val),
    map_mul (restrict U) Θ.val x.val,hR,show restrict U (formConj (n+1) x.val) =
    formConj n (restrict U x.val) from pull_conj U.tailᴴ x.val]

end
end AnisotropicBarriers

namespace AnisotropicBarriers

noncomputable section

open HyperbolicSplit RankOneRestriction

set_option maxHeartbeats 1800000

private theorem relativeNormal_scale {n : ℕ} (U : LiRestrictionFrame n)
    (H : matrixModel (Fin (n+1))) (hH : H.val.PosSemidef) (hne : H.val≠0)
    (hzero : U.compress H.val = 0) :
    ∃ c : ℝ, 0<c ∧ H.val = (c:ℂ) • U.normalForm.val := by
  let J := U.matrixᴴ * H.val * U.matrix
  have hJ : J.PosSemidef := hH.conjTranspose_mul_mul_same U.matrix
  have hz : J.submatrix Fin.succ Fin.succ = 0 := hzero
  have hdiag (j : Fin n) : J j.succ j.succ = 0 := by
    exact congrFun (congrFun hz j) j
  have hcol (j : Fin n) (i : Fin (n+1)) : J i j.succ = 0 := by
    let v : Fin (n+1) → ℂ := Pi.single j.succ 1
    have hvStar : star v = v := by
      ext k
      by_cases he : k=j.succ <;> simp [v,Pi.star_apply,he]
    have hk : star v ⬝ᵥ J *ᵥ v = 0 := by
      rw [hvStar]
      simp [v,single_dotProduct,Matrix.mulVec_single,hdiag j]
    have hv := hJ.dotProduct_mulVec_zero_iff.mp hk
    simpa [v,Matrix.mulVec_single] using congrFun hv i
  have hrow (i : Fin n) (j : Fin (n+1)) : J i.succ j = 0 := by
    rw [← hJ.isHermitian.apply i.succ j,hcol,star_zero]
  let c : ℝ := (J 0 0).re
  have hC : (c:ℂ) = J 0 0 := by
    have him : (J 0 0).im = 0 :=
      Complex.conj_eq_iff_im.mp (hJ.isHermitian.apply 0 0)
    exact Complex.ext rfl (by simpa using him.symm)
  have hJshape : J = Matrix.single 0 0 (c:ℂ) := by
    ext i j
    refine Fin.cases ?_ (fun i => ?_) i
    · refine Fin.cases ?_ (fun j => ?_) j
      · simp [hC]
      · simp [hcol,Matrix.single,Ne.symm (Fin.succ_ne_zero j)]
    · simp [hrow,Matrix.single,Ne.symm (Fin.succ_ne_zero i)]
  have hRotate : U.matrix*J*U.matrixᴴ = H.val := by
    change U.matrix*(U.matrixᴴ*H.val*U.matrix)*U.matrixᴴ = _
    rw [show U.matrix*(U.matrixᴴ*H.val*U.matrix)*U.matrixᴴ =
      (U.matrix*U.matrixᴴ)*H.val*(U.matrix*U.matrixᴴ) by simp only [Matrix.mul_assoc],
      U.right,Matrix.one_mul,Matrix.mul_one]
  have hc₀ : 0≤c := (RCLike.nonneg_iff.mp (hJ.diag_nonneg (i:=0))).1
  have hc : 0<c := lt_of_le_of_ne hc₀ (by
    intro he
    apply hne
    rw [← hRotate,hJshape,← he,Complex.ofReal_zero,Matrix.single_zero,Matrix.mul_zero,Matrix.zero_mul])
  refine ⟨c,hc,?_⟩
  rw [← hRotate,hJshape]
  change U.matrix*Matrix.single 0 0 (c:ℂ)*U.matrixᴴ =
    (c:ℂ) • (U.matrix*Matrix.single 0 0 (1:ℂ)*U.matrixᴴ)
  have hSingle : (Matrix.single (0:Fin (n+1)) 0 (c:ℂ) : Matrix (Fin (n+1)) (Fin (n+1)) ℂ) =
      (c:ℂ) • Matrix.single 0 0 (1:ℂ) := by
    rw [Matrix.smul_single,smul_eq_mul,mul_one]
  rw [hSingle,Matrix.mul_smul,Matrix.smul_mul]


/-- At a vanishing head restriction the actual rank-one theorem removes the
head and leaves the strictly continued suffix on the same hyperplane. -/
theorem relativeExceptional_rankOne {n : ℕ} (E H : matrixModel (Fin (n+1)))
    (hE : E.val.PosDef) (B : List (matrixModel (Fin (n+1)))) (hB : liRelativeGood E H B)
    (W : FormHyperplane (n+1)) (hz : hyperplaneRestriction W.carrier (matrixForm H.val) = 0) :
    ∃ U : LiRestrictionFrame n, U.adaptedTo W ∧
      hyperplaneRestriction W.carrier (matrixForm H.val) = 0 ∧
      liStrictContinuation (U.hermitian E) [] (B.map U.hermitian) := by
  obtain ⟨V,hV⟩ := exists_hyperplane_restrictionFrame W
  have hzero : V.compress H.val = 0 := by
    have h1 := (intrinsic V W hV V.normalForm 1 (by simp)).1 (matrixForm H.val)
    have he := h1.mp hz
    rw [restrict_matrix] at he
    exact matrixForm_injective (by simpa [matrixForm] using he)
  obtain ⟨c,hc,hH⟩ := relativeNormal_scale V H hB.2.1 hB.2.2.1 hzero
  let P : liPrefixModel (n+1) := ⟨E,hE,B,by have := hB.1; omega⟩
  have hn : matrixForm H.val = (c:ℂ) • hyperplaneRankOne V.normal := by
    rw [hH,matrixForm_smul,normal_rankOne,hyperplaneRankOne_matrix]
  obtain ⟨U,b,_,hU,_,_,D⟩ := rankOnePrefixRestriction P V.normal (normal_ne_zero V) H c hc hn
  have hU' : U.adaptedTo W := hU.trans hV
  have hhead : hyperplaneRestriction W.carrier (matrixForm H.val) = 0 := by
    have h := D.exceptional
    rw [show hyperplaneSpace U.normal = W.carrier from hU'] at h
    exact h
  have hs := ((liRelativeGood_iff_continuation E H B).mp hB).2.2
  exact ⟨U,hU',hhead,(D.strictContinuation [] B).mp hs⟩

end
end AnisotropicBarriers

namespace AnisotropicBarriers

noncomputable section

open HyperbolicSplit RankOneRestriction

set_option maxHeartbeats 2200000

local instance finiteRelativePrimitiveAlgebra (d : ℕ) : FiniteDimensional ℂ (FormAlgebra d) :=
  Module.Finite.of_basis (exteriorFormBasis d)

/-- The full relative strict package on the actual exterior quotient. -/
structure LiRelativeStrict {d : ℕ} (E H : matrixModel (Fin d))
    (B : List (matrixModel (Fin d))) (p q : ℕ) : Prop where
  annihilator : thetaAnnihilator d p q (factors (H::B)).val =
    thetaAnnihilator d p q (matrixForm H.val)
  index : liRelativeIndex H B p q =
    if p=0 ∨ q=0 then 0 else finrank ℂ (quotientHR d (p-1) (q-1) (matrixForm H.val))
  primitive : ∀ (L : matrixModel (Fin d)), L ∈ liPrefixCone E (H::B) →
    ∀ x : quotientHR d p q (factors [H]).val,
      x ∈ quotientMixedPrimitive (factors [H]).val (factors B) (matrix11 L) → x≠0 →
      0 < (quotientSignedPair (factors [H]).val (factors B).val (factors_real [H])
        (factors_real B) x x).re

private theorem relativeHead_factor {d : ℕ} (H : matrixModel (Fin d)) :
    (factors [H]).val = matrixForm H.val := by
  change matrixForm H.val * 1 = _
  exact mul_one _

private theorem relativeHead_product {d : ℕ} (H : matrixModel (Fin d))
    (B : List (matrixModel (Fin d))) :
    (factors [H]).val * (factors B).val = (factors (H::B)).val := by
  rw [relativeHead_factor]
  rfl

private theorem relativeHead_ann_le {d p q : ℕ} (H : matrixModel (Fin d))
    (B : List (matrixModel (Fin d))) :
    thetaAnnihilator d p q (matrixForm H.val) ≤
      thetaAnnihilator d p q (factors (H::B)).val := by
  intro x hx
  rw [thetaAnnihilator_mem] at hx ⊢
  change (matrixForm H.val * (factors B).val) * x.val = 0
  have hEven : Even ((p+q)*(B.length+B.length)) :=
    (show Even (B.length+B.length) from ⟨B.length,rfl⟩).mul_left _
  have hC : (factors B).val * x.val = x.val * (factors B).val := by
    simpa only [hEven.neg_one_pow,one_smul] using forms_graded_comm (factors B).property x.property
  rw [mul_assoc,hC,←mul_assoc,hx,zero_mul]

private theorem relativeHead_almost {d : ℕ} (E H : matrixModel (Fin d)) (hE : E.val.PosDef)
    (B : List (matrixModel (Fin d))) (hB : liRelativeGood E H B) :
    liAlmostGoodPrefix E [H] := by
  refine ⟨by simp; have := hB.1; omega,?_⟩
  intro j hj
  have hj0 : j=0 := by simpa using hj
  subst j
  refine ⟨by simp,?_⟩
  have hCone : liPrefixCone E [] = hyperbolicOpenCone (determinantCone (ι:=Fin d)) := by
    rw [determinant_openCone]
    exact Set.ext (fun A => rankOneEmptyCone E A hE)
  change H ∈ closure (liPrefixCone E [])
  rw [hCone,← hyperbolicClosedCone,determinant_closedCone]
  exact hB.2.1

private theorem relativeStrict_pure {d p q : ℕ} (E H : matrixModel (Fin d)) (hE : E.val.PosDef)
    (B : List (matrixModel (Fin d))) (hB : liRelativeGood E H B)
    (hd : B.length+1+p+q=d) (hp : p=0 ∨ q=0) : LiRelativeStrict E H B p q := by
  refine ⟨liRelativePure_annihilator E H hE B hB hd hp,?_,?_⟩
  · simpa only [ite_eq_left hp] using liInteriorPure_index E H hE B hB hd hp
  · intro L hL x hx hx0
    have hpos := liRelativePure_pairing E H hE B hB hd hp
    rw [← relativeHead_product,← relativeHead_factor] at hpos
    exact hpos.quotient_positive (factors B) (factors_real [H]) (factors_real B) x hx0

private theorem relativeRestrict_radical {n p q : ℕ} (E H A : matrixModel (Fin (n+1)))
    (hE : E.val.PosDef) (B : List (matrixModel (Fin (n+1)))) (hB : liRelativeGood E H (B++[A]))
    (hd : (B++[A]).length+1+(p+1)+(q+1)=n+1) (hm : p+q≤1)
    (earlier : LiRelativeLowerInduction (n+1) ((p+1)+(q+1)))
    (lower : ∀ (E' H' : matrixModel (Fin n)) (B' : List (matrixModel (Fin n))),
      E'.val.PosDef → liRelativeGood E' H' B' →
      B'.length+1+(p+1)+(q+1)=n → LiRelativeStrict E' H' B' (p+1) (q+1))
    (x : forms (n+1) (p+1) (q+1))
    (hx : x ∈ thetaAnnihilator (n+1) (p+1) (q+1) (factors (H::(B++[A]))).val)
    (W : FormHyperplane (n+1)) :
    hyperplaneRestriction W.carrier (matrixForm H.val * x.val) = 0 := by
  by_cases hzero : hyperplaneRestriction W.carrier (matrixForm H.val) = 0
  · obtain ⟨U,hU,hhead,hs⟩ := relativeExceptional_rankOne E H hE (B++[A]) hB W hzero
    rw [map_mul,hhead,zero_mul]
  · let P : liPrefixModel (n+1) := ⟨E,hE,[],Nat.zero_le _⟩
    obtain ⟨U,hU,hFull⟩ := (liRestrict P (by simp [P])).2 H (B++[A]) (by omega) hB W hzero
    let E' := U.hermitian E
    let H' := U.hermitian H
    let A' := U.hermitian A
    let B' := B.map U.hermitian
    have hE' : E'.val.PosDef := U.compress_posDef hE
    have hFull' : liRelativeGood E' H' (B'++[A']) := by
      simpa only [List.map_append,List.map_singleton] using hFull
    obtain ⟨hH',hne',hcont⟩ := (liRelativeGood_iff_continuation E' H' _).mp hFull'
    obtain ⟨hprev,_,hA'⟩ := (liStrictContinuation_snoc E' [H'] B' A').mp hcont
    have hRel := (liRelativeGood_iff_continuation E' H' B').mpr ⟨hH',hne',hprev⟩
    have hdR : B.length+1+(p+1)+(q+1)=n := by
      simp only [List.length_append,List.length_singleton] at hd
      omega
    have hd' : B'.length+1+(p+1)+(q+1)=n := by simpa [B'] using hdR
    have hOut := lower E' H' B' hE' hRel hd'
    let y := grade U (p+1) (q+1) x
    let yq : quotientHR n (p+1) (q+1) (factors [H']).val := Submodule.Quotient.mk y
    have hzRaw := relativeLast_zero E H A U.normalForm hE B hB hd hm earlier x hx
    rw [relativeNormal_diagonal U H B hdR x] at hzRaw
    change (liHRRaw n (p+1) (q+1) (factors (H'::B')).val y.val y.val).re = 0 at hzRaw
    have hΘ : (factors [H']).val * (factors B').val = (factors (H'::B')).val :=
      relativeHead_product H' B'
    have hxprod := (thetaAnnihilator_mem _ _ _ _ x).mp hx
    have hrest := congrArg (restrict U) hxprod
    rw [map_zero,map_mul (restrict U),relativeSnoc_factor,map_mul (restrict U),
      restrict_factors,restrict_matrix] at hrest
    have hyd : yq ∈ quotientMixedPrimitive (factors [H']).val (factors B') (matrix11 A') := by
      apply (quotientMixedPrimitive_mk _ _ _ y).mpr
      rw [hΘ]
      exact hrest
    have hval : (quotientSignedPair (factors [H']).val (factors B').val (factors_real [H'])
        (factors_real B') yq yq).re = 0 := by
      change (quotientSignedPair (factors [H']).val (factors B').val (factors_real [H'])
        (factors_real B') (Submodule.Quotient.mk y) (Submodule.Quotient.mk y)).re = 0
      rw [quotientSignedPair_eq_liHRRaw _ _ (factors B').property,hΘ]
      exact hzRaw
    have hyzero : yq=0 := by
      by_contra hne
      have hp := hOut.primitive A' hA' yq hyd hne
      linarith
    have hY := (Submodule.Quotient.mk_eq_zero _).mp hyzero
    rw [thetaAnnihilator_mem,relativeHead_factor] at hY
    apply ((intrinsic U W hU U.normalForm 1 (by simp)).1 _).mpr
    rw [map_mul,restrict_matrix]
    exact hY

private theorem relativeMixed_annihilator {n p q : ℕ} (E H : matrixModel (Fin (n+1)))
    (hE : E.val.PosDef) (B : List (matrixModel (Fin (n+1)))) (hB : liRelativeGood E H B)
    (hd : B.length+1+(p+1)+(q+1)=n+1) (hm : p+q≤1)
    (earlier : LiRelativeLowerInduction (n+1) ((p+1)+(q+1)))
    (lower : ∀ (E' H' : matrixModel (Fin n)) (B' : List (matrixModel (Fin n))),
      E'.val.PosDef → liRelativeGood E' H' B' →
      B'.length+1+(p+1)+(q+1)=n → LiRelativeStrict E' H' B' (p+1) (q+1)) :
    thetaAnnihilator (n+1) (p+1) (q+1) (factors (H::B)).val =
      thetaAnnihilator (n+1) (p+1) (q+1) (matrixForm H.val) := by
  apply le_antisymm _ (relativeHead_ann_le H B)
  induction B using List.reverseRecOn with
  | nil =>
    intro x hx
    rw [relativeHead_factor] at hx
    exact hx
  | append_singleton B A _ =>
    intro x hx
    rw [thetaAnnihilator_mem]
    apply formRestrictionDetect (wedge_mem_forms (matrixForm_mem_forms H.val) x.property)
      (by omega) (by omega) (S:=Set.univ) dense_univ
    intro W _
    exact relativeRestrict_radical E H A hE B hB hd hm earlier lower x hx W

private theorem relativeStrict_mixed {n p q : ℕ} (E H : matrixModel (Fin (n+1)))
    (hE : E.val.PosDef) (B : List (matrixModel (Fin (n+1)))) (hB : liRelativeGood E H B)
    (hd : B.length+1+(p+1)+(q+1)=n+1) (hm : p+q≤1)
    (earlier : LiRelativeLowerInduction (n+1) ((p+1)+(q+1)))
    (lower : ∀ (E' H' : matrixModel (Fin n)) (B' : List (matrixModel (Fin n))),
      E'.val.PosDef → liRelativeGood E' H' B' →
      B'.length+1+(p+1)+(q+1)=n → LiRelativeStrict E' H' B' (p+1) (q+1)) :
    LiRelativeStrict E H B (p+1) (q+1) := by
  have hAnn := relativeMixed_annihilator E H hE B hB hd hm earlier lower
  have hIndex := liInteriorIndex E H hE B hB hd hm earlier
  refine ⟨hAnn,?_,?_⟩
  · rw [ite_eq_right (by omega : ¬ (p+1=0 ∨ q+1=0)),
      show p+1-1=p by omega,show q+1-1=q by omega]
    exact hIndex
  · intro L hL x hx hne
    have hHead := relativeHead_almost E H hE B hB
    have hn : (factors [H]).val ≠ 0 := liHeadWedge_ne_zero (by omega) hB.2.1 hB.2.2.1
    have hCont := ((liRelativeGood_iff_continuation E H B).mp hB).2.2
    have hD : [H].length+B.length+(p+1)+(q+1)=n+1 := by simp; omega
    have hPull := pureLefschetzPullback hm E hE [H] B L hHead hn hCont hL hD
    have hrep (z : forms (n+1) (p+1) (q+1)) :
        (∀ y : forms (n+1) (p+1) (q+1),
          liHRRaw (n+1) (p+1) (q+1) ((factors [H]).val*(factors B).val) z.val y.val = 0) ↔
          z ∈ thetaAnnihilator (n+1) (p+1) (q+1) (factors [H]).val := by
      rw [relativeHead_product,relativeHead_factor,← hAnn,← liRelativeForm_ker H B hd,LinearMap.mem_ker,
        LinearMap.ext_iff]
      simp [liRelativeForm,hrRepresentative,liHRRaw]
    have hi := hIndex
    rw [liRelativeIndex_eq_quotientNegativeIndex,← relativeHead_factor] at hi
    exact hPull.2.2.2.2.2 hrep hi x hx hne

end
end AnisotropicBarriers

namespace AnisotropicBarriers

noncomputable section
open RankOneRestriction

set_option maxHeartbeats 2400000

private def RelativeStrictAt (m d : ℕ) : Prop :=
  ∀ p q : ℕ, p+q=m → ∀ (E H : matrixModel (Fin d)) (B : List (matrixModel (Fin d))),
    E.val.PosDef → liRelativeGood E H B → B.length+1+p+q=d → LiRelativeStrict E H B p q




theorem liInteriorRadical {d p q : ℕ} (E H : matrixModel (Fin d)) (hE : E.val.PosDef)
    (B : List (matrixModel (Fin d))) (hB : liRelativeGood E H B)
    (hd : B.length+1+p+q=d) (hm : p+q≤3) : LiRelativeStrict E H B p q := by
  have result : ∀ m : ℕ, m≤3 → ∀ d : ℕ, RelativeStrictAt m d := by
    intro m
    induction m using Nat.strong_induction_on with
    | h m ihDegree =>
      intro hm d
      induction d using Nat.strong_induction_on with
      | h d ihDim =>
        intro p q hpq E H B hE hB hd
        have previous (e i j : ℕ) (he : i+j<m ∨ (i+j=m ∧ e<d)) :
            ∀ (A G : matrixModel (Fin e)) (C : List (matrixModel (Fin e))),
              A.val.PosDef → liRelativeGood A G C → C.length+1+i+j=e →
              LiRelativeStrict A G C i j := by
          rcases he with hlt | ⟨he,hed⟩
          · exact ihDegree (i+j) hlt (by omega) e i j rfl
          · exact ihDim e hed i j he
        by_cases hpure : p=0 ∨ q=0
        · exact relativeStrict_pure E H hE B hB hd hpure
        · cases p with
          | zero => exact (hpure (Or.inl rfl)).elim
          | succ p =>
            cases q with
            | zero => exact (hpure (Or.inr rfl)).elim
            | succ q =>
              cases d with
              | zero => omega
              | succ n =>
                apply relativeStrict_mixed E H hE B hB hd (by omega)
                · intro e i j he A G C hA hC hdC
                  have hBefore : i+j<m ∨ (i+j=m ∧ e<n+1) := by
                    rw [← hpq]
                    exact he
                  have hR := previous e i j hBefore A G C hA hC hdC
                  refine ⟨hR.annihilator,?_⟩
                  intro hi hj
                  exact hR.index.trans (ite_eq_right (by omega : ¬ (i=0 ∨ j=0)))
                · exact previous n (p+1) (q+1) (Or.inr ⟨hpq,by omega⟩)
  exact result (p+q) hm d p q rfl E H B hE hB hd

/-- The identity head in dimension three exercises the mixed index and the
vanishing radical in the concrete (1,1) space. -/
theorem liInteriorRadical_witness :
    let I : matrixModel (Fin 3) := ⟨1,Matrix.isHermitian_one⟩
    LiRelativeStrict I I [] 1 1 ∧ (liRelativeForm I [] 1 1).ker = ⊥ ∧
      liRelativeIndex I [] 1 1 = 1 := by
  let I : matrixModel (Fin 3) := ⟨1,Matrix.isHermitian_one⟩
  have hp : I.val.PosDef := Matrix.PosDef.one
  have hn : I.val≠0 := by
    intro h
    have h00 := congrFun (congrFun h (0:Fin 3)) (0:Fin 3)
    change (1:ℂ) = 0 at h00
    exact one_ne_zero h00
  have hG : liRelativeGood I I [] := ⟨by decide,hp.posSemidef,hn,by simp⟩
  have h := liInteriorRadical (p:=1) (q:=1) I I hp [] hG (by decide) (by decide)
  refine ⟨h,?_,liInteriorIndex_witness.1⟩
  rw [liRelativeForm_ker I [] (by decide),h.annihilator]
  have ho := (lefschetzOrdinary (p:=1) (q:=1) hp (by decide)).2.2.1 1 (by decide)
  simpa only [pow_one] using ho

theorem liInteriorRadical_exceptional_witness :
    ∃ (W : FormHyperplane 2) (U : LiRestrictionFrame 1), U.adaptedTo W ∧
      hyperplaneRestriction W.carrier (matrixForm liE11.val) = 0 ∧
      liStrictContinuation (U.hermitian (determinantDirection (ι:=Fin 2))) []
        ([determinantDirection].map U.hermitian) := by
  obtain ⟨W,_,hW,_,_⟩ := liRestrict_exceptional_witness
  obtain ⟨U,hU,hHead,hC⟩ :=
    relativeExceptional_rankOne determinantDirection liE11 (Matrix.PosDef.one)
      [determinantDirection] liE11_relative W hW
  exact ⟨W,U,hU,hHead,hC⟩

end
end AnisotropicBarriers
