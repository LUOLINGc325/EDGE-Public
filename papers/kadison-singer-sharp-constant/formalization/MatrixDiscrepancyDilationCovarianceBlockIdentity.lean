import MatrixDiscrepancyRectangularRankOneVarianceInterface
import MatrixDiscrepancyRectangularLawsSatisfyPlaneHypotheses
import MatrixDiscrepancyBasisFreePlaneCovariance

open Matrix
open scoped BigOperators
namespace AnisotropicBarriers
noncomputable section
variable {ι E F : Type*} [Fintype ι] [Fintype E] [Fintype F]
  [DecidableEq E] [DecidableEq F]

/-- Off-diagonal complex dilations of the actual rectangular coefficient. -/
def rectangleUpper (M : rectangleModel ι E F) (i : ι) : Matrix (E ⊕ F) (E ⊕ F) ℂ :=
  Matrix.fromBlocks 0 (rectangleCoefficient M i) 0 0

def rectangleLower (M : rectangleModel ι E F) (i : ι) : Matrix (E ⊕ F) (E ⊕ F) ℂ :=
  Matrix.fromBlocks 0 0 (rectangleCoefficient M i)ᴴ 0

/-- The circular comparison covariance, preserving the original scalar variances. -/
def rectangleCircularCovariance (M : rectangleModel ι E F) (G : Matrix (E ⊕ F) (E ⊕ F) ℂ) :
    Matrix (E ⊕ F) (E ⊕ F) ℂ :=
  ∑ i, rectangleVariance M i •
    (rectangleUpper M i * G * (rectangleUpper M i)ᴴ +
     rectangleLower M i * G * (rectangleLower M i)ᴴ)

/-- Its individual two block summands for arbitrary complex test matrices. -/
theorem rectangleCircularBlock (D : Matrix E F ℂ) (U : Matrix E E ℂ)
    (V : Matrix F F ℂ) :
    let B := Matrix.fromBlocks (0 : Matrix E E ℂ) D 0 0
    let C := Matrix.fromBlocks (0 : Matrix E E ℂ) 0 Dᴴ 0
    let G := Matrix.fromBlocks U 0 0 V
    B * G * Bᴴ + C * G * Cᴴ = Matrix.fromBlocks (D * V * Dᴴ) 0 0 (Dᴴ * U * D) := by
  dsimp only
  simp only [Matrix.fromBlocks_conjTranspose, Matrix.fromBlocks_multiply, Matrix.mul_zero,
    Matrix.zero_mul, add_zero, zero_add, Matrix.conjTranspose_zero, Matrix.conjTranspose_conjTranspose]
  ext (a | a) (b | b) <;> simp [Matrix.fromBlocks]


/-- The comparison covariance has the two desired block maps, including all
zero weights and empty block dimensions. -/
theorem rectangleCircularCovariance_blocks (M : rectangleModel ι E F)
    (U : Matrix E E ℂ) (V : Matrix F F ℂ) :
    rectangleCircularCovariance M (Matrix.fromBlocks U 0 0 V) =
      Matrix.fromBlocks (rectanglePhi M V) 0 0 (rectanglePhiAdjoint M U) := by
  unfold rectangleCircularCovariance rectanglePhi rectanglePhiAdjoint
  simp only [rectangleUpper, rectangleLower, rectangleCircularBlock]
  ext (a | a) (b | b) <;> simp [Matrix.fromBlocks, Matrix.smul_apply, Matrix.sum_apply]


/-- Canonical actual plane law, including the genuine zero-plane branch. -/
def rectanglePlane (M : rectangleModel ι E F) (i : ι) : planeLaw (E ⊕ F) :=
  if h : rectangleCoefficient M i ≠ 0 then Classical.choose (dilatedPlane M i h)
  else Classical.choose (rectangleZero_plane M i (not_not.mp h))

theorem rectanglePlane_law (M : rectangleModel ι E F) (i : ι) :
    (rectanglePlane M i).law = rectangleDilationLaw M i := by
  unfold rectanglePlane
  split
  · rename_i h
    exact (Classical.choose_spec (dilatedPlane M i h)).1
  · rename_i h
    exact (Classical.choose_spec (rectangleZero_plane M i (not_not.mp h))).1

theorem rectanglePlane_condition (M : rectangleModel ι E F) (i : ι) :
    planeCondition (rectanglePlane M i) := by
  unfold rectanglePlane
  split
  · rename_i h
    exact (Classical.choose_spec (dilatedPlane M i h)).2.2.1
  · rename_i h
    exact (Classical.choose_spec (rectangleZero_plane M i (not_not.mp h))).2.2.1

