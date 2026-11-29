import MatrixDiscrepancyUnitLineSplitAndProjectedPairs
import MatrixDiscrepancyCovarianceSquareAndCompression
import MatrixDiscrepancySchurDerivativeOperatorInterface

open Matrix
open scoped BigOperators ComplexOrder

namespace AnisotropicBarriers
noncomputable section
local instance (α : Type*) : DecidableEq α := Classical.decEq α

variable {ι Λ : Type*} [Fintype ι] [DecidableEq ι] [Fintype Λ]

/-- The budget remains valid after projection of every pair. -/
theorem scalarCompress_covariance (l r : Λ → ι → ℂ) (w : Λ → ℝ)
    (hw : ∀ i, 0 ≤ w i) (e : ι → ℂ) (he : star e ⬝ᵥ e = 1)
    (hbudget : (1 - pairCovariance l r w 1).PosSemidef) :
    (1 - pairCovariance (fun i => unitComplement e *ᵥ l i)
      (fun i => unitComplement e *ᵥ r i) w 1).PosSemidef := by
  let P := unitComplement e
  have h₁ := covarianceUnitCompression l r w hw e he
  have h₂ := hbudget.conjTranspose_mul_mul_same P
  have h₃ := (unitComplement_properties e he).2
  have heq : (1 - Pᴴ * P) + Pᴴ * (1 - pairCovariance l r w 1) * P +
      (Pᴴ * pairCovariance l r w 1 * P -
        pairCovariance (fun i => P *ᵥ l i) (fun i => P *ᵥ r i) w 1) =
      1 - pairCovariance (fun i => P *ᵥ l i) (fun i => P *ᵥ r i) w 1 := by
    noncomm_ring
  rw [← heq]
  exact (h₃.add h₂).add h₁

/-- The columns of the adapted unitary basis indexed by its orthogonal complement. -/
def UnitSplit.complementColumns {u : EuclideanSpace ℂ ι} (S : UnitSplit u) :
    Matrix ι S.Rest ℂ := fun i j => S.changeOfBasis i j.val

theorem UnitSplit.complementColumns_isometry {u : EuclideanSpace ℂ ι} (S : UnitSplit u) :
    S.complementColumnsᴴ * S.complementColumns = 1 := by
  ext i j
  have h := congrArg (fun A : Matrix S.indices S.indices ℂ => A i.val j.val)
    S.changeOfBasis_unitary_left
  change (S.changeOfBasisᴴ * S.changeOfBasis) i.val j.val = _
  have hval : (i.val = j.val) ↔ i = j := Subtype.ext_iff.symm
  simpa only [Matrix.one_apply, hval] using h

theorem UnitSplit.complementColumns_projection {u : EuclideanSpace ℂ ι} (S : UnitSplit u) :
    S.complementColumns * S.complementColumnsᴴ = unitComplement (WithLp.ofLp u) := by
  ext i j
  have h := congrArg (fun A : Matrix ι ι ℂ => A i j) S.changeOfBasis_unitary_right
  change (∑ k : S.indices, S.changeOfBasis i k * star (S.changeOfBasis j k)) =
    (1 : Matrix ι ι ℂ) i j at h
  rw [Fintype.sum_eq_add_sum_subtype_ne _ S.first] at h
  change (∑ k : S.Rest, S.changeOfBasis i k.val * star (S.changeOfBasis j k.val)) =
    (1 : Matrix ι ι ℂ) i j - (WithLp.ofLp u) i * star ((WithLp.ofLp u) j)
  rw [S.changeOfBasis_first, S.changeOfBasis_first] at h
  exact eq_sub_of_add_eq' h

theorem UnitSplit.complementColumns_mul_coordinate {u : EuclideanSpace ℂ ι} (S : UnitSplit u)
    (v : ι → ℂ) :
    S.complementColumns *ᵥ S.complementCoordinate v = unitComplement (WithLp.ofLp u) *ᵥ v := by
  change S.complementColumns *ᵥ (S.complementColumnsᴴ *ᵥ v) = _
  rw [Matrix.mulVec_mulVec, S.complementColumns_projection]

