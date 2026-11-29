import MatrixDiscrepancyPairedDeterminantAndCovariance
import MatrixDiscrepancySchurGradientColumnIdentities
import MatrixDiscrepancyUnitLineSplitAndProjectedPairs
import MatrixDiscrepancyCongruenceOfPairedPolynomials
import Mathlib.Analysis.Matrix.Order

open Matrix
open scoped BigOperators ComplexOrder MatrixOrder
namespace AnisotropicBarriers
noncomputable section
local instance (α : Type*) : DecidableEq α := Classical.decEq α
variable {ι κ Λ : Type*} [Fintype ι] [DecidableEq ι] [Fintype κ] [DecidableEq κ] [Fintype Λ]

/-- The unnormalized paired gradient is Hermitian at every Hermitian input. -/
def pairedGradientModel (A : matrixModel ι) (l r : Λ → ι → ℂ) (w : Λ → ℝ) : matrixModel ι :=
  ⟨matrixGradient A.val (pairPolynomial l r w),
    matrixGradient_isHermitian A (pairPolynomial l r w) (pairPolynomial_real l r w)⟩


/-- The largest eigenvalue bounds the quadratic form in every unit direction. -/
theorem pairedGradient_unit_le [Nonempty ι] (A : matrixModel ι)
    (l r : Λ → ι → ℂ) (w : Λ → ℝ) (u : EuclideanSpace ℂ ι) (hu : ‖u‖ = 1) :
    matrixQuadratic (pairedGradientModel A l r w).val u ≤
      matrixLargestEigenvalue (pairedGradientModel A l r w) := by
  let G := pairedGradientModel A l r w
  let t := matrixLargestEigenvalue G
  have hs : IsSelfAdjoint (algebraMap ℝ (Matrix ι ι ℂ) t - G.val) := by
    apply IsSelfAdjoint.sub _ G.property.isSelfAdjoint
    simp [IsSelfAdjoint, Algebra.algebraMap_eq_smul_one, star_smul]
  have hp : 0 ≤ algebraMap ℝ (Matrix ι ι ℂ) t - G.val := by
    apply (StarOrderedRing.nonneg_iff_spectrum_nonneg (R := ℝ) _ hs).2
    rw [← spectrum.singleton_sub_eq]
    intro z hz
    obtain ⟨a, ha, b, hb, rfl⟩ := hz
    have ha' : a = t := Set.mem_singleton_iff.mp ha
    subst a
    have hb' := (matrixLargestEigenvalue_isGreatest G).2 hb
    linarith
  have hq := (Matrix.nonneg_iff_posSemidef.mp hp).dotProduct_mulVec_nonneg (WithLp.ofLp u)
  have hq' : 0 ≤ (star (WithLp.ofLp u) ⬝ᵥ
      (algebraMap ℝ (Matrix ι ι ℂ) t - G.val) *ᵥ WithLp.ofLp u).re := (Complex.nonneg_iff.mp hq).1
  have hnorm : star (WithLp.ofLp u) ⬝ᵥ WithLp.ofLp u = 1 := by
    calc
      _ = inner ℂ u u := by rw [EuclideanSpace.inner_eq_star_dotProduct, dotProduct_comm]
      _ = 1 := by simp [hu]
  simp [matrixQuadratic, Matrix.sub_mulVec, dotProduct_sub, Matrix.smul_mulVec,
    Algebra.algebraMap_eq_smul_one, hnorm, hu] at hq' ⊢
  linarith

/-- A maximal-eigenvalue vector exists even if the gradient is singular,
indefinite, zero, or has repeated eigenvalues. -/
theorem pairedGradient_maximal_eigenvector [Nonempty ι] (A : matrixModel ι)
    (l r : Λ → ι → ℂ) (w : Λ → ℝ) :
    ∃ u : EuclideanSpace ℂ ι, ‖u‖ = 1 ∧
      (pairedGradientModel A l r w).val *ᵥ WithLp.ofLp u =
        matrixLargestEigenvalue (pairedGradientModel A l r w) • WithLp.ofLp u ∧
      IsGreatest (spectrum ℝ (pairedGradientModel A l r w).val)
        (matrixLargestEigenvalue (pairedGradientModel A l r w)) := by
  let G := pairedGradientModel A l r w
  let e : Fin (Fintype.card ι) ≃ ι := Fintype.equivOfCardEq (Fintype.card_fin _)
  let j : ι := e ⟨0, Fintype.card_pos⟩
  refine ⟨G.property.eigenvectorBasis j, G.property.eigenvectorBasis.orthonormal.norm_eq_one j, ?_,
    matrixLargestEigenvalue_isGreatest G⟩
  have hj : G.property.eigenvalues j = matrixLargestEigenvalue G := by
    simp [j, e, Matrix.IsHermitian.eigenvalues, matrixLargestEigenvalue]
  simpa only [hj] using G.property.mulVec_eigenvectorBasis j