theorem rectanglePlane_zero (M : rectangleModel ι E F) (i : ι)
    (hz : rectangleCoefficient M i = 0) :
    (rectanglePlane M i).dimension = 0 ∧ planeVarianceValue (rectanglePlane M i) = 0 := by
  unfold rectanglePlane
  rw [dite_eq_right (not_not.mpr hz)]
  exact ⟨(Classical.choose_spec (rectangleZero_plane M i hz)).2.1,
    (Classical.choose_spec (rectangleZero_plane M i hz)).2.2.2⟩

end
end AnisotropicBarriers

open Matrix
open scoped BigOperators
namespace AnisotropicBarriers.RectangleCovarianceCore
noncomputable section
open RectanglePlaneCore

private def step : Matrix (Fin 2) (Fin 2) ℂ := !![0,1;0,0]

private theorem exchange (C : Matrix (Fin 2) (Fin 2) ℂ) (h₀₁ : C 0 1 = 0)
    (h₁₀ : C 1 0 = 0) :
    C.trace • (1 : Matrix (Fin 2) (Fin 2) ℂ) - C = step * C * stepᴴ + stepᴴ * C * step := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [step, Matrix.trace_fin_two, Matrix.mul_apply, Fin.sum_univ_two,
      Matrix.conjTranspose_apply, Matrix.vecMul, dotProduct, h₀₁, h₁₀]

private theorem compressed_covariance {T : Type*} [Fintype T]
    (J : Matrix T (Fin 2) ℂ) (G : Matrix T T ℂ) (h₀₁ : (Jᴴ * G * J) 0 1 = 0)
    (h₁₀ : (Jᴴ * G * J) 1 0 = 0) :
    let P := J * Jᴴ
    let A := J * step * Jᴴ
    (P * G).trace • P - P * G * P = A * G * Aᴴ + Aᴴ * G * A := by
  dsimp only
  let C := Jᴴ * G * J
  have ht : (J * Jᴴ * G).trace = C.trace := by
    rw [Matrix.mul_assoc, Matrix.trace_mul_comm J (Jᴴ * G)]
  calc
    _ = J * (C.trace • (1 : Matrix (Fin 2) (Fin 2) ℂ) - C) * Jᴴ := by
      rw [ht]
      simp [C, Matrix.mul_sub, Matrix.sub_mul, Matrix.mul_smul, Matrix.smul_mul, Matrix.mul_assoc]
    _ = _ := by
      rw [exchange C h₀₁ h₁₀]
      simp only [C, Matrix.conjTranspose_mul, Matrix.conjTranspose_conjTranspose,
        Matrix.mul_add, Matrix.add_mul, Matrix.mul_assoc]

variable {E F : Type*} [Fintype E] [Fintype F]

private theorem compression_diagonal (l : E → ℂ) (r : F → ℂ)
    (U : Matrix E E ℂ) (V : Matrix F F ℂ) :
    let C := (frame l r)ᴴ * Matrix.fromBlocks U 0 0 V * frame l r
    C 0 1 = 0 ∧ C 1 0 = 0 := by
  dsimp only
  constructor <;> simp [frame, Matrix.mul_apply, Matrix.conjTranspose_apply,
    Fintype.sum_sum_type, Matrix.fromBlocks]

private theorem upper_normalization {l : E → ℂ} {r : F → ℂ} (hl : l ≠ 0) (hr : r ≠ 0) :
    Matrix.fromBlocks (0 : Matrix E E ℂ) (fun e f => l e * star (r f))
      (0 : Matrix F E ℂ) (0 : Matrix F F ℂ) =
      ((length l * length r : ℝ) : ℂ) • (frame l r * step * (frame l r)ᴴ) := by
  have hL : (length l : ℂ) ≠ 0 := Complex.ofReal_ne_zero.mpr (length_pos hl).ne'
  have hR : (length r : ℂ) ≠ 0 := Complex.ofReal_ne_zero.mpr (length_pos hr).ne'
  ext (x | x) (y | y) <;>
    simp [step, frame, unitCoord, Matrix.mul_apply, Fin.sum_univ_two, Matrix.conjTranspose_apply,
      Matrix.fromBlocks, Matrix.smul_apply, Complex.ofReal_mul]
  field_simp [hL, hR]

private theorem weight_cancel {T : Type*} (w a b : ℝ) (K : Matrix T T ℂ) :
    ((w * a ^ 2 * b ^ 2 : ℝ) : ℂ) • K =
      w • ((((a * b : ℝ) : ℂ) ^ 2) • K) := by
  ext i j
  simp [Matrix.smul_apply, Complex.real_smul]
  ring

