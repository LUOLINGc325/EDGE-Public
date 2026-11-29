import MatrixDiscrepancyHermitianSpacesAndLoewnerOrder
import MatrixDiscrepancyFiniteOriginalSupportLawInterface

open Matrix
open scoped BigOperators ComplexOrder Matrix.Norms.L2Operator

namespace AnisotropicBarriers

/-- Finite rectangular rank-one data, including arbitrary finite scalar laws.
The probability space is the product of the original laws. -/
structure rectangleModel (ι E F : Type*) where
  left : ι → E → ℂ
  right : ι → F → ℂ
  law : ι → finiteLaw ℂ

section Rectangular
variable {ι E F : Type*} [Fintype ι] [Fintype E] [Fintype F]
variable (M : rectangleModel ι E F)

/-- The rank-one matrix of the map from the right space to the left space. -/
def rectangleCoefficient (i : ι) : Matrix E F ℂ :=
  fun e f => M.left i e * star (M.right i f)

noncomputable def rectangleMean (i : ι) : ℂ := finiteLawMean (M.law i)

noncomputable def rectangleVariance (i : ι) : ℝ :=
  finiteLawExpect (M.law i) (fun z => ‖z - rectangleMean M i‖ ^ 2)

theorem rectangleVariance_nonneg (i : ι) : 0 ≤ rectangleVariance M i := by
  apply Finset.sum_nonneg
  intro z hz
  exact smul_nonneg ((M.law i).nonneg z) (sq_nonneg _)

/-- Independent product of the original scalar laws. -/
noncomputable def rectangleProductLaw : finiteLaw (ι → ℂ) :=
  finiteLawProduct (fun _ => ℂ) M.law

@[simp] theorem rectangleProductLaw_weights (x : ι → ℂ) :
    (rectangleProductLaw M).weights x = ∏ i, (M.law i).weights (x i) := rfl

/-- An original support choice is a dependent tuple with strictly positive weights. -/
def rectangleChoices := ∀ i, ↥(finiteLawSupport (M.law i))

noncomputable def rectangleZ (x : rectangleChoices M) : Matrix E F ℂ :=
  ∑ i, (x i - rectangleMean M i) • rectangleCoefficient M i

/-- The left covariance map, defined on all square matrices. -/
noncomputable def rectanglePhi (V : Matrix F F ℂ) : Matrix E E ℂ :=
  ∑ i, rectangleVariance M i •
    (rectangleCoefficient M i * V * (rectangleCoefficient M i)ᴴ)

/-- The right covariance map. -/
noncomputable def rectanglePhiAdjoint (U : Matrix E E ℂ) : Matrix F F ℂ :=
  ∑ i, rectangleVariance M i •
    ((rectangleCoefficient M i)ᴴ * U * rectangleCoefficient M i)

theorem rectanglePhi_hermitian {V : Matrix F F ℂ} (hV : V.IsHermitian) :
    (rectanglePhi M V).IsHermitian := by
  unfold rectanglePhi Matrix.IsHermitian
  simp only [Matrix.conjTranspose_sum, Matrix.conjTranspose_smul, star_trivial,
    Matrix.conjTranspose_mul, Matrix.conjTranspose_conjTranspose, hV.eq, Matrix.mul_assoc]

theorem rectanglePhiAdjoint_hermitian {U : Matrix E E ℂ} (hU : U.IsHermitian) :
    (rectanglePhiAdjoint M U).IsHermitian := by
  unfold rectanglePhiAdjoint Matrix.IsHermitian
  simp only [Matrix.conjTranspose_sum, Matrix.conjTranspose_smul, star_trivial,
    Matrix.conjTranspose_mul, Matrix.conjTranspose_conjTranspose, hU.eq, Matrix.mul_assoc]

noncomputable def rectanglePhiHermitian (V : matrixModel F) : matrixModel E :=
  ⟨rectanglePhi M V.val, rectanglePhi_hermitian M V.property⟩

noncomputable def rectanglePhiAdjointHermitian (U : matrixModel E) : matrixModel F :=
  ⟨rectanglePhiAdjoint M U.val, rectanglePhiAdjoint_hermitian M U.property⟩

theorem rectanglePhi_add (V W : Matrix F F ℂ) :
    rectanglePhi M (V + W) = rectanglePhi M V + rectanglePhi M W := by
  simp [rectanglePhi, Matrix.mul_add, Matrix.add_mul, smul_add, Finset.sum_add_distrib]

theorem rectanglePhi_smul (a : ℝ) (V : Matrix F F ℂ) :
    rectanglePhi M (a • V) = a • rectanglePhi M V := by
  simp [rectanglePhi, Matrix.mul_smul, Matrix.smul_mul, smul_smul, mul_comm,
    Finset.smul_sum]

