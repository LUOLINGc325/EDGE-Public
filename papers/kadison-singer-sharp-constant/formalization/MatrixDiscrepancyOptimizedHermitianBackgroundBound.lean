import MatrixDiscrepancyOriginalSupportPlaneSelection
import MatrixDiscrepancyCovarianceSquareAndCompression
import MatrixDiscrepancyBasisFreePlaneCovariance
import MatrixDiscrepancyHermitianSpacesAndLoewnerOrder
import MatrixDiscrepancyLargestRootAtAnOriginalSupportLeaf
import Mathlib.Analysis.Matrix.Order

open Matrix
open scoped BigOperators ComplexOrder MatrixOrder
namespace AnisotropicBarriers
noncomputable section
variable {ι : Type*} [Fintype ι] [DecidableEq ι] [Nonempty ι]

/-- The largest eigenvalue gives the exact semidefinite scalar ceiling. -/
theorem largestEigen_ceiling (B : matrixModel ι) :
    ((matrixLargestEigenvalue B : ℂ) • (1 : Matrix ι ι ℂ) - B.val).PosSemidef := by
  let t := matrixLargestEigenvalue B
  have hs : IsSelfAdjoint (algebraMap ℝ (Matrix ι ι ℂ) t - B.val) := by
    apply IsSelfAdjoint.sub _ B.property.isSelfAdjoint
    simp [IsSelfAdjoint, Algebra.algebraMap_eq_smul_one, star_smul]
  have hp : 0 ≤ algebraMap ℝ (Matrix ι ι ℂ) t - B.val := by
    apply (StarOrderedRing.nonneg_iff_spectrum_nonneg (R := ℝ) _ hs).2
    rw [← spectrum.singleton_sub_eq]
    intro z hz
    obtain ⟨a, ha, b, hb, rfl⟩ := hz
    have ha' : a = t := Set.mem_singleton_iff.mp ha
    subst a
    have hb' := (matrixLargestEigenvalue_isGreatest B).2 hb
    linarith
  simpa [Algebra.algebraMap_eq_smul_one,t] using Matrix.nonneg_iff_posSemidef.mp hp

/-- A strict scalar ceiling lies strictly above the actual largest eigenvalue. -/
theorem largestEigen_lt_of_posDef (B : matrixModel ι) (t : ℝ)
    (h : ((t : ℂ) • (1 : Matrix ι ι ℂ) - B.val).PosDef) :
    matrixLargestEigenvalue B < t := by
  let e : Fin (Fintype.card ι) ≃ ι := Fintype.equivOfCardEq (Fintype.card_fin _)
  let j : ι := e ⟨0, Fintype.card_pos⟩
  let u := B.property.eigenvectorBasis j
  have hu : ‖u‖ = 1 := B.property.eigenvectorBasis.orthonormal.norm_eq_one j
  have hj : B.property.eigenvalues j = matrixLargestEigenvalue B := by
    simp [j, e, Matrix.IsHermitian.eigenvalues, matrixLargestEigenvalue]
  have heig : B.val *ᵥ WithLp.ofLp u = matrixLargestEigenvalue B • WithLp.ofLp u := by
    simpa only [hj] using B.property.mulVec_eigenvectorBasis j
  have hu0 : WithLp.ofLp u ≠ 0 := by
    intro hz
    have : u = 0 := (WithLp.ofLp_injective 2) (by simpa using hz)
    simp [this] at hu
  have hq := h.dotProduct_mulVec_pos hu0
  have hq' := (Complex.pos_iff.mp hq).1
  have hn : star (WithLp.ofLp u) ⬝ᵥ WithLp.ofLp u = 1 := by
    calc
      _ = inner ℂ u u := by rw [EuclideanSpace.inner_eq_star_dotProduct, dotProduct_comm]
      _ = 1 := by simp [hu]
  simp [Matrix.sub_mulVec, dotProduct_sub, Matrix.smul_mulVec, heig, hn] at hq'
  linarith

