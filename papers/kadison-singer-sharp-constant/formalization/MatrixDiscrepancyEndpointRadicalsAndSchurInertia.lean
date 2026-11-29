import MatrixDiscrepancyInteriorDeformationBlockReduction
import MatrixDiscrepancyInertiaAfterDualAnnihilatorRestriction

open Module Matrix Submodule
open scoped InnerProductSpace ComplexOrder

namespace AnisotropicBarriers
noncomputable section

variable {n p q : ℕ} {E H : matrixModel (Fin (n+1))}
variable {B : List (matrixModel (Fin (n+1)))}

/-- The retained affine entries are the averages of their endpoint values. -/
theorem endpointResidual_midpoint (D : LiInteriorDeformation E H B)
    (x y : LiInteriorResidualSlots n p q D.restricted) :
    (2 : ℂ) * liInteriorResidualPair D 0 x y =
      liInteriorResidualPair D (-1) x y + liInteriorResidualPair D 1 x y := by
  simp only [liInteriorResidualPair_apply]
  rw [liInteriorPair_affine D (-1), liInteriorPair_affine D 1]
  simp only [Complex.ofReal_neg, Complex.ofReal_one, neg_mul, one_mul]
  ring

/-- Any retained coupling vanishing at both endpoints vanishes for every real t. -/
theorem endpointResidual_vanish_all (D : LiInteriorDeformation E H B)
    (x y : LiInteriorResidualSlots n p q D.restricted)
    (hminus : liInteriorResidualPair D (-1) x y = 0)
    (hplus : liInteriorResidualPair D 1 x y = 0) (t : ℝ) :
    liInteriorResidualPair D t x y = 0 := by
  have hm := liInteriorPair_affine D (-1) (liInteriorRetained x) (liInteriorRetained y)
  have hp := liInteriorPair_affine D 1 (liInteriorRetained x) (liInteriorRetained y)
  have ht := liInteriorPair_affine D t (liInteriorRetained x) (liInteriorRetained y)
  change liInteriorPair D (-1) (liInteriorRetained x) (liInteriorRetained y) = 0 at hminus
  change liInteriorPair D 1 (liInteriorRetained x) (liInteriorRetained y) = 0 at hplus
  change liInteriorPair D t (liInteriorRetained x) (liInteriorRetained y) = 0
  simp only [Complex.ofReal_neg, Complex.ofReal_one, one_mul, neg_mul] at hm hp
  linear_combination ht - ((1-(t:ℂ))/2) * (hm-hminus) - ((1+(t:ℂ))/2) * (hp-hplus)

/-- An isotropic vector of a nondegenerate block need not lie in its radical. -/
theorem endpoint_isotropic_not_radical :
    let D := InertiaSchurWitness.testD
    let v := InertiaSchurWitness.testv
    IsUnit D.val.det ∧ v ≠ 0 ∧ matrixQuadratic D.val v = 0 ∧
      D.val *ᵥ WithLp.ofLp v ≠ 0 := by
  dsimp only
  refine ⟨InertiaSchurWitness.testunit, InertiaSchurWitness.testv_ne,
    InertiaSchurWitness.testiso, ?_⟩
  intro h
  have h0 := congrFun h 0
  norm_num [InertiaSchurWitness.testD, InertiaSchurWitness.testv,
    Matrix.mulVec, dotProduct, Fin.sum_univ_two] at h0

end
end AnisotropicBarriers

namespace AnisotropicBarriers
namespace EndpointSchur
open HyperbolicSplit
noncomputable section
variable {V U W : Type*} [AddCommGroup V] [Module ℂ V] [AddCommGroup U] [Module ℂ U]
  [AddCommGroup W] [Module ℂ W]

def pull (F : Form V) (f : U →ₗ[ℂ] V) : Form U := ((F.comp f).flip.comp f).flip

def negDims (F : Form V) : Set ℕ := {k | ∃ N : Submodule ℂ V, finrank ℂ N = k ∧
  ∀ x : N, x ≠ 0 → (F x x).re < 0}

/-- Negative inertia, the maximal complex dimension of a strictly negative subspace. -/
def index (F : Form V) : ℕ := sSup (negDims F)

private theorem bounded [FiniteDimensional ℂ V] (F : Form V) : BddAbove (negDims F) := by
  refine ⟨finrank ℂ V, ?_⟩
  rintro _ ⟨N,rfl,-⟩
  exact N.finrank_le

private theorem attaining [FiniteDimensional ℂ V] (F : Form V) : index F ∈ negDims F := by
  apply Nat.sSup_mem _ (bounded F)
  refine ⟨0,⊥,by simp,?_⟩
  exact fun _ hx => (hx (Subsingleton.elim _ _)).elim

private theorem le_index [FiniteDimensional ℂ V] (F : Form V) (f : U →ₗ[ℂ] V)
    (hn : ∀ x ≠ 0, (F (f x) (f x)).re < 0) : finrank ℂ U ≤ index F := by
  have hi : Function.Injective f := by
    apply LinearMap.ker_eq_bot.mp
    apply LinearMap.ker_eq_bot'.mpr
    intro x hx
    by_contra h
    simpa [hx] using hn x h
  apply le_csSup (bounded F)
  refine ⟨_,(LinearEquiv.ofInjective f hi).finrank_eq.symm,?_⟩
  rintro ⟨_,x,rfl⟩ hx
  apply hn
  rintro rfl
  apply hx
  exact Subtype.ext (map_zero _)