omit [DecidableEq ι] in
/-- Embedding a family transports its covariance and pulls the probe back by congruence. -/
theorem scalarCompress_covariance_transport {κ : Type*} [Fintype κ] (Q : Matrix ι κ ℂ) (l r : Λ → κ → ℂ)
    (w : Λ → ℝ) (G : Matrix ι ι ℂ) :
    pairCovariance (fun i => Q *ᵥ l i) (fun i => Q *ᵥ r i) w G =
      Q * pairCovariance l r w (Qᴴ * G * Q) * Qᴴ := by
  have form (x y : κ → ℂ) :
      matrixSesquilinear (Qᴴ * G * Q) x y = matrixSesquilinear G (Q *ᵥ x) (Q *ᵥ y) := by
    simp only [matrixSesquilinear, Matrix.star_mulVec, dotProduct_mulVec, Matrix.vecMul_vecMul]
  simp only [pairCovariance, Matrix.mul_sum, Matrix.sum_mul, Matrix.mul_smul, Matrix.smul_mul,
    Matrix.mul_sub, Matrix.sub_mul, Matrix.mul_add, Matrix.add_mul, form, rankOneMatrix,
    Matrix.mul_vecMulVec, Matrix.vecMulVec_mul, Matrix.star_mulVec]



theorem UnitSplit.complementCoordinate_covariance {u : EuclideanSpace ℂ ι} (S : UnitSplit u)
    (l r : Λ → ι → ℂ) (w : Λ → ℝ) :
    S.complementBlock (pairCovariance
      (fun i => unitComplement (WithLp.ofLp u) *ᵥ l i)
      (fun i => unitComplement (WithLp.ofLp u) *ᵥ r i) w 1) =
      pairCovariance (fun i => S.complementCoordinate (l i))
        (fun i => S.complementCoordinate (r i)) w 1 := by
  let Q := S.complementColumns
  let C := pairCovariance (fun i => S.complementCoordinate (l i))
    (fun i => S.complementCoordinate (r i)) w 1
  have hQ : Qᴴ * Q = 1 := S.complementColumns_isometry
  have hK : pairCovariance (fun i => unitComplement (WithLp.ofLp u) *ᵥ l i)
      (fun i => unitComplement (WithLp.ofLp u) *ᵥ r i) w 1 = Q * C * Qᴴ := by
    simpa only [Q, C, Matrix.mul_one, S.complementColumns_isometry,
      S.complementColumns_mul_coordinate] using
      scalarCompress_covariance_transport Q (fun i => S.complementCoordinate (l i))
        (fun i => S.complementCoordinate (r i)) w 1
  rw [hK]
  change Qᴴ * (Q * C * Qᴴ) * Q = C
  calc
    Qᴴ * (Q * C * Qᴴ) * Q = (Qᴴ * Q) * C * (Qᴴ * Q) := by simp only [Matrix.mul_assoc]
    _ = C := by rw [hQ, Matrix.one_mul, Matrix.mul_one]

/-- The covariance budget in the actual smaller matrix algebra. -/
theorem scalarCompress_complement_covariance {u : EuclideanSpace ℂ ι} (S : UnitSplit u)
    (l r : Λ → ι → ℂ) (w : Λ → ℝ) (hw : ∀ i, 0 ≤ w i)
    (he : star (WithLp.ofLp u) ⬝ᵥ WithLp.ofLp u = 1)
    (hbudget : (1 - pairCovariance l r w 1).PosSemidef) :
    (1 - pairCovariance (fun i => S.complementCoordinate (l i))
      (fun i => S.complementCoordinate (r i)) w 1).PosSemidef := by
  let K := pairCovariance (fun i => unitComplement (WithLp.ofLp u) *ᵥ l i)
    (fun i => unitComplement (WithLp.ofLp u) *ᵥ r i) w 1
  have hamb : (1 - K).PosSemidef := scalarCompress_covariance l r w hw _ he hbudget
  have h := hamb.conjTranspose_mul_mul_same S.complementColumns
  rw [Matrix.mul_sub, Matrix.sub_mul, Matrix.mul_one, S.complementColumns_isometry] at h
  rw [← S.complementCoordinate_covariance l r w]
  exact h

