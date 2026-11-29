import MatrixDiscrepancyStrongPositivityOfAdmissibleProducts
import MatrixDiscrepancySequentialWedgePrefixDefinitions
import MatrixDiscrepancyStronglyPositiveFormCone
import MatrixDiscrepancyGardingConeGeometry

open Matrix Filter
open scoped BigOperators ComplexOrder Topology

namespace AnisotropicBarriers
noncomputable section

/-- The actual finite strong-positive sums are closed under addition. -/
theorem domination_positive_add {d k : ℕ} {x y : FormAlgebra d}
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

/-- The actual finite strong-positive sums are closed under nonnegative real scaling. -/
theorem domination_positive_smul {d k : ℕ} {x : FormAlgebra d} (c : ℝ) (hc : 0 ≤ c)
    (hx : x ∈ liPositiveSums d k) : c • x ∈ liPositiveSums d k := by
  obtain ⟨m,w,u,hw,rfl⟩ := hx
  refine ⟨m,fun i => c*w i,u,fun i => mul_nonneg hc (hw i),?_⟩
  have he (a : ℝ) (y : FormAlgebra d) : a • y = (a : ℂ) • y :=
    RCLike.real_smul_eq_coe_smul (K := ℂ) a y
  rw [he c, Finset.smul_sum]
  apply Finset.sum_congr rfl
  intro i _
  rw [he (w i), smul_smul, he (c*w i), Complex.ofReal_mul]

/-- An interior direction permits an interval of both positive and negative shifts. -/
theorem domination_strict_shifts {d : ℕ} (C : coneModel (Fin d))
    (B : matrixModel (Fin d)) (hB : B ∈ hyperbolicOpenCone C) :
    ∃ δ : ℝ, 0 < δ ∧ ∀ t : ℝ, |t| < δ →
      strictLinePoint B C.direction t ∈ hyperbolicOpenCone C := by
  have hopen : IsOpen {t : ℝ | strictLinePoint B C.direction t ∈ hyperbolicOpenCone C} :=
    (gardOpen_isOpen C).preimage (gardLinePoint_continuous B C.direction)
  have hzero : (0 : ℝ) ∈ {t : ℝ | strictLinePoint B C.direction t ∈ hyperbolicOpenCone C} := by
    simpa [strictLinePoint] using hB
  obtain ⟨δ, hδ, hball⟩ := Metric.mem_nhds_iff.mp (hopen.mem_nhds hzero)
  exact ⟨δ, hδ, fun t ht => hball (by simpa [Metric.mem_ball, Real.dist_eq] using ht)⟩

/-- The one-factor good-prefix case, with an actual positive shift. -/
theorem strictProductDomination_one {d : ℕ} (E B : matrixModel (Fin d))
    (hE : E.val.PosDef) (hd : 1 ≤ d) (hB : B ∈ liPrefixCone E []) :
    ∃ δ : ℝ, 0 < δ ∧ matrixForm B.val - δ • matrixForm E.val ∈ liPositiveSums d 1 := by
  have he : E ∈ hyperbolicOpenCone (determinantCone (ι := Fin d)) := by
    rw [determinant_openCone]
    exact hE
  let C := gardReorient (determinantCone (ι := Fin d)) E he
  have hc : liPrefixCone E [] = hyperbolicOpenCone C := by
    apply liPrefixCone_eq_hyperbolic E [] (by simp) C
    · simp [C, gardReorient, determinantCone, determinantPolynomial, coordinateDeterminant,
        Matrix.mvPolynomialX]
    · rfl
  obtain ⟨δ, hδ, hshift⟩ := domination_strict_shifts C B (hc ▸ hB)
  let ε : ℝ := δ/2
  have hε : 0 < ε := by dsimp [ε]; linarith
  have hsmall : |(-ε)| < δ := by rw [abs_neg, abs_of_pos hε]; dsimp [ε]; linarith
  have hnew : strictLinePoint B E (-ε) ∈ liPrefixCone E [] := by
    rw [hc]
    exact hshift (-ε) hsmall
  have hgood : liStrictContinuation E [] [strictLinePoint B E (-ε)] := by
    refine ⟨by simpa using hd, ?_⟩
    intro j hj
    have hj0 : j = 0 := by simp at hj; omega
    subst j
    simpa using hnew
  have hp := (liStrongPositive E hE).2 [strictLinePoint B E (-ε)] hgood
  refine ⟨ε,hε,?_⟩
  have hp' : matrixForm (B.val + ((-ε : ℝ) : ℂ) • E.val) ∈ liPositiveSums d 1 := by
    simpa [wedgePrefix, strictLinePoint] using hp
  rw [matrixForm_add, matrixForm_smul, Complex.ofReal_neg, neg_smul, ← sub_eq_add_neg] at hp'
  have hs := RCLike.real_smul_eq_coe_smul (K := ℂ) ε (matrixForm E.val)
  exact hs.symm ▸ hp'

