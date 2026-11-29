import MatrixDiscrepancyExplicitFiniteFamilyApproachingTheLowerEndpoint
import MatrixDiscrepancyFiniteOriginalSupportLawInterface

open Matrix Filter
open scoped BigOperators Matrix.Norms.L2Operator Topology

namespace AnisotropicBarriers
noncomputable section
local instance (α : Type*) : DecidableEq α := Classical.decEq α

def songFairLaw : finiteLaw ℝ := Convexity.StdSimplex.duple 1 (-1)
  (s := 1/2) (t := 1/2) (by norm_num) (by norm_num) (by norm_num)

theorem songFairLaw_support : finiteLawSupport songFairLaw = {1,-1} :=
  finiteLawDuple_support (by norm_num) (by norm_num) (by norm_num) (by norm_num)

theorem songFairLaw_weight (z : ℝ) : songFairLaw.weights z =
    if z=1 ∨ z= -1 then 1/2 else 0 := by
  change (Finsupp.single (1:ℝ) (1/2:ℝ) + Finsupp.single (-1:ℝ) (1/2:ℝ)) z = _
  by_cases h : z=1
  · subst z; norm_num [Finsupp.single_apply]
  by_cases k : z= -1
  · subst z; norm_num [Finsupp.single_apply]
  · simp [h,k]

theorem songFairLaw_mean : finiteLawMean songFairLaw = 0 := by
  rw [finiteLawMean, finiteLawExpect, songFairLaw_support]
  norm_num [songFairLaw_weight]

theorem songFairLaw_variance : finiteLawExpect songFairLaw (fun z => (z - finiteLawMean songFairLaw)^2) = 1 := by
  rw [songFairLaw_mean, finiteLawExpect, songFairLaw_support]
  norm_num [songFairLaw_weight]

/-- The genuine independent product of the individual fair laws. -/
def songProductLaw (n : ℕ) : finiteLaw (EndpointGroupIndex (n^3) (n+1) n → ℝ) :=
  finiteLawProduct (fun _ => ℝ) (fun _ => songFairLaw)

theorem songProduct_support (n : ℕ) (ε : EndpointGroupIndex (n^3) (n+1) n → ℝ) :
    ε ∈ finiteLawSupport (songProductLaw n) ↔ ∀ g, ε g = 1 ∨ ε g = -1 := by
  rw [finiteLawSupport, songProductLaw, finiteLawProduct_support]
  simp [Fintype.mem_piFinset, songFairLaw_weight]
  constructor
  · intro hs a b i
    by_cases he : ε (⟨a,b⟩,i) = 1
    · exact Or.inl he
    · exact Or.inr (hs a b i he)
  · intro hs a b i he
    exact (hs a b i).resolve_left he

/-- One finite depth is chosen before the sign tuple, and works for every support atom. -/
theorem songUniformSupportLower (c : ℝ) (hc : c < 2) :
    ∃ n : ℕ, 0 < n ∧ 0 < endpointVarianceValue (n^3) (n+1) n ∧
      ∀ ε ∈ finiteLawSupport (songProductLaw n),
        c * endpointVarianceValue (n^3) (n+1) n < ‖endpointSignedCovariance ε‖ := by
  have he : ∀ᶠ n : ℕ in atTop, c < endpointNormalizedBound n :=
    (tendsto_order.mp tendsto_endpointNormalizedBound).1 c hc
  obtain ⟨N,hN⟩ := eventually_atTop.mp he
  let n := max N 1
  have hn : 0 < n := by dsimp [n]; omega
  have hnN : N ≤ n := le_max_left _ _
  have hbound := hN n hnN
  have hv : 0 < endpointVarianceValue (n^3) (n+1) n := (endpointNormalized.2.1 n hn)
  refine ⟨n,hn,hv,?_⟩
  intro ε hε
  have hsign := (songProduct_support n ε).mp hε
  have hr := endpointNormalized_ratio n hn ε hsign
  exact (lt_div_iff₀ hv).mp (hbound.trans_le hr)

/-- The actual finite set of discrepancies over the joint positive-mass support. -/
def songSupportDiscrepancies (n : ℕ) : Finset ℝ :=
  (finiteLawSupport (songProductLaw n)).image (fun ε => ‖endpointSignedCovariance ε‖)