variable {Λ : Type*} [Fintype Λ]

/-- A positive probe for the actual plane covariance map. -/
abbrev DriftProbe := {G : matrixModel ι // G.val.PosDef}

/-- The actual deterministic cost matrix in (10). -/
def driftCostMatrix (L : Λ → planeLaw ι) (H₀ : matrixModel ι) (G : DriftProbe (ι := ι)) : matrixModel ι := by
  have hc : (planeCovarianceMap L G.val.val).IsHermitian := by
    rw [planeCovariance]
    exact covarianceHermitian _ _ _ _ G.val.property
  exact ⟨H₀.val + G.val.val⁻¹ + planeCovarianceMap L G.val.val,
    (H₀.property.add G.val.property.inv).add hc⟩

/-- Actual Hermitian sample with its original centered plane values. -/
def driftSample (L : Λ → planeLaw ι) (H₀ : matrixModel ι) (y : Λ → matrixModel ι) : matrixModel ι :=
  ⟨H₀.val + ∑ i, planeCentered (L i) (y i),
    H₀.property.add (isSelfAdjoint_sum _ (fun i _ => planeCentered_hermitian (L i) (y i)))⟩

 
def PlaneSelectionInput (L : Λ → planeLaw ι) : Prop :=
  ∀ (G : DriftProbe (ι := ι)) (A : matrixModel ι),
    (A.val - (G.val.val⁻¹ + planeCovarianceMap L G.val.val)).PosSemidef →
    ∃ y ∈ finiteLawSupport (planeIndependentLaw L),
      (A.val - ∑ i, planeCentered (L i) (y i)).PosDef

/-- For every probe the actual finite-support sample can be chosen strictly
below the largest eigenvalue of its deterministic cost matrix. -/
theorem driftProbe_selection (L : Λ → planeLaw ι) (H₀ : matrixModel ι)
    (hselect : PlaneSelectionInput L) (G : DriftProbe (ι := ι)) :
    ∃ y ∈ finiteLawSupport (planeIndependentLaw L),
      matrixLargestEigenvalue (driftSample L H₀ y) <
        matrixLargestEigenvalue (driftCostMatrix L H₀ G) := by
  let t := matrixLargestEigenvalue (driftCostMatrix L H₀ G)
  let A : matrixModel ι := ⟨(t : ℂ) • 1 - H₀.val, by
    apply Matrix.IsHermitian.sub _ H₀.property
    exact Matrix.isHermitian_one.smul (by simp [IsSelfAdjoint, Complex.star_def])⟩
  have hb : (A.val - (G.val.val⁻¹ + planeCovarianceMap L G.val.val)).PosSemidef := by
    have h := largestEigen_ceiling (driftCostMatrix L H₀ G)
    convert h using 1 <;> simp [A, driftCostMatrix, t] <;> abel
  obtain ⟨y,hy,hpos⟩ := hselect G A hb
  refine ⟨y,hy,?_⟩
  apply largestEigen_lt_of_posDef (driftSample L H₀ y) t
  convert hpos using 1 <;> simp [A,driftSample] <;> abel

/-- The support minimum is attained once, independently of the positive probe,
and is bounded by the infimum without assuming an optimizing probe exists. -/
theorem driftSupport_infimum (L : Λ → planeLaw ι) (H₀ : matrixModel ι)
    (hselect : PlaneSelectionInput L) :
    ∃ y ∈ finiteLawSupport (planeIndependentLaw L),
      (∀ z ∈ finiteLawSupport (planeIndependentLaw L),
        matrixLargestEigenvalue (driftSample L H₀ y) ≤ matrixLargestEigenvalue (driftSample L H₀ z)) ∧
      matrixLargestEigenvalue (driftSample L H₀ y) ≤
        sInf (Set.range fun G : DriftProbe (ι := ι) => matrixLargestEigenvalue (driftCostMatrix L H₀ G)) := by
  classical
  let S := finiteLawSupport (planeIndependentLaw L)
  obtain ⟨y,hy,hmin⟩ := S.exists_min_image
    (fun y => matrixLargestEigenvalue (driftSample L H₀ y)) (planeIndependentLaw L).support_weights_nonempty
  refine ⟨y,hy,hmin,?_⟩
  apply le_csInf
  · exact ⟨_,⟨⟨⟨1,Matrix.isHermitian_one⟩,Matrix.PosDef.one⟩,rfl⟩⟩
  · rintro v ⟨G,rfl⟩
    obtain ⟨z,hz,hstrict⟩ := driftProbe_selection L H₀ hselect G
    exact (hmin z hz).trans hstrict.le

end
end AnisotropicBarriers


namespace AnisotropicBarriers
open Matrix
open scoped BigOperators ComplexOrder MatrixOrder
noncomputable section
variable {ι Λ : Type*} [Fintype ι] [DecidableEq ι] [Nonempty ι] [Fintype Λ]

/-- Strict selection for every probe, and the attained original-support minimum
bounded by the infimum over all positive probes. -/
theorem driftBound (L : Λ → planeLaw ι) (H₀ : matrixModel ι)
    (hL : ∀ i, planeCondition (L i)) :
    (∀ G : DriftProbe (ι := ι), ∃ y ∈ finiteLawSupport (planeIndependentLaw L),
      matrixLargestEigenvalue (driftSample L H₀ y) < matrixLargestEigenvalue (driftCostMatrix L H₀ G)) ∧
    ∃ y ∈ finiteLawSupport (planeIndependentLaw L),
      (∀ z ∈ finiteLawSupport (planeIndependentLaw L),
        matrixLargestEigenvalue (driftSample L H₀ y) ≤ matrixLargestEigenvalue (driftSample L H₀ z)) ∧
      matrixLargestEigenvalue (driftSample L H₀ y) ≤
        sInf (Set.range fun G : DriftProbe (ι := ι) => matrixLargestEigenvalue (driftCostMatrix L H₀ G)) := by
  have hselect : PlaneSelectionInput L := by
    intro G A hb
    obtain ⟨y,hy,_,hp⟩ := planeSelection L G.val A hL G.property hb
    exact ⟨y,hy,hp⟩
  exact ⟨fun G => driftProbe_selection L H₀ hselect G, driftSupport_infimum L H₀ hselect⟩
end
end AnisotropicBarriers

namespace AnisotropicBarriers
open Matrix Filter
open scoped BigOperators ComplexOrder MatrixOrder Topology Matrix.Norms.L2Operator
noncomputable section
/-- The zero deterministic sample has strict costs tending to its exact optimum. -/
theorem drift_deterministic_approach :
    let L : Empty → planeLaw (Fin 1) := fun i => nomatch i
    let H : matrixModel (Fin 1) := ⟨0,Matrix.isHermitian_zero⟩
    ∃ G : ℕ → DriftProbe (ι := Fin 1),
      Tendsto (fun n => matrixLargestEigenvalue (driftCostMatrix L H (G n))) atTop (𝓝 0) ∧
      ∀ n, 0 < matrixLargestEigenvalue (driftCostMatrix L H (G n)) := by
  dsimp only
  let L : Empty → planeLaw (Fin 1) := fun i => nomatch i
  let H : matrixModel (Fin 1) := ⟨0,Matrix.isHermitian_zero⟩
  let G : ℕ → DriftProbe (ι := Fin 1) := fun n =>
    ⟨⟨((n+1 : ℕ) : ℂ) • 1, by
      apply Matrix.isHermitian_one.smul
      simp [IsSelfAdjoint]⟩,
      Matrix.PosDef.one.smul (by exact_mod_cast (show 0 < n+1 by omega))⟩
  have hc (n : ℕ) : matrixLargestEigenvalue (driftCostMatrix L H (G n)) =
      (((n+1 : ℕ) : ℝ))⁻¹ := by
    have hscalar : (driftCostMatrix L H (G n)).val = (((n+1 : ℕ) : ℂ)⁻¹) • 1 := by
      ext i j
      fin_cases i
      fin_cases j
      simp [driftCostMatrix, planeCovarianceMap, L, H, G, Matrix.one_apply]
    have hh : (((n+1 : ℕ) : ℂ)⁻¹) • (1 : Matrix (Fin 1) (Fin 1) ℂ) =
        algebraMap ℝ (Matrix (Fin 1) (Fin 1) ℂ) (((n+1 : ℕ) : ℝ)⁻¹) := by
      ext i j
      fin_cases i
      fin_cases j
      simp [Algebra.algebraMap_eq_smul_one, Complex.ofReal_inv]
    have he := (matrixLargestEigenvalue_isGreatest (driftCostMatrix L H (G n))).1
    rw [hscalar,hh, CFC.spectrum_algebraMap_eq] at he
    simpa using he
  refine ⟨G, ?_, ?_⟩
  · change Tendsto (fun n => matrixLargestEigenvalue (driftCostMatrix L H (G n))) atTop (𝓝 0)
    simp_rw [hc]
    simpa [one_div] using (tendsto_one_div_add_atTop_nhds_zero_nat (𝕜 := ℝ))
  · intro n
    change 0 < matrixLargestEigenvalue (driftCostMatrix L H (G n))
    rw [hc]
    positivity

/-- A deterministic zero sample attains the optimized bound, although no
finite positive probe has cost zero. -/
theorem drift_deterministic_equality :
    let L : Empty → planeLaw (Fin 1) := fun i => nomatch i
    let H : matrixModel (Fin 1) := ⟨0,Matrix.isHermitian_zero⟩
    (∀ y : Empty → matrixModel (Fin 1), matrixLargestEigenvalue (driftSample L H y) = 0) ∧
    sInf (Set.range fun G : DriftProbe (ι := Fin 1) => matrixLargestEigenvalue (driftCostMatrix L H G)) = 0 := by
  dsimp only
  let L : Empty → planeLaw (Fin 1) := fun i => nomatch i
  let H : matrixModel (Fin 1) := ⟨0,Matrix.isHermitian_zero⟩
  have hpos (G : DriftProbe (ι := Fin 1)) :
      0 < matrixLargestEigenvalue (driftCostMatrix L H G) := by
    let K := driftCostMatrix L H G
    have hk : K.val.PosDef := by
      change (driftCostMatrix L H G).val.PosDef
      simpa [driftCostMatrix,planeCovarianceMap,L,H] using G.property.inv
    have hm := (matrixLargestEigenvalue_isGreatest K).1
    rw [K.property.spectrum_real_eq_range_eigenvalues] at hm
    obtain ⟨i,hi⟩ := hm
    rw [← hi]
    exact hk.eigenvalues_pos i
  constructor
  · intro y
    let K := driftSample L H y
    have hK : K.val = 0 := by simp [K,driftSample,L,H]
    have hm := (matrixLargestEigenvalue_isGreatest K).1
    rw [hK, spectrum.zero_eq] at hm
    simpa using hm
  · obtain ⟨G,hlim,_⟩ := drift_deterministic_approach
    change Tendsto (fun n => matrixLargestEigenvalue (driftCostMatrix L H (G n))) atTop (𝓝 0) at hlim
    let S : Set ℝ := Set.range fun G : DriftProbe (ι := Fin 1) => matrixLargestEigenvalue (driftCostMatrix L H G)
    have hlower : BddBelow S := ⟨0, by rintro x ⟨G,rfl⟩; exact (hpos G).le⟩
    apply le_antisymm
    · apply ge_of_tendsto hlim
      filter_upwards with n
      exact csInf_le hlower ⟨G n,rfl⟩
    · apply le_csInf
      · exact ⟨_,⟨G 0,rfl⟩⟩
      · rintro x ⟨G,rfl⟩
        exact (hpos G).le

end
end AnisotropicBarriers
