import MatrixDiscrepancyHermitianSpacesAndLoewnerOrder
import Mathlib.Analysis.Matrix.PosDef

open Matrix
open scoped ComplexOrder Matrix.Norms.L2Operator

namespace AnisotropicBarriers

variable {ι : Type*} [Fintype ι] [DecidableEq ι]

/-- Unitary conjugation of a diagonal matrix. -/
noncomputable def spectralDiagonal (U : Matrix.unitaryGroup ι ℂ) (d : ι → ℂ) : Matrix ι ι ℂ :=
  (U : Matrix ι ι ℂ) * Matrix.diagonal d * (U : Matrix ι ι ℂ)ᴴ

lemma spectralDiagonal_mul (U : Matrix.unitaryGroup ι ℂ) (d e : ι → ℂ) :
    spectralDiagonal U d * spectralDiagonal U e = spectralDiagonal U (fun i => d i * e i) := by
  have hU : (U : Matrix ι ι ℂ)ᴴ * (U : Matrix ι ι ℂ) = 1 := by
    simpa only [Matrix.star_eq_conjTranspose] using Unitary.coe_star_mul_self U
  unfold spectralDiagonal
  calc
    _ = (U : Matrix ι ι ℂ) * (Matrix.diagonal d * ((U : Matrix ι ι ℂ)ᴴ * (U : Matrix ι ι ℂ)) * Matrix.diagonal e) * (U : Matrix ι ι ℂ)ᴴ := by simp only [Matrix.mul_assoc]
    _ = _ := by simp [hU, Matrix.diagonal_mul_diagonal]

/-- The Moore–Penrose inverse: diagonal inversion, with zero sent to zero. -/
noncomputable def mpInverse (H : matrixModel ι) : Matrix ι ι ℂ :=
  spectralDiagonal H.property.eigenvectorUnitary (fun i => ((H.property.eigenvalues i : ℂ)⁻¹))

lemma spectralDiagonal_eigenvalues (H : matrixModel ι) :
    spectralDiagonal H.property.eigenvectorUnitary (fun i => (H.property.eigenvalues i : ℂ)) = H.val := by
  symm
  simpa [spectralDiagonal, Unitary.conjStarAlgAut_apply, Function.comp_def,
    Matrix.star_eq_conjTranspose] using H.property.spectral_theorem

/-- The first Moore–Penrose identity holds for every Hermitian matrix. -/
theorem mpInverse_mul_self_mul (H : matrixModel ι) : H.val * mpInverse H * H.val = H.val := by
  rw [← spectralDiagonal_eigenvalues H]
  unfold mpInverse
  rw [spectralDiagonal_mul, spectralDiagonal_mul]
  congr 1
  funext i
  simp

/-- The second Moore–Penrose identity. -/
theorem mpInverse_self_mul_self (H : matrixModel ι) : mpInverse H * H.val * mpInverse H = mpInverse H := by
  rw [← spectralDiagonal_eigenvalues H]
  unfold mpInverse
  rw [spectralDiagonal_mul, spectralDiagonal_mul]
  congr 1
  funext i
  by_cases h : (H.property.eigenvalues i : ℂ) = 0 <;> simp [h]

/-- The product with the pseudoinverse fixes all vectors in the range. -/
theorem mpInverse_range (H : matrixModel ι) (v : ι → ℂ)
    (hv : ∃ w, H.val *ᵥ w = v) : H.val *ᵥ (mpInverse H *ᵥ v) = v := by
  obtain ⟨w, rfl⟩ := hv
  simp only [Matrix.mulVec_mulVec]
  rw [← Matrix.mul_assoc, mpInverse_mul_self_mul]

/-- Diagonalizing with real spectral entries produces a Hermitian matrix. -/
theorem spectralDiagonal_real_hermitian (U : Matrix.unitaryGroup ι ℂ) (d : ι → ℝ) :
    (spectralDiagonal U (fun i => (d i : ℂ))).IsHermitian := by
  unfold spectralDiagonal Matrix.IsHermitian
  simp only [Matrix.conjTranspose_mul, Matrix.conjTranspose_conjTranspose,
    Matrix.diagonal_conjTranspose, Matrix.mul_assoc]
  have hd : star (fun i => (d i : ℂ)) = (fun i => (d i : ℂ)) := by
    funext i
    simp
  rw [hd]

/-- The spectral inverse is Hermitian, including at zero eigenvalues. -/
theorem mpInverse_hermitian (H : matrixModel ι) : (mpInverse H).IsHermitian := by
  have h := spectralDiagonal_real_hermitian H.property.eigenvectorUnitary
    (fun i => (H.property.eigenvalues i)⁻¹)
  simpa [mpInverse] using h