/-- The two real lengths in the variance cancel both unit-vector normalizations. -/
theorem single {l : E → ℂ} {r : F → ℂ} (hl : l ≠ 0) (hr : r ≠ 0)
    (w : ℝ) (U : Matrix E E ℂ) (V : Matrix F F ℂ) :
    let J := frame l r
    let P := J * Jᴴ
    let G := Matrix.fromBlocks U 0 0 V
    let B := Matrix.fromBlocks (0 : Matrix E E ℂ) (fun e f => l e * star (r f))
      (0 : Matrix F E ℂ) (0 : Matrix F F ℂ)
    ((w * length l ^ 2 * length r ^ 2 : ℝ) : ℂ) • ((P * G).trace • P - P * G * P) =
      w • (B * G * Bᴴ + Bᴴ * G * B) := by
  dsimp only
  obtain ⟨hc₁,hc₂⟩ := compression_diagonal l r U V
  rw [compressed_covariance (frame l r) (Matrix.fromBlocks U 0 0 V) hc₁ hc₂,
    weight_cancel, upper_normalization hl hr]
  simp [Matrix.conjTranspose_smul, Matrix.smul_mul, Matrix.mul_smul, smul_smul, pow_two, smul_add]

end
end AnisotropicBarriers.RectangleCovarianceCore

open Matrix
open scoped BigOperators
namespace AnisotropicBarriers
noncomputable section
open RectanglePlaneCore
variable {ι E F : Type*} [Fintype ι] [Fintype E] [Fintype F] [DecidableEq E] [DecidableEq F]

/-- The projection and normalization selected from the actual two-plane dilation theorem. -/
theorem rectanglePlane_nonzero (M : rectangleModel ι E F) (i : ι) (h : rectangleCoefficient M i ≠ 0) :
    let J := frame (M.left i) (M.right i)
    (rectanglePlane M i).dimension = 2 ∧ planeProjection (rectanglePlane M i) = J * Jᴴ ∧
    planeVarianceValue (rectanglePlane M i) = rectangleVariance M i *
      length (M.left i) ^ 2 * length (M.right i) ^ 2 := by
  unfold rectanglePlane
  rw [dite_eq_left h]
  obtain ⟨_,hd,_,_,hp,_,_,_,hv⟩ := Classical.choose_spec (dilatedPlane M i h)
  exact ⟨hd,hp,hv⟩

/-- The support of every plane law is exactly the image of the original scalar atoms. -/
theorem rectanglePlane_original_support (M : rectangleModel ι E F) (i : ι) :
    finiteLawSupport (rectanglePlane M i).law =
      (by classical exact (finiteLawSupport (M.law i)).image (rectangleDilation M i)) := by
  classical
  rw [rectanglePlane_law]
  by_cases hz : rectangleCoefficient M i = 0
  · let O : matrixModel (E ⊕ F) := ⟨0, Matrix.isHermitian_zero⟩
    have hconst : rectangleDilation M i = fun _ => O := by
      funext z
      exact Subtype.ext (rectangleDilation_zero_coefficient M i hz z)
    rw [rectangleDilationLaw_zero M i hz,hconst,Finset.image_const (rectangleSupport_nonempty M i)]
    simp [O, finiteLawSupport, Convexity.StdSimplex.single]
  · exact dilation_exact_support M i hz

omit [Fintype ι] [Fintype E] [Fintype F] [DecidableEq E] [DecidableEq F] in
theorem rectangleUpper_adjoint (M : rectangleModel ι E F) (i : ι) :
    (rectangleUpper M i)ᴴ = rectangleLower M i := by
  simp [rectangleUpper,rectangleLower,Matrix.fromBlocks_conjTranspose]

/-- Equality of the individual plane and rectangular covariance contributions. -/
theorem rectanglePlane_component (M : rectangleModel ι E F) (i : ι)
    (U : Matrix E E ℂ) (V : Matrix F F ℂ) :
    let L := rectanglePlane M i
    let P := planeProjection L
    let G := Matrix.fromBlocks U 0 0 V
    (planeVarianceValue L : ℂ) • ((P * G).trace • P - P * G * P) =
      rectangleVariance M i • (rectangleUpper M i * G * (rectangleUpper M i)ᴴ +
        rectangleLower M i * G * (rectangleLower M i)ᴴ) := by
  dsimp only
  by_cases hz : rectangleCoefficient M i = 0
  · simp [(rectanglePlane_zero M i hz).2,rectangleUpper,rectangleLower,hz]
  · obtain ⟨_,hP,hτ⟩ := rectanglePlane_nonzero M i hz
    obtain ⟨hl,hr⟩ := rectangleCoefficient_nonzero_vectors M i hz
    rw [hP,hτ,← rectangleUpper_adjoint,Matrix.conjTranspose_conjTranspose]
    exact RectangleCovarianceCore.single hl hr (rectangleVariance M i) U V

