import MatrixDiscrepancyPairedDeterminantAndCovariance
import MatrixDiscrepancyRankOneAffineDeterminant
import MatrixDiscrepancyUnitLineSplitAndProjectedPairs
import MatrixDiscrepancySchurGradientColumnIdentities
import MatrixDiscrepancySchurPairedDeterminantExpansion
import MatrixDiscrepancySharpCovarianceBudgetInTheSplit
import MatrixDiscrepancyMaximumGradientDirectionInASchurSplit
import MatrixDiscrepancyResidualBoundForTheIdentityProbe
import MatrixDiscrepancyScalarDilationPhaseAndEigenvectorSplit
import MatrixDiscrepancyBipartiteStructureUnderBlockLineCompression
import Mathlib.Analysis.InnerProductSpace.ProdL2

import MatrixDiscrepancyResidualBoundForTheIdentityProbe

open Matrix
open scoped BigOperators ComplexOrder MatrixOrder
namespace AnisotropicBarriers
noncomputable section
local instance (α : Type*) : DecidableEq α := Classical.decEq α

universe u v
variable {ι κ : Type u} [Fintype ι] [DecidableEq ι] [Fintype κ] [DecidableEq κ]
variable {Λ : Type v} [Fintype Λ]
theorem UnitSplit.scalarEndpoint_pairedValue_transport {u : EuclideanSpace ℂ ι} (S : UnitSplit u)
    (A : matrixModel ι) (l r : Λ → ι → ℂ) (w : Λ → ℝ) :
    let D := schurOperators S l r w
    coordinateEval A.val (pairPolynomial l r w) =
      coordinateEval ((S.adapted A.val).submatrix S.splitIndex S.splitIndex)
        (pairPolynomial D.fullLeft D.fullRight D.weight) := by
  let e : ι ≃ S.indices := Fintype.equivOfCardEq (by
    rw [← Module.finrank_eq_card_basis S.basis.toBasis, finrank_euclideanSpace])
  let C : Matrix S.indices S.indices ℂ := S.changeOfBasisᴴ.submatrix id e.symm
  have hstar : Cᴴ = S.changeOfBasis.submatrix e.symm id := by
    simp only [C, Matrix.conjTranspose_submatrix, Matrix.conjTranspose_conjTranspose]
  have hC : C * Cᴴ = 1 := by
    rw [hstar]
    change S.changeOfBasisᴴ.submatrix id e.symm * S.changeOfBasis.submatrix e.symm id = _
    rw [Matrix.submatrix_mul_equiv, S.changeOfBasis_unitary_left, Matrix.submatrix_id_id]
  have hdet : C.det * Cᴴ.det = 1 := by rw [← Matrix.det_mul, hC, Matrix.det_one]
  have triple (X : Matrix ι ι ℂ) :
      congruenceMatrix C (Matrix.reindex e e X) = S.adapted X := by
    rw [congruenceMatrix, hstar]
    change S.changeOfBasisᴴ.submatrix id e.symm * X.submatrix e.symm e.symm *
      S.changeOfBasis.submatrix e.symm id = _
    rw [Matrix.submatrix_mul_equiv, Matrix.submatrix_mul_equiv, Matrix.submatrix_id_id]
    rfl
  have vec (z : ι → ℂ) : C *ᵥ (z ∘ e.symm) = S.coordinates z := by
    funext i
    exact Fintype.sum_equiv e.symm _ _ (fun _ => rfl)
  have hv (z : Λ → ι → ℂ) :
      (fun i => C *ᵥ (z i ∘ e.symm)) = (fun i => S.coordinates (z i)) :=
    funext (fun i => vec (z i))
  have hc := congruenceDet_eval C (fun i => l i ∘ e.symm) (fun i => r i ∘ e.symm) w
    (Matrix.reindex e e A.val)
  rw [triple, hv l, hv r, hdet, one_mul, ← pairPolynomial_reindex,
    coordinateEval_reindex] at hc
  let f := S.splitIndex.symm
  have hl : (schurOperators S l r w).fullLeft = (fun i => S.coordinates (l i) ∘ f.symm) :=
    funext (schurOperators_fullLeft S l r w)
  have hr : (schurOperators S l r w).fullRight = (fun i => S.coordinates (r i) ∘ f.symm) :=
    funext (schurOperators_fullRight S l r w)
  dsimp only
  rw [hl, hr]
  change _ = coordinateEval (Matrix.reindex f f (S.adapted A.val))
    (pairPolynomial (fun i => S.coordinates (l i) ∘ f.symm)
      (fun i => S.coordinates (r i) ∘ f.symm) w)
  rw [← pairPolynomial_reindex, coordinateEval_reindex, hc]

theorem UnitSplit.scalarEndpoint_firstQuadratic {u : EuclideanSpace ℂ ι} (S : UnitSplit u)
    (A : Matrix ι ι ℂ) :
    S.scalarBlock A = matrixSesquilinear A (WithLp.ofLp u) (WithLp.ofLp u) := by
  simp [UnitSplit.scalarBlock, UnitSplit.adapted, Matrix.mul_apply, Matrix.conjTranspose_apply,
    S.changeOfBasis_first, matrixSesquilinear, dotProduct, Matrix.mulVec, Finset.mul_sum]
  simp_rw [Finset.sum_mul]
  rw [Finset.sum_comm]
  apply Finset.sum_congr rfl
  intro i _
  apply Finset.sum_congr rfl
  intro j _
  ring

theorem UnitSplit.scalarEndpoint_pairedValue_cofactor {u : EuclideanSpace ℂ ι} (S : UnitSplit u)
    (A : matrixModel ι) (l r : Λ → ι → ℂ) (w : Λ → ℝ) :
    coordinateEval A.val (pairPolynomial l r w) =
      (schurOperators S l r w).cofactorRHS (S.complementPolynomial l r w)
        (S.scalarBlock A.val) (S.lowerBlock A.val) (S.complementBlock A.val) := by
  rw [S.scalarEndpoint_pairedValue_transport A l r w, S.adapted_blocks A]
  exact cofactorValue_unitSplit S l r w _ _
    ⟨S.complementBlock A.val, S.complementBlock_hermitian A⟩

theorem UnitSplit.scalarEndpoint_pairedGradient_diagonal {u : EuclideanSpace ℂ ι} (S : UnitSplit u)
    (A : matrixModel ι) (l r : Λ → ι → ℂ) (w : Λ → ℝ) :
    matrixSesquilinear (matrixGradient A.val (pairPolynomial l r w)) (WithLp.ofLp u)
      (WithLp.ofLp u) = coordinateEval (S.complementBlock A.val) (S.complementPolynomial l r w) := by
  have h := (cofactorColumns_unitSplit S l r w (S.scalarBlock A.val)
    (star (S.lowerBlock A.val)) (S.lowerBlock A.val) (S.complementBlock A.val)).1
  change matrixGradient (Matrix.fromBlocks (fun _ _ : Unit => S.scalarBlock A.val)
    (fun _ j => star (S.lowerBlock A.val j)) (fun i _ => S.lowerBlock A.val i)
    (S.complementBlock A.val)) _ (Sum.inl ()) (Sum.inl ()) = _ at h
  rw [← S.adapted_blocks A, S.pairedGradient_transport A.val l r w] at h
  rw [← S.scalarEndpoint_firstQuadratic]
  exact h

