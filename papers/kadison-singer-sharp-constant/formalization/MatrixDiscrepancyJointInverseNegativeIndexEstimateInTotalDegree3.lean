import MatrixDiscrepancyLowDegreeQuotientIndexCountsInTheRankDeformation
import MatrixDiscrepancyInteriorDeformationBlockReduction
import MatrixDiscrepancyInertiaAfterDualAnnihilatorRestriction
import MatrixDiscrepancyStrongPositivityOfAdmissibleProducts
import MatrixDiscrepancyPureTypePairingAndRadical

open Matrix Module
open AnisotropicBarriers.RankOneRestriction
open scoped BigOperators InnerProductSpace Matrix ComplexConjugate ComplexOrder

namespace AnisotropicBarriers

noncomputable section

private theorem dot_even_comm {d r p q : ℕ} {x y : FormAlgebra d}
    (hx : x ∈ forms d r r) (hy : y ∈ forms d p q) : x*y=y*x := by
  have h : Even ((p+q)*(r+r)) := (show Even (r+r) from ⟨r,rfl⟩).mul_left _
  simpa only [h.neg_one_pow,one_smul] using forms_graded_comm hx hy

private theorem dot_alpha_mem {d : ℕ} (u : Fin d → ℂ) :
    formAlpha u ∈ forms d 1 0 :=
  Submodule.sum_mem _ (fun i _ => Submodule.smul_mem _ _ (dz_mem_forms i))

private theorem dot_alpha_sq {d : ℕ} (u : Fin d → ℂ) :
    formAlpha u * formAlpha u = 0 := by
  let x : FormVectors d := ∑ i, u i • holVector i
  have hx : ExteriorAlgebra.ι ℂ x = formAlpha u := by
    simp only [x,map_sum,map_smul,holVector,formAlpha,dz]
  rw [← hx,ExteriorAlgebra.ι_sq_zero]

private theorem dot_bar_sq {d : ℕ} (u : Fin d → ℂ) :
    formConj d (formAlpha u) * formConj d (formAlpha u) = 0 := by
  rw [← map_mul,dot_alpha_sq,map_zero]

variable {n : ℕ} {E H : matrixModel (Fin (n+1))} {B : List (matrixModel (Fin (n+1)))}

private theorem dot_normal_eq (D : LiInteriorDeformation E H B) :
    matrixForm D.normal.val =
      ((D.scale:ℂ)*Complex.I) •
        (formAlpha D.frame.normal * formConj (n+1) (formAlpha D.frame.normal)) := by
  have h := hyperplaneRankOne_matrix D.frame.normal
  rw [← normal_rankOne] at h
  change Complex.I • (formAlpha D.frame.normal * formConj (n+1) (formAlpha D.frame.normal)) =
    matrixForm D.frame.normalForm.val at h
  rw [D.normal_eq,matrixForm_smul,← h,smul_smul]

private theorem dot_normal_bar_zero (D : LiInteriorDeformation E H B) :
    matrixForm D.normal.val * formConj (n+1) (formAlpha D.frame.normal) = 0 := by
  rw [dot_normal_eq,smul_mul_assoc,mul_assoc,dot_bar_sq,mul_zero,smul_zero]

private theorem dot_normal_alpha_zero (D : LiInteriorDeformation E H B) :
    matrixForm D.normal.val * formAlpha D.frame.normal = 0 := by
  have h := congrArg (formConj (n+1)) (dot_normal_bar_zero D)
  have ha := formConj_involutive (n+1) (formAlpha D.frame.normal)
  simpa only [map_mul,map_zero,ha,formConj_matrixForm_hermitian] using h

private theorem dot_restrict_move_zero (D : LiInteriorDeformation E H B) :
    restrict D.frame (matrixForm D.move.val) = 0 := by
  apply (restrict_kernel D.frame D.normal D.scale_positive D.normal_eq _).mpr
  rw [matrixForms_commute]
  exact D.move_normal

