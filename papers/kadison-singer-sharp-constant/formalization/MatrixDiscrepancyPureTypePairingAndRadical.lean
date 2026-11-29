import MatrixDiscrepancyStrongPositivityOfAdmissibleProducts
import MatrixDiscrepancyStrictPrefixDominationByTheSignAverage
import MatrixDiscrepancyStrongPositivitySurvivesClosedPrefixContinuation
import MatrixDiscrepancyAnnihilatorExteriorQuotient
import MatrixDiscrepancyClassicalHermitianLefschetzSign
import MatrixDiscrepancyRankOnePrefixRestrictionToItsHyperplane

open Matrix
open AnisotropicBarriers.RankOneRestriction
open scoped BigOperators ComplexOrder

namespace AnisotropicBarriers

noncomputable section

private theorem pure_hol_degree_le {d : ℕ} (s : Finset (FormLabel d)) :
    formHolomorphicDegree s ≤ d := by
  classical
  let T := s.filter fun j => j.val % 2 = 0
  let f (j : T) : Fin d := ⟨j.val.val / 2, by have := j.val.isLt; omega⟩
  have hf : Function.Injective f := by
    intro i j h
    have hi := (Finset.mem_filter.mp i.property).2
    have hj := (Finset.mem_filter.mp j.property).2
    have h' := congrArg Fin.val h
    change i.val.val / 2 = j.val.val / 2 at h'
    exact Subtype.ext (Fin.ext (by omega))
  change T.card ≤ d
  simpa only [Fintype.card_coe,Fintype.card_fin] using Fintype.card_le_of_injective f hf

private theorem pure_hol_degree_zero {d p q : ℕ} {x : FormAlgebra d}
    (hx : x ∈ forms d p q) (hp : d < p) : x = 0 := by
  apply (exteriorFormBasis d).repr.injective
  ext s
  rw [map_zero,Finsupp.zero_apply]
  apply forms_coeff_zero hx s (Or.inl ?_)
  intro h
  exact hp.not_ge (h ▸ pure_hol_degree_le s)

private theorem pure_classical_primitive {d p : ℕ} (E : matrixModel (Fin d))
    (hp : p ≤ d) {x : FormAlgebra d} (hx : x ∈ forms d p 0) :
    lefschetzPrimitive E.val p 0 x := by
  rw [lefschetzPrimitive,lefschetzWedge_pow_apply]
  let m := d-(p+0)+1
  have hf := wedge_mem_forms (formPower11_mem ⟨matrixForm E.val,matrixForm_mem_forms _⟩ m) hx
  exact pure_hol_degree_zero hf (by dsimp [m]; omega)