/-- Equal-weight average over signs of specified parity. False denotes a plus sign.
The free first sign leaves the parity unchanged or reverses it, and the last sign is forced. -/
def dominationSignAverage {d : ℕ} : (n : ℕ) → Bool →
    ((Fin (n+1) → Bool) → FormAlgebra d) → FormAlgebra d
  | 0, b, f => f (fun _ => b)
  | n+1, b, f => (1/2 : ℝ) •
      (dominationSignAverage n b (fun σ => f (Fin.cons false σ)) +
       dominationSignAverage n (!b) (fun σ => f (Fin.cons true σ)))

private theorem dom_average_pos {d k : ℕ} (n : ℕ) (b : Bool)
    (f : (Fin (n+1) → Bool) → FormAlgebra d) (hf : ∀ σ, f σ ∈ liPositiveSums d k) :
    dominationSignAverage n b f ∈ liPositiveSums d k := by
  induction n generalizing b with
  | zero => exact hf _
  | succ n ih =>
    exact domination_positive_smul _ (by norm_num) (domination_positive_add
      (ih b _ (fun _ => hf _)) (ih (!b) _ (fun _ => hf _)))

private def domSigned {d : ℕ} (B W : FormAlgebra d) (b : Bool) := if b then B-W else B+W

private theorem dom_real_smul {d : ℕ} (a : ℝ) (x : FormAlgebra d) :
    a • x = (a:ℂ) • x := RCLike.real_smul_eq_coe_smul (K := ℂ) a x

private theorem dom_half {d : ℕ} (x : FormAlgebra d) : (1/2 : ℝ) • (x+x) = x := by
  calc
    (1/2 : ℝ) • (x+x) = ((1/2 : ℝ):ℂ) • (x+x) := dom_real_smul _ _
    _ = x := by rw [smul_add, ← add_smul]; norm_num

