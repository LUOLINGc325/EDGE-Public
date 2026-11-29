import MatrixDiscrepancyInteriorDeformationBlockReduction
import MatrixDiscrepancyRankOfMultiplicationByASemipositiveOneFormOnPureDegreeOne
import MatrixDiscrepancyPureTypePairingAndRadical

open Matrix
open scoped ComplexOrder
namespace AnisotropicBarriers
noncomputable section

variable {n : ℕ} {E H : matrixModel (Fin (n+1))}
variable {B : List (matrixModel (Fin (n+1)))}

/-- The restricted head in Li's actual deformation is semipositive and nonzero. -/
theorem liRestrictedHead_data (D : LiInteriorDeformation E H B) :
    (D.frame.compress H.val).PosSemidef ∧ D.frame.compress H.val ≠ 0 :=
  ⟨D.good_restrict.2.1,D.good_restrict.2.2.1⟩

/-- The dimension of the scalar and both pure lower quotients of the actual
restricted head, including the precise rank-one exceptional branch. -/
theorem liRestrictedPure_dimensions (D : LiInteriorDeformation E H B) :
    Module.finrank ℂ (quotientHR n 1 0 (matrixForm (D.frame.compress H.val))) =
      (if (D.frame.compress H.val).rank = 1 then n-1 else n) ∧
    Module.finrank ℂ (quotientHR n 0 1 (matrixForm (D.frame.compress H.val))) =
      (if (D.frame.compress H.val).rank = 1 then n-1 else n) ∧
    Module.finrank ℂ (quotientHR n 0 0 (matrixForm (D.frame.compress H.val))) = 1 :=
  lowerPureRank _ (liRestrictedHead_data D).1 (liRestrictedHead_data D).2



theorem liBlock_scalar_dimension (D : LiInteriorDeformation E H B)
    (Q : LiInteriorBlockDecomposition D 0 0) :
    Module.finrank ℂ Q.tangentComplement = 1 := by
  rw [Q.dimension_eq]
  exact (liRestrictedPure_dimensions D).2.2



theorem liBlock_pure_dimensions (D : LiInteriorDeformation E H B)
    (Q₁ : LiInteriorBlockDecomposition D 1 0) (Q₂ : LiInteriorBlockDecomposition D 0 1) :
    Module.finrank ℂ Q₁.tangentComplement =
      (if (D.frame.compress H.val).rank = 1 then n-1 else n) ∧
    Module.finrank ℂ Q₂.tangentComplement =
      (if (D.frame.compress H.val).rank = 1 then n-1 else n) := by
  rw [Q₁.dimension_eq,Q₂.dimension_eq]
  exact ⟨(liRestrictedPure_dimensions D).1,(liRestrictedPure_dimensions D).2.1⟩

/-- Both genuine restricted pure pairings are positive modulo the head
annihilator, as furnished by Li's pure quotient theorem. -/
theorem liRestrictedPure_pairings (D : LiInteriorDeformation E H B)
    (hE : E.val.PosDef) {p : ℕ} (hd : B.length+1+p=n) :
    LiPurePairing n p 0 D.restricted (matrixForm (D.frame.compress H.val)) ∧
      LiPurePairing n 0 p D.restricted (matrixForm (D.frame.compress H.val)) := by
  have h := (liPure (D.frame.hermitian E) (D.frame.compress_posDef hE)).2.2
    (D.frame.hermitian H) (B.map D.frame.hermitian) D.good_restrict (by simpa using hd)
  simpa [LiInteriorDeformation.restricted, RankOneRestriction.factors, LiRestrictionFrame.hermitian] using h

/-- The two rank regimes are expressed in the original head, whose restricted
rank drops by exactly one in the actual deformation. -/
theorem liBlock_pure_rank_cases (D : LiInteriorDeformation E H B)
    (hrank : 2 ≤ H.val.rank)
    (Q₁ : LiInteriorBlockDecomposition D 1 0) (Q₂ : LiInteriorBlockDecomposition D 0 1) :
    Module.finrank ℂ Q₁.tangentComplement = (if H.val.rank = 2 then n-1 else n) ∧
    Module.finrank ℂ Q₂.tangentComplement = (if H.val.rank = 2 then n-1 else n) := by
  obtain ⟨h₁,h₂⟩ := liBlock_pure_dimensions D Q₁ Q₂
  rw [D.rank_restrict] at h₁ h₂
  by_cases h : H.val.rank = 2
  · simpa [h] using And.intro h₁ h₂
  · have hne : H.val.rank - 1 ≠ 1 := by omega
    simpa [h,hne] using And.intro h₁ h₂

 