/-- Orthogonal negative dimensions add under any form-preserving linear map. -/
theorem index_add_le [FiniteDimensional ℂ V] [FiniteDimensional ℂ U] [FiniteDimensional ℂ W]
    (F : Form V) (G : Form U) (H : Form W) (f : U × W →ₗ[ℂ] V)
    (hf : ∀ u w, F (f (u,w)) (f (u,w)) = G u u + H w w) :
    index G + index H ≤ index F := by
  obtain ⟨N,hd,hN⟩ := attaining G
  obtain ⟨M,he,hM⟩ := attaining H
  rw [← hd,← he,← Module.finrank_prod]
  apply le_index F (f.comp (N.subtype.prodMap M.subtype))
  rintro ⟨u,w⟩ h
  change (F (f ((u : U),(w : W))) (f (u,w))).re < 0
  rw [hf,Complex.add_re]
  by_cases h₁ : u = 0
  · have h₂ : w ≠ 0 := by rintro rfl; exact h (by simp [h₁])
    simpa [h₁] using hM w h₂
  · have h₂ : (H (w : W) (w : W)).re ≤ 0 := by
      by_cases hz : w = 0
      · simp [hz]
      · exact (hM w hz).le
    exact add_neg_of_neg_of_nonpos (hN u h₁) h₂

/-- Quotient representatives and different coordinate bases have the same negative index. -/
theorem index_of_surjective [FiniteDimensional ℂ U] [FiniteDimensional ℂ V]
    (F : Form V) (G : Form U) (f : U →ₗ[ℂ] V) (hf : Function.Surjective f)
    (h : ∀ x, G x x = F (f x) (f x)) : index G = index F := by
  obtain ⟨s,hs⟩ := f.exists_rightInverse_of_surjective (LinearMap.range_eq_top.mpr hf)
  refine le_antisymm ?_ ?_
  · obtain ⟨N,hn,hN⟩ := attaining G
    rw [←hn]
    exact le_index F (f.comp N.subtype) (fun x hx => (congrArg Complex.re (h x)).symm ▸ hN x hx)
  · obtain ⟨N,hn,hN⟩ := attaining F
    rw [←hn]
    apply le_index G (s.comp N.subtype)
    intro x hx
    change (G (s (x : V)) (s (x : V))).re < 0
    rw [h,show f (s (x : V)) = x from LinearMap.congr_fun hs (x : V)]
    exact hN x hx



theorem index_eq_spectral [FiniteDimensional ℂ V] {H : Type*} [NormedAddCommGroup H]
    [InnerProductSpace ℂ H] [FiniteDimensional ℂ H] (F : Form V) (e : V ≃ₗ[ℂ] H)
    {T : H →ₗ[ℂ] H} (hT : T.IsSymmetric)
    (hq : ∀ x, (F x x).re = DualInertia.qr T (e x)) :
    index F = DualInertia.idx hT (-1) := by
  let N := DualInertia.espace hT (DualInertia.sel hT (-1))
  let Q := DualInertia.espace hT (DualInertia.sel hT (-1))ᶜ
  refine le_antisymm ?_ ?_
  · obtain ⟨S,hd,hS⟩ := attaining F
    have hdis : Disjoint (S.map e.toLinearMap) Q := by
      apply Submodule.disjoint_def.mpr
      rintro _ ⟨x,hx,rfl⟩ hc
      by_contra hn
      have hx0 : (⟨x,hx⟩ : S) ≠ 0 := by
        intro hz
        exact hn (by simp [show x = 0 from congrArg Subtype.val hz])
      have h₁ := hS ⟨x,hx⟩ hx0
      have h₂ := DualInertia.weak hT (-1) hc
      change -1 * DualInertia.qr T (e x) ≤ 0 at h₂
      change (F x x).re < 0 at h₁
      linarith [hq x]
    have hdim := Submodule.finrank_add_finrank_le_of_disjoint hdis
    have hspace := DualInertia.dimsplit hT (-1)
    rw [LinearEquiv.finrank_map_eq,hd] at hdim
    change DualInertia.idx hT (-1) + finrank ℂ Q = finrank ℂ H at hspace
    omega
  · have hd : finrank ℂ N = DualInertia.idx hT (-1) := DualInertia.dimspace hT _
    rw [←hd]
    apply le_index F (e.symm.toLinearMap.comp N.subtype)
    intro x hx
    have hn := DualInertia.strict hT (-1) x.property (by simpa using hx)
    change (F (e.symm x) (e.symm x)).re < 0
    rw [hq,e.apply_symm_apply]
    simpa [DualInertia.qr] using hn

private theorem nonneg_of_index_zero [FiniteDimensional ℂ V] (F : Form V) (h : index F = 0)
    (x : V) : 0 ≤ (F x x).re := by
  by_contra! hn
  let f : ℂ →ₗ[ℂ] V := (LinearMap.id : ℂ →ₗ[ℂ] ℂ).smulRight x
  have bound := le_index F f (fun c hc => by
    change (F (c • x) (c • x)).re < 0
    rw [F.map_smul, LinearMap.smul_apply, LinearMap.map_smulₛₗ, smul_eq_mul, smul_eq_mul,
      ← mul_assoc, Complex.mul_conj]
    simpa [Complex.mul_re] using mul_neg_of_pos_of_neg (Complex.normSq_pos.mpr hc) hn)
  simp [h] at bound

theorem psd_of_index_zero [FiniteDimensional ℂ V] (F : Form V)
    (hh : ∀ x y, star (F x y) = F y x) (h : index F = 0) : F.flip.IsPosSemidef := by
  refine ⟨⟨fun x y => hh y x⟩,⟨fun x => ?_⟩⟩
  apply RCLike.nonneg_iff.mpr
  exact ⟨nonneg_of_index_zero F h x, (Complex.conj_eq_iff_im.mp (hh x x))⟩

theorem null_orthogonal [FiniteDimensional ℂ V] {F : Form V} (h : F.flip.IsPosSemidef)
    {r : V} (hr : F r r = 0) (a : V) : F r a = 0 := by
  let b := Module.finBasis ℂ V
  have hM := (F.flip.isPosSemidef_iff_posSemidef_toMatrix b).mp h
  have hzero := (hM.dotProduct_mulVec_zero_iff).mp ((apply_eq_star_dotProduct_toMatrix₂_mulVec b r r).symm.trans hr)
  change F.flip a r = 0
  rw [apply_eq_star_dotProduct_toMatrix₂_mulVec b, hzero, dotProduct_zero]

 
