import MatrixDiscrepancyFiniteOriginalSupportLawInterface
import MatrixDiscrepancyHermitianAffinePlaneSupport
import MatrixDiscrepancyRankOneAffineDeterminant

open Matrix
open scoped BigOperators

namespace AnisotropicBarriers

noncomputable section
variable {ι : Type*} [Fintype ι] [DecidableEq ι]

/-- Centered determinant expectation for every finite affine law supported on
zero- or one-dimensional Hermitian updates. The background need not be invertible. -/
theorem planeExpectedDetZeroOne (L : planeLaw ι) (hd : L.dimension ≤ 1)
    (X : Matrix ι ι ℂ) :
    finiteLawExpect L.law (fun Y => (X - planeCentered L Y).det) = X.det := by
  classical
  have ht : (∑ Y ∈ finiteLawSupport L.law, L.law.weights Y) = 1 := by
    simpa [finiteLawSupport, Finsupp.sum] using L.law.total
  by_cases hzero : L.dimension = 0
  · unfold finiteLawExpect
    have heq : ∀ Y ∈ finiteLawSupport L.law, (X - planeCentered L Y).det = X.det := by
      intro Y hY
      rw [planeCentered_eq_zero_of_dimension_zero L hzero Y hY, sub_zero]
    calc
      _ = ∑ Y ∈ finiteLawSupport L.law, L.law.weights Y • X.det := by
        apply Finset.sum_congr rfl
        intro Y hY
        exact congrArg (fun z : ℂ => L.law.weights Y • z) (heq Y hY)
      _ = X.det := by rw [← Finset.sum_smul, ht, one_smul]
  · have hone : L.dimension = 1 := by omega
    obtain ⟨u, hu, hrepr⟩ := planeCentered_fixed_rankOne_of_dimension_one L hone
    let c : matrixModel ι → ℝ := fun Y =>
      if hY : Y ∈ finiteLawSupport L.law then Classical.choose (hrepr Y hY) else 0
    have hc (Y : matrixModel ι) (hY : Y ∈ finiteLawSupport L.law) :
        planeCentered L Y = c Y • Matrix.vecMulVec u (star u) := by
      simpa [c, hY] using Classical.choose_spec (hrepr Y hY)
    have hcmean : (∑ Y ∈ finiteLawSupport L.law, L.law.weights Y * c Y) = 0 := by
      have hz := planeCentered_expect_zero L
      have hz' : (∑ Y ∈ finiteLawSupport L.law,
          (L.law.weights Y * c Y) • Matrix.vecMulVec u (star u)) = 0 := by
        rw [← hz]
        unfold finiteLawExpect
        apply Finset.sum_congr rfl
        intro Y hY
        rw [hc Y hY, smul_smul]
      rw [← Finset.sum_smul] at hz'
      have htrace := congrArg Matrix.trace hz'
      have htr : (Matrix.vecMulVec u (star u)).trace = 1 := by
        rw [Matrix.trace_vecMulVec, dotProduct_comm, hu]
      simp only [Matrix.trace_smul, htr, Matrix.trace_zero, smul_eq_mul, mul_one] at htrace
      have hcast : ((∑ Y ∈ finiteLawSupport L.law, L.law.weights Y * c Y : ℝ) : ℂ) = 0 := by
        simpa [Complex.real_smul] using htrace
      exact_mod_cast hcast
    have hdet (Y : matrixModel ι) (hY : Y ∈ finiteLawSupport L.law) :
        (X - planeCentered L Y).det = X.det - (c Y : ℂ) *
          ((X + Matrix.vecMulVec u (star u)).det - X.det) := by
      rw [hc Y hY]
      have h := (rankOneAffine u u).1 X (-(c Y : ℂ))
      have hm : X + (-(c Y : ℂ)) • Matrix.vecMulVec u (star u) =
          X - c Y • Matrix.vecMulVec u (star u) := by
        simp [Complex.real_smul, sub_eq_add_neg]
      rw [hm] at h
      rw [h]
      ring
    unfold finiteLawExpect
    calc
      _ = ∑ Y ∈ finiteLawSupport L.law, (L.law.weights Y : ℂ) *
          (X.det - (c Y : ℂ) * ((X + Matrix.vecMulVec u (star u)).det - X.det)) := by
            apply Finset.sum_congr rfl
            intro Y hY
            change L.law.weights Y • (X - planeCentered L Y).det = _
            rw [hdet Y hY]
            simp [Complex.real_smul]
      _ = (∑ Y ∈ finiteLawSupport L.law, (L.law.weights Y : ℂ)) * X.det -
          (∑ Y ∈ finiteLawSupport L.law, ((L.law.weights Y * c Y : ℝ) : ℂ)) *
            ((X + Matrix.vecMulVec u (star u)).det - X.det) := by
              rw [Finset.sum_mul, Finset.sum_mul, ← Finset.sum_sub_distrib]
              apply Finset.sum_congr rfl
              intro Y hY
              push_cast
              ring
      _ = X.det := by
          rw [← Complex.ofReal_sum, ht, ← Complex.ofReal_sum, hcmean]
          simp

/-- Arbitrary reweightings use their own mean, including Dirac reweightings. -/
theorem planeDetZeroOne (L : planeLaw ι) (hd : L.dimension ≤ 1)
    (q : finiteLaw ↥L.law.weights.support) (X : matrixModel ι) :
    finiteLawExpect (planeReweight L q).law
      (fun Y => (X.val - planeCentered (planeReweight L q) Y).det) = X.val.det :=
  planeExpectedDetZeroOne (planeReweight L q) hd X.val