/-- A positive semidefinite matrix has a positive semidefinite pseudoinverse. -/
theorem mpInverse_posSemidef (H : matrixModel ι) (hH : H.val.PosSemidef) :
    (mpInverse H).PosSemidef := by
  have hd : (Matrix.diagonal (fun i => ((H.property.eigenvalues i)⁻¹ : ℝ) : ι → ℂ)).PosSemidef := by
    apply Matrix.PosSemidef.diagonal
    intro i
    change (0 : ℂ) ≤ ((H.property.eigenvalues i)⁻¹ : ℝ)
    exact_mod_cast inv_nonneg.mpr (hH.eigenvalues_nonneg i)
  have h := hd.mul_mul_conjTranspose_same (H.property.eigenvectorUnitary : Matrix ι ι ℂ)
  simpa [mpInverse, spectralDiagonal] using h

/-- A Hermitian matrix commutes with its spectral pseudoinverse. -/
theorem mpInverse_commute (H : matrixModel ι) : H.val * mpInverse H = mpInverse H * H.val := by
  rw [← spectralDiagonal_eigenvalues H]
  unfold mpInverse
  rw [spectralDiagonal_mul, spectralDiagonal_mul]
  congr 1
  funext i
  exact mul_comm _ _

/-- The range projection is Hermitian. -/
theorem mpInverse_projection_hermitian (H : matrixModel ι) :
    (H.val * mpInverse H).IsHermitian := by
  unfold Matrix.IsHermitian
  rw [Matrix.conjTranspose_mul, (mpInverse_hermitian H).eq, H.property.eq]
  exact (mpInverse_commute H).symm

/-- The range projection is idempotent. -/
theorem mpInverse_projection_idempotent (H : matrixModel ι) :
    (H.val * mpInverse H) * (H.val * mpInverse H) = H.val * mpInverse H := by
  rw [← Matrix.mul_assoc, mpInverse_mul_self_mul]

/-- The pseudoinverse kills the kernel of the original matrix. -/
theorem mpInverse_kernel (H : matrixModel ι) (v : ι → ℂ)
    (hv : H.val *ᵥ v = 0) : mpInverse H *ᵥ v = 0 := by
  have heq : mpInverse H * mpInverse H * H.val = mpInverse H := by
    rw [Matrix.mul_assoc, ← mpInverse_commute H, ← Matrix.mul_assoc, mpInverse_self_mul_self]
  rw [← heq, ← Matrix.mulVec_mulVec, hv, Matrix.mulVec_zero]

/-- For an invertible Hermitian matrix, the Moore–Penrose inverse is the ordinary inverse. -/
theorem mpInverse_eq_inv_of_isUnit (H : matrixModel ι) (hu : IsUnit H.val) :
    mpInverse H = H.val⁻¹ := by
  have hdet : IsUnit H.val.det := (Matrix.isUnit_iff_isUnit_det _).mp hu
  have hL := Matrix.nonsing_inv_mul H.val hdet
  have hR := Matrix.mul_nonsing_inv H.val hdet
  have h := mpInverse_mul_self_mul H
  calc
    mpInverse H = 1 * mpInverse H * 1 := by simp
    _ = (H.val⁻¹ * H.val) * mpInverse H * (H.val * H.val⁻¹) := by rw [hL, hR]
    _ = H.val⁻¹ * (H.val * mpInverse H * H.val) * H.val⁻¹ := by simp only [Matrix.mul_assoc]
    _ = H.val⁻¹ := by rw [h, hL, one_mul]

theorem mpInverse_eq_inv_of_posDef (H : matrixModel ι) (h : H.val.PosDef) :
    mpInverse H = H.val⁻¹ := mpInverse_eq_inv_of_isUnit H h.isUnit

/-- On the range, the energy of the inverse solution is the inverse quadratic. -/
theorem mpInverse_quadratic (H : matrixModel ι) (v : ι → ℂ)
    (hv : ∃ w, H.val *ᵥ w = v) :
    matrixQuadratic H.val (WithLp.toLp 2 (mpInverse H *ᵥ v)) =
      matrixQuadratic (mpInverse H) (WithLp.toLp 2 v) := by
  unfold matrixQuadratic
  simp only [mpInverse_range H v hv]
  rw [Matrix.star_dotProduct]
  simp only [Complex.star_def, Complex.conj_re]

/-- The inverse quadratic of a PSD matrix is nonnegative. -/
theorem mpInverse_quadratic_nonneg (H : matrixModel ι) (hH : H.val.PosSemidef)
    (v : ι → ℂ) : 0 ≤ matrixQuadratic (mpInverse H) (WithLp.toLp 2 v) := by
  simpa [matrixQuadratic] using (mpInverse_posSemidef H hH).re_dotProduct_nonneg v

