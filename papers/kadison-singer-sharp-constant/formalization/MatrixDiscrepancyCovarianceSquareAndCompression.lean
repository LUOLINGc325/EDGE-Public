import MatrixDiscrepancyPairedDeterminantAndCovariance

open Matrix
open scoped BigOperators ComplexOrder

namespace AnisotropicBarriers

noncomputable section
variable {ι Λ : Type*} [Fintype ι] [DecidableEq ι] [Fintype Λ]

/-- The vector appearing on the right side of the covariance square. -/
def pairSquareVector (u l r : ι → ℂ) : ι → ℂ :=
  (star u ⬝ᵥ l) • r - (star u ⬝ᵥ r) • l

theorem star_dot_symm (u v : ι → ℂ) :
    star (star u ⬝ᵥ v) = star v ⬝ᵥ u := by
  simp [dotProduct, map_sum, star_mul, mul_comm]

/-- The algebraic identity for one pair, valid even without Hermiticity. -/
theorem pairSquare_one (u l r : ι → ℂ) (G : Matrix ι ι ℂ) :
    matrixSesquilinear
      (matrixSesquilinear G r r • rankOneMatrix l l +
       matrixSesquilinear G l l • rankOneMatrix r r -
       matrixSesquilinear G l r • rankOneMatrix l r -
       matrixSesquilinear G r l • rankOneMatrix r l) u u =
    matrixSesquilinear G (pairSquareVector u l r) (pairSquareVector u l r) := by
  simp [matrixSesquilinear, pairSquareVector, rankOneMatrix, Matrix.vecMulVec_mulVec,
    Matrix.add_mulVec, Matrix.sub_mulVec, Matrix.smul_mulVec, Matrix.mulVec_smul, Matrix.mulVec_sub,
    dotProduct_smul, smul_dotProduct, dotProduct_sub, sub_dotProduct, star_sub, star_smul,
    smul_eq_mul]
  rw [← star_dot_symm u l, ← star_dot_symm u r]
  simp only [RCLike.star_def]
  ring

/-- Formula (1), for every test vector and even for arbitrary complex G. -/
theorem covarianceSquare (l r : Λ → ι → ℂ) (w : Λ → ℝ)
    (G : Matrix ι ι ℂ) (u : ι → ℂ) :
    matrixSesquilinear (pairCovariance l r w G) u u =
      ∑ i, (w i : ℂ) * matrixSesquilinear G
        (pairSquareVector u (l i) (r i)) (pairSquareVector u (l i) (r i)) := by
  unfold pairCovariance matrixSesquilinear
  rw [Matrix.sum_mulVec, dotProduct_sum]
  apply Finset.sum_congr rfl
  intro i hi
  rw [Matrix.smul_mulVec, dotProduct_smul]
  simpa only [matrixSesquilinear, smul_eq_mul] using
    congrArg (fun z : ℂ => (w i : ℂ) * z) (pairSquare_one u (l i) (r i) G)

/-- The covariance is Hermitian for every Hermitian probe. -/
theorem covarianceHermitian (l r : Λ → ι → ℂ) (w : Λ → ℝ)
    (G : Matrix ι ι ℂ) (hG : G.IsHermitian) :
    (pairCovariance l r w G).IsHermitian := by
  have hstar (x y : ι → ℂ) : star (matrixSesquilinear G x y) = matrixSesquilinear G y x :=
    hG.star_dotProduct_mulVec_comm x y
  change (pairCovariance l r w G)ᴴ = pairCovariance l r w G
  simp only [pairCovariance, Matrix.conjTranspose_sum, Matrix.conjTranspose_smul,
    Matrix.conjTranspose_sub, Matrix.conjTranspose_add, rankOneMatrix,
    Matrix.conjTranspose_vecMulVec, star_star, Complex.star_def, Complex.conj_ofReal,
    ← Complex.star_def, hstar]
  apply Finset.sum_congr rfl
  intro i hi
  congr 1
  · simp
  · abel