/-- Equation (8) on arbitrary independent complex diagonal blocks, with the same
finite laws and weights as the circular comparison. -/
theorem rectanglePlane_circular (M : rectangleModel ι E F) (U : Matrix E E ℂ)
    (V : Matrix F F ℂ) :
    planeCovarianceMap (rectanglePlane M) (Matrix.fromBlocks U 0 0 V) =
      rectangleCircularCovariance M (Matrix.fromBlocks U 0 0 V) := by
  unfold planeCovarianceMap rectangleCircularCovariance
  exact Finset.sum_congr rfl (fun i _ => rectanglePlane_component M i U V)

/-- On E ⊕ F the covariance of the dilated laws has diagonal blocks Φ(V) and Φ*(U). -/
theorem dilatedCovariance (M : rectangleModel ι E F) (U : Matrix E E ℂ) (V : Matrix F F ℂ) :
    planeCovarianceMap (rectanglePlane M) (Matrix.fromBlocks U 0 0 V) =
      Matrix.fromBlocks (rectanglePhi M V) 0 0 (rectanglePhiAdjoint M U) :=
  (rectanglePlane_circular M U V).trans (rectangleCircularCovariance_blocks M U V)

 
theorem dilatedCovariance_pair (M : rectangleModel ι E F) (U : Matrix E E ℂ) (V : Matrix F F ℂ) :
    pairCovariance (fun i => planeAxis (rectanglePlane M i) 0)
      (fun i => planeAxis (rectanglePlane M i) 1) (fun i => planeVarianceValue (rectanglePlane M i))
      (Matrix.fromBlocks U 0 0 V) = Matrix.fromBlocks (rectanglePhi M V) 0 0 (rectanglePhiAdjoint M U) :=
  (planeCovariance (rectanglePlane M) _).symm.trans (dilatedCovariance M U V)

theorem dilatedCovariance_hermitian (M : rectangleModel ι E F) (U : matrixModel E) (V : matrixModel F) :
    planeCovarianceMap (rectanglePlane M) (Matrix.fromBlocks U.val 0 0 V.val) =
      Matrix.fromBlocks (rectanglePhiHermitian M V).val 0 0 (rectanglePhiAdjointHermitian M U).val :=
  dilatedCovariance M U.val V.val

theorem rectanglePlane_zero_weight (M : rectangleModel ι E F) (i : ι)
    (hw : rectangleVariance M i = 0) (U : Matrix E E ℂ) (V : Matrix F F ℂ) :
    let L := rectanglePlane M i
    let P := planeProjection L
    let G := Matrix.fromBlocks U 0 0 V
    (planeVarianceValue L : ℂ) • ((P * G).trace • P - P * G * P) = 0 := by
  dsimp only
  rw [rectanglePlane_component M i U V,hw,zero_smul]

theorem dilatedCovariance_left_empty [IsEmpty E] (M : rectangleModel ι E F)
    (U : Matrix E E ℂ) (V : Matrix F F ℂ) :
    planeCovarianceMap (rectanglePlane M) (Matrix.fromBlocks U 0 0 V) = 0 := by
  rw [dilatedCovariance,rectanglePhi_left_empty,rectanglePhiAdjoint_left_empty,Matrix.fromBlocks_zero]

theorem dilatedCovariance_right_empty [IsEmpty F] (M : rectangleModel ι E F)
    (U : Matrix E E ℂ) (V : Matrix F F ℂ) :
    planeCovarianceMap (rectanglePlane M) (Matrix.fromBlocks U 0 0 V) = 0 := by
  rw [dilatedCovariance,rectanglePhi_right_empty,rectanglePhiAdjoint_right_empty,Matrix.fromBlocks_zero]

end
end AnisotropicBarriers

open Matrix
open scoped BigOperators
namespace AnisotropicBarriers
noncomputable section

