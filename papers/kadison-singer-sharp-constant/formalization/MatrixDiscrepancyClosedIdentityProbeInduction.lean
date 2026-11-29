import MatrixDiscrepancyCovarianceSquareAndCompression
import MatrixDiscrepancyUnitLineSplitAndProjectedPairs
import MatrixDiscrepancySchurGradientColumnIdentities
import MatrixDiscrepancySchurPairedDeterminantExpansion
import MatrixDiscrepancySharpCovarianceBudgetInTheSplit
import MatrixDiscrepancyMaximumGradientDirectionInASchurSplit
import MatrixDiscrepancyRankOneAffineDeterminant
import MatrixDiscrepancyResidualBoundForTheIdentityProbe

open Matrix
open scoped BigOperators ComplexOrder MatrixOrder
namespace AnisotropicBarriers
noncomputable section
local instance (α : Type*) : DecidableEq α := Classical.decEq α

universe u v
variable {ι κ : Type u} [Fintype ι] [DecidableEq ι] [Fintype κ] [DecidableEq κ]
variable {Λ : Type v} [Fintype Λ]

omit [DecidableEq ι] [DecidableEq κ] in
private theorem rectangleSesquilinear (P : Matrix ι κ ℂ)
    (G : Matrix ι ι ℂ) (x : κ → ℂ) :
    matrixSesquilinear (Pᴴ * G * P) x x =
      matrixSesquilinear G (P *ᵥ x) (P *ᵥ x) := by
  simp only [matrixSesquilinear, Matrix.star_mulVec, dotProduct_mulVec, Matrix.vecMul_vecMul]

omit [DecidableEq ι] [DecidableEq κ] in
private theorem rectanglePairSquare (P : Matrix ι κ ℂ) (x : κ → ℂ) (l r : ι → ℂ) :
    pairSquareVector x (Pᴴ *ᵥ l) (Pᴴ *ᵥ r) =
      Pᴴ *ᵥ pairSquareVector (P *ᵥ x) l r := by
  have hdot (z : ι → ℂ) : star x ⬝ᵥ (Pᴴ *ᵥ z) = star (P *ᵥ x) ⬝ᵥ z := by
    rw [Matrix.star_mulVec, dotProduct_mulVec]
  simp only [pairSquareVector, Matrix.mulVec_sub, Matrix.mulVec_smul, hdot]

theorem pairCovariance_isometryCompression (P : Matrix ι κ ℂ) (hP : Pᴴ * P = 1)
    (l r : Λ → ι → ℂ) (w : Λ → ℝ) (hw : ∀ i, 0 ≤ w i) :
    (Pᴴ * pairCovariance l r w 1 * P -
      pairCovariance (fun i => Pᴴ *ᵥ l i) (fun i => Pᴴ *ᵥ r i) w 1).PosSemidef := by
  let K := P * Pᴴ
  have hK : K.IsHermitian := by simp [K, Matrix.IsHermitian]
  have hKK : K*K=K := by
    calc
      K*K = P*(Pᴴ*P)*Pᴴ := by simp only [K, Matrix.mul_assoc]
      _ = K := by simp [hP, K]
  have hproj : (1-K).PosSemidef := by
    have hh := Matrix.posSemidef_conjTranspose_mul_self (1-K)
    have he : (1-K)ᴴ*(1-K)=1-K := by
      simp only [Matrix.conjTranspose_sub, Matrix.conjTranspose_one, hK.eq]
      calc
        (1-K)*(1-K) = 1-K-K+K*K := by noncomm_ring
        _ = 1-K := by rw [hKK]; abel
    rwa [he] at hh
  apply Matrix.posSemidef_iff_dotProduct_mulVec.mpr
  refine ⟨(Matrix.isHermitian_conjTranspose_mul_mul P
    (covarianceHermitian l r w 1 Matrix.isHermitian_one)).sub
    (covarianceHermitian _ _ w 1 Matrix.isHermitian_one), fun x => ?_⟩
  rw [Matrix.sub_mulVec, dotProduct_sub, sub_nonneg]
  change matrixSesquilinear (pairCovariance _ _ w 1) x x ≤
    matrixSesquilinear (Pᴴ * pairCovariance l r w 1 * P) x x
  rw [rectangleSesquilinear, covarianceSquare, covarianceSquare]
  apply Finset.sum_le_sum
  intro i _
  apply mul_le_mul_of_nonneg_left _ (Complex.nonneg_iff.mpr ⟨hw i, by simp⟩)
  rw [rectanglePairSquare]
  let z := pairSquareVector (P *ᵥ x) (l i) (r i)
  have hh := rectangleSesquilinear Pᴴ (1 : Matrix κ κ ℂ) z
  rw [Matrix.conjTranspose_conjTranspose, Matrix.mul_one] at hh
  rw [← hh]
  have hk := hproj.dotProduct_mulVec_nonneg z
  rwa [Matrix.sub_mulVec, dotProduct_sub, sub_nonneg] at hk

