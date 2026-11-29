import Mathlib.Analysis.Matrix.Hermitian
import Mathlib.LinearAlgebra.Matrix.PosDef
import Mathlib.Analysis.Matrix.Spectrum
import Mathlib.Analysis.CStarAlgebra.Matrix

open Matrix
open scoped ComplexOrder Matrix.Norms.L2Operator

namespace AnisotropicBarriers

/-- Hermitian matrices on a finite coordinate space. -/
abbrev matrixModel (ι : Type*) := { A : Matrix ι ι ℂ // A.IsHermitian }

section Coordinates

variable {ι : Type*} [Fintype ι]

abbrev matrixAdjoint (A : Matrix ι ι ℂ) : Matrix ι ι ℂ := Aᴴ

/-- The real quadratic form associated with the Euclidean coordinates. -/
def matrixQuadratic (A : Matrix ι ι ℂ) (x : EuclideanSpace ℂ ι) : ℝ :=
  (star (WithLp.ofLp x) ⬝ᵥ A *ᵥ WithLp.ofLp x).re

theorem matrixQuadratic_real (A : matrixModel ι) (x : EuclideanSpace ℂ ι) :
    (matrixQuadratic A.val x : ℂ) = star (WithLp.ofLp x) ⬝ᵥ A.val *ᵥ WithLp.ofLp x := by
  apply Complex.ext
  · simp [matrixQuadratic]
  · simpa using (A.property.im_star_dotProduct_mulVec_self (WithLp.ofLp x)).symm

/-- Loewner comparison of two Hermitian operators. -/
def matrixLoewner (A B : matrixModel ι) : Prop :=
  Matrix.PosSemidef (B.val - A.val)

/-- Strict Loewner comparison uses positive definiteness of the difference. -/
def matrixLoewnerStrict (A B : matrixModel ι) : Prop :=
  Matrix.PosDef (B.val - A.val)

theorem matrixLoewner_iff (A B : matrixModel ι) :
    matrixLoewner A B ↔
      ∀ x : EuclideanSpace ℂ ι, 0 ≤ matrixQuadratic (B.val - A.val) x := by
  rw [matrixLoewner, Matrix.posSemidef_iff_dotProduct_mulVec]
  refine ⟨fun h x => ?_, fun h => ⟨B.property.sub A.property, fun x => ?_⟩⟩
  · exact (RCLike.nonneg_iff.mp (h.2 (WithLp.ofLp x))).1
  · exact RCLike.nonneg_iff.mpr
      ⟨h (WithLp.toLp 2 x), (B.property.sub A.property).im_star_dotProduct_mulVec_self x⟩

theorem matrixLoewnerStrict_iff (A B : matrixModel ι) :
    matrixLoewnerStrict A B ↔
      ∀ x : EuclideanSpace ℂ ι, x ≠ 0 → 0 < matrixQuadratic (B.val - A.val) x := by
  rw [matrixLoewnerStrict, Matrix.posDef_iff_dotProduct_mulVec]
  refine ⟨fun h x hx => ?_, fun h => ⟨B.property.sub A.property, fun x hx => ?_⟩⟩
  · have hx' : WithLp.ofLp x ≠ 0 := by
      intro he
      apply hx
      simpa using congrArg (WithLp.toLp 2) he
    exact (RCLike.pos_iff.mp (h.2 hx')).1
  · have hx' : (WithLp.toLp 2 x : EuclideanSpace ℂ ι) ≠ 0 := by
      intro he
      apply hx
      simpa using congrArg WithLp.ofLp he
    exact RCLike.pos_iff.mpr
      ⟨h _ hx', (B.property.sub A.property).im_star_dotProduct_mulVec_self x⟩

theorem matrixPosDef_empty [IsEmpty ι] (A : matrixModel ι) : Matrix.PosDef A.val := by
  rw [Matrix.posDef_iff_dotProduct_mulVec]
  exact ⟨A.property, fun x hx => (hx (Subsingleton.elim x 0)).elim⟩

section Spectral

variable [DecidableEq ι]

/-- The norm of the continuous linear map on the Euclidean space. -/
noncomputable def matrixOperatorNorm (A : Matrix ι ι ℂ) : ℝ :=
  ‖Matrix.toEuclideanCLM (n := ι) (𝕜 := ℂ) A‖

theorem matrixOperatorNorm_eq_l2 (A : Matrix ι ι ℂ) :
    matrixOperatorNorm A = ‖A‖ :=
  Matrix.l2_opNorm_toEuclideanCLM A

theorem matrixModel_diagonalization (A : matrixModel ι) :
    ∃ (U : Matrix.unitaryGroup ι ℂ) (d : ι → ℝ),
      A.val = (U : Matrix ι ι ℂ) * Matrix.diagonal (fun i => (d i : ℂ)) *
        (U : Matrix ι ι ℂ)ᴴ := by
  refine ⟨A.property.eigenvectorUnitary, A.property.eigenvalues, ?_⟩
  simpa [Unitary.conjStarAlgAut_apply, Function.comp_def, Matrix.star_eq_conjTranspose] using A.property.spectral_theorem

/-- There is a largest eigenvalue only when the coordinate space has positive dimension. -/
noncomputable def matrixLargestEigenvalue [Nonempty ι] (A : matrixModel ι) : ℝ :=
  A.property.eigenvalues₀ ⟨0, Fintype.card_pos⟩

theorem matrixLargestEigenvalue_isGreatest [Nonempty ι] (A : matrixModel ι) :
    IsGreatest (spectrum ℝ A.val) (matrixLargestEigenvalue A) := by
  rw [A.property.spectrum_real_eq_range_eigenvalues]
  let e : Fin (Fintype.card ι) ≃ ι :=
    Fintype.equivOfCardEq (Fintype.card_fin (Fintype.card ι))
  refine ⟨⟨e ⟨0, Fintype.card_pos⟩, ?_⟩, ?_⟩
  · simp [matrixLargestEigenvalue, Matrix.IsHermitian.eigenvalues, e]
  · rintro _ ⟨i, rfl⟩
    exact A.property.eigenvalues₀_antitone (Nat.zero_le _)

theorem matrixDet_empty [IsEmpty ι] (A : Matrix ι ι ℂ) : A.det = 1 :=
  Matrix.det_isEmpty

end Spectral
end Coordinates

section Transport

variable {E ι : Type*} [NormedAddCommGroup E] [InnerProductSpace ℂ E]
  [Fintype ι] [DecidableEq ι]

/-- Orthonormal coordinates transport symmetric endomorphisms to Hermitian matrices. -/
noncomputable def matrixOfSymmetric (b : OrthonormalBasis ι ℂ E)
    (T : E →ₗ[ℂ] E) (hT : T.IsSymmetric) : matrixModel ι :=
  ⟨T.toMatrix b.toBasis b.toBasis, (LinearMap.isHermitian_toMatrix_iff b).mpr hT⟩

theorem matrixOfSymmetric_apply (b : OrthonormalBasis ι ℂ E)
    (T : E →ₗ[ℂ] E) (hT : T.IsSymmetric) (x : E) :
    (matrixOfSymmetric b T hT).val *ᵥ WithLp.ofLp (b.repr x) =
      WithLp.ofLp (b.repr (T x)) := by
  have coords (z : E) : WithLp.ofLp (b.repr z) = ⇑(b.toBasis.repr z) :=
    funext fun i => (b.coe_toBasis_repr_apply z i).symm
  rw [coords x, coords (T x)]
  exact LinearMap.toMatrix_mulVec_repr b.toBasis b.toBasis T x

/-- Every finite-dimensional complex inner product space admits these coordinates. -/
noncomputable def matrixCoordinates [FiniteDimensional ℂ E] :
    E ≃ₗᵢ[ℂ] EuclideanSpace ℂ (Fin (Module.finrank ℂ E)) :=
  (stdOrthonormalBasis ℂ E).repr

end Transport

end AnisotropicBarriers