private theorem pure_classical_nonnegative {d p : ℕ} (E : matrixModel (Fin d))
    (hE : E.val.PosDef) (hp : p ≤ d) (x : forms d p 0) :
    0 ≤ (liHRRaw d p 0 (matrixForm E.val^(d-p)) x.val x.val).re ∧
    ((liHRRaw d p 0 (matrixForm E.val^(d-p)) x.val x.val).re = 0 ↔ x.val = 0) := by
  by_cases hx : x.val = 0
  · simp [hx,liHRRaw]
  have h := ordinaryPrimitive_positive hE (by omega : p+0 ≤ d) x.property
    (pure_classical_primitive E hp x.property) hx
  rw [Nat.add_zero] at h
  exact ⟨h.le,⟨fun hz => (h.ne' hz).elim,fun hz => (hx hz).elim⟩⟩

private theorem pure_pull_hol {d e : ℕ} (C : Matrix (Fin e) (Fin d) ℂ) (u : Fin d → ℂ) :
    pull C (liHolomorphicForm u) = liHolomorphicForm (C *ᵥ u) := by
  simp only [liHolomorphicForm,map_sum,map_smul,pull_dz,Finset.smul_sum,smul_smul,
    Matrix.mulVec,dotProduct,Finset.sum_smul]
  rw [Finset.sum_comm]
  simp [mul_comm]

private theorem pure_pull_positive {d e : ℕ} (C : Matrix (Fin e) (Fin d) ℂ) (u : Fin d → ℂ) :
    pull C (liPositiveFactor u) = liPositiveFactor (C *ᵥ u) := by
  rw [liPositiveFactor,map_smul,map_mul,pull_conj,pure_pull_hol]
  rfl

private theorem pure_pull_decomposable {d e k : ℕ} (C : Matrix (Fin e) (Fin d) ℂ)
    (u : Fin k → Fin d → ℂ) :
    pull C (liDecomposablePositive u) = liDecomposablePositive (fun i => C *ᵥ u i) := by
  simp only [liDecomposablePositive,map_list_prod,List.map_ofFn,Function.comp_def,pure_pull_positive]

private theorem pure_rank_factor {d : ℕ} (u : Fin d → ℂ) :
    liPositiveFactor u = matrixForm (rankOneMatrix u u) :=
  hyperplaneRankOne_matrix u


/-- A decomposable positive mixed factor removes one positive normal
coordinate at each step, leaving the positive pure reference pairing. -/
private theorem pure_decomposable {d k p : ℕ} (E : matrixModel (Fin d))
    (hE : E.val.PosDef) (u : Fin k → Fin d → ℂ) (hp : k+p ≤ d) (x : forms d p 0) :
    let G := liDecomposablePositive u
    let Q := (liHRRaw d p 0 (G * matrixForm E.val^(d-(k+p))) x.val x.val).re
    0 ≤ Q ∧ (Q = 0 ↔ G * x.val = 0) := by
  induction k generalizing d with
  | zero =>
    simpa [liDecomposablePositive] using pure_classical_nonnegative E hE (by omega) x
  | succ k ih =>
    cases d with
    | zero => omega
    | succ n =>
      let v (i : Fin k) := u i.succ
      let G := liDecomposablePositive v
      have hG : liDecomposablePositive u = liPositiveFactor (u 0) * G := by
        simp [liDecomposablePositive,List.ofFn_succ,G,v]
      by_cases hu : u 0 = 0
      · simp [hG,hu,liHRRaw]
      let H : matrixModel (Fin (n+1)) :=
        ⟨rankOneMatrix (u 0) (u 0), (Matrix.posSemidef_vecMulVec_self_star (u 0)).isHermitian⟩
      obtain ⟨U,b,hb,_,hK,_⟩ := adapted_rank_one (u 0) hu H 1 (by norm_num) (by simp [H])
      let m := n-(k+p)
      have heq : n+1-(k+1+p)=m := by dsimp [m]; omega
      let y : forms n p 0 := ⟨restrict U x.val,pull_mem U.tailᴴ x.property⟩
      let v' (i : Fin k) := U.tailᴴ *ᵥ v i
      have hi := ih (U.hermitian E) (U.compress_posDef hE) v' (by omega) y
      have hR : restrict U G = liDecomposablePositive v' := pure_pull_decomposable U.tailᴴ v
      have hX : formConj n y.val = restrict U (formConj (n+1) x.val) :=
        (pull_conj U.tailᴴ x.val).symm
      have hF : G ∈ forms (n+1) k k := liDecomposablePositive_mem v
      have hpow : matrixForm E.val^m ∈ forms (n+1) m m :=
        formPower11_mem ⟨matrixForm E.val,matrixForm_mem_forms _⟩ m
      let W := G * matrixForm E.val^m * x.val * formConj (n+1) x.val
      have hW : W ∈ forms (n+1) n n := by
        have hj := wedge_mem_forms (wedge_mem_forms (wedge_mem_forms hF hpow) x.property)
          (formConj_mem_forms x.property)
        have a : k+m+p+0=n := by dsimp [m]; omega
        have b : k+m+0+p=n := by dsimp [m]; omega
        simpa only [a,b] using hj
      have hs : (liHRRaw (n+1) p 0 (liDecomposablePositive u * matrixForm E.val^m) x.val x.val).re =
          b * (liHRRaw n p 0 (liDecomposablePositive v' * matrixForm (U.hermitian E).val^m) y.val y.val).re := by
        have hh := restrict_top U H hb hK W hW
        simp only [W,map_mul,map_pow,restrict_matrix,hR,← hX] at hh
        change formTopCoefficient (n+1) (matrixForm H.val * W) = _ at hh
        unfold liHRRaw
        rw [hG,pure_rank_factor]
        change (liHRSign p 0 * formTopCoefficient (n+1)
          (matrixForm H.val * G * matrixForm E.val^m * x.val * formConj (n+1) x.val)).re = _
        rw [show matrixForm H.val * G * matrixForm E.val^m * x.val *
            formConj (n+1) x.val = matrixForm H.val * W by simp only [W,mul_assoc],hh]
        rw [←mul_left_comm (b:ℂ)]
        rw [Complex.mul_re,Complex.ofReal_re,Complex.ofReal_im,zero_mul,sub_zero]
        rfl
      have hnull : liDecomposablePositive u * x.val = 0 ↔ liDecomposablePositive v' * y.val = 0 := by
        rw [hG,pure_rank_factor,mul_assoc,← (restrict_kernel U H hb hK (G*x.val)),map_mul,hR]
      dsimp at hi ⊢
      rw [heq,hs,hnull]
      refine ⟨mul_nonneg hb.le hi.1,?_⟩
      exact ⟨fun h => hi.2.mp ((mul_eq_zero.mp h).resolve_left hb.ne'),
        fun h => by rw [hi.2.mpr h,mul_zero]⟩


private theorem pure_real_smul {d : ℕ} (a : ℝ) (x : FormAlgebra d) :
    a • x = (a:ℂ) • x := RCLike.real_smul_eq_coe_smul (K:=ℂ) a x

private def pure_diagonal {d p q : ℕ} (x : forms d p q) : FormAlgebra d →ₗ[ℝ] ℝ where
  toFun Ω := (liHRRaw d p q Ω x.val x.val).re
  map_add' A B := by unfold liHRRaw; simp only [add_mul,map_add,mul_add,Complex.add_re]
  map_smul' c A := by
    change (liHRRaw d p q (c • A) x.val x.val).re = c * (liHRRaw d p q A x.val x.val).re
    rw [pure_real_smul c A]
    unfold liHRRaw
    rw [smul_mul_assoc,smul_mul_assoc,map_smul,smul_eq_mul,← mul_left_comm (c:ℂ),
      Complex.mul_re,Complex.ofReal_re,Complex.ofReal_im,zero_mul,sub_zero]

private theorem pure_even_comm {d r s t : ℕ} {x y : FormAlgebra d}
    (hx : x ∈ forms d r r) (hy : y ∈ forms d s t) : x*y=y*x := by
  have h : Even ((s+t)*(r+r)) := (show Even (r+r) from ⟨r,rfl⟩).mul_left _
  simpa only [h.neg_one_pow,one_smul] using forms_graded_comm hx hy

/-- The reference pairing in every pure holomorphic type detects the actual
annihilator, including zero coefficients in a strongly positive sum. -/
private theorem pure_positive_hol {d p k : ℕ} (E : matrixModel (Fin d)) (hE : E.val.PosDef)
    {Ω : FormAlgebra d} (hΩ : Ω ∈ liPositiveSums d k) (hd : k+p ≤ d) (x : forms d p 0) :
    let Q := pure_diagonal x (Ω * matrixForm E.val^(d-(k+p)))
    0 ≤ Q ∧ (Q = 0 ↔ Ω*x.val=0) := by
  obtain ⟨r,w,u,hw,rfl⟩ := hΩ
  let S (i : Fin r) := liDecomposablePositive (u i)
  let Z := matrixForm E.val^(d-(k+p))
  have hterm (i : Fin r) : 0 ≤ pure_diagonal x (S i * Z) ∧
      (pure_diagonal x (S i * Z) = 0 ↔ S i * x.val = 0) :=
    pure_decomposable E hE (u i) hd x
  have hcoeff (Y : FormAlgebra d) :
      (∑ i, w i • S i) * Y = ∑ i, w i • (S i * Y) := by
    rw [Finset.sum_mul]
    apply Finset.sum_congr rfl
    intro i _
    simp only [pure_real_smul,smul_mul_assoc]
  have hQ : pure_diagonal x ((∑ i, w i • S i) * Z) =
      ∑ i, w i * pure_diagonal x (S i * Z) := by
    rw [hcoeff Z,map_sum]
    exact Finset.sum_congr rfl fun i _ => (pure_diagonal x).map_smul (w i) (S i * Z)
  change 0 ≤ pure_diagonal x ((∑ i, w i • S i) * Z) ∧
    (pure_diagonal x ((∑ i, w i • S i) * Z) = 0 ↔ (∑ i, w i • S i)*x.val=0)
  have hnon (i : Fin r) : 0 ≤ w i * pure_diagonal x (S i * Z) := mul_nonneg (hw i) (hterm i).1
  constructor
  · rw [hQ]
    exact Finset.sum_nonneg (fun i _ => hnon i)
  constructor
  · intro hz
    rw [hQ,Finset.sum_eq_zero_iff_of_nonneg (fun i _ => hnon i)] at hz
    rw [hcoeff]
    apply Finset.sum_eq_zero
    intro i hi
    rcases mul_eq_zero.mp (hz i hi) with h | h
    · rw [h,pure_real_smul,Complex.ofReal_zero,zero_smul]
    · rw [(hterm i).2.mp h,pure_real_smul,smul_zero]
  · intro hz
    have hZ : Z ∈ forms d (d-(k+p)) (d-(k+p)) :=
      formPower11_mem ⟨matrixForm E.val,matrixForm_mem_forms _⟩ _
    change (liHRRaw d p 0 ((∑ i, w i • S i)*Z) x.val x.val).re = 0
    unfold liHRRaw
    rw [mul_assoc _ Z x.val,pure_even_comm hZ x.property,← mul_assoc _ x.val Z,hz]
    simp


private theorem pure_wedge_append {d : ℕ} (T B : List (matrixModel (Fin d))) :
    wedgePrefix ((T++B).map Subtype.val) =
      wedgePrefix (T.map Subtype.val) * wedgePrefix (B.map Subtype.val) := by
  simp [wedgePrefix,List.map_append,List.prod_append]

/-- Strictly appending factors to an almost-good prefix preserves the exact
closed-prefix tests, including the preceding product's nonvanishing. -/
theorem liAlmostGoodPrefix_append_strict {d : ℕ} (E : matrixModel (Fin d))
    (T B : List (matrixModel (Fin d))) (hT : liAlmostGoodPrefix E T)
    (hB : liStrictContinuation E T B) : liAlmostGoodPrefix E (T++B) := by
  refine ⟨by simpa only [List.length_append] using hB.1,fun j hj => ?_⟩
  by_cases hlt : j < T.length
  · simpa only [List.take_append_of_le_length hlt.le,List.getElem_append_left hlt] using hT.2 j hlt
  · have hge := Nat.le_of_not_gt hlt
    have hindex : j-T.length < B.length := by
      rw [List.length_append] at hj
      omega
    have hcone := hB.2 (j-T.length) hindex
    have he : (T++B).take j = T ++ B.take (j-T.length) := by
      rw [List.take_append,List.take_of_length_le hge]
    rw [he,List.getElem_append_right hge]
    refine ⟨?_,subset_closure hcone⟩
    intro hz
    have hpos := (liPrefixCone_mem_iff_wedge E B[j-T.length] _ hcone.1).mp hcone 0 (Nat.zero_le _)
    rw [hz,zero_mul,map_zero,Complex.zero_re] at hpos
    exact (lt_irrefl 0) hpos

private theorem pure_average_positive {d k : ℕ} (n : ℕ) (b : Bool)
    (f : (Fin (n+1) → Bool) → FormAlgebra d)
    (hf : ∀ σ, f σ ∈ liPositiveSums d k) :
    dominationSignAverage n b f ∈ liPositiveSums d k := by
  induction n generalizing b with
  | zero => exact hf _
  | succ n ih =>
    exact domination_positive_smul _ (by norm_num) (domination_positive_add
      (ih b _ (fun _ => hf _)) (ih (!b) _ (fun _ => hf _)))

private theorem pure_strict_difference {d : ℕ} (E : matrixModel (Fin d)) (hE : E.val.PosDef)
    (T B : List (matrixModel (Fin d))) (hT : liAlmostGoodPrefix E T)
    (hB : liStrictContinuation E T B) (hs : 0 < B.length) :
    ∃ δ : ℝ, 0 < δ ∧
      wedgePrefix ((T++B).map Subtype.val) -
        δ^B.length • (wedgePrefix (T.map Subtype.val) * matrixForm E.val^B.length)
        ∈ liPositiveSums d (T.length+B.length) := by
  obtain ⟨n,hn⟩ := Nat.exists_eq_succ_of_ne_zero hs.ne'
  let U : Fin (n+1) → matrixModel (Fin d) := fun i => B.get (Fin.cast hn.symm i)
  have hU : List.ofFn U = B := by
    apply List.ext_getElem
    · simpa only [List.length_ofFn] using hn.symm
    · intro i hi hj
      rw [List.getElem_ofFn]
      rfl
  obtain ⟨r,hr,hball⟩ := domination_all_signs E T U (hU ▸ hB)
  let δ := r/2
  have hδ : 0 < δ := by dsimp [δ]; linarith
  have hδr : |δ| < r := by rw [abs_of_pos hδ]; dsimp [δ]; linarith
  let F := wedgePrefix (T.map Subtype.val)
  let f (σ : Fin (n+1) → Bool) := F * wedgePrefix
    ((List.ofFn (fun i => dominationShift E (U i) δ (σ i))).map Subtype.val)
  have hpos (σ : Fin (n+1) → Bool) : f σ ∈ liPositiveSums d (T.length+n+1) := by
    let S := List.ofFn (fun i => dominationShift E (U i) δ (σ i))
    have hg := liAlmostGoodPrefix_append_strict E T S hT (hball δ hδr σ)
    have hx := closedPrefixStrongPositive E hE (T++S) hg
    simpa only [pure_wedge_append,List.length_append,S,List.length_ofFn,Nat.add_assoc] using hx
  have hav := pure_average_positive n true f hpos
  have hform := domination_odd_average E F U δ
  change dominationSignAverage n true f = _ at hform
  rw [hform,hU,←pure_wedge_append] at hav
  have hn' : B.length = n+1 := hn
  exact ⟨δ,hδ,by simpa only [hn',Nat.add_assoc] using hav⟩


private theorem pure_dominated_hol {d p k r : ℕ} (E : matrixModel (Fin d)) (hE : E.val.PosDef)
    {Ω A : FormAlgebra d} (hΩ : Ω ∈ liPositiveSums d k) (hd : k+p ≤ d) (hr : r+p=d)
    {c : ℝ} (hc : 0 < c)
    (hdom : A - c • (Ω * matrixForm E.val^(d-(k+p))) ∈ liPositiveSums d r)
    (hzero : ∀ x : forms d p 0, Ω*x.val=0 → A*x.val=0) (x : forms d p 0) :
    0 ≤ pure_diagonal x A ∧ (pure_diagonal x A = 0 ↔ Ω*x.val=0) := by
  let Q := pure_diagonal x (Ω * matrixForm E.val^(d-(k+p)))
  have hQ : 0 ≤ Q ∧ (Q = 0 ↔ Ω*x.val=0) := pure_positive_hol E hE hΩ hd x
  have hD := (pure_positive_hol E hE hdom hr.le x).1
  rw [show d-(r+p)=0 by omega,pow_zero,mul_one,map_sub,map_smul] at hD
  change 0 ≤ pure_diagonal x A - c * Q at hD
  constructor
  · exact (mul_nonneg hc.le hQ.1).trans (sub_nonneg.mp hD)
  constructor
  · intro hz
    have hh : Q=0 := by nlinarith [mul_nonneg hc.le hQ.1]
    exact hQ.2.mp hh
  · intro hz
    have hz' := hzero x hz
    change (liHRRaw d p 0 A x.val x.val).re = 0
    simp [liHRRaw,hz']

private theorem pure_left_annihilator {d p q r : ℕ} (Ω C : FormAlgebra d)
    (hC : C ∈ forms d r r) (x : forms d p q) (h : Ω*x.val=0) :
    (Ω*C)*x.val=0 := by
  rw [mul_assoc,pure_even_comm hC x.property,← mul_assoc,h,zero_mul]

private theorem pure_strict_hol {d p : ℕ} (E : matrixModel (Fin d)) (hE : E.val.PosDef)
    (T B : List (matrixModel (Fin d))) (hT : liAlmostGoodPrefix E T)
    (hB : liStrictContinuation E T B) (hd : T.length+B.length+p=d) (x : forms d p 0) :
    let Θ := wedgePrefix (T.map Subtype.val)
    let Ω := wedgePrefix ((T++B).map Subtype.val)
    0 ≤ pure_diagonal x Ω ∧ (pure_diagonal x Ω = 0 ↔ Θ*x.val=0) := by
  have hΘ := closedPrefixStrongPositive E hE T hT
  have hexp : d-(T.length+p)=B.length := by omega
  cases B with
  | nil => simpa only [hexp,List.length_nil,pow_zero,mul_one,List.append_nil] using
      pure_positive_hol E hE hΘ (by omega) x
  | cons B' Bs =>
    have hs : 0 < (B'::Bs).length := by simp
    obtain ⟨δ,hδ,hdom⟩ := pure_strict_difference E hE T (B'::Bs) hT hB hs
    refine pure_dominated_hol E hE hΘ (by omega) hd (pow_pos hδ (B'::Bs).length) ?_ ?_ x
    · rw [hexp]
      exact hdom
    · intro y hy
      rw [pure_wedge_append]
      exact pure_left_annihilator _ _ (factors (B'::Bs)).property y hy

private theorem pure_relative_hol {d p : ℕ} (E H : matrixModel (Fin d)) (hE : E.val.PosDef)
    (B : List (matrixModel (Fin d))) (hB : liRelativeGood E H B)
    (hd : B.length+1+p=d) (x : forms d p 0) :
    let Ω := wedgePrefix ((H::B).map Subtype.val)
    0 ≤ pure_diagonal x Ω ∧ (pure_diagonal x Ω = 0 ↔ matrixForm H.val*x.val=0) := by
  have hsingle : liRelativeGood E H [] := by
    refine ⟨by simp; have := hB.1; omega,hB.2.1,hB.2.2.1,?_⟩
    intro i hi
    simp at hi
  have hΘ : matrixForm H.val ∈ liPositiveSums d 1 := by
    simpa [wedgePrefix] using (liStrongPositive E hE).1 H [] hsingle
  have hexp : d-(1+p)=B.length := by omega
  cases B with
  | nil =>
    simpa [hexp,wedgePrefix] using pure_positive_hol E hE hΘ (by omega) x
  | cons C B =>
    let P : liPrefixModel d := ⟨E,hE,C::B,by have := hB.1; omega⟩
    have hstrict : liStrictContinuation P.reference (Option.some H).toList P.factors :=
      (liRelativeGood_iff_continuation E H (C::B)).mp hB |>.2.2
    obtain ⟨δ,hδ,hdom⟩ := strictProductDomination P (some H)
      (by simpa using hB.2.1) hstrict (by simp [P])
    have hdom' : wedgePrefix ((H::C::B).map Subtype.val) -
        δ^(C::B).length • (matrixForm H.val * matrixForm E.val^(C::B).length)
        ∈ liPositiveSums d (1+(C::B).length) := by
      simpa [P,liPrefixModel.theta,wedgePrefix] using hdom
    refine pure_dominated_hol (r:=1+(C::B).length) E hE hΘ (by omega) (by omega) (pow_pos hδ (C::B).length) ?_ ?_ x
    · rw [hexp]
      exact hdom'
    · intro y hy
      change (matrixForm H.val * wedgePrefix ((C::B).map Subtype.val))*y.val = 0
      exact pure_left_annihilator _ _ (factors (C::B)).property y hy


private theorem pure_sign_conj (p q : ℕ) : star (liHRSign p q) = liHRSign q p := by
  have hI : star (Complex.I^((p:ℤ)-q)) = (-Complex.I)^((p:ℤ)-q) := by
    rw [Complex.star_def,map_zpow₀,Complex.conj_I]
  rw [liHRSign,star_mul',hI]
  simp only [star_pow,star_neg,star_one]
  rw [← Complex.inv_I,_root_.inv_zpow,← _root_.zpow_neg,liHRSign]
  have hneg : -((p:ℤ)-q) = (q:ℤ)-p := by ring
  rw [hneg,Nat.add_comm p q]

private theorem pure_diag_conj {d p q : ℕ} (Ω : FormAlgebra d) (hΩ : formConj d Ω = Ω)
    (x : forms d p q) :
    pure_diagonal x Ω = pure_diagonal
      (⟨formConj d x.val,formConj_mem_forms x.property⟩ : forms d q p) Ω := by
  change (liHRRaw d p q Ω x.val x.val).re =
    (liHRRaw d q p Ω (formConj d x.val) (formConj d x.val)).re
  have h : star (liHRRaw d p q Ω x.val x.val) =
      liHRRaw d q p Ω (formConj d x.val) (formConj d x.val) := by
    unfold liHRRaw
    rw [star_mul',pure_sign_conj,← formTopCoefficient_conj]
    simp only [map_mul,hΩ]
  simpa only [Complex.star_def,Complex.conj_re] using congrArg Complex.re h

private theorem pure_ann_conj {d : ℕ} {Θ x : FormAlgebra d} (hΘ : formConj d Θ = Θ) :
    Θ * formConj d x = 0 ↔ Θ * x = 0 := by
  have h : formConj d (Θ * x) = Θ * formConj d x := by rw [map_mul,hΘ]
  rw [← h]
  exact map_eq_zero_iff (formConj d) (formConj_involutive d).injective

private theorem pure_strong_real {d k : ℕ} {Θ : FormAlgebra d} (h : Θ ∈ liPositiveSums d k) :
    formConj d Θ = Θ := by
  obtain ⟨m,w,u,hw,rfl⟩ := h
  have hr (v : Fin d → ℂ) : formConj d (liPositiveFactor v) = liPositiveFactor v := by
    rw [pure_rank_factor]
    exact formConj_matrixForm_hermitian
      ⟨rankOneMatrix v v,(Matrix.posSemidef_vecMulVec_self_star v).isHermitian⟩
  have hg (v : Fin k → Fin d → ℂ) :
      formConj d (liDecomposablePositive v) = liDecomposablePositive v := by
    simp only [liDecomposablePositive,map_list_prod,List.map_ofFn,Function.comp_def,hr]
  simp only [map_sum,pure_real_smul,formConj_smul,Complex.star_def,Complex.conj_ofReal,hg]

/-- Positive semidefiniteness and both descriptions of the radical of a
pure-type pairing, using the same exterior algebra as the original quotient. -/
def LiPurePairing (d p q : ℕ) (Ω Θ : FormAlgebra d) : Prop :=
  ∀ x : forms d p q,
    0 ≤ (liHRRaw d p q Ω x.val x.val).re ∧
    ((liHRRaw d p q Ω x.val x.val).re = 0 ↔ x ∈ thetaAnnihilator d p q Θ) ∧
    ((∀ y : forms d p q, liHRRaw d p q Ω x.val y.val = 0) ↔
      x ∈ thetaAnnihilator d p q Θ)

private theorem pure_from_diagonal {d p q : ℕ} (Ω Θ : FormAlgebra d)
    (h : ∀ x : forms d p q, 0 ≤ pure_diagonal x Ω ∧
      (pure_diagonal x Ω = 0 ↔ Θ*x.val=0))
    (hkill : ∀ x : forms d p q, Θ*x.val=0 → Ω*x.val=0) :
    LiPurePairing d p q Ω Θ := by
  intro x
  refine ⟨(h x).1,(h x).2,?_⟩
  constructor
  · intro hzero
    apply (h x).2.mp
    change (liHRRaw d p q Ω x.val x.val).re=0
    rw [hzero x,Complex.zero_re]
  · intro hx y
    have hz := hkill x hx
    simp [liHRRaw,hz]

private theorem pure_both_types {d p : ℕ} (Ω Θ : FormAlgebra d)
    (hΩ : formConj d Ω = Ω) (hΘ : formConj d Θ = Θ)
    (h : ∀ x : forms d p 0, 0 ≤ pure_diagonal x Ω ∧
      (pure_diagonal x Ω = 0 ↔ Θ*x.val=0))
    (hkill : ∀ {a b : ℕ} (x : forms d a b), Θ*x.val=0 → Ω*x.val=0) :
    LiPurePairing d p 0 Ω Θ ∧ LiPurePairing d 0 p Ω Θ := by
  refine ⟨pure_from_diagonal Ω Θ h hkill,pure_from_diagonal Ω Θ ?_ hkill⟩
  intro x
  let z : forms d p 0 := ⟨formConj d x.val,formConj_mem_forms x.property⟩
  have hq := h z
  have he : pure_diagonal x Ω = pure_diagonal z Ω := pure_diag_conj Ω hΩ x
  have hz : Θ*z.val=0 ↔ Θ*x.val=0 := pure_ann_conj hΘ
  rw [he]
  exact ⟨hq.1,hq.2.trans hz⟩

/-- Li v6, Lemma 5.4. The three cases are a strongly positive reference
pairing, an arbitrary strict continuation of an almost-good prefix, and a
relatively good product, for both pure bidegrees. -/
theorem liPure {d : ℕ} (E : matrixModel (Fin d)) (hE : E.val.PosDef) :
    (∀ {p k : ℕ} (Θ : FormAlgebra d), Θ ∈ liPositiveSums d k → k+p≤d →
      LiPurePairing d p 0 (Θ*matrixForm E.val^(d-(k+p))) Θ ∧
        LiPurePairing d 0 p (Θ*matrixForm E.val^(d-(k+p))) Θ) ∧
    (∀ {p : ℕ} (T B : List (matrixModel (Fin d))),
      liAlmostGoodPrefix E T → wedgePrefix (T.map Subtype.val) ≠ 0 →
      liStrictContinuation E T B → T.length+B.length+p=d →
      LiPurePairing d p 0 (wedgePrefix ((T++B).map Subtype.val)) (wedgePrefix (T.map Subtype.val)) ∧
        LiPurePairing d 0 p (wedgePrefix ((T++B).map Subtype.val)) (wedgePrefix (T.map Subtype.val))) ∧
    (∀ {p : ℕ} (H : matrixModel (Fin d)) (B : List (matrixModel (Fin d))),
      liRelativeGood E H B → B.length+1+p=d →
      LiPurePairing d p 0 (wedgePrefix ((H::B).map Subtype.val)) (matrixForm H.val) ∧
        LiPurePairing d 0 p (wedgePrefix ((H::B).map Subtype.val)) (matrixForm H.val)) := by
  refine ⟨?_,?_,?_⟩
  · intro p k Θ hΘ hd
    have hreal := pure_strong_real hΘ
    apply pure_both_types _ _ (by rw [map_mul,map_pow,hreal,formConj_matrixForm_hermitian]) hreal
      (pure_positive_hol E hE hΘ hd)
    intro a b x hx
    exact pure_left_annihilator _ _ (formPower11_mem ⟨matrixForm E.val,matrixForm_mem_forms _⟩ _) x hx
  · intro p T B hT _ hB hd
    apply pure_both_types _ _ (factors_real (T++B)) (factors_real T)
      (pure_strict_hol E hE T B hT hB hd)
    intro a b x hx
    change wedgePrefix ((T++B).map Subtype.val)*x.val=0
    rw [pure_wedge_append]
    exact pure_left_annihilator _ _ (factors B).property x hx
  · intro p H B hB hd
    apply pure_both_types _ _ (factors_real (H::B)) (formConj_matrixForm_hermitian H)
      (pure_relative_hol E H hE B hB hd)
    intro a b x hx
    change (matrixForm H.val*wedgePrefix (B.map Subtype.val))*x.val=0
    exact pure_left_annihilator _ _ (factors B).property x hx


/-- The actual signed form is positive definite after removing its pure radical. -/
theorem LiPurePairing.quotient_positive {d p q k : ℕ} {Θ : FormAlgebra d}
    (C : forms d k k) (hΘ : formConj d Θ = Θ) (hC : formConj d C.val = C.val)
    (h : LiPurePairing d p q (Θ*C.val) Θ) (x : quotientHR d p q Θ) (hx : x ≠ 0) :
    0 < (quotientSignedPair Θ C.val hΘ hC x x).re := by
  induction x using Submodule.Quotient.induction_on with
  | _ y =>
    rw [quotientSignedPair_eq_liHRRaw hΘ hC C.property]
    refine lt_of_le_of_ne (h y).1 (fun hz => hx ?_)
    exact (Submodule.Quotient.mk_eq_zero _).mpr ((h y).2.1.mp hz.symm)

/-- The singular head E₁₁ kills precisely the tested normal form, while the
complementary holomorphic coordinate has strictly positive pairing. -/
theorem liPure_witness :
    let U : LiRestrictionFrame 1 := ⟨1,by simp,by simp⟩
    let H := U.normalForm
    H.val = Matrix.single 0 0 1 ∧
    (liHRRaw 2 1 0 (matrixForm H.val) (dz 0) (dz 0)).re = 0 ∧
    0 < (liHRRaw 2 1 0 (matrixForm H.val) (dz 1) (dz 1)).re := by
  let U : LiRestrictionFrame 1 := ⟨1,by simp,by simp⟩
  let H := U.normalForm
  let E : matrixModel (Fin 2) := ⟨1,Matrix.isHermitian_one⟩
  have hE : E.val.PosDef := Matrix.PosDef.one
  have hH : H.val = Matrix.single 0 0 1 := by
    have h := U.normalForm_adapted
    change U.matrixᴴ * U.normalForm.val * U.matrix = Matrix.single 0 0 1 at h
    simpa [H,U] using h
  have hn : H.val ≠ 0 := by
    rw [hH]
    intro hz
    have h := congrFun (congrFun hz (0:Fin 2)) (0:Fin 2)
    simp at h
  have hg : liRelativeGood E H [] := ⟨by decide,U.normalForm_psd,hn,by simp⟩
  let x : forms 2 1 0 := ⟨dz 0,dz_mem_forms 0⟩
  let y : forms 2 1 0 := ⟨dz 1,dz_mem_forms 1⟩
  have hK (z : FormAlgebra 2) : restrict U z=0 ↔ matrixForm H.val*z=0 :=
    restrict_kernel U H (c:=1) (by norm_num) (by simp [H]) z
  have hx : restrict U (dz 0) = 0 := by
    change pull U.tailᴴ (dz 0) = 0
    rw [pull_dz]
    simp [U,LiRestrictionFrame.tail,Matrix.conjTranspose_apply,Matrix.one_apply]
  have hy : restrict U (dz 1) = dz (0:Fin 1) := by
    change pull U.tailᴴ (dz 1) = _
    rw [pull_dz]
    simp [U,LiRestrictionFrame.tail,Matrix.conjTranspose_apply,Matrix.one_apply]
  have hne : dz (0:Fin 1) ≠ 0 := by simp [dz]
  have pp := ((liPure E hE).2.2 (p:=1) H [] hg (by decide)).1
  have hpx := pp x
  have hpy := pp y
  simp only [List.map_cons,List.map_nil,wedgePrefix,List.prod_cons,List.prod_nil,mul_one] at hpx hpy
  refine ⟨hH,hpx.2.1.mpr ((hK _).mp hx),?_⟩
  apply lt_of_le_of_ne hpy.1
  intro hzero
  have h := (hK _).mpr (hpy.2.1.mp hzero.symm)
  exact hne (hy.symm.trans h)

end
end AnisotropicBarriers