/-- For a block-diagonal matrix, an invertible physical block of the
pseudoinverse is the ordinary inverse, without any auxiliary invertibility. -/
theorem mpInverse_physical_block {m n : Type*} [Fintype m] [Fintype n]
    [DecidableEq m] [DecidableEq n] (H : matrixModel (m ⊕ n))
    (Q : Matrix m m ℂ) (R : Matrix n n ℂ)
    (hblock : H.val = Matrix.fromBlocks Q 0 0 R) (hQ : Q.PosDef) :
    (mpInverse H).toBlocks₁₁ = Q⁻¹ := by
  let B := mpInverse H
  have hmat : Q * B.toBlocks₁₁ * Q = Q := by
    have h := mpInverse_mul_self_mul H
    change H.val * B * H.val = H.val at h
    rw [hblock, ← Matrix.fromBlocks_toBlocks B] at h
    simp only [Matrix.fromBlocks_multiply, Matrix.mul_zero, Matrix.zero_mul,
      add_zero, zero_add] at h
    have h11 := congrArg Matrix.toBlocks₁₁ h
    simpa using h11
  have hdet : IsUnit Q.det := (Matrix.isUnit_iff_isUnit_det _).mp hQ.isUnit
  have hL := Matrix.nonsing_inv_mul Q hdet
  have hR := Matrix.mul_nonsing_inv Q hdet
  calc
    B.toBlocks₁₁ = 1 * B.toBlocks₁₁ * 1 := by simp
    _ = (Q⁻¹ * Q) * B.toBlocks₁₁ * (Q * Q⁻¹) := by rw [hL, hR]
    _ = Q⁻¹ * (Q * B.toBlocks₁₁ * Q) * Q⁻¹ := by simp only [Matrix.mul_assoc]
    _ = Q⁻¹ := by rw [hmat, hL, one_mul]

/-- A vector supported on the physical block has the Q-inverse quadratic,
even when the auxiliary block is singular. -/
theorem mpInverse_block_quadratic {m n : Type*} [Fintype m] [Fintype n]
    [DecidableEq m] [DecidableEq n] (H : matrixModel (m ⊕ n))
    (Q : Matrix m m ℂ) (R : Matrix n n ℂ)
    (hblock : H.val = Matrix.fromBlocks Q 0 0 R) (hQ : Q.PosDef) (v : m → ℂ) :
    matrixQuadratic (mpInverse H) (WithLp.toLp 2 (Sum.elim v (0 : n → ℂ))) =
      matrixQuadratic Q⁻¹ (WithLp.toLp 2 v) := by
  have hB := mpInverse_physical_block H Q R hblock hQ
  have hentry (i j : m) : mpInverse H (Sum.inl i) (Sum.inl j) = Q⁻¹ i j := by
    exact congrFun (congrFun hB i) j
  simp [matrixQuadratic, dotProduct, Matrix.mulVec, Fintype.sum_sum_type, hentry]

/-- Commuting Hermitian range projections determine the same reflexive
pseudoinverse. This is the uniqueness step for block transport. -/
theorem hermitian_pseudoinverse_unique (A B C : Matrix ι ι ℂ)
    (hABA : A * B * A = A) (hBAB : B * A * B = B)
    (hACA : A * C * A = A) (hCAC : C * A * C = C)
    (hAB : A * B = B * A) (hAC : A * C = C * A)
    (hP : (A * B).IsHermitian) (hQ : (A * C).IsHermitian) : B = C := by
  have hPQ : (A * B) * (A * C) = A * C := by
    calc
      _ = (A * B * A) * C := by simp only [Matrix.mul_assoc]
      _ = _ := by rw [hABA]
  have hQP : (A * C) * (A * B) = A * B := by
    calc
      _ = (A * C * A) * B := by simp only [Matrix.mul_assoc]
      _ = _ := by rw [hACA]
  have hPQ' : (A * C) * (A * B) = A * C := by
    have h := congrArg Matrix.conjTranspose hPQ
    simpa only [Matrix.conjTranspose_mul, hP.eq, hQ.eq] using h
  have heq : A * B = A * C := hQP.symm.trans hPQ'
  calc
    B = B * A * B := hBAB.symm
    _ = B * (A * B) := by rw [Matrix.mul_assoc]
    _ = B * (A * C) := by rw [heq]
    _ = (A * B) * C := by rw [← Matrix.mul_assoc, ← hAB]
    _ = (A * C) * C := by rw [heq]
    _ = C * A * C := by rw [hAC]
    _ = C := hCAC

