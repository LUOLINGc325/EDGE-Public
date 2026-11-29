import MatrixDiscrepancyFiniteOriginalSupportLawInterface
import MatrixDiscrepancyHermitianAffinePlaneSupport

open Matrix
open scoped BigOperators

namespace AnisotropicBarriers

/-- Polarization of the determinant on two-by-two matrices. -/
def planeDetPolar (A B : Matrix (Fin 2) (Fin 2) ℂ) : ℂ :=
  A 0 0 * B 1 1 + B 0 0 * A 1 1 - A 0 1 * B 1 0 - B 0 1 * A 1 0

/-- Exact determinant expansion, valid for arbitrary complex matrices. -/
theorem planeDet_sub (A B : Matrix (Fin 2) (Fin 2) ℂ) :
    (A - B).det = A.det + B.det - planeDetPolar A B := by
  simp only [Matrix.det_fin_two, Matrix.sub_apply, planeDetPolar]
  ring

theorem planeDetPolar_sum_left {α : Type*} (s : Finset α)
    (A : α → Matrix (Fin 2) (Fin 2) ℂ) (B : Matrix (Fin 2) (Fin 2) ℂ) :
    planeDetPolar (∑ x ∈ s, A x) B = ∑ x ∈ s, planeDetPolar (A x) B := by
  simp only [planeDetPolar, Matrix.sum_apply, Finset.sum_mul, Finset.mul_sum,
    ← Finset.sum_add_distrib, ← Finset.sum_sub_distrib]

theorem planeDetPolar_sum_right {α : Type*} (s : Finset α)
    (A : Matrix (Fin 2) (Fin 2) ℂ) (B : α → Matrix (Fin 2) (Fin 2) ℂ) :
    planeDetPolar A (∑ x ∈ s, B x) = ∑ x ∈ s, planeDetPolar A (B x) := by
  simp only [planeDetPolar, Matrix.sum_apply, Finset.sum_mul, Finset.mul_sum,
    ← Finset.sum_add_distrib, ← Finset.sum_sub_distrib]

theorem planeDetPolar_smul_left (r : ℝ) (A B : Matrix (Fin 2) (Fin 2) ℂ) :
    planeDetPolar (r • A) B = (r : ℂ) * planeDetPolar A B := by
  simp only [planeDetPolar, Matrix.smul_apply, Algebra.smul_def]
  change _ = (algebraMap ℝ ℂ) r * _
  ring

theorem planeDetPolar_smul_right (r : ℝ) (A B : Matrix (Fin 2) (Fin 2) ℂ) :
    planeDetPolar A (r • B) = (r : ℂ) * planeDetPolar A B := by
  simp only [planeDetPolar, Matrix.smul_apply, Algebra.smul_def]
  change _ = (algebraMap ℝ ℂ) r * _
  ring

theorem planeDetPolar_zero_right (A : Matrix (Fin 2) (Fin 2) ℂ) :
    planeDetPolar A 0 = 0 := by simp [planeDetPolar]

/-- Independence cancels the polarized cross term when the matrix mean is zero. -/
theorem planeDetPolar_weighted_sum {α : Type*} (s : Finset α) (w : α → ℝ)
    (A : α → Matrix (Fin 2) (Fin 2) ℂ)
    (hmean : (∑ x ∈ s, w x • A x) = 0) (x : α) :
    (∑ y ∈ s, (w y : ℂ) * planeDetPolar (A x) (A y)) = 0 := by
  calc
    _ = planeDetPolar (A x) (∑ y ∈ s, w y • A y) := by
      rw [planeDetPolar_sum_right]
      apply Finset.sum_congr rfl
      intro y hy
      rw [planeDetPolar_smul_right]
    _ = 0 := by rw [hmean, planeDetPolar_zero_right]

