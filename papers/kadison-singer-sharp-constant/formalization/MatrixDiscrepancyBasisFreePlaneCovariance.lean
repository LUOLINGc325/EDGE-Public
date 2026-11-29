import MatrixDiscrepancyHermitianAffinePlaneSupport
import MatrixDiscrepancyPlaneVarianceAndIndependentCopyFormula
import MatrixDiscrepancyPairedDeterminantAndCovariance

open Matrix
open scoped BigOperators

namespace AnisotropicBarriers

variable {ι : Type*} [Fintype ι] [DecidableEq ι]

/-- Multiplication through two rank-one operators produces the matrix
sesquilinear coefficient with the correct order of its arguments. -/
theorem rankOne_mul_sandwich (G : Matrix ι ι ℂ) (u v : ι → ℂ) :
    rankOneMatrix u u * G * rankOneMatrix v v =
      matrixSesquilinear G u v • rankOneMatrix u v := by
  simp only [rankOneMatrix, matrixSesquilinear]
  rw [Matrix.mul_assoc, Matrix.mul_vecMulVec, Matrix.vecMulVec_mul_vecMulVec]
  ext i j
  simp [Matrix.vecMulVec_apply, mul_comm, mul_left_comm, mul_assoc]

/-- The trace through a rank-one operator is its quadratic coefficient. -/
theorem rankOne_trace (G : Matrix ι ι ℂ) (u : ι → ℂ) :
    Matrix.trace (rankOneMatrix u u * G) = matrixSesquilinear G u u := by
  rw [Matrix.trace_mul_comm]
  simp only [rankOneMatrix, Matrix.mul_vecMulVec, Matrix.trace_vecMulVec, matrixSesquilinear]
  exact dotProduct_comm _ _

/-- Exact algebraic basis-free identity; no Hermitian assumption on G is needed. -/
theorem rankTwo_covariance_identity (G : Matrix ι ι ℂ) (l r : ι → ℂ) :
    let P := rankOneMatrix l l + rankOneMatrix r r
    Matrix.trace (P * G) • P - P * G * P =
      matrixSesquilinear G r r • rankOneMatrix l l +
      matrixSesquilinear G l l • rankOneMatrix r r -
      matrixSesquilinear G l r • rankOneMatrix l r -
      matrixSesquilinear G r l • rankOneMatrix r l := by
  dsimp only
  simp only [Matrix.add_mul, Matrix.mul_add, Matrix.trace_add, rankOne_trace,
    rankOne_mul_sandwich, add_smul, smul_add]
  abel

/-- The two orthonormal frame vectors; in low dimension they are unused. -/
noncomputable def planeAxis (L : planeLaw ι) (a : Fin 2) : ι → ℂ :=
  if hd : L.dimension = 2 then fun i => L.frame i ((finCongr hd).symm a) else 0

theorem planeProjection_eq_rankTwo (L : planeLaw ι) (hd : L.dimension = 2) :
    planeProjection L = rankOneMatrix (planeAxis L 0) (planeAxis L 0) +
      rankOneMatrix (planeAxis L 1) (planeAxis L 1) := by
  ext i j
  simp only [planeProjection, Matrix.mul_apply, Matrix.conjTranspose_apply]
  have hsum : (∑ k : Fin L.dimension, L.frame i k * star (L.frame j k)) =
      ∑ k : Fin 2, L.frame i ((finCongr hd).symm k) * star (L.frame j ((finCongr hd).symm k)) := by
    exact Fintype.sum_equiv (finCongr hd) _ _ (by intro k; simp)
  rw [hsum, Fin.sum_univ_two]
  simp [planeAxis, hd, rankOneMatrix, Matrix.vecMulVec_apply]

/-- The selected vectors form an orthonormal basis for each actual two-plane. -/
theorem planeAxis_orthonormal (L : planeLaw ι) (hd : L.dimension = 2) (a b : Fin 2) :
    star (planeAxis L a) ⬝ᵥ planeAxis L b = if a = b then 1 else 0 := by
  have h := congrFun (congrFun L.frame_orthonormal ((finCongr hd).symm a)) ((finCongr hd).symm b)
  simpa [planeAxis, hd, Matrix.mul_apply, Matrix.conjTranspose_apply, dotProduct,
    Matrix.one_apply, (finCongr hd).symm.injective.eq_iff] using h

/-- Basis-free covariance for the actual collection of plane laws. -/
noncomputable def planeCovarianceMap {Λ : Type*} [Fintype Λ]
    (L : Λ → planeLaw ι) (G : Matrix ι ι ℂ) : Matrix ι ι ℂ :=
  ∑ a, (planeVarianceValue (L a) : ℂ) •
    (Matrix.trace (planeProjection (L a) * G) • planeProjection (L a) -
      planeProjection (L a) * G * planeProjection (L a))