def UnitSplit.complementIsometry {u : EuclideanSpace ℂ ι} (S : UnitSplit u) :
    Matrix ι S.Rest ℂ := S.changeOfBasis.submatrix id (fun i : S.Rest => i.val)

theorem UnitSplit.complementIsometry_unitary {u : EuclideanSpace ℂ ι} (S : UnitSplit u) :
    S.complementIsometryᴴ * S.complementIsometry = 1 := by
  ext i j
  have h := congrArg (fun M : Matrix S.indices S.indices ℂ => M i.val j.val)
    S.changeOfBasis_unitary_left
  change (S.changeOfBasisᴴ * S.changeOfBasis) i.val j.val = _ at h
  have hl : (S.complementIsometryᴴ * S.complementIsometry) i j =
    (S.changeOfBasisᴴ * S.changeOfBasis) i.val j.val := rfl
  rw [hl, h]
  rw [Matrix.one_apply, Matrix.one_apply]
  by_cases hij : i = j
  · subst j
    rw [if_pos rfl, if_pos rfl]
  · rw [if_neg (fun h => hij (Subtype.ext h)), if_neg hij]

omit [DecidableEq ι] in
theorem UnitSplit.complementBlock_isometry {u : EuclideanSpace ℂ ι} (S : UnitSplit u)
    (A : Matrix ι ι ℂ) :
    S.complementBlock A = S.complementIsometryᴴ * A * S.complementIsometry := by
  ext i j
  rfl

omit [DecidableEq ι] in
theorem UnitSplit.complementCoordinate_isometry {u : EuclideanSpace ℂ ι} (S : UnitSplit u)
    (x : ι → ℂ) :
    S.complementCoordinate x = S.complementIsometryᴴ *ᵥ x := by
  ext i
  rfl

theorem UnitSplit.identityProbe_compression {u : EuclideanSpace ℂ ι} (S : UnitSplit u)
    (A : Matrix ι ι ℂ) (l r : Λ → ι → ℂ) (w : Λ → ℝ) (hw : ∀ i, 0 ≤ w i)
    (hA : (A - (1 + pairCovariance l r w 1)).PosSemidef) :
    (S.complementBlock A -
      (1 + pairCovariance (fun i => S.complementCoordinate (l i))
        (fun i => S.complementCoordinate (r i)) w 1)).PosSemidef := by
  let P := S.complementIsometry
  have hP : Pᴴ * P = 1 := S.complementIsometry_unitary
  have hC := hA.conjTranspose_mul_mul_same P
  have hK := pairCovariance_isometryCompression P S.complementIsometry_unitary l r w hw
  simp only [S.complementBlock_isometry, S.complementCoordinate_isometry]
  have he : Pᴴ * (A-(1+pairCovariance l r w 1)) * P +
    (Pᴴ * pairCovariance l r w 1 * P -
      pairCovariance (fun i => Pᴴ *ᵥ l i) (fun i => Pᴴ *ᵥ r i) w 1) =
    Pᴴ * A * P -
    (1+pairCovariance (fun i => Pᴴ *ᵥ l i) (fun i => Pᴴ *ᵥ r i) w 1) := by
    simp only [Matrix.mul_sub, Matrix.sub_mul, Matrix.mul_add, Matrix.add_mul,
      Matrix.mul_one, hP]
    abel
  change (Pᴴ * A * P - (1 + pairCovariance (fun i => Pᴴ *ᵥ l i)
    (fun i => Pᴴ *ᵥ r i) w 1)).PosSemidef
  rw [← he]
  exact hC.add hK

omit [DecidableEq ι] in
theorem UnitSplit.identityProbe_card {u : EuclideanSpace ℂ ι} (S : UnitSplit u) :
    1 + Fintype.card S.Rest = Fintype.card ι := by
  have h := Fintype.card_congr S.splitIndex
  rw [Fintype.card_sum, Fintype.card_unit, ← Module.finrank_eq_card_basis S.basis.toBasis,
    finrank_euclideanSpace] at h
  exact h