/-- A positive-variance law on two imaginary atoms, different vector lengths, and
different probes give the two ordered diagonal values 180 and 108. -/
theorem dilatedCovariance_block_witness :
    ∃ M : rectangleModel Unit Unit Unit, rectangleVariance M () = 1 ∧
      Complex.I ∈ finiteLawSupport (M.law ()) ∧ -Complex.I ∈ finiteLawSupport (M.law ()) ∧
      rectangleCoefficient M () ≠ 0 ∧
      let U : Matrix Unit Unit ℂ := fun _ _ => 3
      let V : Matrix Unit Unit ℂ := fun _ _ => 5
      let K := planeCovarianceMap (rectanglePlane M) (Matrix.fromBlocks U 0 0 V)
      K (.inl ()) (.inl ()) = 180 ∧ K (.inr ()) (.inr ()) = 108 := by
  classical
  let p : finiteLaw ℂ := Convexity.StdSimplex.duple Complex.I (-Complex.I)
    (by norm_num : (0:ℝ) ≤ 1/2) (by norm_num : (0:ℝ) ≤ 1/2) (by norm_num)
  let M : rectangleModel Unit Unit Unit := ⟨fun _ _ => 2, fun _ _ => 3, fun _ => p⟩
  have hI : Complex.I ≠ -Complex.I := by
    intro e
    have := congrArg Complex.im e
    norm_num at this
  have hs : finiteLawSupport p = {Complex.I,-Complex.I} :=
    finiteLawDuple_support hI (by norm_num) (by norm_num) (by norm_num)
  have he {X : Type} [AddCommMonoid X] [Module ℝ X] (f : ℂ → X) :
      finiteLawExpect p f = (1/2:ℝ) • f Complex.I + (1/2:ℝ) • f (-Complex.I) := by
    change (Finsupp.single Complex.I (1/2:ℝ) + Finsupp.single (-Complex.I) (1/2:ℝ)).sum
      (fun z t => t • f z) = _
    rw [Finsupp.sum_add_index (by simp) (by intros; apply add_smul)]
    simp
  have hm : rectangleMean M () = 0 := by
    change finiteLawExpect p id = 0
    rw [he]
    simp
  have hv : rectangleVariance M () = 1 := by
    unfold rectangleVariance
    rw [hm]
    change finiteLawExpect p (fun z : ℂ => ‖z - 0‖ ^ 2) = 1
    rw [he]
    norm_num
  refine ⟨M,hv,?_,?_,?_,?_⟩
  · change Complex.I ∈ finiteLawSupport p
    simp [hs]
  · change -Complex.I ∈ finiteLawSupport p
    simp [hs]
  · intro hz
    have h := congrFun (congrFun hz ()) ()
    norm_num [M,rectangleCoefficient] at h
  · let U : Matrix Unit Unit ℂ := fun _ _ => 3
    let V : Matrix Unit Unit ℂ := fun _ _ => 5
    have hK := dilatedCovariance M U V
    have hL := congrFun (congrFun hK (Sum.inl ())) (Sum.inl ())
    have hR := congrFun (congrFun hK (Sum.inr ())) (Sum.inr ())
    have hmul (A B C : Matrix Unit Unit ℂ) :
        (A * B * C) () () = A () () * B () () * C () () := by
      simp only [Matrix.mul_apply, Fintype.sum_unique]
    refine ⟨hL.trans ?_, hR.trans ?_⟩ <;>
      simp only [Matrix.fromBlocks_apply₁₁, Matrix.fromBlocks_apply₂₂, rectanglePhi,
        rectanglePhiAdjoint, Fintype.sum_unique, show (default : Unit) = () from rfl,
        hv, one_smul, hmul, Matrix.conjTranspose_apply] <;>
      norm_num [rectangleCoefficient, M, U, V]

/-- The actual two-plane survives for a nonzero coefficient with deterministic scalar law. -/
theorem dilatedCovariance_zero_weight_witness :
    rectangleCoefficient rectangleExample () ≠ 0 ∧
    (rectanglePlane rectangleExample ()).dimension = 2 ∧
    rectangleVariance rectangleExample () = 0 ∧ planeVarianceValue (rectanglePlane rectangleExample ()) = 0 := by
  have hc : rectangleCoefficient rectangleExample () ≠ 0 := by
    intro e
    have h := congrFun (congrFun e ()) ()
    norm_num [rectangleCoefficient, rectangleExample] at h
  have hm : rectangleMean rectangleExample () = 0 := by
    simp [rectangleMean,finiteLawMean,finiteLawExpect,finiteLawSupport,rectangleExample,Convexity.StdSimplex.single]
  have hw : rectangleVariance rectangleExample () = 0 := by
    rw [rectangleVariance, hm]
    simp [finiteLawExpect, finiteLawSupport, rectangleExample, Convexity.StdSimplex.single]
  obtain ⟨hd,_,hv⟩ := rectanglePlane_nonzero rectangleExample () hc
  exact ⟨hc,hd,hw,by simpa only [hw, zero_mul] using hv⟩
end
end AnisotropicBarriers