theorem schurEigenColumn (D : SchurOperators ι Λ) (a : ℂ) (y z : ι → ℂ)
    (B : Matrix ι ι ℂ) (mu : ℂ)
    (heig : matrixGradient (independentBlock a y z B)
      (pairPolynomial D.fullLeft D.fullRight D.weight) *ᵥ Pi.single (Sum.inl ()) 1 =
        mu • Pi.single (Sum.inl ()) 1) :
    coordinateEval B (schurPhysicalQ D) = mu ∧
      matrixGradient B (schurPhysicalQ D) *ᵥ z = D.v (schurPhysicalQ D) B := by
  have hfirst := congrFun heig (Sum.inl ())
  have hother (i : ι) := congrFun heig (Sum.inr i)
  simp only [Matrix.mulVec_single_one, Matrix.col_apply, Pi.smul_apply,
    Pi.single_apply, if_pos rfl, smul_eq_mul, mul_one] at hfirst
  have hz : ∀ i, matrixGradient (independentBlock a y z B)
      (pairPolynomial D.fullLeft D.fullRight D.weight) (Sum.inr i) (Sum.inl ()) = 0 := by
    intro i
    have h := hother i
    simpa [Matrix.mulVec_single_one, Matrix.col_apply, Pi.single_apply] using h
  refine ⟨?_, (schurColumn_eq_zero_iff D a y z B).mp hz⟩
  rw [← (cofactorColumns D a y z B).1]
  simpa using hfirst

/-- A unitary split carries an eigenvector to its distinguished coordinate;
this is independent of all polynomial assumptions. -/
theorem splitEigen_coordinates {u : EuclideanSpace ℂ ι} (S : UnitSplit u)
    (G : Matrix ι ι ℂ) (mu : ℂ)
    (heig : G *ᵥ WithLp.ofLp u = mu • WithLp.ofLp u) :
    S.adapted G S.first S.first = mu ∧
      ∀ i : S.Rest, S.adapted G i.val S.first = 0 := by
  let U := S.changeOfBasis
  have hcol : U *ᵥ Pi.single S.first 1 = WithLp.ofLp u := by
    rw [Matrix.mulVec_single_one]
    funext i
    exact S.changeOfBasis_first i
  have hback : Uᴴ *ᵥ WithLp.ofLp u = Pi.single S.first 1 := by
    rw [← hcol, Matrix.mulVec_mulVec, S.changeOfBasis_unitary_left, Matrix.one_mulVec]
  have hcoord : S.adapted G *ᵥ Pi.single S.first 1 = mu • Pi.single S.first 1 := by
    change (Uᴴ * G * U) *ᵥ Pi.single S.first 1 = _
    rw [← Matrix.mulVec_mulVec, ← Matrix.mulVec_mulVec, hcol, heig,
      Matrix.mulVec_smul, hback]
  have hfirst := congrFun hcoord S.first
  have hother (i : S.Rest) := congrFun hcoord i.val
  simp only [Matrix.mulVec_single_one, Matrix.col_apply, Pi.smul_apply, Pi.single_apply,
    if_pos rfl, smul_eq_mul, mul_one] at hfirst
  constructor
  · simpa using hfirst
  · intro i
    have hi := i.property
    simpa [Matrix.mulVec_single_one, Matrix.col_apply, Pi.single_apply, hi] using hother i

