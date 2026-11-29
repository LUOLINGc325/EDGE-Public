import MatrixDiscrepancyDirectScalarEndpointAtX2
import MatrixDiscrepancyLargestRootAtAnOriginalSupportLeaf
import MatrixDiscrepancyProductLawExpectedCharacteristicPolynomial
import MatrixDiscrepancyRealRootednessAtEveryBackground
import MatrixDiscrepancyStrictRectangularBlockSchurTest
import MatrixDiscrepancyRectangularLawsSatisfyPlaneHypotheses
import MatrixDiscrepancyDilationCovarianceBlockIdentity
import MatrixDiscrepancyZeroMarginalVarianceRigidity
import MatrixDiscrepancyStrictMarginalVarianceBound


open Matrix Polynomial
open scoped BigOperators ComplexOrder MatrixOrder Matrix.Norms.L2Operator
namespace AnisotropicBarriers
noncomputable section
variable {ι κ : Type*} [Fintype ι] [DecidableEq ι] [Fintype κ]



theorem endpointStrictSupport (L : κ → planeLaw ι) (A : matrixModel ι)
    (hL : ∀ j, planeCondition (L j)) (hd : 0 < Fintype.card ι)
    (hendpoint : ∀ t : ℝ, 0 ≤ t → 0 < (coordinateEval
      (A.val + (t : ℂ) • (1 : Matrix ι ι ℂ))
      (pairPolynomial (fun j => lawPlaneAxis (L j) 0)
        (fun j => lawPlaneAxis (L j) 1) (fun j => planeVarianceValue (L j)))).re) :
    ∃ y ∈ finiteLawSupport (planeIndependentLaw L),
      (∀ j, y j ∈ finiteLawSupport (L j).law) ∧
      largestRealRoot (supportRealCharpoly (supportLeafMatrix L A y)) < 0 := by
  let p := realNodePolynomial L A hL
  have hs := realNodePolynomial_spec L A hL
  have hp : ∀ t : ℝ, 0 ≤ t → 0 < p.eval t := by
    intro t ht
    have he := congrArg (fun q : Polynomial ℂ => q.eval (t : ℂ)) hs.2.2.2.1
    rw [(expectedPolynomial L A.val).1, coordinateLine_eval] at he
    have hcast : ((p.eval t : ℝ) : ℂ) = coordinateEval
        (A.val + (t : ℂ) • (1 : Matrix ι ι ℂ))
        (pairPolynomial (fun j => lawPlaneAxis (L j) 0)
          (fun j => lawPlaneAxis (L j) 1) (fun j => planeVarianceValue (L j))) := by
      change (Polynomial.map Complex.ofRealHom p).eval (Complex.ofRealHom t) = _ at he
      rw [Polynomial.eval_map, Polynomial.eval₂_at_apply] at he
      exact he
    have hh := hendpoint t ht
    rw [← hcast] at hh
    simpa using hh
  have hneg : largestRealRoot p < 0 := by
    by_contra hn
    have hn' : 0 ≤ largestRealRoot p := le_of_not_gt hn
    have root := (largestRealRoot_spec hs.1 hs.2.2.1 (by rw [hs.2.1]; exact hd)).1
    have hpos := hp (largestRealRoot p) hn'
    change p.eval (largestRealRoot p) = 0 at root
    linarith
  obtain ⟨y, hy, hmem, hle⟩ := supportTreeDescent L A hL hd
  exact ⟨y, hy, hmem, lt_of_le_of_lt hle hneg⟩
/-- Every actual coefficient has a plane law with exactly its original pushforward,
including zero coefficients. -/
noncomputable def endpointDilationPlane {E F : Type*} [Fintype E] [Fintype F]
    [DecidableEq E] [DecidableEq F] (M : rectangleModel κ E F) (i : κ) : planeLaw (E ⊕ F) :=
  rectanglePlane M i

theorem endpointDilationPlane_spec {E F : Type*} [Fintype E] [Fintype F]
    [DecidableEq E] [DecidableEq F] (M : rectangleModel κ E F) (i : κ) :
    (endpointDilationPlane M i).law = rectangleDilationLaw M i ∧
      planeCondition (endpointDilationPlane M i) :=
  ⟨rectanglePlane_law M i, rectanglePlane_condition M i⟩

/-- The abstract support descent can be chosen from the original scalar supports,
not merely from their pushed-forward Hermitian dilation laws. -/
theorem endpointStrictOriginalSupport {E F : Type*} [Fintype E] [Fintype F]
    [DecidableEq E] [DecidableEq F] (M : rectangleModel κ E F) (A : matrixModel (E ⊕ F))
    (hd : 0 < Fintype.card (E ⊕ F))
    (hendpoint : ∀ t : ℝ, 0 ≤ t → 0 < (coordinateEval
      (A.val + (t : ℂ) • (1 : Matrix (E ⊕ F) (E ⊕ F) ℂ))
      (pairPolynomial (fun j => lawPlaneAxis (endpointDilationPlane M j) 0)
        (fun j => lawPlaneAxis (endpointDilationPlane M j) 1)
        (fun j => planeVarianceValue (endpointDilationPlane M j)))).re) :
    ∃ (x : rectangleChoices M),
      largestRealRoot (supportRealCharpoly
        (supportLeafMatrix (endpointDilationPlane M) A (fun j => rectangleDilation M j (x j).val))) < 0 := by
  classical
  have hL (j : κ) : planeCondition (endpointDilationPlane M j) := (endpointDilationPlane_spec M j).2
  obtain ⟨y, _, hy, hroot⟩ := endpointStrictSupport (endpointDilationPlane M) A hL hd hendpoint
  have hz (j : κ) : ∃ z ∈ finiteLawSupport (M.law j), rectangleDilation M j z = y j := by
    apply rectangleDilation_support_original M j (y j)
    rw [← (endpointDilationPlane_spec M j).1]
    exact hy j
  let x : rectangleChoices M := fun j => ⟨Classical.choose (hz j), (Classical.choose_spec (hz j)).1⟩
  refine ⟨x, ?_⟩
  have he : (fun j => rectangleDilation M j (x j).val) = y := by
    funext j
    exact (Classical.choose_spec (hz j)).2
  rwa [he]