theorem spectral_le_index [FiniteDimensional ℂ V] {ι : Type*} [Fintype ι] [DecidableEq ι]
    (F : Form V) (b : Basis ι ℂ V) (M : matrixModel ι)
    (hm : ∀ i j, F (b j) (b i) = M.val i j) :
    DualInertia.idx (Matrix.isSymmetric_toEuclideanLin_iff.mpr M.property) (-1) ≤ index F := by
  let hM := Matrix.isSymmetric_toEuclideanLin_iff.mpr M.property
  let N := DualInertia.espace hM (DualInertia.sel hM (-1))
  let e : EuclideanSpace ℂ ι ≃ₗ[ℂ] V := (WithLp.linearEquiv 2 ℂ _).trans b.equivFun.symm
  have hmat : LinearMap.toMatrix₂ b b F.flip = M.val :=
    Matrix.ext (fun i j => (LinearMap.toMatrix₂_apply b b F.flip i j).trans (hm i j))
  have hd : finrank ℂ N = DualInertia.idx hM (-1) := DualInertia.dimspace hM _
  rw [←hd]
  apply le_index F (e.toLinearMap.comp N.subtype)
  intro x hx
  have hs := DualInertia.strict hM (-1) x.property (by simpa using hx)
  have he := star_dotProduct_toMatrix₂_mulVec (B := F.flip) b (WithLp.ofLp (x : EuclideanSpace ℂ ι))
      (WithLp.ofLp (x : EuclideanSpace ℂ ι))
  rw [hmat] at he
  change (F (e x) (e x)).re < 0
  change star (WithLp.ofLp (x : EuclideanSpace ℂ ι)) ⬝ᵥ M.val *ᵥ WithLp.ofLp (x : EuclideanSpace ℂ ι) = F (e x) (e x) at he
  rw [←he]
  rw [EuclideanSpace.inner_eq_star_dotProduct] at hs
  rw [dotProduct_comm]
  simpa using hs

section Elimination
variable {A W : Type*} [AddCommGroup A] [Module ℂ A] [AddCommGroup W] [Module ℂ W]

abbrev Herm {X : Type*} [AddCommGroup X] [Module ℂ X] (F : Form X) :=
  ∀ x y, star (F x y) = F y x

private theorem ker_left (G : Form W) (k : G.ker) (w : W) : G k w = 0 :=
  LinearMap.congr_fun k.property w

private theorem ker_right (G : Form W) (hh : Herm G) (w : W) (k : G.ker) : G w k = 0 := by
  rw [←hh,ker_left,star_zero]

structure Pivot (G : Form W) where
  space : Submodule ℂ W
  compl : IsCompl space G.ker
  duality : space ≃ₗ⋆[ℂ] Dual ℂ space
  eval : ∀ u v, duality u v = G v u

theorem pivot_exists [FiniteDimensional ℂ W] (G : Form W) (hh : Herm G) : Nonempty (Pivot G) := by
  obtain ⟨L,hL⟩ := Submodule.exists_isCompl G.ker
  have h₁ : HyperbolicSplit.residual G.flip = G.ker := by
    ext w
    rw [HyperbolicSplit.residual_iff, LinearMap.mem_ker, LinearMap.ext_iff]
    rfl
  have h₂ : G.flip.ker = G.ker := by
    ext w
    simp only [LinearMap.mem_ker, LinearMap.ext_iff, LinearMap.flip_apply, LinearMap.zero_apply]
    exact ⟨fun h v => by rw [←hh,h,star_zero], fun h v => by rw [←hh,h,star_zero]⟩
  obtain ⟨g,hg⟩ := HyperbolicSplit.perfect G.flip (L:=L) (by simpa [h₁] using hL.symm)
    (C:=L) (by simpa [h₂] using hL.symm)
  exact ⟨⟨L,hL.symm,g,hg⟩⟩

namespace Pivot
variable {G : Form W} (Z : Pivot G)

/-- The inverse of the lower form on a genuine complement of its radical, applied to the
cross-functional. Linear vectors in this complement represent the exact radical quotient. -/
def solve (F : Form (A × W)) : A →ₗ[ℂ] Z.space :=
  Z.duality.symm.toLinearMap.comp
    (((F.comp ((LinearMap.inr ℂ A W).comp Z.space.subtype)).flip).comp (LinearMap.inl ℂ A W))

theorem solve_spec (F : Form (A × W)) (a : A) (v : Z.space) :
    G (v : W) (Z.solve F a : W) = F (0,(v:W)) (a,0) := by
  rw [← Z.eval]
  change Z.duality (Z.duality.symm _) v = _
  rw [Z.duality.apply_symm_apply]
  rfl

def graph (F : Form (A × W)) : (A × G.ker) →ₗ[ℂ] A × W :=
  (LinearMap.fst ℂ A G.ker).prod
    ((-(Z.space.subtype.comp (Z.solve F))).coprod G.ker.subtype)

@[simp] theorem graph_apply (F : Form (A × W)) (a : A) (k : G.ker) :
    Z.graph F (a,k) = (a, -(Z.solve F a : W) + k) := rfl

def remainder (F : Form (A × W)) := pull F (Z.graph F)

def schur (F : Form (A × W)) (a b : A) : ℂ :=
  F (a,0) (b,0) - G (Z.solve F a : W) (Z.solve F b : W)

