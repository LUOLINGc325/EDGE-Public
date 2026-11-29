import MatrixDiscrepancyRectangularRankOneVarianceInterface
import MatrixDiscrepancyHermitianAffinePlaneSupport
import MatrixDiscrepancyPlaneVarianceAndIndependentCopyFormula

open Matrix
open scoped BigOperators

namespace AnisotropicBarriers

variable {ι E F : Type*} [Fintype ι] [Fintype E] [Fintype F]
  [DecidableEq E] [DecidableEq F]

/-- The actual Hermitian dilation of one original scalar outcome. -/
noncomputable def rectangleDilation (M : rectangleModel ι E F) (i : ι) (z : ℂ) :
    matrixModel (E ⊕ F) :=
  ⟨Matrix.fromBlocks 0 (z • rectangleCoefficient M i) (z • rectangleCoefficient M i)ᴴ 0, by
    apply Matrix.IsHermitian.ext
    intro a b
    cases a with
    | inl a =>
      cases b <;> simp [Matrix.fromBlocks, Matrix.conjTranspose_apply]
    | inr a =>
      cases b <;> simp [Matrix.fromBlocks, Matrix.conjTranspose_apply]⟩

/-- Push forward the original finite scalar law, without changing its atoms. -/
noncomputable def rectangleDilationLaw (M : rectangleModel ι E F) (i : ι) :
    finiteLaw (matrixModel (E ⊕ F)) := (M.law i).map (rectangleDilation M i)

/-- Every support point of the dilation law comes from the original scalar support. -/
theorem rectangleDilation_support_original (M : rectangleModel ι E F) (i : ι)
    (Y : matrixModel (E ⊕ F)) (hY : Y ∈ finiteLawSupport (rectangleDilationLaw M i)) :
    ∃ z ∈ finiteLawSupport (M.law i), rectangleDilation M i z = Y := by
  classical
  have hs : (rectangleDilationLaw M i).weights.support ⊆
      (M.law i).weights.support.image (rectangleDilation M i) := by
    exact Finsupp.mapDomain_support
  exact Finset.mem_image.mp (hs hY)

/-- The two-plane coordinate matrix for a complex off-diagonal scalar. -/
noncomputable def rectangleOffDiagonal (z : ℂ) : Matrix (Fin 2) (Fin 2) ℂ :=
  !![0, z; star z, 0]

/-- Exact determinant, including arbitrary imaginary parts and zero scalars. -/
theorem rectangleOffDiagonal_det (z : ℂ) :
    (rectangleOffDiagonal z).det.re = -Complex.normSq z := by
  simp [rectangleOffDiagonal, Matrix.det_fin_two, Complex.mul_conj]