/-- The selected leaf is the genuine Hermitian dilation of the original
centered rectangular sum, with the chosen background subtracted. -/
theorem endpointLeaf_dilation {E F : Type*} [Fintype E] [Fintype F]
    [DecidableEq E] [DecidableEq F] (M : rectangleModel κ E F) (A : matrixModel (E ⊕ F))
    (x : rectangleChoices M) :
    (supportLeafMatrix (endpointDilationPlane M) A
      (fun i => rectangleDilation M i (x i).val)).val =
      Matrix.fromBlocks 0 (rectangleZ M x) (rectangleZ M x)ᴴ 0 - A.val := by
  classical
  have hc (i : κ) : planeCentered (endpointDilationPlane M i) (rectangleDilation M i (x i).val) =
      RectanglePlaneCore.dilLinear M i ((x i).val - rectangleMean M i) := by
    unfold planeCentered planeMean
    rw [(endpointDilationPlane_spec M i).1, RectanglePlaneCore.mean_dilation]
    change RectanglePlaneCore.dilLinear M i (x i).val - RectanglePlaneCore.dilLinear M i (rectangleMean M i) = _
    rw [map_sub]
  change (∑ i, planeCentered _ _) - A.val = _
  congr 1
  simp only [hc]
  ext (a | a) (b | b) <;>
    simp [RectanglePlaneCore.dilLinear, rectangleDilation, rectangleZ,
      Matrix.fromBlocks, Matrix.conjTranspose_apply, map_sum, Matrix.sum_apply]

/-- A negative largest characteristic root gives strict negativity of the actual
Hermitian matrix, with no simple-spectrum assumption. -/
theorem supportNegative_posDef [Nonempty ι] (H : matrixModel ι)
    (hh : largestRealRoot (supportRealCharpoly H) < 0) : (-H.val).PosDef := by
  have hdeg : 0 < (supportRealCharpoly H).natDegree := by
    rw [(supportRealCharpoly_spec H).2.1]
    exact Fintype.card_pos
  have hroot := largestRealRoot_spec (supportRealCharpoly_spec H).1
    (supportRealCharpoly_spec H).2.2 hdeg
  have heig (i : ι) : H.property.eigenvalues i < 0 := by
    have hi : (supportRealCharpoly H).IsRoot (H.property.eigenvalues i) := by
      change (supportRealCharpoly H).eval (H.property.eigenvalues i) = 0
      simp only [supportRealCharpoly, Polynomial.eval_prod, Polynomial.eval_sub,
        Polynomial.eval_X, Polynomial.eval_C]
      apply Finset.prod_eq_zero (Finset.mem_univ i)
      simp
    exact (hroot.2 _ hi).trans_lt hh
  have hs : IsSelfAdjoint (-H.val) := H.property.neg.isSelfAdjoint
  rw [← Matrix.isStrictlyPositive_iff_posDef,
    StarOrderedRing.isStrictlyPositive_iff_spectrum_pos (R := ℝ) _ hs]
  intro x hx
  rw [← spectrum.neg_eq, Set.mem_neg] at hx
  rw [H.property.spectrum_real_eq_range_eigenvalues] at hx
  obtain ⟨i, hi⟩ := hx
  have hh := heig i
  linarith