/-- The off-diagonal vector of a scalar matrix is zero for every unit split. -/
theorem scalarCompress_lower_scalar {u : EuclideanSpace ℂ ι} (S : UnitSplit u) (x : ℂ) :
    S.lowerBlock (x • (1 : Matrix ι ι ℂ)) = 0 := by
  ext j
  simp only [UnitSplit.lowerBlock, UnitSplit.adapted, Matrix.mul_smul, Matrix.smul_mul,
    Matrix.mul_one, S.changeOfBasis_unitary_left, Matrix.smul_apply, Pi.zero_apply,
    Matrix.one_apply, if_neg j.property, smul_eq_mul, mul_zero]

/-- If one scalar member vanishes in each pair, the genuine Schur correction is zero. -/
theorem scalarCompress_J_zero {n : Type*} [Fintype n] [DecidableEq n]
    (D : SchurOperators n Λ) (h : ∀ i, D.alpha i = 0 ∨ D.delta i = 0) :
    (∀ i, D.h i = 0 ∨ D.k i = 0) ∧ D.J = 0 := by
  have hv (i : Λ) : D.h i = 0 ∨ D.k i = 0 := by
    rcases h i with ha | hd
    · left
      ext j
      simp [SchurOperators.h, ha]
    · right
      ext j
      simp [SchurOperators.k, hd]
  refine ⟨hv, ?_⟩
  unfold SchurOperators.J
  apply Finset.sum_eq_zero
  intro i hi
  rcases hv i with hh | hk
  · ext a b
    simp [Matrix.vecMulVec, hh]
  · ext a b
    simp [Matrix.vecMulVec, hk]

/-- Vectors on opposite bipartite sides are orthogonal. -/
theorem scalarCompress_disjoint_dot {L R : Type*} [Fintype L] [Fintype R]
    (u v : L ⊕ R → ℂ) (hu : ∀ b : R, u (Sum.inr b) = 0)
    (hv : ∀ a : L, v (Sum.inl a) = 0) : star u ⬝ᵥ v = 0 := by
  simp [dotProduct, Fintype.sum_sum_type, hu, hv]

/-- For a line in the left block, right vectors are fixed and left vectors stay left. -/
theorem scalarCompress_cross_left {L R : Type*} [Fintype L] [Fintype R]
    [DecidableEq L] [DecidableEq R] (e l r : L ⊕ R → ℂ)
    (he : ∀ b : R, e (Sum.inr b) = 0)
    (hl : ∀ b : R, l (Sum.inr b) = 0)
    (hr : ∀ a : L, r (Sum.inl a) = 0) :
    (∀ b : R, (unitComplement e *ᵥ l) (Sum.inr b) = 0) ∧
    unitComplement e *ᵥ r = r := by
  refine ⟨?_, unitComplement_orthogonal e r (scalarCompress_disjoint_dot e r he hr)⟩
  intro b
  simp [unitComplement_apply, hl b, he b]

/-- For a line in the right block, left vectors are fixed and right vectors stay right. -/
theorem scalarCompress_cross_right {L R : Type*} [Fintype L] [Fintype R]
    [DecidableEq L] [DecidableEq R] (e l r : L ⊕ R → ℂ)
    (he : ∀ a : L, e (Sum.inl a) = 0)
    (hl : ∀ b : R, l (Sum.inr b) = 0)
    (hr : ∀ a : L, r (Sum.inl a) = 0) :
    unitComplement e *ᵥ l = l ∧
    (∀ a : L, (unitComplement e *ᵥ r) (Sum.inl a) = 0) := by
  have heo : star e ⬝ᵥ l = 0 := by
    have h := scalarCompress_disjoint_dot l e hl he
    rw [← star_dot_symm] at h
    exact star_eq_zero.mp h
  refine ⟨unitComplement_orthogonal e l heo, ?_⟩
  intro a
  simp [unitComplement_apply, hr a, he a]

 
