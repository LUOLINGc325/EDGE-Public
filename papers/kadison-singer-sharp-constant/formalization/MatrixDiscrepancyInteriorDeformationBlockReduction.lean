import MatrixDiscrepancyRankDecreasingAdmissibleDeformation
import MatrixDiscrepancyConePreservingHyperplaneRestriction
import MatrixDiscrepancyAnnihilatorExteriorQuotient
import MatrixDiscrepancyInertiaAfterDualAnnihilatorRestriction
import MatrixDiscrepancyRankOnePrefixRestrictionToItsHyperplane
import Mathlib.LinearAlgebra.Projection
import Mathlib.LinearAlgebra.SesquilinearForm.Star
import Mathlib.LinearAlgebra.Basis.Prod

open Matrix
open AnisotropicBarriers.RankOneRestriction
open scoped BigOperators ComplexOrder MatrixOrder

namespace AnisotropicBarriers

noncomputable section

private theorem hyperbolic_triangle_succ (m : ℕ) :
    (m+1)*m/2 = m*(m-1)/2+m := by
  cases m with
  | zero => decide
  | succ m =>
    simp only [Nat.add_sub_cancel]
    have h : (m+1+1)*(m+1) = (m+1)*m + 2*(m+1) := by ring
    rw [h]
    omega

private theorem hyperbolic_hol_sign (p q : ℕ) :
    liHRSign (p+1) q = Complex.I * ((-1:ℂ)^(p+q)) * liHRSign p q := by
  unfold liHRSign
  have hn : p+1+q=p+q+1 := by omega
  have hi : ((↑(p+1):ℤ)-↑q) = ((p:ℤ)-q)+1 := by push_cast; ring
  rw [hn, Nat.add_sub_cancel, hyperbolic_triangle_succ, pow_add, hi,
    zpow_add₀ Complex.I_ne_zero, zpow_one]
  ring

private theorem hyperbolic_anti_sign (p q : ℕ) :
    liHRSign p (q+1) = -Complex.I * ((-1:ℂ)^(p+q)) * liHRSign p q := by
  unfold liHRSign
  have hn : p+(q+1)=p+q+1 := by omega
  have hi : ((p:ℤ)-↑(q+1)) = ((p:ℤ)-q)+(-1) := by push_cast; ring
  rw [hn, Nat.add_sub_cancel, hyperbolic_triangle_succ, pow_add, hi,
    zpow_add₀ Complex.I_ne_zero, _root_.zpow_neg_one, Complex.inv_I]
  ring

private theorem hyperbolic_hol_cancel (p q : ℕ) :
    liHRSign (p+1) q * ((-1:ℂ)^(p+q)) * (-Complex.I) = liHRSign p q := by
  rw [hyperbolic_hol_sign]
  have h : ((-1:ℂ)^(p+q))*((-1:ℂ)^(p+q)) = 1 := by
    rw [← pow_add, (show Even ((p+q)+(p+q)) from ⟨p+q,rfl⟩).neg_one_pow]
  calc
    _ = (Complex.I * (-Complex.I)) *
          (((-1:ℂ)^(p+q))*((-1:ℂ)^(p+q))) * liHRSign p q := by ring
    _ = _ := by simp [h,Complex.I_mul_I]

private theorem hyperbolic_anti_cancel (p q : ℕ) :
    liHRSign p (q+1) * ((-1:ℂ)^(p+q)) * Complex.I = liHRSign p q := by
  rw [hyperbolic_anti_sign]
  have h : ((-1:ℂ)^(p+q))*((-1:ℂ)^(p+q)) = 1 := by
    rw [← pow_add, (show Even ((p+q)+(p+q)) from ⟨p+q,rfl⟩).neg_one_pow]
  calc
    _ = ((-Complex.I)*Complex.I) *
          (((-1:ℂ)^(p+q))*((-1:ℂ)^(p+q))) * liHRSign p q := by ring
    _ = _ := by simp [h,Complex.I_mul_I]

private theorem hyperbolic_even_comm {d r p q : ℕ} {x y : FormAlgebra d}
    (hx : x ∈ forms d r r) (hy : y ∈ forms d p q) : x*y = y*x := by
  have h : Even ((p+q)*(r+r)) := (show Even (r+r) from ⟨r,rfl⟩).mul_left _
  simpa only [h.neg_one_pow,one_smul] using forms_graded_comm hx hy

private theorem hyperbolic_mul_normal {n : ℕ} (U : LiRestrictionFrame n) :
    formAlpha U.normal * formConj (n+1) (formAlpha U.normal) =
      (-Complex.I) • matrixForm U.normalForm.val := by
  rw [normal_rankOne, ← hyperplaneRankOne_matrix, hyperplaneRankOne, smul_smul]
  simp [Complex.I_mul_I]

private theorem hyperbolic_mul_normal_rev {n : ℕ} (U : LiRestrictionFrame n) :
    formConj (n+1) (formAlpha U.normal) * formAlpha U.normal =
      Complex.I • matrixForm U.normalForm.val := by
  have ha : formAlpha U.normal ∈ forms (n+1) 1 0 :=
    Submodule.sum_mem _ (fun i _ => Submodule.smul_mem _ _ (dz_mem_forms i))
  have hb := formAlpha_conj_mem U.normal
  have h := forms_graded_comm hb ha
  rw [hyperbolic_mul_normal U] at h
  simpa [smul_smul] using h

private theorem hyperbolic_slot_pair {n r p q a b : ℕ} (U : LiRestrictionFrame n)
    (Ω z : FormAlgebra (n+1)) (hΩ : Ω ∈ forms (n+1) r r) (hz : z ∈ forms (n+1) a b)
    (hab : a+b=1) (hdegree : r+p+q=n) (c : ℂ)
    (hK : z * formConj (n+1) z = c • matrixForm U.normalForm.val)
    (hsign : liHRSign (p+a) (q+b) * (-1:ℂ)^(p+q) * c = liHRSign p q)
    (x y : forms n p q) :
    liHRRaw (n+1) (p+a) (q+b) Ω (z*pull U.tail x.val) (z*pull U.tail y.val) =
      liHRRaw n p q (restrict U Ω) x.val y.val := by
  let A := pull U.tail x.val
  let B := pull U.tail y.val
  let za := formConj (n+1) z
  let Bb := formConj (n+1) B
  let K := matrixForm U.normalForm.val
  have hA : A ∈ forms (n+1) p q := pull_mem U.tail x.property
  have hB : B ∈ forms (n+1) p q := pull_mem U.tail y.property
  have hBb : Bb ∈ forms (n+1) q p := formConj_mem_forms hB
  have hza : za ∈ forms (n+1) b a := formConj_mem_forms hz
  have hcomm : A*za = (-1:ℂ)^(p+q) • (za*A) := by
    have he : b+a = 1 := by omega
    simpa only [he,one_mul] using forms_graded_comm hA hza
  have hΩK : Ω*K=K*Ω := hyperbolic_even_comm hΩ (matrixForm_mem_forms _)
  have htopgrade : Ω*A*Bb ∈ forms (n+1) n n := by
    have hf := wedge_mem_forms (wedge_mem_forms hΩ hA) hBb
    rwa [show r+p+q=n from hdegree, show r+q+p=n by omega] at hf
  have hprod : Ω*(z*A)*(za*Bb) = ((-1:ℂ)^(p+q)*c) • (K*(Ω*A*Bb)) := by
    calc
      Ω*(z*A)*(za*Bb) = Ω*z*(A*za)*Bb := by simp only [mul_assoc]
      _ = ((-1:ℂ)^(p+q)) • (Ω*(z*za)*A*Bb) := by
        rw [hcomm,mul_smul_comm,smul_mul_assoc]
        simp only [mul_assoc]
      _ = ((-1:ℂ)^(p+q)*c) • (K*(Ω*A*Bb)) := by
        rw [show z*za=c • K from hK,mul_smul_comm,smul_mul_assoc,smul_mul_assoc,
          smul_smul,hΩK]
        simp only [mul_assoc]
  have htop := restrict_top U U.normalForm (c := 1) (by norm_num)
    (by simp) (Ω*A*Bb) htopgrade
  simp only [Complex.ofReal_one,one_mul] at htop
  have hformconj : restrict U Bb = formConj n y.val := by
    rw [show Bb = formConj (n+1) (pull U.tail y.val) from rfl,
      show restrict U = pull U.tailᴴ from rfl,pull_conj,
      show pull U.tailᴴ (pull U.tail y.val)=y.val from restrict_section U y.val]
  unfold liHRRaw
  change liHRSign (p+a) (q+b) * formTopCoefficient (n+1) (Ω*(z*A)*formConj (n+1) (z*B)) = _
  rw [map_mul (formConj (n+1)) z B]
  change liHRSign (p+a) (q+b) * formTopCoefficient (n+1) (Ω*(z*A)*(za*Bb)) = _
  rw [hprod,map_smul,smul_eq_mul,htop,← mul_assoc,← mul_assoc,hsign]
  simp only [map_mul,show restrict U A = x.val from restrict_section U x.val,hformconj]

private theorem hyperbolic_hol_pair {n r p q : ℕ} (U : LiRestrictionFrame n)
    (Ω : FormAlgebra (n+1)) (hΩ : Ω ∈ forms (n+1) r r) (hdegree : r+p+q=n)
    (x y : forms n p q) :
    liHRRaw (n+1) (p+1) q Ω (formAlpha U.normal * pull U.tail x.val)
      (formAlpha U.normal * pull U.tail y.val) = liHRRaw n p q (restrict U Ω) x.val y.val := by
  have hz : formAlpha U.normal ∈ forms (n+1) 1 0 :=
    Submodule.sum_mem _ (fun i _ => Submodule.smul_mem _ _ (dz_mem_forms i))
  exact hyperbolic_slot_pair U Ω _ hΩ hz (by decide) hdegree (-Complex.I)
    (hyperbolic_mul_normal U) (hyperbolic_hol_cancel p q) x y

private theorem hyperbolic_anti_pair {n r p q : ℕ} (U : LiRestrictionFrame n)
    (Ω : FormAlgebra (n+1)) (hΩ : Ω ∈ forms (n+1) r r) (hdegree : r+p+q=n)
    (x y : forms n p q) :
    liHRRaw (n+1) p (q+1) Ω (formConj (n+1) (formAlpha U.normal) * pull U.tail x.val)
      (formConj (n+1) (formAlpha U.normal) * pull U.tail y.val) =
      liHRRaw n p q (restrict U Ω) x.val y.val := by
  have hK : formConj (n+1) (formAlpha U.normal) *
      formConj (n+1) (formConj (n+1) (formAlpha U.normal)) =
        Complex.I • matrixForm U.normalForm.val := by
    rw [formConj_involutive]
    exact hyperbolic_mul_normal_rev U
  exact hyperbolic_slot_pair U Ω _ hΩ (formAlpha_conj_mem U.normal) (by decide) hdegree
    Complex.I hK (hyperbolic_anti_cancel p q) x y

private theorem hyperbolic_alpha_mem {d : ℕ} (u : Fin d → ℂ) :
    formAlpha u ∈ forms d 1 0 :=
  Submodule.sum_mem _ (fun i _ => Submodule.smul_mem _ _ (dz_mem_forms i))

private theorem hyperbolic_alpha_sq {d : ℕ} (u : Fin d → ℂ) :
    formAlpha u * formAlpha u = 0 := by
  let x : FormVectors d := ∑ i, u i • holVector i
  have hx : ExteriorAlgebra.ι ℂ x = formAlpha u := by
    simp only [x,map_sum,map_smul,holVector,formAlpha,dz]
  rw [← hx, ExteriorAlgebra.ι_sq_zero]

private theorem hyperbolic_bar_sq {d : ℕ} (u : Fin d → ℂ) :
    formConj d (formAlpha u) * formConj d (formAlpha u) = 0 := by
  rw [← map_mul,hyperbolic_alpha_sq,map_zero]

private theorem hyperbolic_hol_anti_pair_zero {n p q : ℕ} (U : LiRestrictionFrame n)
    (Ω : FormAlgebra (n+1)) (x : forms n p (q+1)) (y : forms n (p+1) q) :
    liHRRaw (n+1) (p+1) (q+1) Ω (formAlpha U.normal * pull U.tail x.val)
      (formConj (n+1) (formAlpha U.normal) * pull U.tail y.val) = 0 := by
  let z := formAlpha U.normal
  let A := pull U.tail x.val
  let B := formConj (n+1) (pull U.tail y.val)
  have hA : A ∈ forms (n+1) p (q+1) := pull_mem U.tail x.property
  have hz := hyperbolic_alpha_mem U.normal
  have hcomm : A*z = (-1:ℂ)^(p+(q+1)) • (z*A) := by
    simpa only [add_zero,one_mul] using forms_graded_comm hA hz
  have hz2 : z*z=0 := hyperbolic_alpha_sq U.normal
  have hzero : Ω*(z*A)*(z*B)=0 := by
    calc
      Ω*(z*A)*(z*B) = Ω*z*(A*z)*B := by simp only [mul_assoc]
      _ = (-1:ℂ)^(p+(q+1)) • (Ω*(z*z)*A*B) := by
        rw [hcomm,mul_smul_comm,smul_mul_assoc]
        simp only [mul_assoc]
      _ = 0 := by simp [hz2]
  rw [liHRRaw, map_mul (formConj (n+1)), formConj_involutive]
  change _ * formTopCoefficient (n+1) (Ω*(z*A)*(z*B)) = 0
  simp [hzero]

private theorem hyperbolic_anti_hol_pair_zero {n p q : ℕ} (U : LiRestrictionFrame n)
    (Ω : FormAlgebra (n+1)) (x : forms n (p+1) q) (y : forms n p (q+1)) :
    liHRRaw (n+1) (p+1) (q+1) Ω (formConj (n+1) (formAlpha U.normal) * pull U.tail x.val)
      (formAlpha U.normal * pull U.tail y.val) = 0 := by
  let z := formConj (n+1) (formAlpha U.normal)
  let A := pull U.tail x.val
  let B := formConj (n+1) (pull U.tail y.val)
  have hA : A ∈ forms (n+1) (p+1) q := pull_mem U.tail x.property
  have hz := formAlpha_conj_mem U.normal
  have hcomm : A*z = (-1:ℂ)^((p+1)+q) • (z*A) := by
    simpa only [zero_add,one_mul] using forms_graded_comm hA hz
  have hz2 : z*z=0 := hyperbolic_bar_sq U.normal
  have hzero : Ω*(z*A)*(z*B)=0 := by
    calc
      Ω*(z*A)*(z*B) = Ω*z*(A*z)*B := by simp only [mul_assoc]
      _ = (-1:ℂ)^((p+1)+q) • (Ω*(z*z)*A*B) := by
        rw [hcomm,mul_smul_comm,smul_mul_assoc]
        simp only [mul_assoc]
      _ = 0 := by simp [hz2]
  rw [liHRRaw, map_mul (formConj (n+1))]
  change _ * formTopCoefficient (n+1) (Ω*(z*A)*(z*B)) = 0
  simp [hzero]

