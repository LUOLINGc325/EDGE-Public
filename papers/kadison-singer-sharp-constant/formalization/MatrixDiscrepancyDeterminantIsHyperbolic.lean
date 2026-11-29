import MatrixDiscrepancyHyperbolicityAndPolarizationInterface
import Mathlib.Analysis.Matrix.PosDef
import Mathlib.Analysis.Matrix.Order

open Matrix
open scoped BigOperators ComplexOrder Matrix.Norms.L2Operator

namespace AnisotropicBarriers

noncomputable section
variable {ι : Type*} [Fintype ι] [DecidableEq ι]

/-- The determinant in the independent complex matrix coordinates. -/
def determinantPolynomial : CoordinatePolynomial ι :=
  (Matrix.mvPolynomialX ι ι ℂ).det

theorem determinantPolynomial_eval (A : Matrix ι ι ℂ) :
    coordinateEval A determinantPolynomial = A.det := by
  exact Matrix.eval_det_mvPolynomialX ι ℂ _

theorem determinantPolynomial_real : RealOnHermitian (determinantPolynomial (ι := ι)) := by
  intro A
  rw [determinantPolynomial_eval, ← Matrix.det_conjTranspose, A.property.eq]

theorem determinantPolynomial_homogeneous :
    (determinantPolynomial (ι := ι)).IsHomogeneous (Fintype.card ι) := by
  rw [determinantPolynomial, Matrix.det_apply]
  apply MvPolynomial.IsHomogeneous.sum
  intro σ hσ
  have hp : (∏ i : ι, MvPolynomial.X (σ i, i) : CoordinatePolynomial ι).IsHomogeneous (Fintype.card ι) := by
    simpa using (MvPolynomial.IsHomogeneous.prod (Finset.univ : Finset ι)
      (fun i => (MvPolynomial.X (σ i, i) : CoordinatePolynomial ι)) (fun _ => 1)
      (fun i _ => MvPolynomial.isHomogeneous_X ℂ (σ i, i)))
  rcases Int.units_eq_one_or (Equiv.Perm.sign σ) with hs | hs
  · simpa [hs, Matrix.mvPolynomialX_apply] using hp
  · simpa [hs, Matrix.mvPolynomialX_apply] using hp.neg

/-- Scaling the underlying matrix multiplies the real determinant by the
expected power. -/
theorem determinant_real_homogeneous (A : matrixModel ι) (c : ℝ) :
    ((c : ℂ) • A.val).det.re = c ^ Fintype.card ι * A.val.det.re := by
  rw [Matrix.det_smul]
  have hreal : A.val.det.im = 0 := Complex.conj_eq_iff_im.mp (by
    simpa [Complex.star_def, determinantPolynomial_eval] using (determinantPolynomial_real A))
  simp only [Complex.mul_re, ← Complex.ofReal_pow, Complex.ofReal_re, Complex.ofReal_im,
    zero_mul, sub_zero]

/-- Factorization of every complex identity-line evaluation by the real
Hermitian eigenvalues, with no invertibility hypothesis. -/
theorem determinant_shift_factor (A : matrixModel ι) (z : ℂ) :
    (A.val + z • (1 : Matrix ι ι ℂ)).det = ∏ i, ((A.property.eigenvalues i : ℂ) + z) := by
  let U : Matrix ι ι ℂ := A.property.eigenvectorUnitary
  let D : Matrix ι ι ℂ := Matrix.diagonal (fun i => (A.property.eigenvalues i : ℂ))
  have hu : U * Uᴴ = 1 := by
    have h := Unitary.coe_mul_star_self A.property.eigenvectorUnitary
    simpa [U, Matrix.star_eq_conjTranspose] using h
  have hA : A.val = U * D * Uᴴ := by
    simpa [U, D, Unitary.conjStarAlgAut_apply, Function.comp_def,
      Matrix.star_eq_conjTranspose] using A.property.spectral_theorem
  have hdiag : Matrix.diagonal (fun i => (A.property.eigenvalues i : ℂ) + z) =
      D + z • (1 : Matrix ι ι ℂ) := by
    ext i j
    by_cases h : i = j <;> simp [D, Matrix.diagonal_apply, Matrix.one_apply, h]
  have hmat : A.val + z • (1 : Matrix ι ι ℂ) =
      U * Matrix.diagonal (fun i => (A.property.eigenvalues i : ℂ) + z) * Uᴴ := by
    conv_lhs => rw [hA]
    rw [hdiag, Matrix.mul_add, Matrix.add_mul, Matrix.mul_smul, Matrix.smul_mul,
      Matrix.mul_one, hu]
  have hdet : U.det * Uᴴ.det = 1 := by
    simpa only [Matrix.det_mul, Matrix.det_one] using congrArg Matrix.det hu
  rw [hmat, Matrix.det_mul, Matrix.det_mul, Matrix.det_diagonal]
  calc
    _ = (U.det * Uᴴ.det) * ∏ i, ((A.property.eigenvalues i : ℂ) + z) := by ring
    _ = _ := by rw [hdet, one_mul]