theorem scalarCompress_schur_left {L R : Type*} [Fintype L] [Fintype R]
    [DecidableEq L] [DecidableEq R] {u : EuclideanSpace ℂ (L ⊕ R)} (S : UnitSplit u)
    (l r : Λ → L ⊕ R → ℂ) (w : Λ → ℝ)
    (hu : ∀ b : R, (WithLp.ofLp u) (Sum.inr b) = 0)
    (hr : ∀ i a, r i (Sum.inl a) = 0) :
    (∀ i, (schurOperators S l r w).h i = 0 ∨ (schurOperators S l r w).k i = 0) ∧
    (schurOperators S l r w).J = 0 := by
  apply scalarCompress_J_zero
  intro i
  right
  change S.scalarCoordinate (r i) = 0
  rw [S.scalarCoordinate_eq]
  exact scalarCompress_disjoint_dot (WithLp.ofLp u) (r i) hu (hr i)

 
theorem scalarCompress_schur_right {L R : Type*} [Fintype L] [Fintype R]
    [DecidableEq L] [DecidableEq R] {u : EuclideanSpace ℂ (L ⊕ R)} (S : UnitSplit u)
    (l r : Λ → L ⊕ R → ℂ) (w : Λ → ℝ)
    (hu : ∀ a : L, (WithLp.ofLp u) (Sum.inl a) = 0)
    (hl : ∀ i b, l i (Sum.inr b) = 0) :
    (∀ i, (schurOperators S l r w).h i = 0 ∨ (schurOperators S l r w).k i = 0) ∧
    (schurOperators S l r w).J = 0 := by
  apply scalarCompress_J_zero
  intro i
  left
  change S.scalarCoordinate (l i) = 0
  rw [S.scalarCoordinate_eq]
  have h := scalarCompress_disjoint_dot (l i) (WithLp.ofLp u) (hl i) hu
  rw [← star_dot_symm] at h
  exact star_eq_zero.mp h