theorem songSupportDiscrepancies_nonempty (n : ℕ) : (songSupportDiscrepancies n).Nonempty := by
  let ε : EndpointGroupIndex (n^3) (n+1) n → ℝ := fun _ => 1
  have hs : ε ∈ finiteLawSupport (songProductLaw n) := by
    apply (songProduct_support n ε).2
    intro g
    exact Or.inl rfl
  exact ⟨_, Finset.mem_image.mpr ⟨ε,hs,rfl⟩⟩

def songSupportMinimum (n : ℕ) : ℝ :=
  (songSupportDiscrepancies n).min' (songSupportDiscrepancies_nonempty n)

/-- The support minimum is an attained minimum over the product law. -/
theorem songSupportMinimum_attained (n : ℕ) :
    ∃ ε ∈ finiteLawSupport (songProductLaw n),
      songSupportMinimum n = ‖endpointSignedCovariance ε‖ := by
  have h := Finset.min'_mem (songSupportDiscrepancies n) (songSupportDiscrepancies_nonempty n)
  obtain ⟨ε,hε,he⟩ := Finset.mem_image.mp h
  exact ⟨ε,hε,he.symm⟩

/-- An actual finite PSD support instance beats every prescribed c<2. -/
theorem songLower_real (c : ℝ) (_hc : 0 < c) (hc2 : c < 2) :
    ∃ n : ℕ, 0 < n ∧ 0 < endpointVarianceValue (n^3) (n+1) n ∧
      (∀ g : EndpointGroupIndex (n^3) (n+1) n,
        (endpointIncidenceMatrix g).PosSemidef ∧ (endpointIncidenceMatrix g).rank = 1) ∧
      finiteLawMean songFairLaw = 0 ∧
      finiteLawExpect songFairLaw (fun z => (z-finiteLawMean songFairLaw)^2) = 1 ∧
      (∀ ε, ε ∈ finiteLawSupport (songProductLaw n) ↔ ∀ g, ε g = 1 ∨ ε g = -1) ∧
      c * endpointVarianceValue (n^3) (n+1) n < songSupportMinimum n := by
  obtain ⟨n,hn,hσ,hstrict⟩ := songUniformSupportLower c hc2
  refine ⟨n,hn,hσ,fun g => ⟨endpointIncidenceMatrix_psd g, endpointIncidenceMatrix_rank g⟩,
    songFairLaw_mean,songFairLaw_variance,songProduct_support n,?_⟩
  obtain ⟨ε,hε,he⟩ := songSupportMinimum_attained n
  rw [he]
  exact hstrict ε hε

/-- The finite construction is nonempty already at n=1. -/
theorem songLower_witness : 0 < endpointVarianceValue (1^3) (1+1) 1 ∧
    (finiteLawSupport (songProductLaw 1)).Nonempty := by
  refine ⟨endpointNormalized.2.1 1 (by decide), ?_⟩
  let ε : EndpointGroupIndex (1^3) (1+1) 1 → ℝ := fun _ => 1
  exact ⟨ε, (songProduct_support 1 ε).2 (fun _ => Or.inl rfl)⟩

end
end AnisotropicBarriers

open Matrix
open scoped BigOperators Matrix.Norms.L2Operator
namespace AnisotropicBarriers.SongEndpoint
noncomputable section
private def rePart {I : Type*} (x : EuclideanSpace ℂ I) : EuclideanSpace ℝ I := WithLp.toLp 2 fun i => (x i).re
private def imPart {I : Type*} (x : EuclideanSpace ℂ I) : EuclideanSpace ℝ I := WithLp.toLp 2 fun i => (x i).im
private def embed {I : Type*} (x : EuclideanSpace ℝ I) : EuclideanSpace ℂ I := WithLp.toLp 2 fun i => (x i : ℂ)