/-- The Moore–Penrose inverse respects a Hermitian block-diagonal sum,
including singular or empty blocks. -/
theorem mpInverse_blockDiagonal {m n : Type*} [Fintype m] [Fintype n]
    [DecidableEq m] [DecidableEq n] (H : matrixModel (m ⊕ n))
    (Q : matrixModel m) (R : matrixModel n)
    (hblock : H.val = Matrix.fromBlocks Q.val 0 0 R.val) :
    mpInverse H = Matrix.fromBlocks (mpInverse Q) 0 0 (mpInverse R) := by
  let C : Matrix (m ⊕ n) (m ⊕ n) ℂ := Matrix.fromBlocks (mpInverse Q) 0 0 (mpInverse R)
  have hACA : H.val * C * H.val = H.val := by
    rw [hblock]
    simp [C, Matrix.fromBlocks_multiply, mpInverse_mul_self_mul]
  have hCAC : C * H.val * C = C := by
    rw [hblock]
    simp [C, Matrix.fromBlocks_multiply, mpInverse_self_mul_self]
  have hAC : H.val * C = C * H.val := by
    rw [hblock]
    simp [C, Matrix.fromBlocks_multiply, mpInverse_commute]
  have hproj : (H.val * C).IsHermitian := by
    rw [hblock]
    simp only [C, Matrix.fromBlocks_multiply, Matrix.mul_zero, Matrix.zero_mul, add_zero, zero_add]
    exact Matrix.IsHermitian.fromBlocks (mpInverse_projection_hermitian Q)
      (by simp) (mpInverse_projection_hermitian R)
  exact hermitian_pseudoinverse_unique H.val (mpInverse H) C
    (mpInverse_mul_self_mul H) (mpInverse_self_mul_self H) hACA hCAC
    (mpInverse_commute H) hAC (mpInverse_projection_hermitian H) hproj

/-- The range projection fixes exactly the range of the matrix. -/
theorem mpInverse_projection_range_iff (H : matrixModel ι) (v : ι → ℂ) :
    H.val *ᵥ (mpInverse H *ᵥ v) = v ↔ ∃ w, H.val *ᵥ w = v := by
  exact ⟨fun h => ⟨mpInverse H *ᵥ v, h⟩, mpInverse_range H v⟩

/-- A nonzero singular PSD example: the first coordinate survives and the
second is killed by the pseudoinverse. -/
example : ∃ (H : matrixModel (Fin 1 ⊕ Fin 1)) (v : Fin 1 ⊕ Fin 1 → ℂ),
    H.val.PosSemidef ∧ H.val ≠ 0 ∧ v ≠ 0 ∧ H.val *ᵥ v = 0 ∧ mpInverse H *ᵥ v = 0 := by
  let A : Matrix (Fin 1 ⊕ Fin 1) (Fin 1 ⊕ Fin 1) ℂ :=
    Matrix.fromBlocks (1 : Matrix (Fin 1) (Fin 1) ℂ) 0 0 0
  have hA : A.PosSemidef := by
    have hd : (Matrix.diagonal (Sum.elim (fun _ : Fin 1 => (1 : ℂ))
        (fun _ : Fin 1 => (0 : ℂ)))).PosSemidef := by
      apply Matrix.PosSemidef.diagonal
      intro i
      cases i <;> simp
    simpa [A, ← Matrix.fromBlocks_diagonal] using hd
  let H : matrixModel (Fin 1 ⊕ Fin 1) := ⟨A, hA.isHermitian⟩
  let v : Fin 1 ⊕ Fin 1 → ℂ := Sum.elim 0 (fun _ => 1)
  have hv : H.val *ᵥ v = 0 := by
    simp [H, A, v, Matrix.fromBlocks_mulVec]
  refine ⟨H, v, hA, ?_, ?_, hv, mpInverse_kernel H v hv⟩
  · intro h
    have h' := congrFun (congrFun h (Sum.inl (0 : Fin 1))) (Sum.inl (0 : Fin 1))
    simp [H, A] at h'
  · intro h
    have h' := congrFun h (Sum.inr (0 : Fin 1))
    simp [v] at h'

/-- The exact complex form of the range energy identity. -/
theorem mpInverse_quadratic_complex (H : matrixModel ι) (v : ι → ℂ)
    (hv : ∃ w, H.val *ᵥ w = v) :
    star (mpInverse H *ᵥ v) ⬝ᵥ H.val *ᵥ (mpInverse H *ᵥ v) =
      star v ⬝ᵥ mpInverse H *ᵥ v := by
  rw [mpInverse_range H v hv, Matrix.star_dotProduct]
  exact (mpInverse_hermitian H).star_dotProduct_mulVec_comm v v

end AnisotropicBarriers