theorem liScalarBlock_exists (hE : E.val.PosDef) (hB : liRelativeGood E H B)
    (hrank : 2 ≤ H.val.rank) (hd : B.length+1+0+0+1=n)
    (hLower : ∀ U : LiRestrictionFrame n,
      liRelativeGood (U.hermitian E) (U.hermitian H) (B.map U.hermitian) →
      thetaAnnihilator n 0 0 (RankOneRestriction.factors ((H::B).map U.hermitian)).val =
        thetaAnnihilator n 0 0 (matrixForm (U.compress H.val))) :
    ∃ (D : LiInteriorDeformation E H B) (Q : LiInteriorBlockDecomposition D 0 0),
      Module.finrank ℂ Q.tangentComplement = 1 := by
  obtain ⟨D, ⟨Q⟩⟩ := liHyperbolicBlocks E H hE B hB hrank hd hLower
  exact ⟨D,Q,liBlock_scalar_dimension D Q⟩

namespace LiInteriorDeformation

/-- The quotient in each singly present normal slot of (5.4). -/
abbrev lowerSpace (D : LiInteriorDeformation E H B) (p q : ℕ) :=
  quotientHR n p q (matrixForm (D.frame.compress H.val))

abbrev lowerIndexType (D : LiInteriorDeformation E H B) (p q : ℕ) :=
  Fin (Module.finrank ℂ (D.lowerSpace p q))

/-- The Hermitian pairing on the true quotient by the restricted head. -/
def lowerPair (D : LiInteriorDeformation E H B) (p q : ℕ) :
    D.lowerSpace p q →ₗ[ℂ] D.lowerSpace p q →ₗ⋆[ℂ] ℂ :=
  quotientSignedPair _ _ (formConj_matrixForm_hermitian (D.frame.hermitian H))
    (RankOneRestriction.factors_real (B.map D.frame.hermitian))

theorem restricted_eq_head_mul (D : LiInteriorDeformation E H B) :
    D.restricted = matrixForm (D.frame.compress H.val) *
      (RankOneRestriction.factors (B.map D.frame.hermitian)).val := rfl

theorem lowerPair_mk (D : LiInteriorDeformation E H B) {p q : ℕ}
    (x y : forms n p q) :
    D.lowerPair p q (Submodule.Quotient.mk x) (Submodule.Quotient.mk y) =
      liHRRaw n p q D.restricted x.val y.val :=
  quotientSignedPair_eq_liHRRaw _ _ (RankOneRestriction.factors (B.map D.frame.hermitian)).property x y

def lowerBasis (D : LiInteriorDeformation E H B) (p q : ℕ) :
    Module.Basis (D.lowerIndexType p q) ℂ (D.lowerSpace p q) := by
  letI : Module.Finite ℂ (FormAlgebra n) := Module.Finite.of_basis (exteriorFormBasis n)
  exact Module.finBasis ℂ _

/-- Coordinates are shared by the Gram matrix, its inverse, and the dotted functionals. -/
def lowerCoordinates (D : LiInteriorDeformation E H B) (p q : ℕ) :
    EuclideanSpace ℂ (D.lowerIndexType p q) ≃ₗ[ℂ] D.lowerSpace p q :=
  (WithLp.linearEquiv 2 ℂ _).trans (D.lowerBasis p q).equivFun.symm



def lowerGram (D : LiInteriorDeformation E H B) (p q : ℕ) :
    matrixModel (D.lowerIndexType p q) :=
  ⟨LinearMap.toMatrix₂ (D.lowerBasis p q) (D.lowerBasis p q) (D.lowerPair p q).flip,
    (LinearMap.isSymm_iff_isHermitian_toMatrix _).mp (quotientSignedPair_isSymm _ _)⟩