private theorem norm_split {I : Type*} [Fintype I] (x : EuclideanSpace ℂ I) :
    ‖x‖^2 = ‖rePart x‖^2 + ‖imPart x‖^2 := by
  simp only [EuclideanSpace.norm_sq_eq, ← Finset.sum_add_distrib]
  apply Finset.sum_congr rfl
  intro i _
  change ‖x i‖^2 = ‖(x i).re‖^2 + ‖(x i).im‖^2
  rw [← Complex.normSq_eq_norm_sq, Complex.normSq_apply]
  simp [Real.norm_eq_abs, pow_two]

private theorem norm_embed {I : Type*} [Fintype I] (x : EuclideanSpace ℝ I) : ‖embed x‖ = ‖x‖ := by
  have hre : rePart (embed x) = x := rfl
  have him : imPart (embed x) = 0 := rfl
  have hs := norm_split (embed x)
  rw [hre, him, norm_zero] at hs
  nlinarith [norm_nonneg x, norm_nonneg (embed x)]

/-- Complexification preserves the Euclidean operator norm, in every finite rectangular dimension. -/
theorem norm_complexify {I J : Type*} [Fintype I] [Fintype J] [DecidableEq I] [DecidableEq J] (A : Matrix I J ℝ) :
    ‖A.map Complex.ofReal‖ = ‖A‖ := by
  let T := (Matrix.toEuclideanLin.trans LinearMap.toContinuousLinearMap) A
  let U := (Matrix.toEuclideanLin.trans LinearMap.toContinuousLinearMap) (A.map Complex.ofReal)
  have hre (x : EuclideanSpace ℂ J) : rePart (U x) = T (rePart x) := by
    apply PiLp.ext
    intro i
    change (∑ j, (A i j : ℂ) * x j).re = ∑ j, A i j * (x j).re
    simp [Complex.mul_re]
  have him (x : EuclideanSpace ℂ J) : imPart (U x) = T (imPart x) := by
    apply PiLp.ext
    intro i
    change (∑ j, (A i j : ℂ) * x j).im = ∑ j, A i j * (x j).im
    simp [Complex.mul_im]
  change ‖U‖ = ‖T‖
  apply le_antisymm
  · apply U.opNorm_le_bound (norm_nonneg T)
    intro x
    have hl := pow_le_pow_left₀ (norm_nonneg _) (T.le_opNorm (rePart x)) 2
    have hr := pow_le_pow_left₀ (norm_nonneg _) (T.le_opNorm (imPart x)) 2
    have hs : ‖U x‖^2 ≤ (‖T‖*‖x‖)^2 := by
      rw [norm_split (U x), hre, him, mul_pow, norm_split x, mul_add]
      simpa only [mul_pow] using add_le_add hl hr
    nlinarith [norm_nonneg (U x), mul_nonneg (norm_nonneg T) (norm_nonneg x)]
  · apply T.opNorm_le_bound (norm_nonneg U)
    intro x
    have he : U (embed x) = embed (T x) := by
      apply PiLp.ext
      intro i
      change ∑ j, (A i j : ℂ) * (x j : ℂ) = ((∑ j, A i j * x j : ℝ) : ℂ)
      simp
    have hb := U.le_opNorm (embed x)
    simpa only [he, norm_embed] using hb

end
end AnisotropicBarriers.SongEndpoint

open Matrix
open scoped BigOperators ComplexOrder Matrix.Norms.L2Operator
namespace AnisotropicBarriers.SongEndpoint
noncomputable section
local instance (α : Type*) : DecidableEq α := Classical.decEq α
variable {m k h : ℕ}

def coefficient (g : EndpointGroupIndex m k h) : Matrix (endpointVertices m k h) (endpointVertices m k h) ℂ :=
  (endpointIncidenceMatrix g).map Complex.ofReal

theorem coefficient_outer (g : EndpointGroupIndex m k h) :
    coefficient g = Matrix.vecMulVec (fun i => (endpointIndicator g i : ℂ))
      (star fun i => (endpointIndicator g i : ℂ)) := by
  ext i j
  simp [coefficient, endpointIncidenceMatrix, Matrix.vecMulVec_apply]