/-- The determinant of a difference has the desired sign for arbitrary complex scalars. -/
theorem rectangleOffDiagonal_difference (z z' : ℂ) :
    (rectangleOffDiagonal z - rectangleOffDiagonal z').det.re = -‖z-z'‖ ^ 2 := by
  have heq : rectangleOffDiagonal z - rectangleOffDiagonal z' = rectangleOffDiagonal (z-z') := by
    ext i j
    fin_cases i <;> fin_cases j <;> simp [rectangleOffDiagonal, Matrix.sub_apply]
  rw [heq, rectangleOffDiagonal_det, Complex.sq_norm]

/-- No normalization is needed when the rectangular coefficient is zero. -/
theorem rectangleDilation_zero_coefficient (M : rectangleModel ι E F) (i : ι)
    (hzero : rectangleCoefficient M i = 0) (z : ℂ) :
    (rectangleDilation M i z).val = 0 := by
  ext (a | a) (b | b) <;> simp [rectangleDilation, hzero, Matrix.fromBlocks]

/-- A zero left or right vector makes the rectangular rank-one coefficient zero. -/
theorem rectangleCoefficient_zero_of_left (M : rectangleModel ι E F) (i : ι)
    (h : M.left i = 0) : rectangleCoefficient M i = 0 := by
  ext e f
  simp [rectangleCoefficient, h]

theorem rectangleCoefficient_zero_of_right (M : rectangleModel ι E F) (i : ι)
    (h : M.right i = 0) : rectangleCoefficient M i = 0 := by
  ext e f
  simp [rectangleCoefficient, h]

/-- For a zero coefficient the pushed-forward law is the actual zero Dirac law. -/
theorem rectangleDilationLaw_zero (M : rectangleModel ι E F) (i : ι)
    (hzero : rectangleCoefficient M i = 0) :
    rectangleDilationLaw M i = Convexity.StdSimplex.single
      (⟨0, Matrix.isHermitian_zero⟩ : matrixModel (E ⊕ F)) := by
  have hf : rectangleDilation M i = fun _ => (⟨0, Matrix.isHermitian_zero⟩ : matrixModel (E ⊕ F)) := by
    funext z
    apply Subtype.ext
    exact rectangleDilation_zero_coefficient M i hzero z
  rw [rectangleDilationLaw, hf, Convexity.StdSimplex.map_const]

/-- Every degenerate coefficient has a genuine zero-plane law with zero variance. -/
theorem rectangleZero_plane (M : rectangleModel ι E F) (i : ι)
    (hzero : rectangleCoefficient M i = 0) :
    ∃ L : planeLaw (E ⊕ F), L.law = rectangleDilationLaw M i ∧
      L.dimension = 0 ∧ planeCondition L ∧ planeVarianceValue L = 0 := by
  let O : matrixModel (E ⊕ F) := ⟨0, Matrix.isHermitian_zero⟩
  have hJ : (0 : Matrix (E ⊕ F) (Fin 0) ℂ)ᴴ * (0 : Matrix (E ⊕ F) (Fin 0) ℂ) = 1 := by
    ext i
    exact Fin.elim0 i
  let L := planeDirac O 0 (by decide) 0 hJ
  refine ⟨L, ?_, rfl, planeCondition_low_dimension L (by change 0 < 2; decide),
    planeVariance_low_dimension L (by change 0 < 2; decide)⟩
  change Convexity.StdSimplex.single O = rectangleDilationLaw M i
  exact (rectangleDilationLaw_zero M i hzero).symm

/-- A nonzero rank-one coefficient has two nonzero defining vectors. -/
theorem rectangleCoefficient_nonzero_vectors (M : rectangleModel ι E F) (i : ι)
    (h : rectangleCoefficient M i ≠ 0) : M.left i ≠ 0 ∧ M.right i ≠ 0 := by
  constructor
  · intro hz
    exact h (rectangleCoefficient_zero_of_left M i hz)
  · intro hz
    exact h (rectangleCoefficient_zero_of_right M i hz)

/-- The exact two-plane determinant with explicit vector-length factors. -/
theorem rectangleOffDiagonal_scaled_difference (z z' : ℂ) (a b : ℝ) :
    (rectangleOffDiagonal (((a*b : ℝ) : ℂ) * z) -
      rectangleOffDiagonal (((a*b : ℝ) : ℂ) * z')).det.re =
      -‖z-z'‖ ^ 2 * a ^ 2 * b ^ 2 := by
  rw [rectangleOffDiagonal_difference]
  have heq : (((a*b : ℝ) : ℂ) * z) - (((a*b : ℝ) : ℂ) * z') =
      (((a*b : ℝ) : ℂ) * (z-z')) := by ring
  rw [heq, norm_mul]
  simp only [Complex.norm_real, Real.norm_eq_abs, abs_mul, mul_pow, sq_abs]
  ring

/-- Existing one-by-one rank-one data give a nonzero actual dilation. -/
theorem rectangleDilation_nonzero_witness :
    ∃ (M : rectangleModel Unit Unit Unit) (i : Unit) (z : ℂ),
      rectangleCoefficient M i ≠ 0 ∧ (rectangleDilation M i z).val ≠ 0 := by
  refine ⟨rectangleExample, (), 1, ?_, ?_⟩
  · intro he
    have hv := congrFun (congrFun he ()) ()
    norm_num [rectangleCoefficient, rectangleExample] at hv
  · intro he
    have hv := congrFun (congrFun he (Sum.inl ())) (Sum.inr ())
    norm_num [rectangleDilation, rectangleCoefficient, rectangleExample, Matrix.fromBlocks] at hv

end AnisotropicBarriers

open Matrix
open scoped BigOperators

namespace AnisotropicBarriers.RectanglePlaneCore
noncomputable section

def length {E : Type*} [Fintype E] (v : E → ℂ) : ℝ := ‖(WithLp.toLp 2 v : EuclideanSpace ℂ E)‖

theorem length_pos {E : Type*} [Fintype E] {v : E → ℂ} (hv : v ≠ 0) : 0 < length v := by
  apply norm_pos_iff.mpr
  intro h
  apply hv
  simpa using congrArg WithLp.ofLp h

def unitCoord {E : Type*} [Fintype E] (v : E → ℂ) (e : E) : ℂ := v e / (length v : ℂ)

theorem unitCoord_sum {E : Type*} [Fintype E] (v : E → ℂ) (hv : v ≠ 0) :
    ∑ e, star (unitCoord v e) * unitCoord v e = 1 := by
  have hc : (length v : ℂ) ≠ 0 := Complex.ofReal_ne_zero.mpr (length_pos hv).ne'
  have hs : ∑ e, v e * star (v e) = (length v : ℂ)^2 :=
    inner_self_eq_norm_sq_to_K (𝕜 := ℂ) (WithLp.toLp 2 v : EuclideanSpace ℂ E)
  calc
    _ = ∑ e, (v e * star (v e)) / (length v : ℂ)^2 := by
      apply Finset.sum_congr rfl
      intro e _
      simp [unitCoord, div_eq_mul_inv, pow_two]
      ring
    _ = 1 := by rw [← Finset.sum_div, hs, div_self (pow_ne_zero _ hc)]

variable {E F ι : Type*} [Fintype E] [Fintype F] [DecidableEq E] [DecidableEq F]

def frame (l : E → ℂ) (r : F → ℂ) : Matrix (E ⊕ F) (Fin 2) ℂ :=
  fun x => Sum.elim (fun e => ![unitCoord l e, 0]) (fun f => ![0, unitCoord r f]) x

omit [DecidableEq E] [DecidableEq F] in
theorem frame_iso (l : E → ℂ) (r : F → ℂ) (hl : l ≠ 0) (hr : r ≠ 0) :
    (frame l r)ᴴ * frame l r = 1 := by
  have hL : ∑ e, (starRingEnd ℂ) (unitCoord l e) * unitCoord l e = 1 := unitCoord_sum l hl
  have hR : ∑ f, (starRingEnd ℂ) (unitCoord r f) * unitCoord r f = 1 := unitCoord_sum r hr
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [frame, Matrix.mul_apply, Matrix.conjTranspose_apply, Fintype.sum_sum_type,
      hL, hR]

omit [DecidableEq E] [DecidableEq F] in
theorem frame_dilation (M : rectangleModel ι E F) (i : ι) (z : ℂ)
    (hl : M.left i ≠ 0) (hr : M.right i ≠ 0) :
    (rectangleDilation M i z).val =
      frame (M.left i) (M.right i) *
      rectangleOffDiagonal (((length (M.left i) * length (M.right i) : ℝ) : ℂ) * z) *
      (frame (M.left i) (M.right i))ᴴ := by
  have hL : (length (M.left i) : ℂ) ≠ 0 := Complex.ofReal_ne_zero.mpr (length_pos hl).ne'
  have hR : (length (M.right i) : ℂ) ≠ 0 := Complex.ofReal_ne_zero.mpr (length_pos hr).ne'
  ext x y
  rcases x with x | x <;> rcases y with y | y <;>
    simp [rectangleDilation, rectangleCoefficient, frame, rectangleOffDiagonal, unitCoord,
      Matrix.mul_apply, Fin.sum_univ_two, Matrix.conjTranspose_apply, Matrix.fromBlocks,
      Matrix.smul_apply, smul_eq_mul, Complex.ofReal_mul] <;>
    field_simp [hL, hR]

theorem expect_map {α β W : Type*} [AddCommMonoid W] [Module ℝ W] (p : finiteLaw α)
    (f : α → β) (g : β → W) :
    finiteLawExpect (p.map f) g = finiteLawExpect p (fun a => g (f a)) :=
  Finsupp.sum_mapDomain_index (h := fun b s => s • g b) (fun _ => zero_smul _ _)
    (fun b m n => add_smul m n (g b))

def dilLinear (M : rectangleModel ι E F) (i : ι) : ℂ →ₗ[ℝ] Matrix (E ⊕ F) (E ⊕ F) ℂ where
  toFun z := (rectangleDilation M i z).val
  map_add' z v := by
    ext x y
    cases x <;> cases y <;> simp [rectangleDilation, Matrix.fromBlocks, add_smul, Matrix.conjTranspose_add]
  map_smul' c z := by
    ext x y
    cases x <;> cases y <;> simp [rectangleDilation, Matrix.fromBlocks, Matrix.conjTranspose_apply,
      smul_eq_mul, Complex.real_smul, mul_left_comm, mul_comm]

omit [Fintype E] [Fintype F] [DecidableEq E] [DecidableEq F] in
theorem mean_dilation (M : rectangleModel ι E F) (i : ι) :
    finiteLawExpect (rectangleDilationLaw M i) (fun y => y.val) =
      (rectangleDilation M i (rectangleMean M i)).val := by
  rw [rectangleDilationLaw, expect_map]
  change (∑ z ∈ finiteLawSupport (M.law i), (M.law i).weights z • dilLinear M i z) =
    dilLinear M i (∑ z ∈ finiteLawSupport (M.law i), (M.law i).weights z • z)
  simp only [map_sum, map_smul]

end
end AnisotropicBarriers.RectanglePlaneCore


namespace AnisotropicBarriers.RectanglePlaneCore
noncomputable section
variable {E F ι : Type*} [Fintype E] [Fintype F] [DecidableEq E] [DecidableEq F]

theorem compress_sandwich {T : Type*} [Fintype T] (J : Matrix T (Fin 2) ℂ)
    (hJ : Jᴴ * J = 1) (C : Matrix (Fin 2) (Fin 2) ℂ) :
    Jᴴ * (J * C * Jᴴ) * J = C := by
  calc _ = (Jᴴ * J) * C * (Jᴴ * J) := by simp only [Matrix.mul_assoc]
       _ = C := by rw [hJ, Matrix.one_mul, Matrix.mul_one]

theorem project_sandwich {T : Type*} [Fintype T] (J : Matrix T (Fin 2) ℂ)
    (hJ : Jᴴ * J = 1) (C : Matrix (Fin 2) (Fin 2) ℂ) :
    (J * Jᴴ) * (J * C * Jᴴ) * (J * Jᴴ) = J * C * Jᴴ := by
  calc _ = J * (Jᴴ * J) * C * (Jᴴ * J) * Jᴴ := by simp only [Matrix.mul_assoc]
       _ = _ := by rw [hJ, Matrix.mul_one, Matrix.mul_one]

variable [Fintype ι]

theorem project_atom (M : rectangleModel ι E F) (i : ι)
    (h : rectangleCoefficient M i ≠ 0) (z : ℂ) :
    let J := frame (M.left i) (M.right i)
    (J * Jᴴ) * (rectangleDilation M i z).val * (J * Jᴴ) = (rectangleDilation M i z).val := by
  obtain ⟨hl, hr⟩ := rectangleCoefficient_nonzero_vectors M i h
  dsimp only
  rw [frame_dilation M i z hl hr]
  exact project_sandwich _ (frame_iso _ _ hl hr) _

theorem restrict_atom (M : rectangleModel ι E F) (i : ι)
    (h : rectangleCoefficient M i ≠ 0) (z : ℂ) :
    let J := frame (M.left i) (M.right i)
    Jᴴ * (rectangleDilation M i z).val * J =
      rectangleOffDiagonal (((length (M.left i) * length (M.right i) : ℝ) : ℂ) * z) := by
  obtain ⟨hl, hr⟩ := rectangleCoefficient_nonzero_vectors M i h
  dsimp only
  rw [frame_dilation M i z hl hr]
  exact compress_sandwich _ (frame_iso _ _ hl hr) _

omit [Fintype ι] [Fintype E] [Fintype F] [DecidableEq E] [DecidableEq F] in
theorem dilation_injective (M : rectangleModel ι E F) (i : ι)
    (h : rectangleCoefficient M i ≠ 0) : Function.Injective (rectangleDilation M i) := by
  intro z z' he
  apply smul_left_injective ℂ h
  exact congrArg (fun y : matrixModel (E ⊕ F) => y.val.toBlocks₁₂) he

theorem dilation_exact_support (M : rectangleModel ι E F) (i : ι)
    (h : rectangleCoefficient M i ≠ 0) :
    finiteLawSupport (rectangleDilationLaw M i) =
      (by classical exact (finiteLawSupport (M.law i)).image (rectangleDilation M i)) := by
  classical
  exact Finsupp.mapDomain_support_of_injective (dilation_injective M i h) _

def nonzeroLaw (M : rectangleModel ι E F) (i : ι) (h : rectangleCoefficient M i ≠ 0) :
    planeLaw (E ⊕ F) where
  law := rectangleDilationLaw M i
  dimension := 2
  dimension_le_two := le_rfl
  frame := frame (M.left i) (M.right i)
  frame_orthonormal := frame_iso _ _ (rectangleCoefficient_nonzero_vectors M i h).1
    (rectangleCoefficient_nonzero_vectors M i h).2
  affine_support := by
    intro Y hY Y' hY'
    obtain ⟨z, _, rfl⟩ := rectangleDilation_support_original M i _ hY
    obtain ⟨z', _, rfl⟩ := rectangleDilation_support_original M i _ hY'
    rw [Matrix.mul_sub, Matrix.sub_mul, project_atom M i h z, project_atom M i h z']

theorem det_difference (M : rectangleModel ι E F) (i : ι)
    (h : rectangleCoefficient M i ≠ 0) (z z' : ℂ) :
    (planeRestrict (nonzeroLaw M i h) ((rectangleDilation M i z).val -
      (rectangleDilation M i z').val)).det.re =
      -‖z - z'‖ ^ 2 * length (M.left i) ^ 2 * length (M.right i) ^ 2 := by
  let J := frame (M.left i) (M.right i)
  change (Jᴴ * (_ - _) * J).det.re = _
  rw [Matrix.mul_sub, Matrix.sub_mul, restrict_atom M i h z, restrict_atom M i h z']
  exact rectangleOffDiagonal_scaled_difference z z' _ _

/-- The restricted difference determinant is exactly the real negative scalar in ℂ. -/
theorem det_difference_complex (M : rectangleModel ι E F) (i : ι)
    (h : rectangleCoefficient M i ≠ 0) (z z' : ℂ) :
    (planeRestrict (nonzeroLaw M i h) ((rectangleDilation M i z).val -
      (rectangleDilation M i z').val)).det =
      ((-‖z - z'‖ ^ 2 * length (M.left i) ^ 2 * length (M.right i) ^ 2 : ℝ) : ℂ) := by
  let Y : matrixModel (E ⊕ F) := ⟨(rectangleDilation M i z).val - (rectangleDilation M i z').val,
    (rectangleDilation M i z).property.sub (rectangleDilation M i z').property⟩
  have him := Complex.conj_eq_iff_im.mp (planeRestrict_det_real (nonzeroLaw M i h) Y)
  have hreal : ((planeRestrict (nonzeroLaw M i h) Y.val).det.re : ℂ) =
      (planeRestrict (nonzeroLaw M i h) Y.val).det := by
    apply Complex.ext <;> simp [him]
  change (planeRestrict (nonzeroLaw M i h) Y.val).det = _
  rw [← hreal]
  exact congrArg Complex.ofReal (det_difference M i h z z')

theorem condition (M : rectangleModel ι E F) (i : ι) (h : rectangleCoefficient M i ≠ 0) :
    planeCondition (nonzeroLaw M i h) := by
  intro _ Y hY Y' hY'
  obtain ⟨z, _, rfl⟩ := rectangleDilation_support_original M i _ hY
  obtain ⟨z', _, rfl⟩ := rectangleDilation_support_original M i _ hY'
  rw [det_difference]
  exact mul_nonpos_of_nonpos_of_nonneg
    (mul_nonpos_of_nonpos_of_nonneg (neg_nonpos.mpr (sq_nonneg _)) (sq_nonneg _)) (sq_nonneg _)

theorem variance (M : rectangleModel ι E F) (i : ι) (h : rectangleCoefficient M i ≠ 0) :
    planeVarianceValue (nonzeroLaw M i h) =
      rectangleVariance M i * length (M.left i) ^ 2 * length (M.right i) ^ 2 := by
  let L := nonzeroLaw M i h
  have hm : planeMean L = (rectangleDilation M i (rectangleMean M i)).val := mean_dilation M i
  have he (z : ℂ) : (planeRestrict L (planeCentered L (rectangleDilation M i z))).det.re =
      -‖z - rectangleMean M i‖ ^ 2 * length (M.left i) ^ 2 * length (M.right i) ^ 2 := by
    rw [planeCentered, hm]
    exact det_difference M i h z (rectangleMean M i)
  change planeVarianceValue L = _
  rw [((planeVariance L (condition M i h)).2.1 (show L.dimension = 2 from rfl)).1]
  change -(finiteLawExpect ((M.law i).map (rectangleDilation M i))
    (fun Y => (planeRestrict L (planeCentered L Y)).det.re)) = _
  rw [expect_map]
  simp only [he, rectangleVariance, finiteLawExpect, smul_eq_mul, Finset.sum_mul, ← Finset.sum_neg_distrib]
  apply Finset.sum_congr rfl
  intro z _
  ring

end
end AnisotropicBarriers.RectanglePlaneCore

namespace AnisotropicBarriers
open RectanglePlaneCore
noncomputable section
variable {E F ι : Type*} [Fintype ι] [Fintype E] [Fintype F] [DecidableEq E] [DecidableEq F]

/-- The actual dilation law for a nonzero rectangular rank-one coefficient has
a two-dimensional isometric support plane and the exact scalar variance. -/
theorem dilatedPlane (M : rectangleModel ι E F) (i : ι) (h : rectangleCoefficient M i ≠ 0) :
    let J := frame (M.left i) (M.right i)
    ∃ L : planeLaw (E ⊕ F), L.law = rectangleDilationLaw M i ∧ L.dimension = 2 ∧
      planeCondition L ∧ Jᴴ * J = 1 ∧ planeProjection L = J * Jᴴ ∧
      (∀ z : ℂ, planeProjection L * (rectangleDilation M i z).val * planeProjection L =
        (rectangleDilation M i z).val) ∧
      (∀ z z' : ℂ, (planeRestrict L ((rectangleDilation M i z).val -
        (rectangleDilation M i z').val)).det.re =
        -‖z - z'‖ ^ 2 * length (M.left i) ^ 2 * length (M.right i) ^ 2) ∧
      (∀ z z' : ℂ, (planeRestrict L ((rectangleDilation M i z).val -
        (rectangleDilation M i z').val)).det =
        ((-‖z - z'‖ ^ 2 * length (M.left i) ^ 2 * length (M.right i) ^ 2 : ℝ) : ℂ)) ∧
      planeVarianceValue L = rectangleVariance M i * length (M.left i) ^ 2 * length (M.right i) ^ 2 := by
  refine ⟨nonzeroLaw M i h, rfl, rfl, condition M i h, ?_, rfl, ?_,
    det_difference M i h, det_difference_complex M i h, variance M i h⟩
  · exact frame_iso _ _ (rectangleCoefficient_nonzero_vectors M i h).1
      (rectangleCoefficient_nonzero_vectors M i h).2
  · exact project_atom M i h

end
end AnisotropicBarriers

namespace AnisotropicBarriers

/-- Nonzero rank-one data with two positive-mass, genuinely complex atoms. -/
theorem dilatedPlane_complex_support_witness :
    ∃ M : rectangleModel Unit Unit Unit,
      0 < (M.law ()).weights 1 ∧ 0 < (M.law ()).weights Complex.I ∧
      rectangleCoefficient M () ≠ 0 ∧
      ∃ L : planeLaw (Unit ⊕ Unit), L.law = rectangleDilationLaw M () ∧
        L.dimension = 2 ∧ planeCondition L ∧
        planeVarianceValue L = rectangleVariance M () *
          RectanglePlaneCore.length (M.left ()) ^ 2 * RectanglePlaneCore.length (M.right ()) ^ 2 := by
  classical
  let p : finiteLaw ℂ := Convexity.StdSimplex.duple 1 Complex.I
    (by norm_num : (0:ℝ) ≤ 1/2) (by norm_num : (0:ℝ) ≤ 1/2) (by norm_num)
  let M : rectangleModel Unit Unit Unit := ⟨fun _ _ => 1, fun _ _ => 1, fun _ => p⟩
  have hne : (1 : ℂ) ≠ Complex.I := by
    intro he
    have hi := congrArg Complex.im he
    norm_num at hi
  have hs : finiteLawSupport p = {1, Complex.I} :=
    finiteLawDuple_support hne (by norm_num) (by norm_num) (by norm_num)
  have hc : rectangleCoefficient M () ≠ 0 := by
    intro he
    have hv := congrFun (congrFun he ()) ()
    norm_num [rectangleCoefficient, M] at hv
  refine ⟨M, ?_, ?_, hc, ?_⟩
  · apply (finiteLawSupport_iff _ _).mp
    change (1 : ℂ) ∈ finiteLawSupport p
    rw [hs]
    simp
  · apply (finiteLawSupport_iff _ _).mp
    change Complex.I ∈ finiteLawSupport p
    rw [hs]
    simp
  · obtain ⟨L, hL, hd, hcond, _, _, _, _, _, hv⟩ := dilatedPlane M () hc
    exact ⟨L, hL, hd, hcond, hv⟩

end AnisotropicBarriers