end
end AnisotropicBarriers


open Matrix
open scoped BigOperators ComplexOrder
namespace AnisotropicBarriers
namespace PhaseDilation
noncomputable section
local instance (α : Type*) : DecidableEq α := Classical.decEq α
variable {E F I J Λ : Type*} [Fintype E] [Fintype F] [Fintype I] [Fintype J]

/-- An orthonormal basis of a direct sum, written in the original coordinate space. -/
private def sectorBasis (b : OrthonormalBasis I ℂ (EuclideanSpace ℂ E))
    (c : OrthonormalBasis J ℂ (EuclideanSpace ℂ F)) :
    OrthonormalBasis (I ⊕ J) ℂ (EuclideanSpace ℂ (E ⊕ F)) :=
  (b.prod c).map (PiLp.sumPiLpEquivProdLpPiLp 2 (fun _ : E ⊕ F => ℂ)).symm

private theorem sectorBasis_inl (b : OrthonormalBasis I ℂ (EuclideanSpace ℂ E))
    (c : OrthonormalBasis J ℂ (EuclideanSpace ℂ F)) (i : I) :
    sectorBasis b c (.inl i) = WithLp.toLp 2 (Sum.elim (WithLp.ofLp (b i)) 0) := by
  rw [sectorBasis, OrthonormalBasis.map_apply, OrthonormalBasis.prod_apply]
  ext a
  cases a <;> rfl

private theorem sectorBasis_inr (b : OrthonormalBasis I ℂ (EuclideanSpace ℂ E))
    (c : OrthonormalBasis J ℂ (EuclideanSpace ℂ F)) (j : J) :
    sectorBasis b c (.inr j) = WithLp.toLp 2 (Sum.elim (0 : E → ℂ) (WithLp.ofLp (c j))) := by
  rw [sectorBasis, OrthonormalBasis.map_apply, OrthonormalBasis.prod_apply]
  ext a
  cases a <;> rfl

 
private def basisLabels (b : OrthonormalBasis I ℂ (EuclideanSpace ℂ E)) :
    I ≃ (Finset.univ.image b : Finset (EuclideanSpace ℂ E)) :=
  Equiv.ofBijective (fun i => ⟨b i, Finset.mem_image.mpr ⟨i, Finset.mem_univ _, rfl⟩⟩)
    ⟨fun i j h => b.toBasis.injective (congrArg Subtype.val h), by
      rintro ⟨v, hv⟩
      obtain ⟨i, _, rfl⟩ := Finset.mem_image.mp hv
      exact ⟨i, rfl⟩⟩

/-- The vector index is marked separately from the labels of its two sectors. -/
structure SectorSplit (u : EuclideanSpace ℂ (E ⊕ F)) where
  split : UnitSplit u
  basis_side : ∀ i : split.indices,
    leftSupported (WithLp.ofLp (split.basis i)) ∨ rightSupported (WithLp.ofLp (split.basis i))

private def sectorSplitOfBasis (b : OrthonormalBasis I ℂ (EuclideanSpace ℂ E))
    (c : OrthonormalBasis J ℂ (EuclideanSpace ℂ F)) (a : I ⊕ J)
    {u : EuclideanSpace ℂ (E ⊕ F)} (hu : sectorBasis b c a = u) : SectorSplit u := by
  let B := sectorBasis b c
  let e := basisLabels B
  let S : UnitSplit u := {
    indices := Finset.univ.image B
    basis := B.reindex e
    first := e a
    first_eq := by simpa only [OrthonormalBasis.reindex_apply, Equiv.symm_apply_apply] using hu }
  refine ⟨S, ?_⟩
  intro i
  change leftSupported (WithLp.ofLp (B.reindex e i)) ∨ rightSupported (WithLp.ofLp (B.reindex e i))
  rw [OrthonormalBasis.reindex_apply]
  change leftSupported (WithLp.ofLp (sectorBasis b c (e.symm i))) ∨
    rightSupported (WithLp.ofLp (sectorBasis b c (e.symm i)))
  cases e.symm i with
  | inl j => rw [sectorBasis_inl]; exact Or.inl (fun _ => rfl)
  | inr j => rw [sectorBasis_inr]; exact Or.inr (fun _ => rfl)

 
def sectorSplit (u : EuclideanSpace ℂ (E ⊕ F)) (hu : ‖u‖ = 1)
    (hs : leftSupported (WithLp.ofLp u) ∨ rightSupported (WithLp.ofLp u)) : SectorSplit u := by
  classical
  let e := (PiLp.sumPiLpEquivProdLpPiLp 2 (fun _ : E ⊕ F => ℂ) :
    EuclideanSpace ℂ (E ⊕ F) ≃ₗᵢ[ℂ] WithLp 2 (EuclideanSpace ℂ E × EuclideanSpace ℂ F))
  have hn : ‖(e u).fst‖ ^ 2 + ‖(e u).snd‖ ^ 2 = 1 := by
    rw [← WithLp.prod_norm_sq_eq_of_L2, e.norm_map, hu, one_pow]
  by_cases hl : leftSupported (WithLp.ofLp u)
  · have hz : (e u).snd = 0 := by ext j; exact hl j
    have hL : ‖(e u).fst‖ = 1 := by rw [hz, norm_zero] at hn; nlinarith [norm_nonneg (e u).fst]
    let T := unitSplit (e u).fst hL
    apply sectorSplitOfBasis T.basis (EuclideanSpace.basisFun F ℂ) (.inl T.first)
    rw [sectorBasis_inl, T.first_eq]
    ext i
    cases i with
    | inl i => rfl
    | inr j => exact (hl j).symm
  · have hr := hs.resolve_left hl
    have hz : (e u).fst = 0 := by ext i; exact hr i
    have hR : ‖(e u).snd‖ = 1 := by rw [hz, norm_zero] at hn; nlinarith [norm_nonneg (e u).snd]
    let T := unitSplit (e u).snd hR
    apply sectorSplitOfBasis (EuclideanSpace.basisFun E ℂ) T.basis (.inr T.first)
    rw [sectorBasis_inr, T.first_eq]
    ext i
    cases i with
    | inl i => exact (hr i).symm
    | inr j => rfl

namespace SectorSplit
variable {u : EuclideanSpace ℂ (E ⊕ F)} (T : SectorSplit u)