/-- Nonnegative weights carry positive semidefinite probes to positive semidefinite covariances. -/
theorem covariancePosSemidef (l r : Λ → ι → ℂ) (w : Λ → ℝ)
    (hw : ∀ i, 0 ≤ w i) (G : Matrix ι ι ℂ) (hG : G.PosSemidef) :
    (pairCovariance l r w G).PosSemidef := by
  apply Matrix.posSemidef_iff_dotProduct_mulVec.mpr
  refine ⟨covarianceHermitian l r w G hG.isHermitian, fun u => ?_⟩
  change 0 ≤ matrixSesquilinear (pairCovariance l r w G) u u
  rw [covarianceSquare]
  apply Finset.sum_nonneg
  intro i hi
  apply mul_nonneg
  · exact RCLike.nonneg_iff.mpr ⟨hw i, by simp⟩
  · exact hG.dotProduct_mulVec_nonneg _

/-- Quadratic forms commute with matrix congruence. -/
theorem sesquilinear_congruence (G P : Matrix ι ι ℂ) (u : ι → ℂ) :
    matrixSesquilinear (Pᴴ * G * P) u u = matrixSesquilinear G (P *ᵥ u) (P *ᵥ u) := by
  simp only [matrixSesquilinear, Matrix.star_mulVec, dotProduct_mulVec, Matrix.vecMul_vecMul]

/-- Projecting both members of a pair projects its square vector. -/
theorem pairSquare_project (P : Matrix ι ι ℂ) (hP : P.IsHermitian)
    (u l r : ι → ℂ) :
    pairSquareVector u (P *ᵥ l) (P *ᵥ r) = P *ᵥ pairSquareVector (P *ᵥ u) l r := by
  have hdot (x : ι → ℂ) : star u ⬝ᵥ (P *ᵥ x) = star (P *ᵥ u) ⬝ᵥ x := by
    rw [Matrix.star_mulVec, dotProduct_mulVec, hP.eq]
  simp only [pairSquareVector, Matrix.mulVec_sub, Matrix.mulVec_smul, hdot]

