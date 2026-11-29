import MatrixDiscrepancyPureTypePairingAndRadical
import MatrixDiscrepancyRankDecreasingAdmissibleDeformation
import MatrixDiscrepancyInteriorDeformationBlockReduction
import MatrixDiscrepancyRankOnePrefixRestrictionToItsHyperplane
import MatrixDiscrepancyEndpointRadicalsAndSchurInertia
import MatrixDiscrepancyLowDegreeQuotientIndexCountsInTheRankDeformation
import MatrixDiscrepancyJointInverseNegativeIndexEstimateInTotalDegree3
import MatrixDiscrepancyPureLowerPullbackAndPrimitiveComplement

open Matrix Module Submodule
open scoped ComplexOrder InnerProductSpace

namespace AnisotropicBarriers

noncomputable section
open HyperbolicSplit
open DualInertia

set_option maxHeartbeats 1000000

variable {V W : Type*} [AddCommGroup V] [Module ℂ V] [FiniteDimensional ℂ V]
  [AddCommGroup W] [Module ℂ W] [FiniteDimensional ℂ W]

private theorem strictIndex_spectral (F : Form V) (hF : EndpointSchur.Herm F) :
    EndpointSchur.index F = PurePullback.negativeIndex F hF :=
  EndpointSchur.index_eq_spectral F PurePullback.coordinates
    (PurePullback.operator_symmetric F hF) (fun x => (PurePullback.operator_quad F hF x).symm)

omit [FiniteDimensional ℂ V] in
private theorem strictIndex_le_of_negative_map (F : Form W) (f : V →ₗ[ℂ] W)
    (h : ∀ x ≠ 0, (F (f x) (f x)).re < 0) : finrank ℂ V ≤ EndpointSchur.index F := by
  have hset : BddAbove (EndpointSchur.negDims F) := by
    use finrank ℂ W
    rintro _ ⟨N,rfl,-⟩
    exact N.finrank_le
  have hf : Function.Injective f := by
    apply LinearMap.ker_eq_bot.mp
    apply LinearMap.ker_eq_bot'.mpr
    intro x hx
    by_contra hx0
    simpa [hx] using h x hx0
  apply le_csSup hset
  refine ⟨LinearMap.range f,(LinearEquiv.ofInjective f hf).finrank_eq.symm,?_⟩
  rintro ⟨_,x,rfl⟩ hx
  apply h
  rintro rfl
  exact hx (Subtype.ext (map_zero _))

omit [FiniteDimensional ℂ V] in
private theorem strictIndex_bound_on_kernel (F : Form V) (f : V →ₗ[ℂ] W)
    (h : ∀ x, f x = 0 → 0 ≤ (F x x).re) :
    EndpointSchur.index F ≤ finrank ℂ W := by
  apply csSup_le
  · refine ⟨0,⊥,by simp,?_⟩
    exact fun _ hx => (hx (Subsingleton.elim _ _)).elim
  · rintro _ ⟨N,rfl,hN⟩
    apply LinearMap.finrank_le_finrank_of_injective (f:=f.comp N.subtype)
    apply LinearMap.ker_eq_bot.mp
    apply LinearMap.ker_eq_bot'.mpr
    intro x hx
    by_contra hx0
    exact (not_lt_of_ge (h x.val hx)) (hN x hx0)

private def strictIndex_omitNonnegative (F : Form V) (hF : EndpointSchur.Herm F) :
    V →ₗ[ℂ] (sel (PurePullback.operator_symmetric F hF) (-1) → ℂ) :=
  LinearMap.pi fun i => (LinearMap.proj i.val).comp
    ((coord (PurePullback.operator_symmetric F hF)).toLinearMap.comp PurePullback.coordinates.toLinearMap)

private theorem strictIndex_omitNonnegative_spec (F : Form V) (hF : EndpointSchur.Herm F)
    (x : V) (hx : strictIndex_omitNonnegative F hF x = 0) : 0 ≤ (F x x).re := by
  let hT := PurePullback.operator_symmetric F hF
  have hm : PurePullback.coordinates x ∈ espace hT (sel hT (-1))ᶜ := by
    apply (memspace hT _ _).mpr
    intro i hi
    have hi' : i∈sel hT (-1) := by simpa only [Set.mem_compl_iff,not_not] using hi
    exact congrFun hx ⟨i,hi'⟩
  have hh := weak hT (-1) hm
  change (-1) * qr (PurePullback.operator F) (PurePullback.coordinates x) ≤ 0 at hh
  simpa only [PurePullback.operator_quad F hF,neg_one_mul,neg_nonpos] using hh

