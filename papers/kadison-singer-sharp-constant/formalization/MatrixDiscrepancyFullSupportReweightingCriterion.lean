import MatrixDiscrepancyProductLawExpectedCharacteristicPolynomial
import MatrixDiscrepancyRealRootednessAtEveryBackground
import MatrixDiscrepancyHermitianAffinePlaneSupport
import Mathlib.Analysis.SpecialFunctions.Pow.Real

open Matrix
open scoped BigOperators
namespace AnisotropicBarriers
noncomputable section
variable {ι : Type*} [Fintype ι] [DecidableEq ι]

/-- Real-rootedness of the genuine centered characteristic polynomial for
every reweighting of the original support and every Hermitian background. -/
def planeAllReweightsRealRooted (L : planeLaw ι) : Prop :=
  ∀ (q : finiteLaw ↥L.law.weights.support) (A : matrixModel ι),
    ∃ p : Polynomial ℝ, p.Monic ∧ p.natDegree = Fintype.card ι ∧ p.Splits ∧
      p.map Complex.ofRealHom = independentCharpoly (fun _ : Unit => planeReweight L q) A.val

/-- Sign condition (7) is preserved under every support reweighting and forces
the actual expected centered characteristic polynomial to have only real roots. -/
theorem reweightCriterion_forward (L : planeLaw ι) (h : planeCondition L) :
    planeAllReweightsRealRooted L := by
  intro q A
  let R := planeReweight L q
  let F : Unit → planeLaw ι := fun _ => R
  have hc : planeCondition R := planeCondition_reweight L h q
  have hw : ∀ i : Unit, 0 ≤ planeVarianceValue (F i) := by
    intro i
    exact (planeVariance R hc).1
  obtain ⟨p,hm,hd,hs,he,_⟩ := pairedRealRoot A (fun i => lawPlaneAxis (F i) 0)
    (fun i => lawPlaneAxis (F i) 1) (fun i => planeVarianceValue (F i)) hw
  exact ⟨p,hm,hd,hs,he.trans (expectedPolynomial F A.val).1.symm⟩


/-- An ambient power of the variable does not cancel the nonreal roots of a
strictly positive quadratic factor. -/
theorem reweight_nonreal_factor (n : ℕ) (c : ℝ) (hc : 0 < c) :
    ¬ ∃ p : Polynomial ℝ, p.Monic ∧ p.Splits ∧
      p.map Complex.ofRealHom = (Polynomial.X : Polynomial ℂ)^n *
        (Polynomial.X^2 + Polynomial.C (c : ℂ)) := by
  rintro ⟨p,hm,hs,he⟩
  let z : ℂ := Complex.I * (Real.sqrt c : ℂ)
  have hroot : (p.map Complex.ofRealHom).IsRoot z := by
    rw [he]
    change ((Polynomial.X : Polynomial ℂ)^n *
      (Polynomial.X^2 + Polynomial.C (c : ℂ))).eval z = 0
    rw [Polynomial.eval_mul]
    have hquad : (Polynomial.X^2 + Polynomial.C (c : ℂ)).eval z = 0 := by
      simp only [Polynomial.eval_add, Polynomial.eval_pow, Polynomial.eval_X, Polynomial.eval_C]
      dsimp [z]
      have hsqrt : (Real.sqrt c : ℂ)^2 = (c : ℂ) := by
        rw [← Complex.ofReal_pow, Real.sq_sqrt hc.le]
      rw [mul_pow, Complex.I_sq, hsqrt]
      ring
    rw [hquad, mul_zero]
  have hmem : z ∈ (p.map Complex.ofRealHom).roots :=
    (Polynomial.mem_roots (Polynomial.map_ne_zero hm.ne_zero)).mpr hroot
  rw [hs.roots_map_of_injective (i := Complex.ofRealHom) Complex.ofReal_injective] at hmem
  obtain ⟨r,hr,heq⟩ := Multiset.mem_map.mp hmem
  have hi := congrArg Complex.im heq
  have hsq : 0 < Real.sqrt c := Real.sqrt_pos.2 hc
  simp [z, Complex.mul_im] at hi
  linarith


/-- The exact equal-weight reweighting of any two original support points. -/
def planePairReweight (L : planeLaw ι) (Y Z : ↥L.law.weights.support) :
    finiteLaw ↥L.law.weights.support :=
  Convexity.StdSimplex.duple Y Z (s := 1/2) (t := 1/2)
    (by norm_num) (by norm_num) (by norm_num)