theorem rectanglePhiAdjoint_add (U V : Matrix E E ℂ) :
    rectanglePhiAdjoint M (U + V) = rectanglePhiAdjoint M U + rectanglePhiAdjoint M V := by
  simp [rectanglePhiAdjoint, Matrix.mul_add, Matrix.add_mul, smul_add, Finset.sum_add_distrib]

theorem rectanglePhiAdjoint_smul (a : ℝ) (U : Matrix E E ℂ) :
    rectanglePhiAdjoint M (a • U) = a • rectanglePhiAdjoint M U := by
  simp [rectanglePhiAdjoint, Matrix.mul_smul, Matrix.smul_mul, smul_smul, mul_comm,
    Finset.smul_sum]

theorem rectanglePhi_positive {V : Matrix F F ℂ} (hV : V.PosSemidef) :
    (rectanglePhi M V).PosSemidef := by
  apply Matrix.posSemidef_sum
  intro i hi
  exact (hV.mul_mul_conjTranspose_same _).smul (rectangleVariance_nonneg M i)

theorem rectanglePhiAdjoint_positive {U : Matrix E E ℂ} (hU : U.PosSemidef) :
    (rectanglePhiAdjoint M U).PosSemidef := by
  apply Matrix.posSemidef_sum
  intro i hi
  exact (hU.conjTranspose_mul_mul_same _).smul (rectangleVariance_nonneg M i)

theorem rectangleSupport_nonempty (i : ι) : (finiteLawSupport (M.law i)).Nonempty := by
  rw [finiteLawSupport, Finsupp.support_nonempty_iff]
  intro h
  have ht := (M.law i).total
  rw [h] at ht
  simp at ht

noncomputable instance rectangleChoicesNonempty : Nonempty (rectangleChoices M) := by
  classical
  exact ⟨fun i => Classical.choice (rectangleSupport_nonempty M i).to_subtype⟩

/-- The norm is the operator norm from the right Euclidean space to the left. -/
noncomputable def rectangleNorm (x : rectangleChoices M) : ℝ := by
  classical
  exact ‖rectangleZ M x‖

theorem rectangleNorm_attains_min :
    ∃ x : rectangleChoices M, ∀ y : rectangleChoices M,
      rectangleNorm M x ≤ rectangleNorm M y := by
  classical
  letI : Fintype (rectangleChoices M) := by
    unfold rectangleChoices
    infer_instance
  obtain ⟨x, _, hx⟩ := Finset.exists_min_image Finset.univ (rectangleNorm M)
    (Finset.univ_nonempty : (Finset.univ : Finset (rectangleChoices M)).Nonempty)
  exact ⟨x, fun y => hx y (Finset.mem_univ y)⟩

noncomputable def rectangleMinChoice : rectangleChoices M :=
  Classical.choose (rectangleNorm_attains_min M)

noncomputable def rectangleMinNorm : ℝ := rectangleNorm M (rectangleMinChoice M)

theorem rectangleMinNorm_le (x : rectangleChoices M) :
    rectangleMinNorm M ≤ rectangleNorm M x :=
  Classical.choose_spec (rectangleNorm_attains_min M) x

theorem rectangleChoice_positive (x : rectangleChoices M) (i : ι) :
    0 < (M.law i).weights (x i) :=
  (finiteLawSupport_iff _ _).mp (x i).property

theorem rectangleZ_left_empty [IsEmpty E] (x : rectangleChoices M) :
    rectangleZ M x = 0 := Subsingleton.elim _ _

theorem rectangleZ_right_empty [IsEmpty F] (x : rectangleChoices M) :
    rectangleZ M x = 0 := Subsingleton.elim _ _

theorem rectanglePhi_left_empty [IsEmpty E] (V : Matrix F F ℂ) :
    rectanglePhi M V = 0 := Subsingleton.elim _ _

theorem rectanglePhiAdjoint_right_empty [IsEmpty F] (U : Matrix E E ℂ) :
    rectanglePhiAdjoint M U = 0 := Subsingleton.elim _ _

theorem rectanglePhi_right_empty [IsEmpty F] (V : Matrix F F ℂ) :
    rectanglePhi M V = 0 := by
  have h : V = 0 := Subsingleton.elim _ _
  subst V
  simp [rectanglePhi]

theorem rectanglePhiAdjoint_left_empty [IsEmpty E] (U : Matrix E E ℂ) :
    rectanglePhiAdjoint M U = 0 := by
  have h : U = 0 := Subsingleton.elim _ _
  subst U
  simp [rectanglePhiAdjoint]

end Rectangular

/-- A concrete inhabited instance, including a zero scalar variance. -/
noncomputable def rectangleExample : rectangleModel Unit Unit Unit where
  left := fun _ _ => 1
  right := fun _ _ => 1
  law := fun _ => Convexity.StdSimplex.single 0

theorem rectangleExample_support :
    0 < (rectangleExample.law ()).weights 0 := by
  simp [rectangleExample, Convexity.StdSimplex.single]

end AnisotropicBarriers