theorem UnitSplit.pairedValue_transport {u : EuclideanSpace ℂ ι} (S : UnitSplit u)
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

theorem UnitSplit.firstQuadratic {u : EuclideanSpace ℂ ι} (S : UnitSplit u)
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

theorem UnitSplit.pairedValue_cofactor {u : EuclideanSpace ℂ ι} (S : UnitSplit u)
    (A : matrixModel ι) (l r : Λ → ι → ℂ) (w : Λ → ℝ) :
    coordinateEval A.val (pairPolynomial l r w) =
      (schurOperators S l r w).cofactorRHS (S.complementPolynomial l r w)
        (S.scalarBlock A.val) (S.lowerBlock A.val) (S.complementBlock A.val) := by
  rw [S.pairedValue_transport A l r w, S.adapted_blocks A]
  exact cofactorValue_unitSplit S l r w _ _
    ⟨S.complementBlock A.val, S.complementBlock_hermitian A⟩

theorem UnitSplit.pairedGradient_diagonal {u : EuclideanSpace ℂ ι} (S : UnitSplit u)
    (A : matrixModel ι) (l r : Λ → ι → ℂ) (w : Λ → ℝ) :
    matrixSesquilinear (matrixGradient A.val (pairPolynomial l r w)) (WithLp.ofLp u)
      (WithLp.ofLp u) = coordinateEval (S.complementBlock A.val) (S.complementPolynomial l r w) := by
  have h := (cofactorColumns_unitSplit S l r w (S.scalarBlock A.val)
    (star (S.lowerBlock A.val)) (S.lowerBlock A.val) (S.complementBlock A.val)).1
  change matrixGradient (Matrix.fromBlocks (fun _ _ : Unit => S.scalarBlock A.val)
    (fun _ j => star (S.lowerBlock A.val j)) (fun i _ => S.lowerBlock A.val i)
    (S.complementBlock A.val)) _ (Sum.inl ()) (Sum.inl ()) = _ at h
  rw [← S.adapted_blocks A, S.pairedGradient_transport A.val l r w] at h
  rw [← S.firstQuadratic]
  exact h

private theorem pairedValue_empty [IsEmpty ι] (A : matrixModel ι)
    (l r : Λ → ι → ℂ) (w : Λ → ℝ) :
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

theorem identityProbe_shift {B K : Matrix ι ι ℂ} (hB : (B - K).PosSemidef)
    {t : ℝ} (ht : 0 ≤ t) :
    (B + (t : ℂ) • (1 : Matrix ι ι ℂ) - K).PosSemidef := by
  have h := hB.add ((Matrix.PosSemidef.one (n := ι) (R := ℂ)).smul ht)
  have hsmul : t • (1 : Matrix ι ι ℂ) = (t : ℂ) • (1 : Matrix ι ι ℂ) := by
    ext i j
    simp only [Matrix.smul_apply, Complex.real_smul, smul_eq_mul]
  rw [hsmul] at h
  convert h using 1 <;> abel

theorem identityProbe_scalarBlock {u : EuclideanSpace ℂ ι} (S : UnitSplit u)
    (A : matrixModel ι) (l r : Λ → ι → ℂ) (w : Λ → ℝ)
    (hA : (A.val - (1 + pairCovariance l r w 1)).PosSemidef) :
    1 + (matrixSesquilinear (pairCovariance l r w 1) (WithLp.ofLp u)
      (WithLp.ofLp u)).re ≤ (S.scalarBlock A.val).re := by
  let x := WithLp.ofLp u
  have h := (Complex.nonneg_iff.mp (hA.dotProduct_mulVec_nonneg x)).1
  have hu : ‖u‖ = 1 := by rw [← S.first_eq]; exact S.basis.orthonormal.1 _
  have hx : star x ⬝ᵥ x = 1 := by
    change star (WithLp.ofLp u) ⬝ᵥ WithLp.ofLp u = 1
    rw [dotProduct_comm, ← EuclideanSpace.inner_eq_star_dotProduct]
    simp [hu]
  rw [S.firstQuadratic]
  simp only [Matrix.sub_mulVec, dotProduct_sub, Matrix.add_mulVec, dotProduct_add,
    Matrix.one_mulVec, hx, Complex.sub_re, Complex.add_re, Complex.one_re] at h
  exact sub_nonneg.mp h