/-- Weighted independent-copy determinant identity for any centered finite law. -/
theorem planeDet_independent_sum {α : Type*} (s : Finset α) (w : α → ℝ)
    (A : α → Matrix (Fin 2) (Fin 2) ℂ)
    (htotal : (∑ x ∈ s, w x) = 1)
    (hmean : (∑ x ∈ s, w x • A x) = 0) :
    (∑ x ∈ s, ∑ y ∈ s, (w x : ℂ) * (w y : ℂ) * (A x - A y).det) =
      2 * ∑ x ∈ s, (w x : ℂ) * (A x).det := by
  have htc : (∑ x ∈ s, (w x : ℂ)) = 1 := by exact_mod_cast htotal
  have hcross : (∑ x ∈ s, ∑ y ∈ s, (w x : ℂ) * (w y : ℂ) *
      planeDetPolar (A x) (A y)) = 0 := by
    apply Finset.sum_eq_zero
    intro x hx
    simp_rw [mul_assoc, ← Finset.mul_sum]
    rw [planeDetPolar_weighted_sum s w A hmean x, mul_zero]
  have hleft : (∑ x ∈ s, ∑ y ∈ s, (w x : ℂ) * (w y : ℂ) * (A x).det) =
      ∑ x ∈ s, (w x : ℂ) * (A x).det := by
    apply Finset.sum_congr rfl
    intro x hx
    rw [← Finset.sum_mul, ← Finset.mul_sum, htc]
    ring
  have hright : (∑ x ∈ s, ∑ y ∈ s, (w x : ℂ) * (w y : ℂ) * (A y).det) =
      ∑ y ∈ s, (w y : ℂ) * (A y).det := by
    simp_rw [mul_assoc, ← Finset.mul_sum]
    rw [← Finset.sum_mul, htc, one_mul]
  calc
    _ = (∑ x ∈ s, ∑ y ∈ s, (w x : ℂ) * (w y : ℂ) * (A x).det) +
        (∑ x ∈ s, ∑ y ∈ s, (w x : ℂ) * (w y : ℂ) * (A y).det) -
        (∑ x ∈ s, ∑ y ∈ s, (w x : ℂ) * (w y : ℂ) * planeDetPolar (A x) (A y)) := by
      simp only [← Finset.sum_add_distrib, ← Finset.sum_sub_distrib]
      apply Finset.sum_congr rfl
      intro x hx
      apply Finset.sum_congr rfl
      intro y hy
      rw [planeDet_sub]
      ring
    _ = _ := by rw [hleft, hright, hcross]; ring

/-- The actual product law of two independent copies. -/
noncomputable def finiteLawIndependentPair {α : Type*} (p : finiteLaw α) : finiteLaw (α × α) := by
  classical
  let w : (α × α) →₀ ℝ :=
    { support := p.weights.support ×ˢ p.weights.support
      toFun := fun xy => p.weights xy.1 * p.weights xy.2
      mem_support_toFun := by
        intro xy
        simp only [Finset.mem_product, Finsupp.mem_support_iff, mul_ne_zero_iff] }
  refine ⟨w, ?_, ?_⟩
  · intro xy
    exact mul_nonneg (p.nonneg _) (p.nonneg _)
  · change (∑ xy ∈ p.weights.support ×ˢ p.weights.support,
        p.weights xy.1 * p.weights xy.2) = 1
    rw [Finset.sum_product]
    simp_rw [← Finset.mul_sum]
    have ht : (∑ x ∈ p.weights.support, p.weights x) = 1 := by
      simpa [Finsupp.sum] using p.total
    rw [ht]
    simpa using ht

@[simp] theorem finiteLawIndependentPair_weights {α : Type*} (p : finiteLaw α) (xy : α × α) :
    (finiteLawIndependentPair p).weights xy = p.weights xy.1 * p.weights xy.2 := rfl

@[simp] theorem finiteLawIndependentPair_support {α : Type*} (p : finiteLaw α) :
    finiteLawSupport (finiteLawIndependentPair p) =
      (finiteLawSupport p) ×ˢ (finiteLawSupport p) := rfl

/-- Expectations under the product law are the iterated weighted sum. -/
theorem finiteLawIndependentPair_expect {α : Type*} (p : finiteLaw α) (f : α × α → ℝ) :
    finiteLawExpect (finiteLawIndependentPair p) f =
      ∑ x ∈ finiteLawSupport p, ∑ y ∈ finiteLawSupport p,
        p.weights x * p.weights y * f (x,y) := by
  classical
  simp [finiteLawExpect, Finset.sum_product, smul_eq_mul]

variable {ι : Type*} [Fintype ι] [DecidableEq ι]

/-- Two-plane coordinates of an ambient matrix. -/
noncomputable def planeTwoRestrict (L : planeLaw ι) (hd : L.dimension = 2)
    (A : Matrix ι ι ℂ) : Matrix (Fin 2) (Fin 2) ℂ :=
  Matrix.reindex (finCongr hd) (finCongr hd) (planeRestrict L A)

