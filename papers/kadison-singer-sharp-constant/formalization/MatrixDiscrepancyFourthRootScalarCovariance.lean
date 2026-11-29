import MatrixDiscrepancyFiniteOriginalSupportLawInterface
import MatrixDiscrepancyRectangularRankOneVarianceInterface
import MatrixDiscrepancyRectangularLawsSatisfyPlaneHypotheses
import Mathlib.Data.Fin.VecNotation

open scoped BigOperators

namespace AnisotropicBarriers

def fourPhaseAtom (k : Fin 4) : ℂ := ![1, -1, Complex.I, -Complex.I] k

noncomputable def fourPhaseIndexLaw : finiteLaw (Fin 4) :=
  finiteLawFromWeights (fun _ => (1 / 4 : ℝ)) (by intro i; norm_num)
    (by norm_num [Fin.sum_univ_four])

noncomputable def fourPhaseLaw : finiteLaw ℂ := fourPhaseIndexLaw.map fourPhaseAtom

lemma fourPhaseExpect {W : Type*} [AddCommMonoid W] [Module ℝ W] (f : ℂ → W) :
    finiteLawExpect fourPhaseLaw f =
      (1 / 4 : ℝ) • f 1 + (1 / 4 : ℝ) • f (-1) +
        (1 / 4 : ℝ) • f Complex.I + (1 / 4 : ℝ) • f (-Complex.I) := by
  classical
  rw [fourPhaseLaw]
  have hmap :
      finiteLawExpect (fourPhaseIndexLaw.map fourPhaseAtom) f =
        finiteLawExpect fourPhaseIndexLaw (fun k => f (fourPhaseAtom k)) := by
    exact Finsupp.sum_mapDomain_index (h := fun b (w : ℝ) => w • f b)
      (fun b => zero_smul ℝ (f b)) (fun b m n => add_smul m n (f b))
  rw [hmap]
  change fourPhaseIndexLaw.weights.sum (fun i w => w • f (fourPhaseAtom i)) = _
  rw [Finsupp.sum_fintype _ _ (fun i => zero_smul ℝ (f (fourPhaseAtom i))), Fin.sum_univ_four]
  simp [fourPhaseIndexLaw, finiteLawFromWeights, fourPhaseAtom]

theorem fourPhaseMoments :
    finiteLawMean fourPhaseLaw = (0 : ℂ) ∧
    finiteLawExpect fourPhaseLaw (fun z : ℂ => z.re) = (0 : ℝ) ∧
    finiteLawExpect fourPhaseLaw (fun z : ℂ => z.im) = (0 : ℝ) ∧
    finiteLawExpect fourPhaseLaw (fun z : ℂ => z.re ^ 2) = (1 / 2 : ℝ) ∧
    finiteLawExpect fourPhaseLaw (fun z : ℂ => z.im ^ 2) = (1 / 2 : ℝ) ∧
    finiteLawExpect fourPhaseLaw (fun z : ℂ => z.re * z.im) = (0 : ℝ) ∧
    finiteLawExpect fourPhaseLaw (fun z : ℂ => ‖z‖ ^ 2) = (1 : ℝ) := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_⟩
  · rw [finiteLawMean, fourPhaseExpect]
    simp
  all_goals norm_num [fourPhaseExpect, smul_eq_mul, Complex.I_re, Complex.I_im,
    Complex.neg_re, Complex.neg_im, Complex.norm_I]

theorem fourPhaseAtom_injective : Function.Injective fourPhaseAtom := by
  intro k j h
  fin_cases k <;> fin_cases j
  all_goals first
    | rfl
    | have hr := congrArg Complex.re h
      have hi := congrArg Complex.im h
      norm_num [fourPhaseAtom, Complex.I_re, Complex.I_im] at hr <;>
      norm_num [fourPhaseAtom, Complex.I_re, Complex.I_im] at hi

@[simp] theorem fourPhase_weight (k : Fin 4) :
    fourPhaseLaw.weights (fourPhaseAtom k) = (1/4 : ℝ) := by
  change Finsupp.mapDomain fourPhaseAtom fourPhaseIndexLaw.weights (fourPhaseAtom k) = _
  rw [Finsupp.mapDomain_apply_of_injective fourPhaseAtom_injective]
  simp [fourPhaseIndexLaw, finiteLawFromWeights]

theorem fourPhase_support :
    finiteLawSupport fourPhaseLaw = (Finset.univ : Finset (Fin 4)).image fourPhaseAtom := by
  classical
  let e : Fin 4 ↪ ℂ := ⟨fourPhaseAtom, fourPhaseAtom_injective⟩
  have h : fourPhaseIndexLaw.weights.support = Finset.univ := by
    ext i
    simp [fourPhaseIndexLaw, finiteLawFromWeights]
  change (Finsupp.mapDomain e fourPhaseIndexLaw.weights).support = _
  rw [Finsupp.support_mapDomain_embedding, h]
  exact (Finset.map_eq_image _ _)

theorem fourPhaseRectangleVariance {ι E F : Type*} [Fintype ι] [Fintype E] [Fintype F]
    (M : rectangleModel ι E F) (i : ι) (hlaw : M.law i = fourPhaseLaw) :
    rectangleVariance M i = 1 := by
  obtain ⟨hm, _, _, _, _, _, hv⟩ := fourPhaseMoments
  unfold rectangleVariance rectangleMean
  rw [hlaw, hm]
  simpa using hv

/-- The actual Hermitian dilation covariance has two half-weight contributions. -/
theorem fourPhaseDilationCovariance {ι E F : Type*} [Fintype ι] [Fintype E] [Fintype F]
    [DecidableEq E] [DecidableEq F]
    (M : rectangleModel ι E F) (i : ι) (hlaw : M.law i = fourPhaseLaw)
    (G : Matrix (E ⊕ F) (E ⊕ F) ℂ) :
    let D := RectanglePlaneCore.dilLinear M i
    finiteLawExpect (M.law i) (fun z => D z * G * D z) =
      (1/2 : ℝ) • (D 1 * G * D 1) + (1/2 : ℝ) • (D Complex.I * G * D Complex.I) := by
  dsimp only
  let D := RectanglePlaneCore.dilLinear M i
  change finiteLawExpect (M.law i) (fun z => D z * G * D z) = _
  rw [hlaw, fourPhaseExpect]
  simp only [map_neg, neg_mul, mul_neg, neg_neg]
  rw [← add_smul, add_assoc, ← add_smul]
  norm_num [D]

end AnisotropicBarriers
