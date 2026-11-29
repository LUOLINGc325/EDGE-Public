import MatrixDiscrepancyHyperbolicityAndPolarizationInterface
import MatrixDiscrepancyContinuityOfLargestRealRoot
import MatrixDiscrepancyHyperbolicDirectionsAreTransverseToSmoothRealZeros
import Mathlib.Topology.Connected.Clopen

open Polynomial Filter
open scoped Topology BigOperators

namespace AnisotropicBarriers

variable {ι : Type*} [Fintype ι]

omit [Fintype ι] in
private theorem strictHomogeneousLineTop (p : CoordinatePolynomial ι) (d : ℕ)
    (hp : p.IsHomogeneous d) (A E : Matrix ι ι ℂ) :
    (coordinateLine A E p).natDegree ≤ d ∧
    (coordinateLine A E p).coeff d = coordinateEval E p := by
  classical
  induction hp using MvPolynomial.IsWeightedHomogeneous.induction_on with
  | zero => simp
  | add p q _ _ ih jh =>
    exact ⟨by simpa using (Polynomial.natDegree_add_le ..).trans (max_le ih.1 jh.1),
      by simp [ih.2, jh.2]⟩
  | monomial v a hv =>
    have hd : v.degree = d := by
      simpa only [Finsupp.degree_eq_weight_one, ← Pi.one_def] using hv
    rw [← hd]
    clear hv hd
    induction v using Finsupp.induction with
    | zero => simp [← MvPolynomial.C_apply, coordinateLine, coordinateEval]
    | single_add i n v _ _ ih =>
      rw [map_add, Finsupp.degree_single, MvPolynomial.monomial_single_add, map_mul, map_pow,
        map_mul, map_pow]
      let u := coordinateLine A E (MvPolynomial.X i)
      have hu : u.natDegree ≤ 1 := by
        simp only [u,coordinateLine,MvPolynomial.eval₂Hom_X']
        exact (Polynomial.natDegree_add_le ..).trans (max_le (by simp)
          ((Polynomial.natDegree_C_mul_le _ _).trans (le_of_eq Polynomial.natDegree_X)))
      have hv : (u ^ n).natDegree ≤ n := (Polynomial.natDegree_pow_le ..).trans
        (by simpa using Nat.mul_le_mul_left n hu)
      have hw : (u ^ n).coeff n = (coordinateEval E (MvPolynomial.X i))^n := by
        simpa [u,coordinateLine,coordinateEval] using (Polynomial.coeff_pow_of_natDegree_le (m := n) hu)
      exact ⟨Polynomial.natDegree_mul_le.trans (Nat.add_le_add hv ih.1),
        (Polynomial.coeff_mul_add_eq_of_natDegree_le hv ih.1).trans (by rw [hw, ih.2])⟩

private theorem strictPositiveLine_ne (h : coneModel ι) (A E : matrixModel ι)
    (hpos : 0 < (coordinateEval E.val h.polynomial).re) :
    realCoordinateLine h.polynomial A E ≠ 0 := by
  intro hz
  have hr : (realCoordinateLine h.polynomial A E).coeff h.degree =
      (coordinateEval E.val h.polynomial).re := by
    rw [realCoordinateLine_coeff, (strictHomogeneousLineTop _ _ h.homogeneous _ _).2]
  rw [hz,Polynomial.coeff_zero] at hr
  exact hpos.ne hr

/-- Strict hyperbolicity away from the real axis spanned by the direction. -/
def StrictAlong (p : CoordinatePolynomial ι) (E : matrixModel ι) : Prop :=
  ∀ A : matrixModel ι, (¬ ∃ r : ℝ, A.val = (r : ℂ) • E.val) →
    ∀ t : ℝ, (realCoordinateLine p A E).IsRoot t →
      (realCoordinateLine p A E).rootMultiplicity t = 1

omit [Fintype ι] in
/-- Scaling a homogeneous polynomial along any matrix ray. -/
theorem strictEval_smul {p : CoordinatePolynomial ι} {d : ℕ} (hp : p.IsHomogeneous d)
    (z : Matrix ι ι ℂ) (c : ℂ) :
    coordinateEval (c • z) p = c ^ d * coordinateEval z p := by
  classical
  induction hp using MvPolynomial.IsWeightedHomogeneous.induction_on with
  | zero => simp
  | add p q hp hq h1 h2 => simp [h1, h2, mul_add]
  | monomial v a hv =>
    have hd : ∑ i ∈ v.support, v i = d := by
      simpa [Finsupp.weight_apply, Finsupp.sum] using hv
    simp only [coordinateEval, MvPolynomial.eval_monomial, Finsupp.prod, Matrix.smul_apply,
      smul_eq_mul, mul_pow, Finset.prod_mul_distrib, Finset.prod_pow_eq_pow_sum, hd]
    ring

/-- A nonzero zero cannot lie on the original positive direction axis. -/
theorem strict_zero_off_axis (h : coneModel ι) (z : matrixModel ι)
    (hzn : z.val ≠ 0) (hz : coordinateEval z.val h.polynomial = 0) :
    ¬ ∃ r : ℝ, z.val = (r : ℂ) • h.direction.val := by
  rintro ⟨r, hr⟩
  have he : coordinateEval h.direction.val h.polynomial ≠ 0 := by
    intro he
    have hp := h.direction_positive
    rw [he] at hp
    norm_num at hp
  have hr0 : r ≠ 0 := by
    intro h0
    apply hzn
    simpa [h0] using hr
  rw [hr, strictEval_smul h.homogeneous] at hz
  exact (mul_ne_zero (pow_ne_zero _ (Complex.ofReal_ne_zero.mpr hr0)) he) hz

/-- Strict hyperbolicity makes every nonzero zero smooth in the original direction. -/
theorem strictZeros_smooth (h : coneModel ι) (hs : StrictAlong h.polynomial h.direction)
    (z : matrixModel ι) (hzn : z.val ≠ 0) (hz : coordinateEval z.val h.polynomial = 0) :
    ∃ b : matrixModel ι, coordinateEval z.val (directional b.val h.polynomial) ≠ 0 := by
  let p := realCoordinateLine h.polynomial z h.direction
  have hp0 : p.IsRoot 0 := by
    change p.eval 0 = 0
    rw [← Polynomial.coeff_zero_eq_eval_zero, realCoordinateLine_coeff, coordinateLine_coeff_zero, hz]
    simp
  have hpne : p ≠ 0 := strictPositiveLine_ne h z h.direction h.direction_positive
  have hm : p.rootMultiplicity 0 = 1 := hs z (strict_zero_off_axis h z hzn hz) 0 hp0
  have hd : p.derivative.eval 0 ≠ 0 := by
    intro hd
    have hmul : 1 < p.rootMultiplicity 0 :=
      (Polynomial.one_lt_rootMultiplicity_iff_isRoot hpne).mpr ⟨hp0, hd⟩
    omega
  have hc : p.coeff 1 ≠ 0 := by
    intro hc
    apply hd
    rw [← Polynomial.coeff_zero_eq_eval_zero, Polynomial.coeff_derivative]
    simpa using hc
  refine ⟨h.direction, ?_⟩
  intro he
  apply hc
  change (realCoordinateLine h.polynomial z h.direction).coeff 1 = 0
  rw [realCoordinateLine_coeff_one, he]
  simp

/-- Real affine parameter points remain Hermitian. -/
noncomputable def strictLinePoint (A E : matrixModel ι) (t : ℝ) : matrixModel ι :=
  ⟨A.val + (t : ℂ) • E.val,
    A.property.add (E.property.smul (by simp [IsSelfAdjoint]))⟩

theorem strictLine_eval (h : coneModel ι) (A E : matrixModel ι) (t : ℝ) :
    (((realCoordinateLine h.polynomial A E).eval t : ℝ) : ℂ) =
      coordinateEval (strictLinePoint A E t).val h.polynomial := by
  have hh := congrArg (fun p : ℂ[X] => p.eval (t : ℂ))
    (realCoordinateLine_complexification h.polynomial h.realRestriction A E)
  change (Polynomial.map Complex.ofRealHom (realCoordinateLine h.polynomial A E)).eval
    (Complex.ofRealHom t) = _ at hh
  rw [Polynomial.eval_map_apply] at hh
  simpa [coordinateLine_eval, strictLinePoint] using hh

theorem strictLine_translate (h : coneModel ι) (A E : matrixModel ι) (t : ℝ) :
    realCoordinateLine h.polynomial (strictLinePoint A E t) E =
      (realCoordinateLine h.polynomial A E).comp (X + C t) := by
  apply Polynomial.funext
  intro s
  apply Complex.ofReal_injective
  rw [strictLine_eval, Polynomial.eval_comp]
  simp only [Polynomial.eval_add, Polynomial.eval_X, Polynomial.eval_C, strictLine_eval]
  have heq : (strictLinePoint (strictLinePoint A E t) E s).val =
      (strictLinePoint A E (s+t)).val := by
    ext i j
    simp only [strictLinePoint, Matrix.add_apply, Matrix.smul_apply, Complex.ofReal_add]
    ring
  exact congrArg (fun M : Matrix ι ι ℂ => coordinateEval M h.polynomial) heq

/-- If all nonzero zeros are smooth, every other hyperbolic direction is strict. -/
theorem smooth_hyperbolic_directions_strict (h : coneModel ι)
    (hsmooth : ∀ z : matrixModel ι, z.val ≠ 0 → coordinateEval z.val h.polynomial = 0 →
      ∃ b : matrixModel ι, coordinateEval z.val (directional b.val h.polynomial) ≠ 0)
    (E : matrixModel ι) (hpos : 0 < (coordinateEval E.val h.polynomial).re)
    (hsplit : ∀ A : matrixModel ι, (realCoordinateLine h.polynomial A E).Splits) :
    StrictAlong h.polynomial E := by
  let H : coneModel ι := ⟨h.polynomial, h.degree, E, h.realRestriction, h.homogeneous, hpos, hsplit⟩
  intro A haxis t ht
  let z := strictLinePoint A E t
  have hz : coordinateEval z.val h.polynomial = 0 := by
    rw [← strictLine_eval h A E t]
    rw [show (realCoordinateLine h.polynomial A E).eval t = 0 from ht]
    simp
  have hzn : z.val ≠ 0 := by
    intro hz0
    apply haxis
    refine ⟨-t, ?_⟩
    change A.val + (t : ℂ) • E.val = 0 at hz0
    have hh : A.val = -((t : ℂ) • E.val) := eq_neg_of_add_eq_zero_left hz0
    simpa using hh
  have ht0 := hyperbolicTransverse H z hzn hz (hsmooth z hzn hz)
  change (realCoordinateLine h.polynomial z E).rootMultiplicity 0 = 1 at ht0
  rw [strictLine_translate h A E t, Polynomial.rootMultiplicity_eq_natTrailingDegree'] at ht0
  rw [Polynomial.rootMultiplicity_eq_natTrailingDegree]
  exact ht0

/-- Every affine-line coefficient depends continuously on its direction. -/
theorem strictLine_coeff_continuous (p : CoordinatePolynomial ι) (A : matrixModel ι) (k : ℕ) :
    Continuous (fun E : matrixModel ι => (realCoordinateLine p A E).coeff k) := by
  have hc : ∀ n : ℕ, Continuous (fun E : matrixModel ι => (coordinateLine A.val E.val p).coeff n) := by
    induction p using MvPolynomial.induction_on with
    | C c =>
      intro n
      simpa [coordinateLine] using (continuous_const : Continuous (fun _ : matrixModel ι => (C c).coeff n))
    | add p q hp hq =>
      intro n
      convert (hp n).add (hq n) using 1
      funext E
      simp
    | mul_X p ij hp =>
      intro n
      simp only [map_mul, Polynomial.coeff_mul]
      apply continuous_finsetSum
      intro ab hab
      apply Continuous.mul (hp ab.1)
      have hv : Continuous (fun E : matrixModel ι => E.val ij.1 ij.2) :=
        (continuous_apply ij.2).comp ((continuous_apply ij.1).comp continuous_subtype_val)
      have hq : Continuous (fun E : matrixModel ι =>
          (C (A.val ij.1 ij.2) + C (E.val ij.1 ij.2) * X : ℂ[X]).coeff ab.2) := by
        simp only [Polynomial.coeff_add, Polynomial.coeff_C_mul, Polynomial.coeff_X]
        exact continuous_const.add (hv.mul continuous_const)
      convert hq using 1
      funext E
      simp [coordinateLine]
  convert Complex.continuous_re.comp (hc k) using 1
  funext E
  exact realCoordinateLine_coeff p A E k

/-- Directions whose every real affine line is real-rooted, including zero lines. -/
def HyperbolicDirections (h : coneModel ι) : Set (matrixModel ι) :=
  { E | ∀ A : matrixModel ι, (realCoordinateLine h.polynomial A E).Splits }

/-- Homogeneity supplies the same degree bound even at degenerate directions. -/
theorem strictLine_degree_bound (h : coneModel ι) (A E : matrixModel ι) :
    (realCoordinateLine h.polynomial A E).natDegree ≤ h.degree := by
  have hh := strictHomogeneousLineTop h.polynomial h.degree h.homogeneous A.val E.val
  rw [← Polynomial.natDegree_map (p := realCoordinateLine h.polynomial A E) Complex.ofRealHom,
    realCoordinateLine_complexification h.polynomial h.realRestriction]
  exact hh.1

/-- Ordinary hyperbolicity is closed in the direction, even when the degree drops. -/
theorem hyperbolicDirections_isClosed (h : coneModel ι) : IsClosed (HyperbolicDirections h) := by
  classical
  apply isClosed_of_closure_subset
  intro E hE A
  let s := HyperbolicDirections h
  let q := realCoordinateLine h.polynomial A E
  by_cases hq : q = 0
  · change q.Splits
    rw [hq]
    exact Polynomial.Splits.zero
  let : (𝓝[s] E).NeBot := mem_closure_iff_nhdsWithin_neBot.mp hE
  let p : matrixModel ι → ℝ[X] := fun F => if F ∈ s then realCoordinateLine h.polynomial A F else 0
  change q.Splits
  refine realRootedClosedUnderDegreeDrop (l := 𝓝[s] E) (p := p) (q := q) (d := h.degree) ?_ ?_ hq ?_
  · intro F
    by_cases hF : F ∈ s
    · simpa [p, hF] using strictLine_degree_bound h A F
    · simp [p, hF]
  · intro F
    by_cases hF : F ∈ s
    · simpa [p, hF] using hF A
    · simp [p, hF, Polynomial.Splits.zero]
  · intro k
    have ht : Tendsto (fun F : matrixModel ι => (realCoordinateLine h.polynomial A F).coeff k)
        (𝓝[s] E) (𝓝 (q.coeff k)) :=
      ((strictLine_coeff_continuous h.polynomial A k).tendsto E).mono_left nhdsWithin_le_nhds
    apply ht.congr'
    filter_upwards [self_mem_nhdsWithin] with F hF
    simp [p, hF]

end AnisotropicBarriers

open Polynomial Filter
open scoped Topology BigOperators
namespace AnisotropicBarriers
noncomputable section
variable {ι : Type*} [Fintype ι]

private abbrev StrictWitness (ι : Type*) := (ι → ι → ℂ) × ℝ
private abbrev StrictPair (ι : Type*) := matrixModel ι × StrictWitness ι
private def strictUnit (ι : Type*) [Fintype ι] : Set (StrictWitness ι) :=
  Metric.sphere 0 1 ∩ {u | (Matrix.of u.1).IsHermitian}

private theorem strictUnit_compact : IsCompact (strictUnit ι) := by
  apply (isCompact_sphere (0 : StrictWitness ι) 1).inter_right
  have hset : {u : StrictWitness ι | (Matrix.of u.1).IsHermitian} =
      ⋂ i, ⋂ j, {u : StrictWitness ι | star (u.1 j i) = u.1 i j} := by
    ext u
    simp only [Set.mem_ofPred_eq, Set.mem_iInter]
    constructor
    · intro h i j
      exact congrFun (congrFun h i) j
    · intro h
      exact Matrix.ext h
  rw [hset]
  exact isClosed_iInter fun i => isClosed_iInter fun j => isClosed_eq (by fun_prop) (by fun_prop)

private def strictQ (p : CoordinatePolynomial ι) (u : StrictPair ι) :=
  coordinateLine (Matrix.of u.2.1) u.1.val p
private def strictI (u : StrictPair ι) : ℂ := (u.2.2 : ℂ) * Complex.I

omit [Fintype ι] in
private theorem strictQ_coeff_cont (p : CoordinatePolynomial ι) :
    ∀ k, Continuous (fun u : StrictPair ι => (strictQ p u).coeff k) := by
  induction p using MvPolynomial.induction_on with
  | C c =>
    intro k
    simpa [strictQ, coordinateLine] using
      (continuous_const : Continuous (fun _ : StrictPair ι => (C c).coeff k))
  | add p q hp hq =>
    intro k
    convert (hp k).add (hq k) using 1
    funext u
    simp [strictQ]
  | mul_X p ij hp =>
    intro k
    simp only [strictQ, map_mul, Polynomial.coeff_mul]
    apply continuous_finsetSum
    intro ab hab
    apply (hp ab.1).mul
    change Continuous fun u : StrictPair ι =>
      (coordinateLine (Matrix.of u.2.1) u.1.val (MvPolynomial.X ij)).coeff ab.2
    simp only [coordinateLine, MvPolynomial.eval₂Hom_X', Polynomial.coeff_add,
      Polynomial.coeff_C_mul, Polynomial.coeff_C, Polynomial.coeff_X, Matrix.of_apply]
    have hA : Continuous (fun u : StrictPair ι => u.2.1 ij.1 ij.2) :=
      (continuous_apply ij.2).comp ((continuous_apply ij.1).comp (continuous_fst.comp continuous_snd))
    have hv : Continuous (fun u : StrictPair ι => u.1.val) :=
      continuous_subtype_val.comp (continuous_fst : Continuous (Prod.fst : StrictPair ι → matrixModel ι))
    have hE : Continuous (fun u : StrictPair ι => u.1.val ij.1 ij.2) :=
      (continuous_apply ij.2).comp ((continuous_apply ij.1).comp hv)
    split
    · exact hA.add (hE.mul continuous_const)
    · exact continuous_const.add (hE.mul continuous_const)

private theorem strictPolyEval_cont {Z : Type*} [TopologicalSpace Z] (q : Z → ℂ[X])
    (z : Z → ℂ) (d : ℕ) (hq : ∀ u, (q u).natDegree ≤ d)
    (hc : ∀ k, Continuous (fun u => (q u).coeff k)) (hz : Continuous z) :
    Continuous (fun u => (q u).eval (z u)) := by
  have he (u : Z) : (q u).eval (z u) =
      ∑ k ∈ Finset.range (d+1), (q u).coeff k * z u ^ k :=
    Polynomial.eval_eq_sum_range' (n := d+1) (by simpa using hq u) _
  simp_rw [he]
  exact continuous_finsetSum _ fun k _ => (hc k).mul (hz.pow k)

private def strictGoodTest (p : CoordinatePolynomial ι) : Set (StrictPair ι) :=
  {u | (strictQ p u).eval (strictI u) ≠ 0 ∨
    ((strictQ p u).divX.eval (strictI u)).re ≠ 0}

private theorem strictGoodTest_open (h : coneModel ι) : IsOpen (strictGoodTest h.polynomial) := by
  let q := strictQ h.polynomial
  have hd (u : StrictPair ι) : (q u).natDegree ≤ h.degree :=
    (strictHomogeneousLineTop _ _ h.homogeneous _ _).1
  have hc := strictQ_coeff_cont h.polynomial
  have hi : Continuous (strictI (ι := ι)) := by unfold strictI; fun_prop
  have h1 := strictPolyEval_cont q strictI h.degree hd hc hi
  have h2 := strictPolyEval_cont (fun u => (q u).divX) strictI h.degree
    (fun u => Polynomial.natDegree_divX_le.trans (hd u))
    (fun k => by simpa only [Polynomial.coeff_divX] using hc (k+1)) hi
  exact (isOpen_ne_fun h1 continuous_const).union
    (isOpen_ne_fun (Complex.continuous_re.comp h2) continuous_const)

private theorem strictQ_bad_im (h : coneModel ι) (A E : matrixModel ι) (b : ℝ)
    (hb : b ≠ 0) (hz : coordinateEval (A.val + ((b : ℂ) * Complex.I) • E.val) h.polynomial = 0) :
    (E, ((fun i j => A.val i j),b)) ∉ strictGoodTest h.polynomial := by
  set q := coordinateLine A.val E.val h.polynomial
  have hq : q.eval ((b : ℂ)*Complex.I) = 0 := by
    rw [coordinateLine_eval]
    exact hz
  have hc : (q.coeff 0).im = 0 := by
    change ((coordinateLine A.val E.val h.polynomial).coeff 0).im = 0
    rw [← realCoordinateLine_complexification _ h.realRestriction A E, Polynomial.coeff_map]
    simp
  have hv := congrArg (fun P : ℂ[X] => (P.eval ((b : ℂ)*Complex.I)).im)
    (Polynomial.divX_mul_X_add q)
  simp only [Polynomial.eval_add, Polynomial.eval_mul, Polynomial.eval_X, Polynomial.eval_C,
    hq, Complex.add_im, hc, add_zero, Complex.zero_im] at hv
  have ht : (q.divX.eval ((b : ℂ)*Complex.I)).re = 0 := by
    simpa [Complex.mul_im, Complex.mul_re, hb] using hv
  exact fun hh => hh.elim (fun ha => ha hq) (fun ha => ha ht)

private theorem strictQ_base_good (h : coneModel ι) (hs : StrictAlong h.polynomial h.direction)
    (v : StrictWitness ι) (hv : v ∈ strictUnit ι) :
    (h.direction,v) ∈ strictGoodTest h.polynomial := by
  let A : matrixModel ι := ⟨Matrix.of v.1,hv.2⟩
  let b := v.2
  let q := realCoordinateLine h.polynomial A h.direction
  have hne : q ≠ 0 := strictPositiveLine_ne h A h.direction h.direction_positive
  by_cases hb : b = 0
  · by_cases hg : coordinateEval A.val h.polynomial = 0
    · have hAz : A.val ≠ 0 := by
        intro h0
        have hz : v = 0 := Prod.ext (by exact h0) hb
        have hm := hv.1
        simp [hz] at hm
      have hzero : q.IsRoot 0 := by
        change q.eval 0 = 0
        rw [← Polynomial.coeff_zero_eq_eval_zero, realCoordinateLine_coeff, coordinateLine_coeff_zero, hg]
        rfl
      have hm := hs A (strict_zero_off_axis h A hAz hg) 0 hzero
      have h1 : q.coeff 1 ≠ 0 := by
        intro hc
        have hd : q.derivative.IsRoot 0 := by
          change q.derivative.eval 0 = 0
          rw [← Polynomial.coeff_zero_eq_eval_zero, Polynomial.coeff_derivative]
          simpa using hc
        have := (Polynomial.one_lt_rootMultiplicity_iff_isRoot hne).mpr ⟨hzero,hd⟩
        change q.rootMultiplicity 0 = 1 at hm
        omega
      right
      change ((coordinateLine A.val h.direction.val h.polynomial).divX.eval ((b : ℂ)*Complex.I)).re ≠ 0
      change ((coordinateLine A.val h.direction.val h.polynomial).coeff 1).re ≠ 0 at h1
      rw [hb]
      simpa only [Complex.ofReal_zero, zero_mul, ← Polynomial.coeff_zero_eq_eval_zero,
        Polynomial.coeff_divX] using h1
    · left
      change (coordinateLine A.val h.direction.val h.polynomial).eval ((b : ℂ)*Complex.I) ≠ 0
      simpa [hb,coordinateLine_eval] using hg
  · left
    change (coordinateLine A.val h.direction.val h.polynomial).eval ((b : ℂ)*Complex.I) ≠ 0
    rw [← realCoordinateLine_complexification _ h.realRestriction A h.direction]
    intro hz
    obtain ⟨a,ha⟩ := (h.line_splits A).mem_range_of_isRoot hne hz
    apply hb
    simpa using (congrArg Complex.im ha).symm

/-- Nonreal roots give a failure of one of the normalized tests. -/
private theorem strictSplit_of_unit (h : coneModel ι) (F : matrixModel ι)
    (hall : ∀ v ∈ strictUnit ι, (F,v) ∈ strictGoodTest h.polynomial) :
    F ∈ HyperbolicDirections h := by
  intro A
  let q := realCoordinateLine h.polynomial A F
  apply Polynomial.Splits.of_splits_map Complex.ofRealHom (IsAlgClosed.splits _)
  intro z hz
  suffices hb : z.im = 0 by
    exact ⟨z.re, Complex.ext (by simp) (by simp [hb])⟩
  by_contra hb
  let B := strictLinePoint A F z.re
  have hzq : (q.map Complex.ofRealHom).eval z = 0 := Polynomial.isRoot_of_mem_roots hz
  change ((realCoordinateLine h.polynomial A F).map Complex.ofRealHom).eval z = 0 at hzq
  rw [realCoordinateLine_complexification _ h.realRestriction, coordinateLine_eval] at hzq
  have hB : coordinateEval (B.val + ((z.im : ℂ)*Complex.I) • F.val) h.polynomial = 0 := by
    have hh : B.val + ((z.im : ℂ)*Complex.I) • F.val = A.val + z • F.val := by
      change A.val + (z.re : ℂ) • F.val + _ = _
      rw [add_assoc, ← add_smul, Complex.re_add_im]
    rw [hh]
    exact hzq
  let u : StrictWitness ι := ((fun i j => B.val i j),z.im)
  have hu : u ≠ 0 := fun hzero => hb (congrArg Prod.snd hzero)
  let r := ‖u‖⁻¹
  have hr : 0 < r := inv_pos.mpr (norm_pos_iff.mpr hu)
  let v : StrictWitness ι := r • u
  let V : matrixModel ι := ⟨r • B.val, B.property.smul (IsSelfAdjoint.all r)⟩
  have hmem : v ∈ strictUnit ι := by
    refine ⟨?_,V.property⟩
    rw [Metric.mem_sphere, dist_zero_right, show v = r • u from rfl,
      norm_smul, Real.norm_eq_abs, abs_of_pos hr, inv_mul_cancel₀ (norm_ne_zero_iff.mpr hu)]
  have hscaled : coordinateEval (V.val + (((r*z.im : ℝ) : ℂ)*Complex.I) • F.val) h.polynomial = 0 := by
    have hh : V.val + (((r*z.im:ℝ):ℂ)*Complex.I) • F.val =
        (r : ℂ) • (B.val + ((z.im : ℂ)*Complex.I) • F.val) := by
      ext i j
      simp only [V, Matrix.add_apply, Matrix.smul_apply, Complex.real_smul, Complex.ofReal_mul, smul_eq_mul]
      ring
    rw [hh, strictEval_smul h.homogeneous, hB, mul_zero]
  exact strictQ_bad_im h V F (r*z.im) (mul_ne_zero hr.ne' hb) hscaled (hall v hmem)

/-- Ordinary hyperbolicity is open at every strictly hyperbolic positive direction. -/
theorem strictDirection_neighborhood (h : coneModel ι) (hs : StrictAlong h.polynomial h.direction) :
    HyperbolicDirections h ∈ 𝓝 h.direction := by
  have hsub : ({h.direction} : Set (matrixModel ι)) ×ˢ strictUnit ι ⊆ strictGoodTest h.polynomial := by
    rintro ⟨E,v⟩ ⟨hE,hv⟩
    have he : E = h.direction := hE
    subst E
    exact strictQ_base_good h hs v hv
  obtain ⟨U,V,ho,_,hE,hV,hUV⟩ := generalized_tube_lemma isCompact_singleton
    strictUnit_compact (strictGoodTest_open h) hsub
  apply Filter.mem_of_superset (ho.mem_nhds (hE (Set.mem_singleton _)))
  exact fun F hf => strictSplit_of_unit h F fun v hv => hUV ⟨hf,hV hv⟩

private abbrev StrictPos (h : coneModel ι) :=
  {a : matrixModel ι // 0 < (coordinateEval a.val h.polynomial).re}

/-- Relative closedness by the fixed-degree root limit at a positive direction. -/
private theorem strictPos_closed (h : coneModel ι) :
    IsClosed (Subtype.val ⁻¹' HyperbolicDirections h : Set (StrictPos h)) := by
  classical
  let S : Set (StrictPos h) := Subtype.val ⁻¹' HyperbolicDirections h
  apply isClosed_of_closure_subset
  intro a ha A
  let l := 𝓝[S] a
  let : NeBot l := mem_closure_iff_nhdsWithin_neBot.mp ha
  let q (x : StrictPos h) := realCoordinateLine h.polynomial A x.val
  have hd (x : StrictPos h) : (q x).natDegree ≤ h.degree := strictLine_degree_bound h A x.val
  by_cases hsmall : h.degree ≤ 1
  · exact Polynomial.Splits.of_natDegree_le_one ((hd a).trans hsmall)
  have ht (x : StrictPos h) : 0 < (q x).coeff h.degree := by
    change 0 < (realCoordinateLine h.polynomial A x.val).coeff h.degree
    rw [realCoordinateLine_coeff, (strictHomogeneousLineTop _ _ h.homogeneous _ _).2]
    exact x.property
  have hn (x : StrictPos h) : (q x).natDegree = h.degree :=
    Polynomial.natDegree_eq_of_le_of_coeff_ne_zero (hd x) (ht x).ne'
  let m (x : StrictPos h) := C ((q x).coeff h.degree)⁻¹ * q x
  have hm (x : StrictPos h) : (m x).Monic := by
    apply Polynomial.monic_C_mul_of_mul_leadingCoeff_eq_one
    rw [Polynomial.leadingCoeff, hn, inv_mul_cancel₀ (ht x).ne']
  have hmdeg (x : StrictPos h) : (m x).natDegree = h.degree :=
    (Polynomial.natDegree_C_mul (inv_ne_zero (ht x).ne')).trans (hn x)
  let f (x : StrictPos h) := if x ∈ S then m x else X ^ h.degree
  have hfmon (x) : (f x).Monic := by
    by_cases hx : x ∈ S
    · simpa [f,hx] using hm x
    · simp [f,hx, Polynomial.monic_X_pow]
  have hfdeg (x) : (f x).natDegree = h.degree := by
    by_cases hx : x ∈ S
    · simpa [f,hx] using hmdeg x
    · simp [f,hx]
  have hfsplit (x) : (f x).Splits := by
    by_cases hx : x ∈ S
    · simpa [f,hx,m] using (Polynomial.Splits.C (((q x).coeff h.degree)⁻¹)).mul (hx A)
    · simp [f,hx, Polynomial.Splits.X.pow]
  have hc (k) : Continuous (fun x : StrictPos h => (q x).coeff k) :=
    (strictLine_coeff_continuous h.polynomial A k).comp continuous_subtype_val
  have hlim (k) : Tendsto (fun x => (f x).coeff k) l (𝓝 ((m a).coeff k)) := by
    have hh := ((hc h.degree).continuousAt.tendsto.inv₀ (ht a).ne').mul ((hc k).continuousAt.tendsto (x := a))
    rw [show (m a).coeff k = ((q a).coeff h.degree)⁻¹ * (q a).coeff k from Polynomial.coeff_C_mul ..]
    apply (hh.mono_left nhdsWithin_le_nhds).congr'
    filter_upwards [self_mem_nhdsWithin] with x hx
    simp [f,hx,m,Polynomial.coeff_C_mul]
  have hms := (rootOrderContinuity (l := l) (p := f) (q := m a) (d := h.degree)
    (by omega) hfmon (hm a) hfdeg (hmdeg a) hfsplit hlim).1
  have hrec : C ((q a).coeff h.degree) * m a = q a := by
    rw [show m a = _ from rfl, ← mul_assoc, ← Polynomial.C_mul, mul_inv_cancel₀ (ht a).ne',
      Polynomial.C_1,one_mul]
  change (q a).Splits
  rw [← hrec]
  exact (Polynomial.Splits.C _).mul hms

/-- Every direction in the specified component of positivity is strictly hyperbolic. -/
theorem strictDirections (h : coneModel ι) (hs : StrictAlong h.polynomial h.direction)
    (E : matrixModel ι)
    (hE : E ∈ connectedComponentIn {F : matrixModel ι | 0 < (coordinateEval F.val h.polynomial).re}
      h.direction) :
    0 < (coordinateEval E.val h.polynomial).re ∧
    (∀ A, (realCoordinateLine h.polynomial A E).Splits) ∧ StrictAlong h.polynomial E := by
  let S : Set (StrictPos h) := Subtype.val ⁻¹' HyperbolicDirections h
  have ho : IsOpen S := by
    refine isOpen_iff_mem_nhds.mpr (fun a ha => ?_)
    let H : coneModel ι := ⟨h.polynomial,h.degree,a.val,h.realRestriction,h.homogeneous,a.property,ha⟩
    have hstrict := smooth_hyperbolic_directions_strict h (strictZeros_smooth h hs) a.val a.property ha
    exact (continuous_subtype_val.continuousAt : ContinuousAt (Subtype.val : StrictPos h → matrixModel ι) a)
      (strictDirection_neighborhood H hstrict)
  let e : StrictPos h := ⟨h.direction,h.direction_positive⟩
  have hc : connectedComponent e ⊆ S :=
    isPreconnected_connectedComponent.subset_isClopen ⟨strictPos_closed h,ho⟩
      ⟨e,mem_connectedComponent,h.line_splits⟩
  rw [connectedComponentIn_eq_image (F := {F : matrixModel ι | 0 < (coordinateEval F.val h.polynomial).re})
    (x := h.direction) h.direction_positive] at hE
  obtain ⟨a,ha,rfl⟩ := hE
  have hdir := hc ha
  exact ⟨a.property,hdir,smooth_hyperbolic_directions_strict h (strictZeros_smooth h hs) a.val a.property hdir⟩

/-- The entire direction axis may carry the full root multiplicity. -/
theorem strictDirection_axis (h : coneModel ι) (A E : matrixModel ι) (r : ℝ)
    (hr : A.val = (r : ℂ) • E.val) :
    realCoordinateLine h.polynomial A E = C ((coordinateEval E.val h.polynomial).re) *
      (X + C r) ^ h.degree := by
  apply Polynomial.funext
  intro t
  have hpt : (strictLinePoint A E t).val = ((r+t : ℝ) : ℂ) • E.val := by
    change A.val + (t:ℂ) • E.val = _
    rw [hr, ← add_smul, Complex.ofReal_add]
  have hx := congrArg Complex.re (strictLine_eval h A E t)
  rw [hpt, strictEval_smul h.homogeneous, ← Complex.ofReal_pow] at hx
  simp only [Complex.mul_re, Complex.ofReal_re, Complex.ofReal_im, zero_mul, sub_zero] at hx
  simpa [add_comm, mul_comm] using hx

/-- Degree zero and degree one require only positivity of the prospective direction. -/
theorem strictDirection_degree_le_one (h : coneModel ι) (hd : h.degree ≤ 1)
    (F : matrixModel ι) (hf : 0 < (coordinateEval F.val h.polynomial).re) :
    F ∈ HyperbolicDirections h ∧ StrictAlong h.polynomial F := by
  have hsplit : F ∈ HyperbolicDirections h := fun A =>
    Polynomial.Splits.of_natDegree_le_one ((strictLine_degree_bound h A F).trans hd)
  refine ⟨hsplit, ?_⟩
  intro A _ t ht
  let q := realCoordinateLine h.polynomial A F
  have hq : q ≠ 0 := by
    intro hz
    have htop := (strictHomogeneousLineTop _ _ h.homogeneous A.val F.val).2
    have hcoef : (q.coeff h.degree) = (coordinateEval F.val h.polynomial).re := by
      rw [realCoordinateLine_coeff, htop]
    simp [hz] at hcoef
    linarith
  have hpos : 0 < q.rootMultiplicity t := (Polynomial.rootMultiplicity_pos hq).mpr ht
  have hle : q.rootMultiplicity t ≤ q.natDegree := by
    rw [← Polynomial.count_roots, (hsplit A).natDegree_eq_card_roots]
    apply Multiset.count_le_card
  have hb : q.natDegree ≤ 1 := (strictLine_degree_bound h A F).trans hd
  change q.rootMultiplicity t = 1
  omega

example : StrictAlong (diagonalDeterminantCone (ι := Fin 1)).polynomial determinantDirection :=
  (strictDirection_degree_le_one diagonalDeterminantCone (by decide) _
    (diagonalDeterminantCone (ι := Fin 1)).direction_positive).2

end
end AnisotropicBarriers

namespace AnisotropicBarriers
open Polynomial
open scoped ComplexOrder
noncomputable section
/-- A linear form with an actual off-axis base and a simple zero on that line. -/
example : ∃ (h : coneModel (Fin 2)) (A : matrixModel (Fin 2)),
    StrictAlong h.polynomial h.direction ∧
    (¬ ∃ r : ℝ, A.val = (r : ℂ) • h.direction.val) ∧
    (realCoordinateLine h.polynomial A h.direction).IsRoot 0 ∧
    (realCoordinateLine h.polynomial A h.direction).rootMultiplicity 0 = 1 := by
  let p : CoordinatePolynomial (Fin 2) := MvPolynomial.X (0,0)
  have hp : RealOnHermitian p := fun B => by
    simpa [p,coordinateEval] using B.property.apply 0 0
  have hp1 : p.IsHomogeneous 1 := MvPolynomial.isHomogeneous_X _ _
  let h : coneModel (Fin 2) := ⟨p,1,determinantDirection,hp,hp1,
    by simp [p,coordinateEval,determinantDirection],fun B => by
      apply Polynomial.Splits.of_natDegree_le_one
      rw [← Polynomial.natDegree_map (p := realCoordinateLine p B determinantDirection)
        (f := Complex.ofRealHom),realCoordinateLine_complexification _ hp]
      exact (strictHomogeneousLineTop _ 1 hp1 _ _).1⟩
  let M : Matrix (Fin 2) (Fin 2) ℂ := Matrix.diagonal (fun i => if i = 0 then 0 else 1)
  have hM : M.PosSemidef := Matrix.PosSemidef.diagonal (fun i => by split <;> simp)
  let A : matrixModel (Fin 2) := ⟨M,hM.isHermitian⟩
  have ha : ¬ ∃ r : ℝ, A.val = (r : ℂ) • h.direction.val := by
    rintro ⟨r,hr⟩
    have h0 := congrArg (fun N : Matrix (Fin 2) (Fin 2) ℂ => N 0 0) hr
    have h1 := congrArg (fun N : Matrix (Fin 2) (Fin 2) ℂ => N 1 1) hr
    norm_num [A,M,h,determinantDirection,Matrix.smul_apply] at h0 h1
    exact zero_ne_one (h0.trans h1.symm)
  have hs := (strictDirection_degree_le_one h (Nat.le_refl 1) _ h.direction_positive).2
  have he : (realCoordinateLine h.polynomial A h.direction).IsRoot 0 := by
    change (realCoordinateLine h.polynomial A h.direction).eval 0 = 0
    rw [← Polynomial.coeff_zero_eq_eval_zero,realCoordinateLine_coeff,coordinateLine_coeff_zero]
    simp [h,p,A,M,coordinateEval]
  exact ⟨h,A,hs,ha,he,hs A ha 0 he⟩
end
end AnisotropicBarriers
