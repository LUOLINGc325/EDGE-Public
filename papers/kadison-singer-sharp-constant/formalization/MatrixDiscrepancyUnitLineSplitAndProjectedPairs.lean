import MatrixDiscrepancyHermitianSpacesAndLoewnerOrder
import MatrixDiscrepancyPairedDeterminantAndCovariance
import Mathlib.Analysis.InnerProductSpace.Projection.FiniteDimensional

open Matrix
open scoped BigOperators

namespace AnisotropicBarriers

noncomputable section
local instance (α : Type*) : DecidableEq α := Classical.decEq α

variable {ι : Type*} [Fintype ι] [DecidableEq ι]

/-- An orthonormal basis containing the prescribed unit vector. -/
structure UnitSplit (u : EuclideanSpace ℂ ι) where
  indices : Finset (EuclideanSpace ℂ ι)
  basis : OrthonormalBasis indices ℂ (EuclideanSpace ℂ ι)
  first : indices
  first_eq : basis first = u

/-- Extend an arbitrary unit vector to an orthonormal basis. -/
def unitSplit (u : EuclideanSpace ℂ ι) (hu : ‖u‖ = 1) : UnitSplit u := by
  classical
  have hs : Orthonormal ℂ (Subtype.val : ↥({u} : Set (EuclideanSpace ℂ ι)) → EuclideanSpace ℂ ι) := by
    rw [orthonormal_subsingleton_iff]
    intro x
    have hx : (x : EuclideanSpace ℂ ι) = u := Set.mem_singleton_iff.mp x.property
    simpa [hx] using hu
  have hex : Nonempty (UnitSplit u) := by
    obtain ⟨s, b, hsub, hb⟩ := hs.exists_orthonormalBasis_extension
    have hui : u ∈ s := hsub (Set.mem_singleton u)
    exact ⟨⟨s, b, ⟨u, hui⟩, congrFun hb ⟨u, hui⟩⟩⟩
  exact Classical.choice hex

namespace UnitSplit
variable {u : EuclideanSpace ℂ ι} (S : UnitSplit u)