theorem lowerGram_dot (D : LiInteriorDeformation E H B) (p q : ℕ)
    (x y : EuclideanSpace ℂ (D.lowerIndexType p q)) :
    star (WithLp.ofLp y) ⬝ᵥ (D.lowerGram p q).val *ᵥ WithLp.ofLp x =
      D.lowerPair p q (D.lowerCoordinates p q x) (D.lowerCoordinates p q y) :=
  star_dotProduct_toMatrix₂_mulVec (B:=(D.lowerPair p q).flip)
    (D.lowerBasis p q) (WithLp.ofLp y) (WithLp.ofLp x)

theorem lowerGram_pair (D : LiInteriorDeformation E H B) (p q : ℕ)
    (x y : EuclideanSpace ℂ (D.lowerIndexType p q)) :
    inner ℂ y ((D.lowerGram p q).val.toEuclideanLin x) =
      D.lowerPair p q (D.lowerCoordinates p q x) (D.lowerCoordinates p q y) := by
  rw [EuclideanSpace.inner_eq_star_dotProduct,dotProduct_comm]
  exact D.lowerGram_dot p q x y

theorem lowerGram_mk (D : LiInteriorDeformation E H B) {p q : ℕ} (x y : forms n p q) :
    let e := D.lowerCoordinates p q
    inner ℂ (e.symm (Submodule.Quotient.mk y))
      ((D.lowerGram p q).val.toEuclideanLin (e.symm (Submodule.Quotient.mk x))) =
      liHRRaw n p q D.restricted x.val y.val := by
  dsimp only
  rw [lowerGram_pair,LinearEquiv.apply_symm_apply,LinearEquiv.apply_symm_apply,lowerPair_mk]

 
def lowerNegativeIndex (D : LiInteriorDeformation E H B) (p q : ℕ) : ℕ :=
  DualInertia.idx (Matrix.isSymmetric_toEuclideanLin_iff.mpr (D.lowerGram p q).property) (-1)

theorem lowerGram_posDef_of_pure (D : LiInteriorDeformation E H B) {p q : ℕ}
    (h : LiPurePairing n p q D.restricted (matrixForm (D.frame.compress H.val))) :
    (D.lowerGram p q).val.PosDef := by
  rw [Matrix.posDef_iff_dotProduct_mulVec]
  refine ⟨(D.lowerGram p q).property, fun v hv => ?_⟩
  apply RCLike.pos_iff.mpr
  refine ⟨?_,(D.lowerGram p q).property.im_star_dotProduct_mulVec_self v⟩
  let x : EuclideanSpace ℂ (D.lowerIndexType p q) := WithLp.toLp 2 v
  have hx : x ≠ 0 := fun hzero => hv (congrArg WithLp.ofLp hzero)
  have hx' := (D.lowerCoordinates p q).map_ne_zero_iff.mpr hx
  have hp := h.quotient_positive (RankOneRestriction.factors (B.map D.frame.hermitian))
    (formConj_matrixForm_hermitian (D.frame.hermitian H))
    (RankOneRestriction.factors_real (B.map D.frame.hermitian)) _ hx'
  change 0 < (D.lowerPair p q (D.lowerCoordinates p q x) (D.lowerCoordinates p q x)).re at hp
  rw [← D.lowerGram_dot p q x x] at hp
  exact hp