/-- A nonempty positive-gradient instance witnesses the spectral hypotheses. -/
example : ∃ A : matrixModel (Fin 1),
    (pairedGradientModel A (fun i : Fin 0 => Fin.elim0 i)
      (fun i : Fin 0 => Fin.elim0 i) (fun i : Fin 0 => Fin.elim0 i)).val.PosDef ∧
    ∃ u : EuclideanSpace ℂ (Fin 1), ‖u‖ = 1 ∧
      (pairedGradientModel A (fun i : Fin 0 => Fin.elim0 i)
        (fun i : Fin 0 => Fin.elim0 i) (fun i : Fin 0 => Fin.elim0 i)).val *ᵥ WithLp.ofLp u =
      matrixLargestEigenvalue (pairedGradientModel A (fun i : Fin 0 => Fin.elim0 i)
        (fun i : Fin 0 => Fin.elim0 i) (fun i : Fin 0 => Fin.elim0 i)) • WithLp.ofLp u := by
  let A : matrixModel (Fin 1) := ⟨1, Matrix.isHermitian_one⟩
  let l : Fin 0 → Fin 1 → ℂ := fun i => Fin.elim0 i
  let r : Fin 0 → Fin 1 → ℂ := fun i => Fin.elim0 i
  let w : Fin 0 → ℝ := fun i => Fin.elim0 i
  have hgrad : (pairedGradientModel A l r w).val = 1 := by
    change matrixGradient A.val (pairPolynomial l r w) = 1
    rw [pairPolynomial_no_labels, detGradient]
    ext i j
    fin_cases i
    fin_cases j
    simp [A, Matrix.adjugate_apply, Matrix.det_unique, Matrix.updateRow_self]
  obtain ⟨u, hu, heig, _⟩ := pairedGradient_maximal_eigenvector A l r w
  refine ⟨A, ?_, u, hu, heig⟩
  rw [hgrad]
  exact Matrix.PosDef.one

/-- The trace-dual gradient respects simultaneous relabeling of rows and columns. -/
theorem matrixGradient_relabel (e : ι ≃ κ) (A : Matrix ι ι ℂ) (p : CoordinatePolynomial ι) :
    matrixGradient (Matrix.reindex e e A) (MvPolynomial.rename (Equiv.prodCongr e e) p) =
      Matrix.reindex e e (matrixGradient A p) := by
  let f := Equiv.prodCongr e e
  ext i j
  have h := MvPolynomial.pderiv_rename f.injective (f.symm (j, i)) p
  rw [f.apply_symm_apply] at h
  change coordinateEval (Matrix.reindex e e A) (MvPolynomial.pderiv (j,i) (MvPolynomial.rename f p)) = _
  rw [h, coordinateEval_reindex]
  rfl

/-- A rectangular unitary between equally sized finite coordinate systems carries the
unnormalized paired gradient by unitary conjugation. -/
theorem pairedGradient_changeOfBasis (e : ι ≃ κ) (U : Matrix ι κ ℂ) (hU : Uᴴ * U = 1)
    (A : Matrix ι ι ℂ) (l r : Λ → ι → ℂ) (w : Λ → ℝ) :
    matrixGradient (Uᴴ * A * U)
        (pairPolynomial (fun i => Uᴴ *ᵥ l i) (fun i => Uᴴ *ᵥ r i) w) =
      Uᴴ * matrixGradient A (pairPolynomial l r w) * U := by
  let C : Matrix κ κ ℂ := Uᴴ.submatrix id e.symm
  have hstar : Cᴴ = U.submatrix e.symm id := by
    simp only [C, Matrix.conjTranspose_submatrix, Matrix.conjTranspose_conjTranspose]
  have hC : C * Cᴴ = 1 := by
    rw [hstar]
    change Uᴴ.submatrix id e.symm * U.submatrix e.symm id = _
    rw [Matrix.submatrix_mul_equiv, hU, Matrix.submatrix_id_id]
  have hdet : C.det * Cᴴ.det = 1 := by rw [← Matrix.det_mul, hC, Matrix.det_one]
  have triple (X : Matrix ι ι ℂ) :
      C * Matrix.reindex e e X * Cᴴ = Uᴴ * X * U := by
    rw [hstar]
    change (Uᴴ.submatrix id e.symm * X.submatrix e.symm e.symm) * U.submatrix e.symm id = _
    rw [Matrix.submatrix_mul_equiv, Matrix.submatrix_mul_equiv, Matrix.submatrix_id_id]
  have vec (z : ι → ℂ) : C *ᵥ (z ∘ e.symm) = Uᴴ *ᵥ z := by
    funext i
    exact Fintype.sum_equiv e.symm _ _ (fun _ => rfl)
  have hv (z : Λ → ι → ℂ) : (fun i => C *ᵥ (z i ∘ e.symm)) = (fun i => Uᴴ *ᵥ z i) :=
    funext (fun i => vec (z i))
  have h := congruenceGradient C (fun i => l i ∘ e.symm) (fun i => r i ∘ e.symm) w
    (Matrix.reindex e e A)
  rw [congruenceMatrix, triple, hv l, hv r, hdet, one_smul, ← pairPolynomial_reindex,
    matrixGradient_relabel] at h
  rw [← triple (matrixGradient A (pairPolynomial l r w)), ← h]
  simp only [Matrix.mul_assoc, hC, Matrix.mul_one]
  simp only [← Matrix.mul_assoc, hC, Matrix.one_mul]