private theorem proj_pair (hG : Herm G) (w v : W) :
    G (Z.space.projection G.ker Z.compl w) (Z.space.projection G.ker Z.compl v) = G w v := by
  let P := Z.space.projection G.ker Z.compl
  have ex (w : W) : w - P w ∈ G.ker := Submodule.sub_projection_mem Z.compl w
  have leq (w v : W) : G w v = G (P w) v := by
    apply sub_eq_zero.mp
    simpa [map_sub] using ker_left G ⟨_,ex w⟩ v
  have req (w v : W) : G w v = G w (P v) := by
    apply sub_eq_zero.mp
    simpa [map_sub] using ker_right G hG w ⟨_,ex v⟩
  exact ((leq w v).trans (req (P w) v)).symm

private theorem lower_orth (F : Form (A × W)) (hG : Herm G)
    (hl : ∀ w v, F (0,w) (0,v) = G w v) (w : Z.space) (a : A) (k : G.ker) :
    F (0,(w:W)) (Z.graph F (a,k)) = 0 := by
  have hvec : Z.graph F (a,k) = (a,0) + (0,-(Z.solve F a : W) + k) := by
    simp only [graph_apply, Prod.mk_add_mk, add_zero, zero_add]
  rw [hvec, map_add, hl, map_add, map_neg, ker_right G hG, Z.solve_spec]
  abel