/-- After mapping back, no normalization changes or extra atoms are introduced. -/
theorem planePairReweight_law (L : planeLaw ι) (Y Z : ↥L.law.weights.support) :
    (planeReweight L (planePairReweight L Y Z)).law =
      Convexity.StdSimplex.duple Y.val Z.val (s := 1/2) (t := 1/2)
        (by norm_num) (by norm_num) (by norm_num) := by
  simp [planeReweight, finiteLawReweight, planePairReweight]

/-- For a singleton label set the independent law reduces to its unique marginal. -/
theorem reweightUnitCharpoly (L : planeLaw ι) :
    independentCharpoly (fun _ : Unit => L) 0 =
      finiteLawExpect L.law (fun Y => (planeCentered L Y).charpoly) := by
  classical
  unfold independentCharpoly planeIndependentLaw finiteLawExpect finiteLawSupport
  simp only [finiteLawProduct_support, finiteLawProduct_weights, Fintype.prod_unique,
    Fintype.sum_unique, sub_zero]
  apply Finset.sum_equiv (Equiv.funUnique Unit (matrixModel ι))
  · intro y
    simp [Fintype.mem_piFinset, Equiv.funUnique, Equiv.piUnique]
    exact ⟨fun h => h (), fun h i => by cases i; exact h⟩
  · intro _ _
    rfl

/-- The fair reweighting gives the arithmetic mean even if its labels coincide. -/
theorem reweightFairExpect {V : Type*} [AddCommMonoid V] [Module ℝ V]
    (L : planeLaw ι) (Y Z : ↥L.law.weights.support) (f : matrixModel ι → V) :
    finiteLawExpect (planeReweight L (planePairReweight L Y Z)).law f =
      (1/2 : ℝ) • f Y.val + (1/2 : ℝ) • f Z.val := by
  classical
  rw [planePairReweight_law]
  change (Finsupp.single Y.val (1/2 : ℝ) + Finsupp.single Z.val (1/2 : ℝ)).sum
    (fun b w => w • f b) = _
  rw [Finsupp.sum_add_index' (h := fun b w => w • f b) (fun _ => zero_smul _ _)
    (fun b x y => add_smul x y (f b))]
  simp [Finsupp.sum_single_index]

/-- The ambient characteristic polynomial of any scalar multiple of a supported
difference has precisely the expected extra factor from the complementary dimensions. -/
theorem reweightDifferenceCharpoly (L : planeLaw ι) (hd : L.dimension = 2)
    (Y Z : ↥L.law.weights.support) (a : ℂ) :
    let Δ := Y.val.val - Z.val.val
    let D := planeRestrict L Δ
    (a • Δ).charpoly = Polynomial.X ^ (Fintype.card ι - 2) *
      (Polynomial.X ^ 2 - Polynomial.C (a * D.trace) * Polynomial.X +
        Polynomial.C (a^2 * D.det)) := by
  let Δ := Y.val.val - Z.val.val
  let D := planeRestrict L Δ
  have hc : Fintype.card (Fin L.dimension) = 2 := by simp [hd]
  have hle : Fintype.card (Fin L.dimension) ≤ Fintype.card ι := by
    have h := (Matrix.rank_mul_le_left L.frameᴴ L.frame).trans L.frameᴴ.rank_le_card_width
    simpa only [L.frame_orthonormal, Matrix.rank_one] using h
  have hrec : L.frame * D * L.frameᴴ = Δ :=
    planeDifference_reconstruct L Y.val Z.val Y.property Z.property
  have ha : a • Δ = (L.frame * (a • D)) * L.frameᴴ := by
    rw [Matrix.mul_smul, Matrix.smul_mul, hrec]
  change (a • Δ).charpoly = _
  rw [ha, Matrix.charpoly_mul_comm_of_le _ _ hle, ← Matrix.mul_assoc, L.frame_orthonormal,
    Matrix.one_mul, Matrix.charpoly_of_card_eq_two _ hc, Matrix.trace_smul, Matrix.det_smul, hc]
  rfl