private theorem eigenvalue_le_value [Nonempty ι] (G : matrixModel ι) (p : ℝ)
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

private theorem identityProbe_aux (k : ℕ) :
    ∀ (ι : Type u) [Fintype ι] [DecidableEq ι], Fintype.card ι = k →
    ∀ (A : matrixModel ι) (l r : Λ → ι → ℂ) (w : Λ → ℝ),
      (∀ i, 0 ≤ w i) →
      (A.val - (1 + pairCovariance l r w 1)).PosSemidef →
      0 < coordinateEval A.val (pairPolynomial l r w) ∧
        (matrixGradient A.val (pairPolynomial l r w)).PosDef ∧
        ((coordinateEval A.val (pairPolynomial l r w)) • (1 : Matrix ι ι ℂ) -
          matrixGradient A.val (pairPolynomial l r w)).PosSemidef := by
  induction k using Nat.strong_induction_on with
  | h k ih =>
    intro ι _ _ hk A l r w hw hA
    by_cases h0 : k = 0
    · have : IsEmpty ι := Fintype.card_eq_zero_iff.mp (hk.trans h0)
      rw [pairedValue_empty]
      refine ⟨zero_lt_one, Matrix.posDef_iff_dotProduct_mulVec.mpr ⟨?_, ?_⟩,
        Matrix.posSemidef_iff_dotProduct_mulVec.mpr ⟨?_, ?_⟩⟩
      · exact Subsingleton.elim _ _
      · intro x hx
        exact (hx (Subsingleton.elim x 0)).elim
      · exact Subsingleton.elim _ _
      · intro x
        simp [dotProduct]
    · have hn : 0 < Fintype.card ι := by omega
      have : Nonempty ι := Fintype.card_pos_iff.mp hn
      let G := pairedGradientModel A l r w
      have recAt : ∀ (u : EuclideanSpace ℂ ι) (S : UnitSplit u) (t : ℝ), 0 ≤ t →
          let B := S.complementBlock A.val + (t : ℂ) • (1 : Matrix S.Rest S.Rest ℂ)
          let q := S.complementPolynomial l r w
          0 < coordinateEval B q ∧ (matrixGradient B q).PosDef ∧
            ((coordinateEval B q) • (1 : Matrix S.Rest S.Rest ℂ) -
              matrixGradient B q).PosSemidef := by
        intro u S t ht
        let B := S.complementBlock A.val
        have hc := S.identityProbe_card
        have hsmall : Fintype.card S.Rest < k := by omega
        have hherm : (B + (t : ℂ) • (1 : Matrix S.Rest S.Rest ℂ)).IsHermitian := by
          apply (S.complementBlock_hermitian A).add
          simp [Matrix.IsHermitian, Matrix.conjTranspose_smul]
        let B' : matrixModel S.Rest := ⟨B + (t : ℂ) • 1, hherm⟩
        exact ih _ hsmall S.Rest rfl B'
          (fun i => S.complementCoordinate (l i)) (fun i => S.complementCoordinate (r i))
          w hw (identityProbe_shift (S.identityProbe_compression A.val l r w hw hA) ht)
      have atZero (u : EuclideanSpace ℂ ι) (S : UnitSplit u) :
          let B := S.complementBlock A.val
          let q := S.complementPolynomial l r w
          0 < coordinateEval B q ∧ (matrixGradient B q).PosDef ∧
            ((coordinateEval B q) • (1 : Matrix S.Rest S.Rest ℂ) -
              matrixGradient B q).PosSemidef := by
        simpa only [Complex.ofReal_zero, zero_smul, add_zero] using recAt u S 0 le_rfl
      have hG : G.val.PosDef := by
        apply G.property.posDef_iff_eigenvalues_pos.mpr
        intro i
        let u := G.property.eigenvectorBasis i
        have hu : ‖u‖ = 1 := G.property.eigenvectorBasis.orthonormal.1 i
        let S := unitSplit u hu
        rw [G.property.eigenvalues_eq i]
        change 0 < (matrixSesquilinear (matrixGradient A.val (pairPolynomial l r w))
          (WithLp.ofLp u) (WithLp.ofLp u)).re
        rw [S.pairedGradient_diagonal A l r w]
        exact (Complex.pos_iff.mp (atZero u S).1).1
      obtain ⟨u,hu,_,_,hmax,hv,_⟩ := maxDirection A l r w
      let S := unitSplit u hu
      let L := fun i => S.complementCoordinate (l i)
      let R := fun i => S.complementCoordinate (r i)
      let B : matrixModel S.Rest := ⟨S.complementBlock A.val, S.complementBlock_hermitian A⟩
      let q := pairPolynomial L R w
      let Q := matrixGradient B.val q
      let D := schurOperators S l r w
      let z := S.lowerBlock A.val
      let a := S.scalarBlock A.val
      let t := (coordinateEval B.val q).re
      let p := coordinateEval A.val (pairPolynomial l r w)
      change (matrixLargestEigenvalue G : ℂ) = coordinateEval B.val q at hmax
      change D.v q B.val = Q *ᵥ z at hv
      have h := atZero u S
      change 0 < coordinateEval B.val q ∧ Q.PosDef ∧
        ((coordinateEval B.val q) • (1 : Matrix S.Rest S.Rest ℂ) - Q).PosSemidef at h
      have ht : 0 < t := (Complex.pos_iff.mp h.1).1
      have htq : (t : ℂ) = coordinateEval B.val q := by rw [← hmax]; simp [t, ← hmax]
      have htmax : matrixLargestEigenvalue G = t :=
        (congrArg Complex.re hmax : _ = t) |> fun e => by simpa only [Complex.ofReal_re] using e
      have hbound : (t • (1 : Matrix S.Rest S.Rest ℂ) - Q).PosSemidef := by
        have he : t • (1 : Matrix S.Rest S.Rest ℂ) =
            (coordinateEval B.val q) • (1 : Matrix S.Rest S.Rest ℂ) := by
          rw [← htq]
          ext i j
          simp only [Matrix.smul_apply, Complex.real_smul, smul_eq_mul]
        rw [he]
        exact h.2.2
      have hb := (schurSquare S l r w t ht hw B.val htq.symm h.2.1.posSemidef hbound).2
      let cov := matrixSesquilinear (pairCovariance l r w 1) (WithLp.ofLp u) (WithLp.ofLp u)
      change (t : ℂ)⁻¹ * (coordinateEval B.val (D.C q) - Matrix.trace (Q * D.J)) ≤ cov at hb
      have hbudget := (Complex.le_def.mp hb).1
      have hbudget' : (coordinateEval B.val (D.C q)).re - (Matrix.trace (Q * D.J)).re ≤
          t * cov.re := by
        simp only [← Complex.ofReal_inv, Complex.mul_re, Complex.ofReal_re,
          Complex.ofReal_im, zero_mul, sub_zero, Complex.sub_re] at hbudget
        rwa [← div_eq_inv_mul, div_le_iff₀ ht, mul_comm] at hbudget
      have ha := identityProbe_scalarBlock S A l r w hA
      change 1 + cov.re ≤ a.re at ha
      have hray (s : ℝ) (hs : 0 ≤ s) :
          0 < (coordinateEval (B.val + (s : ℂ) • (1 : Matrix S.Rest S.Rest ℂ)) q).re :=
        (Complex.pos_iff.mp (recAt u S s hs).1).1
      have hr := schurResidual (d := Fintype.card S.Rest) rfl D B L R w hw hray h.2.1 z hv
      have hz := (Complex.nonneg_iff.mp (h.2.1.posSemidef.dotProduct_mulVec_nonneg z)).1
      have hr0 : 0 ≤ preparedSchurResidual D B L R w z := by
        by_cases h2 : Fintype.card S.Rest ≤ 2
        · rw [hr.1 h2]
          exact hz
        · have hc : 3 ≤ Fintype.card S.Rest := by omega
          have h3 : (3 : ℝ) ≤ (Fintype.card S.Rest : ℝ) := by exact_mod_cast hc
          exact (div_nonneg hz (by linarith : 0 ≤ (Fintype.card S.Rest : ℝ) - 1)).trans (hr.2 hc)
      have hp := S.pairedValue_cofactor A l r w
      change p = D.cofactorRHS q a z B.val at hp
      have hreal := congrArg Complex.re hp
      change p.re = _ at hreal
      simp only [SchurOperators.cofactorRHS, Complex.sub_re, Complex.add_re, ← htq,
        Complex.mul_re, Complex.ofReal_re, Complex.ofReal_im, mul_zero, sub_zero] at hreal
      have hpr : p.re = a.re*t - (coordinateEval B.val (D.C q)).re +
          (Matrix.trace (Q*D.J)).re + preparedSchurResidual D B L R w z := by
        unfold preparedSchurResidual
        change _ = _ - _ + _ + (- (star z ⬝ᵥ Q *ᵥ z).re +
          2 * (star z ⬝ᵥ D.v q B.val).re - (D.S q B.val).re)
        rw [hreal]
        ring
      have hple : t ≤ p.re := by
        have hm := mul_le_mul_of_nonneg_right ha ht.le
        rw [hpr]
        nlinarith
      have hpim : p.im = 0 := by
        have hh := pairPolynomial_real l r w A
        have hi := congrArg Complex.im hh
        change (- p.im) = p.im at hi
        linarith
      have hpc : (p.re : ℂ) = p := by apply Complex.ext <;> simp [hpim]
      refine ⟨Complex.pos_iff.mpr ⟨ht.trans_le hple, hpim.symm⟩, hG, ?_⟩
      change (p • (1 : Matrix ι ι ℂ) - G.val).PosSemidef
      rw [← hpc]
      exact eigenvalue_le_value G p.re (htmax.trans_le hple)