theorem coefficient_psd_rank (g : EndpointGroupIndex m k h) :
    (coefficient g).PosSemidef ∧ (coefficient g).rank = 1 := by
  have hupper : (coefficient g).rank ≤ 1 := by rw [coefficient_outer]; exact Matrix.rank_vecMulVec_le _ _
  let f (_ : Fin 1) := g.1.val
  have hone : (coefficient g).submatrix f f = 1 := by
    ext i j
    fin_cases i
    fin_cases j
    simp [coefficient, Matrix.submatrix, endpointIncidenceMatrix, Matrix.vecMulVec_apply, endpointIndicator, f, endpointGroup]
  have hlower := Matrix.rank_submatrix_le (coefficient g) f f
  rw [hone, Matrix.rank_one, Fintype.card_fin] at hlower
  exact ⟨coefficient_outer g ▸ Matrix.posSemidef_vecMulVec_self_star _, le_antisymm hupper hlower⟩

/-- The centered discrepancy of the real scalar laws acting on the complexified coefficients. -/
def draw (ε : EndpointGroupIndex m k h → ℝ) : Matrix (endpointVertices m k h) (endpointVertices m k h) ℂ :=
  ∑ g, ((ε g - finiteLawMean songFairLaw : ℝ) : ℂ) • coefficient g

theorem draw_eq (ε : EndpointGroupIndex m k h → ℝ) :
    draw ε = (endpointSignedCovariance ε).map Complex.ofReal := by
  ext i j
  simp [draw, endpointSignedCovariance, songFairLaw_mean, coefficient, Matrix.sum_apply, Matrix.smul_apply]

theorem draw_norm (ε : EndpointGroupIndex m k h → ℝ) : ‖draw ε‖ = ‖endpointSignedCovariance ε‖ := by
  rw [draw_eq, norm_complexify]

/-- The actual complex variance sum, with the variance of the given scalar law on each coefficient. -/
def variance (m k h : ℕ) : Matrix (endpointVertices m k h) (endpointVertices m k h) ℂ :=
  ∑ g : EndpointGroupIndex m k h,
    ((finiteLawExpect songFairLaw (fun z => (z - finiteLawMean songFairLaw)^2) : ℝ) : ℂ) • (coefficient g)^2

theorem variance_eq : variance m k h = (endpointVarianceMatrix m k h).map Complex.ofReal := by
  let φ : Matrix (endpointVertices m k h) (endpointVertices m k h) ℝ →+*
      Matrix (endpointVertices m k h) (endpointVertices m k h) ℂ := Complex.ofRealHom.mapMatrix
  change _ = φ (endpointVarianceMatrix m k h)
  unfold variance
  rw [songFairLaw_variance]
  simp only [Complex.ofReal_one, one_smul, endpointVarianceMatrix,
    map_sum, map_mul, pow_two]
  rfl

theorem variance_norm : ‖variance m k h‖ = endpointVarianceSquared m k h := by
  rw [variance_eq, norm_complexify]
  rfl

theorem product_weight (n : ℕ) (ε : EndpointGroupIndex (n^3) (n+1) n → ℝ) :
    (songProductLaw n).weights ε = ∏ g, (if ε g = 1 ∨ ε g = -1 then (1/2 : ℝ) else 0) := by
  simp only [songProductLaw, finiteLawProduct_weights, songFairLaw_weight]

theorem minimum_le (n : ℕ) (ε : EndpointGroupIndex (n^3) (n+1) n → ℝ)
    (hε : ε ∈ finiteLawSupport (songProductLaw n)) : songSupportMinimum n ≤ ‖endpointSignedCovariance ε‖ := by
  apply Finset.min'_le
  exact Finset.mem_image.mpr ⟨ε, hε, rfl⟩

theorem complex_minimum (n : ℕ) :
    IsLeast ((fun ε : EndpointGroupIndex (n^3) (n+1) n → ℝ => ‖draw ε‖) '' ↑(finiteLawSupport (songProductLaw n))) (songSupportMinimum n) := by
  obtain ⟨ε, hε, hm⟩ := songSupportMinimum_attained n
  refine ⟨⟨ε, hε, (draw_norm ε).trans hm.symm⟩, ?_⟩
  rintro _ ⟨η, hη, rfl⟩
  exact (minimum_le n η hη).trans_eq (draw_norm η).symm

end
end AnisotropicBarriers.SongEndpoint

