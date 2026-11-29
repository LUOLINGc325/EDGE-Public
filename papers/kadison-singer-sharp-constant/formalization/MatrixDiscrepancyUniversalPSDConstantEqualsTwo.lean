import MatrixDiscrepancyDirectStrictPSDDiscrepancyBound
import MatrixDiscrepancyExistingSharpLowerBoundInThePSDSupportClass
import MatrixDiscrepancyRectangularLawsSatisfyPlaneHypotheses
import MatrixDiscrepancyStrictMarginalVarianceBound

open Matrix
open scoped BigOperators ComplexOrder Matrix.Norms.L2Operator
namespace AnisotropicBarriers
noncomputable section
local instance (α : Type*) : DecidableEq α := Classical.decEq α

/-- Regard each original fair-sign real law as a complex-valued law. -/
def songComplexFairLaw : finiteLaw ℂ := songFairLaw.map Complex.ofReal

theorem songComplexFairLaw_support :
    finiteLawSupport songComplexFairLaw = (finiteLawSupport songFairLaw).image Complex.ofReal := by
  change (Finsupp.mapDomain Complex.ofReal songFairLaw.weights).support = _
  exact Finsupp.mapDomain_support_of_injective Complex.ofReal_injective _

theorem songComplexFairLaw_mean : finiteLawMean songComplexFairLaw = 0 := by
  rw [finiteLawMean, songComplexFairLaw, RectanglePlaneCore.expect_map,
    finiteLawExpect, songFairLaw_support]
  norm_num [songFairLaw_weight, Complex.real_smul]

theorem songComplexFairLaw_variance :
    finiteLawExpect songComplexFairLaw (fun z => ‖z-finiteLawMean songComplexFairLaw‖^2) = 1 := by
  rw [songComplexFairLaw_mean, songComplexFairLaw, RectanglePlaneCore.expect_map,
    finiteLawExpect, songFairLaw_support]
  norm_num [songFairLaw_weight]

def songRectangle (n : ℕ) :
    rectangleModel (EndpointGroupIndex (n^3) (n+1) n)
      (endpointVertices (n^3) (n+1) n) (endpointVertices (n^3) (n+1) n) where
  left := fun g i => (endpointIndicator g i : ℂ)
  right := fun g i => (endpointIndicator g i : ℂ)
  law := fun _ => songComplexFairLaw

theorem songRectangle_coeff (n : ℕ) (g : EndpointGroupIndex (n^3) (n+1) n) :
    rectangleCoefficient (songRectangle n) g = SongEndpoint.coefficient g :=
  (SongEndpoint.coefficient_outer g).symm

theorem songRectangle_admissible (n : ℕ) :
    (∀ g, (rectangleCoefficient (songRectangle n) g).PosSemidef ∧
      (rectangleCoefficient (songRectangle n) g).rank = 1) ∧
    (∀ g z, z ∈ finiteLawSupport ((songRectangle n).law g) → z.im = 0) := by
  refine ⟨fun g => ?_, fun g z hz => ?_⟩
  · rw [songRectangle_coeff]
    exact SongEndpoint.coefficient_psd_rank g
  · change z ∈ finiteLawSupport songComplexFairLaw at hz
    rw [songComplexFairLaw_support] at hz
    obtain ⟨y,_,rfl⟩ := Finset.mem_image.mp hz
    exact Complex.ofReal_im y

theorem songRectangle_choice_real (n : ℕ) (x : rectangleChoices (songRectangle n)) :
    ∃ y ∈ finiteLawSupport (songProductLaw n),
      rectangleZ (songRectangle n) x = SongEndpoint.draw y := by
  have hs (g : EndpointGroupIndex (n^3) (n+1) n) :
      ∃ y : ℝ, y ∈ finiteLawSupport songFairLaw ∧ (y : ℂ) = (x g).val := by
    have hh : (x g).val ∈ finiteLawSupport songComplexFairLaw := (x g).property
    rwa [songComplexFairLaw_support, Finset.mem_image] at hh
  let y := fun g => Classical.choose (hs g)
  have hv (g) : ((y g : ℝ) : ℂ) = (x g).val := (Classical.choose_spec (hs g)).2
  refine ⟨y, (songProduct_support n y).2 ?_, ?_⟩
  · intro g
    have hg : y g ∈ finiteLawSupport songFairLaw := (Classical.choose_spec (hs g)).1
    simpa only [songFairLaw_support, Finset.mem_insert, Finset.mem_singleton] using hg
  · unfold rectangleZ SongEndpoint.draw
    apply Finset.sum_congr rfl
    intro g _
    rw [songRectangle_coeff, ← hv g]
    simp [rectangleMean, songRectangle, songComplexFairLaw_mean, songFairLaw_mean]