/-- The real line polynomial factors as ∏(t+λᵢ). -/
theorem determinant_real_line_factor (A : matrixModel ι) :
    realCoordinateLine determinantPolynomial A determinantDirection =
      ∏ i : ι, (Polynomial.X + Polynomial.C (A.property.eigenvalues i)) := by
  apply Polynomial.map_injective Complex.ofRealHom Complex.ofReal_injective
  rw [realCoordinateLine_complexification _ determinantPolynomial_real]
  apply Polynomial.funext
  intro z
  rw [coordinateLine_eval, determinantPolynomial_eval]
  simpa [determinantDirection, Polynomial.map_prod, Polynomial.eval_prod, add_comm] using determinant_shift_factor A z

/-- The real determinant is hyperbolic in the identity direction. -/
def determinantCone : coneModel ι where
  polynomial := determinantPolynomial
  degree := Fintype.card ι
  direction := determinantDirection
  realRestriction := determinantPolynomial_real
  homogeneous := determinantPolynomial_homogeneous
  direction_positive := by simp [determinantDirection, determinantPolynomial_eval]
  line_splits := fun A => by
    rw [determinant_real_line_factor]
    apply Polynomial.Splits.prod
    intro i _
    exact Polynomial.Splits.X_add_C _

/-- Generalized roots of det in the identity direction are exactly the
real eigenvalues, including their multiplicity. -/
theorem determinant_generalizedRoots (A : matrixModel ι) :
    generalizedRoots determinantCone A = Multiset.map A.property.eigenvalues Finset.univ.val := by
  unfold generalizedRoots
  change (realCoordinateLine determinantPolynomial A determinantDirection).roots.map Neg.neg = _
  rw [determinant_real_line_factor, Polynomial.roots_prod]
  · simp [Multiset.bind_singleton, Multiset.map_map, Function.comp_def]
  · simp [Finset.prod_ne_zero_iff, Polynomial.Monic.ne_zero, Polynomial.monic_X_add_C]

/-- The determinant hyperbolicity cone is exactly the positive definite cone. -/
theorem determinant_openCone :
    hyperbolicOpenCone (determinantCone (ι := ι)) = {A : matrixModel ι | A.val.PosDef} := by
  ext A
  rw [Set.mem_setOf_eq, hyperbolicOpenCone, Set.mem_setOf_eq, determinant_generalizedRoots]
  rw [A.property.posDef_iff_eigenvalues_pos]
  simp [Multiset.mem_map]

/-- The closure of the determinant cone is precisely the PSD cone. -/
theorem determinant_closedCone :
    hyperbolicClosedCone (determinantCone (ι := ι)) = {A : matrixModel ι | A.val.PosSemidef} := by
  rw [hyperbolicClosedCone, determinant_openCone]
  apply Set.Subset.antisymm
  · apply closure_minimal
    · intro A hA
      exact hA.posSemidef
    · exact Matrix.posSemidef_is_closed.preimage continuous_subtype_val
  · intro A hA
    have hherm (t : ℝ) : (t • (1 : Matrix ι ι ℂ) + A.val).IsHermitian :=
      (Matrix.isHermitian_one.smul (IsSelfAdjoint.all t)).add A.property
    let B : ℝ → matrixModel ι := fun t => ⟨t • (1 : Matrix ι ι ℂ) + A.val, hherm t⟩
    have hBcont : Continuous B := by
      apply Continuous.subtype_mk
      fun_prop
    have hB0 : B 0 = A := by
      apply Subtype.ext
      simp [B]
    have hlim : Filter.Tendsto (fun n : ℕ => B (1 / ((n : ℝ) + 1))) Filter.atTop (nhds A) := by
      have h := hBcont.continuousAt.tendsto.comp
        (tendsto_one_div_add_atTop_nhds_zero_nat : Filter.Tendsto
          (fun n : ℕ => 1 / ((n : ℝ) + 1)) Filter.atTop (nhds 0))
      simpa [hB0, Function.comp_def] using h
    apply mem_closure_of_tendsto hlim
    apply Filter.Eventually.of_forall
    intro n
    change ((1 / ((n : ℝ) + 1)) • (1 : Matrix ι ι ℂ) + A.val).PosDef
    exact (Matrix.PosDef.one.smul (by positivity : (0 : ℝ) < 1 / ((n : ℝ) + 1))).add_posSemidef hA