/-- Compressing the pairs by a Hermitian contraction can only decrease the
covariance at the identity, relative to compression of the original covariance. -/
theorem covarianceCompression (l r : Λ → ι → ℂ) (w : Λ → ℝ)
    (hw : ∀ i, 0 ≤ w i) (P : Matrix ι ι ℂ) (hP : P.IsHermitian)
    (hcontract : (1 - Pᴴ * P).PosSemidef) :
    (Pᴴ * pairCovariance l r w 1 * P -
      pairCovariance (fun i => P *ᵥ l i) (fun i => P *ᵥ r i) w 1).PosSemidef := by
  let L := fun i => P *ᵥ l i
  let R := fun i => P *ᵥ r i
  have hh : (Pᴴ * pairCovariance l r w 1 * P).IsHermitian :=
    Matrix.isHermitian_conjTranspose_mul_mul P (covarianceHermitian l r w 1 Matrix.isHermitian_one)
  apply Matrix.posSemidef_iff_dotProduct_mulVec.mpr
  refine ⟨hh.sub (covarianceHermitian L R w 1 Matrix.isHermitian_one), fun u => ?_⟩
  rw [Matrix.sub_mulVec, dotProduct_sub, sub_nonneg]
  change matrixSesquilinear (pairCovariance L R w 1) u u ≤
    matrixSesquilinear (Pᴴ * pairCovariance l r w 1 * P) u u
  rw [sesquilinear_congruence, covarianceSquare, covarianceSquare]
  apply Finset.sum_le_sum
  intro i hi
  apply mul_le_mul_of_nonneg_left _ (RCLike.nonneg_iff.mpr ⟨hw i, by simp⟩)
  change matrixSesquilinear 1 (pairSquareVector u (P *ᵥ l i) (P *ᵥ r i)) _ ≤ _
  rw [pairSquare_project P hP]
  let z := pairSquareVector (P *ᵥ u) (l i) (r i)
  have hz := hcontract.dotProduct_mulVec_nonneg z
  rw [Matrix.sub_mulVec, dotProduct_sub, sub_nonneg] at hz
  have hq := sesquilinear_congruence (1 : Matrix ι ι ℂ) P z
  have hq' : matrixSesquilinear 1 (P *ᵥ z) (P *ᵥ z) =
      matrixSesquilinear (Pᴴ * P) z z := by simpa [Matrix.mul_one] using hq.symm
  change matrixSesquilinear 1 (P *ᵥ z) (P *ᵥ z) ≤ matrixSesquilinear 1 z z
  rw [hq']
  exact hz

/-- The orthogonal projection onto the complement of a unit coordinate vector. -/
def unitComplement (e : ι → ℂ) : Matrix ι ι ℂ := 1 - rankOneMatrix e e

@[simp] theorem unitComplement_apply (e x : ι → ℂ) :
    unitComplement e *ᵥ x = x - (star e ⬝ᵥ x) • e := by
  simp [unitComplement, rankOneMatrix, Matrix.sub_mulVec, Matrix.vecMulVec_mulVec]

/-- The complement removes the chosen unit direction. -/
theorem unitComplement_self (e : ι → ℂ) (he : star e ⬝ᵥ e = 1) :
    unitComplement e *ᵥ e = 0 := by
  simp [he]

/-- It fixes every vector orthogonal to the chosen direction. -/
theorem unitComplement_orthogonal (e x : ι → ℂ) (hx : star e ⬝ᵥ x = 0) :
    unitComplement e *ᵥ x = x := by
  simp [hx]

/-- A unit split has a self-adjoint contractive complementary projection. -/
theorem unitComplement_properties (e : ι → ℂ) (he : star e ⬝ᵥ e = 1) :
    (unitComplement e).IsHermitian ∧
      (1 - (unitComplement e)ᴴ * unitComplement e).PosSemidef := by
  let H := rankOneMatrix e e
  have hH : H.IsHermitian := rankOneMatrix_isHermitian e
  have hHsq : H * H = H := by
    simp [H, rankOneMatrix, Matrix.vecMulVec_mul_vecMulVec, he]
  have hP : (unitComplement e).IsHermitian := Matrix.isHermitian_one.sub hH
  refine ⟨hP, ?_⟩
  have heq : 1 - (unitComplement e)ᴴ * unitComplement e = H := by
    rw [hP.eq]
    change 1 - (1 - H) * (1 - H) = H
    calc
      1 - (1 - H) * (1 - H) = H + H - H * H := by noncomm_ring
      _ = H := by rw [hHsq]; abel
  rw [heq]
  exact Matrix.posSemidef_vecMulVec_self_star e

/-- The precise unit-split compression inequality, allowing overlapping,
dependent and zero pairs. -/
theorem covarianceUnitCompression (l r : Λ → ι → ℂ) (w : Λ → ℝ)
    (hw : ∀ i, 0 ≤ w i) (e : ι → ℂ) (he : star e ⬝ᵥ e = 1) :
    ((unitComplement e)ᴴ * pairCovariance l r w 1 * unitComplement e -
      pairCovariance (fun i => unitComplement e *ᵥ l i)
        (fun i => unitComplement e *ᵥ r i) w 1).PosSemidef := by
  obtain ⟨hP, hC⟩ := unitComplement_properties e he
  exact covarianceCompression l r w hw (unitComplement e) hP hC

end

/-- At zero weights the paired polynomial is the determinant and the associated
covariance is zero, for any finite family, including repeated pairs. -/
theorem covarianceZeroWeightData {ι Λ : Type*} [Fintype ι] [DecidableEq ι] [Fintype Λ]
    (l r : Λ → ι → ℂ) (G : Matrix ι ι ℂ) :
    pairPolynomial l r (fun _ => 0) = coordinateDeterminant ∧
      pairCovariance l r (fun _ => 0) G = 0 := by
  exact ⟨pairPolynomialOn_zero_weights _ l r, by simp [pairCovariance]⟩

end AnisotropicBarriers