/-- Singular backgrounds and complex rank-one directions are included. -/
example (t : ℂ) :
    ((0 : Matrix (Fin 2) (Fin 2) ℂ) +
      t • Matrix.vecMulVec ![1, Complex.I] (star ![1, Complex.I])).det = 0 := by
  simp only [Matrix.det_fin_two, Matrix.add_apply, Matrix.zero_apply, zero_add,
    Matrix.smul_apply, Matrix.vecMulVec_apply, Pi.star_apply, Matrix.cons_val_zero,
    Matrix.cons_val_one, star_one, Complex.star_def, Complex.conj_I, smul_eq_mul]
  rw [show t * (Complex.I * -Complex.I) = t by rw [mul_neg, Complex.I_mul_I]; ring]
  ring_nf
  rw [show Complex.I ^ 2 = -1 by simp [pow_two, Complex.I_mul_I]]
  ring

/-- An off-center point law in dimension zero also works at a singular background. -/
example : ∃ L : planeLaw (Fin 1), L.dimension = 0 ∧
    (∃ Y ∈ finiteLawSupport L.law, Y.val ≠ 0) ∧
    finiteLawExpect L.law (fun Y => ((0 : Matrix (Fin 1) (Fin 1) ℂ) -
      planeCentered L Y).det) = 0 := by
  let O : matrixModel (Fin 1) := ⟨1, Matrix.isHermitian_one⟩
  have hJ : (0 : Matrix (Fin 1) (Fin 0) ℂ)ᴴ * (0 : Matrix (Fin 1) (Fin 0) ℂ) = 1 := by
    ext i
    exact Fin.elim0 i
  let L := planeDirac O 0 (by decide) 0 hJ
  refine ⟨L, rfl, ⟨O, ?_, ?_⟩, ?_⟩
  · simp [L, planeDirac, finiteLawSupport, Convexity.StdSimplex.single]
  · exact one_ne_zero
  · simpa using planeExpectedDetZeroOne L (by change 0 ≤ 1; decide)
      (0 : Matrix (Fin 1) (Fin 1) ℂ)

/-- A nonconstant affine line law admits a Dirac reweighting at a different
point; the reweighted law is centered at that point. -/
example : ∃ L : planeLaw (Fin 1), L.dimension = 1 ∧
    ∃ A B : matrixModel (Fin 1), A ≠ B ∧
      ∃ hA : A ∈ finiteLawSupport L.law, ∃ hB : B ∈ finiteLawSupport L.law,
        let q : finiteLaw ↥L.law.weights.support := Convexity.StdSimplex.single ⟨B, hB⟩
        planeMean L ≠ B.val ∧ planeCentered (planeReweight L q) B = 0 ∧
          finiteLawExpect (planeReweight L q).law
            (fun Y => ((0 : Matrix (Fin 1) (Fin 1) ℂ) -
              planeCentered (planeReweight L q) Y).det) = 0 := by
  classical
  let A : matrixModel (Fin 1) := ⟨1, Matrix.isHermitian_one⟩
  let B : matrixModel (Fin 1) := ⟨2, Matrix.isHermitian_natCast 2⟩
  have hab : A ≠ B := by
    intro h
    have hh := congrArg (fun M : matrixModel (Fin 1) => M.val 0 0) h
    norm_num [A, B, Matrix.one_apply, Matrix.ofNat_apply] at hh
  let p : finiteLaw (matrixModel (Fin 1)) :=
    Convexity.StdSimplex.duple A B (by norm_num : (0 : ℝ) ≤ 1/2)
      (by norm_num : (0 : ℝ) ≤ 1/2) (by norm_num)
  have hs : finiteLawSupport p = {A, B} :=
    finiteLawDuple_support hab (by norm_num) (by norm_num) (by norm_num)
  let L : planeLaw (Fin 1) :=
    { law := p
      dimension := 1
      dimension_le_two := by decide
      frame := 1
      frame_orthonormal := by simp
      affine_support := by intros; simp }
  have hA : A ∈ finiteLawSupport L.law := by simp [L, hs]
  have hB : B ∈ finiteLawSupport L.law := by simp [L, hs]
  refine ⟨L, rfl, A, B, hab, hA, hB, ?_, ?_, ?_⟩
  · intro heq
    have hm := congrArg (fun M : Matrix (Fin 1) (Fin 1) ℂ => M 0 0) heq
    simp only [planeMean, finiteLawExpect] at hm
    change (∑ Y ∈ finiteLawSupport p, p.weights Y • Y.val) 0 0 = B.val 0 0 at hm
    rw [hs] at hm
    norm_num [p, Convexity.StdSimplex.duple, A, B, Matrix.one_apply,
      Matrix.ofNat_apply, Finset.sum_insert, Finset.sum_singleton, hab,
      Ne.symm hab, Finsupp.single_apply, Complex.real_smul] at hm
  · simp [planeCentered, planeMean, planeReweight, finiteLawReweight_single,
      finiteLawExpect_single]
  · simpa using planeExpectedDetZeroOne (planeReweight L (Convexity.StdSimplex.single ⟨B, hB⟩))
      (by change 1 ≤ 1; decide) (0 : Matrix (Fin 1) (Fin 1) ℂ)

end
end AnisotropicBarriers