theorem songRectangle_covariance (n : ℕ) :
    rectanglePhi (songRectangle n) 1 = SongEndpoint.variance (n^3) (n+1) n ∧
    rectanglePhiAdjoint (songRectangle n) 1 = SongEndpoint.variance (n^3) (n+1) n := by
  have hvar (g : EndpointGroupIndex (n^3) (n+1) n) :
      rectangleVariance (songRectangle n) g = 1 := songComplexFairLaw_variance
  have hherm (g : EndpointGroupIndex (n^3) (n+1) n) :
      (rectangleCoefficient (songRectangle n) g).IsHermitian :=
    ((songRectangle_admissible n).1 g).1.isHermitian
  obtain ⟨he,hv⟩ := hermitianCoefficient_covariance (songRectangle n) hherm
  have huv : rectanglePhi (songRectangle n) 1 = SongEndpoint.variance (n^3) (n+1) n := by
    rw [hv, SongEndpoint.variance, songFairLaw_variance]
    simp only [hvar, songRectangle_coeff, Complex.ofReal_one, one_smul]
  exact ⟨huv,(he 1).symm.trans huv⟩

theorem songRectangle_marginals (n : ℕ) :
    rectangleLeftMarginal (songRectangle n) = ‖SongEndpoint.variance (n^3) (n+1) n‖ ∧
    rectangleRightMarginal (songRectangle n) = ‖SongEndpoint.variance (n^3) (n+1) n‖ := by
  obtain ⟨hL,hR⟩ := songRectangle_covariance n
  simp only [rectangleLeftMarginal, rectangleRightMarginal, hL, hR, matrixOperatorNorm_eq_l2, and_self]

theorem songRectangle_norm_ge (n : ℕ) (x : rectangleChoices (songRectangle n)) :
    songSupportMinimum n ≤ ‖rectangleZ (songRectangle n) x‖ := by
  obtain ⟨y,hy,hx⟩ := songRectangle_choice_real n x
  rw [hx]
  exact (SongEndpoint.complex_minimum n).2 ⟨y,hy,rfl⟩


/-- The actual Song support instance beats every real c < 2, including c ≤ 0. -/
theorem songLower_all (c : ℝ) (hc : c < 2) : ∃ n, SongLowerWitness c n := by
  let c' := max c 1
  have hc' : 0 < c' := lt_of_lt_of_le (by norm_num : (0 : ℝ) < 1) (le_max_right _ _)
  have hc'2 : c' < 2 := max_lt hc (by norm_num)
  obtain ⟨n, hn⟩ := songLower c' hc' hc'2
  refine ⟨n, { hn with strictReal := ?_, strictComplex := ?_ }⟩
  · exact (mul_le_mul_of_nonneg_right (le_max_left c 1) hn.positiveDeviation.le).trans_lt hn.strictReal
  · exact (mul_le_mul_of_nonneg_right (le_max_left c 1) (Real.sqrt_nonneg _)).trans_lt hn.strictComplex

/-- No constant below two can bound all actual complex Song support minima. -/
theorem noUniformSongBelowTwo (c : ℝ) (hc : c < 2) :
    ∃ n, 0 < Real.sqrt ‖SongEndpoint.variance (n^3) (n+1) n‖ ∧
      ∀ ε ∈ finiteLawSupport (songProductLaw n),
        c * Real.sqrt ‖SongEndpoint.variance (n^3) (n+1) n‖ < ‖SongEndpoint.draw ε‖ := by
  obtain ⟨n, hn⟩ := songLower_all c hc
  refine ⟨n, ?_, ?_⟩
  · rw [hn.complexVariance]
    exact hn.positiveDeviation
  · intro ε hε
    exact hn.strictComplex.trans_le (hn.complexMinimum.2 ⟨ε, hε, rfl⟩)

variable {I E : Type*} [Fintype I] [Fintype E]

/-- Real scalar laws and complex Hermitian rank-one positive coefficients. -/
def scalarEndpointAdmissible (M : rectangleModel I E E) : Prop :=
  (∀ i, (rectangleCoefficient M i).PosSemidef ∧ (rectangleCoefficient M i).rank = 1) ∧
  (∀ i z, z ∈ finiteLawSupport (M.law i) → z.im = 0)

def scalarEndpointSigma (M : rectangleModel I E E) : ℝ :=
  Real.sqrt (matrixOperatorNorm (∑ i, rectangleVariance M i • (rectangleCoefficient M i)^2))