/-- Exact two-point polynomial at zero background, for all pairs including equal
points. The sign of the determinant is unrestricted. -/
theorem reweightPairCharpoly (L : planeLaw ι) (hd : L.dimension = 2)
    (Y Z : ↥L.law.weights.support) :
    independentCharpoly (fun _ : Unit => planeReweight L (planePairReweight L Y Z)) 0 =
      Polynomial.X ^ (Fintype.card ι - 2) * (Polynomial.X ^ 2 +
        Polynomial.C ((planeRestrict L (Y.val.val - Z.val.val)).det / 4)) := by
  let R := planeReweight L (planePairReweight L Y Z)
  let Δ := Y.val.val - Z.val.val
  have hm : planeMean R = (1/2 : ℝ) • Y.val.val + (1/2 : ℝ) • Z.val.val :=
    reweightFairExpect L Y Z (fun T => T.val)
  have hy : planeCentered R Y.val = (1/2 : ℂ) • Δ := by
    rw [planeCentered, hm]
    ext i j
    simp [Δ, Matrix.smul_apply, Complex.real_smul]
    ring
  have hz : planeCentered R Z.val = (-(1/2) : ℂ) • Δ := by
    rw [planeCentered, hm]
    ext i j
    simp [Δ, Matrix.smul_apply, Complex.real_smul]
    ring
  change independentCharpoly (fun _ : Unit => R) 0 = _
  rw [reweightUnitCharpoly, reweightFairExpect L Y Z, hy, hz,
    reweightDifferenceCharpoly L hd Y Z, reweightDifferenceCharpoly L hd Y Z]
  apply Polynomial.funext
  intro t
  simp only [Polynomial.eval_add, Polynomial.eval_smul, Polynomial.eval_mul, Polynomial.eval_pow,
    Polynomial.eval_X, Polynomial.eval_C, Polynomial.eval_sub, Complex.real_smul]
  push_cast
  ring

/-- The full criterion on the support simplex, including its boundary. -/
theorem reweightCriterion (L : planeLaw ι) : planeCondition L ↔ planeAllReweightsRealRooted L := by
  refine ⟨reweightCriterion_forward L, ?_⟩
  intro hall hd Y hY Z hZ
  by_contra! hpos
  let d := (planeRestrict L (Y.val - Z.val)).det
  have hdpos : 0 < d.re := hpos
  have him : d.im = 0 := Complex.conj_eq_iff_im.mp
    (planeRestrict_det_real L (⟨Y.val-Z.val, Y.property.sub Z.property⟩ : matrixModel ι))
  have hre : (d.re : ℂ) = d := by
    apply Complex.ext <;> simp [him]
  have hc : ((d.re / 4 : ℝ) : ℂ) = d/4 := by push_cast; rw [hre]
  obtain ⟨p,hm,_,hs,hp⟩ := hall (planePairReweight L ⟨Y,hY⟩ ⟨Z,hZ⟩)
    (⟨0, Matrix.isHermitian_zero⟩ : matrixModel ι)
  apply reweight_nonreal_factor (Fintype.card ι-2) (d.re/4) (by positivity)
  refine ⟨p, hm, hs, ?_⟩
  rw [hp, reweightPairCharpoly L hd ⟨Y,hY⟩ ⟨Z,hZ⟩, hc]

/-- Good and bad full-dimensional laws both occur. The good law has two distinct
atoms, and the bad law is the fair law on zero and the identity. -/
theorem reweightCriterion_witness :
    (∃ L : planeLaw (Fin 2), L.dimension = 2 ∧ planeAllReweightsRealRooted L) ∧
    (∃ L : planeLaw (Fin 2), L.dimension = 2 ∧ ¬ planeAllReweightsRealRooted L) := by
  classical
  constructor
  · obtain ⟨L, _, _, hd, hgood, _⟩ := planeDetTwo_offDiagonal_witness
    exact ⟨L, hd, (reweightCriterion L).mp hgood⟩
  · let Y : matrixModel (Fin 2) := ⟨0, Matrix.isHermitian_zero⟩
    let Z : matrixModel (Fin 2) := ⟨1, Matrix.isHermitian_one⟩
    have hne : Y ≠ Z := fun h => zero_ne_one (congrArg Subtype.val h)
    let p : finiteLaw (matrixModel (Fin 2)) := Convexity.StdSimplex.duple Y Z
      (by norm_num : (0 : ℝ) ≤ 1/2) (by norm_num : (0 : ℝ) ≤ 1/2) (by norm_num)
    have hs : finiteLawSupport p = {Y, Z} :=
      finiteLawDuple_support hne (by norm_num) (by norm_num) (by norm_num)
    let L : planeLaw (Fin 2) :=
      { law := p
        dimension := 2
        dimension_le_two := by decide
        frame := 1
        frame_orthonormal := by simp
        affine_support := by intros; simp }
    refine ⟨L, rfl, fun hall => ?_⟩
    have hbad := (reweightCriterion L).mpr hall rfl Z (by simp [L, hs]) Y (by simp [L, hs])
    norm_num [planeRestrict, L, Y, Z] at hbad

end
end AnisotropicBarriers