theorem planeTwoRestrict_det (L : planeLaw ι) (hd : L.dimension = 2)
    (A : Matrix ι ι ℂ) : (planeTwoRestrict L hd A).det = (planeRestrict L A).det := by
  exact Matrix.det_reindex_self (finCongr hd) (planeRestrict L A)

theorem planeTwoRestrict_sub (L : planeLaw ι) (hd : L.dimension = 2)
    (A B : Matrix ι ι ℂ) : planeTwoRestrict L hd (A-B) =
      planeTwoRestrict L hd A - planeTwoRestrict L hd B := by
  ext i j
  simp [planeTwoRestrict, planeRestrict, Matrix.mul_sub, Matrix.sub_mul]

theorem planeTwoRestrict_centered_mean (L : planeLaw ι) (hd : L.dimension = 2) :
    (∑ Y ∈ finiteLawSupport L.law, L.law.weights Y •
      planeTwoRestrict L hd (planeCentered L Y)) = 0 := by
  have h0 : (∑ Y ∈ finiteLawSupport L.law, L.law.weights Y • planeCentered L Y) = 0 :=
    planeCentered_expect_zero L
  have h : (∑ Y ∈ finiteLawSupport L.law, L.law.weights Y •
      planeRestrict L (planeCentered L Y)) = 0 := by
    calc
      _ = L.frameᴴ * (∑ Y ∈ finiteLawSupport L.law,
          L.law.weights Y • planeCentered L Y) * L.frame := by
        simp only [planeRestrict, Matrix.mul_sum, Matrix.sum_mul, Matrix.mul_smul, Matrix.smul_mul]
      _ = 0 := by rw [h0]; simp
  ext i j
  have hij := congrFun (congrFun h ((finCongr hd).symm i)) ((finCongr hd).symm j)
  simp only [Matrix.sum_apply, Matrix.smul_apply, Matrix.zero_apply,
    planeTwoRestrict, Matrix.reindex_apply, Matrix.submatrix_apply] at hij ⊢
  exact hij

/-- The prescribed plane variance, including the low-dimensional convention. -/
noncomputable def planeVarianceValue (L : planeLaw ι) : ℝ :=
  if h : L.dimension = 2 then
    - finiteLawExpect L.law (fun Y => (planeRestrict L (planeCentered L Y)).det.re)
  else 0

/-- The determinant of a difference of the original (not centered) samples. -/
noncomputable def planePairDet (L : planeLaw ι) (pair : matrixModel ι × matrixModel ι) : ℝ :=
  (planeRestrict L (pair.1.val - pair.2.val)).det.re

/-- The independent-copy formula for a genuine two-plane. -/
theorem planeVariance_independent (L : planeLaw ι) (hd : L.dimension = 2) :
    planeVarianceValue L = -(1 / 2 : ℝ) *
      finiteLawExpect (finiteLawIndependentPair L.law) (planePairDet L) := by
  let A : matrixModel ι → Matrix (Fin 2) (Fin 2) ℂ :=
    fun Y => planeTwoRestrict L hd (planeCentered L Y)
  have ht : (∑ Y ∈ finiteLawSupport L.law, L.law.weights Y) = 1 := by
    simpa [finiteLawSupport, Finsupp.sum] using L.law.total
  have h := planeDet_independent_sum (finiteLawSupport L.law) L.law.weights A ht
    (planeTwoRestrict_centered_mean L hd)
  have hsub (Y Z : matrixModel ι) : A Y - A Z =
      planeTwoRestrict L hd (Y.val - Z.val) := by
    dsimp [A]
    rw [← planeTwoRestrict_sub]
    congr 1
    simp only [planeCentered]
    abel
  simp_rw [hsub, planeTwoRestrict_det] at h
  have hr := congrArg Complex.re h
  simp only [Complex.re_sum, Complex.mul_re, Complex.mul_im, Complex.ofReal_re, Complex.ofReal_im,
    Complex.natCast_re, Complex.natCast_im, zero_mul, mul_zero, sub_zero, add_zero] at hr
  simp only [A, planeTwoRestrict_det] at hr
  norm_num at hr
  rw [planeVarianceValue, dif_pos hd, finiteLawIndependentPair_expect]
  simp only [finiteLawExpect, smul_eq_mul, planePairDet]
  linarith

