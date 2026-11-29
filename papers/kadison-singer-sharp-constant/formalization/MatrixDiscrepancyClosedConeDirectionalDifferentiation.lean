import MatrixDiscrepancyGardingConeGeometry
import MatrixDiscrepancyDeterminantIsHyperbolic
import MatrixDiscrepancyContinuityOfLargestRealRoot
import MatrixDiscrepancyInteriorDirectionDerivativePreservesHyperbolicity
import Mathlib.Algebra.MvPolynomial.Funext

open Polynomial Filter
open scoped Topology BigOperators
open scoped ComplexOrder
namespace AnisotropicBarriers
noncomputable section
variable {ι : Type*} [Fintype ι]

/-- Adding any positive multiple of the original interior direction sends an
actual closed-cone direction into the open cone. -/
theorem gardClosed_perturb (h : coneModel ι) (V : matrixModel ι)
    (hV : V ∈ hyperbolicClosedCone h) (ε : ℝ) (hε : 0 < ε) :
    strictLinePoint V h.direction ε ∈ hyperbolicOpenCone h := by
  rw [gardOpen_translate_iff]
  intro r hr
  have hv := (gardClosedCone_eq_nonnegative h ▸ hV) r hr
  linarith

/-- Derivative in a closed-cone direction is nonnegative at every interior point. -/
theorem gardClosedDerivative_nonneg (h : coneModel ι) (hd : 0 < h.degree)
    (V A : matrixModel ι) (hV : V ∈ hyperbolicClosedCone h)
    (hA : A ∈ hyperbolicOpenCone h) :
    0 ≤ (coordinateEval A.val (directional V.val h.polynomial)).re := by
  have he : 0 < (coordinateEval A.val (directional h.direction.val h.polynomial)).re :=
    interiorDerivative_positive h hd h.direction A (gardDirection_mem h) hA
  by_contra hn
  have hn' : (coordinateEval A.val (directional V.val h.polynomial)).re < 0 := lt_of_not_ge hn
  let ε : ℝ := -((coordinateEval A.val (directional V.val h.polynomial)).re) /
    (2 * (coordinateEval A.val (directional h.direction.val h.polynomial)).re)
  have hε : 0 < ε := by
    dsimp [ε]
    exact div_pos (neg_pos.mpr hn') (mul_pos (by norm_num) he)
  have hp := interiorDerivative_positive h hd (strictLinePoint V h.direction ε) A
    (gardClosed_perturb h V hV ε hε) hA
  have heval : (coordinateEval A.val
      (directional (strictLinePoint V h.direction ε).val h.polynomial)).re =
      (coordinateEval A.val (directional V.val h.polynomial)).re +
        ε * (coordinateEval A.val (directional h.direction.val h.polynomial)).re := by
    change (coordinateEval A.val (directional (V.val + (ε : ℂ) • h.direction.val) h.polynomial)).re = _
    rw [directional_add_direction, directional_smul_direction, map_add, map_mul]
    simp [coordinateEval]
  rw [heval] at hp
  dsimp [ε] at hp
  have hm : (2 * (coordinateEval A.val (directional h.direction.val h.polynomial)).re) ≠ 0 := by positivity
  have h := (div_mul_cancel₀
    (-((coordinateEval A.val (directional V.val h.polynomial)).re)) hm)
  nlinarith

private theorem gardProduct_lower (s : Multiset ℝ) (t : ℝ) (ht : 0 ≤ t)
    (hs : ∀ r ∈ s, r ≤ 0) : t ^ s.card ≤ (s.map (t - ·)).prod := by
  induction s using Multiset.induction with
  | empty => simp
  | cons r s ih =>
    rw [Multiset.card_cons, pow_succ', Multiset.map_cons, Multiset.prod_cons]
    exact mul_le_mul (by linarith [hs r (Multiset.mem_cons_self _ _)])
      (ih (fun a ha => hs a (Multiset.mem_cons_of_mem ha))) (pow_nonneg ht _)
      (by linarith [hs r (Multiset.mem_cons_self _ _)])

private theorem gardRay_lower (k : coneModel ι) (X : matrixModel ι)
    (hX : X ∈ hyperbolicOpenCone k) (t : ℝ) (ht : 0 ≤ t) :
    t ^ k.degree * (coordinateEval k.direction.val k.polynomial).re ≤
      (coordinateEval (strictLinePoint X k.direction t).val k.polynomial).re := by
  let p := realCoordinateLine k.polynomial X k.direction
  have hroot (r : ℝ) (hr : r ∈ p.roots) : r ≤ 0 := ((mem_hyperbolicOpenCone_iff k X).1 hX r hr).le
  have hbound := gardProduct_lower p.roots t ht hroot
  have hc : p.roots.card = k.degree := (k.line_splits X).natDegree_eq_card_roots.symm.trans (nuijLineDegree k X).1
  have he : p.eval t = (coordinateEval (strictLinePoint X k.direction t).val k.polynomial).re :=
    congrArg Complex.re (strictLine_eval k X k.direction t)
  rw [hc] at hbound
  rw [← he, (k.line_splits X).eval_eq_prod_roots, (nuijLineDegree k X).2, mul_comm (t ^ k.degree)]
  exact mul_le_mul_of_nonneg_left hbound k.direction_positive.le

private theorem gardPerturb_eval (h : coneModel ι) (A V : matrixModel ι) (t : ℝ) :
    (coordinateEval A.val (directional (strictLinePoint V h.direction t).val h.polynomial)).re =
      (coordinateEval A.val (directional V.val h.polynomial)).re +
        t * (coordinateEval A.val (directional h.direction.val h.polynomial)).re := by
  change (coordinateEval A.val (directional (V.val + (t : ℂ) • h.direction.val) h.polynomial)).re = _
  rw [directional_add_direction, directional_smul_direction, map_add, map_mul]
  simp [coordinateEval]

private theorem gardPerturb_eval_limit (h : coneModel ι) (A V : matrixModel ι) :
    Tendsto (fun t : ℝ => (coordinateEval A.val
      (directional (strictLinePoint V h.direction t).val h.polynomial)).re) (𝓝[>] 0)
      (𝓝 (coordinateEval A.val (directional V.val h.polynomial)).re) := by
  simp only [gardPerturb_eval]
  have hc : Continuous (fun t : ℝ => (coordinateEval A.val (directional V.val h.polynomial)).re +
      t * (coordinateEval A.val (directional h.direction.val h.polynomial)).re) := by fun_prop
  simpa using (hc.tendsto 0).mono_left nhdsWithin_le_nhds

/-- A zero of the limit derivative at an interior point forces it to vanish
throughout the cone. A short segment along B stays inside the common cone of
all approximants, giving one comparison constant independent of the perturbation. -/
private theorem gardClosed_zero_propagates (h : coneModel ι) (hd : 0 < h.degree)
    (V A : matrixModel ι) (hV : V ∈ hyperbolicClosedCone h) (hA : A ∈ hyperbolicOpenCone h)
    (hzero : (coordinateEval A.val (directional V.val h.polynomial)).re = 0)
    (B : matrixModel ι) (hB : B ∈ hyperbolicOpenCone h) :
    (coordinateEval B.val (directional V.val h.polynomial)).re = 0 := by
  have at0 : strictLinePoint A B 0 = A := by apply Subtype.ext; simp [strictLinePoint]
  have hn : ∀ᶠ s : ℝ in 𝓝 0, strictLinePoint A B s ∈ hyperbolicOpenCone h :=
    (gardLinePoint_continuous A B).continuousAt ((gardOpen_isOpen h).mem_nhds (by rw [at0]; exact hA))
  have hn' := hn.filter_mono (nhdsWithin_le_nhds : 𝓝[<] (0:ℝ) ≤ _)
  obtain ⟨s, hX, hs⟩ := (hn'.and (self_mem_nhdsWithin :
    ∀ᶠ s : ℝ in 𝓝[<] 0, s ∈ Set.Iio 0)).exists
  have hδ : 0 < -s := neg_pos.mpr hs
  let X := strictLinePoint A B s
  have hx : strictLinePoint X B (-s) = A := by
    apply Subtype.ext
    change (A.val + (s:ℂ) • B.val) + ((-s:ℝ):ℂ) • B.val = A.val
    simp [add_assoc]
  have hcompare : ∀ᶠ ε : ℝ in 𝓝[>] 0,
      (-s) ^ (h.degree-1) * (coordinateEval B.val (directional (strictLinePoint V h.direction ε).val h.polynomial)).re ≤
      (coordinateEval A.val (directional (strictLinePoint V h.direction ε).val h.polynomial)).re := by
    filter_upwards [self_mem_nhdsWithin] with ε hε
    have hve := gardClosed_perturb h V hV ε hε
    obtain ⟨_, k, heq, hdeg, _, hsub, _, _⟩ := interiorDerivativeHyperbolic h hd _ hve
    let k' := gardReorient k B (hsub hB)
    have hX' : X ∈ hyperbolicOpenCone k' := by
      change X ∈ hyperbolicOpenCone (gardReorient k B (hsub hB))
      rw [gardReorient_same]
      exact hsub hX
    have hh := gardRay_lower k' X hX' (-s) hδ.le
    change (-s) ^ k.degree * (coordinateEval B.val k.polynomial).re ≤
      (coordinateEval (strictLinePoint X B (-s)).val k.polynomial).re at hh
    simpa only [hx, heq, hdeg] using hh
  have hh := le_of_tendsto_of_tendsto
    (tendsto_const_nhds.mul (gardPerturb_eval_limit h B V)) (gardPerturb_eval_limit h A V) hcompare
  rw [hzero] at hh
  refine le_antisymm ?_ (gardClosedDerivative_nonneg h hd V B hV hB)
  by_contra! hb
  exact (not_lt_of_ge hh) (mul_pos (pow_pos hδ _) hb)

private theorem gardHermitianLine_zero (p : CoordinatePolynomial ι) (U E : matrixModel ι)
    (near : ∀ᶠ t : ℝ in 𝓝 0, coordinateEval (strictLinePoint U E t).val p = 0) :
    coordinateLine U.val E.val p = 0 := by
  let T := {t : ℝ | coordinateEval (strictLinePoint U E t).val p = 0}
  have hInf : T.Infinite := infinite_of_mem_nhds (0 : ℝ) near
  apply Polynomial.eq_zero_of_infinite_isRoot
  apply (hInf.image Complex.ofReal_injective.injOn).mono
  rintro _ ⟨t,ht,rfl⟩
  change (coordinateLine U.val E.val p).eval (t : ℂ) = 0
  rw [coordinateLine_eval]
  exact ht

/-- A coordinate polynomial vanishing on the Hermitian open cone is zero in
the polynomial ring on all independent complex matrix coordinates. -/
private theorem gardPolynomial_zero_on_cone (h : coneModel ι) (p : CoordinatePolynomial ι)
    (hp : ∀ A ∈ hyperbolicOpenCone h, coordinateEval A.val p = 0) : p = 0 := by
  have hHerm (B : matrixModel ι) : coordinateEval B.val p = 0 := by
    let D : matrixModel ι := ⟨B.val - h.direction.val, B.property.sub h.direction.property⟩
    have at0 : strictLinePoint h.direction D 0 = h.direction := by
      apply Subtype.ext; simp [strictLinePoint]
    have near : ∀ᶠ t : ℝ in 𝓝 0, strictLinePoint h.direction D t ∈ hyperbolicOpenCone h :=
      (gardLinePoint_continuous h.direction D).continuousAt
        ((gardOpen_isOpen h).mem_nhds (by rw [at0]; exact gardDirection_mem h))
    have hline := gardHermitianLine_zero p h.direction D (near.mono fun t ht => hp _ ht)
    have hz := congrArg (fun f : ℂ[X] => f.eval 1) hline
    simpa [coordinateLine_eval, D] using hz
  apply MvPolynomial.funext
  intro x
  let M : Matrix ι ι ℂ := fun i j => x (i,j)
  let U : matrixModel ι := ⟨realPart M, Matrix.isHermitian_iff_isSelfAdjoint.mpr (realPart M).property⟩
  let E : matrixModel ι := ⟨imaginaryPart M, Matrix.isHermitian_iff_isSelfAdjoint.mpr (imaginaryPart M).property⟩
  have hline := gardHermitianLine_zero p U E (Eventually.of_forall fun t => hHerm _)
  have hz := congrArg (fun f : ℂ[X] => f.eval Complex.I) hline
  have he : U.val + Complex.I • E.val = M := realPart_add_I_smul_imaginaryPart M
  change coordinateEval M p = _
  simpa [coordinateLine_eval, he] using hz

theorem gardClosedDerivative_pos (h : coneModel ι) (hd : 0 < h.degree)
    (V : matrixModel ι) (hV : V ∈ hyperbolicClosedCone h) (hp : directional V.val h.polynomial ≠ 0)
    (A : matrixModel ι) (hA : A ∈ hyperbolicOpenCone h) :
    0 < (coordinateEval A.val (directional V.val h.polynomial)).re := by
  apply lt_of_le_of_ne (gardClosedDerivative_nonneg h hd V A hV hA)
  intro hz
  apply hp
  apply gardPolynomial_zero_on_cone h
  intro B hB
  apply Complex.ext
  · simpa using gardClosed_zero_propagates h hd V A hV hA hz.symm B hB
  · simpa using Complex.conj_eq_iff_im.mp (interiorDerivative_real h V B)


private theorem gardCone_degree_zero (k : coneModel ι) (hd : k.degree = 0) :
    ∃ c : ℝ, 0 < c ∧ k.polynomial = MvPolynomial.C (c : ℂ) ∧ hyperbolicOpenCone k = Set.univ := by
  have hh : k.polynomial.IsHomogeneous 0 := hd ▸ k.homogeneous
  let z := k.polynomial.coeff 0
  have hc : k.polynomial = MvPolynomial.C z :=
    MvPolynomial.totalDegree_eq_zero_iff_eq_C.mp (Nat.eq_zero_of_le_zero hh.totalDegree_le)
  have he : coordinateEval k.direction.val k.polynomial = z := by
    calc
      _ = coordinateEval k.direction.val (MvPolynomial.C z) := congrArg (coordinateEval k.direction.val) hc
      _ = z := by simp [coordinateEval]
  have him : z.im = 0 := Complex.conj_eq_iff_im.mp (he ▸ k.realRestriction k.direction)
  have hz : (z.re : ℂ) = z := by apply Complex.ext <;> simp [him]
  exact ⟨z.re, he ▸ k.direction_positive, hc.trans (congrArg MvPolynomial.C hz.symm), gardOpen_zero_degree k hd⟩

private theorem gardDegree_of_nonzero (h : coneModel ι) (V : matrixModel ι)
    (hp : directional V.val h.polynomial ≠ 0) : 0 < h.degree := by
  by_contra! hn
  obtain ⟨c, _, he, _⟩ := gardCone_degree_zero h (Nat.eq_zero_of_le_zero hn)
  exact hp (by rw [he, directional_C])

private theorem gardDerivative_hom (h : coneModel ι) (hd : 0 < h.degree) (V : matrixModel ι) :
    (directional V.val h.polynomial).IsHomogeneous (h.degree-1) := by
  apply interiorDerivative_homogeneous
  simpa only [Nat.sub_add_cancel hd] using h.homogeneous


/-- A derivative vanishing in the polynomial ring makes every complex line
parallel to V constant, including lines with a complex matrix as base point. -/
private theorem gard_translation_invariant (h : coneModel ι) (V : matrixModel ι)
    (hp : directional V.val h.polynomial = 0) (X : Matrix ι ι ℂ) (s : ℂ) :
    coordinateEval (X + s • V.val) h.polynomial = coordinateEval X h.polynomial := by
  let p := coordinateLine X V.val h.polynomial
  have hd : p.derivative = 0 := by
    change (coordinateLine X V.val h.polynomial).derivative = 0
    rw [← coordinateLine_directional, hp, map_zero]
  have hc := congrArg (fun f : ℂ[X] => f.eval s) (Polynomial.eq_C_of_derivative_eq_zero hd)
  simpa [p, coordinateLine_eval, coordinateLine_coeff_zero] using hc

/-- Among the directions in the closed cone, the derivative vanishes precisely
on its lineality space, where both V and -V are in the closed cone. -/
theorem gardClosedDerivative_zero_iff (h : coneModel ι) (V : matrixModel ι)
    (hV : V ∈ hyperbolicClosedCone h) :
    directional V.val h.polynomial = 0 ↔
      (⟨-V.val, V.property.neg⟩ : matrixModel ι) ∈ hyperbolicClosedCone h := by
  let N : matrixModel ι := ⟨-V.val,V.property.neg⟩
  constructor
  · intro hp
    rw [gardClosedCone_eq_nonnegative]
    intro r hr
    have hz : coordinateEval (strictLinePoint N h.direction r).val h.polynomial = 0 := by
      rw [← strictLine_eval h N h.direction r]
      exact_mod_cast (show (realCoordinateLine h.polynomial N h.direction).eval r = 0 from hr)
    have he := gard_translation_invariant h V hp ((r : ℂ) • h.direction.val) (-1)
    have he' : coordinateEval ((r : ℂ) • h.direction.val) h.polynomial = 0 := by
      rw [← he]
      simpa [N, strictLinePoint, add_comm] using hz
    rw [strictEval_smul h.homogeneous] at he'
    have he0 : coordinateEval h.direction.val h.polynomial ≠ 0 := by
      intro h0
      have hpos := h.direction_positive
      rw [h0] at hpos
      exact lt_irrefl _ hpos
    have hpow := (mul_eq_zero.mp he').resolve_right he0
    by_contra! hrpos
    exact (pow_ne_zero _ (Complex.ofReal_ne_zero.mpr hrpos.ne')) hpow
  · intro hvneg
    by_contra hp
    have hd := gardDegree_of_nonzero h V hp
    have hpos := gardClosedDerivative_pos h hd V hV hp h.direction (gardDirection_mem h)
    have hn := gardClosedDerivative_nonneg h hd N h.direction hvneg (gardDirection_mem h)
    change 0 ≤ (coordinateEval h.direction.val (directional (-V.val) h.polynomial)).re at hn
    rw [show -V.val = (-1 : ℂ) • V.val by simp, directional_smul_direction, map_mul] at hn
    simp [coordinateEval] at hn hpos
    linarith


/-- At a zero interior evaluation, every generalized root of V relative to A
is zero, and the opposite direction is in the original closed cone. -/
theorem gardClosedDerivative_zeroAt (h : coneModel ι) (V A : matrixModel ι)
    (hV : V ∈ hyperbolicClosedCone h) (hA : A ∈ hyperbolicOpenCone h)
    (hz : (coordinateEval A.val (directional V.val h.polynomial)).re = 0) :
    directional V.val h.polynomial = 0 ∧
    (⟨-V.val, V.property.neg⟩ : matrixModel ι) ∈ hyperbolicClosedCone h ∧
    ∀ r ∈ generalizedRoots (gardReorient h A hA) V, r = 0 := by
  have hp : directional V.val h.polynomial = 0 := by
    by_contra hn
    exact (gardClosedDerivative_pos h (gardDegree_of_nonzero h V hn) V hV hn A hA).ne' hz
  refine ⟨hp, (gardClosedDerivative_zero_iff h V hV).1 hp, ?_⟩
  intro r hr
  obtain ⟨t,ht,rfl⟩ := Multiset.mem_map.mp hr
  have ht0 := (Polynomial.mem_roots (gardLine_ne_zero (gardReorient h A hA) V)).mp ht
  have hx : coordinateEval (strictLinePoint V A t).val h.polynomial = 0 := by
    rw [← strictLine_eval h V A t]
    exact_mod_cast (show (realCoordinateLine h.polynomial V A).eval t = 0 from ht0)
  have hc := gard_translation_invariant h V hp ((t:ℂ) • A.val) 1
  have he : coordinateEval ((t:ℂ) • A.val) h.polynomial = 0 := by
    rw [← hc]
    simpa [strictLinePoint, add_comm] using hx
  rw [strictEval_smul h.homogeneous] at he
  have hA0 : coordinateEval A.val h.polynomial ≠ 0 := by
    intro hh
    have pos := gardOpen_positive h A hA
    rw [hh] at pos
    exact lt_irrefl _ pos
  have hpow := (mul_eq_zero.mp he).resolve_right hA0
  have ht' : t = 0 := by
    by_contra hn
    exact (pow_ne_zero _ (Complex.ofReal_ne_zero.mpr hn)) hpow
  simp [ht']

/-- Splitting in the original base direction passes through coefficientwise limits
of the interior perturbations, including a possible drop in degree. -/
private theorem gardClosedDerivative_splits (h : coneModel ι) (hd : 0 < h.degree)
    (V : matrixModel ι) (hV : V ∈ hyperbolicClosedCone h) (A : matrixModel ι) :
    (realCoordinateLine (directional V.val h.polynomial) A h.direction).Splits := by
  let ε (n : ℕ) : ℝ := 1 / ((n : ℝ) + 1)
  let W (n : ℕ) := strictLinePoint V h.direction (ε n)
  let P (n : ℕ) := directional (W n).val h.polynomial
  let q := directional V.val h.polynomial
  have hε : Tendsto (fun n => (ε n : ℂ)) atTop (𝓝 0) := by
    simpa [ε, Function.comp_def] using
      (Complex.continuous_ofReal.tendsto (0:ℝ)).comp
        (tendsto_one_div_add_atTop_nhds_zero_nat (𝕜 := ℝ))
  have hcoeff (m : (ι × ι) →₀ ℕ) : Tendsto (fun n => (P n).coeff m) atTop (𝓝 (q.coeff m)) := by
    have heq (n : ℕ) : (P n).coeff m = q.coeff m + (ε n : ℂ) *
        (directional h.direction.val h.polynomial).coeff m := by
      simp only [P, q, W, strictLinePoint, directional_add_direction, directional_smul_direction,
        AddMonoidAlgebra.coeff_add, Finsupp.add_apply, MvPolynomial.coeff_C_mul]
    simp only [heq]
    simpa using (tendsto_const_nhds (x := q.coeff m)).add
      (hε.mul_const ((directional h.direction.val h.polynomial).coeff m))
  have hs (n : ℕ) :
      (realCoordinateLine (P n) A h.direction).natDegree ≤ h.degree - 1 ∧
      (realCoordinateLine (P n) A h.direction).Splits := by
    have hn : W n ∈ hyperbolicOpenCone h := gardClosed_perturb h V hV (ε n) (by dsimp [ε]; positivity)
    obtain ⟨_, k, hpoly, hdeg, _, _, hdirs, _⟩ := interiorDerivativeHyperbolic h hd (W n) hn
    refine ⟨?_, ?_⟩
    · simpa only [P, hpoly, hdeg] using strictLine_degree_bound k A h.direction
    · simpa only [P, hpoly] using hdirs h.direction (gardDirection_mem h) A
  by_cases hz : realCoordinateLine q A h.direction = 0
  · change (realCoordinateLine q A h.direction).Splits
    rw [hz]
    exact Polynomial.Splits.zero
  · exact realRootedClosedUnderDegreeDrop (p := fun n => realCoordinateLine (P n) A h.direction)
      (fun n => (hs n).1) (fun n => (hs n).2) hz
      (gardLine_coeff_tendsto (fun n => gardDerivative_hom h hd (W n))
        (gardDerivative_hom h hd V) hcoeff A h.direction)

def gardClosedDerivativeCone (h : coneModel ι) (V : matrixModel ι)
    (hV : V ∈ hyperbolicClosedCone h) (hp : directional V.val h.polynomial ≠ 0) : coneModel ι where
  polynomial := directional V.val h.polynomial
  degree := h.degree - 1
  direction := h.direction
  realRestriction := interiorDerivative_real h V
  homogeneous := gardDerivative_hom h (gardDegree_of_nonzero h V hp) V
  direction_positive := gardClosedDerivative_pos h (gardDegree_of_nonzero h V hp) V hV hp _ (gardDirection_mem h)
  line_splits := gardClosedDerivative_splits h (gardDegree_of_nonzero h V hp) V hV

theorem gardDerivative_step (h : coneModel ι) (V : matrixModel ι)
    (hV : V ∈ hyperbolicClosedCone h) (hp : directional V.val h.polynomial ≠ 0) :
    let k := gardClosedDerivativeCone h V hV hp
    hyperbolicOpenCone h ⊆ hyperbolicOpenCone k ∧
    (∀ A ∈ hyperbolicOpenCone h, 0 < (coordinateEval A.val (directional V.val h.polynomial)).re) ∧
    (h.degree = 1 → ∃ c : ℝ, 0 < c ∧ k.polynomial = MvPolynomial.C (c : ℂ) ∧
      hyperbolicOpenCone k = Set.univ) := by
  let k := gardClosedDerivativeCone h V hV hp
  have pos := gardClosedDerivative_pos h (gardDegree_of_nonzero h V hp) V hV hp
  refine ⟨?_,pos,fun hone => gardCone_degree_zero k (by change h.degree-1 = 0; omega)⟩
  rw [(gardCone k).1]
  exact (gardCone h).2.2.1.isPreconnected.subset_connectedComponentIn (gardDirection_mem h) pos

/-- Only the nonvanishing of the final iterated polynomial is required.
Every intermediate polynomial must then be nonzero because differentiating zero gives zero. -/
theorem gardDerivative_iterated (h : coneModel ι) (T : List (Matrix ι ι ℂ))
    (hT : ∀ H ∈ T, ∃ V : matrixModel ι, V.val = H ∧ V ∈ hyperbolicClosedCone h)
    (hn : iteratedDirectional T h.polynomial ≠ 0) :
    ∃ k : coneModel ι, k.polynomial = iteratedDirectional T h.polynomial ∧
      k.degree = h.degree - T.length ∧ k.direction = h.direction ∧
      hyperbolicOpenCone h ⊆ hyperbolicOpenCone k ∧ T.length ≤ h.degree := by
  induction T with
  | nil => exact ⟨h,rfl,by simp,rfl,Set.Subset.rfl,Nat.zero_le _⟩
  | cons H T ih =>
    have hnT : iteratedDirectional T h.polynomial ≠ 0 := by
      intro hz
      apply hn
      simp [hz, directional]
    obtain ⟨k, hpoly, hdeg, hdir, hsub, _⟩ := ih (fun X hX => hT X (List.mem_cons_of_mem _ hX)) hnT
    obtain ⟨V, he, hv⟩ := hT H (by simp)
    have hvk : V ∈ hyperbolicClosedCone k := closure_mono hsub hv
    have hnk : directional V.val k.polynomial ≠ 0 := by simpa only [he,hpoly,iteratedDirectional_cons] using hn
    refine ⟨gardClosedDerivativeCone k V hvk hnk,?_,?_,hdir,hsub.trans (gardDerivative_step k V hvk hnk).1,?_⟩
    · change directional V.val k.polynomial = _
      rw [he,hpoly,iteratedDirectional_cons]
    · change k.degree - 1 = h.degree - (H::T).length
      rw [hdeg,List.length_cons]
      omega
    · have hdpos := gardDegree_of_nonzero k V hnk
      rw [hdeg] at hdpos
      rw [List.length_cons]
      omega

/-- Closed-cone differentiation with its zero branch, and the specialization of
the finite iteration to arbitrary PSD directions of the Hermitian determinant. -/
theorem gardDerivative [DecidableEq ι] :
    (∀ (h : coneModel ι) (V : matrixModel ι), V ∈ hyperbolicClosedCone h →
      directional V.val h.polynomial = 0 ∨ ∃ k : coneModel ι,
        k.polynomial = directional V.val h.polynomial ∧ k.degree = h.degree-1 ∧
        k.direction = h.direction ∧ hyperbolicOpenCone h ⊆ hyperbolicOpenCone k ∧
        (h.degree = 1 → ∃ c : ℝ, 0 < c ∧ k.polynomial = MvPolynomial.C (c : ℂ) ∧
          hyperbolicOpenCone k = Set.univ)) ∧
    (∀ T : List (Matrix ι ι ℂ), (∀ H ∈ T, H.PosSemidef) →
      iteratedDirectional T determinantPolynomial = 0 ∨ ∃ k : coneModel ι,
        k.polynomial = iteratedDirectional T determinantPolynomial ∧
        k.degree = Fintype.card ι - T.length ∧ k.direction = determinantDirection ∧
        (∀ A : matrixModel ι, A.val.PosDef → A ∈ hyperbolicOpenCone k) ∧
        (∀ A : matrixModel ι, A.val.PosSemidef → A ∈ hyperbolicClosedCone k) ∧
        T.length ≤ Fintype.card ι ∧
        (T.length = Fintype.card ι → ∃ c : ℝ, 0 < c ∧
          k.polynomial = MvPolynomial.C (c : ℂ) ∧ hyperbolicOpenCone k = Set.univ)) := by
  constructor
  · intro h V hv
    by_cases hp : directional V.val h.polynomial = 0
    · exact Or.inl hp
    · have hh := gardDerivative_step h V hv hp
      exact Or.inr ⟨gardClosedDerivativeCone h V hv hp,rfl,rfl,rfl,hh.1,hh.2.2⟩
  · intro T hT
    by_cases hz : iteratedDirectional T determinantPolynomial = 0
    · exact Or.inl hz
    · obtain ⟨_, _, _, _, hopen, hclosed⟩ := detHyperbolic (ι := ι)
      have ht (H : Matrix ι ι ℂ) (hm : H ∈ T) : ∃ V : matrixModel ι, V.val = H ∧
          V ∈ hyperbolicClosedCone determinantCone := by
        refine ⟨⟨H,(hT H hm).isHermitian⟩, rfl, ?_⟩
        rw [hclosed]
        exact hT H hm
      obtain ⟨k,hp,hd,he,hs,hlen⟩ := gardDerivative_iterated determinantCone T ht hz
      refine Or.inr ⟨k,hp,hd,he,?_,?_,hlen,?_⟩
      · intro A ha
        exact hs (hopen.symm ▸ ha)
      · intro A ha
        exact closure_mono hs (show A ∈ hyperbolicClosedCone determinantCone by rw [hclosed]; exact ha)
      · intro hlen'
        apply gardCone_degree_zero k
        change k.degree = Fintype.card ι - T.length at hd
        omega


/-- The two coordinate rank-one projections give a singular PSD test. Repeating
the first direction kills the determinant, while applying the second yields one. -/
theorem gardDerivative_singularPSD_example :
    let T : Matrix (Fin 2) (Fin 2) ℂ := Matrix.diagonal ![1,0]
    let U : Matrix (Fin 2) (Fin 2) ℂ := Matrix.diagonal ![0,1]
    T.PosSemidef ∧ T.det = 0 ∧
    iteratedDirectional [T] determinantPolynomial = MvPolynomial.X (1,1) ∧
    iteratedDirectional [T,T] determinantPolynomial = 0 ∧
    iteratedDirectional [U,T] determinantPolynomial = 1 := by
  dsimp only
  let T : Matrix (Fin 2) (Fin 2) ℂ := Matrix.diagonal ![1,0]
  let U : Matrix (Fin 2) (Fin 2) ℂ := Matrix.diagonal ![0,1]
  have hPSD : T.PosSemidef := Matrix.PosSemidef.diagonal (by
    intro i; fin_cases i <;> norm_num)
  have hfirst : directional T (determinantPolynomial (ι := Fin 2)) = MvPolynomial.X (1,1) := by
    simp [T, directional, determinantPolynomial, Matrix.det_fin_two, Matrix.mvPolynomialX_apply,
      Fintype.sum_prod_type, Fin.sum_univ_two, MvPolynomial.pderiv_X]
  refine ⟨hPSD, by simp, hfirst, ?_, ?_⟩
  · change directional T (directional T determinantPolynomial) = 0
    rw [hfirst, directional_X]
    simp [T]
  · change directional U (directional T determinantPolynomial) = 1
    rw [hfirst, directional_X]
    simp [U]

end
end AnisotropicBarriers

