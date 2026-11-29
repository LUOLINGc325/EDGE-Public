import MatrixDiscrepancyRectangularRankOneVarianceInterface
import MatrixDiscrepancyFiniteOriginalSupportLawInterface
import Mathlib.LinearAlgebra.Matrix.Notation

open Matrix
open scoped BigOperators ComplexOrder Matrix.Norms.L2Operator

namespace AnisotropicBarriers

noncomputable def projectorFairLaw (a : ℂ) : finiteLaw ℂ :=
  Convexity.StdSimplex.duple a (-a) (s := (1 / 2 : ℝ)) (t := (1 / 2 : ℝ))
    (by norm_num) (by norm_num) (by norm_num)

lemma projectorFair_expect {W : Type*} [AddCommMonoid W] [Module ℝ W]
    (a : ℂ) (f : ℂ → W) :
    finiteLawExpect (projectorFairLaw a) f =
      (1 / 2 : ℝ) • f a + (1 / 2 : ℝ) • f (-a) := by
  classical
  change ((Finsupp.single a (1/2 : ℝ) + Finsupp.single (-a) (1/2 : ℝ)).sum
    (fun b w => w • f b)) = _
  rw [Finsupp.sum_add_index' (h := fun b w => w • f b) (fun _ => zero_smul _ _)
    (fun b x y => add_smul x y (f b))]
  simp [Finsupp.sum_single_index]

lemma projectorFair_mean (a : ℂ) :
    finiteLawMean (projectorFairLaw a) = 0 := by
  dsimp [finiteLawMean]
  rw [projectorFair_expect]
  simp [smul_neg]

lemma projectorFair_energy (a : ℂ) :
    finiteLawExpect (projectorFairLaw a) (fun z => ‖z‖ ^ 2) = ‖a‖ ^ 2 := by
  rw [projectorFair_expect]
  simp only [norm_neg, smul_eq_mul]
  ring

noncomputable def projectorVector (i : Fin 3) : Fin 2 → ℂ :=
  let c : ℂ := ((Real.sqrt 2 : ℝ) : ℂ)⁻¹
  (![![(1 : ℂ), (0 : ℂ)], ![c, c], ![c, -c]] : Fin 3 → Fin 2 → ℂ) i

noncomputable def projectorAmplitude (i : Fin 3) : ℂ :=
  if i = 0 then (1 : ℂ) else ((Real.sqrt 2 : ℝ) : ℂ)

noncomputable def threeProjectorModel : rectangleModel (Fin 3) (Fin 2) (Fin 2) :=
  { left := projectorVector
    right := projectorVector
    law := fun i => projectorFairLaw (projectorAmplitude i) }

lemma threeProjector_variance (i : Fin 3) :
    rectangleVariance threeProjectorModel i = if i = 0 then 1 else 2 := by
  unfold rectangleVariance rectangleMean
  dsimp [threeProjectorModel]
  rw [projectorFair_mean]
  simp
  rw [projectorFair_energy]
  split_ifs with h
  · subst h
    simp [projectorAmplitude]
  · simp only [projectorAmplitude, ite_eq_right h]
    rw [Complex.norm_real, Real.norm_eq_abs, abs_of_nonneg (Real.sqrt_nonneg 2),
      Real.sq_sqrt (by norm_num)]

noncomputable def threeProjectorMatrix (i : Fin 3) : Matrix (Fin 2) (Fin 2) ℂ :=
  (![!![(1 : ℂ), (0 : ℂ); (0 : ℂ), (0 : ℂ)],
     !![(1 / 2 : ℂ), (1 / 2 : ℂ); (1 / 2 : ℂ), (1 / 2 : ℂ)],
     !![(1 / 2 : ℂ), -(1 / 2 : ℂ); -(1 / 2 : ℂ), (1 / 2 : ℂ)]] :
      Fin 3 → Matrix (Fin 2) (Fin 2) ℂ) i

theorem threeProjector_coefficient (i : Fin 3) :
    rectangleCoefficient threeProjectorModel i = threeProjectorMatrix i := by
  let c : ℂ := ((Real.sqrt 2 : ℝ) : ℂ)⁻¹
  have hcStar : star c = c := by
    simp [c, star_inv₀, Complex.star_def, Complex.conj_ofReal]
  have hcSq : c * c = (1 / 2 : ℂ) := by
    dsimp only [c]
    rw [← pow_two, inv_pow, ← Complex.ofReal_pow, Real.sq_sqrt (by norm_num)]
    norm_num
  have hcStar' : star (((Real.sqrt 2 : ℝ) : ℂ)⁻¹) = ((Real.sqrt 2 : ℝ) : ℂ)⁻¹ := by
    simpa only [c] using hcStar
  have hcSq' : ((Real.sqrt 2 : ℝ) : ℂ)⁻¹ * ((Real.sqrt 2 : ℝ) : ℂ)⁻¹ =
      (1 / 2 : ℂ) := by
    simpa only [c] using hcSq
  ext a b
  fin_cases i <;> fin_cases a <;> fin_cases b <;>
    simp [rectangleCoefficient, threeProjectorModel, projectorVector,
      threeProjectorMatrix, hcStar', hcSq']

theorem threeProjector_hermitian (i : Fin 3) :
    (threeProjectorMatrix i).IsHermitian := by
  apply Matrix.IsHermitian.ext
  intro a b
  fin_cases i <;> fin_cases a <;> fin_cases b <;> norm_num [threeProjectorMatrix]