theorem planeVariance_low_dimension (L : planeLaw ι) (hd : L.dimension < 2) :
    planeVarianceValue L = 0 := by
  simp [planeVarianceValue, show L.dimension ≠ 2 by omega]

/-- Pairwise condition (7) makes the actual product-law expectation nonpositive. -/
theorem planePairDet_expect_nonpos (L : planeLaw ι) (hd : L.dimension = 2)
    (hc : planeCondition L) :
    finiteLawExpect (finiteLawIndependentPair L.law) (planePairDet L) ≤ 0 := by
  rw [finiteLawIndependentPair_expect]
  apply Finset.sum_nonpos
  intro Y hY
  apply Finset.sum_nonpos
  intro Z hZ
  apply mul_nonpos_of_nonneg_of_nonpos (mul_nonneg (L.law.nonneg Y) (L.law.nonneg Z))
  exact hc hd Y hY Z hZ

/-- All stated equations, including the nonnegative sign and the low-dimensional convention. -/
theorem planeVariance (L : planeLaw ι) (hc : planeCondition L) :
    (0 ≤ planeVarianceValue L) ∧
    (∀ hd : L.dimension = 2,
      planeVarianceValue L = - finiteLawExpect L.law
        (fun Y => (planeRestrict L (planeCentered L Y)).det.re) ∧
      planeVarianceValue L = -(1 / 2 : ℝ) *
        finiteLawExpect (finiteLawIndependentPair L.law) (planePairDet L)) ∧
    (L.dimension < 2 → planeVarianceValue L = 0) := by
  refine ⟨?_, ?_, planeVariance_low_dimension L⟩
  · by_cases hd : L.dimension = 2
    · rw [planeVariance_independent L hd]
      have hh := planePairDet_expect_nonpos L hd hc
      nlinarith
    · have hlt : L.dimension < 2 := by have := L.dimension_le_two; omega
      rw [planeVariance_low_dimension L hlt]
  · intro hd
    exact ⟨by simp [planeVarianceValue, hd], planeVariance_independent L hd⟩

/-- Arbitrary reweighting, including deletion of support points, retains the conclusion. -/
theorem planeVariance_reweight (L : planeLaw ι) (hc : planeCondition L)
    (q : finiteLaw ↥L.law.weights.support) : 0 ≤ planeVarianceValue (planeReweight L q) :=
  (planeVariance (planeReweight L q) (planeCondition_reweight L hc q)).1

/-- A strict pair in the positive support gives strictly positive variance. -/
theorem planeVariance_pos_of_strict_pair (L : planeLaw ι) (hd : L.dimension = 2)
    (hc : planeCondition L) (Y Z : matrixModel ι)
    (hY : Y ∈ finiteLawSupport L.law) (hZ : Z ∈ finiteLawSupport L.law)
    (hstrict : planePairDet L (Y,Z) < 0) : 0 < planeVarianceValue L := by
  have hnonpos : ∀ A ∈ finiteLawSupport L.law, ∀ B ∈ finiteLawSupport L.law,
      L.law.weights A * L.law.weights B * planePairDet L (A,B) ≤ 0 := by
    intro A hA B hB
    exact mul_nonpos_of_nonneg_of_nonpos (mul_nonneg (L.law.nonneg A) (L.law.nonneg B))
      (hc hd A hA B hB)
  have hpair : L.law.weights Y * L.law.weights Z * planePairDet L (Y,Z) < 0 :=
    mul_neg_of_pos_of_neg (mul_pos ((finiteLawSupport_iff _ _).mp hY)
      ((finiteLawSupport_iff _ _).mp hZ)) hstrict
  have hsum : (∑ A ∈ finiteLawSupport L.law, ∑ B ∈ finiteLawSupport L.law,
      L.law.weights A * L.law.weights B * planePairDet L (A,B)) < 0 := by
    apply Finset.sum_neg'
    · intro A hA
      exact Finset.sum_nonpos (fun B hB => hnonpos A hA B hB)
    · refine ⟨Y, hY, ?_⟩
      apply Finset.sum_neg'
      · exact hnonpos Y hY
      · exact ⟨Z, hZ, hpair⟩
  rw [planeVariance_independent L hd, finiteLawIndependentPair_expect]
  nlinarith

