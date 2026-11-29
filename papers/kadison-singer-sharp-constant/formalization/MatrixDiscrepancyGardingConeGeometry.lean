import MatrixDiscrepancyHyperbolicityAndPolarizationInterface
import MatrixDiscrepancyStrictHyperbolicApproximation
import MatrixDiscrepancyHyperbolicDirectionsOfAStrictPolynomial
import MatrixDiscrepancyContinuityOfLargestRealRoot

open Polynomial Filter
open scoped Topology BigOperators

namespace AnisotropicBarriers

variable {ι : Type*} [Fintype ι]

/-- Hyperbolic line polynomials in the distinguished direction never vanish identically. -/
theorem gardLine_ne_zero (h : coneModel ι) (A : matrixModel ι) :
    realCoordinateLine h.polynomial A h.direction ≠ 0 := by
  intro hz
  have hh := (nuijLineDegree h A).2
  rw [hz] at hh
  simp only [Polynomial.leadingCoeff_zero] at hh
  linarith [h.direction_positive]

/-- Membership can equivalently be tested on all real roots of the affine line. -/
theorem gardOpen_iff_roots (h : coneModel ι) (A : matrixModel ι) :
    A ∈ hyperbolicOpenCone h ↔ ∀ r : ℝ,
      (realCoordinateLine h.polynomial A h.direction).IsRoot r → r < 0 := by
  rw [mem_hyperbolicOpenCone_iff]
  simp only [Polynomial.mem_roots (gardLine_ne_zero h A)]

/-- Translating A by s e shifts every root by −s, exactly. -/
theorem gardOpen_translate_iff (h : coneModel ι) (A : matrixModel ι) (s : ℝ) :
    strictLinePoint A h.direction s ∈ hyperbolicOpenCone h ↔
      ∀ r : ℝ, (realCoordinateLine h.polynomial A h.direction).IsRoot r → r < s := by
  rw [gardOpen_iff_roots]
  constructor
  · intro ht r hr
    have hr' : (realCoordinateLine h.polynomial (strictLinePoint A h.direction s) h.direction).IsRoot (r-s) := by
      rw [strictLine_translate]
      change ((realCoordinateLine h.polynomial A h.direction).comp (X + C s)).eval (r-s) = 0
      simp only [Polynomial.eval_comp, Polynomial.eval_add, Polynomial.eval_X, Polynomial.eval_C]
      simpa using hr
    have hh := ht (r-s) hr'
    linarith
  · intro ht r hr
    have hr' : (realCoordinateLine h.polynomial A h.direction).IsRoot (r+s) := by
      rw [strictLine_translate] at hr
      change ((realCoordinateLine h.polynomial A h.direction).comp (X + C s)).eval r = 0 at hr
      simpa only [Polynomial.IsRoot, Polynomial.eval_comp, Polynomial.eval_add, Polynomial.eval_X, Polynomial.eval_C] using hr
    have hh := ht (r+s) hr'
    linarith

/-- Every nonnegative translation in the original hyperbolic direction stays in the cone. -/
theorem gardOpen_add_direction (h : coneModel ι) (A : matrixModel ι)
    (hA : A ∈ hyperbolicOpenCone h) (s : ℝ) (hs : 0 ≤ s) :
    strictLinePoint A h.direction s ∈ hyperbolicOpenCone h := by
  rw [gardOpen_translate_iff]
  intro r hr
  have hh := (gardOpen_iff_roots h A).mp hA r hr
  linarith

/-- The positive-root condition forces positivity of the homogeneous polynomial. -/
theorem gardOpen_positive (h : coneModel ι) (A : matrixModel ι)
    (hA : A ∈ hyperbolicOpenCone h) : 0 < (coordinateEval A.val h.polynomial).re := by
  let p := realCoordinateLine h.polynomial A h.direction
  have hp : 0 < p.eval 0 := by
    have hs : p.Splits := h.line_splits A
    rw [hs.eval_eq_prod_roots]
    apply mul_pos
    · rw [(nuijLineDegree h A).2]
      exact h.direction_positive
    · apply Multiset.prod_pos
      intro r hr
      obtain ⟨x,hx,rfl⟩ := Multiset.mem_map.mp hr
      have hh := (mem_hyperbolicOpenCone_iff h A).mp hA x hx
      linarith
  have h0 : p.eval 0 = (coordinateEval A.val h.polynomial).re := by
    simpa [p, strictLinePoint] using congrArg Complex.re (strictLine_eval h A h.direction 0)
  linarith