theorem threeProjector_psd (i : Fin 3) : (threeProjectorMatrix i).PosSemidef := by
  rw [← threeProjector_coefficient]
  exact Matrix.posSemidef_vecMulVec_self_star (projectorVector i)

theorem threeProjector_idempotent (i : Fin 3) :
    threeProjectorMatrix i * threeProjectorMatrix i = threeProjectorMatrix i := by
  ext a b
  fin_cases i <;> fin_cases a <;> fin_cases b <;>
    norm_num [threeProjectorMatrix, Matrix.mul_apply, Fin.sum_univ_two]

theorem threeProjector_rank (i : Fin 3) : (threeProjectorMatrix i).rank = 1 := by
  apply le_antisymm
  · rw [← threeProjector_coefficient]
    exact Matrix.rank_vecMulVec_le (projectorVector i) (star (projectorVector i))
  · let f : Fin 1 → Fin 2 := fun _ => 0
    have hd : ((threeProjectorMatrix i).submatrix f f).det ≠ 0 := by
      fin_cases i <;> norm_num [Matrix.det_fin_one, Matrix.submatrix_apply, f, threeProjectorMatrix]
    have he := Matrix.rank_submatrix_le (threeProjectorMatrix i) f f
    rw [Matrix.rank_of_det_ne_zero hd, Fintype.card_fin] at he
    exact he

theorem threeProjector_phi_diagonal (u v : ℂ) :
    rectanglePhi threeProjectorModel (Matrix.diagonal ![u,v]) =
      Matrix.diagonal ![2*u+v,u+v] := by
  have h2 : (starRingEnd ℂ) (2:ℂ) = 2 := map_ofNat (starRingEnd ℂ) 2
  ext a b
  fin_cases a <;> fin_cases b <;>
    simp [rectanglePhi, threeProjector_variance, threeProjector_coefficient, threeProjectorMatrix,
      Fin.sum_univ_three, Matrix.mul_apply, Matrix.vecMul_apply, dotProduct, Matrix.conjTranspose_apply, Fin.sum_univ_two,
      Matrix.diagonal_apply, Complex.real_smul, h2] <;> ring

theorem threeProjector_phiAdjoint (G : Matrix (Fin 2) (Fin 2) ℂ) :
    rectanglePhiAdjoint threeProjectorModel G = rectanglePhi threeProjectorModel G := by
  simp only [rectanglePhiAdjoint, rectanglePhi, threeProjector_coefficient,
    fun i => (threeProjector_hermitian i).eq]

theorem threeProjector_marginal :
    ‖rectanglePhi threeProjectorModel (1 : Matrix (Fin 2) (Fin 2) ℂ)‖ = 3 := by
  have hI : (1 : Matrix (Fin 2) (Fin 2) ℂ) = Matrix.diagonal ![1,1] := by
    ext a b
    fin_cases a <;> fin_cases b <;> norm_num [Matrix.one_apply, Matrix.diagonal_apply]
  rw [hI, threeProjector_phi_diagonal, Matrix.l2_opNorm_diagonal]
  change ‖(![2*1+1,1+1] : Fin 2 → ℂ)‖ = (3 : ℝ)
  apply le_antisymm
  · apply (pi_norm_le_iff_of_nonneg (by norm_num : (0 : ℝ) ≤ 3)).mpr
    intro i
    fin_cases i <;> norm_num
  · simpa [show (2 : ℂ) + 1 = 3 by norm_num, Complex.norm_natCast] using norm_le_pi_norm (![2*1+1,1+1] : Fin 2 → ℂ) (0 : Fin 2)

/-- The three actual rank-one projector laws give the stated diagonal covariance and marginal. -/
theorem exampleProjectorCov :
    (∀ i, (threeProjectorMatrix i).PosSemidef ∧
      (threeProjectorMatrix i).rank = 1 ∧
      threeProjectorMatrix i * threeProjectorMatrix i = threeProjectorMatrix i ∧
      rectangleVariance threeProjectorModel i = if i = 0 then 1 else 2) ∧
    (∀ u v : ℂ, rectanglePhi threeProjectorModel (Matrix.diagonal ![u,v]) =
      Matrix.diagonal ![2*u+v,u+v]) ∧
    (∀ G, rectanglePhiAdjoint threeProjectorModel G = rectanglePhi threeProjectorModel G) ∧
    ‖rectanglePhi threeProjectorModel (1 : Matrix (Fin 2) (Fin 2) ℂ)‖ = 3 :=
  ⟨fun i => ⟨threeProjector_psd i, threeProjector_rank i, threeProjector_idempotent i,
    threeProjector_variance i⟩, threeProjector_phi_diagonal, threeProjector_phiAdjoint,
    threeProjector_marginal⟩

theorem threeProjector_scalar_support (i : Fin 3) :
    finiteLawSupport (threeProjectorModel.law i) =
      {projectorAmplitude i, -projectorAmplitude i} := by
  classical
  have hn : projectorAmplitude i ≠ 0 := by
    unfold projectorAmplitude
    split_ifs
    · norm_num
    · exact_mod_cast (Real.sqrt_pos.2 (by norm_num : (0 : ℝ) < 2)).ne'
  have hne : projectorAmplitude i ≠ -projectorAmplitude i := by
    intro h
    exact hn (by linear_combination (1/2 : ℂ) * h)
  exact finiteLawDuple_support hne (by norm_num) (by norm_num) (by norm_num)

end AnisotropicBarriers