private theorem strictIndex_omitNonnegative_dim (F : Form V) (hF : EndpointSchur.Herm F) :
    finrank ℂ (sel (PurePullback.operator_symmetric F hF) (-1) → ℂ) = EndpointSchur.index F := by
  classical
  rw [Module.finrank_fintype_fun_eq_card,strictIndex_spectral F hF]
  rw [PurePullback.negativeIndex,idx,Set.ncard_eq_toFinset_card',Set.toFinset_card]

private theorem strictIndex_of_gram {ι : Type*} [Fintype ι] [DecidableEq ι]
    (F : Form V) (b : Basis ι ℂ V) (G : matrixModel ι)
    (hG : ∀ i j, F (b j) (b i) = G.val i j) :
    EndpointSchur.index F = idx (Matrix.isSymmetric_toEuclideanLin_iff.mpr G.property) (-1) := by
  let e : EuclideanSpace ℂ ι ≃ₗ[ℂ] V := (WithLp.linearEquiv 2 ℂ _).trans b.equivFun.symm
  apply EndpointSchur.index_eq_spectral F e.symm (Matrix.isSymmetric_toEuclideanLin_iff.mpr G.property)
  intro x
  let u := e.symm x
  have hmat : LinearMap.toMatrix₂ b b F.flip = G.val :=
    Matrix.ext (fun i j => (LinearMap.toMatrix₂_apply b b F.flip i j).trans (hG i j))
  have hb := star_dotProduct_toMatrix₂_mulVec (B:=F.flip) b (WithLp.ofLp u) (WithLp.ofLp u)
  rw [hmat] at hb
  change _ = F (e u) (e u) at hb
  rw [show e u = x from e.apply_symm_apply x] at hb
  change (F x x).re = qr G.val.toEuclideanLin u
  rw [← hb,qr,EuclideanSpace.inner_eq_star_dotProduct,dotProduct_comm]
  rfl

end
end AnisotropicBarriers

namespace AnisotropicBarriers

noncomputable section

open HyperbolicSplit DualInertia

set_option maxHeartbeats 1200000

local instance interiorFiniteAlgebra (d : ℕ) : FiniteDimensional ℂ (FormAlgebra d) :=
  Module.Finite.of_basis (exteriorFormBasis d)

variable {n p q : ℕ} {E H : matrixModel (Fin (n+1))}
variable {B : List (matrixModel (Fin (n+1)))}

private theorem strictLowerRepresentative (D : LiInteriorDeformation E H B) {i j : ℕ}
    (u v : forms n i j) :
    hrRepresentative D.restricted 1 u v =
      D.lowerPair i j (Submodule.Quotient.mk u) (Submodule.Quotient.mk v) := by
  rw [D.lowerPair_mk]
  simp [hrRepresentative,liHRRaw]

private theorem strictLowerKernel (D : LiInteriorDeformation E H B) {i j : ℕ}
    {u : forms n i j}
    (hu : u ∈ thetaAnnihilator n i j (matrixForm (D.frame.compress H.val))) :
    u ∈ (hrRepresentative D.restricted 1 : Form (forms n i j)).ker := by
  rw [LinearMap.mem_ker]
  ext v
  rw [strictLowerRepresentative D u v, (Submodule.Quotient.mk_eq_zero _).mpr hu,
    map_zero,LinearMap.zero_apply,LinearMap.zero_apply]

private theorem strictDottedDescent (D : LiInteriorDeformation E H B)
    (S : EndpointSchur.Outcome D p q) : LiDottedDescent D p q := by
  constructor
  · intro x y hy
    let k : (EndpointSchur.hol D p q).ker := ⟨y,strictLowerKernel D hy⟩
    have hz (t : ℝ) : liInteriorResidualPair D t (x,0,0) (0,y,0) = 0 :=
      S.hol_coupling t x k
    rw [liDottedHol_difference,hz,hz,sub_zero]
  · intro x y hy
    let k : (EndpointSchur.anti D p q).ker := ⟨y,strictLowerKernel D hy⟩
    have hz (t : ℝ) : liInteriorResidualPair D t (x,0,0) (0,0,y) = 0 :=
      S.anti_coupling t x k
    rw [liDottedAnti_difference,hz,hz,sub_zero]

private theorem strictLowerIndex (D : LiInteriorDeformation E H B) (i j : ℕ) :
    EndpointSchur.index (hrRepresentative D.restricted 1 : Form (forms n i j)) =
      D.lowerNegativeIndex i j := by
  let F : Form (D.lowerSpace i j) := D.lowerPair i j
  let Q : forms n i j →ₗ[ℂ] D.lowerSpace i j := Submodule.mkQ _
  have hQ : Function.Surjective Q := Submodule.mkQ_surjective _
  rw [EndpointSchur.index_of_surjective F _ Q hQ (fun x => strictLowerRepresentative D x x)]
  apply strictIndex_of_gram F (D.lowerBasis i j) (D.lowerGram i j)
  intro a b
  symm
  exact LinearMap.toMatrix₂_apply _ _ _ _ _

private theorem strictLowerInverse_quad (D : LiInteriorDeformation E H B) {i j : ℕ}
    (hUnit : IsUnit (D.lowerGram i j).val.det) (z : forms n i j)
    (v : EuclideanSpace ℂ (D.lowerIndexType i j))
    (h : ∀ y : forms n i j, hrRepresentative D.restricted 1 y z =
      riesz v ((D.lowerCoordinates i j).symm (Submodule.Quotient.mk y))) :
    qr (D.lowerGram i j).val⁻¹.toEuclideanLin v = (hrRepresentative D.restricted 1 z z).re := by
  let G := D.lowerGram i j
  let A := G.val.toEuclideanLin
  let c := (D.lowerCoordinates i j).symm (Submodule.Quotient.mk z)
  have hG : A.IsSymmetric := Matrix.isSymmetric_toEuclideanLin_iff.mpr G.property
  have he : A c = v := by
    apply (riesz (E:=EuclideanSpace ℂ (D.lowerIndexType i j))).injective
    ext w
    obtain ⟨y,hy⟩ := (Submodule.mkQ_surjective
      (thetaAnnihilator n i j (matrixForm (D.frame.compress H.val)))) (D.lowerCoordinates i j w)
    have hw : (D.lowerCoordinates i j).symm (Submodule.Quotient.mk y) = w := by
      change Submodule.Quotient.mk y = D.lowerCoordinates i j w at hy
      rw [hy,LinearEquiv.symm_apply_apply]
    have hh := h y
    change _ = inner ℂ v _ at hh
    rw [strictLowerRepresentative D y z, D.lowerPair_mk, ← D.lowerGram_mk y z, hw] at hh
    change inner ℂ (A c) w = inner ℂ v w
    rw [hG]
    exact hh
  have hinv : G.val⁻¹.toEuclideanLin v = c := by
    rw [← he]
    change G.val⁻¹.toEuclideanLin (G.val.toEuclideanLin c) = c
    rw [← LinearMap.comp_apply,← Matrix.toLpLin_mul_same,Matrix.nonsing_inv_mul _ hUnit,
      Matrix.toLpLin_one,LinearMap.id_apply]
  rw [strictLowerRepresentative D z z, D.lowerPair_mk, ← D.lowerGram_mk z z]
  unfold qr
  change (inner ℂ v (G.val⁻¹.toEuclideanLin v)).re = (inner ℂ c (A c)).re
  rw [hinv,he]
  exact inner_re_symm (𝕜:=ℂ) v c

end
end AnisotropicBarriers

namespace AnisotropicBarriers

noncomputable section
open HyperbolicSplit DualInertia

set_option maxHeartbeats 1200000

local instance interiorSlopeFiniteAlgebra (d : ℕ) : FiniteDimensional ℂ (FormAlgebra d) :=
  Module.Finite.of_basis (exteriorFormBasis d)

variable {n p q : ℕ} {E H : matrixModel (Fin (n+1))}
variable {B : List (matrixModel (Fin (n+1)))}

private theorem strictResidual_hermitian (D : LiInteriorDeformation E H B) (t : ℝ)
    (x y : LiInteriorResidualSlots n p q D.restricted) :
    star (liInteriorResidualPair D t x y) = liInteriorResidualPair D t y x :=
  liInteriorPair_hermitian D t (liInteriorRetained x) (liInteriorRetained y)

private theorem strictDottedInverse_slope (D : LiInteriorDeformation E H B)
    (S : EndpointSchur.Outcome D p q)
    (uG : IsUnit (D.lowerGram p (q+1)).val.det) (vG : IsUnit (D.lowerGram (p+1) q).val.det)
    (x : EuclideanSpace ℂ (LiDottedIndexType D p q)) :
    let a := liDottedCoordinates D p q x
    let z := S.pivot.slope (liInteriorResidualPair D) a
    qr (liDottedInverse D p q (strictDottedDescent D S)) x =
      (EndpointSchur.lower D p q z z).re := by
  dsimp only
  let a := liDottedCoordinates D p q x
  let z := S.pivot.slope (liInteriorResidualPair D) a
  let h := strictDottedDescent D S
  have hhol (y : forms n p (q+1)) :
      hrRepresentative D.restricted 1 y z.1 =
        riesz (liDottedHolRiesz D p q h x)
          ((D.lowerCoordinates p (q+1)).symm (Submodule.Quotient.mk y)) := by
    have hs := S.slope_eq a (y,0)
    change EndpointSchur.lower D p q (y,0) z =
      liInteriorResidualPair D 1 (0,y,0) (a,0,0) -
      liInteriorResidualPair D 0 (0,y,0) (a,0,0) at hs
    rw [liDottedHolRiesz_mk,liDottedHol_difference]
    change _ = (starRingEnd ℂ)
      (liInteriorResidualPair D 1 (a,0,0) (0,y,0) -
        liInteriorResidualPair D 0 (a,0,0) (0,y,0))
    rw [map_sub,show (starRingEnd ℂ) (liInteriorResidualPair D 1 (a,0,0) (0,y,0)) = _ from
      strictResidual_hermitian D 1 (a,0,0) (0,y,0),
      show (starRingEnd ℂ) (liInteriorResidualPair D 0 (a,0,0) (0,y,0)) = _ from
        strictResidual_hermitian D 0 (a,0,0) (0,y,0)]
    simpa [EndpointSchur.direct,EndpointSchur.pull,EndpointSchur.hol] using hs
  have hanti (y : forms n (p+1) q) :
      hrRepresentative D.restricted 1 y z.2 =
        riesz (liDottedAntiRiesz D p q h x)
          ((D.lowerCoordinates (p+1) q).symm (Submodule.Quotient.mk y)) := by
    have hs := S.slope_eq a (0,y)
    change EndpointSchur.lower D p q (0,y) z =
      liInteriorResidualPair D 1 (0,0,y) (a,0,0) -
      liInteriorResidualPair D 0 (0,0,y) (a,0,0) at hs
    rw [liDottedAntiRiesz_mk,liDottedAnti_difference]
    change _ = (starRingEnd ℂ)
      (liInteriorResidualPair D 1 (a,0,0) (0,0,y) -
        liInteriorResidualPair D 0 (a,0,0) (0,0,y))
    rw [map_sub,show (starRingEnd ℂ) (liInteriorResidualPair D 1 (a,0,0) (0,0,y)) = _ from
      strictResidual_hermitian D 1 (a,0,0) (0,0,y),
      show (starRingEnd ℂ) (liInteriorResidualPair D 0 (a,0,0) (0,0,y)) = _ from
        strictResidual_hermitian D 0 (a,0,0) (0,0,y)]
    simpa [EndpointSchur.direct,EndpointSchur.pull,EndpointSchur.anti] using hs
  rw [liDottedInverse_qr D h,strictLowerInverse_quad D uG z.1 _ hhol,
    strictLowerInverse_quad D vG z.2 _ hanti]
  exact (Complex.add_re _ _).symm

private theorem strictSchur_compare (D : LiInteriorDeformation E H B)
    (S : EndpointSchur.Outcome D p q)
    (uG : IsUnit (D.lowerGram p (q+1)).val.det) (vG : IsUnit (D.lowerGram (p+1) q).val.det)
    (a : LiDottedDomain D p q) :
    qr (liDottedInverse D p q (strictDottedDescent D S)) ((liDottedCoordinates D p q).symm a) ≤
      (S.pivot.schur (liInteriorResidualPair D 0) a a).re := by
  rw [strictDottedInverse_slope D S uG vG,LinearEquiv.apply_symm_apply]
  have h := congrArg Complex.re (S.midpoint a a)
  norm_num [Complex.add_re,Complex.mul_re] at h
  have hm := S.positive (-1) (Or.inl rfl) a
  have hp := S.positive 1 (Or.inr rfl) a
  let z := S.pivot.slope (liInteriorResidualPair D) a
  change (EndpointSchur.hol D p q z.1 z.1 + EndpointSchur.anti D p q z.2 z.2).re ≤ _
  rw [Complex.add_re]
  linarith

end
end AnisotropicBarriers

namespace AnisotropicBarriers

noncomputable section

open HyperbolicSplit DualInertia

variable {V X : Type*} [AddCommGroup V] [Module ℂ V] [FiniteDimensional ℂ V]
  [NormedAddCommGroup X] [InnerProductSpace ℂ X] [FiniteDimensional ℂ X]

omit [FiniteDimensional ℂ V] in
private theorem strictIndex_le_spectral (F : Form V) (e : V →ₗ[ℂ] X)
    {T : X →ₗ[ℂ] X} (hT : T.IsSymmetric)
    (h : ∀ v, qr T (e v) ≤ (F v v).re) :
    EndpointSchur.index F ≤ idx hT (-1) := by
  classical
  let S := sel hT (-1)
  let f : V →ₗ[ℂ] (S → ℂ) :=
    LinearMap.pi fun i => (LinearMap.proj i.val).comp ((coord hT).toLinearMap.comp e)
  have hd : finrank ℂ (S → ℂ) = idx hT (-1) := by
    rw [Module.finrank_fintype_fun_eq_card]
    change Fintype.card S = S.ncard
    rw [Set.ncard_eq_toFinset_card',Set.toFinset_card]
  rw [← hd]
  apply strictIndex_bound_on_kernel F f
  intro x hx
  have hm : e x ∈ espace hT Sᶜ := by
    apply (memspace hT Sᶜ _).mpr
    intro i hi
    have hi' : i ∈ S := by simpa only [Set.mem_compl_iff,not_not] using hi
    exact congrFun hx ⟨i,hi'⟩
  have hn := weak hT (-1) hm
  change (-1) * qr T (e x) ≤ 0 at hn
  rw [neg_one_mul,neg_nonpos] at hn
  exact hn.trans (h x)

end
end AnisotropicBarriers

namespace AnisotropicBarriers

noncomputable section

open HyperbolicSplit DualInertia

set_option maxHeartbeats 1600000

local instance finiteInteriorFactors (d : ℕ) : FiniteDimensional ℂ (FormAlgebra d) :=
  Module.Finite.of_basis (exteriorFormBasis d)

variable {n p q : ℕ} {E H : matrixModel (Fin (n+1))}
variable {B : List (matrixModel (Fin (n+1)))}

private theorem strictSchur_index (D : LiInteriorDeformation E H B)
    (Q : LiInteriorBlockDecomposition D p q) (S : EndpointSchur.Outcome D p q)
    (uG : IsUnit (D.lowerGram p (q+1)).val.det) (vG : IsUnit (D.lowerGram (p+1) q).val.det) :
    EndpointSchur.index (S.pivot.schurForm (liInteriorResidualPair D 0)) ≤
      idx (liDottedInverse_symmetric D (strictDottedDescent D S)) (-1) := by
  apply strictIndex_le_spectral _ (liDottedCoordinates D p q).symm.toLinearMap
    (liDottedInverse_symmetric D (strictDottedDescent D S))
  intro a
  rw [show S.pivot.schurForm (liInteriorResidualPair D 0) a a =
    S.pivot.schur (liInteriorResidualPair D 0) a a from
      S.pivot.graph_diag (liInteriorResidualPair D 0) (strictResidual_hermitian D 0)
        (by
          intro w v
          rcases w with ⟨u,y⟩
          rcases v with ⟨v,z⟩
          obtain ⟨_,hb,hc,hbc⟩ := Q.blocks 0
          change liInteriorResidualPair D 0 (0,u,y) (0,v,z) = _
          have e (u : forms n p (q+1)) (y : forms n (p+1) q) :
              ((0,u,y) : LiInteriorResidualSlots n p q D.restricted) = (0,u,0)+(0,0,y) := by simp
          rw [e u y,e v z]
          simp only [map_add,LinearMap.add_apply]
          change liInteriorResidualPair D 0 (0,u,0) (0,v,0) +
            liInteriorResidualPair D 0 (0,0,y) (0,v,0) +
            (liInteriorResidualPair D 0 (0,u,0) (0,0,z) +
              liInteriorResidualPair D 0 (0,0,y) (0,0,z)) = _
          rw [hb,hc,(hbc v y).2,(hbc u z).1,zero_add,add_zero]
          simp [EndpointSchur.direct,EndpointSchur.pull,EndpointSchur.hol,EndpointSchur.anti,
            hrRepresentative,liHRRaw]) a a]
  exact strictSchur_compare D S uG vG a

end
end AnisotropicBarriers

namespace AnisotropicBarriers

noncomputable section

open HyperbolicSplit DualInertia

set_option maxHeartbeats 2200000

local instance finiteStrictIndexAlgebra (d : ℕ) : FiniteDimensional ℂ (FormAlgebra d) :=
  Module.Finite.of_basis (exteriorFormBasis d)

variable {n p q : ℕ} {E H : matrixModel (Fin (n+1))}
variable {B : List (matrixModel (Fin (n+1)))}

private theorem strictFullIndexBound (D : LiInteriorDeformation E H B)
    (Q : LiInteriorBlockDecomposition D p q)
    (S : EndpointSchur.Outcome D p q) :
    EndpointSchur.index (liInteriorPair (p:=p) (q:=q) D 0) ≤
      Q.baseline + EndpointSchur.index (S.pivot.schurForm (liInteriorResidualPair D 0)) := by
  classical
  obtain ⟨e,he,hgram⟩ := Q.isometry 0
  let V := Q.tangentComplement × Q.normalComplement
  let A := LiDottedDomain D p q
  let W := LiSinglyPresent n p q
  let R := LiInteriorResidualSlots n p q D.restricted
  let N := thetaAnnihilator n p q (matrixForm (D.frame.compress H.val))
  let O := liInteriorPair (p:=p) (q:=q) D 0
  let G : Form V := EndpointSchur.pull O (e.toLinearMap.comp (LinearMap.inl ℂ V (R × N)))
  let L := EndpointSchur.hol D p q
  let M := EndpointSchur.anti D p q
  let J := S.pivot.schurForm (liInteriorResidualPair D 0)
  have hermG : EndpointSchur.Herm G := fun x y => liInteriorPair_hermitian D 0 _ _
  have hermL : EndpointSchur.Herm L :=
    hrRepresentative_hermitian (RankOneRestriction.factors_real ((H::B).map D.frame.hermitian)) (map_one _)
  have hermM : EndpointSchur.Herm M :=
    hrRepresentative_hermitian (RankOneRestriction.factors_real ((H::B).map D.frame.hermitian)) (map_one _)
  have hermJ : EndpointSchur.Herm J := by
    intro x y
    exact strictResidual_hermitian D 0 _ _
  let fG := strictIndex_omitNonnegative G hermG
  let fL := strictIndex_omitNonnegative L hermL
  let fM := strictIndex_omitNonnegative M hermM
  let fJ := strictIndex_omitNonnegative J hermJ
  let s : A →ₗ[ℂ] W :=
    S.pivot.space.subtype.comp (S.pivot.solve (liInteriorResidualPair D 0))
  let w : R →ₗ[ℂ] W := LinearMap.snd ℂ A W + s.comp (LinearMap.fst ℂ A W)
  let f := (fG.prodMap (((fL.prodMap fM).comp w).prod ((fJ).comp (LinearMap.fst ℂ A W))) :
    V × R →ₗ[ℂ] _).comp ((LinearMap.id.prodMap (LinearMap.fst ℂ R N)).comp e.symm.toLinearMap)
  have hbound := strictIndex_bound_on_kernel O f (by
    intro x hx
    let z := e.symm x
    rcases hz : z with ⟨⟨l,c⟩,⟨⟨a,u,v⟩,b⟩⟩
    have hx' : x = e ((l,c),((a,u,v),b)) := by
      rw [← hz,e.apply_symm_apply]
    have hx0 : (fG (l,c), ((fL (w (a,u,v)).1, fM (w (a,u,v)).2),fJ a)) = 0 := by
      rw [hx'] at hx
      have ha : (LinearMap.fst ℂ A W) ((a,u,v) : A × W) = a := rfl
      simpa only [f,LinearMap.comp_apply,LinearEquiv.coe_coe,LinearEquiv.symm_apply_apply,
        LinearMap.prodMap_apply,LinearMap.id_apply,LinearMap.fst_apply,LinearMap.prod_apply,
        Function.prod_apply,ha] using hx
    have hg := strictIndex_omitNonnegative_spec G hermG (l,c) (congrArg Prod.fst hx0)
    have hl := strictIndex_omitNonnegative_spec L hermL (w (a,u,v)).1
      (congrArg (fun y => y.2.1.1) hx0)
    have hm := strictIndex_omitNonnegative_spec M hermM (w (a,u,v)).2
      (congrArg (fun y => y.2.1.2) hx0)
    have hj := strictIndex_omitNonnegative_spec J hermJ a (congrArg (fun y => y.2.2) hx0)
    have hGval : G (l,c) (l,c) = Q.dualPair c l + star (Q.dualPair c l) := by
      change O (e ((l,c),(0,0))) (e ((l,c),(0,0))) = _
      simpa only [map_zero,LinearMap.zero_apply,add_zero] using he l c 0 0 l c 0 0
    have hJval : J a a = S.pivot.schur (liInteriorResidualPair D 0) a a := by
      change liInteriorResidualPair D 0 (S.pivot.graph (liInteriorResidualPair D 0) (a,0))
        (S.pivot.graph (liInteriorResidualPair D 0) (a,0)) = _
      have hg := S.pivot.graph_apply (liInteriorResidualPair D 0) a 0
      change S.pivot.graph (liInteriorResidualPair D 0) (a,0) =
          (a,-(S.pivot.solve (liInteriorResidualPair D 0) a : W) + 0) at hg
      rw [hg,add_zero,S.completed]
      simp
    rw [hx',he,← hGval,S.completed,← hJval]
    change 0 ≤ (G (l,c) (l,c) + (J a a +
      (L (w (a,u,v)).1 (w (a,u,v)).1 + M (w (a,u,v)).2 (w (a,u,v)).2))).re
    rw [Complex.add_re,Complex.add_re,Complex.add_re]
    linarith)
  have hGdim : EndpointSchur.index G = finrank ℂ Q.tangentComplement := by
    rw [← Q.index_eq]
    apply strictIndex_of_gram G Q.planeBasis
    intro i j
    change O (e (Q.planeBasis j,(0,0))) (e (Q.planeBasis i,(0,0))) = _
    rw [hgram]
    rcases i with i | i <;> rcases j with j | j <;>
      simp [HyperbolicSplit.standardMatrix, Matrix.one_apply,eq_comm]
  change _ ≤ finrank ℂ (_ × ((_ × _) × _)) at hbound
  simp only [Module.finrank_prod,
    strictIndex_omitNonnegative_dim G hermG,strictIndex_omitNonnegative_dim L hermL,
    strictIndex_omitNonnegative_dim M hermM,strictIndex_omitNonnegative_dim J hermJ,
    hGdim,show EndpointSchur.index L = _ from strictLowerIndex D p (q+1),
    show EndpointSchur.index M = _ from strictLowerIndex D (p+1) q] at hbound
  rw [Q.baseline_eq]
  change EndpointSchur.index O ≤ _ + EndpointSchur.index J
  simpa only [Nat.add_assoc] using hbound

end
end AnisotropicBarriers

namespace AnisotropicBarriers

noncomputable section

open HyperbolicSplit DualInertia

set_option maxHeartbeats 2000000

local instance strictProductFiniteAlgebra (d : ℕ) : FiniteDimensional ℂ (FormAlgebra d) :=
  Module.Finite.of_basis (exteriorFormBasis d)

/-- The strict relative form on actual representatives. -/
def liRelativeForm {d : ℕ} (H : matrixModel (Fin d)) (B : List (matrixModel (Fin d)))
    (p q : ℕ) : Form (forms d p q) :=
  hrRepresentative (RankOneRestriction.factors (H::B)).val 1

/-- The negative index in Li's relative strict theorem. Radical directions are counted
neither as positive nor as negative, so representatives give the quotient index. -/
def liRelativeIndex {d : ℕ} (H : matrixModel (Fin d)) (B : List (matrixModel (Fin d)))
    (p q : ℕ) : ℕ :=
  EndpointSchur.index (liRelativeForm H B p q)

private theorem strictIndex_product {d p q r : ℕ} (Θ : FormAlgebra d) (C : forms d r r)
    (hΘ : formConj d Θ = Θ) (hC : formConj d C.val = C.val) :
    EndpointSchur.index (hrRepresentative (Θ*C.val) 1 : Form (forms d p q)) =
      EndpointSchur.index (quotientSignedPair (p:=p) (q:=q) Θ C.val hΘ hC) := by
  apply EndpointSchur.index_of_surjective _ _ (Submodule.mkQ _)
    (Submodule.mkQ_surjective _)
  intro x
  change _ = quotientSignedPair Θ C.val hΘ hC (Submodule.Quotient.mk x) (Submodule.Quotient.mk x)
  rw [quotientSignedPair_eq_liHRRaw hΘ hC C.property]
  simp [hrRepresentative,liHRRaw]

private theorem strictIndex_relativeQuotient {d p q : ℕ} (H : matrixModel (Fin d))
    (B : List (matrixModel (Fin d))) :
    liRelativeIndex H B p q = EndpointSchur.index (quotientSignedPair (p:=p) (q:=q)
      (RankOneRestriction.factors [H]).val (RankOneRestriction.factors B).val
      (RankOneRestriction.factors_real [H]) (RankOneRestriction.factors_real B)) := by
  unfold liRelativeIndex liRelativeForm
  have hProd : (RankOneRestriction.factors (H::B)).val =
      (RankOneRestriction.factors [H]).val * (RankOneRestriction.factors B).val := by
    simp [RankOneRestriction.factors,wedgePrefix]
  rw [hProd]
  exact strictIndex_product (RankOneRestriction.factors [H]).val (RankOneRestriction.factors B)
    (RankOneRestriction.factors_real [H]) (RankOneRestriction.factors_real B)

theorem liRelativeIndex_eq_quotientNegativeIndex {d p q : ℕ} (H : matrixModel (Fin d))
    (B : List (matrixModel (Fin d))) :
    liRelativeIndex H B p q =
      PurePullback.negativeIndex (quotientSignedPair (p:=p) (q:=q)
        (RankOneRestriction.factors [H]).val (RankOneRestriction.factors B).val
        (RankOneRestriction.factors_real [H]) (RankOneRestriction.factors_real B))
        (quotientSignedPair_hermitian (RankOneRestriction.factors_real [H])
          (RankOneRestriction.factors_real B)) := by
  rw [strictIndex_relativeQuotient]
  exact strictIndex_spectral _ _

private theorem strictIndex_scale_equiv {V W : Type*}
    [AddCommGroup V] [Module ℂ V] [FiniteDimensional ℂ V]
    [AddCommGroup W] [Module ℂ W] [FiniteDimensional ℂ W]
    (F : Form V) (G : Form W) (e : V ≃ₗ[ℂ] W) {c : ℝ} (hc : 0<c)
    (h : ∀ x, F x x = (c:ℂ) * G (e x) (e x)) :
    EndpointSchur.index F = EndpointSchur.index G := by
  let P : Form W := (c:ℂ) • G
  have he := EndpointSchur.index_of_surjective P F e.toLinearMap e.surjective h
  rw [he]
  unfold EndpointSchur.index
  congr 1
  ext k
  change (∃ N : Submodule ℂ W, finrank ℂ N = k ∧ ∀ x : N, x ≠ 0 → (P x x).re < 0) ↔
    (∃ N : Submodule ℂ W, finrank ℂ N = k ∧ ∀ x : N, x ≠ 0 → (G x x).re < 0)
  have hs (x : W) : (P x x).re < 0 ↔ (G x x).re < 0 := by
    change ((c:ℂ) * G x x).re < 0 ↔ _
    rw [Complex.re_ofReal_mul]
    simp [mul_neg_iff,hc,not_lt_of_ge hc.le]
  constructor
  · rintro ⟨N,hN,hn⟩
    exact ⟨N,hN,fun x hx => (hs x).mp (hn x hx)⟩
  · rintro ⟨N,hN,hn⟩
    exact ⟨N,hN,fun x hx => (hs x).mpr (hn x hx)⟩

private theorem strictRankOne_matrix {d : ℕ} (H : matrixModel (Fin d))
    (hH : H.val.PosSemidef) (hr : H.val.rank = 1) :
    ∃ u : Fin d → ℂ, u ≠ 0 ∧ ∃ c : ℝ, 0 < c ∧
      matrixForm H.val = (c:ℂ) • hyperplaneRankOne u := by
  classical
  let h := hH.isHermitian
  have hcard : Fintype.card {i // h.eigenvalues i ≠ 0} = 1 :=
    h.rank_eq_card_non_zero_eigs.symm.trans hr
  obtain ⟨i,hi⟩ := Fintype.card_eq_one_iff.mp hcard
  let U : Matrix (Fin d) (Fin d) ℂ := h.eigenvectorUnitary
  let u : Fin d → ℂ := WithLp.ofLp (h.eigenvectorBasis i.val)
  have hu : u ≠ 0 := by
    intro hz
    exact h.eigenvectorBasis.toBasis.ne_zero i.val ((WithLp.ofLp_injective 2) hz)
  let c := h.eigenvalues i.val
  have hc : 0 < c := lt_of_le_of_ne (hH.eigenvalues_nonneg _) i.property.symm
  have hzero (j : Fin d) (hj : j ≠ i.val) : h.eigenvalues j = 0 := by
    by_contra hz
    exact hj (congrArg Subtype.val (hi ⟨j,hz⟩))
  have hspec : H.val = U * Matrix.diagonal (fun j => (h.eigenvalues j : ℂ)) * Uᴴ := by
    have hh := h.spectral_theorem
    rw [Unitary.conjStarAlgAut_apply] at hh
    exact hh
  have hhead : H.val = (c:ℂ) • rankOneMatrix u u := by
    rw [hspec]
    ext a b
    rw [Matrix.mul_apply,Finset.sum_eq_single i.val]
    · rw [Matrix.mul_diagonal,Matrix.conjTranspose_apply]
      simp only [rankOneMatrix,Matrix.vecMulVec_apply,Pi.star_apply,Matrix.smul_apply,
        smul_eq_mul,U,Matrix.IsHermitian.eigenvectorUnitary_apply,u,c]
      ring
    · intro j _ hj
      rw [Matrix.mul_diagonal,hzero j hj,Complex.ofReal_zero,mul_zero,zero_mul]
    · intro hbad
      exact False.elim (hbad (Finset.mem_univ _))
  exact ⟨u,hu,c,hc,by rw [hhead,matrixForm_smul,RankOneRestriction.hyperplaneRankOne_matrix]⟩

end
end AnisotropicBarriers

namespace AnisotropicBarriers

noncomputable section

open HyperbolicSplit DualInertia RankOneRestriction

set_option maxHeartbeats 1700000

local instance finiteStrictLowerAlgebra (d : ℕ) : FiniteDimensional ℂ (FormAlgebra d) :=
  Module.Finite.of_basis (exteriorFormBasis d)

/-- The recursive inputs concern only smaller total degree or the same total degree
in smaller ambient dimension. The rank induction for the current degree is internal. -/
def LiRelativeLowerInduction (d m : ℕ) : Prop :=
  ∀ d' p' q' : ℕ, p'+q' < m ∨ (p'+q'=m ∧ d'<d) →
    ∀ (E H : matrixModel (Fin d')) (B : List (matrixModel (Fin d'))),
      E.val.PosDef → liRelativeGood E H B → B.length+1+p'+q'=d' →
      thetaAnnihilator d' p' q' (factors (H::B)).val =
        thetaAnnihilator d' p' q' (matrixForm H.val) ∧
      (0<p' → 0<q' → liRelativeIndex H B p' q' =
        finrank ℂ (quotientHR d' (p'-1) (q'-1) (matrixForm H.val)))

private theorem strictSingleHead_prefix {d : ℕ} (E H : matrixModel (Fin d))
    (hE : E.val.PosDef) (hH : H.val.PosSemidef) (hd : 1≤d) :
    liAlmostGoodPrefix E [H] := by
  refine ⟨by simpa using hd,?_⟩
  intro j hj
  have hj0 : j=0 := by simpa using hj
  subst j
  refine ⟨by simp,?_⟩
  change H ∈ closure (liPrefixCone E [])
  have hcone : liPrefixCone E [] = {A : matrixModel (Fin d) | A.val.PosDef} :=
    Set.ext (fun A => rankOneEmptyCone E A hE)
  have hdet : liPrefixCone E [] = hyperbolicOpenCone (determinantCone (ι:=Fin d)) := by
    rw [hcone,determinant_openCone]
  rw [hdet,← hyperbolicClosedCone,determinant_closedCone]
  exact hH

private theorem strictRelative_reverse {d p q : ℕ} (E H : matrixModel (Fin d))
    (hE : E.val.PosDef) (B : List (matrixModel (Fin d))) (hB : liRelativeGood E H B)
    (hd : B.length+1+(p+1)+(q+1)=d) (hsmall : p+q≤1) :
    finrank ℂ (quotientHR d p q (matrixForm H.val)) ≤
      liRelativeIndex H B (p+1) (q+1) := by
  obtain ⟨hH,hn,hs⟩ := (liRelativeGood_iff_continuation E H B).mp hB
  have hT := strictSingleHead_prefix E H hE hH (by omega)
  have hw : (factors [H]).val ≠ 0 := liHeadWedge_ne_zero (by omega) hH hn
  have hEhead : E ∈ liPrefixCone E [H] := by
    obtain ⟨C,hC,_,he,hcone⟩ := closedPrefix_cone_model E hE [H] hT [H].length le_rfl
      (by rwa [List.take_length])
    rw [liPrefixCone_eq_hyperbolic E [H] hT.1 C (by simpa using hC) he]
    exact hcone E hE
  have hell := PurePullback.cone_after_continuation E hE [H] B hT hw hs hEhead
  have hDeg : [H].length+B.length+(p+1)+(q+1)=d := by simp; omega
  have hneg := (pureLefschetzPullback hsmall E hE [H] B E hT hw hs hell hDeg).2.2.2.1
  rw [strictIndex_relativeQuotient]
  have h := strictIndex_le_of_negative_map _
    (quotientWedgeRight (p:=p) (q:=q) (factors [H]).val (matrix11 E)) hneg
  have hhead : (factors [H]).val = matrixForm H.val := by
    change matrixForm H.val * 1 = _
    exact mul_one _
  have he := congrArg (fun Θ => finrank ℂ (quotientHR d p q Θ)) hhead
  rw [← he]
  exact h

private theorem strictRankOne_reduced {n p q : ℕ} (E H : matrixModel (Fin (n+1)))
    (hE : E.val.PosDef) (B : List (matrixModel (Fin (n+1)))) (hB : liRelativeGood E H B)
    (hrank : H.val.rank = 1) (hd : B.length+p+q=n) :
    ∃ U : LiRestrictionFrame n,
      liStrictContinuation (U.hermitian E) [] (B.map U.hermitian) ∧
      liRelativeIndex H B p q =
        EndpointSchur.index (hrRepresentative (factors (B.map U.hermitian)).val 1 : Form (forms n p q)) := by
  obtain ⟨u,hu,c,hc,hH⟩ := strictRankOne_matrix H hB.2.1 hrank
  let P : liPrefixModel (n+1) := ⟨E,hE,B,by omega⟩
  obtain ⟨U,b,hb,_,_,_,K⟩ := rankOnePrefixRestriction P u hu H c hc hH
  have hs := (liRelativeGood_iff_continuation E H B).mp hB
  refine ⟨U,(K.strictContinuation [] B).mp hs.2.2,?_⟩
  let T : List (matrixModel (Fin (n+1))) := []
  let Θ := factors T
  let C := factors B
  let hΘ := factors_real T
  let hC := factors_real B
  obtain ⟨e,_,_,he⟩ := K.quotient p q 0 B.length Θ C (matrix11 E) (by omega) hΘ hC
  let hfirst : formConj (n+1) (matrixForm H.val * Θ.val) = matrixForm H.val * Θ.val := by
    rw [map_mul,formConj_matrixForm_hermitian H,hΘ]
  have hleft (x : quotientHR (n+1) p q (matrixForm H.val * Θ.val)) :
      quotientSignedPair (matrixForm H.val * Θ.val) C.val hfirst hC x x =
        (b:ℂ) * quotientSignedPair (restrict U Θ.val) (restrict U C.val)
          (real_restrict U hΘ) (real_restrict U hC) (e x) (e x) := he x x
  have hprod :
      (factors (H::B)).val = (matrixForm H.val * Θ.val) * C.val := by
    simp [Θ,T,C,factors,wedgePrefix]
  have hrest : restrict U Θ.val * (grade U B.length B.length C).val =
      (factors (B.map U.hermitian)).val := by
    change restrict U Θ.val * restrict U C.val = _
    rw [show restrict U Θ.val = 1 from map_one (restrict U),one_mul,show C = factors B from rfl,K.factors]
  unfold liRelativeIndex liRelativeForm
  rw [hprod]
  refine (strictIndex_product _ C hfirst hC).trans ?_
  refine (strictIndex_scale_equiv _ _ e hb hleft).trans ?_
  rw [← hrest]
  exact (strictIndex_product (restrict U Θ.val) (grade U B.length B.length C)
    (real_restrict U hΘ) (real_restrict U hC)).symm

end
end AnisotropicBarriers

namespace AnisotropicBarriers

noncomputable section

open HyperbolicSplit DualInertia RankOneRestriction

set_option maxHeartbeats 1600000

local instance finiteStrictMiddleAlgebra (d : ℕ) : FiniteDimensional ℂ (FormAlgebra d) :=
  Module.Finite.of_basis (exteriorFormBasis d)

private theorem strictIndex_of_negative_copy {U V : Type*}
    [AddCommGroup U] [Module ℂ U] [FiniteDimensional ℂ U]
    [AddCommGroup V] [Module ℂ V] [FiniteDimensional ℂ V]
    (F : Form V) (f : U →ₗ[ℂ] V)
    (hneg : ∀ u ≠ 0, (F (f u) (f u)).re < 0)
    (hpos : ∀ v, (∀ u, F v (f u)=0) → 0 ≤ (F v v).re) :
    EndpointSchur.index F = finrank ℂ U := by
  classical
  apply le_antisymm _ (strictIndex_le_of_negative_map F f hneg)
  let b := Module.finBasis ℂ U
  let L : V →ₗ[ℂ] (Fin (finrank ℂ U) → ℂ) :=
    LinearMap.pi fun i => F.flip (f (b i))
  have hu := strictIndex_bound_on_kernel F L (by
    intro v hv
    apply hpos v
    let g := (F v).comp f
    have hk : g.ker = ⊤ := by
      apply top_unique
      rw [← b.span_eq]
      apply Submodule.span_le.mpr
      rintro _ ⟨i,rfl⟩
      change g (b i) = 0
      exact congrFun hv i
    intro u
    have hu : u ∈ g.ker := by rw [hk]; exact Submodule.mem_top
    exact (LinearMap.mem_ker.mp hu))
  simpa only [Module.finrank_fintype_fun_eq_card,Fintype.card_fin] using hu

/-- In the middle degree of a hyperplane with no continuation, the empty
product has precisely the negative directions obtained by wedging with the Hermitian identity form. -/
private theorem strictOrdinary_middle {d p q : ℕ} (hsmall : p+q≤1)
    (hd : (p+1)+(q+1)=d) :
    EndpointSchur.index
      (hrRepresentative 1 1 : Form (forms d (p+1) (q+1))) =
      finrank ℂ (quotientHR d p q 1) := by
  let I : matrixModel (Fin d) := ⟨1,Matrix.isHermitian_one⟩
  have hI : I.val.PosDef := Matrix.PosDef.one
  let T : List (matrixModel (Fin d)) := []
  let Θ := (factors T).val
  let C := factors T
  have hΘ : Θ = 1 := rfl
  have hC : C.val = 1 := rfl
  have hcomp : d-((p+1)+(q+1))=0 := by omega
  have hunit : Θ ≠ 0 := one_ne_zero
  have hcont : liStrictContinuation I T T := (liStrictContinuation_empty I T).mpr (by simp [T])
  have hcone : I ∈ liPrefixCone I (T++T) :=
    (rankOneEmptyCone I I hI).mpr hI
  have hp := pureLefschetzPullback hsmall I hI T T I (liAlmostGoodPrefix_empty I) hunit hcont
    hcone (by simpa [T] using hd)
  let f := quotientWedgeRight (p:=p) (q:=q) Θ (matrix11 I)
  let F := quotientSignedPair (p:=p+1) (q:=q+1) Θ C.val
    (factors_real T) (factors_real T)
  have hF (x : quotientHR d (p+1) (q+1) Θ) :
      (∀ u, F x (f u)=0) → 0 ≤ (F x x).re := by
    intro hx
    have hxP := (hp.2.2.2.2.1 x).mpr hx
    induction x using Submodule.Quotient.induction_on with
    | _ x =>
      by_cases hxz : x.val = 0
      · have h : x = 0 := Subtype.ext hxz
        subst x
        change 0 ≤ (F (Submodule.Quotient.mk 0) (Submodule.Quotient.mk 0)).re
        simp
      · rw [quotientMixedPrimitive_mk] at hxP
        change (Θ*C.val*(matrix11 I).val)*x.val = 0 at hxP
        rw [hΘ,hC,one_mul,one_mul] at hxP
        have hprim : lefschetzPrimitive I.val (p+1) (q+1) x.val := by
          unfold lefschetzPrimitive
          rw [lefschetzWedge_pow_apply,hcomp,zero_add,pow_one]
          exact hxP
        have hpos := (lefschetzOrdinary hI hd.le).2.1 x.val x.property hprim hxz
        rw [hcomp,pow_zero] at hpos
        change 0 ≤ (quotientSignedPair Θ C.val (factors_real T) (factors_real T)
          (Submodule.Quotient.mk x) (Submodule.Quotient.mk x)).re
        rw [quotientSignedPair_eq_liHRRaw _ _ C.property,hΘ,hC,mul_one]
        exact hpos.le
  have hindex := strictIndex_of_negative_copy F f hp.2.2.2.1 hF
  have hrep := strictIndex_product (p:=p+1) (q:=q+1) Θ C (factors_real T) (factors_real T)
  have hcoeff : Θ*C.val = (1 : FormAlgebra d) := by rw [hΘ,hC,mul_one]
  rw [hcoeff] at hrep
  exact hrep.trans hindex

private theorem strictOrdinary_lower_dim {d p q : ℕ} (hsmall : p+q≤1) (hd : 2 ≤ d) :
    finrank ℂ (quotientHR d p q (1 : FormAlgebra d)) = if p+q=0 then 1 else d := by
  let I : matrixModel (Fin d) := ⟨1,Matrix.isHermitian_one⟩
  have hI : I.val.PosDef := Matrix.PosDef.one
  have : NeZero d := ⟨by omega⟩
  have hIn : I.val ≠ 0 := one_ne_zero
  have hi : I.val.rank = d := by simp [I, Matrix.rank_one]
  have hbot : thetaAnnihilator d p q (matrixForm I.val) = ⊥ := by
    have h := (lefschetzOrdinary (p:=p) (q:=q) hI (by omega)).2.2.1 1 (by omega)
    simpa only [pow_one] using h
  have hunit : thetaAnnihilator d p q (1 : FormAlgebra d) = ⊥ := by
    ext x
    rw [thetaAnnihilator_mem,one_mul,Submodule.mem_bot]
    exact ⟨fun h => Subtype.ext h,fun h => congrArg Subtype.val h⟩
  unfold quotientHR
  rw [hunit,← hbot]
  have hdim := liLowIndexTargets I hI.posSemidef hIn
  have cases : (p=0 ∧ q=0) ∨ (p=1 ∧ q=0) ∨ (p=0 ∧ q=1) := by omega
  rcases cases with ⟨rfl,rfl⟩ | ⟨rfl,rfl⟩ | ⟨rfl,rfl⟩
  · exact hdim.1
  · simpa [liMixedIndexTarget,hi,show d≠1 by omega] using hdim.2.1
  · simpa [liMixedIndexTarget,hi,show d≠1 by omega] using hdim.2.2

end
end AnisotropicBarriers

namespace AnisotropicBarriers

noncomputable section

open HyperbolicSplit DualInertia RankOneRestriction

set_option maxHeartbeats 2600000

local instance finiteStrictRecursionAlgebra (d : ℕ) : FiniteDimensional ℂ (FormAlgebra d) :=
  Module.Finite.of_basis (exteriorFormBasis d)

private theorem strictRank_positive {d : ℕ} (A : matrixModel (Fin d))
    (hne : A.val ≠ 0) : 0<A.val.rank := by
  by_contra! hm
  have hc : Fintype.card {i // A.property.eigenvalues i ≠ 0} = 0 := by
    rw [← A.property.rank_eq_card_non_zero_eigs]
    omega
  have hz (i : Fin d) : A.property.eigenvalues i = 0 := by
    by_contra hi
    have hp : 0 < Fintype.card {i // A.property.eigenvalues i ≠ 0} :=
      Fintype.card_pos_iff.mpr ⟨⟨i,hi⟩⟩
    omega
  have hs := A.property.spectral_theorem
  rw [Unitary.conjStarAlgAut_apply] at hs
  have hd : (Matrix.diagonal (fun i => (A.property.eigenvalues i:ℂ))) = 0 := by simp [hz]
  change A.val = _ * (Matrix.diagonal (fun i => (A.property.eigenvalues i:ℂ))) * _ at hs
  rw [hd,Matrix.mul_zero,Matrix.zero_mul] at hs
  exact hne hs

private theorem strictTarget {d p q : ℕ} (H : matrixModel (Fin d))
    (hH : H.val.PosSemidef) (hne : H.val ≠ 0) (hsmall : p+q≤1) :
    finrank ℂ (quotientHR d p q (matrixForm H.val)) =
      if p+q=0 then 1 else liMixedIndexTarget d H.val.rank := by
  have h := liLowIndexTargets H hH hne
  have cases : (p=0 ∧ q=0) ∨ (p=1 ∧ q=0) ∨ (p=0 ∧ q=1) := by omega
  rcases cases with ⟨rfl,rfl⟩ | ⟨rfl,rfl⟩ | ⟨rfl,rfl⟩
  · exact h.1
  · exact h.2.1
  · exact h.2.2

private theorem strictRankOne_base {n p q : ℕ} (E H : matrixModel (Fin (n+1)))
    (hE : E.val.PosDef) (B : List (matrixModel (Fin (n+1)))) (hB : liRelativeGood E H B)
    (hrank : H.val.rank = 1) (hd : B.length+1+(p+1)+(q+1)=n+1) (hsmall : p+q≤1)
    (earlier : LiRelativeLowerInduction (n+1) ((p+1)+(q+1))) :
    liRelativeIndex H B (p+1) (q+1) = finrank ℂ (quotientHR (n+1) p q (matrixForm H.val)) := by
  obtain ⟨U,hs,hred⟩ := strictRankOne_reduced (p:=p+1) (q:=q+1) E H hE B hB hrank (by omega)
  rw [hred,strictTarget H hB.2.1 hB.2.2.1 hsmall,liMixedIndexTarget,hrank]
  simp only [↓reduceIte,Nat.add_sub_cancel]
  have hdU : (B.map U.hermitian).length+(p+1)+(q+1)=n := by simpa using (show B.length+(p+1)+(q+1)=n by omega)
  generalize hsuffix : B.map U.hermitian = C at hs hdU ⊢
  cases C with
  | nil =>
    have hm : (p+1)+(q+1)=n := by simpa using hdU
    change EndpointSchur.index (hrRepresentative 1 1 : Form (forms n (p+1) (q+1))) = _
    rw [strictOrdinary_middle hsmall hm, strictOrdinary_lower_dim hsmall (by omega)]
  | cons A T =>
    have hUE := U.compress_posDef hE
    obtain ⟨hA,hT⟩ := first_positive (U.hermitian E) A hUE T hs
    have hD : T.length+1+(p+1)+(q+1)=n := by simpa using hdU
    have hrec := (earlier n (p+1) (q+1) (Or.inr ⟨rfl,by omega⟩)
      (U.hermitian E) A T hUE hT hD).2 (by omega) (by omega)
    change liRelativeIndex A T (p+1) (q+1) = _
    rw [show p+1-1=p by omega,show q+1-1=q by omega] at hrec
    have hr : A.val.rank = n := by rw [Matrix.rank_of_isUnit _ hA.isUnit,Fintype.card_fin]
    rw [hrec,strictTarget A hA.posSemidef hT.2.2.1 hsmall,liMixedIndexTarget,hr,
      ite_eq_right (by omega : n≠1)]

/-- At complementary degree the radical on representatives is the exact exterior
annihilator of the full product. -/
theorem liRelativeForm_ker {d p q : ℕ} (H : matrixModel (Fin d))
    (B : List (matrixModel (Fin d))) (hd : B.length+1+p+q=d) :
    (liRelativeForm H B p q).ker = thetaAnnihilator d p q (factors (H::B)).val := by
  let Ω := factors (H::B)
  ext x
  rw [LinearMap.mem_ker]
  constructor
  · intro hx
    apply (thetaAnnihilator_iff_topTests Ω.val Ω.property x).mpr
    rw [show d-((H::B).length+p)=q by simp; omega,
      show d-((H::B).length+q)=p by simp; omega]
    intro y hy
    let z : forms d p q := ⟨formConj d y,formConj_mem_forms hy⟩
    have h := LinearMap.congr_fun hx z
    change liHRSign p q * formTopCoefficient d (Ω.val*x.val*formConj d z.val*1) = 0 at h
    rw [show formConj d z.val = y from formConj_involutive d y,mul_one] at h
    exact (mul_eq_zero.mp h).resolve_left (PurePullback.sign_ne_zero p q)
  · intro hx
    have hzero := (thetaAnnihilator_mem d p q Ω.val x).mp hx
    ext y
    change liHRSign p q * formTopCoefficient d (Ω.val*x.val*formConj d y.val*1) = 0
    simp [hzero]

/-- The pure relative signs and radical come directly from the pure-type theorem. -/
theorem liRelativePure_pairing {d p q : ℕ} (E H : matrixModel (Fin d)) (hE : E.val.PosDef)
    (B : List (matrixModel (Fin d))) (hB : liRelativeGood E H B)
    (hd : B.length+1+p+q=d) (hpure : p=0 ∨ q=0) :
    LiPurePairing d p q (factors (H::B)).val (matrixForm H.val) := by
  rcases hpure with h | h
  · subst p
    exact ((liPure E hE).2.2 (p:=q) H B hB (by omega)).2
  · subst q
    exact ((liPure E hE).2.2 (p:=p) H B hB (by omega)).1

theorem liRelativePure_annihilator {d p q : ℕ} (E H : matrixModel (Fin d)) (hE : E.val.PosDef)
    (B : List (matrixModel (Fin d))) (hB : liRelativeGood E H B)
    (hd : B.length+1+p+q=d) (hpure : p=0 ∨ q=0) :
    thetaAnnihilator d p q (factors (H::B)).val =
      thetaAnnihilator d p q (matrixForm H.val) := by
  rw [← liRelativeForm_ker H B hd]
  have hp := liRelativePure_pairing E H hE B hB hd hpure
  ext x
  rw [LinearMap.mem_ker,LinearMap.ext_iff]
  change (∀ y : forms d p q, hrRepresentative (factors (H::B)).val 1 x y = 0) ↔ _
  simpa [hrRepresentative,liHRRaw] using (hp x).2.2

theorem liInteriorPure_index {d p q : ℕ} (E H : matrixModel (Fin d)) (hE : E.val.PosDef)
    (B : List (matrixModel (Fin d))) (hB : liRelativeGood E H B)
    (hd : B.length+1+p+q=d) (hpure : p=0 ∨ q=0) :
    liRelativeIndex H B p q = 0 := by
  apply Nat.le_antisymm _ (Nat.zero_le _)
  have h := strictIndex_bound_on_kernel (liRelativeForm H B p q)
    (0 : forms d p q →ₗ[ℂ] (Fin 0 → ℂ)) (by
      intro x _
      simpa [liRelativeForm,hrRepresentative,liHRRaw] using
        (liRelativePure_pairing E H hE B hB hd hpure x).1)
  change EndpointSchur.index (liRelativeForm H B p q) ≤ 0
  simpa only [Module.finrank_fintype_fun_eq_card,Fintype.card_fin] using h

private theorem strictExteriorComm {d k p q : ℕ} {z x : FormAlgebra d}
    (hz : z ∈ forms d k k) (hx : x ∈ forms d p q) : z*x=x*z := by
  have h : Even ((p+q)*(k+k)) := (show Even (k+k) from ⟨k,rfl⟩).mul_left _
  simpa only [h.neg_one_pow,one_smul] using forms_graded_comm hz hx

/-- In the empty-normal grade of (5.4), there is one spare factor. Fill it by
the reference and use the pure theorem in complementary degree. -/
private theorem strictPureAnn_one_spare {d p q : ℕ} (E H : matrixModel (Fin d))
    (hE : E.val.PosDef) (B : List (matrixModel (Fin d))) (hB : liRelativeGood E H B)
    (hd : B.length+1+p+q+1=d) (hpure : p=0 ∨ q=0) :
    thetaAnnihilator d p q (factors (H::B)).val =
      thetaAnnihilator d p q (matrixForm H.val) := by
  obtain ⟨hH,hn,hs⟩ := (liRelativeGood_iff_continuation E H B).mp hB
  have hT := strictSingleHead_prefix E H hE hH (by omega)
  have hw : (factors [H]).val ≠ 0 := liHeadWedge_ne_zero (by omega) hH hn
  have he : E ∈ liPrefixCone E (H::B) := by
    have hag := liAlmostGoodPrefix_append_strict E [H] B hT hs
    have hne : wedgePrefix ((H::B).map Subtype.val) ≠ 0 := by
      simpa only [List.take_length] using liRelativeGood_partial_ne_zero hB B.length le_rfl
    obtain ⟨C,hC,_,hCE,hpos⟩ := closedPrefix_cone_model E hE (H::B) hag (H::B).length le_rfl
      (by rwa [List.take_length])
    rw [liPrefixCone_eq_hyperbolic E (H::B) hag.1 C (by simpa using hC) hCE]
    exact hpos E hE
  have hcont := (liStrictContinuation_snoc E [H] B E).mpr ⟨hs,by simp; omega,he⟩
  have hg := (liRelativeGood_iff_continuation E H _).mpr ⟨hH,hn,hcont⟩
  have hAnn := liRelativePure_annihilator E H hE (B++[E]) hg (by simp; omega) hpure
  have hProd : (factors (H::(B++[E]))).val = (factors (H::B)).val * matrixForm E.val := by
    rw [show H::(B++[E])=(H::B)++[E] from rfl]
    simp [factors,wedgePrefix,List.map_append,List.prod_append,mul_assoc]
  ext x
  constructor
  · intro hx
    rw [← hAnn,thetaAnnihilator_mem,hProd]
    rw [thetaAnnihilator_mem] at hx
    rw [mul_assoc,strictExteriorComm (matrixForm_mem_forms E.val) x.property,←mul_assoc,hx,zero_mul]
  · intro hx
    rw [thetaAnnihilator_mem] at hx ⊢
    change (matrixForm H.val * (factors B).val) * x.val = 0
    rw [mul_assoc,strictExteriorComm (factors B).property x.property,←mul_assoc,hx,zero_mul]

private theorem strictRankStep {n p q : ℕ} (E H : matrixModel (Fin (n+1)))
    (hE : E.val.PosDef) (B : List (matrixModel (Fin (n+1)))) (hB : liRelativeGood E H B)
    (hrank : 2 ≤ H.val.rank) (hd : B.length+1+(p+1)+(q+1)=n+1) (hsmall : p+q≤1)
    (earlier : LiRelativeLowerInduction (n+1) ((p+1)+(q+1)))
    (rankEarlier : ∀ (A : matrixModel (Fin (n+1))) (T : List (matrixModel (Fin (n+1)))),
      A.val.rank < H.val.rank → liRelativeGood E A T → T.length+1+(p+1)+(q+1)=n+1 →
      liRelativeIndex A T (p+1) (q+1) = finrank ℂ (quotientHR (n+1) p q (matrixForm A.val))) :
    liRelativeIndex H B (p+1) (q+1) ≤
      finrank ℂ (quotientHR (n+1) p q (matrixForm H.val)) := by
  have hlower (U : LiRestrictionFrame n)
      (hU : liRelativeGood (U.hermitian E) (U.hermitian H) (B.map U.hermitian)) :
      thetaAnnihilator n p q (factors ((H::B).map U.hermitian)).val =
        thetaAnnihilator n p q (matrixForm (U.compress H.val)) :=
    strictPureAnn_one_spare (U.hermitian E) (U.hermitian H) (U.compress_posDef hE)
      (B.map U.hermitian) hU (by simp; omega) (by omega)
  have hd' : B.length+1+p+q+1=n := by omega
  obtain ⟨D,⟨Q⟩,hThree⟩ := liInverseNegative E H hE B hB hrank hd' hsmall hlower
  have hAnn (i j : ℕ) (hDeg : B.length+1+i+j=n) (hs : i+j<(p+1)+(q+1)) :
      thetaAnnihilator n i j D.restricted =
        thetaAnnihilator n i j (matrixForm (D.frame.compress H.val)) :=
    (earlier n i j (Or.inl hs) (D.frame.hermitian E) (D.frame.hermitian H)
      (B.map D.frame.hermitian) (D.frame.compress_posDef hE) D.good_restrict
      (by simpa using hDeg)).1
  have hMixed (hm : p+q=1) :
      thetaAnnihilator n 1 1 D.restricted =
        thetaAnnihilator n 1 1 (matrixForm (D.frame.compress H.val)) ∧
      D.lowerNegativeIndex 1 1 = 1 := by
    refine ⟨hAnn 1 1 (by omega) (by omega),?_⟩
    rw [← strictLowerIndex D 1 1]
    change liRelativeIndex (D.frame.hermitian H) (B.map D.frame.hermitian) 1 1 = 1
    have he := (earlier n 1 1 (Or.inl (by omega)) (D.frame.hermitian E)
      (D.frame.hermitian H) (B.map D.frame.hermitian) (D.frame.compress_posDef hE)
      D.good_restrict (by simp; omega)).2 (by omega) (by omega)
    rw [he]
    exact (liLowIndexTargets (D.frame.hermitian H) D.good_restrict.2.1 D.good_restrict.2.2.1).1
  have hBase : Q.baseline = if p+q=0 then 1 else liMixedIndexTarget (n+1) (H.val.rank-1) := by
    have cases : (p=0 ∧ q=0) ∨ (p=1 ∧ q=0) ∨ (p=0 ∧ q=1) := by omega
    rcases cases with ⟨rfl,rfl⟩ | ⟨rfl,rfl⟩ | ⟨rfl,rfl⟩
    · exact ((liIndexRanks D hE).1 (by omega) Q).2.2
    · exact (((liIndexRanks D hE).2 (by omega) (hMixed (by decide)).2).1 Q).2
    · exact (((liIndexRanks D hE).2 (by omega) (hMixed (by decide)).2).2 Q).2
  have hEnd (t : ℝ) (ht : t = -1 ∨ t = 1) : EndpointSchur.bound D Q t := by
    have hrt : (liRankSplitMove H D.move t).val.rank = H.val.rank-1 := by
      rcases ht with rfl | rfl
      · exact D.rank_left
      · exact D.rank_right
    have hGt := D.good t (by rcases ht with rfl | rfl <;> norm_num)
    have hdt : (liRankSplitSuffix B D.slopes D.normal t).length+1+(p+1)+(q+1)=n+1 := by
      simpa [liRankSplitSuffix,D.slopes_length] using hd
    have hi := rankEarlier _ _ (by omega) hGt hdt
    unfold EndpointSchur.bound
    rw [EndpointSchur.slot_index,show EndpointSchur.index (EndpointSchur.hol D p q) = _ from
      strictLowerIndex D p (q+1),show EndpointSchur.index (EndpointSchur.anti D p q) = _ from
      strictLowerIndex D (p+1) q,← Q.baseline_eq,hBase]
    change liRelativeIndex (liRankSplitMove H D.move t) (liRankSplitSuffix B D.slopes D.normal t)
      (p+1) (q+1) ≤ _
    rw [hi, strictTarget _ hGt.2.1 hGt.2.2.1 hsmall,hrt]
  obtain ⟨S⟩ := relativeEndpointSchur D Q (hEnd (-1) (Or.inl rfl)) (hEnd 1 (Or.inr rfl))
  have hGu := D.lowerGram_unit (p:=p) (q:=q+1) (by omega) (hAnn p (q+1) (by omega) (by omega))
  have hGv := D.lowerGram_unit (p:=p+1) (q:=q) (by omega) (hAnn (p+1) q (by omega) (by omega))
  have hUpper := (strictFullIndexBound D Q S).trans
    (Nat.add_le_add_left ((strictSchur_index D Q S hGu hGv).trans
      (hThree hMixed (strictDottedDescent D S))) _)
  rw [EndpointSchur.slot_index,show D.omega 0 = (factors (H::B)).val from
    (D.affine 0).trans (by simp)] at hUpper
  change liRelativeIndex H B (p+1) (q+1) ≤ _ at hUpper
  apply hUpper.trans
  rw [hBase,strictTarget H hB.2.1 hB.2.2.1 hsmall,D.rank_restrict]
  by_cases h0 : p+q=0
  · simp [h0]
  · have h1 : p+q=1 := by omega
    by_cases h2 : H.val.rank=2
    · simp [h1,h2,liMixedIndexTarget]
    · have hlt : H.val.rank-1≠1 := by omega
      have hn : H.val.rank≠1 := by omega
      simp [h1,hn,hlt,liMixedIndexTarget]




theorem liInteriorIndex {n p q : ℕ} (E H : matrixModel (Fin (n+1)))
    (hE : E.val.PosDef) (B : List (matrixModel (Fin (n+1)))) (hB : liRelativeGood E H B)
    (hd : B.length+1+(p+1)+(q+1)=n+1) (hsmall : p+q≤1)
    (earlier : LiRelativeLowerInduction (n+1) ((p+1)+(q+1))) :
    liRelativeIndex H B (p+1) (q+1) = finrank ℂ (quotientHR (n+1) p q (matrixForm H.val)) := by
  have hAll : ∀ r : ℕ, ∀ (A : matrixModel (Fin (n+1))) (T : List (matrixModel (Fin (n+1)))),
      A.val.rank = r → liRelativeGood E A T → T.length+1+(p+1)+(q+1)=n+1 →
      liRelativeIndex A T (p+1) (q+1) = finrank ℂ (quotientHR (n+1) p q (matrixForm A.val)) := by
    intro r
    induction r using Nat.strong_induction_on with
    | h r ih =>
      intro A T hr hT hD
      by_cases h1 : A.val.rank = 1
      · exact strictRankOne_base E A hE T hT h1 hD hsmall earlier
      · have hpos : 0 < A.val.rank := strictRank_positive A hT.2.2.1
        apply le_antisymm _ (strictRelative_reverse E A hE T hT hD hsmall)
        apply strictRankStep E A hE T hT (by omega) hD hsmall earlier
        intro C S hlt hS hLen
        exact ih C.val.rank (by omega) C S rfl hS hLen
  exact hAll H.val.rank H B rfl hB hd

end
end AnisotropicBarriers

namespace AnisotropicBarriers

noncomputable section

open HyperbolicSplit DualInertia RankOneRestriction

/-- With the identity head in dimension three, the exact strict index is one,
and the rank-lowering family also has this index at both actual endpoints. -/
theorem liInteriorIndex_witness :
    let I : matrixModel (Fin 3) := ⟨1,Matrix.isHermitian_one⟩
    liRelativeIndex I [] 1 1 = 1 ∧
    (∃ D : LiInteriorDeformation I I [], Nonempty (LiInteriorBlockDecomposition D 0 0)) ∧
    ∃ R K : matrixModel (Fin 3), ∃ a : List ℝ,
      ∀ t : ℝ, t = -1 ∨ t = 1 →
      (liRankSplitMove I R t).val.rank = 2 ∧
        liRelativeIndex (liRankSplitMove I R t) (liRankSplitSuffix [] a K t) 1 1 = 1 := by
  let I : matrixModel (Fin 3) := ⟨1,Matrix.isHermitian_one⟩
  have hp : I.val.PosDef := Matrix.PosDef.one
  have hr : I.val.rank = 3 := by
    change (1 : Matrix (Fin 3) (Fin 3) ℂ).rank = 3
    rw [Matrix.rank_one,Fintype.card_fin]
  have hne : I.val ≠ 0 := by
    intro h
    rw [h,Matrix.rank_zero] at hr
    omega
  have hB : liRelativeGood I I [] := ⟨by decide,hp.posSemidef,hne,by simp⟩
  have earlier : LiRelativeLowerInduction 3 2 := by
    intro d p q hsmall E H B hE hB hd
    have hlow : p+q<2 := by rcases hsmall with h | h <;> omega
    exact ⟨liRelativePure_annihilator E H hE B hB hd (by omega),fun hp hq => by omega⟩
  have hF : ∀ (A : matrixModel (Fin 3)), liRelativeGood I A [] → liRelativeIndex A [] 1 1 = 1 := by
    intro A ha
    exact (liInteriorIndex (p:=0) (q:=0) I A hp [] ha (by decide) (by decide) earlier).trans
      (liLowIndexTargets A ha.2.1 ha.2.2.1).1
  have hLower (U : LiRestrictionFrame 2)
      (_ : liRelativeGood (U.hermitian I) (U.hermitian I) (([] : List (matrixModel (Fin 3))).map U.hermitian)) :
      thetaAnnihilator 2 0 0 (factors ((I::[]).map U.hermitian)).val =
        thetaAnnihilator 2 0 0 (matrixForm (U.compress I.val)) := by
    simp [factors,wedgePrefix]
    rfl
  refine ⟨hF I hB,liHyperbolicBlocks I I hp [] hB (by omega) (by decide) hLower,?_⟩
  obtain ⟨R,K,a,_,_,_,_,_,ha,hm,hp',_,_⟩ := liRankSplit I I hp [] hB (by omega)
  refine ⟨R,K,a,fun t ht => ?_⟩
  have hrt : (liRankSplitMove I R t).val.rank = 2 := by
    rcases ht with rfl | rfl
    · simpa only [hr] using hm
    · simpa only [hr] using hp'
  have hnil : liRankSplitSuffix [] a K t = [] := by simp [liRankSplitSuffix]
  have hgood := ha t (by rcases ht with rfl | rfl <;> norm_num)
  rw [hnil] at hgood ⊢
  exact ⟨hrt,hF _ hgood⟩

end
end AnisotropicBarriers