/-- The original direction lies in its own positive-root cone. -/
theorem gardDirection_mem (h : coneModel ι) : h.direction ∈ hyperbolicOpenCone h := by
  rw [gardOpen_iff_roots]
  intro r hr
  have hline := strictDirection_axis h h.direction h.direction 1 (by simp)
  rw [hline] at hr
  have hh : (coordinateEval h.direction.val h.polynomial).re * (r + 1) ^ h.degree = 0 := by
    simpa [Polynomial.IsRoot] using hr
  have hpow : (r+1) ^ h.degree = 0 :=
    (mul_eq_zero.mp hh).resolve_left h.direction_positive.ne'
  have hr0 : r+1 = 0 := by
    by_contra hn
    exact (pow_ne_zero _ hn) hpow
  linarith

/-- Positive rescaling preserves membership, for every Hermitian point. -/
theorem gardOpen_positive_scale (h : coneModel ι) (A : matrixModel ι)
    (hA : A ∈ hyperbolicOpenCone h) (c : ℝ) (hc : 0 < c) :
    (⟨(c : ℂ) • A.val, A.property.smul (by simp [IsSelfAdjoint, Complex.star_def])⟩ : matrixModel ι)
      ∈ hyperbolicOpenCone h := by
  let B : matrixModel ι := ⟨(c : ℂ) • A.val,
    A.property.smul (by simp [IsSelfAdjoint, Complex.star_def])⟩
  change B ∈ hyperbolicOpenCone h
  rw [gardOpen_iff_roots]
  intro r hr
  have heq : (strictLinePoint B h.direction r).val =
      (c : ℂ) • (strictLinePoint A h.direction (r/c)).val := by
    change (c : ℂ) • A.val + (r : ℂ) • h.direction.val =
      (c : ℂ) • (A.val + ((r/c : ℝ) : ℂ) • h.direction.val)
    rw [smul_add, smul_smul]
    have hc0 : (c : ℂ) ≠ 0 := Complex.ofReal_ne_zero.mpr hc.ne'
    have hf : (c : ℂ) * ((r/c : ℝ) : ℂ) = (r : ℂ) := by
      push_cast
      field_simp
    rw [hf]
  have hz : coordinateEval (strictLinePoint B h.direction r).val h.polynomial = 0 := by
    rw [← strictLine_eval h B h.direction r]
    change (((realCoordinateLine h.polynomial B h.direction).eval r : ℝ) : ℂ) = 0
    rw [show (realCoordinateLine h.polynomial B h.direction).eval r = 0 from hr]
    simp
  rw [heq, strictEval_smul h.homogeneous] at hz
  have hz' : coordinateEval (strictLinePoint A h.direction (r/c)).val h.polynomial = 0 :=
    (mul_eq_zero.mp hz).resolve_left (pow_ne_zero _ (Complex.ofReal_ne_zero.mpr hc.ne'))
  have hr' : (realCoordinateLine h.polynomial A h.direction).IsRoot (r/c) := by
    change (realCoordinateLine h.polynomial A h.direction).eval (r/c) = 0
    have hh := strictLine_eval h A h.direction (r/c)
    rw [hz'] at hh
    exact Complex.ofReal_eq_zero.mp hh
  have hneg := (gardOpen_iff_roots h A).mp hA (r/c) hr'
  have hh := (div_lt_iff₀ hc).mp hneg
  simpa using hh

/-- The real affine segment, represented by actual Hermitian matrices. -/
noncomputable def gardSegment (A E : matrixModel ι) (t : ℝ) : matrixModel ι :=
  ⟨((1-t : ℝ) : ℂ) • E.val + (t : ℂ) • A.val,
    (E.property.smul (by simp [IsSelfAdjoint])).add
      (A.property.smul (by simp [IsSelfAdjoint]))⟩

/-- The positive-root cone is star-shaped about the original direction. -/
theorem gardOpen_segment_from_direction (h : coneModel ι) (A : matrixModel ι)
    (hA : A ∈ hyperbolicOpenCone h) (t : ℝ) (ht0 : 0 ≤ t) (ht1 : t ≤ 1) :
    gardSegment A h.direction t ∈ hyperbolicOpenCone h := by
  by_cases ht : t = 0
  · subst t
    have he : gardSegment A h.direction 0 = h.direction := by
      apply Subtype.ext
      simp [gardSegment]
    simpa [he] using gardDirection_mem h
  · have htpos : 0 < t := lt_of_le_of_ne ht0 (Ne.symm ht)
    let s := (1-t)/t
    have hs : 0 ≤ s := div_nonneg (by linarith) ht0
    have hstep := gardOpen_add_direction h A hA s hs
    have hscale := gardOpen_positive_scale h (strictLinePoint A h.direction s) hstep t htpos
    have he : gardSegment A h.direction t =
        (⟨(t : ℂ) • (strictLinePoint A h.direction s).val,
          (strictLinePoint A h.direction s).property.smul (by simp [IsSelfAdjoint])⟩ : matrixModel ι) := by
      apply Subtype.ext
      change (((1-t : ℝ) : ℂ) • h.direction.val + (t : ℂ) • A.val) =
        (t : ℂ) • (A.val + (s : ℂ) • h.direction.val)
      rw [smul_add, smul_smul]
      have hf : (t : ℂ) * (s : ℂ) = (((1-t : ℝ) : ℂ)) := by
        dsimp [s]
        push_cast
        have ht' : (t : ℂ) ≠ 0 := Complex.ofReal_ne_zero.mpr ht
        field_simp
      rw [hf, add_comm]
    rw [he]
    exact hscale

theorem gardSegment_continuous (A E : matrixModel ι) : Continuous (gardSegment A E) := by
  apply Continuous.subtype_mk
  change Continuous (fun t : ℝ => ((1-t : ℝ) : ℂ) • E.val + (t : ℂ) • A.val)
  fun_prop

/-- Every point of the positive-root cone lies in the positive component of e. -/
theorem gardOpen_subset_positiveComponent (h : coneModel ι) :
    hyperbolicOpenCone h ⊆
      connectedComponentIn {F : matrixModel ι | 0 < (coordinateEval F.val h.polynomial).re} h.direction := by
  intro A hA
  let f := gardSegment A h.direction
  let S : Set (matrixModel ι) := f '' Set.Icc (0 : ℝ) 1
  have hc : IsPreconnected S := isPreconnected_Icc.image f (gardSegment_continuous A h.direction).continuousOn
  have he : h.direction ∈ S := by
    refine ⟨0, by simp, ?_⟩
    apply Subtype.ext
    simp [f, gardSegment]
  have hs : S ⊆ {F : matrixModel ι | 0 < (coordinateEval F.val h.polynomial).re} := by
    rintro F ⟨t,ht,rfl⟩
    exact gardOpen_positive h _ (gardOpen_segment_from_direction h A hA t ht.1 ht.2)
  have ha : A ∈ S := by
    refine ⟨1, by simp, ?_⟩
    apply Subtype.ext
    simp [f, gardSegment]
  exact hc.subset_connectedComponentIn he hs ha

/-- The affine-line coefficients vary continuously in the base point. -/
theorem gardLine_coeff_continuous (p : CoordinatePolynomial ι) (E : matrixModel ι) (k : ℕ) :
    Continuous (fun A : matrixModel ι => (realCoordinateLine p A E).coeff k) := by
  have hc : ∀ n : ℕ, Continuous (fun A : matrixModel ι => (coordinateLine A.val E.val p).coeff n) := by
    induction p using MvPolynomial.induction_on with
    | C c =>
      intro n
      simpa [coordinateLine] using (continuous_const : Continuous (fun _ : matrixModel ι => (C c).coeff n))
    | add p q hp hq =>
      intro n
      convert (hp n).add (hq n) using 1
      funext A
      simp
    | mul_X p ij hp =>
      intro n
      simp only [map_mul, Polynomial.coeff_mul]
      apply continuous_finsetSum
      intro ab hab
      apply Continuous.mul (hp ab.1)
      have hv : Continuous (fun A : matrixModel ι => A.val ij.1 ij.2) :=
        (continuous_apply ij.2).comp ((continuous_apply ij.1).comp continuous_subtype_val)
      have hq : Continuous (fun A : matrixModel ι =>
          (C (A.val ij.1 ij.2) + C (E.val ij.1 ij.2) * X : ℂ[X]).coeff ab.2) := by
        simp only [Polynomial.coeff_add, Polynomial.coeff_C_mul, Polynomial.coeff_X, Polynomial.coeff_C]
        split_ifs <;> simp only [mul_one, mul_zero, add_zero, zero_add]
        · convert hv.add (continuous_const : Continuous (fun _ : matrixModel ι => E.val ij.1 ij.2)) using 1
        · exact hv
        · exact continuous_const
        · exact continuous_const
      convert hq using 1
      funext A
      simp [coordinateLine]
  convert Complex.continuous_re.comp (hc k) using 1
  funext A
  exact realCoordinateLine_coeff p A E k

/-- Monic normalization of each fixed-degree hyperbolic line. -/
noncomputable def gardNormalizedLine (h : coneModel ι) (A : matrixModel ι) : ℝ[X] :=
  C ((coordinateEval h.direction.val h.polynomial).re⁻¹) *
    realCoordinateLine h.polynomial A h.direction

theorem gardNormalizedLine_monic (h : coneModel ι) (A : matrixModel ι) :
    (gardNormalizedLine h A).Monic := by
  apply Polynomial.monic_C_mul_of_mul_leadingCoeff_eq_one
  rw [(nuijLineDegree h A).2, inv_mul_cancel₀ h.direction_positive.ne']

theorem gardNormalizedLine_degree (h : coneModel ι) (A : matrixModel ι) :
    (gardNormalizedLine h A).natDegree = h.degree := by
  rw [gardNormalizedLine, Polynomial.natDegree_C_mul (inv_ne_zero h.direction_positive.ne'),
    (nuijLineDegree h A).1]

theorem gardNormalizedLine_splits (h : coneModel ι) (A : matrixModel ι) :
    (gardNormalizedLine h A).Splits :=
  (Polynomial.Splits.C _).mul (h.line_splits A)

theorem gardNormalizedLine_root_iff (h : coneModel ι) (A : matrixModel ι) (r : ℝ) :
    (gardNormalizedLine h A).IsRoot r ↔
      (realCoordinateLine h.polynomial A h.direction).IsRoot r := by
  simp [gardNormalizedLine, Polynomial.IsRoot, h.direction_positive.ne']

/-- Fixed-degree closure gives continuity of the largest real root. -/
theorem gardLargestRoot_continuous (h : coneModel ι) (hd : 0 < h.degree) :
    Continuous (fun A : matrixModel ι => largestRealRoot (gardNormalizedLine h A)) := by
  apply continuous_iff_continuousAt.mpr
  intro A
  have hc (k : ℕ) : Tendsto (fun B : matrixModel ι => (gardNormalizedLine h B).coeff k)
      (𝓝 A) (𝓝 ((gardNormalizedLine h A).coeff k)) := by
    have hh := ((continuous_const : Continuous (fun _ : matrixModel ι =>
      (coordinateEval h.direction.val h.polynomial).re⁻¹)).mul
      (gardLine_coeff_continuous h.polynomial h.direction k)).tendsto A
    convert hh using 1 <;> simp [gardNormalizedLine, Polynomial.coeff_C_mul]
    funext B
    rfl
  exact (rootOrderContinuity (l := 𝓝 A) (p := gardNormalizedLine h) (q := gardNormalizedLine h A)
    (d := h.degree) hd (gardNormalizedLine_monic h) (gardNormalizedLine_monic h A)
    (gardNormalizedLine_degree h) (gardNormalizedLine_degree h A)
    (gardNormalizedLine_splits h) hc).2

/-- In positive degree, the open cone is the strict sublevel set of the
continuous largest-root function. -/
theorem gardOpen_iff_largest (h : coneModel ι) (hd : 0 < h.degree) (A : matrixModel ι) :
    A ∈ hyperbolicOpenCone h ↔ largestRealRoot (gardNormalizedLine h A) < 0 := by
  have hs := largestRealRoot_spec (gardNormalizedLine_monic h A) (gardNormalizedLine_splits h A)
    (by rw [gardNormalizedLine_degree]; exact hd)
  rw [gardOpen_iff_roots]
  constructor
  · intro hall
    exact hall _ ((gardNormalizedLine_root_iff h A _).mp hs.1)
  · intro hmax r hr
    have hh := hs.2 r ((gardNormalizedLine_root_iff h A r).mpr hr)
    linarith

theorem gardOpen_isOpen_of_pos_degree (h : coneModel ι) (hd : 0 < h.degree) :
    IsOpen (hyperbolicOpenCone h) := by
  have heq : hyperbolicOpenCone h =
      (fun A => largestRealRoot (gardNormalizedLine h A)) ⁻¹' Set.Iio 0 := by
    ext A
    exact gardOpen_iff_largest h hd A
  rw [heq]
  exact isOpen_Iio.preimage (gardLargestRoot_continuous h hd)

/-- In degree zero the positive-root cone is the whole Hermitian space. -/
theorem gardOpen_zero_degree (h : coneModel ι) (hd : h.degree = 0) :
    hyperbolicOpenCone h = Set.univ := by
  ext A
  simp only [Set.mem_univ, iff_true]
  rw [gardOpen_iff_roots]
  intro r hr
  let p := realCoordinateLine h.polynomial A h.direction
  have hp : p.natDegree = 0 := (nuijLineDegree h A).1.trans hd
  have hC : p = C p.leadingCoeff := by
    rw [Polynomial.leadingCoeff, hp]
    exact Polynomial.eq_C_of_natDegree_le_zero hp.le
  change p.IsRoot r at hr
  rw [hC] at hr
  have he : p.leadingCoeff = 0 := by simpa [Polynomial.IsRoot] using hr
  have ht := (nuijLineDegree h A).2
  change p.leadingCoeff = _ at ht
  rw [he] at ht
  linarith [h.direction_positive]

theorem gardOpen_isOpen (h : coneModel ι) : IsOpen (hyperbolicOpenCone h) := by
  by_cases hd : h.degree = 0
  · rw [gardOpen_zero_degree h hd]
    exact isOpen_univ
  · exact gardOpen_isOpen_of_pos_degree h (Nat.pos_of_ne_zero hd)

/-- The set of points with nonnegative generalized roots. -/
def gardNonnegativeRootCone (h : coneModel ι) : Set (matrixModel ι) :=
  {A | ∀ r : ℝ, (realCoordinateLine h.polynomial A h.direction).IsRoot r → r ≤ 0}

theorem gardNonnegativeRootCone_isClosed (h : coneModel ι) :
    IsClosed (gardNonnegativeRootCone h) := by
  by_cases hd : h.degree = 0
  · have heq : gardNonnegativeRootCone h = Set.univ := by
      ext A
      simp only [Set.mem_univ, iff_true]
      intro r hr
      have hh : A ∈ hyperbolicOpenCone h := by rw [gardOpen_zero_degree h hd]; trivial
      exact le_of_lt ((gardOpen_iff_roots h A).mp hh r hr)
    rw [heq]
    exact isClosed_univ
  · have hdp : 0 < h.degree := Nat.pos_of_ne_zero hd
    have heq : gardNonnegativeRootCone h =
        (fun A => largestRealRoot (gardNormalizedLine h A)) ⁻¹' Set.Iic 0 := by
      ext A
      have hs := largestRealRoot_spec (gardNormalizedLine_monic h A) (gardNormalizedLine_splits h A)
        (by rw [gardNormalizedLine_degree]; exact hdp)
      change (∀ r, _ → r ≤ 0) ↔ largestRealRoot (gardNormalizedLine h A) ≤ 0
      constructor
      · intro hall
        exact hall _ ((gardNormalizedLine_root_iff h A _).mp hs.1)
      · intro hmax r hr
        exact (hs.2 r ((gardNormalizedLine_root_iff h A r).mpr hr)).trans hmax
    rw [heq]
    exact isClosed_Iic.preimage (gardLargestRoot_continuous h hdp)

theorem gardLinePoint_continuous (A E : matrixModel ι) : Continuous (strictLinePoint A E) := by
  apply Continuous.subtype_mk
  change Continuous (fun t : ℝ => A.val + (t : ℂ) • E.val)
  fun_prop

/-- The closure is exactly the nonnegative generalized-root set. -/
theorem gardClosedCone_eq_nonnegative (h : coneModel ι) :
    hyperbolicClosedCone h = gardNonnegativeRootCone h := by
  apply Set.Subset.antisymm
  · apply closure_minimal _ (gardNonnegativeRootCone_isClosed h)
    intro A hA r hr
    exact le_of_lt ((gardOpen_iff_roots h A).mp hA r hr)
  · intro A hA
    have hc := (gardLinePoint_continuous A h.direction).tendsto 0
    have hpoint : strictLinePoint A h.direction 0 = A := by
      apply Subtype.ext
      simp [strictLinePoint]
    rw [hpoint] at hc
    apply mem_closure_of_tendsto (b := 𝓝[>] (0 : ℝ)) (hc.mono_left nhdsWithin_le_nhds)
    filter_upwards [self_mem_nhdsWithin] with ε hε
    change 0 < ε at hε
    rw [gardOpen_translate_iff]
    intro r hr
    have hh := hA r hr
    linarith

/-- A positive point in the closed cone is already in the open cone. -/
theorem gardClosed_positive_mem (h : coneModel ι) (A : matrixModel ι)
    (hA : A ∈ hyperbolicClosedCone h)
    (hp : 0 < (coordinateEval A.val h.polynomial).re) : A ∈ hyperbolicOpenCone h := by
  rw [gardOpen_iff_roots]
  intro r hr
  have hrle := (gardClosedCone_eq_nonnegative h ▸ hA) r hr
  have hrne : r ≠ 0 := by
    intro hzero
    subst r
    have he := strictLine_eval h A h.direction 0
    have hz : (realCoordinateLine h.polynomial A h.direction).eval 0 = 0 := hr
    rw [hz] at he
    have hza : coordinateEval A.val h.polynomial = 0 := by
      simpa [strictLinePoint] using he.symm
    rw [hza] at hp
    norm_num at hp
  exact lt_of_le_of_ne hrle hrne

/-- The topological boundary consists of zeros of the polynomial. -/
theorem gardBoundary_zero (h : coneModel ι) (A : matrixModel ι)
    (hA : A ∈ frontier (hyperbolicOpenCone h)) : coordinateEval A.val h.polynomial = 0 := by
  have hclosed : A ∈ hyperbolicClosedCone h := frontier_subset_closure hA
  have hout : A ∉ hyperbolicOpenCone h := by
    have hh := hA
    change A ∈ closure (hyperbolicOpenCone h) \ interior (hyperbolicOpenCone h) at hh
    rw [(gardOpen_isOpen h).interior_eq] at hh
    exact hh.2
  have hn : ¬ ∀ r : ℝ, (realCoordinateLine h.polynomial A h.direction).IsRoot r → r < 0 :=
    fun hh => hout ((gardOpen_iff_roots h A).mpr hh)
  push_neg at hn
  obtain ⟨r,hr,hrge⟩ := hn
  have hrle := (gardClosedCone_eq_nonnegative h ▸ hclosed) r hr
  have hr0 : r = 0 := le_antisymm hrle hrge
  subst r
  have he := strictLine_eval h A h.direction 0
  have hz : (realCoordinateLine h.polynomial A h.direction).eval 0 = 0 := hr
  rw [hz] at he
  simpa [strictLinePoint] using he.symm

private abbrev GardPositive (h : coneModel ι) :=
  {A : matrixModel ι // 0 < (coordinateEval A.val h.polynomial).re}

/-- Positive roots define exactly the connected positive component containing e. -/
theorem gardOpen_eq_positiveComponent (h : coneModel ι) :
    hyperbolicOpenCone h =
      connectedComponentIn {F : matrixModel ι | 0 < (coordinateEval F.val h.polynomial).re} h.direction := by
  apply Set.Subset.antisymm (gardOpen_subset_positiveComponent h)
  let S : Set (GardPositive h) := Subtype.val ⁻¹' hyperbolicOpenCone h
  have ho : IsOpen S := (gardOpen_isOpen h).preimage continuous_subtype_val
  have hc : IsClosed S := by
    have heq : S = Subtype.val ⁻¹' hyperbolicClosedCone h := by
      ext A
      constructor
      · intro hA
        exact subset_closure hA
      · intro hA
        exact gardClosed_positive_mem h A.val hA A.property
    rw [heq]
    exact isClosed_closure.preimage continuous_subtype_val
  let e : GardPositive h := ⟨h.direction, h.direction_positive⟩
  have hcomp : connectedComponent e ⊆ S :=
    isPreconnected_connectedComponent.subset_isClopen ⟨hc, ho⟩
      ⟨e, mem_connectedComponent, gardDirection_mem h⟩
  intro A hA
  rw [connectedComponentIn_eq_image (F := {F : matrixModel ι |
    0 < (coordinateEval F.val h.polynomial).re}) (x := h.direction) h.direction_positive] at hA
  obtain ⟨a, ha, rfl⟩ := hA
  exact hcomp ha

/-- The cone is connected and contains its distinguished direction. -/
theorem gardOpen_isConnected (h : coneModel ι) : IsConnected (hyperbolicOpenCone h) := by
  rw [gardOpen_eq_positiveComponent]
  exact ⟨⟨h.direction, mem_connectedComponentIn h.direction_positive⟩,
    isPreconnected_connectedComponentIn⟩

/-- In dimension two, a positive point in the opposite component is excluded. -/
theorem gardOpen_other_positive_component :
    ∃ A : matrixModel (Fin 2),
      0 < (coordinateEval A.val (diagonalDeterminantCone (ι := Fin 2)).polynomial).re ∧
      A ∉ hyperbolicOpenCone (diagonalDeterminantCone (ι := Fin 2)) := by
  let h := diagonalDeterminantCone (ι := Fin 2)
  let A : matrixModel (Fin 2) := ⟨-1, Matrix.isHermitian_one.neg⟩
  refine ⟨A, ?_, ?_⟩
  · norm_num [h, A, diagonalDeterminantCone, diagonalCoordinateDeterminant,
      coordinateEval, Fin.prod_univ_two, Matrix.one_apply]
  · intro hA
    have hall := (gardOpen_iff_roots h A).mp hA
    have hroot : (realCoordinateLine h.polynomial A h.direction).IsRoot 1 := by
      change (realCoordinateLine diagonalCoordinateDeterminant A determinantDirection).IsRoot 1
      rw [realCoordinateLine_diagonal]
      simp [Polynomial.IsRoot, Fin.prod_univ_two, A, Matrix.one_apply]
    have := hall 1 hroot
    norm_num at this

end AnisotropicBarriers

open Polynomial Filter
open scoped Topology BigOperators
namespace AnisotropicBarriers
noncomputable section
variable {ι : Type*} [Fintype ι]

theorem gardLine_coeff_tendsto {α : Type*} {l : Filter α}
    {P : α → CoordinatePolynomial ι} {p : CoordinatePolynomial ι} {d : ℕ}
    (hP : ∀ s, (P s).IsHomogeneous d) (hp : p.IsHomogeneous d)
    (hc : ∀ m, Tendsto (fun s => (P s).coeff m) l (𝓝 (p.coeff m)))
    (A E : matrixModel ι) (k : ℕ) :
    Tendsto (fun s => (realCoordinateLine (P s) A E).coeff k)
      l (𝓝 ((realCoordinateLine p A E).coeff k)) := by
  classical
  let S := (Finsupp.finite_of_degree_eq (σ := ι × ι) d).toFinset
  let f : (ι × ι) → ℂ[X] := fun j => C (A.val j.1 j.2) + C (E.val j.1 j.2) * X
  let g := fun m : (ι × ι) →₀ ℕ => (m.prod fun j n => (f j)^n).coeff k
  have form (q : CoordinatePolynomial ι) (hq : q.IsHomogeneous d) :
      (coordinateLine A.val E.val q).coeff k = ∑ m ∈ S, q.coeff m * g m := by
    have hS : q.support ⊆ S := by
      intro m hm
      apply (Set.Finite.mem_toFinset _).2
      change m.degree = d
      rw [Finsupp.degree_eq_weight_one]
      exact hq (MvPolynomial.mem_support_iff.mp hm)
    have hsum : q = ∑ m ∈ S, MvPolynomial.monomial m (q.coeff m) := by
      refine (MvPolynomial.as_sum q).trans (Finset.sum_subset hS ?_)
      intro m _ hm
      simp [MvPolynomial.notMem_support_iff.mp hm]
    calc
      _ = (coordinateLine A.val E.val (∑ m ∈ S, MvPolynomial.monomial m (q.coeff m))).coeff k :=
        congrArg (fun z => (coordinateLine A.val E.val z).coeff k) hsum
      _ = _ := by
        simp only [map_sum, Polynomial.finsetSum_coeff, coordinateLine,
          MvPolynomial.eval₂Hom_monomial, Polynomial.coeff_C_mul]
        rfl
  have z : Tendsto (fun s => ∑ m ∈ S, (P s).coeff m * g m) l
      (𝓝 (∑ m ∈ S, p.coeff m * g m)) :=
    tendsto_finsetSum _ fun m _ => (hc m).mul tendsto_const_nhds
  simpa only [Function.comp_def, realCoordinateLine_coeff, form _ hp, form _ (hP _)] using
    (Complex.continuous_re.tendsto _).comp z

theorem gardInteriorDirection (h : coneModel ι) (E : matrixModel ι)
    (hE : E ∈ hyperbolicOpenCone h) : E ∈ HyperbolicDirections h := by
  classical
  obtain ⟨H, _, hfix, hcoeff, hstrict⟩ := nuij h
  have hhom (s : ℝ) : (H s).polynomial.IsHomogeneous h.degree :=
    (hfix s).1 ▸ (H s).homogeneous
  have hline (A D : matrixModel ι) (k : ℕ) := gardLine_coeff_tendsto
    (l := 𝓝 (0 : ℝ)) hhom h.homogeneous hcoeff A D k
  have hnear : ∀ᶠ s in 𝓝 (0 : ℝ), E ∈ hyperbolicOpenCone (H s) := by
    by_cases hd0 : h.degree = 0
    · filter_upwards with s
      rw [gardOpen_zero_degree (H s) ((hfix s).1.trans hd0)]
      exact Set.mem_univ _
    have hd : 0 < h.degree := Nat.pos_of_ne_zero hd0
    have hn (k : ℕ) : Tendsto (fun s => (gardNormalizedLine (H s) E).coeff k) (𝓝 (0:ℝ))
        (𝓝 ((gardNormalizedLine h E).coeff k)) := by
      have he (s : ℝ) : (gardNormalizedLine (H s) E).coeff k =
          (coordinateEval h.direction.val h.polynomial).re⁻¹ *
            (realCoordinateLine (H s).polynomial E h.direction).coeff k := by
        simp only [gardNormalizedLine, Polynomial.coeff_C_mul, (hfix s).2.1, (hfix s).2.2]
      rw [show (fun s : ℝ => (gardNormalizedLine (H s) E).coeff k) = _ from funext he]
      rw [gardNormalizedLine, Polynomial.coeff_C_mul]
      exact tendsto_const_nhds.mul (hline E h.direction k)
    have hr := (rootOrderContinuity (l := 𝓝 (0 : ℝ))
      (p := fun s => gardNormalizedLine (H s) E) (q := gardNormalizedLine h E) hd
      (fun s => gardNormalizedLine_monic _ E) (gardNormalizedLine_monic h E)
      (fun s => (gardNormalizedLine_degree (H s) E).trans (hfix s).1)
      (gardNormalizedLine_degree h E) (fun s => gardNormalizedLine_splits _ E) hn).2
    have hm := (gardOpen_iff_largest h hd E).mp hE
    filter_upwards [hr.eventually (Iio_mem_nhds hm)] with s hs
    exact (gardOpen_iff_largest (H s) (by rw [(hfix s).1]; exact hd) E).2 hs
  have hgood : ∀ᶠ s in 𝓝[≠] (0 : ℝ), E ∈ HyperbolicDirections (H s) := by
    filter_upwards [hnear.filter_mono nhdsWithin_le_nhds, self_mem_nhdsWithin] with s he hs
    have hn : s ≠ 0 := hs
    have hh : StrictAlong (H s).polynomial (H s).direction := by
      rw [(hfix s).2.1]
      exact hstrict s hn
    exact (strictDirections (H s) hh E ((gardOpen_eq_positiveComponent (H s)) ▸ he)).2.1
  intro A
  let q := realCoordinateLine h.polynomial A E
  change q.Splits
  by_cases hz : q = 0
  · rw [hz]
    exact Polynomial.Splits.zero
  let P : ℝ → ℝ[X] := fun s =>
    if E ∈ HyperbolicDirections (H s) then realCoordinateLine (H s).polynomial A E else 0
  refine realRootedClosedUnderDegreeDrop (l := 𝓝[≠] (0 : ℝ)) (p := P) (d := h.degree) ?_ ?_ hz ?_
  · intro s
    by_cases hs : E ∈ HyperbolicDirections (H s)
    · simpa only [P, ite_eq_left hs, (hfix s).1] using strictLine_degree_bound (H s) A E
    · simp [P, hs]
  · intro s
    by_cases hs : E ∈ HyperbolicDirections (H s)
    · simpa only [P, ite_eq_left hs] using hs A
    · simp [P, hs, Polynomial.Splits.zero]
  · intro k
    apply ((hline A E k).mono_left nhdsWithin_le_nhds).congr'
    filter_upwards [hgood] with s hs
    simp [P, hs]

def gardReorient (h : coneModel ι) (E : matrixModel ι) (hE : E ∈ hyperbolicOpenCone h) :
    coneModel ι :=
  { h with
    direction := E
    direction_positive := gardOpen_positive h E hE
    line_splits := gardInteriorDirection h E hE }

theorem gardReorient_same (h : coneModel ι) (E : matrixModel ι) (hE : E ∈ hyperbolicOpenCone h) :
    hyperbolicOpenCone (gardReorient h E hE) = hyperbolicOpenCone h := by
  rw [gardOpen_eq_positiveComponent, gardOpen_eq_positiveComponent]
  exact (connectedComponentIn_eq ((gardOpen_eq_positiveComponent h) ▸ hE)).symm

theorem gardOpen_segment (h : coneModel ι) (A B : matrixModel ι)
    (hA : A ∈ hyperbolicOpenCone h) (hB : B ∈ hyperbolicOpenCone h) (t : ℝ)
    (ht : 0 ≤ t) (ht' : t ≤ 1) : gardSegment A B t ∈ hyperbolicOpenCone h := by
  have heq := gardReorient_same h B hB
  exact heq ▸ gardOpen_segment_from_direction (gardReorient h B hB) A (heq.symm ▸ hA) t ht ht'

theorem gardOpen_convex (h : coneModel ι) :
    Convex ℝ (Subtype.val '' hyperbolicOpenCone h : Set (Matrix ι ι ℂ)) := by
  rintro _ ⟨A,hA,rfl⟩ _ ⟨B,hB,rfl⟩ a b ha hb hab
  refine ⟨gardSegment A B a, gardOpen_segment h A B hA hB a ha (by linarith), ?_⟩
  have hb' : 1-a = b := by linarith
  change (((1-a : ℝ) : ℂ) • B.val + (a : ℂ) • A.val) = a • A.val + b • B.val
  rw [hb', add_comm]
  ext i j
  simp [Complex.real_smul, Matrix.smul_apply]

theorem gardCone (h : coneModel ι) :
    hyperbolicOpenCone h =
      connectedComponentIn {A : matrixModel ι | 0 < (coordinateEval A.val h.polynomial).re} h.direction ∧
    IsOpen (hyperbolicOpenCone h) ∧ IsConnected (hyperbolicOpenCone h) ∧
    Convex ℝ (Subtype.val '' hyperbolicOpenCone h : Set (Matrix ι ι ℂ)) ∧
    (∀ A ∈ frontier (hyperbolicOpenCone h), coordinateEval A.val h.polynomial = 0) ∧
    hyperbolicClosedCone h = gardNonnegativeRootCone h ∧
    ∀ E : matrixModel ι, ∀ hE : E ∈ hyperbolicOpenCone h,
      E ∈ HyperbolicDirections h ∧ hyperbolicOpenCone (gardReorient h E hE) = hyperbolicOpenCone h :=
  ⟨gardOpen_eq_positiveComponent h, gardOpen_isOpen h, gardOpen_isConnected h, gardOpen_convex h,
   gardBoundary_zero h, gardClosedCone_eq_nonnegative h, fun E hE =>
    ⟨gardInteriorDirection h E hE, gardReorient_same h E hE⟩⟩

end
end AnisotropicBarriers
