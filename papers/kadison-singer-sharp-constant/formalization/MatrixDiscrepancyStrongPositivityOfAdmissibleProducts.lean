import MatrixDiscrepancyRankDecreasingAdmissibleDeformation
import MatrixDiscrepancyStronglyPositiveFormCone
import MatrixDiscrepancyConePreservingHyperplaneRestriction
import MatrixDiscrepancyRankOnePrefixRestrictionToItsHyperplane

open Matrix
open AnisotropicBarriers.RankOneRestriction
open scoped BigOperators ComplexOrder Topology

namespace AnisotropicBarriers

noncomputable section

private theorem strong_real_smul {d : ℕ} (a : ℝ) (x : FormAlgebra d) :
    a • x = (a:ℂ) • x := RCLike.real_smul_eq_coe_smul (K:=ℂ) a x

private theorem strong_unit (d : ℕ) : (1 : FormAlgebra d) ∈ liPositiveSums d 0 := by
  refine ⟨1,fun _ => 1,fun _ => Fin.elim0, by intro i; exact zero_le_one,?_⟩
  simp only [Fin.sum_univ_one,liDecomposablePositive,List.ofFn_zero,List.prod_nil]
  rw [strong_real_smul,Complex.ofReal_one,one_smul]

private theorem strong_add {d k : ℕ} {x y : FormAlgebra d}
    (hx : x ∈ liPositiveSums d k) (hy : y ∈ liPositiveSums d k) :
    x+y ∈ liPositiveSums d k := by
  obtain ⟨m,w,u,hw,rfl⟩ := hx
  obtain ⟨n,a,v,ha,rfl⟩ := hy
  refine ⟨m+n,Fin.addCases w a,Fin.addCases u v,?_,?_⟩
  · intro i
    refine Fin.addCases ?_ ?_ i
    · intro j; simpa using hw j
    · intro j; simpa using ha j
  · rw [Fin.sum_univ_add]
    simp

private theorem strong_smul {d k : ℕ} {x : FormAlgebra d} (c : ℝ) (hc : 0 ≤ c)
    (hx : x ∈ liPositiveSums d k) : c • x ∈ liPositiveSums d k := by
  obtain ⟨m,w,u,hw,rfl⟩ := hx
  refine ⟨m,fun i => c*w i,u,fun i => mul_nonneg hc (hw i),?_⟩
  rw [strong_real_smul c,Finset.smul_sum]
  apply Finset.sum_congr rfl
  intro i _
  rw [strong_real_smul (w i),smul_smul,strong_real_smul (c*w i),Complex.ofReal_mul]