open Matrix
open scoped BigOperators Matrix.Norms.L2Operator ComplexOrder
namespace AnisotropicBarriers
noncomputable section
local instance (α : Type*) : DecidableEq α := Classical.decEq α
open SongEndpoint

/-- The real construction and its complexification on exactly the same independent sign support. -/
structure SongLowerWitness (c : ℝ) (n : ℕ) : Prop where
  positiveDepth : 0 < n
  realCoefficients : ∀ g : EndpointGroupIndex (n^3) (n+1) n,
    (endpointIncidenceMatrix g).PosSemidef ∧ (endpointIncidenceMatrix g).rank = 1
  complexCoefficients : ∀ g : EndpointGroupIndex (n^3) (n+1) n,
    (coefficient g).PosSemidef ∧ (coefficient g).rank = 1
  mean : finiteLawMean songFairLaw = 0
  varianceOne : finiteLawExpect songFairLaw (fun z => (z - finiteLawMean songFairLaw)^2) = 1
  productWeights : ∀ ε, (songProductLaw n).weights ε =
    ∏ g, (if ε g = 1 ∨ ε g = -1 then (1/2 : ℝ) else 0)
  support : ∀ ε, ε ∈ finiteLawSupport (songProductLaw n) ↔ ∀ g, ε g = 1 ∨ ε g = -1
  positiveVariance : 0 < endpointVarianceSquared (n^3) (n+1) n
  positiveDeviation : 0 < endpointVarianceValue (n^3) (n+1) n
  realVariance : (endpointVarianceValue (n^3) (n+1) n)^2 =
    ‖∑ g : EndpointGroupIndex (n^3) (n+1) n,
      (finiteLawExpect songFairLaw (fun z => (z - finiteLawMean songFairLaw)^2)) • (endpointIncidenceMatrix g)^2‖
  complexVariance : ‖variance (n^3) (n+1) n‖ = endpointVarianceSquared (n^3) (n+1) n
  discrepancyNorm : ∀ ε : EndpointGroupIndex (n^3) (n+1) n → ℝ, ‖draw ε‖ = ‖endpointSignedCovariance ε‖
  realMinimum : IsLeast ((fun ε : EndpointGroupIndex (n^3) (n+1) n → ℝ => ‖endpointSignedCovariance ε‖) ''
    ↑(finiteLawSupport (songProductLaw n))) (songSupportMinimum n)
  complexMinimum : IsLeast ((fun ε : EndpointGroupIndex (n^3) (n+1) n → ℝ => ‖draw ε‖) ''
    ↑(finiteLawSupport (songProductLaw n))) (songSupportMinimum n)
  strictReal : c * endpointVarianceValue (n^3) (n+1) n < songSupportMinimum n
  strictComplex : c * Real.sqrt ‖variance (n^3) (n+1) n‖ < songSupportMinimum n

/-- Every constant strictly between zero and two is beaten by the attained support minimum
of a finite real rank-one positive semidefinite family with ordinary fair-sign variance.
Embedding the family into complex Euclidean space preserves its variance and every signing norm. -/
theorem songLower (c : ℝ) (hc : 0 < c) (hc2 : c < 2) : ∃ n, SongLowerWitness c n := by
  obtain ⟨n, hn, hσ, hD, hmean, hvar, hsupp, hstrict⟩ := songLower_real c hc hc2
  have hv := endpointVariance (n^3) (n+1) n (pow_pos hn 3) (by omega) hn
  refine ⟨n, ⟨hn, hD, coefficient_psd_rank, hmean, hvar, product_weight n, hsupp, hv.2.2.1, hσ, ?_,
    variance_norm, draw_norm, ?_, complex_minimum n, hstrict, ?_⟩⟩
  · simp only [songFairLaw_variance, one_smul]
    exact hv.1
  · simpa only [draw_norm] using complex_minimum n
  · rw [variance_norm]
    exact hstrict

/-- In particular a strictly positive prescribed constant has a nonempty family of witnesses. -/
theorem songLower_positive_witness : ∃ n, SongLowerWitness 1 n := songLower 1 (by norm_num) (by norm_num)

end
end AnisotropicBarriers