/-- The basis-free covariance is exactly the pair covariance of §1,
with the actual variances and zero weight in dimensions below two. -/
theorem planeCovariance {Λ : Type*} [Fintype Λ] (L : Λ → planeLaw ι)
    (G : Matrix ι ι ℂ) :
    planeCovarianceMap L G = pairCovariance (fun a => planeAxis (L a) 0)
      (fun a => planeAxis (L a) 1) (fun a => planeVarianceValue (L a)) G := by
  unfold planeCovarianceMap pairCovariance
  apply Finset.sum_congr rfl
  intro a ha
  by_cases hd : (L a).dimension = 2
  · have h := rankTwo_covariance_identity G (planeAxis (L a) 0) (planeAxis (L a) 1)
    dsimp only at h
    rw [planeProjection_eq_rankTwo (L a) hd]
    rw [h]
  · have hlt : (L a).dimension < 2 := by have := (L a).dimension_le_two; omega
    simp [planeVariance_low_dimension (L a) hlt]

/-- Rotate coordinates of an existing law by a unitary matrix. -/
noncomputable def planeChangeFrame (L : planeLaw ι)
    (U : Matrix.unitaryGroup (Fin L.dimension) ℂ) : planeLaw ι where
  law := L.law
  dimension := L.dimension
  dimension_le_two := L.dimension_le_two
  frame := L.frame * (U : Matrix (Fin L.dimension) (Fin L.dimension) ℂ)
  frame_orthonormal := by
    have hu : (U : Matrix (Fin L.dimension) (Fin L.dimension) ℂ)ᴴ * U = 1 := by
      simpa only [Matrix.star_eq_conjTranspose] using Unitary.coe_star_mul_self U
    calc
      _ = (U : Matrix (Fin L.dimension) (Fin L.dimension) ℂ)ᴴ *
          (L.frameᴴ * L.frame) * (U : Matrix (Fin L.dimension) (Fin L.dimension) ℂ) := by simp only [Matrix.conjTranspose_mul, Matrix.mul_assoc]
      _ = 1 := by rw [L.frame_orthonormal, Matrix.mul_one, hu]
  affine_support := by
    intro Y hY Z hZ
    have hp := planeProjection_changeFrame L U
    change ((L.frame * (U : Matrix (Fin L.dimension) (Fin L.dimension) ℂ)) * (L.frame * (U : Matrix (Fin L.dimension) (Fin L.dimension) ℂ))ᴴ) * (Y.val - Z.val) *
      ((L.frame * (U : Matrix (Fin L.dimension) (Fin L.dimension) ℂ)) * (L.frame * (U : Matrix (Fin L.dimension) (Fin L.dimension) ℂ))ᴴ) = Y.val - Z.val
    rw [hp]
    exact L.affine_support Y hY Z hZ

theorem planeChangeFrame_projection (L : planeLaw ι)
    (U : Matrix.unitaryGroup (Fin L.dimension) ℂ) :
    planeProjection (planeChangeFrame L U) = planeProjection L := by
  exact planeProjection_changeFrame L U

theorem planeChangeFrame_centered (L : planeLaw ι)
    (U : Matrix.unitaryGroup (Fin L.dimension) ℂ) (Y : matrixModel ι) :
    planeCentered (planeChangeFrame L U) Y = planeCentered L Y := rfl

theorem planeChangeFrame_restricted_det (L : planeLaw ι)
    (U : Matrix.unitaryGroup (Fin L.dimension) ℂ) (A : Matrix ι ι ℂ) :
    (planeRestrict (planeChangeFrame L U) A).det = (planeRestrict L A).det := by
  exact planeDet_changeFrame L A U

/-- The actual variance is unchanged by a unitary change of plane frame. -/
theorem planeChangeFrame_variance (L : planeLaw ι)
    (U : Matrix.unitaryGroup (Fin L.dimension) ℂ) :
    planeVarianceValue (planeChangeFrame L U) = planeVarianceValue L := by
  by_cases hd : L.dimension = 2
  · simp only [planeVarianceValue, show (planeChangeFrame L U).dimension = 2 from hd,
      dite_true, hd]
    congr 1
    unfold finiteLawExpect
    apply Finset.sum_congr rfl
    intro Y hY
    change L.law.weights Y • (planeRestrict (planeChangeFrame L U)
      (planeCentered (planeChangeFrame L U) Y)).det.re =
      L.law.weights Y • (planeRestrict L (planeCentered L Y)).det.re
    rw [planeChangeFrame_centered, planeChangeFrame_restricted_det]
  · have hlt : L.dimension < 2 := by have := L.dimension_le_two; omega
    rw [planeVariance_low_dimension L hlt,
      planeVariance_low_dimension (planeChangeFrame L U) hlt]

theorem planeChangeFrame_condition (L : planeLaw ι)
    (U : Matrix.unitaryGroup (Fin L.dimension) ℂ) (hc : planeCondition L) :
    planeCondition (planeChangeFrame L U) := by
  intro hd Y hY Z hZ
  change (planeRestrict (planeChangeFrame L U) (Y.val - Z.val)).det.re ≤ 0
  rw [planeChangeFrame_restricted_det]
  exact hc hd Y hY Z hZ