/-- Every identity-line polynomial is monic of exactly the matrix dimension. -/
theorem determinant_real_line_monic_degree (A : matrixModel ι) :
    (realCoordinateLine determinantPolynomial A determinantDirection).Monic ∧
      (realCoordinateLine determinantPolynomial A determinantDirection).natDegree = Fintype.card ι := by
  rw [determinant_real_line_factor]
  constructor
  · exact Polynomial.monic_prod_of_monic _ _ (fun i _ => Polynomial.monic_X_add_C _)
  · rw [Polynomial.natDegree_prod]
    · simp
    · intro i hi
      exact (Polynomial.monic_X_add_C _).ne_zero

/-- Identity has generalized roots +1, so the sign convention is checked. -/
theorem determinant_identity_roots (r : ℝ)
    (hr : r ∈ generalizedRoots (determinantCone (ι := ι)) determinantDirection) : r = 1 := by
  rw [determinant_generalizedRoots] at hr
  obtain ⟨i, hi, rfl⟩ := Multiset.mem_map.mp hr
  letI : Nonempty ι := ⟨i⟩
  have h := (determinantDirection (ι := ι)).property.eigenvalues_mem_spectrum_real i
  simpa [determinantDirection, spectrum.one_eq] using h

/-- In dimension zero det is the constant 1 and has no roots. -/
theorem determinant_empty [IsEmpty ι] (A : matrixModel ι) :
    coordinateEval A.val determinantPolynomial = 1 ∧
      realCoordinateLine determinantPolynomial A determinantDirection = 1 ∧
      generalizedRoots determinantCone A = 0 := by
  refine ⟨?_, ?_, ?_⟩
  · rw [determinantPolynomial_eval, Matrix.det_isEmpty]
  · rw [determinant_real_line_factor]
    simp
  · rw [determinant_generalizedRoots]
    simp

/-- The real determinant is homogeneous and hyperbolic in I, and its open
and closed cones are exactly the positive definite and semidefinite cones. -/
theorem detHyperbolic :
    (determinantCone (ι := ι)).polynomial = determinantPolynomial ∧
    (determinantCone (ι := ι)).degree = Fintype.card ι ∧
    (determinantCone (ι := ι)).direction = determinantDirection ∧
    (∀ A, generalizedRoots (determinantCone (ι := ι)) A =
      Multiset.map A.property.eigenvalues Finset.univ.val) ∧
    hyperbolicOpenCone (determinantCone (ι := ι)) = {A : matrixModel ι | A.val.PosDef} ∧
    hyperbolicClosedCone (determinantCone (ι := ι)) = {A : matrixModel ι | A.val.PosSemidef} :=
  ⟨rfl, rfl, rfl, determinant_generalizedRoots, determinant_openCone, determinant_closedCone⟩

example : determinantDirection (ι := Fin 1) ∈ hyperbolicOpenCone determinantCone := by
  rw [determinant_openCone]
  exact Matrix.PosDef.one

example : (1 : ℝ) ∈ generalizedRoots (determinantCone (ι := Fin 1)) determinantDirection := by
  have he : ∃ r : ℝ, r ∈ generalizedRoots (determinantCone (ι := Fin 1)) determinantDirection := by
    rw [determinant_generalizedRoots]
    exact ⟨_, Multiset.mem_map.mpr ⟨0, by simp, rfl⟩⟩
  obtain ⟨r, hr⟩ := he
  rwa [determinant_identity_roots r hr] at hr

example : (⟨(0 : Matrix (Fin 1) (Fin 1) ℂ), Matrix.isHermitian_zero⟩ : matrixModel (Fin 1)) ∈
    hyperbolicClosedCone determinantCone := by
  rw [determinant_closedCone]
  exact Matrix.PosSemidef.zero

end
end AnisotropicBarriers