/-- A genuinely random two-point rank-one direction has zero variance. -/
theorem planeVariance_zero_rankOne_witness : ∃ L : planeLaw (Fin 2), ∃ Y₀ Y₁, Y₁ ∈ finiteLawSupport L.law ∧
    Y₀ ∈ finiteLawSupport L.law ∧ Y₀ ≠ Y₁ ∧
    L.dimension = 2 ∧ planeCondition L ∧ planeVarianceValue L = 0 ∧
    (Y₁.val - Y₀.val).rank = 1 := by
  let D : Matrix (Fin 2) (Fin 2) ℂ := Matrix.diagonal (fun i => if i = 0 then 1 else 0)
  have hD : D.IsHermitian := by
    change Dᴴ = D
    ext i j
    fin_cases i <;> fin_cases j <;> norm_num [D, Matrix.diagonal_apply, Matrix.conjTranspose_apply]
  let Y₀ : matrixModel (Fin 2) := ⟨0, Matrix.isHermitian_zero⟩
  let Y₁ : matrixModel (Fin 2) := ⟨D, hD⟩
  have hne : Y₀ ≠ Y₁ := by
    intro h
    have hm := congrFun (congrFun (congrArg Subtype.val h) 0) 0
    norm_num [Y₀, Y₁, D, Matrix.diagonal_apply] at hm
  let p : finiteLaw (matrixModel (Fin 2)) :=
    Convexity.StdSimplex.duple Y₀ Y₁ (by norm_num : (0 : ℝ) ≤ 1 / 2)
      (by norm_num : (0 : ℝ) ≤ 1 / 2) (by norm_num)
  have hs : finiteLawSupport p = {Y₀, Y₁} :=
    finiteLawDuple_support hne (by norm_num) (by norm_num) (by norm_num)
  let L : planeLaw (Fin 2) :=
    { law := p
      dimension := 2
      dimension_le_two := by decide
      frame := 1
      frame_orthonormal := by simp
      affine_support := by intros; simp }
  have hpair (Y Z : matrixModel (Fin 2)) (hY : Y ∈ finiteLawSupport L.law)
      (hZ : Z ∈ finiteLawSupport L.law) : planePairDet L (Y,Z) = 0 := by
    have hY' : Y = Y₀ ∨ Y = Y₁ := by simpa [L, hs] using hY
    have hZ' : Z = Y₀ ∨ Z = Y₁ := by simpa [L, hs] using hZ
    rcases hY' with rfl | rfl <;> rcases hZ' with rfl | rfl <;>
      norm_num [planePairDet, planeRestrict, L, Y₀, Y₁, D,
        Matrix.det_fin_two, Matrix.diagonal_apply, Matrix.sub_apply, Fin.prod_univ_two]
    all_goals rw [Fin.prod_univ_two] <;> norm_num
  have hc : planeCondition L := by
    intro hd Y hY Z hZ
    exact le_of_eq (hpair Y Z hY hZ)
  have hv : planeVarianceValue L = 0 := by
    rw [planeVariance_independent L rfl, finiteLawIndependentPair_expect]
    have he : (∑ Y ∈ finiteLawSupport L.law, ∑ Z ∈ finiteLawSupport L.law,
        L.law.weights Y * L.law.weights Z * planePairDet L (Y,Z)) = 0 := by
      apply Finset.sum_eq_zero
      intro Y hY
      apply Finset.sum_eq_zero
      intro Z hZ
      rw [hpair Y Z hY hZ, mul_zero]
    rw [he, mul_zero]
  refine ⟨L, Y₀, Y₁, by simp [L, hs], by simp [L, hs], hne, rfl, hc, hv, ?_⟩
  have hr : D.rank = 1 := by
    dsimp [D]
    rw [Matrix.rank_diagonal]
    apply Fintype.card_eq_one_iff.mpr
    refine ⟨⟨0, by simp⟩, ?_⟩
    rintro ⟨i, hi⟩
    apply Subtype.ext
    fin_cases i
    · rfl
    · change (if (1 : Fin 2) = 0 then (1 : ℂ) else 0) ≠ 0 at hi
      norm_num at hi
  simpa [Y₀, Y₁] using hr

end AnisotropicBarriers