/-- Compression along a unit line in either bipartite side retains the real
paired data, its covariance budget, and the exact scalar-point Schur simplification. -/
theorem scalarCompress {L R : Type*} [Fintype L] [Fintype R]
    [DecidableEq L] [DecidableEq R] (u : EuclideanSpace ℂ (L ⊕ R)) (hu : ‖u‖ = 1)
    (l r : Λ → L ⊕ R → ℂ) (w : Λ → ℝ) (hw : ∀ i, 0 ≤ w i)
    (hl : ∀ i b, l i (Sum.inr b) = 0) (hr : ∀ i a, r i (Sum.inl a) = 0)
    (hside : (∀ b : R, (WithLp.ofLp u) (Sum.inr b) = 0) ∨
      (∀ a : L, (WithLp.ofLp u) (Sum.inl a) = 0))
    (hbudget : (1 - pairCovariance l r w 1).PosSemidef) (x : ℂ) :
    let e := WithLp.ofLp u
    let S := unitSplit u hu
    (1 - pairCovariance (fun i => unitComplement e *ᵥ l i)
      (fun i => unitComplement e *ᵥ r i) w 1).PosSemidef ∧
    (1 - pairCovariance (fun i => S.complementCoordinate (l i))
      (fun i => S.complementCoordinate (r i)) w 1).PosSemidef ∧
    (∀ i, (∀ b : R, (unitComplement e *ᵥ l i) (Sum.inr b) = 0) ∧
      (∀ a : L, (unitComplement e *ᵥ r i) (Sum.inl a) = 0)) ∧
    S.lowerBlock (x • (1 : Matrix (L ⊕ R) (L ⊕ R) ℂ)) = 0 ∧
    (∀ i, (schurOperators S l r w).h i = 0 ∨ (schurOperators S l r w).k i = 0) ∧
    (schurOperators S l r w).J = 0 := by
  dsimp only
  have he : star (WithLp.ofLp u) ⬝ᵥ WithLp.ofLp u = 1 := by
    have h : inner ℂ u u = 1 := by rw [inner_self_eq_norm_sq_to_K, hu]; simp
    rw [EuclideanSpace.inner_eq_star_dotProduct, dotProduct_comm] at h
    exact h
  have hcross : ∀ i, (∀ b : R, (unitComplement (WithLp.ofLp u) *ᵥ l i) (Sum.inr b) = 0) ∧
      (∀ a : L, (unitComplement (WithLp.ofLp u) *ᵥ r i) (Sum.inl a) = 0) := by
    intro i
    rcases hside with hleft | hright
    · obtain ⟨ha, hb⟩ := scalarCompress_cross_left (WithLp.ofLp u) (l i) (r i) hleft (hl i) (hr i)
      exact ⟨ha, fun a => by rw [hb]; exact hr i a⟩
    · obtain ⟨ha, hb⟩ := scalarCompress_cross_right (WithLp.ofLp u) (l i) (r i) hright (hl i) (hr i)
      exact ⟨fun b => by rw [ha]; exact hl i b, hb⟩
  have hj : (∀ i, (schurOperators (unitSplit u hu) l r w).h i = 0 ∨
      (schurOperators (unitSplit u hu) l r w).k i = 0) ∧
      (schurOperators (unitSplit u hu) l r w).J = 0 := by
    rcases hside with hleft | hright
    · exact scalarCompress_schur_left (unitSplit u hu) l r w hleft hr
    · exact scalarCompress_schur_right (unitSplit u hu) l r w hright hl
  exact ⟨scalarCompress_covariance l r w hw (WithLp.ofLp u) he hbudget,
    scalarCompress_complement_covariance (unitSplit u hu) l r w hw he hbudget, hcross,
    scalarCompress_lower_scalar (unitSplit u hu) x, hj⟩

/-- A projected member can vanish: the chosen unit line itself is annihilated. -/
theorem scalarCompress_line_zero (u : EuclideanSpace ℂ ι) (hu : ‖u‖ = 1) :
    unitComplement (WithLp.ofLp u) *ᵥ WithLp.ofLp u = 0 := by
  apply unitComplement_self
  have h : inner ℂ u u = 1 := by rw [inner_self_eq_norm_sq_to_K, hu]; simp
  rw [EuclideanSpace.inner_eq_star_dotProduct, dotProduct_comm] at h
  exact h

/-- The deleted line also has zero coordinates in the smaller space. -/
theorem scalarCompress_line_coordinate_zero (u : EuclideanSpace ℂ ι) (hu : ‖u‖ = 1)
    (S : UnitSplit u) : S.complementCoordinate (WithLp.ofLp u) = 0 := by
  have h := congrArg (fun v => S.complementColumnsᴴ *ᵥ v)
    (S.complementColumns_mul_coordinate (WithLp.ofLp u))
  change S.complementColumnsᴴ *ᵥ (S.complementColumns *ᵥ S.complementCoordinate _) =
    S.complementColumnsᴴ *ᵥ (unitComplement _ *ᵥ WithLp.ofLp u) at h
  rwa [Matrix.mulVec_mulVec, S.complementColumns_isometry, Matrix.one_mulVec,
    scalarCompress_line_zero u hu, Matrix.mulVec_zero] at h

/-- The one-dimensional split is legitimate and leaves an empty complement. -/
theorem scalarCompress_one_dimension : ∃ (u : EuclideanSpace ℂ (Fin 1)) (hu : ‖u‖ = 1),
    IsEmpty (unitSplit u hu).Rest := by
  let u := EuclideanSpace.basisFun (Fin 1) ℂ 0
  have hu : ‖u‖ = 1 := (EuclideanSpace.basisFun (Fin 1) ℂ).orthonormal.norm_eq_one 0
  exact ⟨u, hu, (unitSplit u hu).rest_empty_of_card_one (by simp)⟩

end
end AnisotropicBarriers