theorem lowerNegativeIndex_zero (D : LiInteriorDeformation E H B) {p q : ℕ}
    (hp : (D.lowerGram p q).val.PosDef) : D.lowerNegativeIndex p q = 0 := by
  let G := D.lowerGram p q
  let hs := Matrix.isSymmetric_toEuclideanLin_iff.mpr G.property
  have hz : DualInertia.espace hs (DualInertia.sel hs (-1)) = ⊥ := by
    apply eq_bot_iff.mpr
    intro x hx
    apply (Submodule.mem_bot ℂ).mpr
    by_contra hn
    have hn' : WithLp.ofLp x ≠ 0 := fun he => hn (congrArg (WithLp.toLp 2) he)
    have hneg := DualInertia.strict hs (-1) hx hn
    have hpos := (RCLike.pos_iff.mp ((Matrix.posDef_iff_dotProduct_mulVec.mp hp).2 hn')).1
    have he : inner ℂ x (G.val.toEuclideanLin x) = star (WithLp.ofLp x) ⬝ᵥ G.val *ᵥ WithLp.ofLp x := by
      rw [EuclideanSpace.inner_eq_star_dotProduct,dotProduct_comm]
      rfl
    change 0 < -1 * (inner ℂ x (G.val.toEuclideanLin x)).re at hneg
    rw [he] at hneg
    change 0 < (star (WithLp.ofLp x) ⬝ᵥ G.val *ᵥ WithLp.ofLp x).re at hpos
    linarith
  change (DualInertia.sel hs (-1)).ncard = 0
  rw [← DualInertia.dimspace hs,hz,finrank_bot]

/-- At complementary degree the smaller annihilator identity makes the actual
quotient matrix invertible, including indefinite mixed blocks. -/
theorem lowerGram_unit (D : LiInteriorDeformation E H B) {p q : ℕ}
    (hd : B.length+1+p+q=n) (hAnn : thetaAnnihilator n p q D.restricted =
      thetaAnnihilator n p q (matrixForm (D.frame.compress H.val))) :
    IsUnit (D.lowerGram p q).val.det := by
  let e := D.lowerCoordinates p q
  have hF : D.restricted ∈ forms n (B.length+1) (B.length+1) := by
    simpa only [LiInteriorDeformation.restricted,List.length_map,List.length_cons] using
      (RankOneRestriction.factors ((H::B).map D.frame.hermitian)).property
  have hker (z : D.lowerSpace p q)
      (hz : ∀ y : forms n p q, D.lowerPair p q z (Submodule.Quotient.mk y) = 0) : z = 0 := by
    induction z using Submodule.Quotient.induction_on with
    | _ x =>
      apply (Submodule.Quotient.mk_eq_zero _).mpr
      rw [← hAnn,thetaAnnihilator_iff_topTests D.restricted hF x,
        show n-(B.length+1+p)=q by omega,show n-(B.length+1+q)=p by omega]
      intro v hv
      let y : forms n p q := ⟨formConj n v,formConj_mem_forms hv⟩
      have hzero := hz y
      rw [D.lowerPair_mk,liHRRaw,show formConj n y.val = v from formConj_involutive n v] at hzero
      have hsign : liHRSign p q ≠ 0 := by
        unfold liHRSign
        exact mul_ne_zero (zpow_ne_zero _ Complex.I_ne_zero) (pow_ne_zero _ (by norm_num))
      exact (mul_eq_zero.mp hzero).resolve_left hsign
  apply (Matrix.isUnit_iff_isUnit_det _).mp
  apply Matrix.mulVec_injective_iff_isUnit.mp
  intro a b hab
  apply sub_eq_zero.mp
  let x : EuclideanSpace ℂ (D.lowerIndexType p q) := WithLp.toLp 2 (a-b)
  have hmul : (D.lowerGram p q).val *ᵥ WithLp.ofLp x = 0 := by
    change (D.lowerGram p q).val *ᵥ (a-b) = 0
    rw [Matrix.mulVec_sub,hab,sub_self]
  have hx : e x = 0 := by
    apply hker
    intro y
    have h := D.lowerGram_dot p q x (e.symm (Submodule.Quotient.mk y))
    change _ = D.lowerPair p q (e x) (e (e.symm _)) at h
    simpa only [LinearEquiv.apply_symm_apply,hmul,dotProduct_zero] using h.symm
  exact congrArg WithLp.ofLp (e.map_eq_zero_iff.mp hx)

/-- Positive definiteness and zero negative indices of both genuine pure blocks. -/
theorem lowerPureIndices (D : LiInteriorDeformation E H B) (hE : E.val.PosDef) {k : ℕ}
    (hd : B.length+1+k=n) :
    (D.lowerGram k 0).val.PosDef ∧ (D.lowerGram 0 k).val.PosDef ∧
      D.lowerNegativeIndex k 0 = 0 ∧ D.lowerNegativeIndex 0 k = 0 := by
  obtain ⟨h₁,h₂⟩ := liRestrictedPure_pairings D hE hd
  have h₁' := D.lowerGram_posDef_of_pure h₁
  have h₂' := D.lowerGram_posDef_of_pure h₂
  exact ⟨h₁',h₂',D.lowerNegativeIndex_zero h₁',D.lowerNegativeIndex_zero h₂'⟩

end LiInteriorDeformation

namespace LiInteriorBlockDecomposition

variable {D : LiInteriorDeformation E H B} {p q : ℕ}

/-- The three spectral contributions on the left side of Li (5.5), in the
order of the hyperbolic planes and the two diagonal blocks of (5.4). -/
def baseline (Q : LiInteriorBlockDecomposition D p q) : ℕ :=
  DualInertia.idx (Matrix.isSymmetric_toEuclideanLin_iff.mpr
    (HyperbolicSplit.standardMatrix (Fin (Module.finrank ℂ Q.tangentComplement))).property) (-1) +
    D.lowerNegativeIndex p (q+1) + D.lowerNegativeIndex (p+1) q

theorem baseline_eq (Q : LiInteriorBlockDecomposition D p q) :
    Q.baseline = Module.finrank ℂ Q.tangentComplement +
      D.lowerNegativeIndex p (q+1) + D.lowerNegativeIndex (p+1) q := by
  unfold baseline
  rw [Q.index_eq]

/-- Pulling each Gram matrix back to exterior representatives recovers the two
diagonal blocks of the deformed residual form for every real parameter. -/
theorem lowerGram_blocks (Q : LiInteriorBlockDecomposition D p q) (t : ℝ) :
    (∀ x y : forms n p (q+1),
      let e := D.lowerCoordinates p (q+1)
      inner ℂ (e.symm (Submodule.Quotient.mk y)) ((D.lowerGram p (q+1)).val.toEuclideanLin
        (e.symm (Submodule.Quotient.mk x))) = liInteriorResidualPair D t (0,x,0) (0,y,0)) ∧
    (∀ x y : forms n (p+1) q,
      let e := D.lowerCoordinates (p+1) q
      inner ℂ (e.symm (Submodule.Quotient.mk y)) ((D.lowerGram (p+1) q).val.toEuclideanLin
        (e.symm (Submodule.Quotient.mk x))) = liInteriorResidualPair D t (0,0,x) (0,0,y)) :=
  ⟨fun x y => (D.lowerGram_mk x y).trans ((Q.blocks t).2.1 x y).symm,
    fun x y => (D.lowerGram_mk x y).trans ((Q.blocks t).2.2.1 x y).symm⟩

end LiInteriorBlockDecomposition

/-- In (2,1) and (1,2) the alternating rank has just its first term,
the corresponding pure degree-one quotient dimension for a nonzero head of rank r. -/
def liMixedIndexTarget (d r : ℕ) : ℕ := if r=1 then d-1 else d

theorem liLowIndexTargets {d : ℕ} (A : matrixModel (Fin d)) (hp : A.val.PosSemidef)
    (hn : A.val ≠ 0) :
    Module.finrank ℂ (quotientHR d 0 0 (matrixForm A.val)) = 1 ∧
    Module.finrank ℂ (quotientHR d 1 0 (matrixForm A.val)) = liMixedIndexTarget d A.val.rank ∧
    Module.finrank ℂ (quotientHR d 0 1 (matrixForm A.val)) = liMixedIndexTarget d A.val.rank :=
  let h := lowerPureRank A.val hp hn
  ⟨h.2.2,h.1,h.2.1⟩

private theorem liRankIncrement (n r : ℕ) (hn : 0 < n) :
    (if r=1 then n-1 else n) + 1 = liMixedIndexTarget (n+1) r := by
  by_cases hr : r=1
  · simp only [hr,ite_true,liMixedIndexTarget,Nat.add_sub_cancel]
    omega
  · simp [hr,liMixedIndexTarget]

/-- Li (5.5) in all three mixed bidegrees of total weight at most three.
The only index supplied by induction is that of the actual smaller (1,1)
quotient on the hyperplane. The restricted and endpoint ranks are h−1. -/
theorem liIndexRanks (D : LiInteriorDeformation E H B) (hE : E.val.PosDef) :
    (B.length+1+1=n → ∀ Q : LiInteriorBlockDecomposition D 0 0,
      D.lowerNegativeIndex 0 1 = 0 ∧ D.lowerNegativeIndex 1 0 = 0 ∧ Q.baseline = 1) ∧
    (B.length+1+2=n → D.lowerNegativeIndex 1 1 = 1 →
      (∀ Q : LiInteriorBlockDecomposition D 1 0, D.lowerNegativeIndex 2 0 = 0 ∧
        Q.baseline = liMixedIndexTarget (n+1) (H.val.rank-1)) ∧
      (∀ Q : LiInteriorBlockDecomposition D 0 1, D.lowerNegativeIndex 0 2 = 0 ∧
        Q.baseline = liMixedIndexTarget (n+1) (H.val.rank-1))) := by
  constructor
  · intro hd Q
    obtain ⟨_,_,hhol,hanti⟩ := D.lowerPureIndices hE hd
    exact ⟨hanti,hhol,by rw [Q.baseline_eq,liBlock_scalar_dimension D Q,hanti,hhol]⟩
  · intro hd hmixed
    obtain ⟨_,_,hhol,hanti⟩ := D.lowerPureIndices hE hd
    have hj := liRestrictedPure_dimensions D
    have hind := liRankIncrement n (D.frame.compress H.val).rank (by omega)
    rw [D.rank_restrict] at hind hj
    constructor
    · intro Q
      refine ⟨hhol,?_⟩
      rw [Q.baseline_eq,Q.dimension_eq,hj.1,hmixed,hhol,Nat.add_zero]
      exact hind
    · intro Q
      refine ⟨hanti,?_⟩
      rw [Q.baseline_eq,Q.dimension_eq,hj.2.1,hanti,hmixed,Nat.add_zero]
      exact hind





theorem liIndexRanks_exists {p q : ℕ} (hE : E.val.PosDef) (hB : liRelativeGood E H B)
    (hr : 2 ≤ H.val.rank) (hd : B.length+1+p+q+1=n) (hsmall : p+q ≤ 1)
    (hLower : ∀ U : LiRestrictionFrame n,
      liRelativeGood (U.hermitian E) (U.hermitian H) (B.map U.hermitian) →
      thetaAnnihilator n p q (RankOneRestriction.factors ((H::B).map U.hermitian)).val =
        thetaAnnihilator n p q (matrixForm (U.compress H.val))) :
    ∃ (D : LiInteriorDeformation E H B) (Q : LiInteriorBlockDecomposition D p q),
      (p+q=1 → D.lowerNegativeIndex 1 1=1) →
      Q.baseline = if p+q=0 then 1 else liMixedIndexTarget (n+1) (H.val.rank-1) := by
  obtain ⟨D,⟨Q⟩⟩ := liHyperbolicBlocks E H hE B hB hr hd hLower
  refine ⟨D,Q,fun hmix => ?_⟩
  have small : (p=0 ∧ q=0) ∨ (p=1 ∧ q=0) ∨ (p=0 ∧ q=1) := by omega
  rcases small with ⟨rfl,rfl⟩ | ⟨rfl,rfl⟩ | ⟨rfl,rfl⟩
  · exact ((liIndexRanks D hE).1 (by omega) Q).2.2
  · exact (((liIndexRanks D hE).2 (by omega) (hmix rfl)).1 Q).2
  · exact (((liIndexRanks D hE).2 (by omega) (hmix rfl)).2 Q).2

/-- At either rank-drop endpoint the baseline equals the endpoint's actual
lower-quotient dimension, the alternating rank in these bidegrees. -/
theorem liEndpointIndexRanks (D : LiInteriorDeformation E H B) (hE : E.val.PosDef)
    (t : ℝ) (ht : t = -1 ∨ t = 1) :
    let A := liRankSplitMove H D.move t
    (B.length+1+1=n → ∀ Q : LiInteriorBlockDecomposition D 0 0,
      Q.baseline = Module.finrank ℂ (quotientHR (n+1) 0 0 (matrixForm A.val))) ∧
    (B.length+1+2=n → D.lowerNegativeIndex 1 1 = 1 →
      (∀ Q : LiInteriorBlockDecomposition D 1 0,
        Q.baseline = Module.finrank ℂ (quotientHR (n+1) 1 0 (matrixForm A.val))) ∧
      (∀ Q : LiInteriorBlockDecomposition D 0 1,
        Q.baseline = Module.finrank ℂ (quotientHR (n+1) 0 1 (matrixForm A.val)))) := by
  let A := liRankSplitMove H D.move t
  have hI : t ∈ Set.Icc (-1 : ℝ) 1 := by rcases ht with rfl | rfl <;> norm_num
  have hR : A.val.rank = H.val.rank-1 := by
    rcases ht with rfl | rfl
    · exact D.rank_left
    · exact D.rank_right
  have hg := D.good t hI
  obtain ⟨hc,hh,ha⟩ := liLowIndexTargets A hg.2.1 hg.2.2.1
  rw [hR] at hh ha
  constructor
  · intro hd Q
    exact ((liIndexRanks D hE).1 hd Q).2.2.trans hc.symm
  · intro hd hmix
    obtain ⟨h₁,h₂⟩ := (liIndexRanks D hE).2 hd hmix
    exact ⟨fun Q => (h₁ Q).2.trans hh.symm,fun Q => (h₂ Q).2.trans ha.symm⟩

/-- The identity head in dimension three realizes the first baseline with
both pure quotient Gram matrices positive and precisely one hyperbolic plane. -/
theorem liIndexRanks_witness :
    let I : matrixModel (Fin 3) := ⟨1,Matrix.isHermitian_one⟩
    ∃ (D : LiInteriorDeformation I I []) (Q : LiInteriorBlockDecomposition D 0 0),
      (D.frame.compress I.val).rank = 2 ∧ (D.lowerGram 1 0).val.PosDef ∧
      (D.lowerGram 0 1).val.PosDef ∧ Q.baseline = 1 := by
  let I : matrixModel (Fin 3) := ⟨1,Matrix.isHermitian_one⟩
  obtain ⟨D,⟨Q⟩,hr⟩ := liHyperbolicBlocks_witness
  have hE : I.val.PosDef := Matrix.PosDef.one
  obtain ⟨h₁,h₂,_⟩ := D.lowerPureIndices hE (k:=1) (by decide)
  exact ⟨D,Q,hr,h₁,h₂,((liIndexRanks D hE).1 (by decide) Q).2.2⟩

/-- The other restricted rank regime occurs for the actual diagonal head
diag(1,1,0), whose restriction in the rank deformation has rank one. -/
theorem liIndexRanks_rank_one_restriction :
    ∃ (E H : matrixModel (Fin 3)) (D : LiInteriorDeformation E H [])
      (Q : LiInteriorBlockDecomposition D 0 0),
      E.val.PosDef ∧ H.val.rank=2 ∧ (D.frame.compress H.val).rank=1 ∧ Q.baseline=1 := by
  classical
  let E : matrixModel (Fin 3) := ⟨1,Matrix.isHermitian_one⟩
  have hE : E.val.PosDef := Matrix.PosDef.one
  let f (i : Fin 3) : ℂ := if i=2 then 0 else 1
  have hps : (Matrix.diagonal f).PosSemidef := Matrix.PosSemidef.diagonal
    (fun i => by by_cases hi : i=2 <;> simp [f,hi])
  let H : matrixModel (Fin 3) := ⟨Matrix.diagonal f,hps.isHermitian⟩
  have hR : H.val.rank=2 := by
    change (Matrix.diagonal f).rank=2
    rw [Matrix.rank_diagonal,Fintype.card_subtype]
    have hs : Finset.univ.filter (fun i => f i ≠ 0) = {0,1} := by
      ext i
      fin_cases i <;> norm_num [f]
    rw [hs]
    decide
  have hg : liRelativeGood E H [] := by
    refine ⟨by decide,hps,?_,by simp⟩
    intro h
    rw [h,Matrix.rank_zero] at hR
    omega
  have hlo (U : LiRestrictionFrame 2) :
      thetaAnnihilator 2 0 0 (RankOneRestriction.factors ([H].map U.hermitian)).val =
        thetaAnnihilator 2 0 0 (matrixForm (U.compress H.val)) := by
    simp [RankOneRestriction.factors,wedgePrefix]
    rfl
  obtain ⟨D,⟨Q⟩⟩ := liHyperbolicBlocks (p:=0) (q:=0) E H hE [] hg hR.ge (by decide)
    (fun U _ => hlo U)
  exact ⟨E,H,D,Q,hE,hR,by rw [D.rank_restrict,hR],((liIndexRanks D hE).1 (by decide) Q).2.2⟩

end
end AnisotropicBarriers