private theorem strong_factor_mul {d k : ℕ} (u : Fin d → ℂ) {x : FormAlgebra d}
    (hx : x ∈ liPositiveSums d k) :
    liPositiveFactor u * x ∈ liPositiveSums d (k+1) := by
  obtain ⟨m,w,v,hw,rfl⟩ := hx
  refine ⟨m,w,fun i => Fin.cases u (v i),hw,?_⟩
  rw [Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro i _
  rw [strong_real_smul (w i),mul_smul_comm,strong_real_smul (w i)]
  congr 1
  simp [liDecomposablePositive,List.ofFn_succ]

private theorem strong_pull_hol {d e : ℕ} (C : Matrix (Fin e) (Fin d) ℂ) (u : Fin d → ℂ) :
    pull C (liHolomorphicForm u) = liHolomorphicForm (C *ᵥ u) := by
  simp only [liHolomorphicForm, map_sum, map_smul, pull_dz, Finset.smul_sum, smul_smul,
    Matrix.mulVec, dotProduct, Finset.sum_smul]
  rw [Finset.sum_comm]
  simp [mul_comm]

private theorem strong_pull_factor {d e : ℕ} (C : Matrix (Fin e) (Fin d) ℂ) (u : Fin d → ℂ) :
    pull C (liPositiveFactor u) = liPositiveFactor (C *ᵥ u) := by
  rw [liPositiveFactor, map_smul, map_mul, pull_conj, strong_pull_hol]
  rfl

private theorem strong_pull {d e k : ℕ} (C : Matrix (Fin e) (Fin d) ℂ)
    {x : FormAlgebra d} (hx : x ∈ liPositiveSums d k) :
    pull C x ∈ liPositiveSums e k := by
  obtain ⟨m,w,u,hw,rfl⟩ := hx
  refine ⟨m,w,fun i j => C *ᵥ u i j,hw,?_⟩
  rw [map_sum]
  apply Finset.sum_congr rfl
  intro i _
  have hm (t : ℝ) (x : FormAlgebra d) : pull C (t • x) = t • pull C x :=
    ((pull C).toLinearMap.restrictScalars ℝ).map_smul t x
  rw [hm]
  congr 1
  simp only [liDecomposablePositive,map_list_prod,List.map_ofFn,Function.comp_def,strong_pull_factor]

private theorem strong_factor_matrix {d : ℕ} (u : Fin d → ℂ) :
    matrixForm (rankOneMatrix u u) = liPositiveFactor u := by
  exact (hyperplaneRankOne_matrix u).symm

private theorem strong_single_matrix {d : ℕ} (i : Fin d) :
    matrixForm (Matrix.single i i (1:ℂ)) = liPositiveFactor (Pi.single i (1:ℂ)) := by
  rw [← strong_factor_matrix]
  apply congrArg matrixForm
  apply Matrix.ext
  intro j k
  by_cases hj : i = j
  · subst j
    by_cases hk : i = k
    · subst k
      simp [rankOneMatrix,Matrix.vecMulVec_apply,Matrix.single]
    · simp [rankOneMatrix,Matrix.vecMulVec_apply,Matrix.single,hk,Ne.symm hk]
  · by_cases hk : i = k
    · subst k
      simp [rankOneMatrix,Matrix.vecMulVec_apply,Matrix.single,hj,Ne.symm hj]
    · simp [rankOneMatrix,Matrix.vecMulVec_apply,Matrix.single,hj,hk,
        Ne.symm hj,Ne.symm hk]

private theorem strong_spectral_matrix {d : ℕ} (H : matrixModel (Fin d)) :
    H.val = (H.property.eigenvectorUnitary : Matrix (Fin d) (Fin d) ℂ) *
      Matrix.diagonal (fun i => (H.property.eigenvalues i : ℂ)) *
      (H.property.eigenvectorUnitary : Matrix (Fin d) (Fin d) ℂ)ᴴ := by
  have h := H.property.spectral_theorem
  rw [Unitary.conjStarAlgAut_apply] at h
  exact h

private theorem strong_matrixForm_sum {d : ℕ} {ι : Type*}
    (s : Finset ι) (f : ι → Matrix (Fin d) (Fin d) ℂ) :
    matrixForm (∑ i ∈ s, f i) = ∑ i ∈ s, matrixForm (f i) := by
  classical
  induction s using Finset.induction_on with
  | empty => simp [matrixForm]
  | insert i s hi ih => simp only [Finset.sum_insert hi,matrixForm_add,ih]

private theorem strong_psd_head {d : ℕ} (H : matrixModel (Fin d)) (hH : H.val.PosSemidef) :
    matrixForm H.val ∈ liPositiveSums d 1 := by
  let U : Matrix (Fin d) (Fin d) ℂ := H.property.eigenvectorUnitary
  let eigs := H.property.eigenvalues
  let D := Matrix.diagonal (fun i => (eigs i : ℂ))
  have hD : matrixForm D ∈ liPositiveSums d 1 := by
    refine ⟨d,eigs,fun i _ => Pi.single i (1:ℂ),fun i => hH.eigenvalues_nonneg i,?_⟩
    change matrixForm (Matrix.diagonal fun i => (eigs i : ℂ)) = _
    rw [← Matrix.sum_single_eq_diagonal,strong_matrixForm_sum]
    apply Finset.sum_congr rfl
    intro i _
    have hh : Matrix.single i i (eigs i:ℂ) = (eigs i:ℂ) • Matrix.single i i (1:ℂ) := by
      rw [Matrix.smul_single,smul_eq_mul,mul_one]
    rw [hh,matrixForm_smul,strong_single_matrix]
    simp only [liDecomposablePositive,List.ofFn_succ,List.ofFn_zero,List.prod_cons,
      List.prod_nil,mul_one]
    rw [strong_real_smul]
  have hHval : H.val = U * D * Uᴴ := strong_spectral_matrix H
  rw [hHval,← pull_matrix]
  exact strong_pull U hD

private theorem strong_rank_one_head {d : ℕ} (H : matrixModel (Fin d))
    (hH : H.val.PosSemidef) (hr : H.val.rank = 1) :
    ∃ (u : Fin d → ℂ) (c : ℝ), u ≠ 0 ∧ 0 < c ∧
      matrixForm H.val = (c:ℂ) • hyperplaneRankOne u := by
  classical
  let eigs := H.property.eigenvalues
  have hc : Fintype.card {i // eigs i ≠ 0} = 1 := H.property.rank_eq_card_non_zero_eigs.symm.trans hr
  obtain ⟨i⟩ : Nonempty {i // eigs i ≠ 0} := Fintype.card_pos_iff.mp (by rw [hc]; decide)
  have hu (j : {i // eigs i ≠ 0}) : i = j :=
    Fintype.card_le_one_iff.mp hc.le i j
  have hother (j : Fin d) (hj : j ≠ i.val) : eigs j = 0 := by
    by_contra hn
    exact hj (congrArg Subtype.val (hu ⟨j,hn⟩)).symm
  have hi : 0 < eigs i.val := lt_of_le_of_ne (hH.eigenvalues_nonneg _) i.property.symm
  let U : Matrix (Fin d) (Fin d) ℂ := H.property.eigenvectorUnitary
  let x : Fin d → ℂ := Pi.single i.val 1
  let u := U *ᵥ x
  have hUne : u ≠ 0 := by
    intro hz
    have hu' := congrArg (fun v => Uᴴ *ᵥ v) hz
    have hU : Uᴴ*U = 1 := Unitary.star_mul_self_of_mem H.property.eigenvectorUnitary.property
    change Uᴴ *ᵥ (U *ᵥ x) = Uᴴ *ᵥ 0 at hu'
    rw [Matrix.mulVec_mulVec,hU,Matrix.one_mulVec,Matrix.mulVec_zero] at hu'
    have hv := congrFun hu' i.val
    simp [x] at hv
  refine ⟨u,eigs i.val,hUne,hi,?_⟩
  have hdiag : Matrix.diagonal (fun j => (eigs j : ℂ)) =
      (eigs i.val:ℂ) • Matrix.single i.val i.val (1:ℂ) := by
    rw [Matrix.smul_single,smul_eq_mul,mul_one,← Matrix.diagonal_single]
    apply congrArg Matrix.diagonal
    funext j
    by_cases hj : j=i.val
    · subst j
      simp
    · simp [hother j hj,hj]
  have hHval := strong_spectral_matrix H
  have he := congrArg matrixForm hHval
  change matrixForm H.val =
    matrixForm (U*Matrix.diagonal (fun j => (eigs j:ℂ))*Uᴴ) at he
  rw [he,← pull_matrix,hdiag,matrixForm_smul,strong_single_matrix,map_smul,strong_pull_factor]
  rfl

private theorem strong_rank_pos {d : ℕ} (H : matrixModel (Fin d)) (hne : H.val ≠ 0) :
    0 < H.val.rank := by
  by_contra! hr
  have hc : Fintype.card {i // H.property.eigenvalues i ≠ 0} = 0 := by
    rw [← H.property.rank_eq_card_non_zero_eigs]
    omega
  have hz (i : Fin d) : H.property.eigenvalues i = 0 := by
    by_contra hi
    have hpos : 0 < Fintype.card {i // H.property.eigenvalues i ≠ 0} :=
      Fintype.card_pos_iff.mpr ⟨⟨i,hi⟩⟩
    omega
  have hh := strong_spectral_matrix H
  have hD : (Matrix.diagonal fun i => (H.property.eigenvalues i : ℂ)) = 0 := by
    simp [hz]
  rw [hD,Matrix.mul_zero,Matrix.zero_mul] at hh
  exact hne hh

private theorem strong_strict_from_relative {d : ℕ} (E : matrixModel (Fin d)) (hE : E.val.PosDef)
    (hr : ∀ (H : matrixModel (Fin d)) (B : List (matrixModel (Fin d))), liRelativeGood E H B →
      wedgePrefix ((H::B).map Subtype.val) ∈ liPositiveSums d (B.length+1))
    (B : List (matrixModel (Fin d))) (hB : liStrictContinuation E [] B) :
    wedgePrefix (B.map Subtype.val) ∈ liPositiveSums d B.length := by
  cases B with
  | nil => exact strong_unit d
  | cons H T => exact hr H T (first_positive E H hE T hB).2

private theorem strong_rank_one_transfer {n : ℕ} (U : LiRestrictionFrame n)
    (P : liPrefixModel (n+1)) (H : matrixModel (Fin (n+1))) {b c : ℝ} {u : Fin (n+1) → ℂ}
    (hb : 0 < b) (hH : H.val = (b:ℂ) • U.normalForm.val)
    (hR : RankOnePrefixReduction U P H b)
    (hc : 0 < c) (hform : matrixForm H.val = (c:ℂ) • hyperplaneRankOne u)
    (B : List (matrixModel (Fin (n+1))))
    (hs : wedgePrefix ((B.map U.hermitian).map Subtype.val) ∈ liPositiveSums n B.length) :
    wedgePrefix ((H::B).map Subtype.val) ∈ liPositiveSums (n+1) (B.length+1) := by
  let x := wedgePrefix ((B.map U.hermitian).map Subtype.val)
  let y := wedgePrefix (B.map Subtype.val)
  have hkill : matrixForm H.val * (y - pull U.tail x) = 0 := by
    apply (restrict_kernel U H hb hH _).mp
    rw [map_sub,restrict_section]
    exact sub_eq_zero.mpr (hR.factors B)
  rw [mul_sub,sub_eq_zero] at hkill
  have hpos := strong_smul c hc.le (strong_factor_mul u (strong_pull U.tail hs))
  rw [strong_real_smul] at hpos
  change matrixForm H.val * y ∈ _
  rw [hkill,hform,smul_mul_assoc]
  exact hpos

private theorem strong_relative (d : ℕ) :
    ∀ (E H : matrixModel (Fin d)), E.val.PosDef →
      ∀ (B : List (matrixModel (Fin d))), liRelativeGood E H B →
        wedgePrefix ((H::B).map Subtype.val) ∈ liPositiveSums d (B.length+1) := by
  induction d with
  | zero =>
    intro E H hE B hB
    have hl := hB.1
    omega
  | succ n ihDim =>
    intro E H hE B hB
    have hmain (r : ℕ) : ∀ (H : matrixModel (Fin (n+1))) (B : List (matrixModel (Fin (n+1)))),
        liRelativeGood E H B → H.val.rank = r →
        wedgePrefix ((H::B).map Subtype.val) ∈ liPositiveSums (n+1) (B.length+1) := by
      induction r using Nat.strong_induction_on with
      | h r ihRank =>
        intro H B hB hr
        by_cases hempty : B = []
        · subst B
          simpa [wedgePrefix] using strong_psd_head H hB.2.1
        have hrpos : 0 < r := hr ▸ strong_rank_pos H hB.2.2.1
        by_cases hrone : r = 1
        · obtain ⟨u,c,hu,hc,hform⟩ := strong_rank_one_head H hB.2.1 (hr.trans hrone)
          let P : liPrefixModel (n+1) := ⟨E,hE,B,by have := hB.1; omega⟩
          obtain ⟨U,b,hb,_,hH,_,hred⟩ := rankOnePrefixRestriction P u hu H c hc hform
          have hstrict : liStrictContinuation E [H] B :=
            (liRelativeGood_iff_continuation E H B).mp hB |>.2.2
          have hcomp : liStrictContinuation (U.hermitian E) [] (B.map U.hermitian) :=
            (hred.strictContinuation [] B).mp hstrict
          have he : (U.hermitian E).val.PosDef := U.compress_posDef hE
          have hSmall := strong_strict_from_relative (U.hermitian E) he
            (fun A T hA => ihDim (U.hermitian E) A he T hA) (B.map U.hermitian) hcomp
          exact strong_rank_one_transfer U P H hb hH hred hc hform B (by simpa using hSmall)
        · have h2 : 2 ≤ H.val.rank := by omega
          obtain ⟨R,K,a,ha,_,_,_,_,ht,hm,hp,_,hmiddle⟩ := liRankSplit E H hE B hB h2
          let Hm := liRankSplitMove H R (-1)
          let Hp := liRankSplitMove H R 1
          let Bm := liRankSplitSuffix B a K (-1)
          let Bp := liRankSplitSuffix B a K 1
          have hmr : Hm.val.rank < r := by change (liRankSplitMove H R (-1)).val.rank < r; omega
          have hpr : Hp.val.rank < r := by change (liRankSplitMove H R 1).val.rank < r; omega
          have hBm : Bm.length = B.length := by simp [Bm,liRankSplitSuffix,ha]
          have hBp : Bp.length = B.length := by simp [Bp,liRankSplitSuffix,ha]
          have HmGood : liRelativeGood E Hm Bm := ht (-1) (by constructor <;> norm_num)
          have HpGood : liRelativeGood E Hp Bp := ht 1 (by constructor <;> norm_num)
          have pm := ihRank Hm.val.rank hmr Hm Bm HmGood rfl
          have pp := ihRank Hp.val.rank hpr Hp Bp HpGood rfl
          rw [hBm] at pm
          rw [hBp] at pp
          rw [hmiddle]
          have hsum := strong_smul (1/2 : ℝ) (by norm_num) (strong_add pm pp)
          rw [strong_real_smul] at hsum
          simpa only [Complex.ofReal_div,Complex.ofReal_one,Complex.ofReal_ofNat] using hsum
    exact hmain H.val.rank H B hB rfl

/-- The strong-positive cone contains every relatively good product and every good product. -/
theorem liStrongPositive {d : ℕ} (E : matrixModel (Fin d)) (hE : E.val.PosDef) :
    (∀ (H : matrixModel (Fin d)) (B : List (matrixModel (Fin d))), liRelativeGood E H B →
      wedgePrefix ((H::B).map Subtype.val) ∈ liPositiveSums d (B.length+1)) ∧
    (∀ B : List (matrixModel (Fin d)), liStrictContinuation E [] B →
      wedgePrefix (B.map Subtype.val) ∈ liPositiveSums d B.length) := by
  have hr := fun H B hg => strong_relative d E H hE B hg
  exact ⟨hr,fun B hB => strong_strict_from_relative E hE hr B hB⟩

/-- Limits of good products of a fixed degree remain in the finite-sum positive cone. -/
theorem liStrongPositive_closure {d k : ℕ} (E : matrixModel (Fin d)) (hE : E.val.PosDef) :
    let _ : TopologicalSpace (FormAlgebra d) := moduleTopology ℂ (FormAlgebra d)
    closure {x : FormAlgebra d | ∃ B : List (matrixModel (Fin d)), B.length=k ∧
      liStrictContinuation E [] B ∧ x=wedgePrefix (B.map Subtype.val)} ⊆ liPositiveSums d k := by
  let _ : TopologicalSpace (FormAlgebra d) := moduleTopology ℂ (FormAlgebra d)
  apply closure_minimal _ (liPositiveCone d k)
  rintro x ⟨B,hB,hgood,rfl⟩
  exact hB ▸ (liStrongPositive E hE).2 B hgood

/-- A singular first factor with strict nonempty continuation has a nonzero strongly
positive terminal product. -/
theorem liStrongPositive_singular_witness :
    liE11.val.det = 0 ∧
      wedgePrefix ([liE11,determinantDirection].map Subtype.val) ≠ 0 ∧
      wedgePrefix ([liE11,determinantDirection].map Subtype.val) ∈ liPositiveSums 2 2 := by
  refine ⟨liE11_singular,?_ ,?_⟩
  · exact liRelativeGood_partial_ne_zero liE11_relative 1 (by decide)
  · exact (liStrongPositive determinantDirection Matrix.PosDef.one).1
      liE11 [determinantDirection] liE11_relative

end
end AnisotropicBarriers