/-- The two finite index types of the compressed problem. -/
def Left := {i : T.split.Rest // leftSupported (WithLp.ofLp (T.split.basis i.val))}
def Right := {i : T.split.Rest // ¬leftSupported (WithLp.ofLp (T.split.basis i.val))}

instance : Fintype T.Left := by classical unfold Left; infer_instance
instance : Fintype T.Right := by classical unfold Right; infer_instance

 
def labels : T.Left ⊕ T.Right ≃ T.split.Rest := by
  classical exact Equiv.sumCompl _

/-- Relabelled complement coordinates of an original pair member. -/
def project (v : E ⊕ F → ℂ) : T.Left ⊕ T.Right → ℂ :=
  T.split.complementCoordinate v ∘ T.labels

private theorem coordinate (v : E ⊕ F → ℂ) (i : T.split.Rest) :
    T.split.complementCoordinate v i = star (WithLp.ofLp (T.split.basis i.val)) ⬝ᵥ v := by
  simp [UnitSplit.complementCoordinate, UnitSplit.coordinates, Matrix.mulVec, dotProduct,
    UnitSplit.changeOfBasis, Matrix.conjTranspose_apply, Module.Basis.toMatrix_apply]

theorem project_left {v : E ⊕ F → ℂ} (h : leftSupported v) : leftSupported (T.project v) := by
  intro j
  change T.split.complementCoordinate v j.val = 0
  rw [T.coordinate, ← star_dot_symm]
  exact star_eq_zero.mpr (scalarCompress_disjoint_dot v _ h ((T.basis_side j.val.val).resolve_left j.property))

theorem project_right {v : E ⊕ F → ℂ} (h : rightSupported v) : rightSupported (T.project v) := by
  intro i
  change T.split.complementCoordinate v i.val = 0
  rw [T.coordinate]
  exact scalarCompress_disjoint_dot _ v i.property h

theorem separated_project (l r : Λ → E ⊕ F → ℂ) (hs : separated l r) :
    separated (fun k => T.project (l k)) (fun k => T.project (r k)) := by
  intro k
  rcases hs k with ⟨hl, hr⟩ | ⟨hl, hr⟩
  · exact Or.inl ⟨T.project_left hl, T.project_right hr⟩
  · exact Or.inr ⟨T.project_right hl, T.project_left hr⟩

theorem scalar_complement [DecidableEq E] [DecidableEq F] (x : ℝ) :
    (T.split.complementBlock (scalarPoint E F x).val).submatrix T.labels T.labels =
      (scalarPoint T.Left T.Right x).val := by
  change ((T.split.changeOfBasisᴴ * ((x : ℂ) • (1 : Matrix (E ⊕ F) (E ⊕ F) ℂ)) * T.split.changeOfBasis).submatrix
    Subtype.val Subtype.val).submatrix T.labels T.labels = (x : ℂ) • (1 : Matrix (T.Left ⊕ T.Right) (T.Left ⊕ T.Right) ℂ)
  rw [Matrix.mul_smul, Matrix.mul_one, Matrix.smul_mul, T.split.changeOfBasis_unitary_left]
  change (x : ℂ) • ((1 : Matrix T.split.indices T.split.indices ℂ).submatrix
    (fun i => (T.labels i).val) (fun i => (T.labels i).val)) = _
  apply congrArg (fun A : Matrix (T.Left ⊕ T.Right) (T.Left ⊕ T.Right) ℂ => (x : ℂ) • A)
  exact Matrix.submatrix_one (fun i : T.Left ⊕ T.Right => (T.labels i).val)
    (fun _ _ h => T.labels.injective (Subtype.ext h))

/-- The total dimension decreases by exactly one, even if a sector is empty. -/
theorem card_project : Fintype.card (T.Left ⊕ T.Right) + 1 = Fintype.card (E ⊕ F) := by
  have h := Fintype.card_congr T.split.splitIndex
  rw [Fintype.card_sum, Fintype.card_unit] at h
  rw [Fintype.card_congr T.labels, add_comm, h, ← Module.finrank_eq_card_basis T.split.basis.toBasis,
    finrank_euclideanSpace]

variable [Fintype Λ]

theorem polynomial (l r : Λ → E ⊕ F → ℂ) (w : Λ → ℝ) :
    MvPolynomial.rename (Equiv.prodCongr T.labels.symm T.labels.symm)
      (T.split.complementPolynomial l r w) =
      pairPolynomial (fun k => T.project (l k)) (fun k => T.project (r k)) w :=
  T.split.complementPolynomial_reindex T.labels.symm l r w


/-- Pull back the actual scalar value and the full physical gradient from the induction problem. -/
theorem value_gradient [DecidableEq E] [DecidableEq F] (x : ℝ)
    (l r : Λ → E ⊕ F → ℂ) (w : Λ → ℝ) :
    let B := T.split.complementBlock (scalarPoint E F x).val
    let p := T.split.complementPolynomial l r w
    let Z := scalarPoint T.Left T.Right x
    let q := pairPolynomial (fun k => T.project (l k)) (fun k => T.project (r k)) w
    coordinateEval Z.val q = coordinateEval B p ∧
      matrixGradient Z.val q = (matrixGradient B p).submatrix T.labels T.labels := by
  dsimp only
  have hB : Matrix.reindex T.labels.symm T.labels.symm
      (T.split.complementBlock (scalarPoint E F x).val) = (scalarPoint T.Left T.Right x).val :=
    T.scalar_complement x
  rw [← hB, ← T.polynomial l r w, coordinateEval_reindex, matrixGradient_relabel]
  exact ⟨rfl, rfl⟩

private theorem covariance_one_relabel {A B : Type*} [Fintype A] [Fintype B]
    [DecidableEq A] [DecidableEq B] (e : A ≃ B) (l r : Λ → B → ℂ) (w : Λ → ℝ) :
    pairCovariance (fun k => l k ∘ e) (fun k => r k ∘ e) w 1 =
      (pairCovariance l r w 1).submatrix e e := by
  have h (v z : B → ℂ) : matrixSesquilinear 1 (v ∘ e) (z ∘ e) = matrixSesquilinear 1 v z := by
    simp only [matrixSesquilinear, Matrix.one_mulVec, dotProduct, Pi.star_apply, Function.comp_apply]
    exact e.sum_comp (fun i => star (v i) * z i)
  ext i j
  simp only [Matrix.submatrix_apply, pairCovariance, h, Matrix.sum_apply, Matrix.smul_apply,
    Matrix.add_apply, Matrix.sub_apply, rankOneMatrix, Matrix.vecMulVec_apply,
    Function.comp_apply, Pi.star_apply]

theorem budget [DecidableEq E] [DecidableEq F]
    (l r : Λ → E ⊕ F → ℂ) (w : Λ → ℝ) (hw : ∀ i, 0 ≤ w i) (hu : ‖u‖ = 1)
    (hbudget : (1 - pairCovariance l r w 1).PosSemidef) :
    (1 - pairCovariance (fun k => T.project (l k)) (fun k => T.project (r k)) w 1).PosSemidef := by
  have he : star (WithLp.ofLp u) ⬝ᵥ WithLp.ofLp u = 1 := by
    have hi : inner ℂ u u = 1 := by rw [inner_self_eq_norm_sq_to_K, hu]; simp
    rwa [EuclideanSpace.inner_eq_star_dotProduct, dotProduct_comm] at hi
  have h := scalarCompress_complement_covariance T.split l r w hw he hbudget
  have h' := h.submatrix T.labels
  simpa only [project, covariance_one_relabel, Matrix.submatrix_sub, Pi.sub_apply, Matrix.submatrix_one_equiv] using h'

 
theorem schurJ (l r : Λ → E ⊕ F → ℂ) (w : Λ → ℝ) (hs : separated l r) :
    (schurOperators T.split l r w).J = 0 := by
  have hside := T.basis_side T.split.first
  rw [T.split.first_eq] at hside
  apply (scalarCompress_J_zero _ _).2
  intro k
  have hright (v) (hu : leftSupported (WithLp.ofLp u)) (hv : rightSupported v) :
      T.split.scalarCoordinate v = 0 := by
    rw [T.split.scalarCoordinate_eq]
    exact scalarCompress_disjoint_dot _ _ hu hv
  have hleft (v) (hu : rightSupported (WithLp.ofLp u)) (hv : leftSupported v) :
      T.split.scalarCoordinate v = 0 := by
    rw [T.split.scalarCoordinate_eq, ← star_dot_symm]
    exact star_eq_zero.mpr (scalarCompress_disjoint_dot _ _ hv hu)
  rcases hside with hu | hu <;> rcases hs k with ⟨hl, hr⟩ | ⟨hl, hr⟩
  · exact Or.inr (hright _ hu hr)
  · exact Or.inl (hright _ hu hl)
  · exact Or.inl (hleft _ hu hl)
  · exact Or.inr (hleft _ hu hr)

end SectorSplit
end
end PhaseDilation
end AnisotropicBarriers

open Matrix
open scoped BigOperators ComplexOrder MatrixOrder
namespace AnisotropicBarriers.PhaseDilation
noncomputable section
set_option maxHeartbeats 1200000
local instance (α : Type*) : DecidableEq α := Classical.decEq α
universe u v
variable {E F : Type u} [Fintype E] [DecidableEq E] [Fintype F] [DecidableEq F] {Λ : Type v} [Fintype Λ]

/-- One induction hypothesis at the actual compressed bipartite coordinates. -/
def SectorInductionHyp (k : ℕ) : Prop :=
  ∀ (E' F' : Type u) [Fintype E'] [DecidableEq E'] [Fintype F'] [DecidableEq F'], Fintype.card (E' ⊕ F') = k →
  ∀ (x : ℝ) (l r : Λ → E' ⊕ F' → ℂ) (w : Λ → ℝ), 2 ≤ x →
    (∀ i, 0 ≤ w i) → separated l r → (1 - pairCovariance l r w 1).PosSemidef →
    0 < coordinateEval (scalarPoint E' F' x).val (pairPolynomial l r w) ∧
    (matrixGradient (scalarPoint E' F' x).val (pairPolynomial l r w)).PosDef ∧
    ((coordinateEval (scalarPoint E' F' x).val (pairPolynomial l r w)) •
      (1 : Matrix (E' ⊕ F') (E' ⊕ F') ℂ) -
        matrixGradient (scalarPoint E' F' x).val (pairPolynomial l r w)).PosSemidef

 
theorem sectorInduction_transfer {k : ℕ} (ih : SectorInductionHyp.{u, v} (Λ := Λ) k)
    {u : EuclideanSpace ℂ (E ⊕ F)} (T : SectorSplit u) (hu : ‖u‖ = 1)
    (hcard : Fintype.card (T.Left ⊕ T.Right) = k)
    (x : ℝ) (hx : 2 ≤ x) (l r : Λ → E ⊕ F → ℂ) (w : Λ → ℝ)
    (hw : ∀ i, 0 ≤ w i) (hs : separated l r)
    (hbudget : (1 - pairCovariance l r w 1).PosSemidef) :
    let B := T.split.complementBlock (scalarPoint E F x).val
    let q := T.split.complementPolynomial l r w
    0 < coordinateEval B q ∧ (matrixGradient B q).PosDef ∧
      ((coordinateEval B q) • (1 : Matrix T.split.Rest T.split.Rest ℂ) -
        matrixGradient B q).PosSemidef := by
  have h := ih T.Left T.Right hcard x _ _ w hx hw (T.separated_project l r hs)
    (T.budget l r w hw hu hbudget)
  have ht := T.value_gradient x l r w
  dsimp only at h ht ⊢
  rw [ht.1, ht.2] at h
  let Q := matrixGradient (T.split.complementBlock (scalarPoint E F x).val)
      (T.split.complementPolynomial l r w)
  let q := coordinateEval (T.split.complementBlock (scalarPoint E F x).val)
      (T.split.complementPolynomial l r w)
  have hQ : Q.PosDef := by
    have hQ' := h.2.1.submatrix (e := T.labels.symm) T.labels.symm.injective
    change ((Q.submatrix T.labels T.labels).submatrix T.labels.symm T.labels.symm).PosDef at hQ'
    have he : (Q.submatrix T.labels T.labels).submatrix T.labels.symm T.labels.symm = Q := by
      ext i j
      change Q (T.labels (T.labels.symm i)) (T.labels (T.labels.symm j)) = Q i j
      rw [T.labels.apply_symm_apply, T.labels.apply_symm_apply]
    rwa [he] at hQ'
  refine ⟨h.1, hQ, ?_⟩
  have hb := h.2.2.submatrix T.labels.symm
  have he : ((q • (1 : Matrix (T.Left ⊕ T.Right) (T.Left ⊕ T.Right) ℂ) -
      Q.submatrix T.labels T.labels).submatrix T.labels.symm T.labels.symm) =
      q • (1 : Matrix T.split.Rest T.split.Rest ℂ) - Q := by
    ext i j
    simp only [Matrix.submatrix_apply, Matrix.sub_apply, Matrix.smul_apply,
      T.labels.apply_symm_apply, Matrix.one_apply]
    have hi : (T.labels.symm i = T.labels.symm j) ↔ i = j := T.labels.symm.injective.eq_iff
    simp [hi]
  change ((q • (1 : Matrix (T.Left ⊕ T.Right) (T.Left ⊕ T.Right) ℂ) -
      Q.submatrix T.labels T.labels).submatrix T.labels.symm T.labels.symm).PosSemidef at hb
  rwa [he] at hb

/-- Every unit vector lying in either sector has strictly positive quadratic
form, using the same scalar induction at the smaller true bipartite space. -/
theorem sectorInduction_gradient_positive {k : ℕ} (ih : SectorInductionHyp.{u,v} (Λ := Λ) k)
    (hcard : Fintype.card (E ⊕ F) = k + 1)
    (x : ℝ) (hx : 2 ≤ x) (l r : Λ → E ⊕ F → ℂ) (w : Λ → ℝ)
    (hw : ∀ i, 0 ≤ w i) (hs : separated l r)
    (hbudget : (1 - pairCovariance l r w 1).PosSemidef)
    (u : EuclideanSpace ℂ (E ⊕ F)) (hu : ‖u‖ = 1)
    (hside : leftSupported (WithLp.ofLp u) ∨ rightSupported (WithLp.ofLp u)) :
    0 < (matrixSesquilinear (gradient x l r w).val (WithLp.ofLp u) (WithLp.ofLp u)).re := by
  let T := sectorSplit u hu hside
  have hc : Fintype.card (T.Left ⊕ T.Right) = k := by
    have h := T.card_project
    omega
  have hh := sectorInduction_transfer ih T hu hc x hx l r w hw hs hbudget
  change 0 < (matrixSesquilinear (matrixGradient (scalarPoint E F x).val (pairPolynomial l r w))
    (WithLp.ofLp u) (WithLp.ofLp u)).re
  rw [T.split.scalarEndpoint_pairedGradient_diagonal (scalarPoint E F x) l r w]
  exact (Complex.pos_iff.mp hh.1).1

private theorem sectorProjectEigen {G D : Matrix (E ⊕ F) (E ⊕ F) ℂ}
    {v : E ⊕ F → ℂ} {μ : ℝ} (hc : Commute D G) (hv : G *ᵥ v = μ • v) :
    G *ᵥ (D *ᵥ v) = μ • (D *ᵥ v) := by
  rw [Matrix.mulVec_mulVec, ← hc.eq, ← Matrix.mulVec_mulVec, hv, Matrix.mulVec_smul]

private theorem sectorNormalizeEigen {I : Type*} [Fintype I] (G : Matrix I I ℂ) (μ : ℝ)
    (v : I → ℂ) (k : I) (hk : v k ≠ 0) (he : G *ᵥ v = μ • v) :
    ∃ u : EuclideanSpace ℂ I, ‖u‖=1 ∧ G *ᵥ WithLp.ofLp u = μ • WithLp.ofLp u ∧
      ∀ i, v i = 0 → u i = 0 := by
  let y : EuclideanSpace ℂ I := WithLp.toLp 2 v
  have hy : y ≠ 0 := by
    intro h
    exact hk (congrArg (fun z : EuclideanSpace ℂ I => z k) h)
  let c : ℝ := ‖y‖⁻¹
  refine ⟨c • y, ?_, ?_, ?_⟩
  · simp [c,norm_smul,norm_ne_zero_iff.mpr hy]
  · change G *ᵥ (c • v) = μ • (c • v)
    rw [Matrix.mulVec_smul, he, smul_comm c μ]
  · intro i hi
    change c • v i = 0
    rw [hi,smul_zero]

/-- Each eigenvalue of a block diagonal Hermitian matrix has a unit eigenvector
supported in a single sector, including repeated eigenvalues. -/
theorem sectorEigen_any (G : matrixModel (E ⊕ F))
    (hblocks : (∀ i : E, ∀ j : F, G.val (Sum.inl i) (Sum.inr j) = 0) ∧
      (∀ j : F, ∀ i : E, G.val (Sum.inr j) (Sum.inl i) = 0)) (j : E ⊕ F) :
    ∃ (u : EuclideanSpace ℂ (E ⊕ F)), ‖u‖ = 1 ∧
      G.val *ᵥ WithLp.ofLp u = G.property.eigenvalues j • WithLp.ofLp u ∧
      (leftSupported (WithLp.ofLp u) ∨ rightSupported (WithLp.ofLp u)) := by
  let v := G.property.eigenvectorBasis j
  have hv : ‖v‖ = 1 := G.property.eigenvectorBasis.orthonormal.norm_eq_one j
  have he : G.val *ᵥ WithLp.ofLp v = G.property.eigenvalues j • WithLp.ofLp v :=
    G.property.mulVec_eigenvectorBasis j
  obtain ⟨k,hk⟩ : ∃ k, v k ≠ 0 := by
    by_contra! hz
    have hv0 : v = 0 := by ext i; exact hz i
    simp [hv0] at hv
  have select (a b : ℂ) (k : E ⊕ F) (hn : (rotation E F a b *ᵥ WithLp.ofLp v) k ≠ 0) :=
    sectorNormalizeEigen G.val (G.property.eigenvalues j) (rotation E F a b *ᵥ WithLp.ofLp v) k hn
      (sectorProjectEigen (diagonal_commute hblocks.1 hblocks.2 a b) he)
  cases k with
  | inl i =>
    have hn : (rotation E F 1 0 *ᵥ WithLp.ofLp v) (.inl i) ≠ 0 := by
      simpa [rotation,Matrix.mulVec_diagonal] using hk
    obtain ⟨u,hu,he',hz⟩ := select 1 0 (.inl i) hn
    refine ⟨u,hu,he',Or.inl ?_⟩
    intro j
    exact hz (.inr j) (by simp [rotation,Matrix.mulVec_diagonal])
  | inr j =>
    have hn : (rotation E F 0 1 *ᵥ WithLp.ofLp v) (.inr j) ≠ 0 := by
      simpa [rotation,Matrix.mulVec_diagonal] using hk
    obtain ⟨u,hu,he',hz⟩ := select 0 1 (.inr j) hn
    refine ⟨u,hu,he',Or.inr ?_⟩
    intro i
    exact hz (.inl i) (by simp [rotation,Matrix.mulVec_diagonal])

/-- The sectorwise scalar induction makes the full gradient strictly positive. -/
theorem sectorInduction_gradient_posDef {k : ℕ} (ih : SectorInductionHyp.{u,v} (Λ := Λ) k)
    (hcard : Fintype.card (E ⊕ F) = k + 1)
    (x : ℝ) (hx : 2 ≤ x) (l r : Λ → E ⊕ F → ℂ) (w : Λ → ℝ)
    (hw : ∀ i, 0 ≤ w i) (hs : separated l r)
    (hbudget : (1 - pairCovariance l r w 1).PosSemidef) :
    (gradient x l r w).val.PosDef := by
  let G := gradient x l r w
  apply G.property.posDef_iff_eigenvalues_pos.mpr
  intro j
  obtain ⟨u, hu, he, hside⟩ := sectorEigen_any G (offBlocks x l r w hs) j
  have hpos := sectorInduction_gradient_positive ih hcard x hx l r w hw hs hbudget u hu hside
  change 0 < (matrixSesquilinear G.val (WithLp.ofLp u) (WithLp.ofLp u)).re at hpos
  have hnorm : star (WithLp.ofLp u) ⬝ᵥ WithLp.ofLp u = 1 := by
    rw [dotProduct_comm, ← EuclideanSpace.inner_eq_star_dotProduct]
    simp [hu]
  have hquad : matrixSesquilinear G.val (WithLp.ofLp u) (WithLp.ofLp u) =
      (G.property.eigenvalues j : ℂ) := by
    rw [matrixSesquilinear, he, dotProduct_smul, hnorm]
    simp
  rw [hquad] at hpos
  simpa using hpos

/-- An arbitrary adapted split of a scalar matrix has scalar first entry. -/
theorem sectorSplit_scalarBlock {u : EuclideanSpace ℂ (E ⊕ F)} (S : UnitSplit u) (x : ℝ) :
    S.scalarBlock (scalarPoint E F x).val = (x : ℂ) := by
  change (S.changeOfBasisᴴ * ((x : ℂ) • (1 : Matrix (E ⊕ F) (E ⊕ F) ℂ)) * S.changeOfBasis) S.first S.first = _
  rw [Matrix.mul_smul, Matrix.mul_one, Matrix.smul_mul, S.changeOfBasis_unitary_left]
  simp [Matrix.smul_apply, Matrix.one_apply]

/-- Actual cofactor diagonal and column identities in any split around an eigenvector. -/
theorem sectorSplit_eigen_cofactors {u : EuclideanSpace ℂ (E ⊕ F)} (S : UnitSplit u)
    (x : ℝ) (l r : Λ → E ⊕ F → ℂ) (w : Λ → ℝ) (μ : ℝ)
    (heig : (gradient x l r w).val *ᵥ WithLp.ofLp u = μ • WithLp.ofLp u) :
    let D := schurOperators S l r w
    let B := S.complementBlock (scalarPoint E F x).val
    let q := S.complementPolynomial l r w
    (μ : ℂ) = coordinateEval B q ∧ D.v q B = matrixGradient B q *ᵥ S.lowerBlock (scalarPoint E F x).val := by
  let A := scalarPoint E F x
  let G := gradient x l r w
  have hgeo := splitEigen_coordinates S G.val (μ : ℂ) heig
  have hco := (cofactorColumns_unitSplit S l r w (S.scalarBlock A.val)
    (star (S.lowerBlock A.val)) (S.lowerBlock A.val) (S.complementBlock A.val)).2
  change ∀ i, matrixGradient (Matrix.fromBlocks (fun _ _ : Unit => S.scalarBlock A.val)
    (fun _ j => star (S.lowerBlock A.val j)) (fun i _ => S.lowerBlock A.val i)
    (S.complementBlock A.val)) _ (Sum.inr i) (Sum.inl ()) = _ at hco
  rw [← S.adapted_blocks A, S.pairedGradient_transport A.val l r w] at hco
  have hq : (μ : ℂ) = coordinateEval (S.complementBlock A.val) (S.complementPolynomial l r w) := by
    have hs := S.scalarEndpoint_pairedGradient_diagonal A l r w
    rw [← S.scalarEndpoint_firstQuadratic] at hs
    exact hgeo.1.symm.trans hs
  refine ⟨hq, ?_⟩
  funext i
  have hi := hco i
  have hz := hgeo.2 i
  exact sub_eq_zero.mp (hi.symm.trans hz)

/-- Shifting the parent scalar preserves the exact compressed line. -/
theorem sectorSplit_complement_shift {u : EuclideanSpace ℂ (E ⊕ F)} (T : SectorSplit u)
    (x t : ℝ) : T.split.complementBlock (scalarPoint E F (x+t)).val =
      T.split.complementBlock (scalarPoint E F x).val +
        (t : ℂ) • (1 : Matrix T.split.Rest T.split.Rest ℂ) := by
  let B := T.split.complementBlock (scalarPoint E F (x+t)).val
  let C := T.split.complementBlock (scalarPoint E F x).val
  have he : B.submatrix T.labels T.labels = (scalarPoint T.Left T.Right (x+t)).val :=
    T.scalar_complement (x+t)
  have hf : C.submatrix T.labels T.labels = (scalarPoint T.Left T.Right x).val :=
    T.scalar_complement x
  ext i j
  have hh := congrArg (fun Z : Matrix (T.Left ⊕ T.Right) (T.Left ⊕ T.Right) ℂ =>
    Z (T.labels.symm i) (T.labels.symm j)) he
  have hh' := congrArg (fun Z : Matrix (T.Left ⊕ T.Right) (T.Left ⊕ T.Right) ℂ =>
    Z (T.labels.symm i) (T.labels.symm j)) hf
  simp only [Matrix.submatrix_apply, T.labels.apply_symm_apply] at hh hh'
  change B i j = C i j + _
  rw [hh, hh']
  simp [scalarPoint, Matrix.smul_apply, Matrix.one_apply, Complex.ofReal_add,
    T.labels.symm.injective.eq_iff, add_mul]
  split_ifs <;> simp

private theorem scalarEigenvalue_le_value {ι : Type*} [Fintype ι] [DecidableEq ι] [Nonempty ι] (G : matrixModel ι) (p : ℝ)
    (hp : matrixLargestEigenvalue G ≤ p) :
    (((p : ℝ) : ℂ) • (1 : Matrix ι ι ℂ) - G.val).PosSemidef := by
  have hs : IsSelfAdjoint (algebraMap ℝ (Matrix ι ι ℂ) p - G.val) := by
    apply IsSelfAdjoint.sub _ G.property.isSelfAdjoint
    simp [IsSelfAdjoint, Algebra.algebraMap_eq_smul_one, star_smul]
  have hh : 0 ≤ algebraMap ℝ (Matrix ι ι ℂ) p - G.val := by
    apply (StarOrderedRing.nonneg_iff_spectrum_nonneg (R := ℝ) _ hs).2
    rw [← spectrum.singleton_sub_eq]
    rintro _ ⟨a,ha,b,hb,rfl⟩
    have ha' := Set.mem_singleton_iff.mp ha
    subst a
    exact sub_nonneg.mpr (((matrixLargestEigenvalue_isGreatest G).2 hb).trans hp)
  have he : algebraMap ℝ (Matrix ι ι ℂ) p = (p : ℂ) • (1 : Matrix ι ι ℂ) := by
    rw [Algebra.algebraMap_eq_smul_one]
    ext i j
    simp only [Matrix.smul_apply, Complex.real_smul, smul_eq_mul]
  simpa only [he] using (Matrix.nonneg_iff_posSemidef.mp hh)


 
theorem sectorInduction_step {k : ℕ} (ih : SectorInductionHyp.{u,v} (Λ := Λ) k)
    (hcard : Fintype.card (E ⊕ F) = k + 1)
    (x : ℝ) (hx : 2 ≤ x) (l r : Λ → E ⊕ F → ℂ) (w : Λ → ℝ)
    (hw : ∀ i, 0 ≤ w i) (hs : separated l r)
    (hbudget : (1 - pairCovariance l r w 1).PosSemidef) :
    0 < coordinateEval (scalarPoint E F x).val (pairPolynomial l r w) ∧
    (matrixGradient (scalarPoint E F x).val (pairPolynomial l r w)).PosDef ∧
    ((coordinateEval (scalarPoint E F x).val (pairPolynomial l r w)) •
      (1 : Matrix (E ⊕ F) (E ⊕ F) ℂ) -
        matrixGradient (scalarPoint E F x).val (pairPolynomial l r w)).PosSemidef := by
  haveI : Nonempty (E ⊕ F) := Fintype.card_pos_iff.mp (by omega)
  let A := scalarPoint E F x
  let G := gradient x l r w
  have hG : G.val.PosDef := sectorInduction_gradient_posDef ih hcard x hx l r w hw hs hbudget
  obtain ⟨u,hu,heig,hside,_,_⟩ := sectorEigen x l r w hs
  have hside' : leftSupported (WithLp.ofLp u) ∨ rightSupported (WithLp.ofLp u) := by
    rcases hside with ⟨_, hl⟩ | ⟨_, hr⟩
    · exact Or.inl hl
    · exact Or.inr hr
  let T := sectorSplit u hu hside'
  let S := T.split
  let L := fun i => S.complementCoordinate (l i)
  let R := fun i => S.complementCoordinate (r i)
  let B : matrixModel S.Rest := ⟨S.complementBlock A.val, S.complementBlock_hermitian A⟩
  let q := pairPolynomial L R w
  let Q := matrixGradient B.val q
  let D := schurOperators S l r w
  let t := (coordinateEval B.val q).re
  let p := coordinateEval A.val (pairPolynomial l r w)
  have hc : Fintype.card (T.Left ⊕ T.Right) = k := by
    have h := T.card_project
    omega
  have recAt (s : ℝ) (hs0 : 0 ≤ s) :
      0 < coordinateEval (B.val + (s : ℂ) • (1 : Matrix S.Rest S.Rest ℂ)) q ∧
      (matrixGradient (B.val + (s : ℂ) • (1 : Matrix S.Rest S.Rest ℂ)) q).PosDef ∧
      ((coordinateEval (B.val + (s : ℂ) • (1 : Matrix S.Rest S.Rest ℂ)) q) •
        (1 : Matrix S.Rest S.Rest ℂ) -
        matrixGradient (B.val + (s : ℂ) • (1 : Matrix S.Rest S.Rest ℂ)) q).PosSemidef := by
    have ht := sectorInduction_transfer ih T hu hc (x+s) (by linarith) l r w hw hs hbudget
    dsimp only at ht
    rw [sectorSplit_complement_shift] at ht
    exact ht
  have hzdata := recAt 0 le_rfl
  simp only [Complex.ofReal_zero, zero_smul, add_zero] at hzdata
  change 0 < coordinateEval B.val q ∧ Q.PosDef ∧
    ((coordinateEval B.val q) • (1 : Matrix S.Rest S.Rest ℂ) - Q).PosSemidef at hzdata
  have ht : 0 < t := (Complex.pos_iff.mp hzdata.1).1
  have hgeo := sectorSplit_eigen_cofactors S x l r w (matrixLargestEigenvalue G) heig
  change (matrixLargestEigenvalue G : ℂ) = coordinateEval B.val q ∧
    D.v q B.val = Q *ᵥ S.lowerBlock A.val at hgeo
  have hlower : S.lowerBlock A.val = 0 := scalarCompress_lower_scalar S (x : ℂ)
  rw [hlower, Matrix.mulVec_zero] at hgeo
  have htq : (t : ℂ) = coordinateEval B.val q := by
    rw [← hgeo.1]
    simp [t, ← hgeo.1]
  have htmax : matrixLargestEigenvalue G = t := by
    simpa only [Complex.ofReal_re] using congrArg Complex.re hgeo.1
  have hbound : (t • (1 : Matrix S.Rest S.Rest ℂ) - Q).PosSemidef := by
    have he : t • (1 : Matrix S.Rest S.Rest ℂ) =
        (coordinateEval B.val q) • (1 : Matrix S.Rest S.Rest ℂ) := by
      rw [← htq]
      ext i j
      simp only [Matrix.smul_apply, Complex.real_smul, smul_eq_mul]
    rw [he]
    exact hzdata.2.2
  have hb := (schurSquare S l r w t ht hw B.val htq.symm hzdata.2.1.posSemidef hbound).2
  let cov := matrixSesquilinear (pairCovariance l r w 1) (WithLp.ofLp u) (WithLp.ofLp u)
  change (t : ℂ)⁻¹ * (coordinateEval B.val (D.C q) - Matrix.trace (Q * D.J)) ≤ cov at hb
  have hbudget' : (coordinateEval B.val (D.C q)).re - (Matrix.trace (Q * D.J)).re ≤
      t * cov.re := by
    have hh := (Complex.le_def.mp hb).1
    simp only [← Complex.ofReal_inv, Complex.mul_re, Complex.ofReal_re,
      Complex.ofReal_im, zero_mul, sub_zero, Complex.sub_re] at hh
    rwa [← div_eq_inv_mul, div_le_iff₀ ht, mul_comm] at hh
  have hnorm : star (WithLp.ofLp u) ⬝ᵥ WithLp.ofLp u = 1 := by
    rw [dotProduct_comm, ← EuclideanSpace.inner_eq_star_dotProduct]
    simp [hu]
  have hcov : cov.re ≤ 1 := by
    have hh := (Complex.nonneg_iff.mp (hbudget.dotProduct_mulVec_nonneg (WithLp.ofLp u))).1
    change 0 ≤ (star (WithLp.ofLp u) ⬝ᵥ ((1 - pairCovariance l r w 1) *ᵥ WithLp.ofLp u)).re at hh
    simp only [Matrix.sub_mulVec, dotProduct_sub, Matrix.one_mulVec, hnorm,
      Complex.sub_re, Complex.one_re] at hh
    exact sub_nonneg.mp hh
  have hJ : D.J = 0 := T.schurJ l r w hs
  have hC : (coordinateEval B.val (D.C q)).re ≤ t := by
    rw [hJ] at hbudget'
    simp only [Matrix.mul_zero, Matrix.trace_zero, Complex.zero_re, sub_zero] at hbudget'
    nlinarith
  have hray (s : ℝ) (hs0 : 0 ≤ s) :
      0 < (coordinateEval (B.val + (s : ℂ) • (1 : Matrix S.Rest S.Rest ℂ)) q).re :=
    (Complex.pos_iff.mp (recAt s hs0).1).1
  have hv : D.v q B.val = Q *ᵥ 0 := by simpa only [Matrix.mulVec_zero] using hgeo.2
  have hr := schurResidual (d := Fintype.card S.Rest) rfl D B L R w hw hray hzdata.2.1 0 hv
  have hS : (D.S q B.val).re ≤ 0 := by
    by_cases h2 : Fintype.card S.Rest ≤ 2
    · have h := hr.1 h2
      simp [preparedSchurResidual, zero_dotProduct] at h
      linarith
    · have h3 : 3 ≤ Fintype.card S.Rest := by omega
      have h := hr.2 h3
      simp [preparedSchurResidual, zero_dotProduct] at h
      linarith
  have hp := S.scalarEndpoint_pairedValue_cofactor A l r w
  change p = D.cofactorRHS q (S.scalarBlock A.val) (S.lowerBlock A.val) B.val at hp
  rw [hlower, sectorSplit_scalarBlock] at hp
  have hreal := congrArg Complex.re hp
  simp only [SchurOperators.cofactorRHS, hJ, Matrix.mul_zero, Matrix.trace_zero,
    Complex.zero_re, star_zero, zero_dotProduct, Complex.sub_re, Complex.add_re, ← htq,
    Complex.mul_re, Complex.ofReal_re, Complex.ofReal_im, mul_zero, sub_zero, add_zero] at hreal
  have hple : t ≤ p.re := by
    have hprod : 2*t ≤ x*t := mul_le_mul_of_nonneg_right hx ht.le
    linarith
  have hpim : p.im = 0 := by
    have hh := pairPolynomial_real l r w A
    have hi := congrArg Complex.im hh
    change (- p.im) = p.im at hi
    linarith
  have hpc : (p.re : ℂ) = p := by apply Complex.ext <;> simp [hpim]
  refine ⟨Complex.pos_iff.mpr ⟨ht.trans_le hple, hpim.symm⟩, hG, ?_⟩
  change (p • (1 : Matrix (E ⊕ F) (E ⊕ F) ℂ) - G.val).PosSemidef
  rw [← hpc]
  exact scalarEigenvalue_le_value G p.re (htmax.trans_le hple)

private theorem scalarEmptyValue {I : Type u} [Fintype I] [DecidableEq I] [IsEmpty I]
    (A : matrixModel I) (l r : Λ → I → ℂ) (w : Λ → ℝ) :
    coordinateEval A.val (pairPolynomial l r w) = 1 := by
  have h : ∀ labels : List Λ, pairPolynomialOn labels l r w = 1 := by
    intro labels
    induction labels with
    | nil =>
      change coordinateDeterminant = 1
      exact Matrix.det_isEmpty
    | cons i labels ih =>
      change pairStep (l i) (r i) (w i) (pairPolynomialOn labels l r w) = 1
      rw [ih]
      simp [pairStep, directional]
  unfold pairPolynomial
  rw [h, map_one]

/-- Scalar endpoint induction in every finite pair of sectors. -/
theorem scalarInduction (k : ℕ) : SectorInductionHyp.{u,v} (Λ := Λ) k := by
  induction k with
  | zero =>
    intro E' F' _ _ _ _ hk x l r w hx hw hs hb
    haveI : IsEmpty (E' ⊕ F') := Fintype.card_eq_zero_iff.mp hk
    letI : DecidableEq (E' ⊕ F') := instDecidableEqSum
    have hval : coordinateEval (scalarPoint E' F' x).val (pairPolynomial l r w) = 1 :=
      scalarEmptyValue (scalarPoint E' F' x) l r w
    rw [hval]
    refine ⟨zero_lt_one, Matrix.posDef_iff_dotProduct_mulVec.mpr ⟨?_, ?_⟩,
      Matrix.posSemidef_iff_dotProduct_mulVec.mpr ⟨?_, ?_⟩⟩
    · exact Subsingleton.elim _ _
    · intro y hy
      exact (hy (Subsingleton.elim y 0)).elim
    · exact Subsingleton.elim _ _
    · intro y
      simp [dotProduct]
  | succ k ih =>
    intro E' F' _ _ _ _ hk x l r w hx hw hs hb
    exact sectorInduction_step ih hk x hx l r w hw hs hb

 
theorem scalarDirect (x : ℝ) (hx : 2 ≤ x)
    (l r : Λ → E ⊕ F → ℂ) (w : Λ → ℝ) (hw : ∀ i, 0 ≤ w i)
    (hs : separated l r) (hbudget : (1 - pairCovariance l r w 1).PosSemidef) :
    0 < coordinateEval (scalarPoint E F x).val (pairPolynomial l r w) ∧
    (matrixGradient (scalarPoint E F x).val (pairPolynomial l r w)).PosDef ∧
    ((coordinateEval (scalarPoint E F x).val (pairPolynomial l r w)) •
      (1 : Matrix (E ⊕ F) (E ⊕ F) ℂ) -
        matrixGradient (scalarPoint E F x).val (pairPolynomial l r w)).PosSemidef :=
  scalarInduction (Λ := Λ) (Fintype.card (E ⊕ F)) E F rfl x l r w hx hw hs hbudget

end
end AnisotropicBarriers.PhaseDilation

namespace AnisotropicBarriers
noncomputable section
set_option maxHeartbeats 1200000
open scoped ComplexOrder MatrixOrder
open PhaseDilation
universe u v
variable {E F : Type u} [Fintype E] [DecidableEq E] [Fintype F] [DecidableEq F] {Λ : Type v} [Fintype Λ]
local instance (α : Type*) : DecidableEq α := Classical.decEq α

/-- Direct bipartite scalar endpoint, proved by sector-adapted induction. -/
theorem scalarDirect (x : ℝ) (hx : 2 ≤ x)
    (l r : Λ → E ⊕ F → ℂ) (w : Λ → ℝ) (hw : ∀ i, 0 ≤ w i)
    (hs : separated l r) (hbudget : (1 - pairCovariance l r w 1).PosSemidef) :
    0 < coordinateEval (scalarPoint E F x).val (pairPolynomial l r w) ∧
    (matrixGradient (scalarPoint E F x).val (pairPolynomial l r w)).PosDef ∧
    ((coordinateEval (scalarPoint E F x).val (pairPolynomial l r w)) •
      (1 : Matrix (E ⊕ F) (E ⊕ F) ℂ) -
        matrixGradient (scalarPoint E F x).val (pairPolynomial l r w)).PosSemidef :=
  PhaseDilation.scalarDirect x hx l r w hw hs hbudget

end
end AnisotropicBarriers

open Matrix
open scoped ComplexOrder MatrixOrder
namespace AnisotropicBarriers
noncomputable section
set_option maxHeartbeats 1000000
local instance (α : Type*) : DecidableEq α := Classical.decEq α
open PhaseDilation

/-- Positive physical dimension, empty right sector, zero-weight update, and the exact endpoint. -/
theorem scalarDirect_endpoint_witness :
    ∃ (l r : Unit → Fin 1 ⊕ Fin 0 → ℂ) (w : Unit → ℝ),
      (∀ i, w i = 0) ∧ separated l r ∧
      (1 - pairCovariance l r w 1).PosSemidef ∧
      0 < coordinateEval (scalarPoint (Fin 1) (Fin 0) 2).val (pairPolynomial l r w) := by
  let l : Unit → Fin 1 ⊕ Fin 0 → ℂ := fun _ => 0
  let r : Unit → Fin 1 ⊕ Fin 0 → ℂ := fun _ => 0
  let w : Unit → ℝ := fun _ => 0
  have hs : separated l r := fun _ => Or.inl ⟨fun _ => rfl, fun _ => rfl⟩
  have hb : (1 - pairCovariance l r w 1).PosSemidef := by
    simpa [pairCovariance, w] using (Matrix.PosSemidef.one (n := Fin 1 ⊕ Fin 0) (R := ℂ))
  refine ⟨l, r, w, fun _ => rfl, hs, hb, ?_⟩
  exact (PhaseDilation.scalarDirect 2 (by norm_num) l r w (fun _ => le_rfl) hs hb).1
end
end AnisotropicBarriers