/-- The exact sigma controls every fixed legal instance, with strictness in positive variance. -/
theorem scalarEndpoint_fixed (M : rectangleModel I E E) (hM : scalarEndpointAdmissible M) :
    (0 < scalarEndpointSigma M →
      ∃ x : rectangleChoices M, ‖rectangleZ M x‖ < 2 * scalarEndpointSigma M) ∧
    (scalarEndpointSigma M = 0 → ∀ x : rectangleChoices M, rectangleZ M x = 0) := by
  have hh (i : I) : (rectangleCoefficient M i).IsHermitian := (hM.1 i).1.isHermitian
  have h := marginalBound_hermitian_exact M hh
  have hsq : (scalarEndpointSigma M)^2 =
      max (rectangleLeftMarginal M) (rectangleRightMarginal M) := by
    dsimp only [scalarEndpointSigma]
    rw [h.1,h.2.1,max_self,Real.sq_sqrt]
    rw [matrixOperatorNorm_eq_l2]
    exact norm_nonneg _
  exact scalarStrictSelection M (scalarEndpointSigma M) (Real.sqrt_nonneg _) hsq

theorem songRectangle_sigma (n : ℕ) :
    scalarEndpointSigma (songRectangle n) = Real.sqrt ‖SongEndpoint.variance (n^3) (n+1) n‖ := by
  have hM : scalarEndpointAdmissible (songRectangle n) := songRectangle_admissible n
  have h := marginalBound_hermitian_exact (songRectangle n) (fun i => (hM.1 i).1.isHermitian)
  change Real.sqrt _ = _
  rw [← h.1, (songRectangle_marginals n).1]

/-- The worst-case ratios range over all finite instances with positive variance. -/
def scalarEndpointRatios : Set ℝ :=
  {r | ∃ (I E : Type) (iI : Fintype I) (iE : Fintype E) (M : rectangleModel I E E),
    letI := iI
    letI := iE
    scalarEndpointAdmissible M ∧ 0 < scalarEndpointSigma M ∧
      r = rectangleMinNorm M / scalarEndpointSigma M}

theorem scalarEndpointRatios_lub : IsLUB scalarEndpointRatios (2 : ℝ) := by
  constructor
  · rintro r ⟨I,E,iI,iE,M,hM,hσ,rfl⟩
    letI := iI
    letI := iE
    obtain ⟨x,hx⟩ := (scalarEndpoint_fixed M hM).1 hσ
    apply le_of_lt
    apply (div_lt_iff₀ hσ).2
    exact (rectangleMinNorm_le M x).trans_lt hx
  · intro b hb
    by_contra h
    have hc : b < 2 := lt_of_not_ge h
    obtain ⟨n,hn⟩ := songLower_all b hc
    let M := songRectangle n
    have hM : scalarEndpointAdmissible M := songRectangle_admissible n
    have hσ : 0 < scalarEndpointSigma M := by
      change 0 < scalarEndpointSigma (songRectangle n)
      rw [songRectangle_sigma,hn.complexVariance]
      exact hn.positiveDeviation
    have hσe : scalarEndpointSigma M = Real.sqrt ‖SongEndpoint.variance (n^3) (n+1) n‖ :=
      songRectangle_sigma n
    have hmin : songSupportMinimum n ≤ rectangleMinNorm M :=
      songRectangle_norm_ge n (rectangleMinChoice M)
    have hgt : b < rectangleMinNorm M / scalarEndpointSigma M := by
      apply (lt_div_iff₀ hσ).2
      rw [hσe]
      exact hn.strictComplex.trans_le hmin
    have hmem : rectangleMinNorm M / scalarEndpointSigma M ∈ scalarEndpointRatios :=
      ⟨_,_,inferInstance,inferInstance,M,hM,hσ,rfl⟩
    exact (not_lt_of_ge (hb hmem)) hgt

/-- The best universal constant is two; each positive-variance instance lies strictly below it. -/
theorem sharpScalarConstant :
    (∀ (I E : Type) [Fintype I] [Fintype E] (M : rectangleModel I E E),
      scalarEndpointAdmissible M →
        (0 < scalarEndpointSigma M →
          ∃ x : rectangleChoices M, ‖rectangleZ M x‖ < 2 * scalarEndpointSigma M) ∧
        (scalarEndpointSigma M = 0 → ∀ x : rectangleChoices M, rectangleZ M x = 0)) ∧
    IsLUB scalarEndpointRatios (2 : ℝ) :=
  ⟨fun _ _ _ _ M hM => scalarEndpoint_fixed M hM, scalarEndpointRatios_lub⟩

end
end AnisotropicBarriers