/-- The covariance map is invariant under independent unitary changes of
coordinates on each law's plane. -/
theorem planeCovariance_changeFrame {Λ : Type*} [Fintype Λ] (L : Λ → planeLaw ι)
    (U : ∀ a, Matrix.unitaryGroup (Fin (L a).dimension) ℂ) (G : Matrix ι ι ℂ) :
    planeCovarianceMap (fun a => planeChangeFrame (L a) (U a)) G = planeCovarianceMap L G := by
  simp [planeCovarianceMap, planeChangeFrame_projection, planeChangeFrame_variance]

theorem planePairDet_self (L : planeLaw ι) (hd : L.dimension = 2)
    (Y : matrixModel ι) : planePairDet L (Y,Y) = 0 := by
  letI : Nonempty (Fin L.dimension) := ⟨(finCongr hd).symm 0⟩
  unfold planePairDet planeRestrict
  simp only [sub_self, Matrix.mul_zero, Matrix.zero_mul, Matrix.det_zero, Complex.zero_re]

/-- Deterministic laws contribute zero, including in actual two-planes. -/
theorem planeVariance_dirac (O : matrixModel ι) (k : ℕ) (hk : k ≤ 2)
    (J : Matrix ι (Fin k) ℂ) (hJ : Jᴴ * J = 1) :
    planeVarianceValue (planeDirac O k hk J hJ) = 0 := by
  by_cases hd : k = 2
  · let L := planeDirac O k hk J hJ
    have hdL : L.dimension = 2 := hd
    have hs : finiteLawSupport L.law = {O} := by
      simp [L, planeDirac, finiteLawSupport, Convexity.StdSimplex.single]
    change planeVarianceValue L = 0
    rw [planeVariance_independent L hdL, finiteLawIndependentPair_expect, hs]
    simp only [Finset.sum_singleton, planePairDet_self L hdL, mul_zero]
  · have hlt : k < 2 := by omega
    exact planeVariance_low_dimension _ hlt

/-- Two actual two-plane laws may overlap in a nonzero direction, and their
zero variances are handled without discarding either plane. -/
theorem overlapping_zero_variance_witness :
    ∃ L₀ L₁ : planeLaw (Fin 3),
      L₀.dimension = 2 ∧ L₁.dimension = 2 ∧
      planeAxis L₀ 1 = planeAxis L₁ 0 ∧ planeAxis L₀ 1 ≠ 0 ∧
      planeVarianceValue L₀ = 0 ∧ planeVarianceValue L₁ = 0 := by
  let J₀ : Matrix (Fin 3) (Fin 2) ℂ := fun i j => if i.val = j.val then 1 else 0
  let J₁ : Matrix (Fin 3) (Fin 2) ℂ := fun i j => if i.val = j.val + 1 then 1 else 0
  have h₀ : J₀ᴴ * J₀ = 1 := by
    ext i j
    change (∑ k : Fin 3, star (J₀ k i) * J₀ k j) = (1 : Matrix (Fin 2) (Fin 2) ℂ) i j
    fin_cases i <;> fin_cases j <;>
      norm_num [J₀, Matrix.one_apply, Fin.sum_univ_three]
  have h₁ : J₁ᴴ * J₁ = 1 := by
    ext i j
    change (∑ k : Fin 3, star (J₁ k i) * J₁ k j) = (1 : Matrix (Fin 2) (Fin 2) ℂ) i j
    fin_cases i <;> fin_cases j <;>
      norm_num [J₁, Matrix.one_apply, Fin.sum_univ_three]
  let O : matrixModel (Fin 3) := ⟨0, Matrix.isHermitian_zero⟩
  let L₀ := planeDirac O 2 (by decide) J₀ h₀
  let L₁ := planeDirac O 2 (by decide) J₁ h₁
  refine ⟨L₀, L₁, rfl, rfl, ?_, ?_, planeVariance_dirac O 2 (by decide) J₀ h₀,
    planeVariance_dirac O 2 (by decide) J₁ h₁⟩
  · funext i
    change J₀ i 1 = J₁ i 0
    fin_cases i <;> norm_num [J₀, J₁]
  · intro heq
    have h := congrFun heq 1
    change J₀ 1 1 = 0 at h
    norm_num [J₀] at h

/-- The two cross coefficients are exact complex conjugates for Hermitian G. -/
theorem planeCovariance_cross_conjugate (G : Matrix ι ι ℂ) (hG : G.IsHermitian)
    (l r : ι → ℂ) : star (matrixSesquilinear G l r) = matrixSesquilinear G r l := by
  exact hG.star_dotProduct_mulVec_comm l r

/-- Scaling all actual variances scales the covariance by the same scalar. -/
theorem pairCovariance_scale_weights {Λ : Type*} [Fintype Λ]
    (l r : Λ → ι → ℂ) (w : Λ → ℝ) (c : ℝ) (G : Matrix ι ι ℂ) :
    pairCovariance l r (fun a => c * w a) G = (c : ℂ) • pairCovariance l r w G := by
  simp only [pairCovariance, Complex.ofReal_mul, mul_smul, Finset.smul_sum]

end AnisotropicBarriers