/-- Exact strict block-to-operator-norm implication at any positive scale. -/
theorem strictScaledDilation_norm {E F : Type*} [Fintype E] [Fintype F]
    [DecidableEq E] [DecidableEq F] (Z : Matrix E F ℂ) (c : ℝ) (hc : 0 < c)
    (h : (Matrix.fromBlocks (c • (1 : Matrix E E ℂ)) (-Z) (-Zᴴ)
      (c • (1 : Matrix F F ℂ))).PosDef) : ‖Z‖ < c := by
  let Y : Matrix E F ℂ := c⁻¹ • Z
  have hn : (Matrix.fromBlocks (1 : Matrix E E ℂ) (-Y) (-Yᴴ)
      (1 : Matrix F F ℂ)).PosDef := by
    have hh := h.smul (inv_pos.mpr hc)
    have he : c⁻¹ • Matrix.fromBlocks (c • (1 : Matrix E E ℂ)) (-Z) (-Zᴴ)
        (c • (1 : Matrix F F ℂ)) = Matrix.fromBlocks 1 (-Y) (-Yᴴ) 1 := by
      ext (a | a) (b | b) <;>
        simp [Y, Matrix.fromBlocks, Matrix.conjTranspose_apply, smul_smul, ne_of_gt hc]
    rwa [he] at hh
  have hy : (1 - Yᴴ * Y).PosDef := by
    have hSch := (strictSchurLeading (-Y) (1 : Matrix F F ℂ) (Matrix.PosDef.one : (1 : Matrix E E ℂ).PosDef)).mp hn
    simpa using hSch
  have hy' := (strictContraction_iff Y).mp hy
  have he : ‖Y‖ = c⁻¹ * ‖Z‖ := by
    change ‖c⁻¹ • Z‖ = _
    rw [RCLike.real_smul_eq_coe_smul (K := ℂ) c⁻¹ Z, norm_smul]
    simp [Real.norm_eq_abs, abs_of_pos (inv_pos.mpr hc), hc.le]
  rw [he] at hy'
  exact (div_lt_one hc).mp (by simpa [div_eq_inv_mul, mul_comm] using hy')

/-- Endpoint positivity for the exact dilation model selects an original
support tuple with strict operator-norm bound at the same positive endpoint. -/
theorem endpointStrictNorm {E F : Type*} [Fintype E] [Fintype F]
    [DecidableEq E] [DecidableEq F] (M : rectangleModel κ E F) (c : ℝ) (hc : 0 < c)
    (hd : 0 < Fintype.card (E ⊕ F))
    (hendpoint : ∀ t : ℝ, 0 ≤ t → 0 < (coordinateEval
      ((c • (1 : Matrix (E ⊕ F) (E ⊕ F) ℂ)) + (t : ℂ) • 1)
      (pairPolynomial (fun j => lawPlaneAxis (endpointDilationPlane M j) 0)
        (fun j => lawPlaneAxis (endpointDilationPlane M j) 1)
        (fun j => planeVarianceValue (endpointDilationPlane M j)))).re) :
    ∃ x : rectangleChoices M, ‖rectangleZ M x‖ < c := by
  letI : Nonempty (E ⊕ F) := Fintype.card_pos_iff.mp hd
  let A : matrixModel (E ⊕ F) := ⟨c • 1, Matrix.isHermitian_one.smul (IsSelfAdjoint.all c)⟩
  obtain ⟨x, hx⟩ := endpointStrictOriginalSupport M A hd hendpoint
  have hp := supportNegative_posDef _ hx
  rw [endpointLeaf_dilation] at hp
  have he : -(Matrix.fromBlocks 0 (rectangleZ M x) (rectangleZ M x)ᴴ 0 - A.val) =
      Matrix.fromBlocks (c • (1 : Matrix E E ℂ)) (-rectangleZ M x) (-(rectangleZ M x)ᴴ)
        (c • (1 : Matrix F F ℂ)) := by
    ext (a | a) (b | b) <;> simp [A, Matrix.fromBlocks, Matrix.one_apply]
  rw [he] at hp
  exact ⟨x, strictScaledDilation_norm _ c hc hp⟩

/-- The actual zero-marginal branch vanishes on every original support tuple. -/
theorem endpointZeroNorm {E F : Type*} [Fintype E] [Fintype F]
    [DecidableEq E] [DecidableEq F] (M : rectangleModel κ E F)
    (hz : matrixOperatorNorm (rectanglePhi M 1) = 0 ∨
      matrixOperatorNorm (rectanglePhiAdjoint M 1) = 0) :
    ∀ x : rectangleChoices M, rectangleZ M x = 0 := (zeroMarginals M hz).2.2.2

end
end AnisotropicBarriers


open Matrix
open scoped BigOperators ComplexOrder MatrixOrder Matrix.Norms.L2Operator
namespace AnisotropicBarriers
noncomputable section
variable {ι E F : Type*} [Fintype ι] [Fintype E] [Fintype F]
  [DecidableEq E] [DecidableEq F]

/-- Normalize the actual coefficient family while preserving every scalar law. -/
def endpointScale (M : rectangleModel ι E F) (c : ℝ) : rectangleModel ι E F where
  left := fun i => c • M.left i
  right := M.right
  law := M.law

@[simp] theorem endpointScale_law (M : rectangleModel ι E F) (c : ℝ) (i : ι) :
    (endpointScale M c).law i = M.law i := rfl

@[simp] theorem endpointScale_coefficient (M : rectangleModel ι E F) (c : ℝ) (i : ι) :
    rectangleCoefficient (endpointScale M c) i = c • rectangleCoefficient M i := by
  ext e f
  simp [rectangleCoefficient, endpointScale, Complex.real_smul, mul_assoc]

@[simp] theorem endpointScale_variance (M : rectangleModel ι E F) (c : ℝ) (i : ι) :
    rectangleVariance (endpointScale M c) i = rectangleVariance M i := rfl

/-- Both actual covariance maps scale by the square of the real coefficient. -/
theorem endpointScale_phi (M : rectangleModel ι E F) (c : ℝ) (V : Matrix F F ℂ) :
    rectanglePhi (endpointScale M c) V = c^2 • rectanglePhi M V := by
  unfold rectanglePhi
  simp only [endpointScale_variance, endpointScale_coefficient, Matrix.conjTranspose_smul,
    Matrix.smul_mul, Matrix.mul_smul, smul_smul]
  rw [Finset.smul_sum]
  apply Finset.sum_congr rfl
  intro i _
  ext a b
  simp only [Matrix.smul_apply, Complex.real_smul, star_trivial, Complex.ofReal_mul, Complex.ofReal_pow]
  ring

theorem endpointScale_phiAdjoint (M : rectangleModel ι E F) (c : ℝ) (U : Matrix E E ℂ) :
    rectanglePhiAdjoint (endpointScale M c) U = c^2 • rectanglePhiAdjoint M U := by
  unfold rectanglePhiAdjoint
  simp only [endpointScale_variance, endpointScale_coefficient, Matrix.conjTranspose_smul,
    Matrix.smul_mul, Matrix.mul_smul, smul_smul]
  rw [Finset.smul_sum]
  apply Finset.sum_congr rfl
  intro i _
  ext a b
  simp only [Matrix.smul_apply, Complex.real_smul, star_trivial, Complex.ofReal_mul, Complex.ofReal_pow]
  ring

/-- A Hermitian covariance whose norm is at most σ² becomes bounded by the
identity after scaling the coefficients by σ⁻¹. -/
theorem endpointScale_matrixBound {N : Type*} [Fintype N] [DecidableEq N]
    (K : Matrix N N ℂ) (hK : K.IsHermitian) (σ : ℝ) (hσ : 0 < σ)
    (hbound : matrixOperatorNorm K ≤ σ^2) :
    (1 - (σ⁻¹)^2 • K).PosSemidef := by
  have hnorm : ‖K‖ ≤ σ^2 := by simpa only [matrixOperatorNorm_eq_l2] using hbound
  have hk := hK.isSelfAdjoint.le_algebraMap_norm_self
  rw [Algebra.algebraMap_eq_smul_one] at hk
  have hpos : (‖K‖ • (1 : Matrix N N ℂ) - K).PosSemidef := (Matrix.le_iff).mp hk
  have hdif : 0 ≤ σ^2 - ‖K‖ := sub_nonneg.mpr hnorm
  have hpos' : (σ^2 • (1 : Matrix N N ℂ) - K).PosSemidef := by
    have hh := ((Matrix.PosSemidef.one (n := N) (R := ℂ)).smul hdif).add hpos
    convert hh using 1
    ext a b
    simp only [Matrix.sub_apply, Matrix.add_apply, Matrix.smul_apply, Complex.real_smul]
    push_cast
    ring
  have hh := hpos'.smul (sq_nonneg σ⁻¹)
  have he : (σ⁻¹)^2 • (σ^2 • (1 : Matrix N N ℂ) - K) = 1 - (σ⁻¹)^2 • K := by
    rw [smul_sub, smul_smul]
    have hs : (σ⁻¹)^2 * σ^2 = 1 := by field_simp
    rw [hs, one_smul]
  rwa [he] at hh

/-- Both normalized rectangular covariance marginals obey the identity budget. -/
theorem endpointScale_marginals (M : rectangleModel ι E F) (σ : ℝ) (hσ : 0 < σ)
    (hL : rectangleLeftMarginal M ≤ σ^2) (hR : rectangleRightMarginal M ≤ σ^2) :
    (1 - rectanglePhi (endpointScale M σ⁻¹) 1).PosSemidef ∧
    (1 - rectanglePhiAdjoint (endpointScale M σ⁻¹) 1).PosSemidef := by
  rw [endpointScale_phi, endpointScale_phiAdjoint]
  exact ⟨endpointScale_matrixBound _ (rectanglePhi_hermitian M Matrix.isHermitian_one) σ hσ hL,
    endpointScale_matrixBound _ (rectanglePhiAdjoint_hermitian M Matrix.isHermitian_one) σ hσ hR⟩

/-- Original positive support labels are definitionally unchanged by scaling. -/
theorem endpointScale_Z (M : rectangleModel ι E F) (c : ℝ) (x : rectangleChoices M) :
    rectangleZ (endpointScale M c) x = c • rectangleZ M x := by
  change (∑ i, ((x i).val - rectangleMean M i) • rectangleCoefficient (endpointScale M c) i) = _
  rw [rectangleZ, Finset.smul_sum]
  apply Finset.sum_congr rfl
  intro i _
  rw [endpointScale_coefficient, smul_comm]

/-- A strict norm bound on the normalized actual support tuple transfers back
with the sharp coefficient 2σ. -/
theorem endpointScale_transfer (M : rectangleModel ι E F) (σ : ℝ) (hσ : 0 < σ)
    (x : rectangleChoices M) (h : ‖rectangleZ (endpointScale M σ⁻¹) x‖ < 2) :
    ‖rectangleZ M x‖ < 2 * σ := by
  rw [endpointScale_Z] at h
  have hn : ‖σ⁻¹ • rectangleZ M x‖ = σ⁻¹ * ‖rectangleZ M x‖ := by
    rw [RCLike.real_smul_eq_coe_smul (K := ℂ) σ⁻¹ (rectangleZ M x), norm_smul]
    simp [Real.norm_eq_abs, hσ.le]
  rw [hn] at h
  have hh := mul_lt_mul_of_pos_left h hσ
  have hinv : σ * σ⁻¹ = 1 := mul_inv_cancel₀ hσ.ne'
  nlinarith
end
end AnisotropicBarriers


open Matrix
open scoped BigOperators ComplexOrder MatrixOrder Matrix.Norms.L2Operator
namespace AnisotropicBarriers
noncomputable section
variable {E F : Type*} [Fintype E] [DecidableEq E] [Fintype F] [DecidableEq F]
  {κ : Type*} [Fintype κ]

 
private def separatedPlane (M : rectangleModel κ E F) (i : κ) : planeLaw (E ⊕ F) :=
  if h : rectangleCoefficient M i ≠ 0 then RectanglePlaneCore.nonzeroLaw M i h else rectanglePlane M i

private theorem separatedPlane_data (M : rectangleModel κ E F) (i : κ) :
    (separatedPlane M i).law = (rectanglePlane M i).law ∧
    planeCondition (separatedPlane M i) ∧
    planeProjection (separatedPlane M i) = planeProjection (rectanglePlane M i) ∧
    planeVarianceValue (separatedPlane M i) = planeVarianceValue (rectanglePlane M i) := by
  by_cases h : rectangleCoefficient M i ≠ 0
  · rw [separatedPlane, dite_eq_left h]
    obtain ⟨_, hp, hw⟩ := rectanglePlane_nonzero M i h
    exact ⟨(rectanglePlane_law M i).symm, RectanglePlaneCore.condition M i h, hp.symm,
      (RectanglePlaneCore.variance M i h).trans hw.symm⟩
  · rw [separatedPlane, dite_eq_right h]
    exact ⟨rfl, rectanglePlane_condition M i, rfl, rfl⟩

private theorem separatedPlane_axes (M : rectangleModel κ E F) :
    PhaseDilation.separated (fun i => lawPlaneAxis (separatedPlane M i) 0)
      (fun i => lawPlaneAxis (separatedPlane M i) 1) := by
  intro i
  left
  change PhaseDilation.leftSupported (lawPlaneAxis (separatedPlane M i) 0) ∧
    PhaseDilation.rightSupported (lawPlaneAxis (separatedPlane M i) 1)
  by_cases h : rectangleCoefficient M i ≠ 0
  · rw [separatedPlane, dite_eq_left h]
    constructor
    · intro f
      rfl
    · intro e
      rfl
  · rw [separatedPlane, dite_eq_right h]
    have hz := (rectanglePlane_zero M i (not_not.mp h)).1
    have hd : (rectanglePlane M i).dimension ≠ 2 := by omega
    simp [lawPlaneAxis, hd, PhaseDilation.leftSupported, PhaseDilation.rightSupported]

/-- Averaging only depends on the actual centered law.  Hence even unrelated
orthonormal frames for equal pushforward laws yield the very same paired polynomial. -/
private theorem paired_of_same_laws {n : Type*} [Fintype n] [DecidableEq n]
    (A B : κ → planeLaw n) (hlaw : ∀ i, (A i).law = (B i).law) :
    pairPolynomial (fun i => lawPlaneAxis (A i) 0) (fun i => lawPlaneAxis (A i) 1)
        (fun i => planeVarianceValue (A i)) =
      pairPolynomial (fun i => lawPlaneAxis (B i) 0) (fun i => lawPlaneAxis (B i) 1)
        (fun i => planeVarianceValue (B i)) := by
  have hf : (fun i => lawAverage (A i)) = (fun i => lawAverage (B i)) := by
    funext i p
    unfold lawAverage planeCentered planeMean
    rw [hlaw i]
  rw [← lawAverageOn_eq_pairPolynomial A, ← lawAverageOn_eq_pairPolynomial B]
  exact congrArg (fun f : κ → CoordinatePolynomial n → CoordinatePolynomial n =>
    Finset.univ.toList.foldr f coordinateDeterminant) hf

private theorem separatedPlane_covariance (M : rectangleModel κ E F) :
    pairCovariance (fun i => lawPlaneAxis (separatedPlane M i) 0)
      (fun i => lawPlaneAxis (separatedPlane M i) 1) (fun i => planeVarianceValue (separatedPlane M i)) 1 =
      Matrix.fromBlocks (rectanglePhi M 1) 0 0 (rectanglePhiAdjoint M 1) := by
  have hp (i : κ) := (separatedPlane_data M i).2.2.1
  have hw (i : κ) := (separatedPlane_data M i).2.2.2
  have h : planeCovarianceMap (separatedPlane M) 1 = planeCovarianceMap (rectanglePlane M) 1 := by
    simp only [planeCovarianceMap, hp, hw]
  change pairCovariance (fun i => planeAxis (separatedPlane M i) 0)
    (fun i => planeAxis (separatedPlane M i) 1) _ 1 = _
  rw [← planeCovariance, h]
  simpa only [Matrix.fromBlocks_one] using dilatedCovariance M 1 1

private theorem separatedPlane_budget (M : rectangleModel κ E F)
    (hL : (1 - rectanglePhi M 1).PosSemidef) (hR : (1 - rectanglePhiAdjoint M 1).PosSemidef) :
    (1 - pairCovariance (fun i => lawPlaneAxis (separatedPlane M i) 0)
      (fun i => lawPlaneAxis (separatedPlane M i) 1) (fun i => planeVarianceValue (separatedPlane M i)) 1).PosSemidef := by
  rw [separatedPlane_covariance]
  have he : (1 : Matrix (E ⊕ F) (E ⊕ F) ℂ) -
      Matrix.fromBlocks (rectanglePhi M 1) 0 0 (rectanglePhiAdjoint M 1) =
      Matrix.fromBlocks (1 - rectanglePhi M 1) 0 0 (1 - rectanglePhiAdjoint M 1) := by
    ext (a | a) (b | b) <;> simp [Matrix.fromBlocks, Matrix.one_apply]
  rw [he]
  apply Matrix.PosSemidef.of_dotProduct_mulVec_nonneg
  · simp [Matrix.IsHermitian, Matrix.fromBlocks_conjTranspose, hL.isHermitian.eq, hR.isHermitian.eq]
  · intro x
    have hh := add_nonneg (hL.dotProduct_mulVec_nonneg (fun e => x (.inl e)))
      (hR.dotProduct_mulVec_nonneg (fun f => x (.inr f)))
    simpa [dotProduct, Matrix.mulVec, Fintype.sum_sum_type, Matrix.fromBlocks] using hh

/-- The covariance under a relabelling of all physical coordinates. -/
private theorem scalarEndpoint_covariance_relabel {A B K : Type*} [Fintype A] [Fintype B]
    [DecidableEq A] [DecidableEq B] [Fintype K] (e : A ≃ B)
    (l r : K → B → ℂ) (w : K → ℝ) :
    pairCovariance (fun k => l k ∘ e) (fun k => r k ∘ e) w 1 =
      (pairCovariance l r w 1).submatrix e e := by
  have h (v z : B → ℂ) : matrixSesquilinear 1 (v ∘ e) (z ∘ e) = matrixSesquilinear 1 v z := by
    simp only [matrixSesquilinear, Matrix.one_mulVec, dotProduct, Pi.star_apply, Function.comp_apply]
    exact e.sum_comp (fun i => star (v i) * z i)
  ext i j
  simp only [Matrix.submatrix_apply, pairCovariance, h, Matrix.sum_apply, Matrix.smul_apply,
    Matrix.add_apply, Matrix.sub_apply, rankOneMatrix, Matrix.vecMulVec_apply,
    Function.comp_apply, Pi.star_apply]



theorem rectangleChosen_scalarPositive (M : rectangleModel κ E F)
    (hL : (1 - rectanglePhi M 1).PosSemidef) (hR : (1 - rectanglePhiAdjoint M 1).PosSemidef)
    (x : ℝ) (hx : 2 ≤ x) :
    0 < (coordinateEval (PhaseDilation.scalarPoint E F x).val
      (pairPolynomial (fun i => lawPlaneAxis (rectanglePlane M i) 0)
        (fun i => lawPlaneAxis (rectanglePlane M i) 1) (fun i => planeVarianceValue (rectanglePlane M i)))).re := by
  classical
  rw [← paired_of_same_laws (separatedPlane M) (rectanglePlane M) (fun i => (separatedPlane_data M i).1)]
  let l := fun i => lawPlaneAxis (separatedPlane M i) 0
  let r := fun i => lawPlaneAxis (separatedPlane M i) 1
  let w := fun i => planeVarianceValue (separatedPlane M i)
  let eL : E ≃ Fin (Fintype.card E) := Fintype.equivFin E
  let eR : F ≃ Fin (Fintype.card F) := Fintype.equivFin F
  let e : E ⊕ F ≃ Fin (Fintype.card E) ⊕ Fin (Fintype.card F) := eL.sumCongr eR
  have hw (i : κ) : 0 ≤ w i := (planeVariance (separatedPlane M i) (separatedPlane_data M i).2.1).1
  have hs : PhaseDilation.separated (fun i => l i ∘ e.symm) (fun i => r i ∘ e.symm) := by
    intro i
    rcases separatedPlane_axes M i with ⟨hl, hr⟩ | ⟨hl, hr⟩
    · left
      constructor
      · intro j
        exact hl (eR.symm j)
      · intro j
        exact hr (eL.symm j)
    · right
      constructor
      · intro j
        exact hl (eL.symm j)
      · intro j
        exact hr (eR.symm j)
  have hb : (1 - pairCovariance (fun i => l i ∘ e.symm) (fun i => r i ∘ e.symm) w 1).PosSemidef := by
    have h := (separatedPlane_budget M hL hR).submatrix e.symm
    change ((1 - pairCovariance l r w 1).submatrix e.symm e.symm).PosSemidef at h
    have hmat : (1 - pairCovariance l r w 1).submatrix e.symm e.symm =
        1 - (pairCovariance l r w 1).submatrix e.symm e.symm := by
      ext a b
      simp [Matrix.submatrix_apply, Matrix.sub_apply, Matrix.one_apply, e.symm.injective.eq_iff]
    rw [hmat] at h
    rw [scalarEndpoint_covariance_relabel]
    exact h
  have hpos := (Complex.pos_iff.mp (scalarDirect x hx _ _ w hw hs hb).1).1
  have he : Matrix.reindex e e (PhaseDilation.scalarPoint E F x).val =
      (PhaseDilation.scalarPoint (Fin (Fintype.card E)) (Fin (Fintype.card F)) x).val := by
    change Matrix.reindex e e ((x:ℂ) • (1 : Matrix (E ⊕ F) (E ⊕ F) ℂ)) = _
    ext a b
    simp [PhaseDilation.scalarPoint, Matrix.reindex_apply, Matrix.one_apply, e.symm.injective.eq_iff]
  have hv := coordinateEval_reindex e (PhaseDilation.scalarPoint E F x).val (pairPolynomial l r w)
  rw [he, pairPolynomial_reindex] at hv
  change 0 < (coordinateEval (PhaseDilation.scalarPoint E F x).val (pairPolynomial l r w)).re
  rwa [← hv]

/-- In normalized units, the selected tuple is in the original scalar supports. -/
theorem rectangleNormalized_strict (M : rectangleModel κ E F)
    (hL : (1 - rectanglePhi M 1).PosSemidef) (hR : (1 - rectanglePhiAdjoint M 1).PosSemidef)
    (hd : 0 < Fintype.card (E ⊕ F)) : ∃ x : rectangleChoices M, ‖rectangleZ M x‖ < 2 := by
  apply endpointStrictNorm M 2 (by norm_num) hd
  intro t ht
  have hx := rectangleChosen_scalarPositive M hL hR (2+t) (by linarith)
  have he : (2 : ℝ) • (1 : Matrix (E ⊕ F) (E ⊕ F) ℂ) + (t : ℂ) • 1 =
      (PhaseDilation.scalarPoint E F (2+t)).val := by
    change _ = ((2 + t : ℝ) : ℂ) • (1 : Matrix (E ⊕ F) (E ⊕ F) ℂ)
    rw [Complex.ofReal_add, add_smul, RCLike.real_smul_eq_coe_smul (K := ℂ)]
    norm_num
  rw [he]
  exact hx

end
end AnisotropicBarriers


open Matrix
open scoped BigOperators ComplexOrder MatrixOrder Matrix.Norms.L2Operator
namespace AnisotropicBarriers
noncomputable section
variable {E F : Type*} [Fintype E] [DecidableEq E] [Fintype F] [DecidableEq F]
  {κ : Type*} [Fintype κ]

/-- Strict scalar endpoint selection on actual original support, with an exact
zero-variance conclusion and no nonzero-coefficient assumption. -/
theorem scalarStrictSelection (M : rectangleModel κ E F) (σ : ℝ) (hσ : 0 ≤ σ)
    (hvariance : σ^2 = max (rectangleLeftMarginal M) (rectangleRightMarginal M)) :
    (0 < σ → ∃ x : rectangleChoices M, ‖rectangleZ M x‖ < 2 * σ) ∧
    (σ = 0 → ∀ x : rectangleChoices M, rectangleZ M x = 0) := by
  constructor
  · intro hs
    by_cases hd : 0 < Fintype.card (E ⊕ F)
    · have hL : rectangleLeftMarginal M ≤ σ^2 := by rw [hvariance]; exact le_max_left _ _
      have hR : rectangleRightMarginal M ≤ σ^2 := by rw [hvariance]; exact le_max_right _ _
      obtain ⟨hbL, hbR⟩ := endpointScale_marginals M σ hs hL hR
      obtain ⟨x, hx⟩ := rectangleNormalized_strict (endpointScale M σ⁻¹) hbL hbR hd
      exact ⟨x, endpointScale_transfer M σ hs x hx⟩
    · have hz : Fintype.card (E ⊕ F) = 0 := by omega
      haveI : IsEmpty (E ⊕ F) := Fintype.card_eq_zero_iff.mp hz
      have hE : IsEmpty E := ⟨fun e => isEmptyElim (Sum.inl e : E ⊕ F)⟩
      letI := hE
      refine ⟨rectangleMinChoice M, ?_⟩
      rw [rectangleZ_left_empty M]
      simp only [norm_zero]
      linarith
  · intro hz x
    have hmax : max (rectangleLeftMarginal M) (rectangleRightMarginal M) = 0 := by
      rw [← hvariance, hz]
      norm_num
    have hL : rectangleLeftMarginal M = 0 := by
      have hle := le_max_left (rectangleLeftMarginal M) (rectangleRightMarginal M)
      have hn : 0 ≤ rectangleLeftMarginal M := by
        simp [rectangleLeftMarginal, matrixOperatorNorm_eq_l2]
      linarith
    apply endpointZeroNorm M (Or.inl hL) x
end
end AnisotropicBarriers

namespace AnisotropicBarriers
noncomputable section
open scoped BigOperators ComplexOrder MatrixOrder Matrix.Norms.L2Operator
/-- A genuine positive-variance nonzero coefficient has a strictly selected atom. -/
theorem scalarStrictSelection_witness :
    ∃ (M : rectangleModel Unit Unit Unit) (σ : ℝ), 0 < σ ∧
      σ^2 = max (rectangleLeftMarginal M) (rectangleRightMarginal M) ∧
      ∃ x : rectangleChoices M, ‖rectangleZ M x‖ < 2 * σ := by
  classical
  obtain ⟨M, _, _, _, _, hK, _⟩ := dilatedCovariance_block_witness
  have hV : (fun _ _ : Unit => (5 : ℂ)) = (5 : ℝ) • (1 : Matrix Unit Unit ℂ) := by
    ext a b
    cases a; cases b
    norm_num [Matrix.one_apply]
  have hPhi : rectanglePhi M 1 ≠ 0 := by
    intro hz
    have hh := congrArg (fun Z : Matrix (Unit ⊕ Unit) (Unit ⊕ Unit) ℂ => Z (Sum.inl ()) (Sum.inl ()))
      (dilatedCovariance M (fun _ _ => 3) (fun _ _ => 5))
    rw [hK] at hh
    simp only [Matrix.fromBlocks_apply₁₁] at hh
    rw [hV, rectanglePhi_smul, hz, smul_zero] at hh
    norm_num at hh
  have hleft : 0 < rectangleLeftMarginal M := by
    change 0 < matrixOperatorNorm (rectanglePhi M 1)
    rw [matrixOperatorNorm_eq_l2]
    exact norm_pos_iff.mpr hPhi
  let σ := Real.sqrt (max (rectangleLeftMarginal M) (rectangleRightMarginal M))
  have hmax : 0 < max (rectangleLeftMarginal M) (rectangleRightMarginal M) :=
    lt_of_lt_of_le hleft (le_max_left _ _)
  have hs : 0 < σ := Real.sqrt_pos.mpr hmax
  have hv : σ^2 = max (rectangleLeftMarginal M) (rectangleRightMarginal M) := Real.sq_sqrt hmax.le
  exact ⟨M, σ, hs, hv, (scalarStrictSelection M σ hs.le hv).1 hs⟩
end
end AnisotropicBarriers

namespace AnisotropicBarriers
noncomputable section
open scoped BigOperators ComplexOrder MatrixOrder Matrix.Norms.L2Operator
universe u v
variable {E : Type u} [Fintype E] [DecidableEq E] {κ : Type v} [Fintype κ]

/-- For Hermitian rank-one coefficients the two marginals are the exact
squared-coefficient variance; this is the direct PSD-facing interface. -/
theorem scalarStrictSelection_hermitian (M : rectangleModel κ E E)
    (hM : ∀ i, (rectangleCoefficient M i).IsHermitian) :
    let a := matrixOperatorNorm (∑ i, rectangleVariance M i • ((rectangleCoefficient M i)^2))
    (0 < a → ∃ x : rectangleChoices M, ‖rectangleZ M x‖ < 2 * Real.sqrt a) ∧
    (a = 0 → ∀ x : rectangleChoices M, rectangleZ M x = 0) := by
  let a := matrixOperatorNorm (∑ i, rectangleVariance M i • ((rectangleCoefficient M i)^2))
  have ha : 0 ≤ a := by simp [a, matrixOperatorNorm_eq_l2]
  obtain ⟨he, hv⟩ := hermitianCoefficient_covariance M hM
  have hL : rectangleLeftMarginal M = a := by simp [rectangleLeftMarginal, a, hv]
  have hR : rectangleRightMarginal M = a := by simp [rectangleRightMarginal, a, ← he 1, hv]
  have hσ : (Real.sqrt a)^2 = max (rectangleLeftMarginal M) (rectangleRightMarginal M) := by
    rw [hL, hR, max_self, Real.sq_sqrt ha]
  have h := scalarStrictSelection M (Real.sqrt a) (Real.sqrt_nonneg a) hσ
  refine ⟨fun hp => h.1 (Real.sqrt_pos.mpr hp), ?_⟩
  intro hz
  change a = 0 at hz
  apply h.2
  rw [hz]
  simp
end
end AnisotropicBarriers

namespace AnisotropicBarriers
noncomputable section
open scoped BigOperators ComplexOrder MatrixOrder Matrix.Norms.L2Operator

private def realSignRectangle : rectangleModel Unit Unit Unit where
  left := fun _ _ => 1
  right := fun _ _ => 1
  law := fun _ => Convexity.StdSimplex.duple (1 : ℂ) (-1)
    (by norm_num : (0:ℝ) ≤ 1/2) (by norm_num : (0:ℝ) ≤ 1/2) (by norm_num)

/-- The original scalar law consists of the two real signs and has positive
variance; its selected support outcome is strictly below the endpoint 2. -/
theorem scalarStrictSelection_realSign_witness :
    ∃ (M : rectangleModel Unit Unit Unit),
      finiteLawSupport (M.law ()) = {1, -1} ∧
      rectangleVariance M () = 1 ∧
      ∃ x : rectangleChoices M, ‖rectangleZ M x‖ < 2 := by
  let p : finiteLaw ℂ := realSignRectangle.law ()
  have hs : finiteLawSupport p = {1, -1} :=
    finiteLawDuple_support (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  have he {X : Type} [AddCommMonoid X] [Module ℝ X] (f : ℂ → X) :
      finiteLawExpect p f = (1/2:ℝ) • f 1 + (1/2:ℝ) • f (-1) := by
    change (Finsupp.single (1:ℂ) (1/2:ℝ) + Finsupp.single (-1) (1/2:ℝ)).sum
      (fun z t => t • f z) = _
    rw [Finsupp.sum_add_index (by simp) (by intros; apply add_smul)]
    simp
  have hm : rectangleMean realSignRectangle () = 0 := by
    change finiteLawExpect p id = 0
    rw [he]
    simp
  have hv : rectangleVariance realSignRectangle () = 1 := by
    unfold rectangleVariance
    rw [hm]
    change finiteLawExpect p (fun z : ℂ => ‖z - 0‖ ^ 2) = 1
    rw [he]
    norm_num
  have hφ : rectanglePhi realSignRectangle 1 = 1 := by
    simp only [rectanglePhi, Fintype.sum_unique, hv, one_smul]
    ext a b
    cases a; cases b
    simp [rectangleCoefficient, realSignRectangle, Matrix.mul_apply, Matrix.one_apply]
  have hφ' : rectanglePhiAdjoint realSignRectangle 1 = 1 := by
    simp only [rectanglePhiAdjoint, Fintype.sum_unique, hv, one_smul]
    ext a b
    cases a; cases b
    simp [rectangleCoefficient, realSignRectangle, Matrix.mul_apply, Matrix.one_apply]
  have hL : rectangleLeftMarginal realSignRectangle = 1 := by
    simp [rectangleLeftMarginal, hφ, matrixOperatorNorm_eq_l2]
  have hR : rectangleRightMarginal realSignRectangle = 1 := by
    simp [rectangleRightMarginal, hφ', matrixOperatorNorm_eq_l2]
  have hvar : (1:ℝ)^2 = max (rectangleLeftMarginal realSignRectangle)
      (rectangleRightMarginal realSignRectangle) := by simp [hL, hR]
  obtain ⟨x,hx⟩ := (scalarStrictSelection realSignRectangle 1 (by norm_num) hvar).1 (by norm_num)
  exact ⟨realSignRectangle, hs, hv, x, by simpa using hx⟩
end
end AnisotropicBarriers