/-- The ordered parity average cancels every mixed term. This identity holds before
any positivity assumption, without commuting any of the exterior factors. -/
private theorem dom_average_product {d : ℕ} (n : ℕ) (b : Bool) (F W : FormAlgebra d)
    (B : Fin (n+1) → FormAlgebra d) :
    dominationSignAverage n b (fun σ =>
      F * (List.ofFn (fun j => domSigned (B j) W (σ j))).prod) =
      F * (List.ofFn B).prod + (if b then -(F * W^(n+1)) else F * W^(n+1)) := by
  induction n generalizing b F with
  | zero =>
    cases b <;> simp [dominationSignAverage, List.ofFn_succ, domSigned, mul_add, sub_eq_add_neg]
  | succ n ih =>
    have step (c p : Bool) :
        dominationSignAverage n p (fun σ => F * (List.ofFn
          (fun j => domSigned (B j) W (Fin.cons (α := fun _ => Bool) c σ j))).prod) =
          (F * domSigned (B 0) W c) * (List.ofFn (fun j => B j.succ)).prod +
          (if p then -((F * domSigned (B 0) W c) * W^(n+1))
           else (F * domSigned (B 0) W c) * W^(n+1)) := by
      rw [← ih p (F * domSigned (B 0) W c) (fun j => B j.succ)]
      congr 1
      funext σ
      rw [List.ofFn_succ, List.prod_cons, Fin.cons_zero, ← mul_assoc]
      simp only [Fin.cons_succ]
    rw [dominationSignAverage,step,step,List.ofFn_succ (f := B),List.prod_cons,pow_succ' W (n+1)]
    cases b <;> simp only [Bool.false_eq_true,Bool.not_false,Bool.not_true,ite_false,ite_true,domSigned]
    all_goals
      apply Eq.trans (congrArg (fun z : FormAlgebra d => (1/2 : ℝ) • z) ?_) (dom_half _)
      noncomm_ring
private abbrev DomCoord (d : ℕ) := Finset (FormLabel d) → ℂ

private def domCoordMul (d : ℕ) : DomCoord d →L[ℂ] DomCoord d →L[ℂ] DomCoord d :=
  let e := liFormCoordinates d
  IsBilinearMap.toContinuousBilinearMap (f := fun x y => e (e.symm x * e.symm y))
    (by constructor <;> intros <;> simp [add_mul, mul_add])

private abbrev DomContinuous {d : ℕ} (f : ℝ → FormAlgebra d) :=
  Continuous (fun t => liFormCoordinates d (f t))

private theorem dom_cont_mul {d : ℕ} {f g : ℝ → FormAlgebra d}
    (hf : DomContinuous f) (hg : DomContinuous g) : DomContinuous (fun t => f t * g t) := by
  have h := ((domCoordMul d).continuous.comp hf).clm_apply hg
  apply h.congr
  intro t
  simp [domCoordMul]

private theorem dom_cont_pow {d : ℕ} {f : ℝ → FormAlgebra d} (hf : DomContinuous f)
    (n : ℕ) : DomContinuous (fun t => (f t)^n) := by
  induction n with
  | zero => simpa only [DomContinuous,pow_zero] using (continuous_const : Continuous (fun _ : ℝ => liFormCoordinates d 1))
  | succ n ih => simpa only [pow_succ] using dom_cont_mul ih hf

private theorem dom_cont_wedge {d : ℕ} (P : List (ℝ → matrixModel (Fin d)))
    (hc : ∀ f ∈ P, DomContinuous (fun t => matrixForm (f t).val)) :
    DomContinuous (fun t => wedgePrefix (P.map (fun f => (f t).val))) := by
  induction P with
  | nil => exact (continuous_const : Continuous (fun _ : ℝ => liFormCoordinates d 1))
  | cons f P ih =>
    exact dom_cont_mul (hc f List.mem_cons_self) (ih (fun g hg => hc g (List.mem_cons_of_mem _ hg)))

private theorem dom_cont_top {d : ℕ} {f : ℝ → FormAlgebra d} (hf : DomContinuous f) :
    Continuous (fun t => (formTopCoefficient d (f t)).re) := by
  let τ := (formTopCoefficient d).comp (liFormCoordinates d).symm.toLinearMap
  have ht := Complex.continuous_re.comp (τ.continuous_of_finiteDimensional.comp hf)
  exact ht.congr (fun t => by simp [τ])

private theorem dom_moving_mem {d : ℕ} (E : matrixModel (Fin d))
    (P : List (ℝ → matrixModel (Fin d))) (f : ℝ → matrixModel (Fin d))
    (hc : ∀ g ∈ P, DomContinuous (fun t => matrixForm (g t).val))
    (hf : DomContinuous (fun t => matrixForm (f t).val))
    (h0 : f 0 ∈ liPrefixCone E (P.map (fun g => g 0))) :
    ∀ᶠ t : ℝ in 𝓝 0, f t ∈ liPrefixCone E (P.map (fun g => g t)) := by
  have hlen (t : ℝ) : (P.map (fun g => g t)).length ≤ d := by simpa using h0.1
  let n := d-P.length
  have ev (j : Fin (n+1)) : ∀ᶠ t : ℝ in 𝓝 0,
      0 < (formTopCoefficient d (wedgePrefix (P.map (fun g => (g t).val)) *
        (matrixForm E.val ^ (j:ℕ) * matrixForm (f t).val ^ (n-j)))).re := by
    have con := dom_cont_top (dom_cont_mul (dom_cont_wedge P hc)
      (dom_cont_mul (f := fun _ : ℝ => matrixForm E.val ^ (j:ℕ)) continuous_const (dom_cont_pow hf (n-j))))
    apply (isOpen_lt continuous_const con).mem_nhds
    have hz := (liPrefixCone_mem_iff_wedge E (f 0) _ (hlen 0)).mp h0 j
      (by simpa [n] using Nat.lt_succ_iff.mp j.isLt)
    simpa only [List.map_map, Function.comp_def, List.length_map, Set.mem_ofPred_eq, n] using hz
  filter_upwards [Filter.eventually_all.mpr ev] with t ht
  apply (liPrefixCone_mem_iff_wedge E (f t) _ (hlen t)).mpr
  intro j hj
  have hj' : j ≤ n := by simpa [n] using hj
  simpa only [List.map_map,Function.comp_def,List.length_map,n] using ht ⟨j,Nat.lt_succ_of_le hj'⟩

private theorem dom_moving_strict {d : ℕ} (E : matrixModel (Fin d)) (P : List (matrixModel (Fin d)))
    (L : List (ℝ → matrixModel (Fin d))) (hc : ∀ g ∈ L, DomContinuous (fun t => matrixForm (g t).val))
    (h0 : liStrictContinuation E P (L.map (fun f => f 0))) :
    ∀ᶠ t : ℝ in 𝓝 0, liStrictContinuation E P (L.map (fun f => f t)) := by
  let Q : List (ℝ → matrixModel (Fin d)) := P.map (fun A _ => A)
  have hQ (t : ℝ) : Q.map (fun g => g t) = P  := by simp [Q, Function.comp_def]
  have ev (j : Fin L.length) : ∀ᶠ t : ℝ in 𝓝 0,
      L[j.val] t ∈ liPrefixCone E (P ++ (L.take j.val).map (fun f => f t)) := by
    have hh (t : ℝ) : (Q ++ L.take j.val).map (fun g => g t) =
        P ++ (L.take j.val).map (fun f => f t) := by rw [List.map_append, hQ]
    have hg : ∀ g ∈ Q ++ L.take j.val, DomContinuous (fun t => matrixForm (g t).val) := by
      intro g hg
      rcases List.mem_append.mp hg with h | h
      · obtain ⟨A, _, rfl⟩ := List.mem_map.mp h
        exact continuous_const
      · exact hc g (List.mem_of_mem_take h)
    have hinit := h0.2 j.val (by simp)
    have hmem := dom_moving_mem E (Q ++ L.take j.val) L[j.val] hg (hc _ (List.getElem_mem j.isLt))
      (by simpa only [hh, List.getElem_map, ← List.map_take] using hinit)
    simpa only [hh] using hmem
  filter_upwards [Filter.eventually_all.mpr ev] with t ht
  constructor
  · simpa using h0.1
  · intro j hj
    have hj' : j < L.length := by simpa using hj
    simpa only [List.getElem_map, ← List.map_take] using ht ⟨j,hj'⟩
/-- The actual signed perturbation of a Hermitian factor in the reference direction. -/
def dominationShift {d : ℕ} (E A : matrixModel (Fin d)) (t : ℝ) (b : Bool) :=
  strictLinePoint A E (if b then -t else t)

private theorem dom_shift_zero {d : ℕ} (E A : matrixModel (Fin d)) (b : Bool) :
    dominationShift E A 0 b = A := by
  apply Subtype.ext
  cases b <;> simp [dominationShift,strictLinePoint]

private theorem dom_shift_form {d : ℕ} (E A : matrixModel (Fin d)) (t : ℝ) (b : Bool) :
    matrixForm (dominationShift E A t b).val =
      domSigned (matrixForm A.val) ((t:ℂ) • matrixForm E.val) b := by
  cases b with
  | false =>
    change matrixForm (A.val + (t:ℂ) • E.val) = matrixForm A.val + (t:ℂ) • matrixForm E.val
    rw [matrixForm_add,matrixForm_smul]
  | true =>
    change matrixForm (A.val + ((-t:ℝ):ℂ) • E.val) = matrixForm A.val - (t:ℂ) • matrixForm E.val
    rw [matrixForm_add,matrixForm_smul,Complex.ofReal_neg,neg_smul,sub_eq_add_neg]

private theorem dom_cont_shift {d : ℕ} (E A : matrixModel (Fin d)) (b : Bool) :
    DomContinuous (fun t => matrixForm (dominationShift E A t b).val) := by
  unfold DomContinuous
  simp only [dom_shift_form]
  cases b <;> simp only [domSigned, Bool.false_eq_true, ite_false, ite_true, map_add, map_sub, map_smul] <;> fun_prop

/-- One positive radius works simultaneously for every sign assignment and every
strict successor test, including all earlier perturbed factors in that test. -/
theorem domination_all_signs {d s : ℕ} (E : matrixModel (Fin d))
    (P : List (matrixModel (Fin d))) (B : Fin s → matrixModel (Fin d))
    (hg : liStrictContinuation E P (List.ofFn B)) :
    ∃ r : ℝ, 0 < r ∧ ∀ t : ℝ, |t| < r → ∀ σ : Fin s → Bool,
      liStrictContinuation E P (List.ofFn (fun i => dominationShift E (B i) t (σ i))) := by
  classical
  have ev (σ : Fin s → Bool) : ∀ᶠ t : ℝ in 𝓝 0,
      liStrictContinuation E P (List.ofFn (fun i => dominationShift E (B i) t (σ i))) := by
    let L := List.ofFn (fun i => fun t : ℝ => dominationShift E (B i) t (σ i))
    have hc : ∀ g ∈ L, DomContinuous (fun t => matrixForm (g t).val) := by
      intro g h
      obtain ⟨i,rfl⟩ := List.mem_ofFn.mp h
      exact dom_cont_shift E (B i) (σ i)
    have h0 : liStrictContinuation E P (L.map (fun f => f 0)) := by
      simpa only [L,List.map_ofFn,Function.comp_def,dom_shift_zero] using hg
    simpa only [L,List.map_ofFn,Function.comp_def] using dom_moving_strict E P L hc h0
  obtain ⟨r, hr, hball⟩ := Metric.eventually_nhds_iff.mp (Filter.eventually_all.mpr ev)
  exact ⟨r, hr, fun t ht => hball (by simpa [Real.dist_eq] using ht)⟩

private theorem dom_optional_pos {d : ℕ} (E : matrixModel (Fin d)) (hE : E.val.PosDef)
    (head : Option (matrixModel (Fin d))) (hpsd : ∀ H ∈ head.toList, H.val.PosSemidef)
    (B : List (matrixModel (Fin d))) (hg : liStrictContinuation E head.toList B) :
    wedgePrefix (head.toList.map Subtype.val) * wedgePrefix (B.map Subtype.val) ∈
      liPositiveSums d (head.toList.length + B.length) := by
  cases head with
  | none => simpa only [Option.toList_none,List.map_nil,liWedgePrefix_empty,one_mul,
      List.length_nil,zero_add] using (liStrongPositive E hE).2 B hg
  | some H =>
    by_cases hz : H.val = 0
    · simp [wedgePrefix, hz, matrixForm, zero_mem_liPositiveSums]
    · have hr := (liRelativeGood_iff_continuation E H B).mpr ⟨hpsd H (by simp),hz,hg⟩
      simpa [wedgePrefix,Nat.add_comm] using (liStrongPositive E hE).1 H B hr

/-- In the complex module topology, strict interior estimates control both endpoints
of the entire interval of scalar domination bounds. -/
theorem domination_closed_interval {d k s : ℕ} (X Z : FormAlgebra d) (r : ℝ) (hr : 0 < r)
    (h : ∀ t ∈ Set.Ioo (0:ℝ) r, X - t^s • Z ∈ liPositiveSums d k) :
    ∀ t ∈ Set.Icc (0:ℝ) r, X - t^s • Z ∈ liPositiveSums d k := by
  let _ : TopologicalSpace (FormAlgebra d) := moduleTopology ℂ (FormAlgebra d)
  have : IsTopologicalAddGroup (FormAlgebra d) := IsModuleTopology.isTopologicalAddGroup ℂ _
  have hc : Continuous (fun t : ℝ => X - ((t^s:ℝ):ℂ) • Z) :=
    continuous_const.sub ((Complex.continuous_ofReal.comp (continuous_id.pow s)).smul continuous_const)
  have hclosed := (liPositiveCone d k).preimage hc
  have hsub : Set.Ioo (0:ℝ) r ⊆ (fun t : ℝ => X - ((t^s:ℝ):ℂ) • Z) ⁻¹' liPositiveSums d k := by
    intro t ht
    simpa only [Set.mem_preimage, dom_real_smul] using h t ht
  have hl := closure_minimal hsub hclosed
  rw [closure_Ioo hr.ne] at hl
  intro t ht
  simpa only [Set.mem_preimage, dom_real_smul] using hl ht

/-- The ordered odd-sign average of the actual shifted Hermitian forms. -/
theorem domination_odd_average {d n : ℕ} (E : matrixModel (Fin d)) (F : FormAlgebra d)
    (B : Fin (n+1) → matrixModel (Fin d)) (t : ℝ) :
    dominationSignAverage n true (fun σ => F * wedgePrefix
      ((List.ofFn (fun j => dominationShift E (B j) t (σ j))).map Subtype.val)) =
        F * wedgePrefix ((List.ofFn B).map Subtype.val) -
          t^(n+1) • (F * matrixForm E.val^(n+1)) := by
  let W := (t:ℂ) • matrixForm E.val
  have h := dom_average_product n true F W (fun j => matrixForm (B j).val)
  have he : F * W^(n+1) = t^(n+1) • (F * matrixForm E.val^(n+1)) := by
    change F * ((t:ℂ) • matrixForm E.val)^(n+1) = _
    rw [smul_pow, mul_smul_comm, ← Complex.ofReal_pow]
    exact (dom_real_smul _ _).symm
  simpa only [ite_true, ← sub_eq_add_neg, he, W, wedgePrefix,List.map_ofFn,Function.comp_def,dom_shift_form] using h

/-- A common admissible radius for the signed tuples and a closed interval of
domination estimates for their actual averaged products. -/
theorem domination_reference_interval {d n : ℕ} (E : matrixModel (Fin d)) (hE : E.val.PosDef)
    (head : Option (matrixModel (Fin d))) (hpsd : ∀ H ∈ head.toList, H.val.PosSemidef)
    (B : Fin (n+1) → matrixModel (Fin d)) (hg : liStrictContinuation E head.toList (List.ofFn B)) :
    ∃ r : ℝ, 0 < r ∧
      (∀ t : ℝ, |t| < r → ∀ σ : Fin (n+1) → Bool,
        liStrictContinuation E head.toList (List.ofFn (fun i => dominationShift E (B i) t (σ i)))) ∧
      ∀ t ∈ Set.Icc (0:ℝ) r,
        wedgePrefix (head.toList.map Subtype.val) * wedgePrefix ((List.ofFn B).map Subtype.val) -
          t^(n+1) • (wedgePrefix (head.toList.map Subtype.val) * matrixForm E.val^(n+1)) ∈
            liPositiveSums d (head.toList.length+(n+1)) := by
  obtain ⟨r, hr, hvar⟩ := domination_all_signs E head.toList B hg
  refine ⟨r, hr, hvar, domination_closed_interval _ _ r hr ?_⟩
  intro t ht
  rw [← domination_odd_average]
  apply dom_average_pos
  intro σ
  have hp := dom_optional_pos E hE head hpsd _ (hvar t (by simpa [abs_of_pos ht.1] using ht.2) σ)
  simpa only [List.length_ofFn] using hp

/-- A nonempty strict tuple dominates a positive power of its reference form in the
finite-sum strongly positive cone. Its retained first factor may be any PSD head,
or the exterior unit when the head is absent. -/
theorem strictProductDomination {d : ℕ} (P : liPrefixModel d)
    (head : Option (matrixModel (Fin d))) (hpsd : ∀ H ∈ head.toList, H.val.PosSemidef)
    (hg : liStrictContinuation P.reference head.toList P.factors) (hs : 0 < P.factors.length) :
    ∃ δ : ℝ, 0 < δ ∧
      wedgePrefix (head.toList.map Subtype.val) * P.theta -
        δ^P.factors.length • (wedgePrefix (head.toList.map Subtype.val) *
          matrixForm P.reference.val^P.factors.length) ∈
        liPositiveSums d (head.toList.length + P.factors.length) := by
  obtain ⟨n, hn⟩ := Nat.exists_eq_succ_of_ne_zero (Nat.ne_of_gt hs)
  let B : Fin (n+1) → matrixModel (Fin d) := fun i => P.factors.get (Fin.cast hn.symm i)
  have hB : List.ofFn B = P.factors := by
    apply List.ext_getElem
    · simpa only [List.length_ofFn] using hn.symm
    · intro i hi hj
      rw [List.getElem_ofFn]
      rfl
  obtain ⟨r,hr,_,hinterval⟩ := domination_reference_interval P.reference P.reference_positive head hpsd B (hB ▸ hg)
  let δ := r/2
  have hδ : 0 < δ := by dsimp [δ]; linarith
  have hdom := hinterval δ ⟨hδ.le, by dsimp [δ]; linarith⟩
  have hn₁ : P.factors.length = n+1 := hn
  exact ⟨δ, hδ, by simpa only [hB,hn₁,liPrefixModel.theta] using hdom⟩



theorem strictProductDomination_witness :
    let E : matrixModel (Fin 2) := determinantDirection
    let ω := matrixForm E.val
    let F := matrixForm liE11.val
    liStrictContinuation E [] [E] ∧ liRelativeGood E liE11 [E] ∧
      (0 : ℝ) < 1/2 ∧ ω - (1/2 : ℝ) • ω ∈ liPositiveSums 2 1 ∧
      F * ω - (1/2 : ℝ) • (F * ω) ∈ liPositiveSums 2 2 := by
  let E : matrixModel (Fin 2) := determinantDirection
  have hE : E.val.PosDef := Matrix.PosDef.one
  have hi : E ∈ liPrefixCone E [] := by
    rw [liPrefixCone_eq_hyperbolic E [] (by simp) (determinantCone (ι := Fin 2)) ?_ rfl,
      determinant_openCone]
    · exact hE
    · simp [determinantCone, determinantPolynomial, coordinateDeterminant, Matrix.mvPolynomialX]
  have hg : liStrictContinuation E [] [E] := by
    refine ⟨by decide, fun j hj => ?_⟩
    have hj0 : j = 0 := by simpa using hj
    subst j
    exact hi
  have hhalf {k : ℕ} (x : FormAlgebra 2) (hx : x ∈ liPositiveSums 2 k) :
      x - (1/2 : ℝ) • x ∈ liPositiveSums 2 k := by
    have he : x - (1/2 : ℝ) • x = (1/2 : ℝ) • x := by
      apply sub_eq_iff_eq_add.mpr
      simp only [dom_real_smul]
      rw [← add_smul]
      norm_num
    rw [he]
    exact domination_positive_smul _ (by norm_num) hx
  have h1 := (liStrongPositive E hE).2 [E] hg
  have h2 := (liStrongPositive E hE).1 liE11 [E] liE11_relative
  exact ⟨hg, liE11_relative, by norm_num, hhalf _ (by simpa [wedgePrefix] using h1),
    hhalf _ (by simpa [wedgePrefix] using h2)⟩

end
end AnisotropicBarriers