/-- Coordinates on the orthogonal complement, for this choice of basis. -/
def Rest := { i : S.indices // i ≠ S.first }

instance : Fintype S.Rest := by
  unfold Rest
  infer_instance

/-- Matrix whose columns are the new orthonormal basis in the original coordinates. -/
def changeOfBasis : Matrix ι S.indices ℂ :=
  (EuclideanSpace.basisFun ι ℂ).toBasis.toMatrix S.basis.toBasis

theorem changeOfBasis_unitary_left : S.changeOfBasisᴴ * S.changeOfBasis = 1 := by
  exact (EuclideanSpace.basisFun ι ℂ).toMatrix_orthonormalBasis_conjTranspose_mul_self S.basis

theorem changeOfBasis_unitary_right : S.changeOfBasis * S.changeOfBasisᴴ = 1 := by
  exact (EuclideanSpace.basisFun ι ℂ).toMatrix_orthonormalBasis_self_mul_conjTranspose S.basis

/-- The coordinate change sends the distinguished column to the given unit vector. -/
theorem changeOfBasis_first (i : ι) : S.changeOfBasis i S.first = (WithLp.ofLp u) i := by
  simp [changeOfBasis, Module.Basis.toMatrix_apply, S.first_eq]

/-- Conjugate the full Hermitian matrix into the adapted basis. -/
def adapted (A : Matrix ι ι ℂ) : Matrix S.indices S.indices ℂ :=
  S.changeOfBasisᴴ * A * S.changeOfBasis

def scalarBlock (A : Matrix ι ι ℂ) : ℂ := S.adapted A S.first S.first

def lowerBlock (A : Matrix ι ι ℂ) : S.Rest → ℂ :=
  fun i => S.adapted A i.val S.first

def complementBlock (A : Matrix ι ι ℂ) : Matrix S.Rest S.Rest ℂ :=
  (S.adapted A).submatrix Subtype.val Subtype.val

theorem adapted_hermitian (A : matrixModel ι) : (S.adapted A.val).IsHermitian :=
  Matrix.isHermitian_conjTranspose_mul_mul S.changeOfBasis A.property

theorem complementBlock_hermitian (A : matrixModel ι) :
    (S.complementBlock A.val).IsHermitian :=
  (S.adapted_hermitian A).submatrix Subtype.val

/-- Decompose a pair member into its scalar and complement coordinates. -/
def coordinates (v : ι → ℂ) : S.indices → ℂ := S.changeOfBasisᴴ *ᵥ v

def scalarCoordinate (v : ι → ℂ) : ℂ := S.coordinates v S.first

def complementCoordinate (v : ι → ℂ) : S.Rest → ℂ := fun i => S.coordinates v i.val

/-- The same paired determinant polynomial on the orthogonal complement. -/
def complementPolynomial {Λ : Type*} [Fintype Λ] (l r : Λ → ι → ℂ) (w : Λ → ℝ) :
    CoordinatePolynomial S.Rest :=
  pairPolynomial (fun i => S.complementCoordinate (l i))
    (fun i => S.complementCoordinate (r i)) w

/-- The non-distinguished vectors are orthogonal to the unit vector. -/
theorem rest_orthogonal (i : S.Rest) : inner ℂ u (S.basis i.val) = 0 := by
  simpa only [S.first_eq] using S.basis.orthonormal.inner_eq_zero (Ne.symm i.property)

/-- Coordinates reconstruct the original vector. -/
theorem coordinates_reconstruct (v : ι → ℂ) :
    S.changeOfBasis *ᵥ S.coordinates v = v := by
  rw [coordinates, Matrix.mulVec_mulVec, S.changeOfBasis_unitary_right, Matrix.one_mulVec]

/-- A one-dimensional ambient space has an empty orthogonal complement. -/
theorem rest_empty_of_card_one (h : Fintype.card ι = 1) : IsEmpty S.Rest := by
  have hc : Fintype.card S.indices = 1 := by
    rw [← Module.finrank_eq_card_basis S.basis.toBasis, finrank_euclideanSpace, h]
  have hsub := Fintype.card_le_one_iff.mp (le_of_eq hc)
  exact ⟨fun i => i.property (hsub i.val S.first)⟩

/-- Put the distinguished basis vector first and all complement vectors after it. -/
def splitIndex : Unit ⊕ S.Rest ≃ S.indices where
  toFun x := Sum.elim (fun _ => S.first) Subtype.val x
  invFun i := if h : i = S.first then Sum.inl () else Sum.inr ⟨i, h⟩
  left_inv x := by
    cases x with
    | inl x =>
      cases x
      change (if h : S.first = S.first then (Sum.inl () : Unit ⊕ S.Rest) else Sum.inr ⟨S.first, h⟩) = Sum.inl ()
      simp
    | inr i =>
      change (if h : i.val = S.first then Sum.inl () else Sum.inr ⟨i.val, h⟩) = Sum.inr i
      cases i with
      | mk i hi => simp [hi]
  right_inv i := by
    change Sum.elim (fun _ : Unit => S.first) Subtype.val
      (if h : i = S.first then Sum.inl () else Sum.inr ⟨i, h⟩) = i
    split_ifs with h
    · exact h.symm
    · rfl

/-- The upper-right block is the adjoint of the lower-left block. -/
theorem upperBlock_eq (A : matrixModel ι) (i : S.Rest) :
    S.adapted A.val S.first i.val = star (S.lowerBlock A.val i) := by
  exact ((S.adapted_hermitian A).apply S.first i.val).symm

/-- The exact block representation in coordinates, including all off-diagonal entries. -/
theorem adapted_blocks (A : matrixModel ι) :
    (S.adapted A.val).submatrix S.splitIndex S.splitIndex =
      Matrix.fromBlocks (fun _ _ : Unit => S.scalarBlock A.val)
        (fun _ j => star (S.lowerBlock A.val j))
        (fun i _ => S.lowerBlock A.val i) (S.complementBlock A.val) := by
  ext i j
  cases i with
  | inl i =>
    cases j with
    | inl j => rfl
    | inr j => exact S.upperBlock_eq A j
  | inr i =>
    cases j with
    | inl j => rfl
    | inr j => rfl

/-- The scalar coefficient is the full complex inner product with the unit vector. -/
theorem scalarCoordinate_eq (v : ι → ℂ) :
    S.scalarCoordinate v = star (WithLp.ofLp u) ⬝ᵥ v := by
  simp only [scalarCoordinate, coordinates, Matrix.mulVec, dotProduct,
    Matrix.conjTranspose_apply, S.changeOfBasis_first]
  rfl

end UnitSplit

section Reindex
variable {κ : Type*} [Fintype κ] [DecidableEq κ]

/-- Reindexing both matrix axes commutes with the determinant polynomial. -/
theorem coordinateDeterminant_reindex (e : ι ≃ κ) :
    MvPolynomial.rename (Equiv.prodCongr e e)
      (coordinateDeterminant : CoordinatePolynomial ι) =
      (coordinateDeterminant : CoordinatePolynomial κ) := by
  let X : Matrix ι ι (CoordinatePolynomial ι) := fun i j => MvPolynomial.X (i,j)
  change MvPolynomial.rename (Equiv.prodCongr e e) X.det = _
  rw [AlgHom.map_det]
  let Y : Matrix κ κ (CoordinatePolynomial κ) := fun i j => MvPolynomial.X (i,j)
  have h : (MvPolynomial.rename (Equiv.prodCongr e e)).mapMatrix X =
      Matrix.reindex e.symm e.symm Y := by
    apply Matrix.ext
    intro i j
    change MvPolynomial.rename (Equiv.prodCongr e e) (MvPolynomial.X (i,j)) =
      MvPolynomial.X (e i,e j)
    simp
  rw [h]
  exact Matrix.det_reindex_self e.symm Y

theorem rankOneMatrix_reindex (e : ι ≃ κ) (u v : ι → ℂ) :
    Matrix.reindex e e (rankOneMatrix u v) =
      rankOneMatrix (u ∘ e.symm) (v ∘ e.symm) := by
  ext i j
  simp [Matrix.reindex_apply, rankOneMatrix, Matrix.vecMulVec_apply, Function.comp_def]

theorem pairStep_reindex (e : ι ≃ κ) (l r : ι → ℂ) (w : ℝ)
    (p : CoordinatePolynomial ι) :
    MvPolynomial.rename (Equiv.prodCongr e e) (pairStep l r w p) =
      pairStep (l ∘ e.symm) (r ∘ e.symm) w
        (MvPolynomial.rename (Equiv.prodCongr e e) p) := by
  simp only [pairStep, map_sub, map_mul, MvPolynomial.rename_C]
  rw [← directional_reindex, ← directional_reindex, rankOneMatrix_reindex,
    rankOneMatrix_reindex]

theorem pairPolynomialOn_reindex {Λ : Type*} (labels : List Λ) (e : ι ≃ κ)
    (l r : Λ → ι → ℂ) (w : Λ → ℝ) :
    MvPolynomial.rename (Equiv.prodCongr e e) (pairPolynomialOn labels l r w) =
      pairPolynomialOn labels (fun i => l i ∘ e.symm) (fun i => r i ∘ e.symm) w := by
  induction labels with
  | nil => exact coordinateDeterminant_reindex e
  | cons i tail ih =>
    simp only [pairPolynomialOn, List.foldr_cons]
    dsimp only [pairPolynomialOn] at ih
    rw [pairStep_reindex, ih]

theorem pairPolynomial_reindex {Λ : Type*} [Fintype Λ] (e : ι ≃ κ)
    (l r : Λ → ι → ℂ) (w : Λ → ℝ) :
    MvPolynomial.rename (Equiv.prodCongr e e) (pairPolynomial l r w) =
      pairPolynomial (fun i => l i ∘ e.symm) (fun i => r i ∘ e.symm) w :=
  pairPolynomialOn_reindex _ e l r w

theorem UnitSplit.complementPolynomial_reindex {u : EuclideanSpace ℂ ι}
    (S : UnitSplit u) {Λ κ : Type*} [Fintype Λ] [Fintype κ] [DecidableEq κ]
    (e : S.Rest ≃ κ) (l r : Λ → ι → ℂ) (w : Λ → ℝ) :
    MvPolynomial.rename (Equiv.prodCongr e e) (S.complementPolynomial l r w) =
      pairPolynomial (fun i => S.complementCoordinate (l i) ∘ e.symm)
        (fun i => S.complementCoordinate (r i) ∘ e.symm) w :=
  pairPolynomial_reindex e _ _ w

end Reindex

/-- Complex scalar overlap is retained, rather than replaced by its real part. -/
example (u : EuclideanSpace ℂ ι) (hu : ‖u‖ = 1) :
    (unitSplit u hu).scalarCoordinate (WithLp.ofLp (Complex.I • u)) = Complex.I := by
  rw [UnitSplit.scalarCoordinate_eq]
  have h : star (WithLp.ofLp u) ⬝ᵥ WithLp.ofLp u = 1 := by
    have h' : inner ℂ u u = 1 := by rw [inner_self_eq_norm_sq_to_K, hu]; simp
    rw [EuclideanSpace.inner_eq_star_dotProduct, dotProduct_comm] at h'
    exact h'
  simp [WithLp.ofLp_smul, dotProduct_smul, h]

/-- A nonempty unit split exists in one dimension, with empty complement. -/
example : ∃ (u : EuclideanSpace ℂ (Fin 1)) (hu : ‖u‖ = 1),
    IsEmpty (unitSplit u hu).Rest := by
  let u := EuclideanSpace.basisFun (Fin 1) ℂ 0
  have hu : ‖u‖ = 1 := (EuclideanSpace.basisFun (Fin 1) ℂ).orthonormal.norm_eq_one 0
  exact ⟨u, hu, (unitSplit u hu).rest_empty_of_card_one (by simp)⟩

end
end AnisotropicBarriers