/-- The paired determinant and its logarithmic identity-probe bound on the closed region. -/
theorem identityProbe (A : matrixModel ι) (l r : Λ → ι → ℂ) (w : Λ → ℝ)
    (hw : ∀ i, 0 ≤ w i) (hA : (A.val - (1 + pairCovariance l r w 1)).PosSemidef) :
    0 < coordinateEval A.val (pairPolynomial l r w) ∧
      (0 < Fintype.card ι →
        (matrixGradient A.val (pairPolynomial l r w)).PosDef ∧
        ((coordinateEval A.val (pairPolynomial l r w)) • (1 : Matrix ι ι ℂ) -
          matrixGradient A.val (pairPolynomial l r w)).PosSemidef) :=
  let h := identityProbe_aux (Fintype.card ι) ι rfl A l r w hw hA
  ⟨h.1, fun _ => h.2⟩


/-- A repeated nonzero rank-one pair reaches the closed probe boundary in dimension one. -/
theorem identityProbe_rankOneBoundary :
    let A : matrixModel (Fin 1) := ⟨1, Matrix.isHermitian_one⟩
    let l : Unit → Fin 1 → ℂ := fun _ _ => 1
    let w : Unit → ℝ := fun _ => 1
    A.val = 1 + pairCovariance l l w 1 ∧
      coordinateEval A.val (pairPolynomial l l w) = 1 ∧
      matrixGradient A.val (pairPolynomial l l w) = 1 := by
  let A : matrixModel (Fin 1) := ⟨1, Matrix.isHermitian_one⟩
  let l : Unit → Fin 1 → ℂ := fun _ _ => 1
  let w : Unit → ℝ := fun _ => 1
  have hd := (rankOneAffine (l ()) (l ())).2 []
  change directional (rankOneMatrix (l ()) (l ()))
    (directional (rankOneMatrix (l ()) (l ())) coordinateDeterminant) = 0 at hd
  have hpair : pairPolynomial l l w = coordinateDeterminant := by
    unfold pairPolynomial
    generalize (Finset.univ : Finset Unit).toList = labels
    induction labels with
    | nil => rfl
    | cons i tail ih =>
      cases i
      change pairStep (l ()) (l ()) (w ()) (pairPolynomialOn tail l l w) = _
      rw [ih]
      simp only [pairStep, hd, mul_zero, sub_zero]
  refine ⟨?_, ?_, ?_⟩
  · simp [pairCovariance]
  · rw [hpair, coordinateDeterminant_eval]
    exact Matrix.det_one
  · rw [hpair]
    ext i j
    fin_cases i
    fin_cases j
    simp [matrixGradient, coordinateDeterminant, Matrix.det_fin_one, Matrix.mvPolynomialX,
      coordinateEval]

/-- In size zero the paired polynomial has value one, with arbitrary labels and weights. -/
theorem identityProbe_empty {Λ : Type*} [Fintype Λ] (A : matrixModel (Fin 0))
    (l r : Λ → Fin 0 → ℂ) (w : Λ → ℝ) :
    coordinateEval A.val (pairPolynomial l r w) = 1 :=
  pairedValue_empty A l r w

end
end AnisotropicBarriers