/-- Transport into the split order used by the Schur cofactor formulas. -/
theorem UnitSplit.pairedGradient_transport {u : EuclideanSpace ℂ ι} (S : UnitSplit u)
    (A : Matrix ι ι ℂ) (l r : Λ → ι → ℂ) (w : Λ → ℝ) :
    let D := schurOperators S l r w
    matrixGradient ((S.adapted A).submatrix S.splitIndex S.splitIndex)
      (pairPolynomial D.fullLeft D.fullRight D.weight) =
          (S.adapted (matrixGradient A (pairPolynomial l r w))).submatrix S.splitIndex S.splitIndex := by
  let e : ι ≃ S.indices := Fintype.equivOfCardEq (by
    rw [← Module.finrank_eq_card_basis S.basis.toBasis, finrank_euclideanSpace])
  let f := S.splitIndex.symm
  have hg := pairedGradient_changeOfBasis e S.changeOfBasis S.changeOfBasis_unitary_left A l r w
  have hl : (schurOperators S l r w).fullLeft = (fun i => S.coordinates (l i) ∘ f.symm) :=
    funext (schurOperators_fullLeft S l r w)
  have hr : (schurOperators S l r w).fullRight = (fun i => S.coordinates (r i) ∘ f.symm) :=
    funext (schurOperators_fullRight S l r w)
  dsimp only
  rw [hl, hr]
  change matrixGradient (Matrix.reindex f f (S.adapted A))
      (pairPolynomial (fun i => S.coordinates (l i) ∘ f.symm) (fun i => S.coordinates (r i) ∘ f.symm) w) =
    Matrix.reindex f f (S.adapted (matrixGradient A (pairPolynomial l r w)))
  rw [← pairPolynomial_reindex, matrixGradient_relabel]
  exact congrArg (Matrix.reindex f f) hg

/-- At every unit direction the diagonal entry of the physical gradient in the
adapted basis equals the compressed paired polynomial. -/
theorem unitDirection_diagonal (u : EuclideanSpace ℂ ι) (hu : ‖u‖ = 1) (A : matrixModel ι)
    (l r : Λ → ι → ℂ) (w : Λ → ℝ) :
    let S := unitSplit u hu
    S.adapted (matrixGradient A.val (pairPolynomial l r w)) S.first S.first =
      coordinateEval (S.complementBlock A.val) (S.complementPolynomial l r w) := by
  let S := unitSplit u hu
  have hc := (cofactorColumns_canonical u hu A l r w).1
  rw [S.pairedGradient_transport A.val l r w] at hc
  exact hc


/-- The compressed value at every unit direction is bounded by the maximum. -/
theorem unitDirection_compressed_le [Nonempty ι]
    (u : EuclideanSpace ℂ ι) (hu : ‖u‖ = 1) (A : matrixModel ι)
    (l r : Λ → ι → ℂ) (w : Λ → ℝ) :
    (coordinateEval ((unitSplit u hu).complementBlock A.val)
      ((unitSplit u hu).complementPolynomial l r w)).re ≤
      matrixLargestEigenvalue (pairedGradientModel A l r w) := by
  let S := unitSplit u hu
  let G := pairedGradientModel A l r w
  have hdiag : S.adapted G.val S.first S.first =
      star (WithLp.ofLp u) ⬝ᵥ G.val *ᵥ WithLp.ofLp u := by
    simp [UnitSplit.adapted, Matrix.mul_apply, Matrix.conjTranspose_apply,
      S.changeOfBasis_first, dotProduct, Matrix.mulVec, Finset.mul_sum]
    simp_rw [Finset.sum_mul]
    rw [Finset.sum_comm]
    apply Finset.sum_congr rfl
    intro i _
    apply Finset.sum_congr rfl
    intro j _
    ring
  have hc := unitDirection_diagonal u hu A l r w
  change S.adapted G.val S.first S.first = _ at hc
  have hreal := congrArg Complex.re (hdiag.symm.trans hc)
  change matrixQuadratic G.val u = _ at hreal
  rw [← hreal]
  exact pairedGradient_unit_le A l r w u hu