/-- Multiplying the rank-splitting movement by the antiholomorphic normal
leaves its both-normal sector, with a tangent antiholomorphic factor. -/
private theorem dot_move_bar (D : LiInteriorDeformation E H B) :
    ∃ w : forms n 0 1, matrixForm D.move.val * formConj (n+1) (formAlpha D.frame.normal) =
      matrixForm D.normal.val * pull D.frame.tail w.val := by
  let U := D.frame
  let a := formAlpha U.normal
  let z := formConj (n+1) a
  let K := matrixForm D.normal.val
  let R := matrixForm D.move.val
  let v := (liInteriorSlotEquiv (p:=0) (q:=0) D).symm ⟨R,matrixForm_mem_forms D.move.val⟩
  have h := congrArg Subtype.val ((liInteriorSlotEquiv (p:=0) (q:=0) D).apply_symm_apply
    (⟨R,matrixForm_mem_forms D.move.val⟩ : forms (n+1) 1 1))
  change (liInteriorSlotEquiv D v).val = R at h
  rw [liInteriorSlotEquiv_apply] at h
  change pull U.tail v.1.1.val + a * pull U.tail v.1.2.1.val +
    z * pull U.tail v.1.2.2.val + K * pull U.tail v.2.val = R at h
  have hA : restrict U a = 0 :=
    (restrict_kernel U D.normal D.scale_positive D.normal_eq _).mpr (dot_normal_alpha_zero D)
  have hZ : restrict U z = 0 :=
    (restrict_kernel U D.normal D.scale_positive D.normal_eq _).mpr (dot_normal_bar_zero D)
  have hK : restrict U K = 0 :=
    (restrict_kernel U D.normal D.scale_positive D.normal_eq _).mpr D.normal_square
  have hR : restrict U R = 0 := dot_restrict_move_zero D
  have hx := congrArg (restrict U) h
  simp only [map_add,map_mul,hA,hZ,hK,hR,zero_mul,add_zero,restrict_section] at hx
  rw [hx,map_zero,zero_add] at h
  have hz : z*z=0 := dot_bar_sq U.normal
  have hk : K*z=0 := dot_normal_bar_zero D
  have hcomm (r : forms n 0 1) : pull U.tail r.val * z = -(z * pull U.tail r.val) := by
    simpa using forms_graded_comm (pull_mem U.tail r.property) (formAlpha_conj_mem U.normal)
  have hcomm' (r : forms n 1 0) : pull U.tail r.val * z = -(z * pull U.tail r.val) := by
    simpa using forms_graded_comm (pull_mem U.tail r.property) (formAlpha_conj_mem U.normal)
  have hs : pull U.tail v.2.val * z = z * pull U.tail v.2.val :=
    dot_even_comm (pull_mem U.tail v.2.property) (formAlpha_conj_mem U.normal)
  have hlead : (a * pull U.tail v.1.2.1.val) * z = -(a*z)*pull U.tail v.1.2.1.val := by
    rw [mul_assoc,hcomm,mul_neg,← mul_assoc,neg_mul]
  let c := Complex.I/(D.scale:ℂ)
  have hn : (D.scale:ℂ) ≠ 0 := by exact_mod_cast D.scale_positive.ne'
  have hc : c * ((D.scale:ℂ)*Complex.I) = -1 := by
    dsimp [c]
    rw [← mul_assoc,div_mul_cancel₀ _ hn,Complex.I_mul_I]
  refine ⟨c • v.1.2.1,?_⟩
  change R*z = K * pull U.tail (c • v.1.2.1.val)
  rw [← h,add_mul,add_mul,hlead,show (z * pull U.tail v.1.2.2.val)*z=0 from by
      rw [mul_assoc,hcomm',mul_neg,← mul_assoc,hz,zero_mul,neg_zero],
    show (K * pull U.tail v.2.val)*z=0 from by
      rw [mul_assoc,hs,← mul_assoc,hk,zero_mul],
    add_zero,add_zero,map_smul,mul_smul_comm,show K=((D.scale:ℂ)*Complex.I) • (a*z) from dot_normal_eq D,
    smul_mul_assoc,smul_smul,hc,neg_one_smul,neg_mul]

private theorem dot_move_form {d : ℕ} (H K : matrixModel (Fin d)) (t : ℝ) :
    matrixForm (liRankSplitMove H K t).val =
      matrixForm H.val + (t:ℂ) • matrixForm K.val := by
  change matrixForm (H.val+(t:ℂ) • K.val) = _
  rw [matrixForm_add,matrixForm_smul]

private theorem dot_suffix_right {d r s : ℕ} (B : List (matrixModel (Fin d))) (a : List ℝ)
    (K : matrixModel (Fin d)) (t : ℝ) (ha : a.length=B.length)
    (z : FormAlgebra d) (hz : z ∈ forms d r s) (hK : matrixForm K.val*z=0) :
    wedgePrefix ((liRankSplitSuffix B a K t).map Subtype.val)*z =
      wedgePrefix (B.map Subtype.val)*z := by
  induction B generalizing a with
  | nil => simp [liRankSplitSuffix]
  | cons V B ih =>
    have hne : a ≠ [] := by
      intro he
      simp [he] at ha
    obtain ⟨c,a,rfl⟩ := List.exists_cons_of_ne_nil hne
    simp only [List.length_cons,Nat.succ.injEq] at ha
    let W := wedgePrefix (B.map Subtype.val)
    let P := matrixForm V.val
    let P' := matrixForm (liRankSplitMove V K (t*c)).val
    change (P' * wedgePrefix ((liRankSplitSuffix B a K t).map Subtype.val))*z = (P*W)*z
    have hW : W*z=z*W := dot_even_comm (factors B).property hz
    have hP : P'*z=P*z := by
      rw [show P'=matrixForm V.val + ((t*c:ℝ):ℂ) • matrixForm K.val from dot_move_form V K (t*c),
        add_mul,smul_mul_assoc,hK,smul_zero,add_zero]
    rw [mul_assoc,ih a ha,show wedgePrefix (B.map Subtype.val)=W from rfl,hW,
      ← mul_assoc,hP,mul_assoc,← hW,← mul_assoc]

private theorem dot_tangent_normal {r s : ℕ} (D : LiInteriorDeformation E H B)
    (z : FormAlgebra (n+1)) (hz : z ∈ forms (n+1) r s)
    (hK : matrixForm D.normal.val*z=0) :
    D.tangent*z = (matrixForm D.move.val*z) * wedgePrefix (B.map Subtype.val) := by
  let W := wedgePrefix (B.map Subtype.val)
  have hb : W*z=z*W := dot_even_comm (factors B).property hz
  have h (t : ℝ) : D.omega t*z = matrixForm (liRankSplitMove H D.move t).val*(W*z) := by
    change (matrixForm (liRankSplitMove H D.move t).val *
      wedgePrefix ((liRankSplitSuffix B D.slopes D.normal t).map Subtype.val))*z = _
    rw [mul_assoc,dot_suffix_right B D.slopes D.normal t D.slopes_length z hz hK]
  have h₁ := h 1
  have hf : (factors (H::B)).val*z = matrixForm H.val*(W*z) :=
    mul_assoc _ _ _
  rw [show D.omega 1 = _ from D.affine 1,Complex.ofReal_one,one_smul,add_mul,hf,
    dot_move_form,Complex.ofReal_one,one_smul,add_mul] at h₁
  have he := add_left_cancel h₁
  rw [he,hb,mul_assoc]

private theorem dot_tangent_bar (D : LiInteriorDeformation E H B) :
    ∃ w : forms n 0 1, D.tangent * formConj (n+1) (formAlpha D.frame.normal) =
      matrixForm D.normal.val *
        (pull D.frame.tail w.val * wedgePrefix (B.map Subtype.val)) := by
  obtain ⟨w,hw⟩ := dot_move_bar D
  refine ⟨w,?_⟩
  rw [dot_tangent_normal D _ (formAlpha_conj_mem D.frame.normal) (dot_normal_bar_zero D),
    hw,mul_assoc]

private theorem dot_fixed_quotient_test {p q : ℕ} (D : LiInteriorDeformation E H B)
    (x : thetaAnnihilator n (p+1) (q+1) D.restricted) :
    liHRRaw (n+1) (p+1) (q+1) D.tangent (pull D.frame.tail x.val.val)
      (formAlpha D.frame.normal * pull D.frame.tail (matrixForm (D.frame.compress H.val))) = 0 := by
  let U := D.frame
  let K := matrixForm D.normal.val
  let a := formAlpha U.normal
  let z := formConj (n+1) a
  let X := pull U.tail x.val.val
  let H₀ := matrixForm (U.compress H.val)
  let Y := pull U.tail H₀
  let W := wedgePrefix (B.map Subtype.val)
  obtain ⟨w,hw⟩ := dot_tangent_bar D
  change D.tangent*z = K * (pull U.tail w.val*W) at hw
  have hY : formConj (n+1) Y = Y := by
    change formConj (n+1) (pull U.tail H₀) = _
    rw [← pull_conj]
    exact congrArg (pull U.tail) (formConj_matrixForm_hermitian (U.hermitian H))
  have hXZ : X*z = (-1:ℂ)^((p+1)+(q+1)) • (z*X) := by
    simpa only [one_mul,Nat.zero_add] using forms_graded_comm
      (pull_mem U.tail x.val.property) (formAlpha_conj_mem U.normal)
  have hz := (thetaAnnihilator_mem n (p+1) (q+1) D.restricted x.val).mp x.property
  have hF : D.restricted = H₀ * (factors (B.map U.hermitian)).val := rfl
  have hkill : K * ((pull U.tail w.val * W) * X * Y) = 0 := by
    apply (restrict_kernel U D.normal D.scale_positive D.normal_eq _).mp
    change restrict U ((pull U.tail w.val * W) * pull U.tail x.val.val * pull U.tail H₀) = 0
    have hW : restrict U W = (factors (B.map U.hermitian)).val := restrict_factors U B
    simp only [map_mul,restrict_section,hW]
    let V := (factors (B.map U.hermitian)).val
    have h₁ : H₀ * x.val.val = x.val.val * H₀ :=
      dot_even_comm (matrixForm_mem_forms _) x.val.property
    have h₂ : H₀ * V = V * H₀ :=
      dot_even_comm (matrixForm_mem_forms _) (factors (B.map U.hermitian)).property
    change w.val * V * x.val.val * H₀ = 0
    rw [mul_assoc _ x.val.val H₀, ← h₁, ← mul_assoc _ H₀ x.val.val,
      mul_assoc _ V H₀, ← h₂]
    have hv : H₀ * V * x.val.val = 0 :=
      (congrArg (fun f => f * x.val.val) hF).symm.trans hz
    have h := congrArg (w.val * ·) hv
    simpa only [mul_assoc,mul_zero] using h
  change liHRRaw (n+1) (p+1) (q+1) D.tangent X (a*Y) = 0
  unfold liHRRaw
  rw [map_mul (formConj (n+1)) a Y,hY,show formConj (n+1) a=z from rfl]
  have hm : D.tangent*X*(z*Y) =
      (-1:ℂ)^((p+1)+(q+1)) • (((D.tangent*z)*X)*Y) := by
    rw [← mul_assoc _ z Y,mul_assoc D.tangent X z,hXZ,mul_smul_comm,smul_mul_assoc]
    simp only [mul_assoc]
  rw [hm,hw,show (K*(pull U.tail w.val*W))*X*Y =
      K*((pull U.tail w.val*W)*X*Y) by simp only [mul_assoc],hkill,smul_zero,map_zero,mul_zero]


private theorem dot_tangent_real (D : LiInteriorDeformation E H B) :
    formConj (n+1) D.tangent = D.tangent := by
  have ha := D.affine 1
  rw [Complex.ofReal_one,one_smul] at ha
  have h : D.tangent = D.omega 1 - (factors (H::B)).val := by
    apply (eq_sub_iff_add_eq).mpr
    exact (add_comm _ _).trans ha.symm
  rw [h,map_sub,D.omega_real,factors_real]

private theorem dot_raw_conjugate_zero {d p q : ℕ} {Ω x y : FormAlgebra d}
    (hΩ : formConj d Ω = Ω) (h : liHRRaw d p q Ω x y = 0) :
    liHRRaw d q p Ω (formConj d x) (formConj d y) = 0 := by
  have hsign : liHRSign p q ≠ 0 :=
    mul_ne_zero (zpow_ne_zero _ Complex.I_ne_zero) (pow_ne_zero _ (by norm_num))
  have ht : formTopCoefficient d (Ω*x*formConj d y)=0 :=
    (mul_eq_zero.mp h).resolve_left hsign
  have htest := congrArg star ht
  rw [← formTopCoefficient_conj,map_mul (formConj d) (Ω*x) _,
    map_mul (formConj d) Ω x,hΩ,star_zero] at htest
  rw [liHRRaw,htest,mul_zero]

private theorem dot_fixed_quotient_test_anti {p q : ℕ} (D : LiInteriorDeformation E H B)
    (x : thetaAnnihilator n (p+1) (q+1) D.restricted) :
    liHRRaw (n+1) (p+1) (q+1) D.tangent (pull D.frame.tail x.val.val)
      (formConj (n+1) (formAlpha D.frame.normal) *
        pull D.frame.tail (matrixForm (D.frame.compress H.val))) = 0 := by
  have hz := (thetaAnnihilator_mem n (p+1) (q+1) D.restricted x.val).mp x.property
  let y : forms n (q+1) (p+1) :=
    ⟨formConj n x.val.val,formConj_mem_forms x.val.property⟩
  have hy : y ∈ thetaAnnihilator n (q+1) (p+1) D.restricted := by
    have h := congrArg (formConj n) hz
    have hF : formConj n D.restricted = D.restricted := factors_real _
    rw [map_mul,hF,map_zero] at h
    exact h
  have h := dot_raw_conjugate_zero (dot_tangent_real D) (dot_fixed_quotient_test D ⟨y,hy⟩)
  have hxy : formConj n y.val = x.val.val := formConj_involutive n x.val.val
  have hH : formConj n (matrixForm (D.frame.compress H.val)) =
      matrixForm (D.frame.compress H.val) := formConj_matrixForm_hermitian (D.frame.hermitian H)
  change liHRRaw (n+1) (p+1) (q+1) D.tangent
    (formConj (n+1) (pull D.frame.tail y.val))
    (formConj (n+1) (formAlpha D.frame.normal *
      pull D.frame.tail (matrixForm (D.frame.compress H.val)))) = 0 at h
  rw [map_mul,← pull_conj,← pull_conj,hxy,hH] at h
  exact h

end
end AnisotropicBarriers

namespace AnisotropicBarriers

noncomputable section

private theorem dot_decomposable_mul {d k l : ℕ}
    (u : Fin k → Fin d → ℂ) (v : Fin l → Fin d → ℂ) :
    liDecomposablePositive u * liDecomposablePositive v =
      liDecomposablePositive (Fin.addCases u v) := by
  unfold liDecomposablePositive
  rw [List.ofFn_add,List.prod_append]
  have h (i : Fin k) : Fin.addCases u v (i.castLE (Nat.le_add_right k l)) = u i := by
    rw [show i.castLE (Nat.le_add_right k l) = i.castAdd l from Fin.ext rfl,Fin.addCases_left]
  simp only [h,Fin.addCases_right]

private theorem dot_strong_mul {d k l : ℕ} {A B : FormAlgebra d}
    (ha : A ∈ liPositiveSums d k) (hb : B ∈ liPositiveSums d l) :
    A*B ∈ liPositiveSums d (k+l) := by
  obtain ⟨r,w,u,hw,rfl⟩ := ha
  obtain ⟨s,v,y,hv,rfl⟩ := hb
  let e : Fin r × Fin s ≃ Fin (r*s) := finProdFinEquiv
  let f (i : Fin r × Fin s) := (w i.1*v i.2) •
    liDecomposablePositive (Fin.addCases (u i.1) (y i.2))
  refine ⟨r*s,fun i => w (e.symm i).1*v (e.symm i).2,
    fun i => Fin.addCases (u (e.symm i).1) (y (e.symm i).2),
    fun i => mul_nonneg (hw _) (hv _),?_⟩
  calc
    _ = ∑ i : Fin r, ∑ j : Fin s,
        (w i • liDecomposablePositive (u i)) * (v j • liDecomposablePositive (y j)) := by
      rw [Finset.sum_mul]
      simp only [Finset.mul_sum]
    _ = ∑ i : Fin r × Fin s, f i := by
      rw [Fintype.sum_prod_type]
      apply Finset.sum_congr rfl
      intro i _
      apply Finset.sum_congr rfl
      intro j _
      change (w i • liDecomposablePositive (u i)) * (v j • liDecomposablePositive (y j)) =
        (w i*v j) • liDecomposablePositive (Fin.addCases (u i) (y j))
      have hs (a : ℝ) (z : FormAlgebra d) : a • z = (a:ℂ) • z :=
        RCLike.real_smul_eq_coe_smul (K:=ℂ) a z
      rw [hs (w i),hs (v j),hs (w i*v j),smul_mul_smul_comm,Complex.ofReal_mul,dot_decomposable_mul]
    _ = ∑ i : Fin (r*s), f (e.symm i) := (e.symm.sum_comp f).symm

/-- The restricted head line has nonpositive mixed (1,1) quadratic value.
The proof uses actual strong positivity of the full scalar top form. -/
private theorem dot_head_nonpositive {n : ℕ} {E H : matrixModel (Fin (n+1))}
    {B : List (matrixModel (Fin (n+1)))} (D : LiInteriorDeformation E H B)
    (hE : E.val.PosDef) (hd : B.length+3=n) :
    (liHRRaw n 1 1 D.restricted (matrixForm (D.frame.compress H.val))
      (matrixForm (D.frame.compress H.val))).re ≤ 0 := by
  let U := D.frame
  let E₀ := U.hermitian E
  let H₀ := U.hermitian H
  let W := B.map U.hermitian
  have he : E₀.val.PosDef := U.compress_posDef hE
  have hw := D.good_restrict
  have hhead : liRelativeGood E₀ H₀ [] := by
    refine ⟨by simp; omega,hw.2.1,hw.2.2.1,?_⟩
    intro j hj
    simp at hj
  have hf : D.restricted ∈ liPositiveSums n (B.length+1) := by
    have h := (liStrongPositive E₀ he).1 H₀ W hw
    change wedgePrefix ((H₀::W).map Subtype.val) ∈ liPositiveSums n (B.length+1)
    simpa only [W,List.length_map] using h
  have hh : matrixForm H₀.val ∈ liPositiveSums n 1 := by
    simpa [wedgePrefix] using (liStrongPositive E₀ he).1 H₀ [] hhead
  let Z := D.restricted * matrixForm H₀.val * matrixForm H₀.val
  have hZ : Z ∈ liPositiveSums n n := by
    have h : Z ∈ liPositiveSums n ((B.length+1)+1+1) := dot_strong_mul (dot_strong_mul hf hh) hh
    rwa [show (B.length+1)+1+1=n by omega] at h
  let e : forms n 0 0 := ⟨1, (factors ([] : List (matrixModel (Fin n)))).property⟩
  have h := (((liPure E₀ he).1 (p:=0) Z hZ (by omega)).1 e).1
  have hz : 0 ≤ (formTopCoefficient n Z).re := by
    simpa [liHRRaw,liHRSign,e] using h
  have hs : liHRSign 1 1 = -1 := by norm_num [liHRSign]
  have hreal : formConj n (matrixForm H₀.val) = matrixForm H₀.val :=
    formConj_matrixForm_hermitian H₀
  change (liHRSign 1 1 * formTopCoefficient n
    (D.restricted*matrixForm H₀.val * formConj n (matrixForm H₀.val))).re ≤ 0
  rw [hreal,hs,neg_one_mul,Complex.neg_re]
  exact neg_nonpos.mpr hz

/-- Rank at least two gives a nonzero actual exterior square. A coframe on two
nonzero eigenvectors detects it by the top determinant in dimension two. -/
private theorem dot_head_square_ne_zero {n : ℕ} (H : matrixModel (Fin n))
    (hr : 2 ≤ H.val.rank) : matrixForm H.val * matrixForm H.val ≠ 0 := by
  classical
  let p := H.property
  have hc : 1 < Fintype.card {i // p.eigenvalues i ≠ 0} := by
    rw [← p.rank_eq_card_non_zero_eigs]
    omega
  obtain ⟨i,j,hne⟩ := Fintype.exists_pair_of_one_lt_card hc
  have hij : i.val ≠ j.val := fun h => hne (Subtype.ext h)
  let e : Fin 2 → Fin n := fun k => if k=0 then i.val else j.val
  have he : Function.Injective e := by
    intro a b h
    fin_cases a <;> fin_cases b <;> simp [e,hij,Ne.symm hij] at h ⊢
  let W : Matrix (Fin n) (Fin n) ℂ := p.eigenvectorUnitary
  let Δ := Matrix.diagonal (fun k => (p.eigenvalues k:ℂ))
  have hW : Wᴴ*W=1 := Unitary.star_mul_self_of_mem p.eigenvectorUnitary.property
  have hspec : H.val = W*Δ*Wᴴ := by
    have h := p.spectral_theorem
    rw [Unitary.conjStarAlgAut_apply] at h
    exact h
  have hback : Wᴴ*H.val*W=Δ := by
    rw [hspec,show Wᴴ*(W*Δ*Wᴴ)*W = (Wᴴ*W)*Δ*(Wᴴ*W) by
      simp only [Matrix.mul_assoc],hW,one_mul,mul_one]
  let C : Matrix (Fin 2) (Fin n) ℂ := Wᴴ.submatrix e id
  let D := Matrix.diagonal (fun k => (p.eigenvalues (e k):ℂ))
  have hC : Cᴴ = W.submatrix id e := by
    ext a b
    simp [C,Matrix.conjTranspose_apply,Matrix.submatrix_apply]
  have hCD : C*H.val*Cᴴ=D := by
    rw [hC]
    change (Wᴴ*H.val*W).submatrix e e = D
    rw [hback,Matrix.submatrix_diagonal _ e he]
    rfl
  have hdet : D.det ≠ 0 := by
    change (Matrix.diagonal (fun k : Fin 2 => (p.eigenvalues (e k):ℂ))).det ≠ 0
    rw [Matrix.det_diagonal,Fin.prod_univ_two]
    have hi : (p.eigenvalues i.val:ℂ) ≠ 0 := by exact_mod_cast i.property
    have hj : (p.eigenvalues j.val:ℂ) ≠ 0 := by exact_mod_cast j.property
    simpa [e] using mul_ne_zero hi hj
  intro hzero
  have h := congrArg (pull C) hzero
  rw [map_mul,pull_matrix,hCD,map_zero,← pow_two] at h
  have hd := formDeterminant D
  norm_num [h] at hd
  exact hdet hd

end
end AnisotropicBarriers

namespace AnisotropicBarriers

noncomputable section

open DualInertia

section Index

variable {X : Type*} [NormedAddCommGroup X] [InnerProductSpace ℂ X] [FiniteDimensional ℂ X]
variable {T : X →ₗ[ℂ] X} (hT : T.IsSymmetric)

private theorem dot_weak_of_index_zero (σ : ℝ) (hidx : idx hT σ = 0) (x : X) :
    σ * qr T x ≤ 0 := by
  classical
  have hs : sel hT σ = ∅ := by
    apply Set.eq_empty_iff_forall_notMem.mpr
    intro i hi
    have hp : 0 < (sel hT σ).ncard := (Set.ncard_pos (Set.toFinite _)).mpr ⟨i,hi⟩
    exact hp.ne' hidx
  apply weak hT σ
  apply (memspace hT _ x).mpr
  simp [hs]

private theorem dot_index_zero_of_weak (σ : ℝ) (hq : ∀ x : X, σ * qr T x ≤ 0) :
    idx hT σ = 0 := by
  by_contra hn
  let N := espace hT (sel hT σ)
  have hdim : 0 < finrank ℂ N := by
    rw [show N=espace hT (sel hT σ) from rfl,dimspace]
    exact Nat.pos_of_ne_zero hn
  obtain ⟨x,hx⟩ := Module.finrank_pos_iff_exists_ne_zero.mp hdim
  have hx' : x.val ≠ 0 := fun he => hx (Subtype.ext he)
  exact (not_lt_of_ge (hq x.val)) (strict hT σ x.property hx')

private theorem dot_qr_compress (M : Submodule ℂ X) (x : M) :
    qr (compress T M) x = qr T x.val := by
  simp [qr,compress]

end Index

section Inverse

variable {ι : Type*} [Fintype ι] [DecidableEq ι]

private theorem dot_inverse_nonnegative_on_line_annihilator (D : matrixModel ι)
    (hunit : IsUnit D.val.det) (M : Submodule ℂ (EuclideanSpace ℂ ι))
    (hdim : finrank ℂ M = 1)
    (hindex : idx (Matrix.isSymmetric_toEuclideanLin_iff.mpr D.property) (-1) = 1)
    (hM : ∀ x ∈ M, qr D.val.toEuclideanLin x ≤ 0)
    (u : EuclideanSpace ℂ ι)
    (hu : (riesz (E:=EuclideanSpace ℂ ι)) u ∈ M.dualAnnihilator) :
    0 ≤ qr D.val⁻¹.toEuclideanLin u := by
  let hD : D.val.toEuclideanLin.IsSymmetric :=
    Matrix.isSymmetric_toEuclideanLin_iff.mpr D.property
  let hInv : D.val⁻¹.toEuclideanLin.IsSymmetric :=
    Matrix.isSymmetric_toEuclideanLin_iff.mpr D.property.inv
  have h0 : idx (symm_compress hD M) 1 = 0 := by
    apply dot_index_zero_of_weak
    intro x
    rw [one_mul,dot_qr_compress M x]
    exact hM x.val x.property
  have hinv := inertiaSchur D hunit M
  change dualIndex hInv M.dualAnnihilator (-1) + finrank ℂ M =
    idx hD (-1) + idx (symm_compress hD M) 1 at hinv
  rw [hdim,show idx hD (-1)=1 from hindex,h0,add_zero] at hinv
  have hinv₀ : dualIndex hInv M.dualAnnihilator (-1) = 0 := by omega
  have hind : idx (symm_compress hInv Mᗮ) (-1) = 0 := by
    let M' := M.dualAnnihilator.comap (riesz (E:=EuclideanSpace ℂ ι)).toLinearMap
    have hc : M'=Mᗮ := riesz_comap_ann M
    exact (congrArg (fun A : Submodule ℂ (EuclideanSpace ℂ ι) =>
      idx (symm_compress hInv A) (-1)) hc).symm ▸ hinv₀
  have hue : u ∈ Mᗮ := by
    rw [← riesz_comap_ann]
    exact hu
  let x : Mᗮ := ⟨u,hue⟩
  have h := dot_weak_of_index_zero (symm_compress hInv Mᗮ) (-1) hind x
  rw [dot_qr_compress Mᗮ x,neg_one_mul] at h
  exact neg_nonpos.mp h

private theorem dot_inverse_qr (D : matrixModel ι) (hunit : IsUnit D.val.det)
    (x : EuclideanSpace ℂ ι) :
    qr D.val⁻¹.toEuclideanLin x =
      qr D.val.toEuclideanLin (D.val⁻¹.toEuclideanLin x) := by
  have h : D.val.toEuclideanLin (D.val⁻¹.toEuclideanLin x) = x := by
    rw [← LinearMap.comp_apply, ← Matrix.toLpLin_mul_same,
      Matrix.mul_nonsing_inv _ hunit, Matrix.toLpLin_one,LinearMap.id_apply]
  unfold qr
  rw [h]
  exact inner_re_symm (𝕜:=ℂ) x (D.val⁻¹.toEuclideanLin x)

end Inverse


section Pullback

variable {X Y : Type*} [NormedAddCommGroup X] [InnerProductSpace ℂ X] [FiniteDimensional ℂ X]
variable [NormedAddCommGroup Y] [InnerProductSpace ℂ Y] [FiniteDimensional ℂ Y]
variable {A : X →ₗ[ℂ] X} {D : Y →ₗ[ℂ] Y}

/-- Adding a nonnegative remainder after a linear pullback cannot increase
the number of strict negative eigenvalues. -/
private theorem dot_index_pullback_le (hA : A.IsSymmetric) (hD : D.IsSymmetric)
    (L : X →ₗ[ℂ] Y) (h : ∀ x, qr D (L x) ≤ qr A x) :
    idx hA (-1) ≤ idx hD (-1) := by
  classical
  let S := sel hD (-1)
  let N := espace hA (sel hA (-1))
  let V : N →ₗ[ℂ] (S → ℂ) := LinearMap.pi fun i =>
    (LinearMap.proj i.val).comp ((coord hD).toLinearMap.comp (L.comp N.subtype))
  have hv : Function.Injective V := by
    apply LinearMap.ker_eq_bot.mp
    apply LinearMap.ker_eq_bot'.mpr
    intro x hx
    by_contra hx0
    have hne : x.val ≠ 0 := fun he => hx0 (Subtype.ext he)
    have hnegative := strict hA (-1) x.property hne
    have he : L x.val ∈ espace hD Sᶜ := by
      apply (memspace hD Sᶜ _).mpr
      intro i hi
      have hi' : i∈S := by simpa only [Set.mem_compl_iff,not_not] using hi
      exact congrFun hx ⟨i,hi'⟩
    have hn := weak hD (-1) he
    change 0 < (-1:ℝ) * qr A x.val at hnegative
    change (-1:ℝ) * qr D (L x.val) ≤ 0 at hn
    linarith [h (x : X)]
  have he := LinearMap.finrank_le_finrank_of_injective hv
  rw [Module.finrank_fintype_fun_eq_card] at he
  have hcard : Fintype.card S = S.ncard := by
    rw [Set.ncard_eq_toFinset_card', Set.toFinset_card]
  rw [hcard,show N=espace hA (sel hA (-1)) from rfl,dimspace] at he
  exact he

end Pullback

end
end AnisotropicBarriers

namespace AnisotropicBarriers

noncomputable section

open DualInertia

variable {X : Type*} [NormedAddCommGroup X] [InnerProductSpace ℂ X] [FiniteDimensional ℂ X]
variable {ι κ : Type*} [Fintype ι] [DecidableEq ι] [Fintype κ] [DecidableEq κ]

/-- The actual coordinate inverse of a Hermitian block pulled back along
one Riesz-represented dotted functional. -/
private def dot_inversePart (D : matrixModel ι) (u : X →ₗ[ℂ] EuclideanSpace ℂ ι) :
    X →ₗ[ℂ] X :=
  u.adjoint.comp ((D.val⁻¹).toEuclideanLin.comp u)

private theorem dot_inversePart_symmetric (D : matrixModel ι)
    (u : X →ₗ[ℂ] EuclideanSpace ℂ ι) : (dot_inversePart D u).IsSymmetric := by
  intro x y
  change inner ℂ (u.adjoint ((D.val⁻¹).toEuclideanLin (u x))) y =
    inner ℂ x (u.adjoint ((D.val⁻¹).toEuclideanLin (u y)))
  rw [LinearMap.adjoint_inner_left,LinearMap.adjoint_inner_right]
  exact Matrix.isSymmetric_toEuclideanLin_iff.mpr D.property.inv _ _

private theorem dot_inversePart_qr (D : matrixModel ι)
    (u : X →ₗ[ℂ] EuclideanSpace ℂ ι) (x : X) :
    qr (dot_inversePart D u) x = qr (D.val⁻¹).toEuclideanLin (u x) := by
  unfold qr dot_inversePart
  simp only [LinearMap.comp_apply,LinearMap.adjoint_inner_right]

private def dot_bothInverse (D : matrixModel ι) (G : matrixModel κ)
    (u : X →ₗ[ℂ] EuclideanSpace ℂ ι) (v : X →ₗ[ℂ] EuclideanSpace ℂ κ) :
    X →ₗ[ℂ] X := dot_inversePart D u + dot_inversePart G v

private theorem dot_bothInverse_symmetric (D : matrixModel ι) (G : matrixModel κ)
    (u : X →ₗ[ℂ] EuclideanSpace ℂ ι) (v : X →ₗ[ℂ] EuclideanSpace ℂ κ) :
    (dot_bothInverse D G u v).IsSymmetric :=
  (dot_inversePart_symmetric D u).add (dot_inversePart_symmetric G v)

private theorem dot_bothInverse_qr (D : matrixModel ι) (G : matrixModel κ)
    (u : X →ₗ[ℂ] EuclideanSpace ℂ ι) (v : X →ₗ[ℂ] EuclideanSpace ℂ κ) (x : X) :
    qr (dot_bothInverse D G u v) x =
      qr (D.val⁻¹).toEuclideanLin (u x) + qr (G.val⁻¹).toEuclideanLin (v x) := by
  have h : qr (dot_bothInverse D G u v) x = qr (dot_inversePart D u) x +
      qr (dot_inversePart G v) x := by simp [qr,dot_bothInverse,inner_add_right]
  rw [h,dot_inversePart_qr,dot_inversePart_qr]

end
end AnisotropicBarriers

namespace AnisotropicBarriers

noncomputable section

abbrev LiDottedDomain {n : ℕ} {E H : matrixModel (Fin (n+1))}
    {B : List (matrixModel (Fin (n+1)))} (D : LiInteriorDeformation E H B) (p q : ℕ) :=
  thetaAnnihilator n (p+1) (q+1) D.restricted

section ExactDotted

set_option maxHeartbeats 1000000

variable {n p q : ℕ} {E H : matrixModel (Fin (n+1))}
variable {B : List (matrixModel (Fin (n+1)))}
variable (D : LiInteriorDeformation E H B)

private def dot_inX : LiDottedDomain D p q →ₗ[ℂ] forms (n+1) (p+1) (q+1) :=
  (liInteriorSlotEquiv D).toLinearMap.comp
    ((liInteriorRetained (F:=D.restricted)).comp (LinearMap.inl ℂ _ _))

private def dot_inHol : forms n p (q+1) →ₗ[ℂ] forms (n+1) (p+1) (q+1) :=
  (liInteriorSlotEquiv D).toLinearMap.comp ((liInteriorRetained (F:=D.restricted)).comp
    ((LinearMap.inr ℂ _ _).comp (LinearMap.inl ℂ _ _)))

private def dot_inAnti : forms n (p+1) q →ₗ[ℂ] forms (n+1) (p+1) (q+1) :=
  (liInteriorSlotEquiv D).toLinearMap.comp ((liInteriorRetained (F:=D.restricted)).comp
    ((LinearMap.inr ℂ _ _).comp (LinearMap.inr ℂ _ _)))

def liDottedHol : LiDottedDomain D p q →ₗ[ℂ] forms n p (q+1) →ₗ⋆[ℂ] ℂ :=
  ((((hrRepresentative (p:=p+1) (q:=q+1) D.tangent 1).comp
    (dot_inX (p:=p) (q:=q) D)).flip).comp (dot_inHol (p:=p) (q:=q) D)).flip

def liDottedAnti : LiDottedDomain D p q →ₗ[ℂ] forms n (p+1) q →ₗ⋆[ℂ] ℂ :=
  ((((hrRepresentative (p:=p+1) (q:=q+1) D.tangent 1).comp
    (dot_inX (p:=p) (q:=q) D)).flip).comp (dot_inAnti (p:=p) (q:=q) D)).flip

private theorem dotHol_apply (x : LiDottedDomain D p q) (y : forms n p (q+1)) :
    liDottedHol D x y = liHRRaw (n+1) (p+1) (q+1) D.tangent
      (pull D.frame.tail x.val.val) (formAlpha D.frame.normal * pull D.frame.tail y.val) := by
  change hrRepresentative D.tangent 1 (liInteriorSlotEquiv D (liInteriorRetained (F:=D.restricted) (x,0,0)))
    (liInteriorSlotEquiv D (liInteriorRetained (F:=D.restricted) (0,y,0))) = _
  simp [hrRepresentative,liHRRaw,liInteriorSlotEquiv_apply]

private theorem dotAnti_apply (x : LiDottedDomain D p q) (y : forms n (p+1) q) :
    liDottedAnti D x y = liHRRaw (n+1) (p+1) (q+1) D.tangent
      (pull D.frame.tail x.val.val)
      (formConj (n+1) (formAlpha D.frame.normal) * pull D.frame.tail y.val) := by
  change hrRepresentative D.tangent 1 (liInteriorSlotEquiv D (liInteriorRetained (F:=D.restricted) (x,0,0)))
    (liInteriorSlotEquiv D (liInteriorRetained (F:=D.restricted) (0,0,y))) = _
  simp [hrRepresentative,liHRRaw,liInteriorSlotEquiv_apply]

end ExactDotted

section Quotient

variable {A B : Type*} [AddCommGroup A] [Module ℂ A] [AddCommGroup B] [Module ℂ B]

/-- Descend the exact second, conjugate-linear slot through its radical. -/
private def dot_quotient (P : A →ₗ[ℂ] B →ₗ⋆[ℂ] ℂ)
    (N : Submodule ℂ B) (hN : ∀ x, ∀ y ∈ N, P x y=0) :
    A →ₗ[ℂ] (B ⧸ N) →ₗ⋆[ℂ] ℂ :=
  (P.liftQ₂ ⊥ N bot_le (by
    intro y hy
    apply LinearMap.ext
    intro x
    exact hN x y hy)).comp (Submodule.mkQ ⊥)

private theorem dot_quotient_apply (P : A →ₗ[ℂ] B →ₗ⋆[ℂ] ℂ)
    (N : Submodule ℂ B) (hN : ∀ x, ∀ y ∈ N, P x y=0)
    (x : A) (y : B) :
    dot_quotient P N hN x (Submodule.Quotient.mk y) = P x y := rfl

end Quotient

section Riesz

variable {A Y : Type*} [AddCommGroup A] [Module ℂ A]
variable [NormedAddCommGroup Y] [InnerProductSpace ℂ Y] [FiniteDimensional ℂ Y]

private def dot_conjugate_dual (P : A →ₗ[ℂ] Y →ₗ⋆[ℂ] ℂ) : A →ₗ⋆[ℂ] Module.Dual ℂ Y :=
  LinearMap.mk₂'ₛₗ (starRingEnd ℂ) (RingHom.id ℂ) (fun x y => star (P x y))
    (by intro x z y; simp)
    (by intro c x y; simp [star_mul'])
    (by intro x y z; simp)
    (by intro c x y; simp [star_mul',mul_comm])

private def dot_riesz (P : A →ₗ[ℂ] Y →ₗ⋆[ℂ] ℂ) : A →ₗ[ℂ] Y :=
  (DualInertia.riesz (E:=Y)).symm.toLinearMap.comp (dot_conjugate_dual P)

private theorem dot_riesz_eval (P : A →ₗ[ℂ] Y →ₗ⋆[ℂ] ℂ) (x : A) (y : Y) :
    DualInertia.riesz (dot_riesz P x) y = star (P x y) := by
  change DualInertia.riesz ((DualInertia.riesz (E:=Y)).symm (dot_conjugate_dual P x)) y = _
  rw [LinearEquiv.apply_symm_apply]
  rfl

end Riesz

end
end AnisotropicBarriers

namespace AnisotropicBarriers

noncomputable section

open DualInertia

set_option maxHeartbeats 1500000

variable {n : ℕ} {E H : matrixModel (Fin (n+1))}
variable {B : List (matrixModel (Fin (n+1)))}

abbrev LiDottedIndexType (D : LiInteriorDeformation E H B) (p q : ℕ) :=
  Fin (finrank ℂ (LiDottedDomain D p q))

/-- Coordinates of the actual annihilator slot in (5.4). -/
def liDottedCoordinates (D : LiInteriorDeformation E H B) (p q : ℕ) :
    EuclideanSpace ℂ (LiDottedIndexType D p q) ≃ₗ[ℂ] LiDottedDomain D p q := by
  letI : Module.Finite ℂ (FormAlgebra n) := Module.Finite.of_basis (exteriorFormBasis n)
  letI : Module.Finite ℂ (forms n (p+1) (q+1)) :=
    Module.Finite.of_injective (forms n (p+1) (q+1)).subtype Subtype.val_injective
  letI : Module.Finite ℂ (LiDottedDomain D p q) :=
    Module.Finite.of_injective (LiDottedDomain D p q).subtype Subtype.val_injective
  letI : Module.Free ℂ (LiDottedDomain D p q) := Module.Free.of_divisionRing ℂ (↥(LiDottedDomain D p q))
  let b := Module.finBasis ℂ (LiDottedDomain D p q)
  exact (WithLp.linearEquiv 2 ℂ _).trans b.equivFun.symm

/-- These are exactly the two radical-coupling vanishings already obtained
when forming the Schur complement. -/
structure LiDottedDescent (D : LiInteriorDeformation E H B) (p q : ℕ) : Prop where
  hol : ∀ x : LiDottedDomain D p q, ∀ y ∈ thetaAnnihilator n p (q+1)
      (matrixForm (D.frame.compress H.val)), liDottedHol D x y = 0
  anti : ∀ x : LiDottedDomain D p q, ∀ y ∈ thetaAnnihilator n (p+1) q
      (matrixForm (D.frame.compress H.val)), liDottedAnti D x y = 0

private def dot_transport {A B X Y : Type*}
    [AddCommGroup A] [Module ℂ A] [AddCommGroup B] [Module ℂ B]
    [AddCommGroup X] [Module ℂ X] [AddCommGroup Y] [Module ℂ Y]
    (P : A →ₗ[ℂ] B →ₗ⋆[ℂ] ℂ) (f : X →ₗ[ℂ] A) (g : Y →ₗ[ℂ] B) :
    X →ₗ[ℂ] Y →ₗ⋆[ℂ] ℂ :=
  (((P.comp f).flip).comp g).flip

def liDottedHolRiesz (D : LiInteriorDeformation E H B) (p q : ℕ) (h : LiDottedDescent D p q) :
    EuclideanSpace ℂ (LiDottedIndexType D p q) →ₗ[ℂ] EuclideanSpace ℂ (D.lowerIndexType p (q+1)) :=
  dot_riesz (dot_transport (A:=LiDottedDomain D p q) (B:=D.lowerSpace p (q+1))
    (dot_quotient (A:=LiDottedDomain D p q) (B:=forms n p (q+1)) (liDottedHol D) _ h.hol)
    (liDottedCoordinates D p q).toLinearMap (D.lowerCoordinates p (q+1)).toLinearMap)

def liDottedAntiRiesz (D : LiInteriorDeformation E H B) (p q : ℕ) (h : LiDottedDescent D p q) :
    EuclideanSpace ℂ (LiDottedIndexType D p q) →ₗ[ℂ] EuclideanSpace ℂ (D.lowerIndexType (p+1) q) :=
  dot_riesz (dot_transport (A:=LiDottedDomain D p q) (B:=D.lowerSpace (p+1) q)
    (dot_quotient (A:=LiDottedDomain D p q) (B:=forms n (p+1) q) (liDottedAnti D) _ h.anti)
    (liDottedCoordinates D p q).toLinearMap (D.lowerCoordinates (p+1) q).toLinearMap)

theorem liDottedHolRiesz_mk (D : LiInteriorDeformation E H B) {p q : ℕ}
    (h : LiDottedDescent D p q) (x : EuclideanSpace ℂ (LiDottedIndexType D p q))
    (y : forms n p (q+1)) :
    riesz (liDottedHolRiesz D p q h x) ((D.lowerCoordinates p (q+1)).symm (Submodule.Quotient.mk y)) =
      star (liDottedHol D (liDottedCoordinates D p q x) y) := by
  unfold liDottedHolRiesz
  rw [dot_riesz_eval]
  congr 1
  change dot_quotient (A:=LiDottedDomain D p q) (B:=forms n p (q+1)) (liDottedHol D) _ h.hol
    (liDottedCoordinates D p q x)
    ((D.lowerCoordinates p (q+1)) ((D.lowerCoordinates p (q+1)).symm (Submodule.Quotient.mk y))) = _
  rw [LinearEquiv.apply_symm_apply,dot_quotient_apply]

theorem liDottedAntiRiesz_mk (D : LiInteriorDeformation E H B) {p q : ℕ}
    (h : LiDottedDescent D p q) (x : EuclideanSpace ℂ (LiDottedIndexType D p q))
    (y : forms n (p+1) q) :
    riesz (liDottedAntiRiesz D p q h x) ((D.lowerCoordinates (p+1) q).symm (Submodule.Quotient.mk y)) =
      star (liDottedAnti D (liDottedCoordinates D p q x) y) := by
  unfold liDottedAntiRiesz
  rw [dot_riesz_eval]
  congr 1
  change dot_quotient (A:=LiDottedDomain D p q) (B:=forms n (p+1) q) (liDottedAnti D) _ h.anti
    (liDottedCoordinates D p q x)
    ((D.lowerCoordinates (p+1) q) ((D.lowerCoordinates (p+1) q).symm (Submodule.Quotient.mk y))) = _
  rw [LinearEquiv.apply_symm_apply,dot_quotient_apply]

/-- The joint inverse correction in the actual lower Gram coordinates. -/
def liDottedInverse (D : LiInteriorDeformation E H B) (p q : ℕ) (h : LiDottedDescent D p q) :
    EuclideanSpace ℂ (LiDottedIndexType D p q) →ₗ[ℂ] EuclideanSpace ℂ (LiDottedIndexType D p q) :=
  dot_bothInverse (D.lowerGram p (q+1)) (D.lowerGram (p+1) q)
    (liDottedHolRiesz D p q h) (liDottedAntiRiesz D p q h)

theorem liDottedInverse_symmetric (D : LiInteriorDeformation E H B) {p q : ℕ}
    (h : LiDottedDescent D p q) : (liDottedInverse D p q h).IsSymmetric :=
  dot_bothInverse_symmetric _ _ _ _

theorem liDottedInverse_qr (D : LiInteriorDeformation E H B) {p q : ℕ}
    (h : LiDottedDescent D p q) (x : EuclideanSpace ℂ (LiDottedIndexType D p q)) :
    qr (liDottedInverse D p q h) x =
      qr (D.lowerGram p (q+1)).val⁻¹.toEuclideanLin (liDottedHolRiesz D p q h x) +
        qr (D.lowerGram (p+1) q).val⁻¹.toEuclideanLin (liDottedAntiRiesz D p q h x) :=
  dot_bothInverse_qr _ _ _ _ x

end
end AnisotropicBarriers

namespace AnisotropicBarriers

noncomputable section
open DualInertia

set_option maxHeartbeats 1900000

variable {n : ℕ} {E H : matrixModel (Fin (n+1))}
variable {B : List (matrixModel (Fin (n+1)))}

/-- The first dotted coupling is the exact increment of the retained form. -/
theorem liDottedHol_difference (D : LiInteriorDeformation E H B) {p q : ℕ}
    (x : LiDottedDomain D p q) (y : forms n p (q+1)) :
    liDottedHol D x y =
      liInteriorResidualPair D 1 (x,0,0) (0,y,0) -
      liInteriorResidualPair D 0 (x,0,0) (0,y,0) := by
  have h := liInteriorPair_affine D (p:=p) (q:=q) 1
    (liInteriorRetained (F:=D.restricted) (x,0,0))
    (liInteriorRetained (F:=D.restricted) (0,y,0))
  have hs : liInteriorResidualPair D 1 (x,0,0) (0,y,0) =
      liInteriorResidualPair D 0 (x,0,0) (0,y,0) + liDottedHol D x y := by
    simpa [dotHol_apply,liInteriorSlotEquiv_apply,liInteriorResidualPair_apply] using h
  rw [hs,add_sub_cancel_left]

/-- The second dotted coupling is the exact increment of the retained form. -/
theorem liDottedAnti_difference (D : LiInteriorDeformation E H B) {p q : ℕ}
    (x : LiDottedDomain D p q) (y : forms n (p+1) q) :
    liDottedAnti D x y =
      liInteriorResidualPair D 1 (x,0,0) (0,0,y) -
      liInteriorResidualPair D 0 (x,0,0) (0,0,y) := by
  have h := liInteriorPair_affine D (p:=p) (q:=q) 1
    (liInteriorRetained (F:=D.restricted) (x,0,0))
    (liInteriorRetained (F:=D.restricted) (0,0,y))
  have hs : liInteriorResidualPair D 1 (x,0,0) (0,0,y) =
      liInteriorResidualPair D 0 (x,0,0) (0,0,y) + liDottedAnti D x y := by
    simpa [dotAnti_apply,liInteriorSlotEquiv_apply,liInteriorResidualPair_apply] using h
  rw [hs,add_sub_cancel_left]

private theorem dot_inverse_nonnegative_of_index_zero {ι : Type*} [Fintype ι] [DecidableEq ι]
    (G : matrixModel ι) (hG : G.val.PosDef)
    (hidx : idx (Matrix.isSymmetric_toEuclideanLin_iff.mpr G.property) (-1) = 0)
    (v : EuclideanSpace ℂ ι) : 0 ≤ qr G.val⁻¹.toEuclideanLin v := by
  rw [dot_inverse_qr G ((Matrix.isUnit_iff_isUnit_det _).mp hG.isUnit)]
  simpa only [neg_one_mul,neg_nonpos] using dot_weak_of_index_zero
    (Matrix.isSymmetric_toEuclideanLin_iff.mpr G.property) (-1) hidx
    (G.val⁻¹.toEuclideanLin v)

private def dot_head11 (D : LiInteriorDeformation E H B) : forms n 1 1 :=
  ⟨matrixForm (D.frame.compress H.val), matrixForm_mem_forms _⟩

private theorem dot_qr_smul {X : Type*} [NormedAddCommGroup X] [InnerProductSpace ℂ X]
    (T : X →ₗ[ℂ] X) (c : ℂ) (y : X) :
    qr T (c • y) = Complex.normSq c * qr T y := by
  unfold qr
  rw [map_smul,inner_smul_left,inner_smul_right,← mul_assoc]
  change ((star c * c) * _).re = _
  rw [mul_comm (star c) c]
  change ((c * (starRingEnd ℂ) c) * _).re = _
  rw [Complex.mul_conj,Complex.re_ofReal_mul]

private theorem dot_mixed_inverse_nonnegative (D : LiInteriorDeformation E H B)
    (hE : E.val.PosDef) (hd : B.length+1+2=n)
    (hr : 2 ≤ (D.frame.compress H.val).rank)
    (hunit : IsUnit (D.lowerGram 1 1).val.det)
    (hindex : D.lowerNegativeIndex 1 1 = 1)
    (v : EuclideanSpace ℂ (D.lowerIndexType 1 1))
    (hv : riesz v ((D.lowerCoordinates 1 1).symm (Submodule.Quotient.mk (dot_head11 D))) = 0) :
    0 ≤ qr (D.lowerGram 1 1).val⁻¹.toEuclideanLin v := by
  let y := (D.lowerCoordinates 1 1).symm (Submodule.Quotient.mk (dot_head11 D))
  have hy : y ≠ 0 := by
    refine (D.lowerCoordinates 1 1).symm.map_ne_zero_iff.mpr ?_
    intro hy
    have hm := (Submodule.Quotient.mk_eq_zero _).mp hy
    have hsq := (thetaAnnihilator_mem n 1 1 _ _).mp hm
    exact dot_head_square_ne_zero (D.frame.hermitian H) hr hsq
  let M := Submodule.span ℂ {y}
  have hdim : finrank ℂ M = 1 := finrank_span_singleton hy
  have hy_nonpos : qr (D.lowerGram 1 1).val.toEuclideanLin y ≤ 0 := by
    unfold qr
    change (inner ℂ ((D.lowerCoordinates 1 1).symm (Submodule.Quotient.mk (dot_head11 D)))
      ((D.lowerGram 1 1).val.toEuclideanLin
        ((D.lowerCoordinates 1 1).symm (Submodule.Quotient.mk (dot_head11 D))))).re ≤ 0
    rw [D.lowerGram_mk]
    exact dot_head_nonpositive D hE (by omega)
  apply dot_inverse_nonnegative_on_line_annihilator (D.lowerGram 1 1) hunit M hdim hindex
  · intro x hx
    obtain ⟨c,rfl⟩ := Submodule.mem_span_singleton.mp hx
    rw [dot_qr_smul]
    exact mul_nonpos_of_nonneg_of_nonpos (Complex.normSq_nonneg c) hy_nonpos
  · rw [Submodule.mem_dualAnnihilator]
    intro x hx
    obtain ⟨c,rfl⟩ := Submodule.mem_span_singleton.mp hx
    rw [map_smul,show riesz v y = 0 from hv,smul_zero]

private theorem dot_joint_mixed_bound {X : Type*}
    [NormedAddCommGroup X] [InnerProductSpace ℂ X] [FiniteDimensional ℂ X]
    (D : LiInteriorDeformation E H B) (hE : E.val.PosDef) (hd : B.length+1+2=n)
    (hRank : 2 ≤ H.val.rank)
    (hAnn : thetaAnnihilator n 1 1 D.restricted =
      thetaAnnihilator n 1 1 (matrixForm (D.frame.compress H.val)))
    (hIndex : D.lowerNegativeIndex 1 1 = 1)
    (A : X →ₗ[ℂ] X) (hA : A.IsSymmetric)
    (v : X →ₗ[ℂ] EuclideanSpace ℂ (D.lowerIndexType 1 1))
    (hcomp : ∀ x, qr (D.lowerGram 1 1).val⁻¹.toEuclideanLin (v x) ≤ qr A x)
    (hann : ∀ x, riesz (v x)
      ((D.lowerCoordinates 1 1).symm (Submodule.Quotient.mk (dot_head11 D))) = 0) :
    idx hA (-1) ≤ if (D.frame.compress H.val).rank = 1 then 1 else 0 := by
  have hunit := D.lowerGram_unit (p:=1) (q:=1) (by omega) hAnn
  split_ifs with hr
  · rw [← hIndex]
    apply dot_index_pullback_le hA (Matrix.isSymmetric_toEuclideanLin_iff.mpr (D.lowerGram 1 1).property)
      ((D.lowerGram 1 1).val⁻¹.toEuclideanLin.comp v)
    intro x
    change qr (D.lowerGram 1 1).val.toEuclideanLin
      ((D.lowerGram 1 1).val⁻¹.toEuclideanLin (v x)) ≤ qr A x
    rw [← dot_inverse_qr (D.lowerGram 1 1) hunit]
    exact hcomp x
  · have hr' : 2 ≤ (D.frame.compress H.val).rank := by
      rw [D.rank_restrict] at hr ⊢
      omega
    apply Nat.le_of_eq
    apply dot_index_zero_of_weak hA
    intro x
    rw [neg_one_mul,neg_nonpos]
    exact (dot_mixed_inverse_nonnegative D hE hd hr' hunit hIndex _ (hann x)).trans (hcomp x)

/-- Li's joint dotted inverse negative-index bound on the exact residual domain.
The only mixed lower-degree input is the already established (1,1) identity
and its one negative direction. -/
theorem liInverseNegative_onBlocks (D : LiInteriorDeformation E H B) {p q : ℕ}
    (Q : LiInteriorBlockDecomposition D p q) (hE : E.val.PosDef)
    (hRank : 2 ≤ H.val.rank) (hd : B.length+1+p+q+1=n) (hsmall : p+q≤1)
    (hLower : p+q=1 → thetaAnnihilator n 1 1 D.restricted =
      thetaAnnihilator n 1 1 (matrixForm (D.frame.compress H.val)) ∧
      D.lowerNegativeIndex 1 1 = 1)
    (h : LiDottedDescent D p q) :
    idx (liDottedInverse_symmetric D h) (-1) ≤
      if p+q=1 ∧ (D.frame.compress H.val).rank=1 then 1 else 0 := by
  have cases : (p=0 ∧ q=0) ∨ (p=1 ∧ q=0) ∨ (p=0 ∧ q=1) := by omega
  rcases cases with ⟨rfl,rfl⟩ | ⟨rfl,rfl⟩ | ⟨rfl,rfl⟩
  · simp only [Nat.zero_add,Nat.zero_ne_one,false_and,ite_false]
    obtain ⟨hp,hq,_,_⟩ := D.lowerPureIndices hE (k:=1) (by omega)
    obtain ⟨ip,iq,_⟩ := (liIndexRanks D hE).1 (by omega) Q
    apply Nat.le_of_eq
    apply dot_index_zero_of_weak (liDottedInverse_symmetric D h)
    intro x
    rw [neg_one_mul,neg_nonpos,liDottedInverse_qr D h]
    exact add_nonneg (dot_inverse_nonnegative_of_index_zero _ hq ip _)
      (dot_inverse_nonnegative_of_index_zero _ hp iq _)
  · simp only [Nat.add_zero,true_and]
    obtain ⟨hAnn,hindex⟩ := hLower (by decide)
    obtain ⟨hp,_,_,_⟩ := D.lowerPureIndices hE (k:=2) (by omega)
    have ip := (((liIndexRanks D hE).2 (by omega) hindex).1 Q).1
    apply dot_joint_mixed_bound D hE (by omega) hRank hAnn hindex _ _
      (liDottedHolRiesz D 1 0 h)
    · intro x
      rw [liDottedInverse_qr D h]
      exact le_add_of_nonneg_right (dot_inverse_nonnegative_of_index_zero _ hp ip _)
    · intro x
      rw [liDottedHolRiesz_mk, dotHol_apply]
      simpa only [dot_head11,star_zero] using
        congrArg star (dot_fixed_quotient_test D (liDottedCoordinates D 1 0 x))
  · simp only [Nat.zero_add,true_and]
    obtain ⟨hAnn,hindex⟩ := hLower (by decide)
    obtain ⟨_,hq,_,_⟩ := D.lowerPureIndices hE (k:=2) (by omega)
    have iq := (((liIndexRanks D hE).2 (by omega) hindex).2 Q).1
    apply dot_joint_mixed_bound D hE (by omega) hRank hAnn hindex _ _
      (liDottedAntiRiesz D 0 1 h)
    · intro x
      rw [liDottedInverse_qr D h]
      exact le_add_of_nonneg_left (dot_inverse_nonnegative_of_index_zero _ hq iq _)
    · intro x
      rw [liDottedAntiRiesz_mk, dotAnti_apply]
      simpa only [dot_head11,star_zero] using
        congrArg star (dot_fixed_quotient_test_anti D (liDottedCoordinates D 0 1 x))



theorem liInverseNegative (E H : matrixModel (Fin (n+1))) (hE : E.val.PosDef)
    (B : List (matrixModel (Fin (n+1)))) (hB : liRelativeGood E H B)
    {p q : ℕ} (hRank : 2 ≤ H.val.rank) (hd : B.length+1+p+q+1=n) (hsmall : p+q≤1)
    (hLower : ∀ U : LiRestrictionFrame n,
      liRelativeGood (U.hermitian E) (U.hermitian H) (B.map U.hermitian) →
      thetaAnnihilator n p q (factors ((H::B).map U.hermitian)).val =
        thetaAnnihilator n p q (matrixForm (U.compress H.val))) :
    ∃ D : LiInteriorDeformation E H B, Nonempty (LiInteriorBlockDecomposition D p q) ∧
      ((p+q=1 → thetaAnnihilator n 1 1 D.restricted =
        thetaAnnihilator n 1 1 (matrixForm (D.frame.compress H.val)) ∧
        D.lowerNegativeIndex 1 1 = 1) →
      ∀ h : LiDottedDescent D p q, idx (liDottedInverse_symmetric D h) (-1) ≤
        if p+q=1 ∧ (D.frame.compress H.val).rank=1 then 1 else 0) := by
  obtain ⟨D, ⟨Q⟩⟩ := liHyperbolicBlocks E H hE B hB hRank hd hLower
  exact ⟨D,⟨Q⟩,liInverseNegative_onBlocks D Q hE hRank hd hsmall⟩

/-- The line estimate also applies when the nonzero line is isotropic in an
invertible block with one negative direction. -/
theorem liInverseNegative_isotropic_witness :
    let G := InertiaSchurWitness.testD
    let y := InertiaSchurWitness.testv
    let M := Submodule.span ℂ {y}
    y ≠ 0 ∧ qr G.val.toEuclideanLin y = 0 ∧
      idx (Matrix.isSymmetric_toEuclideanLin_iff.mpr G.property) (-1) = 1 ∧
      ∀ v : EuclideanSpace ℂ (Fin 2), riesz v ∈ M.dualAnnihilator →
        0 ≤ qr G.val⁻¹.toEuclideanLin v := by
  dsimp only
  let G := InertiaSchurWitness.testD
  let y := InertiaSchurWitness.testv
  let T := G.val.toEuclideanLin
  let hT : T.IsSymmetric := Matrix.isSymmetric_toEuclideanLin_iff.mpr G.property
  have hq (v : EuclideanSpace ℂ (Fin 2)) : qr T v = matrixQuadratic G.val v := by
    unfold qr matrixQuadratic T
    rw [EuclideanSpace.inner_eq_star_dotProduct,dotProduct_comm]
    rfl
  have hy : y ≠ 0 := InertiaSchurWitness.testv_ne
  have hy_iso : qr T y = 0 := (hq y).trans InertiaSchurWitness.testiso
  have hneg : idx hT (-1) ≠ 0 := by
    intro hz
    let v : EuclideanSpace ℂ (Fin 2) := WithLp.toLp 2 ![(0 : ℂ),1]
    have h := dot_weak_of_index_zero hT (-1) hz v
    rw [hq v] at h
    norm_num [matrixQuadratic,G,InertiaSchurWitness.testD,v,Matrix.mulVec,dotProduct,Fin.sum_univ_two] at h
  have hpos : idx hT 1 ≠ 0 := by
    intro hz
    let v : EuclideanSpace ℂ (Fin 2) := WithLp.toLp 2 ![(1 : ℂ),0]
    have h := dot_weak_of_index_zero hT 1 hz v
    rw [hq v] at h
    norm_num [matrixQuadratic,G,InertiaSchurWitness.testD,v,Matrix.mulVec,dotProduct,Fin.sum_univ_two] at h
  have hTinj : Function.Injective T := by
    intro a b hab
    have hi := Matrix.mulVec_injective_iff_isUnit.mpr
      ((Matrix.isUnit_iff_isUnit_det _).mpr InertiaSchurWitness.testunit)
    exact (WithLp.ofLp_injective 2) (hi (congrArg WithLp.ofLp hab))
  have hs := ambient_dim hT hTinj
  have hdim : finrank ℂ (EuclideanSpace ℂ (Fin 2)) = 2 := by simp
  change idx hT 1 + idx hT (-1) = finrank ℂ (EuclideanSpace ℂ (Fin 2)) at hs
  rw [hdim] at hs
  have hi : idx hT (-1) = 1 := by omega
  refine ⟨hy,hy_iso,hi,fun v hv => ?_⟩
  apply dot_inverse_nonnegative_on_line_annihilator G InertiaSchurWitness.testunit
    (Submodule.span ℂ {y}) (finrank_span_singleton hy) hi _ v hv
  intro x hx
  obtain ⟨c,rfl⟩ := Submodule.mem_span_singleton.mp hx
  change qr T (c • y) ≤ 0
  rw [dot_qr_smul,hy_iso,mul_zero]

end
end AnisotropicBarriers