private theorem quad_add {X : Type*} [AddCommGroup X] [Module ℂ X]
    (F : Form X) (hh : Herm F) (x y : X) (h : F x y = 0) :
    F (x+y) (x+y) = F x x + F y y := by
  have h' : F y x = 0 := by rw [←hh,h,star_zero]
  simp only [map_add,LinearMap.add_apply,h,h',add_zero,zero_add]

theorem indexBound [FiniteDimensional ℂ A] [FiniteDimensional ℂ W]
    (F : Form (A × W)) (hh : Herm F) (hG : Herm G) (hl : ∀ w v, F (0,w) (0,v) = G w v) :
    index G + index (Z.remainder F) ≤ index F := by
  let P := Z.space.projection G.ker Z.compl
  let f := ((LinearMap.inr ℂ A W).comp P).coprod (Z.graph F)
  apply index_add_le F G (Z.remainder F) f
  intro w v
  obtain ⟨a,k⟩ := v
  change F ((0,P w) + Z.graph F (a,k)) ((0,P w) + Z.graph F (a,k)) = _
  have ho : F (0,P w) (Z.graph F (a,k)) = 0 :=
    Z.lower_orth F hG hl (Z.space.projectionOnto G.ker Z.compl w) a k
  rw [quad_add F hh _ _ ho, hl, show G (P w) (P w) = G w w from Z.proj_pair hG w w]
  rfl

theorem graph_diag (F : Form (A × W)) (hh : Herm F)
    (hl : ∀ w v, F (0,w) (0,v) = G w v) (a b : A) :
    Z.remainder F (a,0) (b,0) = Z.schur F a b := by
  let s := Z.solve F
  have hv (a : A) : Z.graph F (a,0) = (a,0) - (0,(s a : W)) := by
    simp [graph_apply, s]
  have hba : F (a,0) (0,(s b : W)) = G (s a : W) (s b : W) := by
    rw [←hh (0,(s b : W)) (a,0), ← Z.solve_spec, ←hl, hh, hl]
  change F (Z.graph F (a,0)) (Z.graph F (b,0)) = _
  rw [hv,hv]
  simp only [map_sub, LinearMap.sub_apply, hl, hba]
  change _ = F (a,0) (b,0) - G (s a : W) (s b : W)
  rw [← Z.solve_spec F b (s a)]
  ring

theorem dropKernel (F : Form (A × W))
    (hl : ∀ w v, F (0,w) (0,v) = G w v) (hps : (Z.remainder F).flip.IsPosSemidef)
    [FiniteDimensional ℂ A] [FiniteDimensional ℂ W] (a : A) (k : G.ker) : F (0,(k:W)) (a,0) = 0 := by
  have hz (k : G.ker) : Z.graph F (0,k) = (0,(k:W)) := by simp
  have hi : Z.remainder F (0,k) (0,k) = 0 := by
    change F (Z.graph F (0,k)) (Z.graph F (0,k)) = 0
    rw [hz,hl,ker_left]
  have ho := null_orthogonal hps hi (a,0)
  change F (Z.graph F (0,k)) (Z.graph F (a,0)) = 0 at ho
  have hv : Z.graph F (a,0) = (a,0) - (0,(Z.solve F a : W)) := by simp [graph_apply]
  simpa only [hz,hv,map_sub,hl,ker_left,sub_zero] using ho

/-- At the endpoints the corrected graph form is positive semidefinite. Its radical
coordinates force the full off-diagonal coupling to vanish. -/
theorem endpoint [FiniteDimensional ℂ A] [FiniteDimensional ℂ W]
    (F : Form (A × W)) (hh : Herm F) (hG : Herm G) (hl : ∀ w v, F (0,w) (0,v) = G w v)
    (bound : index F ≤ index G) :
    (∀ (a : A) (k : G.ker), F (0,(k:W)) (a,0) = 0) ∧ ∀ a, 0 ≤ (Z.schur F a a).re := by
  have h := Z.indexBound F hh hG hl
  have hz : index (Z.remainder F) = 0 := by omega
  have hps := psd_of_index_zero (Z.remainder F) (fun u v => hh _ _) hz
  refine ⟨Z.dropKernel F hl hps,fun a => ?_⟩
  rw [←Z.graph_diag F hh hl]
  exact nonneg_of_index_zero _ hz _
end Pivot
end Elimination

namespace Pivot
variable {A W : Type*} [AddCommGroup A] [Module ℂ A] [AddCommGroup W] [Module ℂ W]
  {G : Form W} (Z : Pivot G)

def schurForm (F : Form (A × W)) : Form A := pull (Z.remainder F) (LinearMap.inl ℂ A G.ker)

theorem schurForm_apply (F : Form (A × W)) (hh : Herm F)
    (hl : ∀ w v, F (0,w) (0,v) = G w v) (a b : A) :
    Z.schurForm F a b = Z.schur F a b := Z.graph_diag F hh hl a b

theorem schurForm_psd (F : Form (A × W)) (hh : Herm F)
    (hl : ∀ w v, F (0,w) (0,v) = G w v) (hpos : ∀ a, 0 ≤ (Z.schur F a a).re) :
    (Z.schurForm F).flip.IsPosSemidef := by
  have hs : Herm (Z.schurForm F) := fun _ _ => hh _ _
  refine ⟨⟨fun x y => hs y x⟩,⟨fun x => RCLike.nonneg_iff.mpr ⟨?_, ?_⟩⟩⟩
  · change 0 ≤ (Z.schurForm F x x).re
    rw [Z.schurForm_apply F hh hl]
    exact hpos _
  · exact Complex.conj_eq_iff_im.mp (hs x x)

def quotient : (W ⧸ G.ker) ≃ₗ[ℂ] Z.space := G.ker.quotientEquivOfIsCompl Z.space Z.compl.symm

theorem solve_full (F : Form (A × W)) (ha : ∀ (a : A) (k : G.ker), F (0,(k:W)) (a,0) = 0)
    (a : A) (v : W) : G v (Z.solve F a : W) = F (0,v) (a,0) := by
  obtain ⟨⟨l,k⟩,h⟩ := (Z.space.prodEquivOfIsCompl G.ker Z.compl).surjective v
  change (l : W) + k = v at h
  rw [←h, show ((0:A),(l:W)+k) = (0,(l:W))+(0,(k:W)) by simp]
  simp only [map_add,LinearMap.add_apply,ker_left,ha,Z.solve_spec]

/-- Completion of squares after the radical coupling has vanished. -/
theorem completed (F : Form (A × W)) (hh : Herm F) (hG : Herm G)
    (hl : ∀ w v, F (0,w) (0,v) = G w v)
    (ha : ∀ (a : A) (k : G.ker), F (0,(k:W)) (a,0) = 0) (a b : A) (u v : W) :
    F (a,u) (b,v) = Z.schur F a b + G (u + Z.solve F a) (v + Z.solve F b) := by
  have hleft (w : W) (a : A) := (Z.solve_full F ha a w).symm
  have hright (a : A) (w : W) : F (a,0) (0,w) = G (Z.solve F a : W) w := by
    rw [← hh, hleft, hG]
  conv_lhs =>
    rw [show (a,u) = (a,0)+(0,u) by simp, show (b,v) = (b,0)+(0,v) by simp]
    simp only [map_add,LinearMap.add_apply,hleft,hright,hl]
  unfold schur
  simp only [map_add,LinearMap.add_apply]
  ring

def slope (F : ℝ → Form (A × W)) : A →ₗ[ℂ] W :=
  Z.space.subtype.comp (Z.solve (F 1) - Z.solve (F 0))

theorem solve_affine (F : ℝ → Form (A × W))
    (ha : ∀ t x y, F t x y = F 0 x y + (t:ℂ)*(F 1 x y - F 0 x y)) (t : ℝ) (a : A) :
    (Z.solve (F t) a : W) = (Z.solve (F 0) a : W) + (t:ℂ) • Z.slope F a := by
  suffices h : Z.solve (F t) a = Z.solve (F 0) a + (t:ℂ) •
      (Z.solve (F 1) a - Z.solve (F 0) a) from congrArg Subtype.val h
  apply Z.duality.injective
  apply LinearMap.ext
  intro l
  simpa only [map_add, LinearMap.add_apply, LinearMap.map_smulₛₗ, LinearMap.smul_apply,
    map_sub, LinearMap.sub_apply, Submodule.coe_smul, Submodule.coe_sub, Complex.conj_ofReal, smul_eq_mul, Z.eval, Z.solve_spec]
    using ha t (0,(l:W)) (a,0)

theorem midpoint (F : ℝ → Form (A × W))
    (ha : ∀ t x y, F t x y = F 0 x y + (t:ℂ)*(F 1 x y - F 0 x y)) (a b : A) :
    2 * Z.schur (F 0) a b = Z.schur (F (-1)) a b + Z.schur (F 1) a b +
      2 * G (Z.slope F a) (Z.slope F b) := by
  have hm (v : A) : (Z.solve (F (-1)) v : W) = (Z.solve (F 0) v : W) - Z.slope F v := by
    simpa [sub_eq_add_neg] using Z.solve_affine F ha (-1) v
  have hp (v : A) : (Z.solve (F 1) v : W) = (Z.solve (F 0) v : W) + Z.slope F v := by
    simpa using Z.solve_affine F ha 1 v
  unfold schur
  rw [hm a,hm b,hp a,hp b,ha (-1) (a,0) (b,0)]
  simp only [map_add,map_sub,LinearMap.add_apply,LinearMap.sub_apply,Complex.ofReal_neg,
    Complex.ofReal_one]
  ring
end Pivot

section Sum
variable {X Y : Type*} [AddCommGroup X] [Module ℂ X] [AddCommGroup Y] [Module ℂ Y]
def direct (S : Form X) (T : Form Y) : Form (X × Y) :=
  pull S (LinearMap.fst ℂ X Y) + pull T (LinearMap.snd ℂ X Y)

@[simp] theorem direct_apply (S : Form X) (T : Form Y) (x y : X × Y) :
    direct S T x y = S x.1 y.1 + T x.2 y.2 := rfl

theorem direct_ker (S : Form X) (T : Form Y) :
    (direct S T).ker = S.ker.prod T.ker := by
  ext v
  change (direct S T v = 0) ↔ S v.1 = 0 ∧ T v.2 = 0
  constructor
  · intro h
    exact ⟨LinearMap.ext (fun x => by simpa using LinearMap.congr_fun h (x,0)),
      LinearMap.ext (fun y => by simpa using LinearMap.congr_fun h (0,y))⟩
  · rintro ⟨hx,hy⟩
    exact LinearMap.ext (fun y => by simp [hx,hy])

end Sum

section Deformation
variable {n p q : ℕ} {E H : matrixModel (Fin (n+1))}
variable {B : List (matrixModel (Fin (n+1)))}
local instance finiteAlgebra (d : ℕ) : FiniteDimensional ℂ (FormAlgebra d) :=
  Module.Finite.of_basis (exteriorFormBasis d)

abbrev Head (D : LiInteriorDeformation E H B) (p q : ℕ) :=
  thetaAnnihilator n (p+1) (q+1) D.restricted
def hol (D : LiInteriorDeformation E H B) (p q : ℕ) : Form (forms n p (q+1)) :=
  hrRepresentative D.restricted 1
def anti (D : LiInteriorDeformation E H B) (p q : ℕ) : Form (forms n (p+1) q) :=
  hrRepresentative D.restricted 1
abbrev lower (D : LiInteriorDeformation E H B) (p q : ℕ) := direct (hol D p q) (anti D p q)

private theorem lower_eq (D : LiInteriorDeformation E H B) (K : LiInteriorBlockDecomposition D p q)
    (t : ℝ) (w v : LiSinglyPresent n p q) :
    liInteriorResidualPair D t (0,w) (0,v) = lower D p q w v := by
  obtain ⟨_,hb,hc,hbc⟩ := K.blocks t
  obtain ⟨u,y⟩ := w
  obtain ⟨v,z⟩ := v
  let R := liInteriorResidualPair (p:=p) (q:=q) D t
  change R (0,u,y) (0,v,z) = _
  have he (u : forms n p (q+1)) (y : forms n (p+1) q) :
      ((0,u,y) : LiInteriorResidualSlots n p q D.restricted) = (0,u,0)+(0,0,y) := by simp
  rw [he u y, he v z]
  simp only [map_add, LinearMap.add_apply]
  change liInteriorResidualPair D t (0,u,0) (0,v,0) + liInteriorResidualPair D t (0,0,y) (0,v,0) +
      (liInteriorResidualPair D t (0,u,0) (0,0,z) + liInteriorResidualPair D t (0,0,y) (0,0,z)) = _
  rw [hb,hc,(hbc v y).2,(hbc u z).1,zero_add,add_zero]
  simp [lower,hol,anti,hrRepresentative,liHRRaw]

theorem affine (D : LiInteriorDeformation E H B) (t : ℝ)
    (v w : LiInteriorResidualSlots n p q D.restricted) :
    liInteriorResidualPair D t v w = liInteriorResidualPair D 0 v w +
      (t:ℂ) * (liInteriorResidualPair D 1 v w - liInteriorResidualPair D 0 v w) := by
  have h := liInteriorPair_affine D t (liInteriorRetained v) (liInteriorRetained w)
  have h₁ := liInteriorPair_affine D 1 (liInteriorRetained v) (liInteriorRetained w)
  change liInteriorPair D t _ _ = liInteriorPair D 0 _ _ +
    (t:ℂ) * (liInteriorPair D 1 _ _ - liInteriorPair D 0 _ _)
  rw [h,h₁]
  simp

private theorem form_herm (D : LiInteriorDeformation E H B) (t : ℝ) :
    Herm (liInteriorResidualPair (p:=p) (q:=q) D t) := fun _ _ =>
  liInteriorPair_hermitian D t _ _

private theorem lower_herm (D : LiInteriorDeformation E H B) (K : LiInteriorBlockDecomposition D p q) :
    Herm (lower D p q) := by
  intro u v
  rw [← lower_eq D K 0, ← lower_eq D K 0]
  exact form_herm D 0 _ _



theorem hyperbolic_index_le (D : LiInteriorDeformation E H B) (K : LiInteriorBlockDecomposition D p q)
    (t : ℝ) : finrank ℂ K.tangentComplement + index (liInteriorResidualPair (p:=p) (q:=q) D t) ≤
      index (liInteriorPair (p:=p) (q:=q) D t) := by
  obtain ⟨e,he,hgram⟩ := K.isometry t
  let V := K.tangentComplement × K.normalComplement
  let R := LiInteriorResidualSlots n p q D.restricted
  let N := thetaAnnihilator n p q (matrixForm (D.frame.compress H.val))
  let O := liInteriorPair (p:=p) (q:=q) D t
  let i : V →ₗ[ℂ] LiExteriorSlots n p q := e.toLinearMap.comp (LinearMap.inl ℂ V (R × N))
  let G : Form V := pull (U := V) O i
  let f : V × R →ₗ[ℂ] LiExteriorSlots n p q :=
    e.toLinearMap.comp ((LinearMap.id : V →ₗ[ℂ] V).prodMap (LinearMap.inl ℂ R N))
  have hswap (a b : Fin (finrank ℂ K.tangentComplement) ⊕ Fin (finrank ℂ K.tangentComplement)) :
      (HyperbolicSplit.standardMatrix _).val a b = (HyperbolicSplit.standardMatrix _).val b a := by
    rcases a with a | a <;> rcases b with b | b <;>
      simp [HyperbolicSplit.standardMatrix,Matrix.one_apply,eq_comm]
  have hn := spectral_le_index G K.planeBasis (HyperbolicSplit.standardMatrix _)
    (fun a b => (hgram b a).trans (hswap b a))
  rw [K.index_eq] at hn
  refine (Nat.add_le_add_right hn _).trans (index_add_le O G (liInteriorResidualPair D t) f ?_)
  rintro ⟨l,c⟩ r
  have h0 := he l c 0 0 l c 0 0
  have hq := he l c r 0 l c r 0
  change O (e ((l,c),(r,0))) (e ((l,c),(r,0))) =
    O (e ((l,c),(0,0))) (e ((l,c),(0,0))) + liInteriorResidualPair D t r r
  change O (e ((l,c),(0,0))) (e ((l,c),(0,0))) = _ at h0
  rw [h0]
  simpa only [map_zero, LinearMap.zero_apply, add_zero] using hq

/-- The four-slot negative index in the endpoint hypothesis equals the index of the
original exterior Hermitian form. -/
theorem slot_index (D : LiInteriorDeformation E H B) (t : ℝ) :
    index (liInteriorPair (p:=p) (q:=q) D t) =
      index (hrRepresentative (p:=p+1) (q:=q+1) (D.omega t) 1) :=
  index_of_surjective _ _ (liInteriorSlotEquiv (p:=p) (q:=q) D).toLinearMap
    (liInteriorSlotEquiv D).surjective (fun _ => rfl)

def bound (D : LiInteriorDeformation E H B) (K : LiInteriorBlockDecomposition D p q) (t : ℝ) : Prop :=
  index (liInteriorPair (p:=p) (q:=q) D t) ≤ finrank ℂ K.tangentComplement +
      index (hol D p q) + index (anti D p q)

private theorem residual_bound (D : LiInteriorDeformation E H B) (K : LiInteriorBlockDecomposition D p q)
    (t : ℝ) (h : bound D K t) :
    index (liInteriorResidualPair (p:=p) (q:=q) D t) ≤ index (lower D p q) := by
  have h₁ := hyperbolic_index_le D K t
  have h₂ := index_add_le (lower D p q) (hol D p q) (anti D p q)
    (LinearMap.id : LiSinglyPresent n p q →ₗ[ℂ] _) (fun _ _ => rfl)
  unfold bound at h
  omega

/-- The lower quotient is the product of the two block quotients. Its inverse is
represented by the perfect form on a complement of the exact kernel. -/
structure Outcome (D : LiInteriorDeformation E H B) (p q : ℕ) where
  pivot : Pivot (lower D p q)
  kernel_eq : (lower D p q).ker = (hol D p q).ker.prod (anti D p q).ker
  radical : ∀ t (a : Head D p q) (k : (lower D p q).ker),
    liInteriorResidualPair D t (0,(k:LiSinglyPresent n p q)) (a,0) = 0
  hol_coupling : ∀ t (a : Head D p q) (u : (hol D p q).ker),
    liInteriorResidualPair D t (a,0) (0,(u:forms n p (q+1)),0) = 0
  anti_coupling : ∀ t (a : Head D p q) (v : (anti D p q).ker),
    liInteriorResidualPair D t (a,0) (0,0,(v:forms n (p+1) q)) = 0
  solve_eq : ∀ t (a : Head D p q) (w : LiSinglyPresent n p q),
    lower D p q w (pivot.solve (liInteriorResidualPair D t) a : LiSinglyPresent n p q) =
      liInteriorResidualPair D t (0,w) (a,0)
  completed : ∀ t (a b : Head D p q) (u v : LiSinglyPresent n p q),
    liInteriorResidualPair D t (a,u) (b,v) =
      pivot.schur (liInteriorResidualPair D t) a b +
        lower D p q (u + pivot.solve (liInteriorResidualPair D t) a)
          (v + pivot.solve (liInteriorResidualPair D t) b)
  positive : ∀ t : ℝ, t = -1 ∨ t = 1 → ∀ a : Head D p q,
    0 ≤ (pivot.schur (liInteriorResidualPair D t) a a).re
  endpoint_psd : ∀ t : ℝ, t = -1 ∨ t = 1 →
    (pivot.schurForm (liInteriorResidualPair (p:=p) (q:=q) D t)).flip.IsPosSemidef
  slope_eq : ∀ (a : Head D p q) (w : LiSinglyPresent n p q),
    lower D p q w (pivot.slope (liInteriorResidualPair D) a) =
      liInteriorResidualPair D 1 (0,w) (a,0) - liInteriorResidualPair D 0 (0,w) (a,0)
  midpoint : ∀ a b : Head D p q,
    2 * pivot.schur (liInteriorResidualPair D 0) a b =
      pivot.schur (liInteriorResidualPair D (-1)) a b + pivot.schur (liInteriorResidualPair D 1) a b +
      2 * (hol D p q (pivot.slope (liInteriorResidualPair D) a).1
          (pivot.slope (liInteriorResidualPair D) b).1 +
        anti D p q (pivot.slope (liInteriorResidualPair D) a).2
          (pivot.slope (liInteriorResidualPair D) b).2)

theorem ofBlocks (D : LiInteriorDeformation E H B) (K : LiInteriorBlockDecomposition D p q)
    (hm : bound D K (-1)) (hp : bound D K 1) : Nonempty (Outcome D p q) := by
  let R := liInteriorResidualPair (p:=p) (q:=q) D
  let G := lower D p q
  obtain ⟨Z⟩ := pivot_exists G (lower_herm D K)
  have endpoints (t : ℝ) (ht : bound D K t) := Z.endpoint (R t) (form_herm D t)
    (lower_herm D K) (lower_eq D K t) (residual_bound D K t ht)
  have hn := endpoints (-1) hm
  have ho := endpoints 1 hp
  have all (t : ℝ) (a : Head D p q) (k : G.ker) : R t (0,(k:LiSinglyPresent n p q)) (a,0) = 0 :=
    endpointResidual_vanish_all D _ _ (hn.1 a k) (ho.1 a k) t
  have hk := direct_ker (hol D p q) (anti D p q)
  have hsolve (t : ℝ) (a : Head D p q) (w : LiSinglyPresent n p q) :=
    Z.solve_full (R t) (all t) a w
  refine ⟨⟨Z,hk,all,?_,?_,hsolve,fun t => Z.completed (R t) (form_herm D t) (lower_herm D K)
    (lower_eq D K t) (all t),?_,?_,?_,Z.midpoint R (affine D)⟩⟩
  · intro t a u
    have hu : ((u : forms n p (q+1)), (0 : forms n (p+1) q)) ∈ G.ker := by
      rw [show G.ker = _ from hk]; exact ⟨u.property,Submodule.zero_mem _⟩
    rw [←form_herm D t,all t a ⟨_,hu⟩,star_zero]
  · intro t a v
    have hv : ((0 : forms n p (q+1)), (v : forms n (p+1) q)) ∈ G.ker := by
      rw [show G.ker = _ from hk]; exact ⟨Submodule.zero_mem _,v.property⟩
    rw [←form_herm D t,all t a ⟨_,hv⟩,star_zero]
  · rintro t (rfl|rfl)
    · exact hn.2
    · exact ho.2
  · rintro t (rfl|rfl)
    · exact Z.schurForm_psd (R (-1)) (form_herm D _) (lower_eq D K _) hn.2
    · exact Z.schurForm_psd (R 1) (form_herm D _) (lower_eq D K _) ho.2
  · intro a w
    change G w ((Z.solve (R 1) a : LiSinglyPresent n p q) - (Z.solve (R 0) a : LiSinglyPresent n p q)) = _
    rw [map_sub,hsolve,hsolve]

end Deformation

/-- A nonconstant affine family attaining the endpoint bound with a genuinely indefinite
lower block. Its first coordinate vector is isotropic and remains outside the radical. -/
theorem affine_indefinite_witness :
    ∃ (G : Form (ℂ × ℂ)) (F : ℝ → Form (ℂ × (ℂ × ℂ))) (v : ℂ × ℂ),
      Herm G ∧ G v v = 0 ∧ v ∉ G.ker ∧
      (∀ t, index (F t) = index G) ∧
      (∀ t x y, F t x y = F 0 x y + (t:ℂ)*(F 1 x y - F 0 x y)) ∧
      F 1 (1,0,0) (0,0,1) ≠ F 0 (1,0,0) (0,0,1) := by
  let G : Form (ℂ × ℂ) := LinearMap.mk₂'ₛₗ (RingHom.id ℂ) (starRingEnd ℂ)
    (fun x y : ℂ × ℂ => x.1 * star y.2 + x.2 * star y.1)
    (by intros; simp [add_mul]; ring) (by intros; simp [mul_add, mul_assoc])
    (by intros; simp [mul_add]; ring) (by intros; simp [mul_add, mul_left_comm])
  let f (t : ℝ) : (ℂ × (ℂ × ℂ)) →ₗ[ℂ] (ℂ × ℂ) :=
    (((t:ℂ) • (LinearMap.fst ℂ ℂ (ℂ × ℂ))) +
      (LinearMap.fst ℂ ℂ ℂ).comp (LinearMap.snd ℂ ℂ (ℂ × ℂ))).prod
      ((LinearMap.snd ℂ ℂ ℂ).comp (LinearMap.snd ℂ ℂ (ℂ × ℂ)))
  let F (t : ℝ) := pull G (f t)
  refine ⟨G,F,(1,0),?_,by simp [G],?_,?_,?_,?_⟩
  · intro x y
    simp [G,star_mul',mul_comm,add_comm]
  · intro h
    have hc := LinearMap.congr_fun (show G (1,0) = 0 from h) (0,1)
    norm_num [G] at hc
  · intro t
    apply index_of_surjective G (F t) (f t) _ (fun _ => rfl)
    intro v
    exact ⟨(0,v),by ext <;> simp [f]⟩
  · intro t x y
    simp [F,pull,f,G,mul_add,add_mul]
    ring
  · norm_num [F,pull,f,G]

end
end EndpointSchur
end AnisotropicBarriers

namespace AnisotropicBarriers
noncomputable section
variable {n p q : ℕ} {E H : matrixModel (Fin (n+1))}
  {B : List (matrixModel (Fin (n+1)))}

/-- Endpoint inertia forces both radical couplings to vanish throughout the affine
family. The two endpoint Schur forms are positive semidefinite, and their exact
midpoint correction is the sum of the two inverse-form slope pairings. -/
theorem relativeEndpointSchur (D : LiInteriorDeformation E H B)
    (K : LiInteriorBlockDecomposition D p q)
    (hm : EndpointSchur.bound D K (-1)) (hp : EndpointSchur.bound D K 1) :
    Nonempty (EndpointSchur.Outcome D p q) := EndpointSchur.ofBlocks D K hm hp

 
theorem relativeEndpointSchur_of_relativeGood (E H : matrixModel (Fin (n+1))) (hE : E.val.PosDef)
    (B : List (matrixModel (Fin (n+1)))) (hB : liRelativeGood E H B)
    (hrank : 2 ≤ H.val.rank) (hd : B.length+1+p+q+1=n)
    (hLower : ∀ U : LiRestrictionFrame n,
      liRelativeGood (U.hermitian E) (U.hermitian H) (B.map U.hermitian) →
      thetaAnnihilator n p q (RankOneRestriction.factors ((H::B).map U.hermitian)).val =
        thetaAnnihilator n p q (matrixForm (U.compress H.val))) :
    ∃ (D : LiInteriorDeformation E H B) (K : LiInteriorBlockDecomposition D p q),
      EndpointSchur.bound D K (-1) → EndpointSchur.bound D K 1 → Nonempty (EndpointSchur.Outcome D p q) := by
  obtain ⟨D,⟨K⟩⟩ := liHyperbolicBlocks E H hE B hB hrank hd hLower
  exact ⟨D,K,relativeEndpointSchur D K⟩

end
end AnisotropicBarriers