/-- Choose a unit maximal-eigenvalue direction of the physical, unnormalized paired
gradient. In its actual unit-line split, the lower-column equation is Qz=v and the
compressed value is the largest eigenvalue. -/
theorem maxDirection [Nonempty ι] (A : matrixModel ι) (l r : Λ → ι → ℂ) (w : Λ → ℝ) :
    ∃ (u : EuclideanSpace ℂ ι) (hu : ‖u‖ = 1),
      let G := pairedGradientModel A l r w
      let S := unitSplit u hu
      let D := schurOperators S l r w
      let B := S.complementBlock A.val
      let q := S.complementPolynomial l r w
      let z := S.lowerBlock A.val
      G.val *ᵥ WithLp.ofLp u = matrixLargestEigenvalue G • WithLp.ofLp u ∧
      IsGreatest (spectrum ℝ G.val) (matrixLargestEigenvalue G) ∧
      (matrixLargestEigenvalue G : ℂ) = coordinateEval B q ∧
      D.v q B = matrixGradient B q *ᵥ z ∧
      ∀ (v : EuclideanSpace ℂ ι) (hv : ‖v‖ = 1),
        (coordinateEval ((unitSplit v hv).complementBlock A.val)
          ((unitSplit v hv).complementPolynomial l r w)).re ≤ (coordinateEval B q).re := by
  obtain ⟨u, hu, heig, hgreat⟩ := pairedGradient_maximal_eigenvector A l r w
  refine ⟨u, hu, heig, hgreat, ?_⟩
  let S := unitSplit u hu
  let G := pairedGradientModel A l r w
  have hgeo := splitEigen_coordinates S G.val (matrixLargestEigenvalue G : ℂ) heig
  have hco := (cofactorColumns_canonical u hu A l r w).2
  rw [S.pairedGradient_transport A.val l r w] at hco
  have hq : (matrixLargestEigenvalue G : ℂ) = coordinateEval (S.complementBlock A.val)
      (S.complementPolynomial l r w) :=
    hgeo.1.symm.trans (unitDirection_diagonal u hu A l r w)
  refine ⟨hq, ?_, ?_⟩
  · funext i
    have h := hco i
    have hi := hgeo.2 i
    exact sub_eq_zero.mp (h.symm.trans hi)
  · intro v hv
    have hh := unitDirection_compressed_le v hv A l r w
    rw [← hq, Complex.ofReal_re]
    exact hh

/-- The complete maximum-and-column theorem has an actual one-dimensional instance. -/
private theorem maxDirection_witness :
    ∃ (A : matrixModel (Fin 1)) (u : EuclideanSpace ℂ (Fin 1)) (hu : ‖u‖ = 1),
      let S := unitSplit u hu
      let l : Fin 0 → Fin 1 → ℂ := fun i => Fin.elim0 i
      let r : Fin 0 → Fin 1 → ℂ := fun i => Fin.elim0 i
      let w : Fin 0 → ℝ := fun i => Fin.elim0 i
      let D := schurOperators S l r w
      let B := S.complementBlock A.val
      let q := S.complementPolynomial l r w
      D.v q B = matrixGradient B q *ᵥ S.lowerBlock A.val ∧
      ∀ (v : EuclideanSpace ℂ (Fin 1)) (hv : ‖v‖ = 1),
        (coordinateEval ((unitSplit v hv).complementBlock A.val)
          ((unitSplit v hv).complementPolynomial l r w)).re ≤ (coordinateEval B q).re := by
  let A : matrixModel (Fin 1) := ⟨1, Matrix.isHermitian_one⟩
  let l : Fin 0 → Fin 1 → ℂ := fun i => Fin.elim0 i
  let r : Fin 0 → Fin 1 → ℂ := fun i => Fin.elim0 i
  let w : Fin 0 → ℝ := fun i => Fin.elim0 i
  obtain ⟨u,hu,_,_,_,hcolumn,hmax⟩ := maxDirection A l r w
  exact ⟨A,u,hu,hcolumn,hmax⟩

end
end AnisotropicBarriers
