import MatrixDiscrepancyFiniteOriginalSupportLawInterface
import MatrixDiscrepancyHermitianSpacesAndLoewnerOrder

open Matrix
open scoped BigOperators

namespace AnisotropicBarriers

variable {ι : Type*} [Fintype ι] [DecidableEq ι]

/-- A finite Hermitian law whose support differences are supported on an
orthonormal complex subspace of dimension at most two. The affine origin is
not prescribed and may be an arbitrary Hermitian matrix. -/
structure planeLaw (ι : Type*) [Fintype ι] [DecidableEq ι] where
  law : finiteLaw (matrixModel ι)
  dimension : ℕ
  dimension_le_two : dimension ≤ 2
  frame : Matrix ι (Fin dimension) ℂ
  frame_orthonormal : frameᴴ * frame = 1
  affine_support : ∀ Y ∈ finiteLawSupport law, ∀ Y' ∈ finiteLawSupport law,
    (frame * frameᴴ) * (Y.val - Y'.val) * (frame * frameᴴ) = Y.val - Y'.val

/-- Orthogonal projection onto the range of the isometric frame. -/
noncomputable def planeProjection (L : planeLaw ι) : Matrix ι ι ℂ := L.frame * L.frameᴴ

/-- Coordinate matrix of a Hermitian operator compressed to the plane. -/
noncomputable def planeRestrict (L : planeLaw ι) (A : Matrix ι ι ℂ) :
    Matrix (Fin L.dimension) (Fin L.dimension) ℂ := L.frameᴴ * A * L.frame

/-- The mean of the original, possibly translated, law. -/
noncomputable def planeMean (L : planeLaw ι) : Matrix ι ι ℂ :=
  finiteLawExpect L.law (fun Y => Y.val)

/-- The centered update is defined for every original sample point. -/
noncomputable def planeCentered (L : planeLaw ι) (Y : matrixModel ι) : Matrix ι ι ℂ :=
  Y.val - planeMean L

/-- Pairwise condition (7), imposed only when the actual plane has dimension two. -/
def planeCondition (L : planeLaw ι) : Prop :=
  L.dimension = 2 → ∀ Y ∈ finiteLawSupport L.law, ∀ Y' ∈ finiteLawSupport L.law,
    (planeRestrict L (Y.val - Y'.val)).det.re ≤ 0

theorem planeProjection_hermitian (L : planeLaw ι) : (planeProjection L).IsHermitian := by
  simp [planeProjection, Matrix.IsHermitian, Matrix.conjTranspose_mul]

theorem planeProjection_idempotent (L : planeLaw ι) :
    planeProjection L * planeProjection L = planeProjection L := by
  unfold planeProjection
  calc
    _ = L.frame * (L.frameᴴ * L.frame) * L.frameᴴ := by simp only [Matrix.mul_assoc]
    _ = _ := by rw [L.frame_orthonormal, Matrix.mul_one]

theorem planeRestrict_hermitian (L : planeLaw ι) (A : matrixModel ι) :
    (planeRestrict L A.val).IsHermitian :=
  Matrix.isHermitian_conjTranspose_mul_mul L.frame A.property

/-- The zero-mean property is independent of the affine origin. -/
theorem planeCentered_expect_zero (L : planeLaw ι) :
    finiteLawExpect L.law (planeCentered L) = 0 := by
  exact finiteLawExpect_centered L.law (fun Y => Y.val)

/-- Centering is the average of pairwise differences from the chosen point. -/
theorem planeCentered_eq_expect_difference (L : planeLaw ι) (Y : matrixModel ι) :
    planeCentered L Y = ∑ Z ∈ finiteLawSupport L.law, L.law.weights Z • (Y.val - Z.val) := by
  have htotal : (∑ Z ∈ finiteLawSupport L.law, L.law.weights Z) = 1 := by
    simpa [finiteLawSupport, Finsupp.sum] using L.law.total
  simp only [planeCentered, planeMean, finiteLawExpect, smul_sub, Finset.sum_sub_distrib,
    ← Finset.sum_smul, htotal, one_smul]

/-- Centering preserves the plane support for each original support point. -/
theorem planeCentered_compressed (L : planeLaw ι) (Y : matrixModel ι)
    (hY : Y ∈ finiteLawSupport L.law) :
    planeProjection L * planeCentered L Y * planeProjection L = planeCentered L Y := by
  rw [planeCentered_eq_expect_difference]
  simp only [Matrix.mul_sum, Matrix.sum_mul, Matrix.mul_smul, Matrix.smul_mul]
  apply Finset.sum_congr rfl
  intro Z hZ
  rw [show planeProjection L * (Y.val - Z.val) * planeProjection L = Y.val - Z.val from
    L.affine_support Y hY Z hZ]

/-- A centered supported update is reconstructed exactly from its coordinates. -/
theorem planeCentered_reconstruct (L : planeLaw ι) (Y : matrixModel ι)
    (hY : Y ∈ finiteLawSupport L.law) :
    L.frame * planeRestrict L (planeCentered L Y) * L.frameᴴ = planeCentered L Y := by
  have h := planeCentered_compressed L Y hY
  simpa only [planeProjection, planeRestrict, Matrix.mul_assoc] using h

/-- Mean and centered values are Hermitian even when the affine offset is nonzero. -/
theorem planeMean_hermitian (L : planeLaw ι) : (planeMean L).IsHermitian := by
  unfold planeMean finiteLawExpect Matrix.IsHermitian
  rw [Matrix.conjTranspose_sum]
  apply Finset.sum_congr rfl
  intro Y hY
  exact (Y.property.smul (IsSelfAdjoint.all (L.law.weights Y))).eq

theorem planeCentered_hermitian (L : planeLaw ι) (Y : matrixModel ι) :
    (planeCentered L Y).IsHermitian :=
  Y.property.sub (planeMean_hermitian L)

theorem planeRestrict_centered_hermitian (L : planeLaw ι) (Y : matrixModel ι) :
    (planeRestrict L (planeCentered L Y)).IsHermitian :=
  Matrix.isHermitian_conjTranspose_mul_mul L.frame (planeCentered_hermitian L Y)

/-- Every pairwise support difference is recovered from plane coordinates. -/
theorem planeDifference_reconstruct (L : planeLaw ι) (Y Y' : matrixModel ι)
    (hY : Y ∈ finiteLawSupport L.law) (hY' : Y' ∈ finiteLawSupport L.law) :
    L.frame * planeRestrict L (Y.val - Y'.val) * L.frameᴴ = Y.val - Y'.val := by
  simpa only [planeRestrict, Matrix.mul_assoc] using L.affine_support Y hY Y' hY'

/-- Reweighting on the actual support never introduces a new support point. -/
theorem planeReweight_support_subset (L : planeLaw ι)
    (q : finiteLaw ↥L.law.weights.support) :
    finiteLawSupport (finiteLawReweight L.law q) ⊆ finiteLawSupport L.law := by
  intro Y hY
  change Y ∈ (finiteLawReweight L.law q).weights.support at hY
  rw [finiteLawReweight_support] at hY
  obtain ⟨Z, hZ, hZY⟩ := Finset.mem_map.mp hY
  change (Z : matrixModel ι) = Y at hZY
  rw [← hZY]
  exact Z.property

/-- The same plane and deterministic affine translate work after arbitrary
reweighting, including weights equal to zero. -/
noncomputable def planeReweight (L : planeLaw ι)
    (q : finiteLaw ↥L.law.weights.support) : planeLaw ι where
  law := finiteLawReweight L.law q
  dimension := L.dimension
  dimension_le_two := L.dimension_le_two
  frame := L.frame
  frame_orthonormal := L.frame_orthonormal
  affine_support := fun Y hY Y' hY' => L.affine_support Y
    (planeReweight_support_subset L q hY) Y' (planeReweight_support_subset L q hY')

theorem planeCondition_reweight (L : planeLaw ι) (h : planeCondition L)
    (q : finiteLaw ↥L.law.weights.support) : planeCondition (planeReweight L q) := by
  intro hd Y hY Y' hY'
  exact h hd Y (planeReweight_support_subset L q hY)
    Y' (planeReweight_support_subset L q hY')

/-- The frame spans exactly the vectors fixed by its orthogonal projection. -/
theorem planeProjection_mul_frame (L : planeLaw ι) :
    planeProjection L * L.frame = L.frame := by
  simp [planeProjection, Matrix.mul_assoc, L.frame_orthonormal]

theorem planeProjection_range (L : planeLaw ι) (v : ι → ℂ) :
    planeProjection L *ᵥ v = v ↔ ∃ u : Fin L.dimension → ℂ, L.frame *ᵥ u = v := by
  constructor
  · intro hv
    refine ⟨L.frameᴴ *ᵥ v, ?_⟩
    rw [Matrix.mulVec_mulVec]
    exact hv
  · rintro ⟨u, rfl⟩
    rw [Matrix.mulVec_mulVec, planeProjection_mul_frame]

/-- An arbitrary support point can be chosen as affine origin; no such choice
is stored in the law. -/
theorem planeLaw_affine_translate (L : planeLaw ι) :
    ∃ Y₀ ∈ finiteLawSupport L.law, ∀ Y ∈ finiteLawSupport L.law,
      Y.val = Y₀.val + L.frame * planeRestrict L (Y.val - Y₀.val) * L.frameᴴ := by
  have hne : (finiteLawSupport L.law).Nonempty :=
    Finsupp.support_nonempty_iff.mpr L.law.weights_ne_zero
  obtain ⟨Y₀, hY₀⟩ := hne
  refine ⟨Y₀, hY₀, ?_⟩
  intro Y hY
  rw [planeDifference_reconstruct L Y Y₀ hY hY₀]
  exact (add_sub_cancel Y₀.val Y.val).symm

/-- In dimension zero, all centered support values vanish, although the
underlying deterministic affine value may be nonzero. -/
theorem planeCentered_eq_zero_of_dimension_zero (L : planeLaw ι) (hd : L.dimension = 0)
    (Y : matrixModel ι) (hY : Y ∈ finiteLawSupport L.law) : planeCentered L Y = 0 := by
  have hframe : L.frame = 0 := by
    ext i j
    have : False := by have hj := j.isLt; omega
    exact this.elim
  have h := planeCentered_compressed L Y hY
  simpa [planeProjection, hframe] using h.symm

/-- The determinant of a compressed operator is independent of the
orthonormal coordinates chosen on the same plane. -/
theorem planeRestricted_det_unitary (L : planeLaw ι) (A : Matrix ι ι ℂ)
    (U : Matrix.unitaryGroup (Fin L.dimension) ℂ) :
    ((U : Matrix (Fin L.dimension) (Fin L.dimension) ℂ)ᴴ * planeRestrict L A * U).det =
      (planeRestrict L A).det := by
  have hu : (U : Matrix (Fin L.dimension) (Fin L.dimension) ℂ)ᴴ * U = 1 := by
    simpa only [Matrix.star_eq_conjTranspose] using Unitary.coe_star_mul_self U
  have hdet : (U : Matrix (Fin L.dimension) (Fin L.dimension) ℂ)ᴴ.det *
      (U : Matrix (Fin L.dimension) (Fin L.dimension) ℂ).det = 1 := by
    simpa only [Matrix.det_mul, Matrix.det_one] using congrArg Matrix.det hu
  rw [Matrix.det_mul, Matrix.det_mul]
  calc
    _ = ((U : Matrix (Fin L.dimension) (Fin L.dimension) ℂ)ᴴ.det *
        (U : Matrix (Fin L.dimension) (Fin L.dimension) ℂ).det) * (planeRestrict L A).det := by ring
    _ = _ := by rw [hdet, one_mul]

theorem planeCondition_low_dimension (L : planeLaw ι) (h : L.dimension < 2) : planeCondition L := by
  intro hd
  omega

/-- A deterministic Hermitian offset belongs to every admissible affine
plane with the given isometric frame. -/
noncomputable def planeDirac (O : matrixModel ι) (k : ℕ) (hk : k ≤ 2)
    (J : Matrix ι (Fin k) ℂ) (hJ : Jᴴ * J = 1) : planeLaw ι where
  law := Convexity.StdSimplex.single O
  dimension := k
  dimension_le_two := hk
  frame := J
  frame_orthonormal := hJ
  affine_support := by
    intro Y hY Y' hY'
    have heq : Y = O := by
      simpa [finiteLawSupport, Convexity.StdSimplex.single] using hY
    have heq' : Y' = O := by
      simpa [finiteLawSupport, Convexity.StdSimplex.single] using hY'
    subst Y
    subst Y'
    simp

theorem planeDirac_centered (O : matrixModel ι) (k : ℕ) (hk : k ≤ 2)
    (J : Matrix ι (Fin k) ℂ) (hJ : Jᴴ * J = 1) :
    planeCentered (planeDirac O k hk J hJ) O = 0 := by
  simp [planeCentered, planeMean, planeDirac, finiteLawExpect_single]

/-- The affine translate may be nonzero even when the supported plane is zero. -/
example : ∃ L : planeLaw (Fin 1), L.dimension = 0 ∧
    (∃ O ∈ finiteLawSupport L.law, O.val ≠ 0 ∧ planeCentered L O = 0) ∧ planeCondition L := by
  let O : matrixModel (Fin 1) := ⟨1, Matrix.isHermitian_one⟩
  have hJ : (0 : Matrix (Fin 1) (Fin 0) ℂ)ᴴ * (0 : Matrix (Fin 1) (Fin 0) ℂ) = 1 := by
    ext i
    exact Fin.elim0 i
  let L := planeDirac O 0 (by decide) 0 hJ
  refine ⟨L, rfl, ?_, planeCondition_low_dimension L (by change 0 < 2; decide)⟩
  refine ⟨O, ?_, ?_, planeDirac_centered O 0 (by decide) 0 hJ⟩
  · simp [L, planeDirac, finiteLawSupport, Convexity.StdSimplex.single]
  · change (1 : Matrix (Fin 1) (Fin 1) ℂ) ≠ 0
    exact one_ne_zero

/-- Dimensions one and two are both inhabited without restricting the offset. -/
example : ∃ L₁ : planeLaw (Fin 1), ∃ L₂ : planeLaw (Fin 2),
    L₁.dimension = 1 ∧ L₂.dimension = 2 := by
  let O₁ : matrixModel (Fin 1) := ⟨1, Matrix.isHermitian_one⟩
  let O₂ : matrixModel (Fin 2) := ⟨1, Matrix.isHermitian_one⟩
  refine ⟨planeDirac O₁ 1 (by decide) 1 (by simp),
    planeDirac O₂ 2 (by decide) 1 (by simp), rfl, rfl⟩

/-- The plane determinant is real on every Hermitian operator. -/
theorem planeRestrict_det_real (L : planeLaw ι) (A : matrixModel ι) :
    star (planeRestrict L A.val).det = (planeRestrict L A.val).det := by
  rw [← Matrix.det_conjTranspose, (planeRestrict_hermitian L A).eq]

/-- In dimension one every centered update is a real scalar multiple of
the rank-one orthogonal projector determined by the frame. -/
theorem planeCentered_rankOne_of_dimension_one (L : planeLaw ι) (hd : L.dimension = 1)
    (Y : matrixModel ι) (hY : Y ∈ finiteLawSupport L.law) :
    ∃ (u : ι → ℂ) (c : ℝ),
      planeCentered L Y = c • Matrix.vecMulVec u (star u) := by
  letI : Unique (Fin L.dimension) :=
    { default := ⟨0, by omega⟩
      uniq := fun i => Fin.ext (by have hi := i.isLt; omega) }
  let u : ι → ℂ := fun i => L.frame i default
  let z : ℂ := planeRestrict L (planeCentered L Y) default default
  have hz : star z = z := (planeRestrict_centered_hermitian L Y).apply default default
  have hzre : (z.re : ℂ) = z := by
    have him : z.im = 0 := Complex.conj_eq_iff_im.mp hz
    apply Complex.ext <;> simp [him]
  refine ⟨u, z.re, ?_⟩
  have h := planeCentered_reconstruct L Y hY
  ext i j
  have hij := congrFun (congrFun h i) j
  simp only [Matrix.mul_apply, Fintype.sum_unique, Matrix.conjTranspose_apply] at hij
  change planeCentered L Y i j = (z.re : ℂ) * (L.frame i default * star (L.frame j default))
  rw [hzre]
  change L.frame i default * z * star (L.frame j default) = planeCentered L Y i j at hij
  linear_combination -hij

/-- In the one-dimensional case one fixed unit vector represents the whole
centered support, even after changing the weights. -/
theorem planeCentered_fixed_rankOne_of_dimension_one (L : planeLaw ι) (hd : L.dimension = 1) :
    ∃ u : ι → ℂ, (star u ⬝ᵥ u = 1) ∧
      (∀ Y ∈ finiteLawSupport L.law, ∃ c : ℝ,
        planeCentered L Y = c • Matrix.vecMulVec u (star u)) := by
  letI : Unique (Fin L.dimension) :=
    { default := ⟨0, by omega⟩
      uniq := fun i => Fin.ext (by have hi := i.isLt; omega) }
  let u : ι → ℂ := fun i => L.frame i default
  refine ⟨u, ?_, ?_⟩
  · have h := congrFun (congrFun L.frame_orthonormal default) default
    simpa [u, dotProduct, Matrix.mul_apply, Matrix.conjTranspose_apply] using h
  · intro Y hY
    let z : ℂ := planeRestrict L (planeCentered L Y) default default
    have hz : star z = z := (planeRestrict_centered_hermitian L Y).apply default default
    have hzre : (z.re : ℂ) = z := by
      have him : z.im = 0 := Complex.conj_eq_iff_im.mp hz
      apply Complex.ext <;> simp [him]
    refine ⟨z.re, ?_⟩
    have h := planeCentered_reconstruct L Y hY
    ext i j
    have hij := congrFun (congrFun h i) j
    simp only [Matrix.mul_apply, Fintype.sum_unique, Matrix.conjTranspose_apply] at hij
    change planeCentered L Y i j = (z.re : ℂ) * (L.frame i default * star (L.frame j default))
    rw [hzre]
    change L.frame i default * z * star (L.frame j default) = planeCentered L Y i j at hij
    linear_combination -hij

/-- Replacing the plane frame by a unitary change of coordinates does not
change its orthogonal projection. -/
theorem planeProjection_changeFrame (L : planeLaw ι)
    (U : Matrix.unitaryGroup (Fin L.dimension) ℂ) :
    (L.frame * (U : Matrix (Fin L.dimension) (Fin L.dimension) ℂ)) * (L.frame * (U : Matrix (Fin L.dimension) (Fin L.dimension) ℂ))ᴴ = planeProjection L := by
  have hu : (U : Matrix (Fin L.dimension) (Fin L.dimension) ℂ) * (U : Matrix (Fin L.dimension) (Fin L.dimension) ℂ)ᴴ = 1 := by
    simpa only [Unitary.coe_star, Matrix.star_eq_conjTranspose] using Unitary.coe_mul_star_self U
  calc
    _ = L.frame * ((U : Matrix (Fin L.dimension) (Fin L.dimension) ℂ) *
        (U : Matrix (Fin L.dimension) (Fin L.dimension) ℂ)ᴴ) * L.frameᴴ := by
      simp only [Matrix.conjTranspose_mul, Matrix.mul_assoc]
    _ = _ := by rw [hu, Matrix.mul_one]; rfl

/-- Unitary conjugation expresses the compression in the changed frame. -/
theorem planeRestrict_changeFrame (L : planeLaw ι) (A : Matrix ι ι ℂ)
    (U : Matrix.unitaryGroup (Fin L.dimension) ℂ) :
    (L.frame * (U : Matrix (Fin L.dimension) (Fin L.dimension) ℂ))ᴴ * A * (L.frame * (U : Matrix (Fin L.dimension) (Fin L.dimension) ℂ)) =
      (U : Matrix (Fin L.dimension) (Fin L.dimension) ℂ)ᴴ * planeRestrict L A * (U : Matrix (Fin L.dimension) (Fin L.dimension) ℂ) := by
  simp only [Matrix.conjTranspose_mul, planeRestrict, Matrix.mul_assoc]

theorem planeDet_changeFrame (L : planeLaw ι) (A : Matrix ι ι ℂ)
    (U : Matrix.unitaryGroup (Fin L.dimension) ℂ) :
    ((L.frame * (U : Matrix (Fin L.dimension) (Fin L.dimension) ℂ))ᴴ * A * (L.frame * (U : Matrix (Fin L.dimension) (Fin L.dimension) ℂ))).det = (planeRestrict L A).det := by
  rw [planeRestrict_changeFrame]
  exact planeRestricted_det_unitary L A U

/-- The two-plane condition is a genuine restriction: a fair law on 0 and I
violates (7), while still being a valid affine-plane law. -/
example : ∃ L : planeLaw (Fin 2), L.dimension = 2 ∧ ¬ planeCondition L := by
  let Y₀ : matrixModel (Fin 2) := ⟨0, Matrix.isHermitian_zero⟩
  let Y₁ : matrixModel (Fin 2) := ⟨1, Matrix.isHermitian_one⟩
  have hne : Y₀ ≠ Y₁ := by
    intro h
    have hm := congrArg Subtype.val h
    have : (0 : Matrix (Fin 2) (Fin 2) ℂ) = 1 := hm
    exact zero_ne_one this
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
  refine ⟨L, rfl, ?_⟩
  intro h
  have hbad := h rfl Y₁ (by simp [L, hs]) Y₀ (by simp [L, hs])
  norm_num [planeRestrict, L, Y₀, Y₁] at hbad

end AnisotropicBarriers