private def hyperbolic_stdTail (n : ℕ) : Matrix (Fin (n+1)) (Fin n) ℂ :=
  (1 : Matrix (Fin (n+1)) (Fin (n+1)) ℂ).submatrix id Fin.succ

private def hyperbolic_raise (n : ℕ) : FormLabel n ↪ FormLabel (n+1) where
  toFun i := i.succ.succ
  inj' := fun _ _ h => Fin.succ_injective _ (Fin.succ_injective _ h)

private def hyperbolic_lower {n : ℕ} (s : Finset (FormLabel (n+1))) : Finset (FormLabel n) :=
  Finset.univ.filter fun i => hyperbolic_raise n i ∈ s

private theorem hyperbolic_raise_dz {n : ℕ} (i : Fin n) :
    hyperbolic_raise n (dzLabel i) = dzLabel i.succ := by
  apply Fin.ext
  change 2 * i.val + 1 + 1 = 2 * (i.val + 1)
  omega

private theorem hyperbolic_raise_dbar {n : ℕ} (i : Fin n) :
    hyperbolic_raise n (dbarLabel i) = dbarLabel i.succ := by
  apply Fin.ext
  change 2 * i.val + 1 + 1 + 1 = 2 * (i.val + 1) + 1
  omega

private theorem hyperbolic_stdTail_dz {n : ℕ} (i : Fin n) :
    pull (hyperbolic_stdTail n) (dz i) = dz i.succ := by
  rw [pull_dz,Finset.sum_eq_single i.succ]
  · simp [hyperbolic_stdTail,Matrix.submatrix_apply,Matrix.one_apply,id_eq]
  · intro j hj hj'
    simp [hyperbolic_stdTail,Matrix.submatrix_apply,hj']
  · simp

private theorem hyperbolic_stdTail_dbar {n : ℕ} (i : Fin n) :
    pull (hyperbolic_stdTail n) (dbar i) = dbar i.succ := by
  rw [pull_dbar,Finset.sum_eq_single i.succ]
  · simp [hyperbolic_stdTail,Matrix.submatrix_apply,Matrix.one_apply,id_eq]
  · intro j hj hj'
    simp [hyperbolic_stdTail,Matrix.submatrix_apply,hj']
  · simp

private theorem hyperbolic_stdTail_label {n : ℕ} (i : FormLabel n) :
    pull (hyperbolic_stdTail n) (labelGenerator i) = labelGenerator (hyperbolic_raise n i) := by
  rcases h : formLabelSplit n i with j | j
  · have hi : i = dzLabel j := (formLabelSplit n).injective (h.trans (formLabelSplit_dz _).symm)
    subst i
    rw [hyperbolic_raise_dz]
    exact hyperbolic_stdTail_dz j
  · have hi : i = dbarLabel j := (formLabelSplit n).injective (h.trans (formLabelSplit_dbar _).symm)
    subst i
    rw [hyperbolic_raise_dbar]
    exact hyperbolic_stdTail_dbar j

private theorem hyperbolic_masked_tail {n : ℕ} (s : Finset (FormLabel (n+1))) (i : FormLabel n) :
    pull (hyperbolic_stdTail n) (maskedLabel (hyperbolic_lower s) i) =
      maskedLabel s (hyperbolic_raise n i) := by
  have hmem : i ∈ hyperbolic_lower s ↔ hyperbolic_raise n i ∈ s := by simp [hyperbolic_lower]
  by_cases h : hyperbolic_raise n i ∈ s
  · simp [maskedLabel,h,hmem.mpr h,hyperbolic_stdTail_label]
  · have h' : i ∉ hyperbolic_lower s := fun hi => h (hmem.mp hi)
    simp [maskedLabel,h,h']

private theorem hyperbolic_basis_split {n : ℕ} (s : Finset (FormLabel (n+1))) :
    exteriorFormBasis (n+1) s =
      maskedLabel s (dzLabel 0) * maskedLabel s (dbarLabel 0) *
        pull (hyperbolic_stdTail n) (exteriorFormBasis n (hyperbolic_lower s)) := by
  rw [← maskedLabels_product s,← maskedLabels_product (hyperbolic_lower s), map_list_prod]
  rw [List.map_ofFn]
  have hd : (0 : Fin (2*n+1+1)) = dzLabel (0:Fin (n+1)) := rfl
  have hb : (0 : Fin (2*n+1)).succ = dbarLabel (0:Fin (n+1)) := rfl
  rw [List.ofFn_succ,List.ofFn_succ,List.prod_cons,List.prod_cons]
  simp only [hd,hb,Function.comp_def,hyperbolic_masked_tail,mul_assoc]
  rfl


private theorem hyperbolic_degree {n : ℕ} (s : Finset (FormLabel (n+1))) (a : ℕ) :
    (s.filter fun i => i.val % 2 = a).card =
      (if (0 : FormLabel (n+1)) ∈ s ∧ 0 = a then 1 else 0) +
      (if (0 : Fin (2*n+1)).succ ∈ s ∧ 1 = a then 1 else 0) +
      ((hyperbolic_lower s).filter fun i => i.val % 2 = a).card := by
  classical
  have hs : s.filter (fun i => i.val % 2 = a) =
      Finset.univ.filter (fun i : FormLabel (n+1) => i ∈ s ∧ i.val % 2 = a) := by
    ext i
    simp
  let P : Fin (2*n+1+1) → Prop := fun i => i ∈ s ∧ i.val % 2 = a
  have hp₁ := Fin.card_filter_univ_succ' P
  have hp₂ := Fin.card_filter_univ_succ' (fun i : Fin (2*n+1) => P i.succ)
  rw [hs]
  change (Finset.univ.filter P).card = _
  rw [hp₁, hp₂, ← Nat.add_assoc]
  congr 1
  congr 1
  ext i
  simp only [Finset.mem_filter, Finset.mem_univ, true_and]
  change i.succ.succ ∈ s ∧ (i.val + 1 + 1) % 2 = a ↔
    i ∈ hyperbolic_lower s ∧ i.val % 2 = a
  have h : (i.val + 1 + 1) % 2 = i.val % 2 := by omega
  rw [h]
  simp only [hyperbolic_lower, Finset.mem_filter, Finset.mem_univ, true_and]
  rfl

private theorem hyperbolic_degrees {n : ℕ} (s : Finset (FormLabel (n+1))) :
    formHolomorphicDegree s =
      (if dzLabel (0 : Fin (n+1)) ∈ s then 1 else 0) +
        formHolomorphicDegree (hyperbolic_lower s) ∧
    formAntiholomorphicDegree s =
      (if dbarLabel (0 : Fin (n+1)) ∈ s then 1 else 0) +
        formAntiholomorphicDegree (hyperbolic_lower s) := by
  have hd : (0 : Fin (2*n+1+1)) = dzLabel (0:Fin (n+1)) := rfl
  have hb : (0 : Fin (2*n+1)).succ = dbarLabel (0:Fin (n+1)) := rfl
  exact ⟨by simpa [formHolomorphicDegree,hd] using hyperbolic_degree s 0,
    by simpa [formAntiholomorphicDegree,hb] using hyperbolic_degree s 1⟩


/-- The actual PSD direction of rank one has a normal column followed by a
unitary tangent coframe. -/
private theorem hyperbolic_normal_frame {n : ℕ} (K : matrixModel (Fin (n+1)))
    (hK : K.val.PosSemidef) (hr : K.val.rank = 1) :
    ∃ (U : LiRestrictionFrame n) (b : ℝ), 0 < b ∧ K.val = (b:ℂ) • U.normalForm.val := by
  classical
  let p := hK.isHermitian
  have hc : Fintype.card {i // p.eigenvalues i ≠ 0} = 1 :=
    p.rank_eq_card_non_zero_eigs.symm.trans hr
  obtain ⟨i⟩ : Nonempty {i // p.eigenvalues i ≠ 0} :=
    Fintype.card_pos_iff.mp (by rw [hc]; decide)
  have hother (j : Fin (n+1)) (hj : j ≠ i.val) : p.eigenvalues j = 0 := by
    by_contra hn
    exact hj (congrArg Subtype.val (Fintype.card_le_one_iff.mp hc.le ⟨j,hn⟩ i))
  let e := Equiv.swap (0 : Fin (n+1)) i.val
  let W : Matrix (Fin (n+1)) (Fin (n+1)) ℂ := p.eigenvectorUnitary
  have hW : Wᴴ * W = 1 := Unitary.star_mul_self_of_mem p.eigenvectorUnitary.property
  let D := Matrix.diagonal (fun i => (p.eigenvalues i : ℂ))
  have hspec : K.val = W * D * Wᴴ := by
    have h := p.spectral_theorem
    rw [Unitary.conjStarAlgAut_apply] at h
    exact h
  have hback : Wᴴ * K.val * W = D := by
    rw [hspec, show Wᴴ * (W * D * Wᴴ) * W = (Wᴴ * W) * D * (Wᴴ * W) by
      simp only [Matrix.mul_assoc], hW, one_mul, mul_one]
  let C := W.submatrix id e
  have hC : Cᴴ * C = 1 := by
    change (Wᴴ * W).submatrix e e = 1
    rw [hW, Matrix.submatrix_one e e.injective]
  let U : LiRestrictionFrame n := ⟨C,hC,mul_eq_one_comm.mp hC⟩
  let b := p.eigenvalues i.val
  refine ⟨U,b,lt_of_le_of_ne (hK.eigenvalues_nonneg _) i.property.symm,?_⟩
  have hd : U.matrixᴴ * K.val * U.matrix = (b:ℂ) • Matrix.single 0 0 1 := by
    change (Wᴴ * K.val * W).submatrix e e = _
    rw [hback, Matrix.submatrix_diagonal _ e e.injective, Matrix.smul_single,
      smul_eq_mul, mul_one, ← Matrix.diagonal_single]
    congr 1
    funext j
    have he0 : e 0 = i.val := Equiv.swap_apply_left _ _
    by_cases hj : j = 0
    · subst j
      simp [he0,b]
    · have he : e j ≠ i.val := fun h => hj (e.injective (h.trans he0.symm))
      simp [hother _ he,hj]
  have h := congrArg (fun Q : Matrix (Fin (n+1)) (Fin (n+1)) ℂ => U.matrix * Q * U.matrixᴴ) hd
  change U.matrix * (U.matrixᴴ * K.val * U.matrix) * U.matrixᴴ =
    U.matrix * ((b:ℂ) • Matrix.single 0 0 1) * U.matrixᴴ at h
  rw [show U.matrix * (U.matrixᴴ * K.val * U.matrix) * U.matrixᴴ =
    (U.matrix * U.matrixᴴ) * K.val * (U.matrix * U.matrixᴴ) by
      simp only [Matrix.mul_assoc], U.right, one_mul, mul_one, Matrix.mul_smul, Matrix.smul_mul] at h
  have hn := congrArg (fun Q : Matrix (Fin (n+1)) (Fin (n+1)) ℂ => U.matrix * Q * U.matrixᴴ)
    U.normalForm_adapted
  change U.matrix * (U.matrixᴴ * U.normalForm.val * U.matrix) * U.matrixᴴ =
    U.matrix * Matrix.single 0 0 1 * U.matrixᴴ at hn
  rw [show U.matrix * (U.matrixᴴ * U.normalForm.val * U.matrix) * U.matrixᴴ =
    (U.matrix * U.matrixᴴ) * U.normalForm.val * (U.matrix * U.matrixᴴ) by
      simp only [Matrix.mul_assoc], U.right, one_mul, mul_one] at hn
  rwa [← hn] at h

private theorem hyperbolic_rank_compression {n : ℕ} (U : LiRestrictionFrame n)
    {H : Matrix (Fin (n+1)) (Fin (n+1)) ℂ} (hH : H.PosSemidef) :
    H.rank ≤ (U.compress H).rank + 1 := by
  classical
  obtain ⟨X,hX⟩ := CStarAlgebra.nonneg_iff_eq_star_mul_self.mp hH.nonneg
  change H = Xᴴ * X at hX
  have htail : U.tail.rank = n := by
    rw [← Matrix.rank_conjTranspose_mul_self, U.tail_isometry, Matrix.rank_one, Fintype.card_fin]
  have hmul := Matrix.rank_mul_ge X U.tail
  rw [htail,Fintype.card_fin] at hmul
  rw [hX, Matrix.rank_conjTranspose_mul_self, U.compress_eq,
    show U.tailᴴ * (Xᴴ * X) * U.tail = (X * U.tail)ᴴ * (X * U.tail) by
      rw [Matrix.conjTranspose_mul]; simp only [Matrix.mul_assoc],
    Matrix.rank_conjTranspose_mul_self]
  omega


private theorem hyperbolic_move_compress {n : ℕ} (U : LiRestrictionFrame n)
    (H R : matrixModel (Fin (n+1))) (hR : U.compress R.val = 0) (t : ℝ) :
    U.hermitian (liRankSplitMove H R t) = U.hermitian H := by
  apply Subtype.ext
  change U.compress (H.val + (t:ℂ) • R.val) = U.compress H.val
  rw [map_add, map_smul, hR, smul_zero, add_zero]

private theorem hyperbolic_suffix_compress {n : ℕ} (U : LiRestrictionFrame n)
    (B : List (matrixModel (Fin (n+1)))) (a : List ℝ) (K : matrixModel (Fin (n+1)))
    (hK : U.compress K.val = 0) (t : ℝ) (ha : a.length = B.length) :
    (liRankSplitSuffix B a K t).map U.hermitian = B.map U.hermitian := by
  induction B generalizing a with
  | nil => simp [liRankSplitSuffix]
  | cons V B ih =>
    have hne : a ≠ [] := by
      intro he
      simp [he] at ha
    obtain ⟨c,a,rfl⟩ := List.exists_cons_of_ne_nil hne
    simp only [List.length_cons, Nat.succ.injEq] at ha
    simp only [liRankSplitSuffix,List.zipWith_cons_cons,List.map_cons]
    rw [hyperbolic_move_compress U V K hK]
    exact congrArg (U.hermitian V :: ·) (ih a ha)


/-- Two unitary charts on the same geometric hyperplane have proportional conormals. -/
private theorem hyperbolic_proportional_normal {n : ℕ} (U V : LiRestrictionFrame n)
    (hW : hyperplaneSpace U.normal = hyperplaneSpace V.normal) :
    ∃ c : ℂ, c ≠ 0 ∧ V.normal = c • U.normal := by
  let w : Fin (n+1) → ℂ := fun i => star (U.normal i)
  let f := hyperplaneNormal U.normal
  let g := hyperplaneNormal V.normal
  have hw : f w = 1 := by
    have he := congrFun (congrFun U.left 0) 0
    change (U.matrixᴴ * U.matrix) 0 0 = (1 : Matrix (Fin (n+1)) (Fin (n+1)) ℂ) 0 0 at he
    simpa [f,w,hyperplaneNormal,LiRestrictionFrame.normal,Matrix.mul_apply,
      Matrix.conjTranspose_apply,mul_comm] using he
  let c := g w
  have he (v : Fin (n+1) → ℂ) : g v = c * f v := by
    have h₀ : f (v - f v • w) = 0 := by
      rw [map_sub,map_smul,hw,smul_eq_mul,mul_one,sub_self]
    have h₁ : v - f v • w ∈ hyperplaneSpace U.normal := h₀
    rw [hW] at h₁
    change g (v - f v • w) = 0 at h₁
    simpa only [map_sub,map_smul,smul_eq_mul,sub_eq_zero,mul_comm,c] using h₁
  have hv : V.normal = c • U.normal := by
    ext i
    have h := he (Pi.single i 1)
    simpa [f,g,hyperplaneNormal,Pi.single_apply,mul_ite] using h
  refine ⟨c,?_,hv⟩
  intro hc
  exact (RankOneRestriction.normal_ne_zero V) (by rw [hv,hc,zero_smul])

private theorem hyperbolic_reframe_normal {n : ℕ} (U V : LiRestrictionFrame n)
    (hW : hyperplaneSpace U.normal = hyperplaneSpace V.normal)
    (K : matrixModel (Fin (n+1))) {b : ℝ} (hb : 0 < b)
    (hK : K.val = (b:ℂ) • U.normalForm.val) :
    ∃ c : ℝ, 0 < c ∧ K.val = (c:ℂ) • V.normalForm.val := by
  obtain ⟨z,hz,hV⟩ := hyperbolic_proportional_normal U V hW
  have hr : V.normalForm.val = (Complex.normSq z:ℂ) • U.normalForm.val := by
    rw [normal_rankOne,normal_rankOne,hV]
    apply Matrix.ext
    intro i j
    simp only [rankOneMatrix,Matrix.vecMulVec_apply,Pi.star_apply,Matrix.smul_apply,
      Pi.smul_apply,smul_eq_mul,star_mul']
    rw [← Complex.mul_conj]
    change (z*U.normal i) * (star z*star (U.normal j)) =
      (z*star z)*(U.normal i*star (U.normal j))
    ring
  have hpos : 0 < Complex.normSq z := Complex.normSq_pos.mpr hz
  have hn : ((Complex.normSq z:ℝ):ℂ) ≠ 0 := by exact_mod_cast hpos.ne'
  refine ⟨b / Complex.normSq z,div_pos hb hpos,?_⟩
  rw [hK,hr,smul_smul,Complex.ofReal_div,div_mul_cancel₀ _ hn]

private theorem hyperbolic_frame_restriction {n : ℕ}
    (U : LiRestrictionFrame n) (H R K : matrixModel (Fin (n+1))) {b : ℝ}
    (hb : 0 < b) (hKn : K.val = (b:ℂ) • U.normalForm.val)
    (B : List (matrixModel (Fin (n+1)))) (a : List ℝ) (ha : a.length = B.length)
    (hH : H.val.PosSemidef) (hKR : matrixForm R.val * matrixForm K.val = 0)
    (hminus : (liRankSplitMove H R (-1)).val.rank = H.val.rank - 1) :
    (U.compress H.val).rank = H.val.rank - 1 ∧
      ∀ t : ℝ, restrict U (factors (liRankSplitMove H R t :: liRankSplitSuffix B a K t)).val =
        (factors ((H::B).map U.hermitian)).val := by
  have hR0 : restrict U (matrixForm R.val) = 0 := by
    apply (restrict_kernel U K hb hKn _).mpr
    rwa [matrixForms_commute]
  rw [restrict_matrix] at hR0
  have hR : U.compress R.val = 0 :=
    matrixForm_injective (by simpa [matrixForm] using hR0)
  have hK0 : U.compress K.val = 0 := by
    rw [hKn,map_smul,rankOneNormal_compress_zero,smul_zero]
  have hm := congrArg Subtype.val (hyperbolic_move_compress U H R hR (-1))
  change U.compress (liRankSplitMove H R (-1)).val = U.compress H.val at hm
  have hu : (U.compress H.val).rank ≤ H.val.rank - 1 := by
    rw [← hm,U.compress_eq,← hminus]
    exact (Matrix.rank_mul_le_left _ _).trans (Matrix.rank_mul_le_right _ _)
  have hl := hyperbolic_rank_compression U hH
  refine ⟨by omega,fun t => ?_⟩
  rw [restrict_factors,List.map_cons,List.map_cons,hyperbolic_move_compress U H R hR,
    hyperbolic_suffix_compress U B a K hK0 t ha]



private theorem hyperbolic_fixed_restriction {n : ℕ}
    (E H R K : matrixModel (Fin (n+1))) (hE : E.val.PosDef)
    (B : List (matrixModel (Fin (n+1)))) (a : List ℝ) (ha : a.length = B.length)
    (hB : liRelativeGood E H B) (hlen : B.length + 1 ≤ n) (hrank : 2 ≤ H.val.rank)
    (hK : K.val.PosSemidef) (hrK : K.val.rank = 1)
    (hKR : matrixForm R.val * matrixForm K.val = 0)
    (hminus : (liRankSplitMove H R (-1)).val.rank = H.val.rank - 1) :
    ∃ (U : LiRestrictionFrame n) (b : ℝ), 0 < b ∧ K.val = (b:ℂ) • U.normalForm.val ∧
      (U.compress H.val).rank = H.val.rank - 1 ∧
      liRelativeGood (U.hermitian E) (U.hermitian H) (B.map U.hermitian) ∧
      ∀ t : ℝ, restrict U (factors (liRankSplitMove H R t :: liRankSplitSuffix B a K t)).val =
        (factors ((H::B).map U.hermitian)).val := by
  obtain ⟨U,b,hb,hKn⟩ := hyperbolic_normal_frame K hK hrK
  have hran := (hyperbolic_frame_restriction U H R K hb hKn B a ha hB.2.1 hKR hminus).1
  have hn : U.compress H.val ≠ 0 := by
    intro hz
    rw [hz,Matrix.rank_zero] at hran
    omega
  let W := formHyperplaneOfNormal ⟨U.normal,RankOneRestriction.normal_ne_zero U⟩
  have hres : hyperplaneRestriction W.carrier (matrixForm H.val) ≠ 0 := by
    intro hz
    change hyperplaneRestriction (hyperplaneSpace U.normal) (matrixForm H.val) = 0 at hz
    have hc := chart_restriction U (matrixForm H.val)
    rw [hz,map_zero,restrict_matrix] at hc
    have he : matrixForm (U.compress H.val) = matrixForm 0 := by
      simpa [matrixForm] using hc.symm
    exact hn (matrixForm_injective he)
  let P : liPrefixModel (n+1) := ⟨E,hE,[],by simp⟩
  obtain ⟨V,hV,hgood⟩ := (liRestrict P (by change 0 ≤ n; omega)).2 H B hlen hB W hres
  have hsame : hyperplaneSpace U.normal = hyperplaneSpace V.normal := hV.symm
  obtain ⟨c,hc,hVn⟩ := hyperbolic_reframe_normal U V hsame K hb hKn
  obtain ⟨hr,hfix⟩ := hyperbolic_frame_restriction V H R K hc hVn B a ha hB.2.1 hKR hminus
  exact ⟨V,c,hc,hVn,hr,hgood,hfix⟩

private theorem hyperbolic_standard_slots {n p q : ℕ} {X : FormAlgebra (n+1)}
    (hX : X ∈ forms (n+1) (p+1) (q+1)) :
    ∃ (x : forms n (p+1) (q+1)) (u : forms n p (q+1)) (v : forms n (p+1) q)
      (z : forms n p q),
      X = pull (hyperbolic_stdTail n) x.val + dz 0 * pull (hyperbolic_stdTail n) u.val +
          dbar 0 * pull (hyperbolic_stdTail n) v.val +
          (dz 0 * dbar 0) * pull (hyperbolic_stdTail n) z.val := by
  classical
  refine Submodule.span_induction ?_ ?_ ?_ ?_ hX
  · rintro _ ⟨⟨s,hhol,hanti⟩,rfl⟩
    have hlow := exteriorFormBasis_mem_forms (hyperbolic_lower s)
    have hd := (hyperbolic_degrees s).1
    have hb := (hyperbolic_degrees s).2
    rw [hhol] at hd
    rw [hanti] at hb
    change ∃ (x : forms n (p+1) (q+1)) (u : forms n p (q+1))
      (v : forms n (p+1) q) (z : forms n p q),
      exteriorFormBasis (n+1) s = pull (hyperbolic_stdTail n) x.val +
        dz 0 * pull (hyperbolic_stdTail n) u.val + dbar 0 * pull (hyperbolic_stdTail n) v.val +
        (dz 0 * dbar 0) * pull (hyperbolic_stdTail n) z.val
    rw [hyperbolic_basis_split s]
    by_cases h₀ : dzLabel (0:Fin (n+1)) ∈ s <;>
      by_cases h₁ : dbarLabel (0:Fin (n+1)) ∈ s
    · have hh : formHolomorphicDegree (hyperbolic_lower s) = p := by simp [h₀] at hd; omega
      have ha : formAntiholomorphicDegree (hyperbolic_lower s) = q := by simp [h₁] at hb; omega
      refine ⟨0,0,0,⟨_,hh ▸ ha ▸ hlow⟩,?_⟩
      simp [maskedLabel,h₀,h₁,labelGenerator,dz,dbar]
    · have hh : formHolomorphicDegree (hyperbolic_lower s) = p := by simp [h₀] at hd; omega
      have ha : formAntiholomorphicDegree (hyperbolic_lower s) = q+1 := by simpa [h₁] using hb.symm
      refine ⟨0,⟨_,hh ▸ ha ▸ hlow⟩,0,0,?_⟩
      simp [maskedLabel,h₀,h₁,labelGenerator,dz]
    · have hh : formHolomorphicDegree (hyperbolic_lower s) = p+1 := by simpa [h₀] using hd.symm
      have ha : formAntiholomorphicDegree (hyperbolic_lower s) = q := by simp [h₁] at hb; omega
      refine ⟨0,0,⟨_,hh ▸ ha ▸ hlow⟩,0,?_⟩
      simp [maskedLabel,h₀,h₁,labelGenerator,dbar]
    · have hh : formHolomorphicDegree (hyperbolic_lower s) = p+1 := by simpa [h₀] using hd.symm
      have ha : formAntiholomorphicDegree (hyperbolic_lower s) = q+1 := by simpa [h₁] using hb.symm
      refine ⟨⟨_,hh ▸ ha ▸ hlow⟩,0,0,0,?_⟩
      simp [maskedLabel,h₀,h₁]
  · exact ⟨0,0,0,0,by simp⟩
  · rintro _ _ hX hY ⟨x,u,v,z,rfl⟩ ⟨x',u',v',z',rfl⟩
    refine ⟨x+x',u+u',v+v',z+z',?_⟩
    simp only [Submodule.coe_add,map_add,mul_add]
    abel
  · rintro c _ hX ⟨x,u,v,z,rfl⟩
    refine ⟨c • x,c • u,c • v,c • z,?_⟩
    simp only [Submodule.coe_smul,map_smul,mul_smul_comm,smul_add]

private theorem hyperbolic_tail_coframe {n : ℕ} (U : LiRestrictionFrame n) :
    U.matrix * hyperbolic_stdTail n = U.tail := by
  ext i j
  rw [Matrix.mul_apply,Finset.sum_eq_single j.succ]
  · simp [hyperbolic_stdTail,Matrix.submatrix_apply,Matrix.one_apply,LiRestrictionFrame.tail]
  · intro k hk hkj
    simp [hyperbolic_stdTail,Matrix.submatrix_apply,hkj]
  · simp

private theorem hyperbolic_actual_slots {n p q : ℕ} (U : LiRestrictionFrame n)
    (K : matrixModel (Fin (n+1))) {b : ℝ} (hb : 0 < b)
    (hK : K.val = (b:ℂ) • U.normalForm.val)
    (X : forms (n+1) (p+1) (q+1)) :
    ∃ (x : forms n (p+1) (q+1)) (u : forms n p (q+1)) (v : forms n (p+1) q)
      (z : forms n p q),
      X.val = pull U.tail x.val + formAlpha U.normal * pull U.tail u.val +
        formConj (n+1) (formAlpha U.normal) * pull U.tail v.val +
        matrixForm K.val * pull U.tail z.val := by
  obtain ⟨x,u,v,z,h⟩ := hyperbolic_standard_slots (pull_mem U.matrixᴴ X.property)
  have h' := congrArg (pull U.matrix) h
  have ha : pull U.matrix (dz 0) = formAlpha U.normal := pull_dz U.matrix 0
  have hbar : pull U.matrix (dbar 0) = formConj (n+1) (formAlpha U.normal) := by
    rw [← formConj_dz,pull_conj,ha]
  rw [(pull_leftInverse U.right) X.val] at h'
  simp only [map_add,map_mul,pull_comp,hyperbolic_tail_coframe,ha,hbar,
    hyperbolic_mul_normal] at h'
  let c : ℂ := -(Complex.I) / (b:ℂ)
  refine ⟨x,u,v,c • z,?_⟩
  rw [h', hK, matrixForm_smul]
  simp only [Submodule.coe_smul,map_smul,mul_smul_comm,smul_mul_assoc,smul_smul]
  have hbc : (b:ℂ) ≠ 0 := by exact_mod_cast hb.ne'
  have hc : c * (b:ℂ) = -Complex.I := div_mul_cancel₀ _ hbc
  rw [hc]


private theorem hyperbolic_both_product {n r p q : ℕ} (U : LiRestrictionFrame n)
    (Ω : FormAlgebra (n+1)) (hΩ : Ω ∈ forms (n+1) r r)
    (K : matrixModel (Fin (n+1))) {b : ℝ} (hb : 0 < b)
    (hK : K.val = (b:ℂ) • U.normalForm.val) (z : forms n p q) :
    Ω * (matrixForm K.val * pull U.tail z.val) =
      matrixForm K.val * pull U.tail (restrict U Ω * z.val) := by
  have hr : restrict U (Ω - pull U.tail (restrict U Ω)) = 0 := by
    rw [map_sub,restrict_section,sub_self]
  have hh := (restrict_kernel U K hb hK _).mp hr
  rw [mul_sub,sub_eq_zero] at hh
  rw [← mul_assoc, hyperbolic_even_comm hΩ (matrixForm_mem_forms _), hh, map_mul]
  simp only [mul_assoc]

private theorem hyperbolic_both_pair {n r p q : ℕ} (U : LiRestrictionFrame n)
    (Ω : FormAlgebra (n+1)) (hΩ : Ω ∈ forms (n+1) r r)
    (K : matrixModel (Fin (n+1))) {b : ℝ} (hb : 0 < b)
    (hK : K.val = (b:ℂ) • U.normalForm.val) (hdeg : r+p+q+1=n)
    (z : forms n p q) (x : forms n (p+1) (q+1)) :
    liHRRaw (n+1) (p+1) (q+1) Ω
        (matrixForm K.val * pull U.tail z.val) (pull U.tail x.val) =
      (b:ℂ) * liHRSign (p+1) (q+1) *
        formTopCoefficient n (restrict U Ω * z.val * formConj n x.val) := by
  let F := restrict U Ω
  let w := F * z.val * formConj n x.val
  have hF : F ∈ forms n r r := pull_mem U.tailᴴ hΩ
  have hw : w ∈ forms n n n := by
    have hm := wedge_mem_forms (wedge_mem_forms hF z.property) (formConj_mem_forms x.property)
    rw [show r+p+(q+1)=n by omega,show r+q+(p+1)=n by omega] at hm
    exact hm
  unfold liHRRaw
  rw [hyperbolic_both_product U Ω hΩ K hb hK z,← pull_conj, mul_assoc,← map_mul]
  change liHRSign (p+1) (q+1) * formTopCoefficient (n+1)
    (matrixForm K.val * pull U.tail w) = _
  rw [restrict_top U K hb hK _ (pull_mem U.tail hw),restrict_section]
  ring

private theorem hyperbolic_both_annihilates {n : ℕ} (U : LiRestrictionFrame n)
    (K : matrixModel (Fin (n+1))) {b : ℝ} (hK : K.val = (b:ℂ) • U.normalForm.val) :
    let a := formAlpha U.normal
    let y := formConj (n+1) a
    matrixForm K.val * a = 0 ∧ matrixForm K.val * y = 0 := by
  dsimp
  let a := formAlpha U.normal
  let y := formConj (n+1) a
  have hk : matrixForm U.normalForm.val = Complex.I • (a*y) := by
    rw [show a*y = -Complex.I • matrixForm U.normalForm.val from hyperbolic_mul_normal U,
      smul_smul]
    simp [Complex.I_mul_I]
  have hcon : (a*y)*a = 0 := by
    rw [mul_assoc,show y*a = Complex.I • matrixForm U.normalForm.val from hyperbolic_mul_normal_rev U,
      hk, mul_smul_comm, mul_smul_comm,← mul_assoc,show a*a=0 from hyperbolic_alpha_sq U.normal]
    simp
  have hbar : (a*y)*y = 0 := by
    rw [mul_assoc,show y*y=0 from hyperbolic_bar_sq U.normal,mul_zero]
  rw [hK,matrixForm_smul,hk]
  simp only [smul_mul_assoc]
  exact ⟨by rw [hcon]; simp,by rw [hbar]; simp⟩

private theorem hyperbolic_both_pair_zero {n p q : ℕ} (U : LiRestrictionFrame n)
    (Ω : FormAlgebra (n+1)) (K : matrixModel (Fin (n+1)))
    (z : forms n p q) (e w : FormAlgebra (n+1))
    (he : matrixForm K.val * formConj (n+1) e = 0) :
    liHRRaw (n+1) (p+1) (q+1) Ω (matrixForm K.val * pull U.tail z.val) (e*w) = 0 := by
  have hcomm := hyperbolic_even_comm (matrixForm_mem_forms K.val) (pull_mem U.tail z.property)
  unfold liHRRaw
  rw [map_mul (formConj (n+1)) e w]
  have hh : Ω*(matrixForm K.val*pull U.tail z.val)*
      (formConj (n+1) e*formConj (n+1) w) =
      (Ω*pull U.tail z.val)*(matrixForm K.val*formConj (n+1) e)*formConj (n+1) w := by
    rw [hcomm]
    simp only [mul_assoc]
  rw [hh,he,mul_zero,zero_mul,map_zero,mul_zero]


private def hyperbolic_contract {d : ℕ} (i : FormLabel d) :
    FormAlgebra d →ₗ[ℂ] FormAlgebra d :=
  CliffordAlgebra.contractLeft (Q:=0) (Finsupp.lapply i)

private theorem hyperbolic_contract_generator {d : ℕ} (i j : FormLabel d) (w : FormAlgebra d) :
    hyperbolic_contract i (labelGenerator j * w) =
      (if j = i then (1 : ℂ) else 0) • w - labelGenerator j * hyperbolic_contract i w := by
  simp [hyperbolic_contract,labelGenerator,ExteriorAlgebra.ι,
    CliffordAlgebra.contractLeft_ι_mul,Finsupp.single_apply]

private theorem hyperbolic_contract_tail {n : ℕ} (i : FormLabel (n+1))
    (hi : ∀ j : FormLabel n, hyperbolic_raise n j ≠ i) (w : FormAlgebra n) :
    hyperbolic_contract i (pull (hyperbolic_stdTail n) w) = 0 := by
  let T := hyperbolic_stdTail n
  let f : Module.Dual ℂ (FormVectors (n+1)) := Finsupp.lapply i
  have hf : f.comp (onVectors T) = 0 := by
    apply (Finsupp.basisSingleOne : Module.Basis (FormLabel n) ℂ (FormVectors n)).ext
    intro j
    have h := hyperbolic_stdTail_label j
    change pull T (ExteriorAlgebra.ι ℂ (Finsupp.single j 1)) =
      ExteriorAlgebra.ι ℂ (Finsupp.single (hyperbolic_raise n j) 1) at h
    rw [show pull T = ExteriorAlgebra.map (onVectors T) from rfl,ExteriorAlgebra.map_apply_ι] at h
    have hv := (ExteriorAlgebra.ι_inj _ _ _).mp h
    change f (onVectors T (Finsupp.single j 1)) = 0
    rw [hv]
    simp [f,hi j]
  induction w using CliffordAlgebra.left_induction with
  | algebraMap c =>
    rw [AlgHom.commutes]
    exact CliffordAlgebra.contractLeft_algebraMap _ _ _
  | add w₁ w₂ ih₁ ih₂ => simp only [map_add,ih₁,ih₂,add_zero]
  | ι_mul w v ih =>
    change hyperbolic_contract i (pull T (ExteriorAlgebra.ι ℂ v * w)) = 0
    rw [map_mul,show pull T = ExteriorAlgebra.map (onVectors T) from rfl,ExteriorAlgebra.map_apply_ι]
    change CliffordAlgebra.contractLeft (Q:=0) f
      (CliffordAlgebra.ι _ (onVectors T v) * (pull T w)) = 0
    have hfv : f (onVectors T v) = 0 := LinearMap.congr_fun hf v
    rw [CliffordAlgebra.contractLeft_ι_mul,hfv,show
      CliffordAlgebra.contractLeft (Q:=0) f (pull T w) = 0 from ih]
    simp

private theorem hyperbolic_tail_injective (n : ℕ) :
    Function.Injective (pull (hyperbolic_stdTail n)) := by
  let U : LiRestrictionFrame n := ⟨1,by simp,by simp⟩
  exact (pull_leftInverse U.tail_isometry).injective

private theorem hyperbolic_standard_slots_injective {n : ℕ} (x u v z : FormAlgebra n)
    (h : pull (hyperbolic_stdTail n) x + dz 0 * pull (hyperbolic_stdTail n) u +
        dbar 0 * pull (hyperbolic_stdTail n) v +
        (dz 0 * dbar 0) * pull (hyperbolic_stdTail n) z = 0) :
    x = 0 ∧ u = 0 ∧ v = 0 ∧ z = 0 := by
  let i : FormLabel (n+1) := dzLabel 0
  let j : FormLabel (n+1) := dbarLabel 0
  have hij : i ≠ j := by
    intro h
    have hh := congrArg Fin.val h
    change 0 = 1 at hh
    omega
  have hi (a : FormLabel n) : hyperbolic_raise n a ≠ i := by
    intro h
    have hh := congrArg Fin.val h
    change a.val+1+1=0 at hh
    omega
  have hj (a : FormLabel n) : hyperbolic_raise n a ≠ j := by
    intro h
    have hh := congrArg Fin.val h
    change a.val+1+1=1 at hh
    omega
  let T := hyperbolic_stdTail n
  have ha (w : FormAlgebra n) : hyperbolic_contract i (pull T w) = 0 :=
    hyperbolic_contract_tail i hi w
  have hb (w : FormAlgebra n) : hyperbolic_contract j (pull T w) = 0 :=
    hyperbolic_contract_tail j hj w
  change pull T x + labelGenerator i * pull T u + labelGenerator j * pull T v +
    (labelGenerator i * labelGenerator j) * pull T z = 0 at h
  have hu := congrArg (hyperbolic_contract i) h
  rw [map_zero] at hu
  change hyperbolic_contract i (pull T x + labelGenerator i * pull T u +
    labelGenerator j * pull T v + (labelGenerator i * labelGenerator j) * pull T z) = 0 at hu
  simp [mul_assoc,hyperbolic_contract_generator,ha,Ne.symm hij] at hu
  have hz := congrArg (hyperbolic_contract j) hu
  simp [hb,hyperbolic_contract_generator] at hz
  have hzero := hyperbolic_tail_injective n
  have hz' : z = 0 := hzero (by simpa [T] using hz)
  subst z
  simp only [map_zero,mul_zero,add_zero] at hu h
  have hu' : u = 0 := hzero (by simpa [T] using hu)
  subst u
  simp only [map_zero,mul_zero,add_zero] at h
  have hv := congrArg (hyperbolic_contract j) h
  simp [hb,hyperbolic_contract_generator] at hv
  have hv' : v = 0 := hzero (by simpa [T] using hv)
  subst v
  simp only [map_zero,mul_zero,add_zero] at h
  exact ⟨hzero (by simpa [T] using h),rfl,rfl,rfl⟩


private theorem hyperbolic_both_kernel {n r p q : ℕ} (U : LiRestrictionFrame n)
    (Ω : FormAlgebra (n+1)) (hΩ : Ω ∈ forms (n+1) r r)
    (K : matrixModel (Fin (n+1))) {b : ℝ} (hb : 0 < b)
    (hK : K.val = (b:ℂ) • U.normalForm.val) (hdeg : r+p+q+1=n)
    (z : forms n p q) :
    (∀ x : forms n (p+1) (q+1), liHRRaw (n+1) (p+1) (q+1) Ω
      (matrixForm K.val * pull U.tail z.val) (pull U.tail x.val) = 0) ↔
    z ∈ thetaAnnihilator n p q (restrict U Ω) := by
  have hF : restrict U Ω ∈ forms n r r := pull_mem U.tailᴴ hΩ
  have hh := thetaAnnihilator_iff_topTests (restrict U Ω) hF z
  rw [show n-(r+p)=q+1 by omega,show n-(r+q)=p+1 by omega] at hh
  constructor
  · intro hz
    apply hh.mpr
    intro y hy
    let x : forms n (p+1) (q+1) := ⟨formConj n y,formConj_mem_forms hy⟩
    have hx := hz x
    rw [hyperbolic_both_pair U Ω hΩ K hb hK hdeg z x,
      show formConj n x.val = y from formConj_involutive n y] at hx
    have hbc : (b:ℂ) ≠ 0 := by exact_mod_cast hb.ne'
    have hsign : liHRSign (p+1) (q+1) ≠ 0 := by
      unfold liHRSign
      exact mul_ne_zero (zpow_ne_zero _ Complex.I_ne_zero) (pow_ne_zero _ (by norm_num))
    exact (mul_eq_zero.mp hx).resolve_left (mul_ne_zero hbc hsign)
  · intro hz x
    rw [hyperbolic_both_pair U Ω hΩ K hb hK hdeg,
      hh.mp hz _ (formConj_mem_forms x.property),mul_zero]

private theorem hyperbolic_both_radical {n r p q : ℕ} (U : LiRestrictionFrame n)
    (Ω : FormAlgebra (n+1)) (hΩ : Ω ∈ forms (n+1) r r)
    (K : matrixModel (Fin (n+1))) {b : ℝ} (hb : 0 < b)
    (hK : K.val = (b:ℂ) • U.normalForm.val)
    (z : forms n p q) (hz : z ∈ thetaAnnihilator n p q (restrict U Ω))
    (w : FormAlgebra (n+1)) :
    liHRRaw (n+1) (p+1) (q+1) Ω (matrixForm K.val * pull U.tail z.val) w = 0 := by
  have he := (thetaAnnihilator_mem n p q (restrict U Ω) z).mp hz
  rw [liHRRaw,hyperbolic_both_product U Ω hΩ K hb hK,he,map_zero,mul_zero,
    zero_mul,map_zero,mul_zero]


private theorem hyperbolic_actual_slots_injective {n : ℕ} (U : LiRestrictionFrame n)
    (K : matrixModel (Fin (n+1))) {b : ℝ} (hb : 0 < b)
    (hK : K.val = (b:ℂ) • U.normalForm.val)
    (x u v z : FormAlgebra n)
    (h : pull U.tail x + formAlpha U.normal * pull U.tail u +
      formConj (n+1) (formAlpha U.normal) * pull U.tail v + matrixForm K.val * pull U.tail z = 0) :
    x = 0 ∧ u = 0 ∧ v = 0 ∧ z = 0 := by
  let S := hyperbolic_stdTail n
  let a := formAlpha U.normal
  let y := formConj (n+1) a
  have ha : pull U.matrix (dz 0) = a := pull_dz U.matrix 0
  have hy : pull U.matrix (dbar 0) = y := by rw [← formConj_dz,pull_conj,ha]
  have ht (w : FormAlgebra n) : pull U.matrix (pull S w) = pull U.tail w := by
    rw [pull_comp,hyperbolic_tail_coframe]
  have h₁ (w : FormAlgebra n) : pull U.matrixᴴ (pull U.tail w) = pull S w := by
    rw [← ht w]
    exact (pull_leftInverse U.left) _
  have h₂ : pull U.matrixᴴ a = dz 0 := by
    rw [← ha]
    exact (pull_leftInverse U.left) _
  have h₃ : pull U.matrixᴴ y = dbar 0 := by
    rw [← hy]
    exact (pull_leftInverse U.left) _
  let c := (b:ℂ) * Complex.I
  have hN : matrixForm K.val = c • (a*y) := by
    have hs : matrixForm U.normalForm.val = Complex.I • (a*y) := by
      rw [show a*y = -Complex.I • matrixForm U.normalForm.val from hyperbolic_mul_normal U,
        smul_smul]
      simp [Complex.I_mul_I]
    rw [hK,matrixForm_smul,hs,smul_smul]
  change pull U.tail x + a * pull U.tail u + y * pull U.tail v +
    matrixForm K.val * pull U.tail z = 0 at h
  have hh := congrArg (pull U.matrixᴴ) h
  rw [map_zero] at hh
  rw [hN] at hh
  simp only [map_add,map_mul,map_smul,h₁,h₂,h₃,smul_mul_assoc] at hh
  have hh' : pull S x + dz 0 * pull S u + dbar 0 * pull S v +
    (dz 0 * dbar 0) * pull S (c • z) = 0 := by
    rwa [map_smul,mul_smul_comm]
  obtain ⟨hx,hu,hv,hz⟩ := hyperbolic_standard_slots_injective x u v (c • z) hh'
  have hb' : (b:ℂ) ≠ 0 := by exact_mod_cast hb.ne'
  exact ⟨hx,hu,hv,(smul_eq_zero.mp hz).resolve_left (mul_ne_zero hb' Complex.I_ne_zero)⟩

private abbrev HyperbolicSlots (n p q : ℕ) :=
  forms n (p+1) (q+1) × forms n p (q+1) × forms n (p+1) q × forms n p q

private def hyperbolic_slotMap {n p q : ℕ} (U : LiRestrictionFrame n)
    (K : matrixModel (Fin (n+1))) : HyperbolicSlots n p q →ₗ[ℂ] forms (n+1) (p+1) (q+1) where
  toFun x :=
    ⟨pull U.tail x.1.val + formAlpha U.normal * pull U.tail x.2.1.val +
      formConj (n+1) (formAlpha U.normal) * pull U.tail x.2.2.1.val +
      matrixForm K.val * pull U.tail x.2.2.2.val, by
        have hx := pull_mem U.tail x.1.property
        have hu := wedge_mem_forms (hyperbolic_alpha_mem U.normal) (pull_mem U.tail x.2.1.property)
        have hv := wedge_mem_forms (formAlpha_conj_mem U.normal) (pull_mem U.tail x.2.2.1.property)
        have hz := wedge_mem_forms (matrixForm_mem_forms K.val) (pull_mem U.tail x.2.2.2.property)
        have hu' : formAlpha U.normal * pull U.tail x.2.1.val ∈ forms (n+1) (p+1) (q+1) := by
          simpa only [zero_add,Nat.add_comm 1 p] using hu
        have hv' : formConj (n+1) (formAlpha U.normal) * pull U.tail x.2.2.1.val ∈
            forms (n+1) (p+1) (q+1) := by
          simpa only [zero_add,Nat.add_comm 1 q] using hv
        have hz' : matrixForm K.val * pull U.tail x.2.2.2.val ∈ forms (n+1) (p+1) (q+1) := by
          simpa only [Nat.add_comm 1 p,Nat.add_comm 1 q] using hz
        exact Submodule.add_mem _ (Submodule.add_mem _ (Submodule.add_mem _ hx hu') hv') hz'⟩
  map_add' x y := by
    apply Subtype.ext
    simp only [Prod.fst_add,Prod.snd_add,Submodule.coe_add,map_add,mul_add]
    abel
  map_smul' c x := by
    apply Subtype.ext
    simp only [Prod.smul_fst,Prod.smul_snd,Submodule.coe_smul,map_smul,mul_smul_comm,smul_add,
      RingHom.id_apply]

/-- The four genuine summands of the bidegree in a unitary normal-tangent coframe. -/
private def hyperbolic_slotEquiv {n p q : ℕ} (U : LiRestrictionFrame n)
    (K : matrixModel (Fin (n+1))) {b : ℝ} (hb : 0 < b)
    (hK : K.val = (b:ℂ) • U.normalForm.val) :
    HyperbolicSlots n p q ≃ₗ[ℂ] forms (n+1) (p+1) (q+1) :=
  LinearEquiv.ofBijective (hyperbolic_slotMap U K) ⟨by
    apply (LinearMap.ker_eq_bot).mp
    apply LinearMap.ker_eq_bot'.mpr
    rintro ⟨x,u,v,z⟩ hz
    have hh := congrArg Subtype.val hz
    change pull U.tail x.val + formAlpha U.normal * pull U.tail u.val +
      formConj (n+1) (formAlpha U.normal) * pull U.tail v.val +
      matrixForm K.val * pull U.tail z.val = 0 at hh
    obtain ⟨h₁,h₂,h₃,h₄⟩ := hyperbolic_actual_slots_injective U K hb hK _ _ _ _ hh
    exact Prod.ext (Subtype.ext h₁) (Prod.ext (Subtype.ext h₂) (Prod.ext (Subtype.ext h₃) (Subtype.ext h₄))),
    by
      intro x
      obtain ⟨a,u,v,z,hh⟩ := hyperbolic_actual_slots U K hb hK x
      exact ⟨⟨a,u,v,z⟩,Subtype.ext hh.symm⟩⟩


private theorem hyperbolic_HRSign_ne_zero (p q : ℕ) : liHRSign p q ≠ 0 := by
  unfold liHRSign
  exact mul_ne_zero (zpow_ne_zero _ Complex.I_ne_zero) (pow_ne_zero _ (by norm_num))

/-- The common kernel in the tangent bidegree is the actual annihilator of
the restricted product, by complementary exterior duality. -/
private theorem hyperbolic_neither_kernel {n r p q : ℕ} (U : LiRestrictionFrame n)
    (Ω : FormAlgebra (n+1)) (hΩ : Ω ∈ forms (n+1) r r) (hreal : formConj (n+1) Ω = Ω)
    (K : matrixModel (Fin (n+1))) {b : ℝ} (hb : 0 < b)
    (hK : K.val = (b:ℂ) • U.normalForm.val) (hdeg : r+p+q+1=n)
    (x : forms n (p+1) (q+1)) :
    (∀ z : forms n p q, liHRRaw (n+1) (p+1) (q+1) Ω
      (matrixForm K.val * pull U.tail z.val) (pull U.tail x.val) = 0) ↔
      x ∈ thetaAnnihilator n (p+1) (q+1) (restrict U Ω) := by
  let F := restrict U Ω
  let u := formConj n x.val
  have hu : u ∈ forms n (q+1) (p+1) := formConj_mem_forms x.property
  have hF : F ∈ forms n r r := pull_mem U.tailᴴ hΩ
  have hf : formConj n F = F := by
    change formConj n (pull U.tailᴴ Ω) = _
    rw [← pull_conj,hreal]; rfl
  have he : F * u = 0 ↔ F * x.val = 0 := by
    have hcon : formConj n (F*u) = F*x.val := by
      rw [map_mul,hf,show formConj n u = x.val from formConj_involutive n x.val]
    constructor
    · intro h
      rw [← hcon,h,map_zero]
    · intro h
      apply (formConj_involutive n).injective
      rw [hcon,h,map_zero]
  have hperm (z : forms n p q) :
      (F * u) * z.val = (-1:ℂ)^((p+q)*((q+1)+(p+1))) • ((F*z.val)*u) := by
    rw [mul_assoc,forms_graded_comm hu z.property,mul_smul_comm,← mul_assoc]
  have hb₀ : (b:ℂ) ≠ 0 := by exact_mod_cast hb.ne'
  simp only [thetaAnnihilator_mem]
  rw [← he]
  constructor
  · intro h
    have hdeg' : F * u ∈ forms n (r+(q+1)) (r+(p+1)) := wedge_mem_forms hF hu
    apply formDual_left hdeg'
    intro z hz
    rw [show n-(r+(q+1))=p by omega,show n-(r+(p+1))=q by omega] at hz
    let v : forms n p q := ⟨z,hz⟩
    have hv := h v
    rw [hyperbolic_both_pair U Ω hΩ K hb hK hdeg] at hv
    have hv₀ : formTopCoefficient n ((F*z)*u) = 0 :=
      (mul_eq_zero.mp hv).resolve_left (mul_ne_zero hb₀ (hyperbolic_HRSign_ne_zero _ _))
    change formTopCoefficient n ((F*u)*v.val) = 0
    rw [hperm,map_smul,show v.val=z from rfl,hv₀,smul_zero]
  · intro h z
    have hh := congrArg (formTopCoefficient n) (hperm z)
    rw [h,zero_mul,map_zero,map_smul,smul_eq_mul,eq_comm,mul_eq_zero] at hh
    have hz := hh.resolve_left (pow_ne_zero _ (by norm_num))
    rw [hyperbolic_both_pair U Ω hΩ K hb hK hdeg,
      show formTopCoefficient n (restrict U Ω*z.val*formConj n x.val) = 0 from hz,mul_zero]

end
end AnisotropicBarriers

noncomputable section

open Module Filter LinearMap Submodule
open scoped ComplexConjugate Matrix InnerProductSpace

namespace AnisotropicBarriers
namespace HyperbolicSplit

variable {E J : Type*} [AddCommGroup E] [Module ℂ E] [AddCommGroup J] [Module ℂ J]

abbrev Pair (E J : Type*) [AddCommGroup E] [Module ℂ E] [AddCommGroup J] [Module ℂ J] :=
  J →ₗ⋆[ℂ] Module.Dual ℂ E

abbrev Form (V : Type*) [AddCommGroup V] [Module ℂ V] := V →ₗ[ℂ] V →ₗ⋆[ℂ] ℂ
abbrev residual (P : Pair E J) := (LinearMap.range P).dualCoannihilator

def cross (B : Form (E × J)) : Pair E J :=
  ((B.comp (LinearMap.inl ℂ E J)).flip).comp (LinearMap.inr ℂ E J)

@[simp] lemma cross_apply (B : Form (E × J)) (j : J) (x : E) :
    cross B j x = B (x,0) (0,j) := rfl

lemma residual_iff (P : Pair E J) (x : E) :
    x ∈ residual P ↔ ∀ j : J, P j x = 0 := by
  rw [Submodule.mem_dualCoannihilator]
  exact ⟨fun h j => h _ ⟨j,rfl⟩, fun h _ ⟨j,hj⟩ => hj ▸ h j⟩

/-- The rank of a possibly degenerate complex sesquilinear pairing is its quotient dimension. -/
theorem pairingRank [FiniteDimensional ℂ E] (P : Pair E J) :
    finrank ℂ (LinearMap.range P) = finrank ℂ (J ⧸ P.ker) := by
  let S := LinearMap.range P
  let b := Module.finBasis ℂ S
  let e : S ≃ₗ⋆[ℂ] (Fin (finrank ℂ S) → ℂ) :=
    b.equivFun.trans (starLinearEquiv ℂ)
  let f : J →ₗ[ℂ] (Fin (finrank ℂ S) → ℂ) := e.toLinearMap.comp P.rangeRestrict
  have hf : Function.Surjective f := e.surjective.comp (by rintro ⟨_,j,rfl⟩; exact ⟨j,rfl⟩)
  have hk : f.ker = P.ker := by
    ext j
    change e (P.rangeRestrict j) = 0 ↔ P j = 0
    rw [map_eq_zero_iff e e.injective]
    exact Subtype.ext_iff
  have h := (f.quotKerEquivOfSurjective hf).finrank_eq
  rw [hk, Module.finrank_fin_fun] at h
  exact h.symm

section Unpaired
variable {R : Type*} [AddCommGroup R] [Module ℂ R]

/-- Extend the cross-pairing by zero on the two singly-present slots R. -/
def extend (P : Pair E J) : Pair (E × R) J :=
  (LinearMap.fst ℂ E R).dualMap.comp P

theorem cross_eq_extend (B : Form ((E × R) × J)) (P : Pair E J)
    (hx : ∀ x j, B ((x,0),0) (0,j) = P j x)
    (hr : ∀ r : R, ∀ j, B ((0,r),0) (0,j) = 0) : cross B = extend P := by
  apply LinearMap.ext
  intro j
  apply LinearMap.ext
  rintro ⟨x,r⟩
  change B ((x,r),0) (0,j) = P j x
  rw [show ((x,r),(0:J)) = ((x,0),0) + ((0,r),0) by simp, map_add, LinearMap.add_apply, hx, hr, add_zero]

theorem extend_ker (P : Pair E J) : (extend (R := R) P).ker = P.ker := by
  ext j
  simp only [LinearMap.mem_ker, LinearMap.ext_iff, LinearMap.zero_apply]
  exact ⟨fun h x => h (x,0), fun h x => h x.1⟩

theorem extend_residual (P : Pair E J) :
    residual (extend (R := R) P) = (residual P).prod ⊤ := by
  ext x
  change x ∈ residual (extend P) ↔ x.1 ∈ residual P ∧ x.2 ∈ (⊤ : Submodule ℂ R)
  simp only [residual_iff, Submodule.mem_top, and_true]
  rfl

def residualProd (P : Pair E J) : (residual P × R) ≃ₗ[ℂ] residual (extend (R := R) P) where
  toFun v := ⟨(v.1.val,v.2), (residual_iff _ _).mpr ((residual_iff P _).mp v.1.property)⟩
  invFun v := (⟨v.val.1,(residual_iff P v.val.1).mpr ((residual_iff (extend (R := R) P) v.val).mp v.property)⟩,v.val.2)
  left_inv _ := rfl
  right_inv _ := rfl
  map_add' _ _ := rfl
  map_smul' _ _ := rfl
end Unpaired

/-- Restriction of the range of the cross-pairing to a complement of its common
kernel gives every functional on that complement. -/
theorem perfect [FiniteDimensional ℂ E] (P : Pair E J)
    {L : Submodule ℂ E} (hL : IsCompl L (residual P))
    {C : Submodule ℂ J} (hC : IsCompl C P.ker) :
    ∃ g : C ≃ₗ⋆[ℂ] Module.Dual ℂ L, ∀ c l, g c l = P (c : J) (l : E) := by
  let S := LinearMap.range P
  let u : S →ₗ[ℂ] Module.Dual ℂ L := L.dualRestrict.comp S.subtype
  have hu : Function.Injective u := by
    apply LinearMap.ker_eq_bot.mp
    apply LinearMap.ker_eq_bot'.mpr
    intro f hf
    apply Subtype.ext
    apply LinearMap.ext
    intro x
    obtain ⟨⟨l,a⟩,h⟩ := (L.prodEquivOfIsCompl _ hL).surjective x
    have hl : (f : Module.Dual ℂ E) l = 0 := LinearMap.congr_fun hf l
    have ha : (f : Module.Dual ℂ E) a = 0 :=
      (Submodule.mem_dualCoannihilator (a : E)).mp a.property f f.property
    change (l : E) + a = x at h
    simp [←h,hl,ha]
  have hd : finrank ℂ S = finrank ℂ (Module.Dual ℂ L) := by
    rw [Subspace.dual_finrank_eq]
    have h₁ := Subspace.finrank_add_finrank_dualCoannihilator_eq S
    have h₂ := Submodule.finrank_add_eq_of_isCompl hL
    change finrank ℂ L + finrank ℂ S.dualCoannihilator = finrank ℂ E at h₂
    omega
  let e := u.linearEquivOfInjective hu hd
  let v : C →ₗ⋆[ℂ] S := P.rangeRestrict.comp C.subtype
  have hv : Function.Injective v := by
    apply LinearMap.ker_eq_bot.mp
    apply LinearMap.ker_eq_bot'.mpr
    intro c hc
    apply Subtype.ext
    have hk : (c : J) ∈ P.ker := congrArg Subtype.val hc
    exact (Submodule.mem_bot ℂ).mp (hC.disjoint.le_bot ⟨c.property,hk⟩)
  have hv' : Function.Surjective v := by
    rintro ⟨_, j, rfl⟩
    obtain ⟨⟨c,k⟩,h⟩ := (C.prodEquivOfIsCompl _ hC).surjective j
    refine ⟨c, Subtype.ext ?_⟩
    change P (c : J) = P j
    change (c : J) + k = j at h
    rw [← h, map_add, show P (k : J) = 0 from k.property, add_zero]
  exact ⟨(LinearEquiv.ofBijective v ⟨hv,hv'⟩).trans e, fun _ _ => rfl⟩

/-- Congruence to a sum of paired hyperbolic coordinates, the unchanged form
on the common kernel, and the null directions from J. -/
theorem split (P : Pair E J)
    {L : Submodule ℂ E} (hL : IsCompl L (residual P))
    {C : Submodule ℂ J} (hC : IsCompl C P.ker)
    (g : C ≃ₗ⋆[ℂ] Module.Dual ℂ L) (hg : ∀ c l, g c l = P c l)
    (B : Form (E × J)) (hB : ∀ x y, star (B x y) = B y x)
    (hP : cross B = P) (hiso : ∀ j k : J, B (0,j) (0,k) = 0) :
    ∃ e : ((L × C) × (residual P × P.ker)) ≃ₗ[ℂ] E × J,
      ∀ l c a k l' c' a' k',
        B (e ((l,c),(a,k))) (e ((l',c'),(a',k'))) =
          g c' l + star (g c l') + B ((a : E),0) ((a' : E),0) := by
  let i : E →ₗ[ℂ] E × J := LinearMap.inl ℂ E J
  let R : E →ₗ⋆[ℂ] Module.Dual ℂ L :=
    ((B.comp (i.comp L.subtype)).flip).comp i
  let T : E →ₗ[ℂ] J := C.subtype.comp (g.symm.toLinearMap.comp R)
  have hT (z : E) (l : L) : P (T z) (l : E) = B ((l : E),0) (z,0) := by
    change P ((g.symm (R z) : C) : J) (l : E) = _
    rw [← hg, g.apply_symm_apply]
    rfl
  let off : (L × residual P) →ₗ[ℂ] J :=
    (-((2:ℂ)⁻¹) • (T.comp L.subtype)).coprod (-(T.comp (residual P).subtype))
  let e := (LinearEquiv.prodProdProdComm ℂ L C (residual P) P.ker).trans
    ((L.prodEquivOfIsCompl _ hL).skewProd (C.prodEquivOfIsCompl _ hC) off)
  refine ⟨e, ?_⟩
  have hexp (x y : E) (s t : J) :
      B (x,s) (y,t) = B (x,0) (y,0) + P t x + star (P s y) := by
    have hr (x : E) (t : J) : B (x,0) (0,t) = P t x := by
      rw [← hP]; rfl
    have hl (s : J) (y : E) : B (0,s) (y,0) = star (P s y) := by rw [← hr, hB]
    rw [show (x,s) = (x,0) + (0,s) by simp, show (y,t) = (y,0) + (0,t) by simp]
    simp only [map_add, LinearMap.add_apply, hr, hl, hiso, add_zero]
    ring
  intro l c a k l' c' a' k'
  change B ((l : E) + a, ((c : J) + k) + (-((2:ℂ)⁻¹) • T (l : E) + -T (a : E)))
    ((l' : E) + a', ((c' : J) + k') + (-((2:ℂ)⁻¹) • T (l' : E) + -T (a' : E))) = _
  rw [hexp]
  have ha (a : residual P) (j : J) : P j (a : E) = 0 := (residual_iff P a).mp a.property j
  have hk (k : P.ker) : P (k : J) = 0 := k.property
  have hb (x y : E) : star (B (x,0) (y,0)) = B (y,0) (x,0) := hB _ _
  have addB (x y z w : E) : B (x+y,0) (z+w,0) =
      B (x,0) (z,0) + B (x,0) (w,0) + (B (y,0) (z,0) + B (y,0) (w,0)) := by
    rw [show (x+y, (0:J)) = (x,0)+(y,0) by simp, show (z+w,(0:J)) = (z,0)+(w,0) by simp]
    simp only [map_add, LinearMap.add_apply]
    ring
  simp only [addB, map_add, map_neg, map_smulₛₗ, LinearMap.add_apply, LinearMap.neg_apply,
    LinearMap.smul_apply, hk, LinearMap.zero_apply, ha, hT, ← hg, star_add, star_neg, hb,
    smul_eq_mul, star_mul', star_inv₀, starRingEnd_apply, star_ofNat, star_zero]
  ring
/-- The complements and their perfect dual pairing depend only on the fixed cross-pairing.
Only the shear equivalence depends on the parameter. -/
theorem splitFamily [FiniteDimensional ℂ E] {τ : Type*} (P : Pair E J)
    (B : τ → Form (E × J)) (hB : ∀ t x y, star (B t x y) = B t y x)
    (hP : ∀ t, cross (B t) = P) (hiso : ∀ t (j k : J), B t (0,j) (0,k) = 0) :
    ∃ (L : Submodule ℂ E) (C : Submodule ℂ J), IsCompl L (residual P) ∧ IsCompl C P.ker ∧
      finrank ℂ L = finrank ℂ (LinearMap.range P) ∧
      ∃ g : C ≃ₗ⋆[ℂ] Module.Dual ℂ L, (∀ c l, g c l = P c l) ∧
        ∀ t, ∃ e : ((L × C) × (residual P × P.ker)) ≃ₗ[ℂ] E × J,
          ∀ l c a k l' c' a' k',
            B t (e ((l,c),(a,k))) (e ((l',c'),(a',k'))) =
              g c' l + star (g c l') + B t ((a : E),0) ((a' : E),0) := by
  obtain ⟨L,hL⟩ := Submodule.exists_isCompl (residual P)
  obtain ⟨C,hC⟩ := Submodule.exists_isCompl P.ker
  obtain ⟨g,hg⟩ := perfect P hL.symm hC.symm
  have hdim := Submodule.finrank_add_eq_of_isCompl hL.symm
  have hdim' := Subspace.finrank_add_finrank_dualCoannihilator_eq (LinearMap.range P)
  change finrank ℂ L + finrank ℂ (LinearMap.range P).dualCoannihilator = finrank ℂ E at hdim
  exact ⟨L,C,hL.symm,hC.symm,by omega,g,hg,
    fun t => split P hL.symm hC.symm g hg (B t) (hB t) (hP t) (hiso t)⟩

end HyperbolicSplit
end AnisotropicBarriers

open Module Matrix Submodule
open scoped Matrix InnerProductSpace ComplexConjugate
namespace AnisotropicBarriers.HyperbolicSplit
open DualInertia

variable {ι : Type*} [Fintype ι] [DecidableEq ι]

def standardMatrix (ι : Type*) [Fintype ι] [DecidableEq ι] : matrixModel (ι ⊕ ι) :=
  ⟨Matrix.fromBlocks (0 : Matrix ι ι ℂ) 1 1 0,
    Matrix.IsHermitian.fromBlocks Matrix.isHermitian_zero (by simp) Matrix.isHermitian_zero⟩

private def leftSpace (ι : Type*) [Fintype ι] : Submodule ℂ (EuclideanSpace ℂ (ι ⊕ ι)) where
  carrier := {v | ∀ i : ι, v (.inr i) = 0}
  zero_mem' := by simp
  add_mem' hx hy i := by simp [hx i,hy i]
  smul_mem' c v hv i := by simp [hv i]

private def leftCoords : leftSpace ι ≃ₗ[ℂ] (ι → ℂ) where
  toFun v i := v.val (.inl i)
  invFun v := ⟨WithLp.toLp 2 (Sum.elim v 0), fun _ => rfl⟩
  left_inv v := by
    apply Subtype.ext
    ext i
    obtain i|i := i
    · rfl
    · exact (v.property i).symm
  right_inv v := rfl
  map_add' _ _ := rfl
  map_smul' _ _ := rfl

private lemma idx_of_null {H : Type*} [NormedAddCommGroup H] [InnerProductSpace ℂ H]
    [FiniteDimensional ℂ H] {T : H →ₗ[ℂ] H} (h : T.IsSymmetric)
    (hz : ∀ v, qr T v = 0) (σ : ℝ) : idx h σ = 0 := by
  have hN : espace h (sel h σ) = ⊥ := by
    apply eq_bot_iff.mpr
    intro v hv
    apply (Submodule.mem_bot ℂ).mpr
    by_contra hn
    have hs := strict h σ hv hn
    change 0 < σ * qr T v at hs
    simp [hz] at hs
  unfold idx
  rw [← dimspace h, hN, finrank_bot]

private lemma swap_left (x : EuclideanSpace ℂ (ι ⊕ ι)) (i : ι) :
    ((standardMatrix ι).val.toEuclideanLin x) (.inl i) = x (.inr i) := by
  simp [standardMatrix, Matrix.toLpLin_apply, Matrix.fromBlocks_mulVec]
private lemma swap_right (x : EuclideanSpace ℂ (ι ⊕ ι)) (i : ι) :
    ((standardMatrix ι).val.toEuclideanLin x) (.inr i) = x (.inl i) := by
  simp [standardMatrix, Matrix.toLpLin_apply, Matrix.fromBlocks_mulVec]

private lemma zero_diag (x : EuclideanSpace ℂ (ι ⊕ ι))
    (hx : (∀ i : ι, x (.inl i) = 0) ∨ (∀ i : ι, x (.inr i) = 0)) :
    inner ℂ x ((standardMatrix ι).val.toEuclideanLin x) = 0 := by
  rw [PiLp.inner_apply, Fintype.sum_sum_type]
  rcases hx with hx|hx <;> simp [swap_left,swap_right,hx]



theorem standard_negativeIndex :
    idx (Matrix.isSymmetric_toEuclideanLin_iff.mpr (standardMatrix ι).property) (-1) =
      Fintype.card ι := by
  let D := standardMatrix ι
  let M := leftSpace ι
  have hprod : D.val * D.val = 1 := by
    simp [D, standardMatrix, Matrix.fromBlocks_multiply]
  have hinv := Matrix.inv_eq_left_inv hprod
  have hd := inertiaSchur D (Matrix.isUnit_det_of_left_inverse hprod) M
  have hright (x : Mᗮ) : ∀ i : ι, (x : EuclideanSpace ℂ (ι ⊕ ι)) (.inl i) = 0 := by
    intro i
    have hmem : EuclideanSpace.single (Sum.inl i : ι ⊕ ι) (1:ℂ) ∈ M := by
      intro j
      simp [EuclideanSpace.single]
    have hz := Submodule.inner_right_of_mem_orthogonal hmem x.property
    simpa [EuclideanSpace.inner_single_left] using hz
  have hpos : idx (symm_compress (Matrix.isSymmetric_toEuclideanLin_iff.mpr D.property) M) 1 = 0 := by
    apply idx_of_null
    intro v
    have hz := zero_diag (v : EuclideanSpace ℂ (ι ⊕ ι)) (Or.inr v.property)
    simpa [qr, compress, D] using congrArg Complex.re hz
  have hneg : dualIndex (Matrix.isSymmetric_toEuclideanLin_iff.mpr D.property.inv)
      M.dualAnnihilator (-1) = 0 := by
    unfold dualIndex restIndex
    rw [riesz_comap_ann]
    apply idx_of_null
    intro v
    have hz := zero_diag (v : EuclideanSpace ℂ (ι ⊕ ι)) (Or.inl (hright v))
    simpa [qr, compress, hinv, D] using congrArg Complex.re hz
  have hdim : finrank ℂ M = Fintype.card ι := leftCoords.finrank_eq.trans (Module.finrank_pi ℂ)
  simpa only [hneg,hpos,zero_add,add_zero,hdim] using hd.symm

end AnisotropicBarriers.HyperbolicSplit

open Module Matrix Submodule
open scoped Matrix InnerProductSpace ComplexConjugate
namespace AnisotropicBarriers.HyperbolicSplit
variable {I L C : Type*} [Fintype I] [DecidableEq I] [AddCommGroup L] [Module ℂ L]
    [AddCommGroup C] [Module ℂ C]

theorem canonicalGram (b : Basis I ℂ L) (g : C ≃ₗ⋆[ℂ] Dual ℂ L) :
    ∃ v : Basis (I ⊕ I) ℂ (L × C), ∀ i j,
      g (v j).2 (v i).1 + star (g (v i).2 (v j).1) =
        (Matrix.fromBlocks (0 : Matrix I I ℂ) 1 1 0) i j := by
  let e : (I → ℂ) ≃ₗ[ℂ] C :=
    ((starLinearEquiv ℂ (A := I → ℂ)).trans b.dualBasis.equivFun.symm).trans g.symm
  let w := (Pi.basisFun ℂ I).map e
  have hw (i : I) : g (w i) = b.dualBasis i := by
    change g (g.symm (b.dualBasis.equivFun.symm (star ((Pi.basisFun ℂ I) i)))) = _
    rw [g.apply_symm_apply]
    apply b.dualBasis.equivFun.injective
    rw [b.dualBasis.equivFun.apply_symm_apply]
    ext j
    simp [Pi.basisFun_apply, Pi.single_apply, Finsupp.single_apply, eq_comm]
  refine ⟨b.prod w, ?_⟩
  rintro (i|i) (j|j) <;>
    by_cases hij : i = j <;> simp [hw, hij, Ne.symm]

end AnisotropicBarriers.HyperbolicSplit


namespace AnisotropicBarriers.HyperbolicSplit
open DualInertia
variable {E J : Type*} [AddCommGroup E] [Module ℂ E] [FiniteDimensional ℂ E]
  [AddCommGroup J] [Module ℂ J]



theorem familyWithInertia {τ : Type*} (P : Pair E J) (B : τ → Form (E × J))
    (hB : ∀ t x y, star (B t x y) = B t y x) (hP : ∀ t, cross (B t) = P)
    (hiso : ∀ t (j k : J), B t (0,j) (0,k) = 0) :
    ∃ (L : Submodule ℂ E) (C : Submodule ℂ J),
      IsCompl L (residual P) ∧ IsCompl C P.ker ∧
      finrank ℂ L = finrank ℂ (J ⧸ P.ker) ∧
      ∃ (g : C ≃ₗ⋆[ℂ] Module.Dual ℂ L)
        (b : Basis (Fin (finrank ℂ L) ⊕ Fin (finrank ℂ L)) ℂ (L × C)),
        (∀ c l, g c l = P c l) ∧
        idx (Matrix.isSymmetric_toEuclideanLin_iff.mpr
          (standardMatrix (Fin (finrank ℂ L))).property) (-1) = finrank ℂ L ∧
        ∀ t, ∃ e : ((L × C) × (residual P × P.ker)) ≃ₗ[ℂ] E × J,
          (∀ l c a k l' c' a' k',
            B t (e ((l,c),(a,k))) (e ((l',c'),(a',k'))) =
              g c' l + star (g c l') + B t ((a : E),0) ((a' : E),0)) ∧
          (∀ i j, B t (e (b i,(0,0))) (e (b j,(0,0))) =
            (standardMatrix (Fin (finrank ℂ L))).val i j) := by
  obtain ⟨L,C,hL,hC,hd,g,hg,ht⟩ := splitFamily P B hB hP hiso
  obtain ⟨b,hb⟩ := canonicalGram (Module.finBasis ℂ L) g
  have hidx := standard_negativeIndex (ι := Fin (finrank ℂ L))
  refine ⟨L,C,hL,hC,hd.trans (pairingRank P),g,b,hg,by simpa using hidx,?_⟩
  intro t
  obtain ⟨e,he⟩ := ht t
  refine ⟨e,he,?_⟩
  intro i j
  have h := he (b i).1 (b i).2 0 0 (b j).1 (b j).2 0 0
  have hz : B t ((0:E),(0:J)) ((0:E),(0:J)) = 0 := by
    change B t (0 : E × J) 0 = 0
    simp
  simpa [standardMatrix] using h.trans (by simpa [hz] using hb i j)

end AnisotropicBarriers.HyperbolicSplit

end

namespace AnisotropicBarriers

noncomputable section

/-- The actual positive rank-one Li deformation and its fixed hyperplane restriction. -/
structure LiInteriorDeformation {n : ℕ} (E H : matrixModel (Fin (n+1)))
    (B : List (matrixModel (Fin (n+1)))) where
  move : matrixModel (Fin (n+1))
  normal : matrixModel (Fin (n+1))
  slopes : List ℝ
  frame : LiRestrictionFrame n
  scale : ℝ
  slopes_length : slopes.length = B.length
  scale_positive : 0 < scale
  normal_eq : normal.val = (scale:ℂ) • frame.normalForm.val
  normal_rank : normal.val.rank = 1
  normal_positive : normal.val.PosSemidef
  normal_square : matrixForm normal.val * matrixForm normal.val = 0
  move_normal : matrixForm move.val * matrixForm normal.val = 0
  good : ∀ t ∈ Set.Icc (-1 : ℝ) 1,
    liRelativeGood E (liRankSplitMove H move t) (liRankSplitSuffix B slopes normal t)
  rank_left : (liRankSplitMove H move (-1)).val.rank = H.val.rank - 1
  rank_right : (liRankSplitMove H move 1).val.rank = H.val.rank - 1
  rank_restrict : (frame.compress H.val).rank = H.val.rank - 1
  good_restrict : liRelativeGood (frame.hermitian E) (frame.hermitian H) (B.map frame.hermitian)
  fixed_restriction : ∀ t : ℝ, restrict frame
    (factors (liRankSplitMove H move t :: liRankSplitSuffix B slopes normal t)).val =
    (factors ((H::B).map frame.hermitian)).val
  tangent : FormAlgebra (n+1)
  affine : ∀ t : ℝ,
    (factors (liRankSplitMove H move t :: liRankSplitSuffix B slopes normal t)).val =
      (factors (H::B)).val + (t:ℂ) • tangent

namespace LiInteriorDeformation

variable {n : ℕ} {E H : matrixModel (Fin (n+1))} {B : List (matrixModel (Fin (n+1)))}

def omega (D : LiInteriorDeformation E H B) (t : ℝ) : FormAlgebra (n+1) :=
  (factors (liRankSplitMove H D.move t :: liRankSplitSuffix B D.slopes D.normal t)).val

def restricted (D : LiInteriorDeformation E H B) : FormAlgebra n :=
  (factors ((H::B).map D.frame.hermitian)).val

theorem omega_mem (D : LiInteriorDeformation E H B) (t : ℝ) :
    D.omega t ∈ forms (n+1) (B.length+1) (B.length+1) := by
  unfold omega
  have ht : (liRankSplitMove H D.move t :: liRankSplitSuffix B D.slopes D.normal t).length =
      B.length+1 := by simp [liRankSplitSuffix,D.slopes_length]
  rw [← ht]
  exact (factors _).property

theorem omega_real (D : LiInteriorDeformation E H B) (t : ℝ) :
    formConj (n+1) (D.omega t) = D.omega t :=
  factors_real _

theorem restrict_omega (D : LiInteriorDeformation E H B) (t : ℝ) :
    restrict D.frame (D.omega t) = D.restricted :=
  D.fixed_restriction t

end LiInteriorDeformation

private theorem liInteriorDeformation_exists {n : ℕ} (E H : matrixModel (Fin (n+1)))
    (hE : E.val.PosDef) (B : List (matrixModel (Fin (n+1)))) (hB : liRelativeGood E H B)
    (hlen : B.length+1 ≤ n) (hrank : 2 ≤ H.val.rank) :
    Nonempty (LiInteriorDeformation E H B) := by
  obtain ⟨R,K,a,ha,hK,hKr,hKK,hRK,hgood,hminus,hplus,haf,_⟩ := liRankSplit E H hE B hB hrank
  obtain ⟨U,b,hb,hKn,hr,hF,hfix⟩ :=
    hyperbolic_fixed_restriction E H R K hE B a ha hB hlen hrank hK hKr hRK hminus
  obtain ⟨Δ,hΔ⟩ := haf B.length le_rfl
  have hlen' (t : ℝ) : (liRankSplitSuffix B a K t).length = B.length := by
    simp [liRankSplitSuffix,ha]
  refine ⟨⟨R,K,a,U,b,ha,hb,hKn,hKr,hK,hKK,hRK,hgood,hminus,hplus,hr,hF,hfix,Δ,?_⟩⟩
  intro t
  have h := hΔ t
  rw [List.take_length,List.take_of_length_le (by rw [hlen' t])] at h
  exact h

abbrev LiSinglyPresent (n p q : ℕ) := forms n p (q+1) × forms n (p+1) q

abbrev LiTangentSlots (n p q : ℕ) := forms n (p+1) (q+1) × LiSinglyPresent n p q

abbrev LiExteriorSlots (n p q : ℕ) := LiTangentSlots n p q × forms n p q

/-- Presence of the first holomorphic and antiholomorphic generators gives
the four summands of the original bidegree. -/
def liInteriorSlotEquiv {n p q : ℕ} {E H : matrixModel (Fin (n+1))}
    {B : List (matrixModel (Fin (n+1)))} (D : LiInteriorDeformation E H B) :
    LiExteriorSlots n p q ≃ₗ[ℂ] forms (n+1) (p+1) (q+1) :=
  (LinearEquiv.prodAssoc ℂ _ _ _).trans
    (((LinearEquiv.refl ℂ _).prodCongr (LinearEquiv.prodAssoc ℂ _ _ _)).trans
      (hyperbolic_slotEquiv D.frame D.normal D.scale_positive D.normal_eq))

theorem liInteriorSlotEquiv_apply {n p q : ℕ} {E H : matrixModel (Fin (n+1))}
    {B : List (matrixModel (Fin (n+1)))} (D : LiInteriorDeformation E H B)
    (v : LiExteriorSlots n p q) :
    (liInteriorSlotEquiv D v).val = pull D.frame.tail v.1.1.val +
      formAlpha D.frame.normal * pull D.frame.tail v.1.2.1.val +
      formConj (n+1) (formAlpha D.frame.normal) * pull D.frame.tail v.1.2.2.val +
      matrixForm D.normal.val * pull D.frame.tail v.2.val := rfl

private def hyperbolic_pull_pair {W V : Type*} [AddCommGroup W] [Module ℂ W]
    [AddCommGroup V] [Module ℂ V] (e : W →ₗ[ℂ] V) (F : HyperbolicSplit.Form V) :
    HyperbolicSplit.Form W :=
  ((((F.comp e).flip).comp e).flip)

def liInteriorPair {n p q : ℕ} {E H : matrixModel (Fin (n+1))}
    {B : List (matrixModel (Fin (n+1)))} (D : LiInteriorDeformation E H B) (t : ℝ) :
    HyperbolicSplit.Form (LiExteriorSlots n p q) :=
  hyperbolic_pull_pair (liInteriorSlotEquiv D).toLinearMap (hrRepresentative (D.omega t) 1)

theorem liInteriorPair_apply {n p q : ℕ} {E H : matrixModel (Fin (n+1))}
    {B : List (matrixModel (Fin (n+1)))} (D : LiInteriorDeformation E H B) (t : ℝ)
    (x y : LiExteriorSlots n p q) :
    liInteriorPair D t x y = liHRRaw (n+1) (p+1) (q+1) (D.omega t)
      (liInteriorSlotEquiv D x).val (liInteriorSlotEquiv D y).val := by
  change hrRepresentative (D.omega t) 1 _ _ = _
  simp [hrRepresentative,liHRRaw]

theorem liInteriorPair_hermitian {n p q : ℕ} {E H : matrixModel (Fin (n+1))}
    {B : List (matrixModel (Fin (n+1)))} (D : LiInteriorDeformation E H B) (t : ℝ)
    (x y : LiExteriorSlots n p q) :
    star (liInteriorPair D t x y) = liInteriorPair D t y x :=
  hrRepresentative_hermitian (D.omega_real t) (map_one _) _ _

theorem liInteriorPair_affine {n p q : ℕ} {E H : matrixModel (Fin (n+1))}
    {B : List (matrixModel (Fin (n+1)))} (D : LiInteriorDeformation E H B) (t : ℝ)
    (x y : LiExteriorSlots n p q) :
    liInteriorPair D t x y = liInteriorPair D 0 x y + (t:ℂ) *
      liHRRaw (n+1) (p+1) (q+1) D.tangent
        (liInteriorSlotEquiv D x).val (liInteriorSlotEquiv D y).val := by
  rw [liInteriorPair_apply,liInteriorPair_apply,show D.omega t = _ from D.affine t,
    show D.omega 0 = _ from D.affine 0]
  simp only [Complex.ofReal_zero,zero_smul,add_zero,liHRRaw,add_mul,smul_mul_assoc,map_add,
    map_smul,smul_eq_mul]
  ring

end
end AnisotropicBarriers

namespace AnisotropicBarriers

noncomputable section

open HyperbolicSplit

variable {n p q : ℕ} {E H : matrixModel (Fin (n+1))}
variable {B : List (matrixModel (Fin (n+1)))}

def liInteriorNormalPair (D : LiInteriorDeformation E H B) :
    HyperbolicSplit.Pair (forms n (p+1) (q+1)) (forms n p q) :=
  (((liInteriorPair (p:=p) (q:=q) D 0).comp
    ((LinearMap.inl ℂ (LiTangentSlots n p q) (forms n p q)).comp
      (LinearMap.inl ℂ (forms n (p+1) (q+1)) (LiSinglyPresent n p q)))).flip).comp
        (LinearMap.inr ℂ (LiTangentSlots n p q) (forms n p q))

@[simp] theorem liInteriorNormalPair_apply (D : LiInteriorDeformation E H B)
    (z : forms n p q) (x : forms n (p+1) (q+1)) :
    liInteriorNormalPair D z x = liInteriorPair D 0 ((x,0),0) (0,z) := rfl

private theorem liInteriorNormalPair_formula (D : LiInteriorDeformation E H B)
    (hd : B.length+1+p+q+1=n) (t : ℝ) (z : forms n p q) (x : forms n (p+1) (q+1)) :
    liInteriorPair D t (0,z) ((x,0),0) =
      (D.scale:ℂ) * liHRSign (p+1) (q+1) *
        formTopCoefficient n (D.restricted*z.val*formConj n x.val) := by
  rw [liInteriorPair_apply,liInteriorSlotEquiv_apply,liInteriorSlotEquiv_apply]
  simp only [Prod.fst_zero,Prod.snd_zero,Submodule.coe_zero,map_zero,mul_zero,
    zero_add,add_zero]
  rw [hyperbolic_both_pair D.frame _ (D.omega_mem t) D.normal D.scale_positive D.normal_eq hd,
    D.restrict_omega]

private theorem liInteriorNormalPair_singly_left_zero (D : LiInteriorDeformation E H B)
    (t : ℝ) (z : forms n p q) (u : forms n p (q+1)) (v : forms n (p+1) q) :
    liInteriorPair D t (0,z) ((0,(u,v)),0) = 0 := by
  have hparts : (((0,(u,v)),0) : LiExteriorSlots n p q) =
      ((0,(u,0)),0) + ((0,(0,v)),0) := by simp
  rw [hparts,map_add]
  have h := hyperbolic_both_annihilates D.frame D.normal D.normal_eq
  rcases h with ⟨ha,hb⟩
  have hu : liInteriorPair D t (0,z) ((0,(u,0)),0) = 0 := by
    rw [liInteriorPair_apply,liInteriorSlotEquiv_apply,liInteriorSlotEquiv_apply]
    simp only [Prod.fst_zero,Prod.snd_zero,Submodule.coe_zero,map_zero,mul_zero,zero_add,add_zero]
    exact hyperbolic_both_pair_zero D.frame (D.omega t) D.normal z _ _ hb
  have hv : liInteriorPair D t (0,z) ((0,(0,v)),0) = 0 := by
    rw [liInteriorPair_apply,liInteriorSlotEquiv_apply,liInteriorSlotEquiv_apply]
    simp only [Prod.fst_zero,Prod.snd_zero,Submodule.coe_zero,map_zero,mul_zero,zero_add,add_zero]
    refine hyperbolic_both_pair_zero D.frame (D.omega t) D.normal z _ _ ?_
    rw [formConj_involutive]
    exact ha
  rw [hu,hv,add_zero]

private theorem liInteriorNormalPair_isotropic (D : LiInteriorDeformation E H B)
    (t : ℝ) (z w : forms n p q) : liInteriorPair D t (0,z) (0,w) = 0 := by
  rw [liInteriorPair_apply,liInteriorSlotEquiv_apply,liInteriorSlotEquiv_apply]
  simp only [Prod.fst_zero,Prod.snd_zero,Submodule.coe_zero,map_zero,mul_zero,zero_add,add_zero]
  refine hyperbolic_both_pair_zero D.frame (D.omega t) D.normal z _ _ ?_
  rw [formConj_matrixForm_hermitian]
  exact D.normal_square

private theorem liInteriorNormalPair_cross (D : LiInteriorDeformation E H B)
    (hd : B.length+1+p+q+1=n) (t : ℝ) :
    HyperbolicSplit.cross (liInteriorPair (p:=p) (q:=q) D t) =
      HyperbolicSplit.extend (R:=LiSinglyPresent n p q) (liInteriorNormalPair D) := by
  apply HyperbolicSplit.cross_eq_extend
  · intro x z
    rw [liInteriorNormalPair_apply,← liInteriorPair_hermitian D t (0,z) ((x,0),0),
      ← liInteriorPair_hermitian D 0 (0,z) ((x,0),0),
      liInteriorNormalPair_formula D hd,liInteriorNormalPair_formula D hd]
  · rintro ⟨u,v⟩ z
    rw [← liInteriorPair_hermitian D t (0,z) ((0,(u,v)),0),
      liInteriorNormalPair_singly_left_zero,star_zero]

private theorem liInteriorNormalPair_ker (D : LiInteriorDeformation E H B)
    (hd : B.length+1+p+q+1=n) :
    (liInteriorNormalPair (p:=p) (q:=q) D).ker = thetaAnnihilator n p q D.restricted := by
  ext z
  rw [LinearMap.mem_ker,LinearMap.ext_iff]
  simp only [LinearMap.zero_apply,liInteriorNormalPair_apply,
    ← liInteriorPair_hermitian D 0 (0,z),star_eq_zero]
  have h := hyperbolic_both_kernel D.frame (D.omega 0) (D.omega_mem 0)
    D.normal D.scale_positive D.normal_eq hd z
  rw [D.restrict_omega] at h
  simpa only [liInteriorPair_apply,liInteriorSlotEquiv_apply,Prod.fst_zero,Prod.snd_zero,
    Submodule.coe_zero,map_zero,mul_zero,zero_add,add_zero] using h

private theorem liInteriorNormalPair_residual (D : LiInteriorDeformation E H B)
    (hd : B.length+1+p+q+1=n) :
    HyperbolicSplit.residual (liInteriorNormalPair (p:=p) (q:=q) D) =
      thetaAnnihilator n (p+1) (q+1) D.restricted := by
  ext x
  rw [HyperbolicSplit.residual_iff]
  simp only [liInteriorNormalPair_apply,← liInteriorPair_hermitian D 0 (0,_),star_eq_zero]
  have h := hyperbolic_neither_kernel D.frame (D.omega 0) (D.omega_mem 0) (D.omega_real 0)
    D.normal D.scale_positive D.normal_eq hd x
  rw [D.restrict_omega] at h
  simpa only [liInteriorPair_apply,liInteriorSlotEquiv_apply,Prod.fst_zero,Prod.snd_zero,
    Submodule.coe_zero,map_zero,mul_zero,zero_add,add_zero] using h

end
end AnisotropicBarriers

namespace AnisotropicBarriers

noncomputable section

open Module

variable {n p q : ℕ} {E H : matrixModel (Fin (n+1))}
variable {B : List (matrixModel (Fin (n+1)))}

abbrev LiInteriorResidualSlots (n p q : ℕ) (F : FormAlgebra n) :=
  thetaAnnihilator n (p+1) (q+1) F × LiSinglyPresent n p q

def liInteriorRetained {F : FormAlgebra n} :
    LiInteriorResidualSlots n p q F →ₗ[ℂ] LiExteriorSlots n p q :=
  (LinearMap.inl ℂ (LiTangentSlots n p q) (forms n p q)).comp
    ((thetaAnnihilator n (p+1) (q+1) F).subtype.prodMap
      (LinearMap.id : LiSinglyPresent n p q →ₗ[ℂ] LiSinglyPresent n p q))

@[simp] theorem liInteriorRetained_apply {F : FormAlgebra n}
    (x : LiInteriorResidualSlots n p q F) :
    liInteriorRetained x = ((x.1.val,x.2),0) := rfl

def liInteriorResidualPair (D : LiInteriorDeformation E H B) (t : ℝ) :
    HyperbolicSplit.Form (LiInteriorResidualSlots n p q D.restricted) :=
  hyperbolic_pull_pair liInteriorRetained (liInteriorPair D t)

@[simp] theorem liInteriorResidualPair_apply (D : LiInteriorDeformation E H B) (t : ℝ)
    (x y : LiInteriorResidualSlots n p q D.restricted) :
    liInteriorResidualPair D t x y =
      liInteriorPair D t (liInteriorRetained x) (liInteriorRetained y) := rfl

/-- The affine residual form with its signed single-normal blocks and zero mutual pairing. -/
def liInteriorBlockEntries (D : LiInteriorDeformation E H B) (t : ℝ) : Prop :=
    (∀ x y : LiInteriorResidualSlots n p q D.restricted,
      liInteriorResidualPair D t x y = liInteriorResidualPair D 0 x y + (t:ℂ) *
        liHRRaw (n+1) (p+1) (q+1) D.tangent
          (liInteriorSlotEquiv D (liInteriorRetained x)).val
          (liInteriorSlotEquiv D (liInteriorRetained y)).val) ∧
    (∀ u v : forms n p (q+1), liInteriorResidualPair D t (0,u,0) (0,v,0) =
      liHRRaw n p (q+1) D.restricted u.val v.val) ∧
    (∀ u v : forms n (p+1) q, liInteriorResidualPair D t (0,0,u) (0,0,v) =
      liHRRaw n (p+1) q D.restricted u.val v.val) ∧
    (∀ (u : forms n p (q+1)) (v : forms n (p+1) q),
      liInteriorResidualPair D t (0,u,0) (0,0,v) = 0 ∧
        liInteriorResidualPair D t (0,0,v) (0,u,0) = 0)

theorem liInteriorResidualBlocks (D : LiInteriorDeformation E H B)
    (hd : B.length+1+p+q+1=n) (t : ℝ) : liInteriorBlockEntries (p:=p) (q:=q) D t := by
  refine ⟨fun x y => liInteriorPair_affine D t _ _,?_,?_,?_⟩
  · intro u v
    simp only [liInteriorResidualPair_apply,liInteriorRetained_apply,Submodule.coe_zero]
    rw [liInteriorPair_apply,liInteriorSlotEquiv_apply,liInteriorSlotEquiv_apply]
    simp only [Submodule.coe_zero,map_zero,mul_zero,zero_add,add_zero]
    rw [hyperbolic_hol_pair D.frame _ (D.omega_mem t) (by omega),D.restrict_omega]
  · intro u v
    simp only [liInteriorResidualPair_apply,liInteriorRetained_apply,Submodule.coe_zero]
    rw [liInteriorPair_apply,liInteriorSlotEquiv_apply,liInteriorSlotEquiv_apply]
    simp only [Submodule.coe_zero,map_zero,mul_zero,zero_add,add_zero]
    rw [hyperbolic_anti_pair D.frame _ (D.omega_mem t) (by omega),D.restrict_omega]
  · intro u v
    have h : liInteriorPair D t (((0,u,0) : LiTangentSlots n p q),0)
        (((0,0,v) : LiTangentSlots n p q),0) = 0 := by
      rw [liInteriorPair_apply,liInteriorSlotEquiv_apply,liInteriorSlotEquiv_apply]
      simp only [Submodule.coe_zero,map_zero,mul_zero,zero_add,add_zero]
      exact hyperbolic_hol_anti_pair_zero D.frame (D.omega t) u v
    simp only [liInteriorResidualPair_apply,liInteriorRetained_apply,Submodule.coe_zero]
    exact ⟨h,by rw [← liInteriorPair_hermitian D t,h,star_zero]⟩

set_option maxHeartbeats 1500000 in
/-- The fixed hyperbolic coordinates, null space, and residual form for
the genuine Li deformation. -/
structure LiInteriorBlockDecomposition (D : LiInteriorDeformation E H B) (p q : ℕ) where
  tangentComplement : Submodule ℂ (LiTangentSlots n p q)
  normalComplement : Submodule ℂ (forms n p q)
  dimension_eq : finrank ℂ tangentComplement =
    finrank ℂ (quotientHR n p q (matrixForm (D.frame.compress H.val)))
  dualPair : normalComplement ≃ₗ⋆[ℂ] Module.Dual ℂ tangentComplement
  planeBasis : Module.Basis (Fin (finrank ℂ tangentComplement) ⊕
    Fin (finrank ℂ tangentComplement)) ℂ (tangentComplement × normalComplement)
  index_eq : DualInertia.idx (Matrix.isSymmetric_toEuclideanLin_iff.mpr
    (HyperbolicSplit.standardMatrix (Fin (finrank ℂ tangentComplement))).property) (-1) =
      finrank ℂ tangentComplement
  blocks : ∀ t : ℝ, liInteriorBlockEntries (p:=p) (q:=q) D t
  isometry : ∀ t : ℝ, ∃ e : ((tangentComplement × normalComplement) ×
      (LiInteriorResidualSlots n p q D.restricted ×
        thetaAnnihilator n p q (matrixForm (D.frame.compress H.val)))) ≃ₗ[ℂ] LiExteriorSlots n p q,
    (∀ l c a z l' c' a' z',
      liInteriorPair D t (e ((l,c),(a,z))) (e ((l',c'),(a',z'))) =
        dualPair c' l + star (dualPair c l') + liInteriorResidualPair D t a a') ∧
    (∀ i j, liInteriorPair D t (e (planeBasis i,(0,0))) (e (planeBasis j,(0,0))) =
      (HyperbolicSplit.standardMatrix (Fin (finrank ℂ tangentComplement))).val i j)

set_option maxHeartbeats 1500000 in
private theorem liInteriorConstructBlocks (D : LiInteriorDeformation E H B)
    (hd : B.length+1+p+q+1=n)
    (hlower : thetaAnnihilator n p q D.restricted =
      thetaAnnihilator n p q (matrixForm (D.frame.compress H.val))) :
    Nonempty (LiInteriorBlockDecomposition D p q) := by
  let _ : FiniteDimensional ℂ (FormAlgebra n) := Module.Finite.of_basis (exteriorFormBasis n)
  let P := liInteriorNormalPair (p:=p) (q:=q) D
  let P' := HyperbolicSplit.extend (R:=LiSinglyPresent n p q) P
  have hk : P'.ker = thetaAnnihilator n p q (matrixForm (D.frame.compress H.val)) :=
    (HyperbolicSplit.extend_ker P).trans
      ((liInteriorNormalPair_ker D hd).trans hlower)
  have hres : HyperbolicSplit.residual P = thetaAnnihilator n (p+1) (q+1) D.restricted :=
    liInteriorNormalPair_residual D hd
  let res : LiInteriorResidualSlots n p q D.restricted ≃ₗ[ℂ] HyperbolicSplit.residual P' :=
    ((LinearEquiv.ofEq _ _ hres.symm).prodCongr (LinearEquiv.refl ℂ _)).trans
      (HyperbolicSplit.residualProd P)
  let nul : thetaAnnihilator n p q (matrixForm (D.frame.compress H.val)) ≃ₗ[ℂ] P'.ker :=
    LinearEquiv.ofEq _ _ hk.symm
  obtain ⟨L,C,_,_,hj,g,b,_,hi,hdata⟩ := HyperbolicSplit.familyWithInertia P'
    (liInteriorPair (p:=p) (q:=q) D)
    (liInteriorPair_hermitian D) (liInteriorNormalPair_cross D hd)
    (liInteriorNormalPair_isotropic D)
  have hl : finrank ℂ L = finrank ℂ (quotientHR n p q (matrixForm (D.frame.compress H.val))) := by
    rwa [hk] at hj
  refine ⟨⟨L,C,hl,g,b,hi,liInteriorResidualBlocks D hd,?_⟩⟩
  intro t
  obtain ⟨e,he,hgram⟩ := hdata t
  let e' := ((LinearEquiv.refl ℂ (L × C)).prodCongr (res.prodCongr nul)).trans e
  refine ⟨e',?_,?_⟩
  · intro l c a z l' c' a' z'
    have h := he l c (res a) (nul z) l' c' (res a') (nul z')
    have hr (v : LiInteriorResidualSlots n p q D.restricted) :
        (res v).val = (v.1.val,v.2) := rfl
    rw [hr a,hr a'] at h
    change liInteriorPair D t (e ((l,c),(res a,nul z))) (e ((l',c'),(res a',nul z'))) = _
    simpa only [liInteriorResidualPair_apply,liInteriorRetained_apply] using h
  · intro i j
    change liInteriorPair D t (e (b i,(res 0,nul 0))) (e (b j,(res 0,nul 0))) = _
    rw [res.map_zero,nul.map_zero]
    exact hgram i j

/-- Li's interior block reduction (5.4), with the lower-weight annihilator
identity as the induction hypothesis. -/
theorem liHyperbolicBlocks (E H : matrixModel (Fin (n+1))) (hE : E.val.PosDef)
    (B : List (matrixModel (Fin (n+1)))) (hB : liRelativeGood E H B)
    (hrank : 2 ≤ H.val.rank) (hd : B.length+1+p+q+1=n)
    (hLower : ∀ U : LiRestrictionFrame n,
      liRelativeGood (U.hermitian E) (U.hermitian H) (B.map U.hermitian) →
      thetaAnnihilator n p q (factors ((H::B).map U.hermitian)).val =
        thetaAnnihilator n p q (matrixForm (U.compress H.val))) :
    ∃ D : LiInteriorDeformation E H B,
      Nonempty (LiInteriorBlockDecomposition D p q) := by
  obtain ⟨D⟩ := liInteriorDeformation_exists E H hE B hB (by omega) hrank
  exact ⟨D,liInteriorConstructBlocks D hd (hLower D.frame D.good_restrict)⟩


/-- The first mixed bidegree has an actual rank-three example and
a rank-two restriction. Its empty strict suffix makes the smaller
annihilator identity definitional. -/
theorem liHyperbolicBlocks_witness :
    let I : matrixModel (Fin 3) := ⟨1,Matrix.isHermitian_one⟩
    ∃ D : LiInteriorDeformation I I [],
      Nonempty (LiInteriorBlockDecomposition D 0 0) ∧ (D.frame.compress I.val).rank = 2 := by
  let I : matrixModel (Fin 3) := ⟨1,Matrix.isHermitian_one⟩
  have hp : I.val.PosDef := Matrix.PosDef.one
  have hr : I.val.rank = 3 := by
    change (1 : Matrix (Fin 3) (Fin 3) ℂ).rank = 3
    rw [Matrix.rank_one,Fintype.card_fin]
  have hB : liRelativeGood I I [] := by
    refine ⟨by decide,hp.posSemidef,?_,?_⟩
    · intro h
      rw [h,Matrix.rank_zero] at hr
      omega
    · intro j hj
      simp at hj
  have hLower (U : LiRestrictionFrame 2)
      (_ : liRelativeGood (U.hermitian I) (U.hermitian I) (([] : List (matrixModel (Fin 3))).map U.hermitian)) :
      thetaAnnihilator 2 0 0 (factors ((I::[]).map U.hermitian)).val =
        thetaAnnihilator 2 0 0 (matrixForm (U.compress I.val)) := by
    simp [factors,wedgePrefix]
    rfl
  obtain ⟨D,hD⟩ := liHyperbolicBlocks (p:=0) (q:=0) I I hp [] hB (by omega) (by decide) hLower
  exact ⟨D,hD,by rw [D.rank_restrict,hr]⟩

end
end AnisotropicBarriers
