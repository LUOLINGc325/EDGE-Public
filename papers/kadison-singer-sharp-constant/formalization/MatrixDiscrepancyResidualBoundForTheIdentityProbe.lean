import MatrixDiscrepancySharpFormContractionBound
import MatrixDiscrepancyGradientRangeUnderContractions
import MatrixDiscrepancyPositivePseudoinverseAndRange
import MatrixDiscrepancyFirstWedgeDerivativeIdentity
import MatrixDiscrepancySecondWedgeDerivativeIdentity
import MatrixDiscrepancyThirdWedgeDerivativeIdentity
import MatrixDiscrepancyLiftedCompressionEntersTheCone
import MatrixDiscrepancyLiftedDerivativeAndBlockTransport
import MatrixDiscrepancyMaximumGradientDirectionInASchurSplit

open Matrix
open scoped ComplexOrder BigOperators
namespace AnisotropicBarriers.ResidualRelabel
noncomputable section

def MixedDeterminantContractionStatement : Prop :=
  ∀ {d n : ℕ} (T : List (Matrix (Fin d) (Fin d) ℂ)),
    T.length+(n+3)=d → (∀ A∈T, A.PosSemidef) →
    ∀ C : coneModel (Fin d),
      C.polynomial=iteratedDirectional T coordinateDeterminant →
      C.direction=determinantDirection →
      ∀ X : matrixModel (Fin d), X∈hyperbolicOpenCone C →
        ∀ M : Fin d → Matrix (Fin d) (Fin d) ℂ,
          let H : matrixModel (Fin d) :=
            ⟨matrixGradient X.val C.polynomial,matrixGradient_isHermitian X C.polynomial C.realRestriction⟩
          let v := formSecondVector T X.val M
          H.val.PosSemidef ∧ v∈LinearMap.range H.val.mulVecLin ∧
            (formThirdScalar T X.val M).re ≤ (n+1:ℝ)/(n+2:ℝ)*(star v ⬝ᵥ mpInverse H *ᵥ v).re

variable {ι κ : Type*} [Fintype ι] [DecidableEq ι] [Fintype κ] [DecidableEq κ]

private def model (e : ι ≃ κ) (A : matrixModel ι) : matrixModel κ :=
  ⟨Matrix.reindex e e A.val, A.property.reindex e⟩

private theorem model_back (e : ι ≃ κ) (Y : matrixModel κ) : model e (model e.symm Y) = Y := by
  apply Subtype.ext
  ext i j
  simp [model,Matrix.reindex_apply]

private theorem line (e : ι ≃ κ) (p : CoordinatePolynomial ι) (A E : matrixModel ι) :
    realCoordinateLine (MvPolynomial.rename (e.prodCongr e) p) (model e A) (model e E) =
      realCoordinateLine p A E := by
  have h : coordinateLine (model e A).val (model e E).val (MvPolynomial.rename (e.prodCongr e) p) =
      coordinateLine A.val E.val p := by
    apply Polynomial.funext
    intro t
    rw [coordinateLine_eval,coordinateLine_eval]
    exact coordinateEval_reindex e (A.val + t • E.val) p
  ext k
  rw [realCoordinateLine_coeff,realCoordinateLine_coeff,h]

private def cone (e : ι ≃ κ) (C : coneModel ι) : coneModel κ where
  polynomial := MvPolynomial.rename (e.prodCongr e) C.polynomial
  degree := C.degree
  direction := model e C.direction
  homogeneous := C.homogeneous.rename_isHomogeneous
  direction_positive := by
    change 0 < (coordinateEval (Matrix.reindex e e C.direction.val) _).re
    rw [coordinateEval_reindex]
    exact C.direction_positive
  realRestriction := by
    intro Y
    rw [← model_back e Y]
    change star (coordinateEval (Matrix.reindex e e (model e.symm Y).val) _) =
      coordinateEval (Matrix.reindex e e (model e.symm Y).val) _
    rw [coordinateEval_reindex]
    exact C.realRestriction _
  line_splits := by
    intro Y
    rw [← model_back e Y,line]
    exact C.line_splits _

private theorem point (e : ι ≃ κ) (C : coneModel ι) (X : matrixModel ι)
    (hx : X ∈ hyperbolicOpenCone C) : model e X ∈ hyperbolicOpenCone (cone e C) := by
  rw [mem_hyperbolicOpenCone_iff] at hx ⊢
  change ∀ t ∈ (realCoordinateLine (MvPolynomial.rename (e.prodCongr e) C.polynomial)
    (model e X) (model e C.direction)).roots, t < 0
  rwa [line]

private theorem mixed (e : ι ≃ κ) (T : List (Matrix ι ι ℂ)) :
    iteratedDirectional (T.map (Matrix.reindex e e)) coordinateDeterminant =
      MvPolynomial.rename (e.prodCongr e) (iteratedDirectional T coordinateDeterminant) := by
  induction T with
  | nil => exact (coordinateDeterminant_reindex e).symm
  | cons H T ih => simp only [List.map_cons,iteratedDirectional_cons,ih,directional_reindex]

private theorem pinv (e : ι ≃ κ) (H : matrixModel ι) :
    mpInverse (model e H) = Matrix.reindex e e (mpInverse H) := by
  let f := Matrix.reindexAlgEquiv ℂ ℂ e
  change mpInverse (model e H) = f (mpInverse H)
  apply hermitian_pseudoinverse_unique (model e H).val
    (mpInverse (model e H)) (f (mpInverse H))
    (mpInverse_mul_self_mul _) (mpInverse_self_mul_self _)
  · change f H.val * f (mpInverse H) * f H.val = f H.val
    rw [← map_mul,← map_mul,mpInverse_mul_self_mul]
  · change f (mpInverse H) * f H.val * f (mpInverse H) = f (mpInverse H)
    rw [← map_mul,← map_mul,mpInverse_self_mul_self]
  · exact mpInverse_commute _
  · change f H.val * f (mpInverse H) = f (mpInverse H) * f H.val
    rw [← map_mul,← map_mul,mpInverse_commute]
  · exact mpInverse_projection_hermitian _
  · change (f H.val * f (mpInverse H)).IsHermitian
    rw [← map_mul]
    exact (mpInverse_projection_hermitian H).reindex e

omit [DecidableEq ι] [DecidableEq κ] in
private theorem mulVec (e : ι ≃ κ) (A : Matrix ι ι ℂ) (v : ι → ℂ) :
    Matrix.reindex e e A *ᵥ (v ∘ e.symm) = (A *ᵥ v) ∘ e.symm := by
  have h := Matrix.submatrix_mulVec_equiv A (v ∘ e.symm) e.symm e.symm
  simpa [Function.comp_def] using h

private theorem energy (e : ι ≃ κ) (H : matrixModel ι) (v : ι → ℂ) :
    star (v ∘ e.symm) ⬝ᵥ (mpInverse (model e H)) *ᵥ (v ∘ e.symm) =
      star v ⬝ᵥ (mpInverse H) *ᵥ v := by
  rw [pinv,mulVec]
  exact comp_equiv_dotProduct_comp_equiv (star v) (mpInverse H *ᵥ v) e.symm

 
def vector (X : Matrix ι ι ℂ) (p : CoordinatePolynomial ι) (M : ι → Matrix ι ι ℂ) : ι → ℂ :=
  fun a => ∑ b, matrixGradient X (directional (M b) p) a b

def scalar (X : Matrix ι ι ℂ) (p : CoordinatePolynomial ι) (M : ι → Matrix ι ι ℂ) : ℂ :=
  ∑ a, ∑ b, matrixGradient X (directional (M a)ᴴ (directional (M b) p)) a b

private def fam (e : ι ≃ κ) (M : ι → Matrix ι ι ℂ) (b : κ) :=
  Matrix.reindex e e (M (e.symm b))

private theorem vFin {l : ℕ} (e : ι ≃ Fin l) (T : List (Matrix ι ι ℂ))
    (X : Matrix ι ι ℂ) (M : ι → Matrix ι ι ℂ) :
    formSecondVector (T.map (Matrix.reindex e e)) (Matrix.reindex e e X) (fam e M) =
      vector X (iteratedDirectional T coordinateDeterminant) M ∘ e.symm := by
  funext a
  rw [formSecondVector_apply]
  unfold vector fam
  simp only [Function.comp_apply,mixed,directional_reindex,matrixGradient_relabel]
  exact Fintype.sum_equiv e.symm _ _ (fun b => rfl)

private theorem sFin {l : ℕ} (e : ι ≃ Fin l) (T : List (Matrix ι ι ℂ))
    (X : Matrix ι ι ℂ) (M : ι → Matrix ι ι ℂ) :
    formThirdScalar (T.map (Matrix.reindex e e)) (Matrix.reindex e e X) (fam e M) =
      scalar X (iteratedDirectional T coordinateDeterminant) M := by
  unfold formThirdScalar scalar fam
  simp only [mixed,conjTranspose_reindex,directional_reindex,matrixGradient_relabel]
  refine Fintype.sum_equiv e.symm _ _ (fun a => ?_)
  refine Fintype.sum_equiv e.symm _ _ (fun b => ?_)
  rw [directional_comm (M (e.symm b)) (M (e.symm a))ᴴ]
  rfl

/-- Transport the contraction to arbitrary finite coordinates, including its range and singular energy conclusions. -/
theorem contraction_finite (hContraction : MixedDeterminantContractionStatement) {n : ℕ}
    (T : List (Matrix ι ι ℂ)) (hlen : T.length+(n+3)=Fintype.card ι)
    (hPSD : ∀ A∈T, A.PosSemidef) (C : coneModel ι)
    (hp : C.polynomial=iteratedDirectional T coordinateDeterminant) (hd : C.direction=determinantDirection)
    (X : matrixModel ι) (hx : X ∈ hyperbolicOpenCone C) (M : ι → Matrix ι ι ℂ) :
    let H : matrixModel ι := ⟨matrixGradient X.val C.polynomial,
      matrixGradient_isHermitian X C.polynomial C.realRestriction⟩
    let v := vector X.val C.polynomial M
    H.val.PosSemidef ∧ v ∈ LinearMap.range H.val.mulVecLin ∧
      (scalar X.val C.polynomial M).re ≤ (n+1:ℝ)/(n+2:ℝ) * (star v ⬝ᵥ mpInverse H *ᵥ v).re := by
  let e := Fintype.equivFin ι
  let H : matrixModel ι := ⟨matrixGradient X.val C.polynomial,
    matrixGradient_isHermitian X C.polynomial C.realRestriction⟩
  let Y := model e X
  let K := cone e C
  let H' : matrixModel (Fin (Fintype.card ι)) := ⟨matrixGradient Y.val K.polynomial,
    matrixGradient_isHermitian Y K.polynomial K.realRestriction⟩
  have hh : H' = model e H := Subtype.ext (matrixGradient_relabel e X.val C.polynomial)
  have hk : K.polynomial=iteratedDirectional (T.map (Matrix.reindex e e)) coordinateDeterminant := by
    change MvPolynomial.rename (e.prodCongr e) C.polynomial = _
    rw [hp,mixed]
  have he : K.direction=determinantDirection := by
    change model e C.direction=determinantDirection
    rw [hd]
    apply Subtype.ext
    exact map_one (Matrix.reindexAlgEquiv ℂ ℂ e)
  have hpos (A) (hA : A∈T.map (Matrix.reindex e e)) : A.PosSemidef := by
    obtain ⟨B,hB,rfl⟩ := List.mem_map.mp hA
    exact (hPSD B hB).submatrix e.symm
  let v := vector X.val C.polynomial M
  let v' := formSecondVector (T.map (Matrix.reindex e e)) Y.val (fam e M)
  have hv : v' = v ∘ e.symm := by
    dsimp only [v]
    rw [hp]
    exact vFin e T X.val M
  have hs : formThirdScalar (T.map (Matrix.reindex e e)) Y.val (fam e M) =
      scalar X.val C.polynomial M := by rw [hp]; exact sFin e T X.val M
  have hc := hContraction (T.map (Matrix.reindex e e)) (by simpa using hlen) hpos K hk he Y (point e C X hx) (fam e M)
  change H'.val.PosSemidef ∧ v' ∈ LinearMap.range H'.val.mulVecLin ∧
    (formThirdScalar (T.map (Matrix.reindex e e)) Y.val (fam e M)).re ≤
      (n+1:ℝ)/(n+2:ℝ) * (star v' ⬝ᵥ mpInverse H' *ᵥ v').re at hc
  rw [hh,hv,hs,energy] at hc
  refine ⟨(Matrix.posSemidef_submatrix_equiv e.symm).mp hc.1, ?_, hc.2.2⟩
  obtain ⟨w,hw⟩ := hc.2.1
  refine ⟨w ∘ e,?_⟩
  change H.val *ᵥ (w ∘ e) = v
  change Matrix.reindex e e H.val *ᵥ w = v ∘ e.symm at hw
  have hcomp : (w ∘ e) ∘ e.symm = w := funext (fun i => by simp)
  have h := mulVec e H.val (w ∘ e)
  rw [hcomp,hw] at h
  funext i
  simpa only [Function.comp_apply,Equiv.symm_apply_apply] using congrFun h.symm (e i)

variable {Λ : Type*} [Fintype Λ] [DecidableEq Λ]

 
theorem lift (hContraction : MixedDeterminantContractionStatement) {n : ℕ} (hcard : Fintype.card ι = n+3)
    (B : matrixModel ι) (l r : Λ → ι → ℂ) (w : Λ → ℝ) (hw : ∀ i, 0 ≤ w i)
    (hray : ∀ t : ℝ, 0 ≤ t → 0 < (coordinateEval
      (B.val + (t : ℂ) • (1 : Matrix ι ι ℂ)) (pairPolynomial l r w)).re)
    (D : SchurOperators ι Λ) :
    (liftGradientModel B l r w).val.PosSemidef ∧
    (liftContractionScalar l r w B.val D.M).re ≤ (n+1:ℝ)/(n+2:ℝ) *
      matrixQuadratic (mpInverse (liftGradientModel B l r w))
        (WithLp.toLp 2 (Sum.elim (D.v (pairPolynomial l r w) B.val) (0 : Λ → ℂ))) := by
  letI : Nonempty ι := Fintype.card_pos_iff.mp (by omega)
  let T := Finset.univ.toList.map (liftDirection l r w)
  let X : matrixModel (ι ⊕ Λ) := ⟨liftPoint B.val l r w,liftPoint_hermitian B l r w⟩
  obtain ⟨_,K,hK,_,hd,hx⟩ := liftConeRay B l r w hw hray
  have ht : T.length+(n+3) = Fintype.card (ι ⊕ Λ) := by
    simp [T,Fintype.card_sum,hcard,Nat.add_comm]
  have hp (A) (ha : A∈T) : A.PosSemidef := by
    obtain ⟨i,_,rfl⟩ := List.mem_map.mp ha
    exact liftDirection_positive l r w i
  have hc := contraction_finite hContraction T ht hp K hK hd X hx (liftDirectionFamily D.M)
  let H : matrixModel (ι ⊕ Λ) := ⟨matrixGradient X.val K.polynomial,
    matrixGradient_isHermitian X K.polynomial K.realRestriction⟩
  have he : H = liftGradientModel B l r w := by
    apply Subtype.ext
    change matrixGradient X.val K.polynomial = _
    rw [hK]
    rfl
  let v := vector X.val K.polynomial (liftDirectionFamily D.M)
  have hv : v = Sum.elim (D.v (pairPolynomial l r w) B.val) (0 : Λ → ℂ) := by
    change vector X.val K.polynomial (liftDirectionFamily D.M) = _
    rw [hK]
    change liftContractionVector l r w B.val D.M = _
    funext i
    cases i with
    | inl a => exact liftSchurVector l r w hw B.val D a
    | inr a => exact liftContractionVector_auxiliary l r w B.val D.M a
  change H.val.PosSemidef ∧ v ∈ LinearMap.range H.val.mulVecLin ∧
    (scalar X.val K.polynomial (liftDirectionFamily D.M)).re ≤
      (n+1:ℝ)/(n+2:ℝ) * (star v ⬝ᵥ mpInverse H *ᵥ v).re at hc
  rw [he,hv,hK] at hc
  exact ⟨hc.1,hc.2.2⟩

/-- The contraction now has exclusively physical data, with the ordinary inverse of Q. -/
theorem physical (hContraction : MixedDeterminantContractionStatement) {n : ℕ} (hcard : Fintype.card ι=n+3)
    (B : matrixModel ι) (l r : Λ → ι → ℂ) (w : Λ → ℝ) (hw : ∀ i, 0 ≤ w i)
    (hray : ∀ t : ℝ, 0 ≤ t → 0 < (coordinateEval
      (B.val + (t : ℂ) • (1 : Matrix ι ι ℂ)) (pairPolynomial l r w)).re)
    (D : SchurOperators ι Λ) (hQ : (matrixGradient B.val (pairPolynomial l r w)).PosDef) :
    (D.S (pairPolynomial l r w) B.val).re ≤ (n+1:ℝ)/(n+2:ℝ) *
      matrixQuadratic (matrixGradient B.val (pairPolynomial l r w))⁻¹
        (WithLp.toLp 2 (D.v (pairPolynomial l r w) B.val)) := by
  obtain ⟨hH,hs⟩ := lift hContraction hcard B l r w hw hray D
  rwa [liftSchurScalar l r w hw B.val D,liftGradient_pseudoinverse B l r w hw hH hQ] at hs


end
end AnisotropicBarriers.ResidualRelabel


open Matrix
open scoped BigOperators ComplexOrder

namespace AnisotropicBarriers
noncomputable section

variable {ι Λ : Type*} [Fintype ι] [DecidableEq ι] [Fintype Λ] [DecidableEq Λ]

 
def preparedSchurResidual (D : SchurOperators ι Λ) (B : matrixModel ι)
    (l r : Λ → ι → ℂ) (w : Λ → ℝ) (z : ι → ℂ) : ℝ :=
  -(star z ⬝ᵥ matrixGradient B.val (pairPolynomial l r w) *ᵥ z).re +
    2 * (star z ⬝ᵥ D.v (pairPolynomial l r w) B.val).re -
    (D.S (pairPolynomial l r w) B.val).re

 
theorem prepared_pderiv_degree (j : ι × ι) (p : CoordinatePolynomial ι) :
    (MvPolynomial.pderiv j p).totalDegree ≤ p.totalDegree - 1 := by
  rw [MvPolynomial.totalDegree]
  apply Finset.sup_le
  intro m hm
  have hc := MvPolynomial.mem_support_iff.mp hm
  rw [MvPolynomial.coeff_pderiv] at hc
  have h := MvPolynomial.le_totalDegree
    (MvPolynomial.mem_support_iff.mpr (left_ne_zero_of_mul hc))
  have hsum : (m + Finsupp.single j 1).sum (fun _ n => n) = (m.sum fun _ n => n) + 1 := by
    simp [Finsupp.sum_add_index']
  rw [hsum] at h
  omega

 
theorem prepared_low_degree_S (D : SchurOperators ι Λ) (B : Matrix ι ι ℂ)
    (l r : Λ → ι → ℂ) (w : Λ → ℝ) (hd : Fintype.card ι ≤ 2) :
    D.S (pairPolynomial l r w) B = 0 := by
  unfold SchurOperators.S
  apply Finset.sum_eq_zero
  intro a ha
  apply Finset.sum_eq_zero
  intro b hb
  have hdegree := pairPolynomial_totalDegree l r w
  have h1 := prepared_pderiv_degree (b,a) (pairPolynomial l r w)
  have h2 := directional_totalDegree_le (D.M b) (MvPolynomial.pderiv (b,a) (pairPolynomial l r w))
  have hz : (directional (D.M b) (MvPolynomial.pderiv (b,a) (pairPolynomial l r w))).totalDegree = 0 := by
    omega
  have hc := (MvPolynomial.totalDegree_eq_zero_iff_eq_C).mp hz
  rw [hc,directional_C,map_zero]

/-- Exact low-dimensional residual, with no division at d=1. -/
theorem prepared_low_residual (D : SchurOperators ι Λ) (B : matrixModel ι)
    (l r : Λ → ι → ℂ) (w : Λ → ℝ) (z : ι → ℂ)
    (hd : Fintype.card ι ≤ 2)
    (hv : D.v (pairPolynomial l r w) B.val = matrixGradient B.val (pairPolynomial l r w) *ᵥ z) :
    preparedSchurResidual D B l r w z =
      (star z ⬝ᵥ matrixGradient B.val (pairPolynomial l r w) *ᵥ z).re := by
  rw [preparedSchurResidual, hv, prepared_low_degree_S D B.val l r w hd]
  simp
  ring

/-- The exact Schur algebra after the derivative contraction has been transported. -/
theorem prepared_contracted_residual (D : SchurOperators ι Λ) (B : matrixModel ι)
    (l r : Λ → ι → ℂ) (w : Λ → ℝ) (z : ι → ℂ) (n : ℕ)
    (hv : D.v (pairPolynomial l r w) B.val = matrixGradient B.val (pairPolynomial l r w) *ᵥ z)
    (hS : (D.S (pairPolynomial l r w) B.val).re ≤ ((n+1:ℝ)/(n+2:ℝ)) *
      (star z ⬝ᵥ matrixGradient B.val (pairPolynomial l r w) *ᵥ z).re) :
    (star z ⬝ᵥ matrixGradient B.val (pairPolynomial l r w) *ᵥ z).re / (n+2:ℝ) ≤
      preparedSchurResidual D B l r w z := by
  rw [preparedSchurResidual, hv]
  have hn : (n+2:ℝ) ≠ 0 := by positivity
  have he : (1 : ℝ) - ((n+1:ℝ)/(n+2:ℝ)) = 1/(n+2:ℝ) := by field_simp; ring
  have hmul := congrArg (fun x : ℝ => x *
    (star z ⬝ᵥ matrixGradient B.val (pairPolynomial l r w) *ᵥ z).re) he
  simp only [div_eq_mul_inv, one_mul] at hmul hS ⊢
  nlinarith [hmul]

/-- If v=Qz, the exact inverse-gradient quadratic is the z-energy. -/
theorem prepared_inverse_energy (Q : Matrix ι ι ℂ) (hQ : Q.PosDef) (z : ι → ℂ) :
    (star (Q *ᵥ z) ⬝ᵥ Q⁻¹ *ᵥ (Q *ᵥ z)).re = (star z ⬝ᵥ Q *ᵥ z).re := by
  have hu : IsUnit Q.det := Q.isUnit_iff_isUnit_det.mp hQ.isUnit
  rw [Matrix.mulVec_mulVec, Matrix.nonsing_inv_mul Q hu, Matrix.one_mulVec]
  rw [Matrix.star_mulVec, dotProduct_mulVec, hQ.isHermitian.eq]

/-- A genuine nonempty compressed d=1 instance with positive gradient and zero correction. -/
theorem prepared_low_witness :
    ∃ (D : SchurOperators (Fin 1) (Fin 0)) (B : matrixModel (Fin 1))
      (l r : Fin 0 → Fin 1 → ℂ) (w : Fin 0 → ℝ) (z : Fin 1 → ℂ),
      (matrixGradient B.val (pairPolynomial l r w)).PosDef ∧
      D.v (pairPolynomial l r w) B.val = matrixGradient B.val (pairPolynomial l r w) *ᵥ z ∧
      preparedSchurResidual D B l r w z =
        (star z ⬝ᵥ matrixGradient B.val (pairPolynomial l r w) *ᵥ z).re := by
  let D : SchurOperators (Fin 1) (Fin 0) := ⟨Fin.elim0,Fin.elim0,Fin.elim0,Fin.elim0,Fin.elim0⟩
  let B : matrixModel (Fin 1) := ⟨1, Matrix.isHermitian_one⟩
  let l : Fin 0 → Fin 1 → ℂ := Fin.elim0
  let r : Fin 0 → Fin 1 → ℂ := Fin.elim0
  let w : Fin 0 → ℝ := Fin.elim0
  let z : Fin 1 → ℂ := 0
  have hq : matrixGradient B.val (pairPolynomial l r w) = 1 := by
    rw [pairPolynomial_no_labels]
    ext i j
    fin_cases i
    fin_cases j
    simp [matrixGradient,coordinateDeterminant,Matrix.det_fin_one,Matrix.mvPolynomialX,coordinateEval]
  have hv : D.v (pairPolynomial l r w) B.val = matrixGradient B.val (pairPolynomial l r w) *ᵥ z := by
    ext i
    simp [D,z,SchurOperators.v,SchurOperators.M,matrixGradient,directional]
  exact ⟨D,B,l,r,w,z,by rw [hq]; exact Matrix.PosDef.one,hv,
    prepared_low_residual D B l r w z (by decide) hv⟩

end
end AnisotropicBarriers

namespace AnisotropicBarriers
noncomputable section
open Matrix
open scoped BigOperators ComplexOrder
variable {ι Λ : Type*} [Fintype ι] [DecidableEq ι] [Fintype Λ] [DecidableEq Λ]



theorem prepared_high_residual (hContraction : ResidualRelabel.MixedDeterminantContractionStatement)
    {n : ℕ} (hcard : Fintype.card ι = n+3)
    (D : SchurOperators ι Λ) (B : matrixModel ι)
    (l r : Λ → ι → ℂ) (w : Λ → ℝ) (hw : ∀ i, 0 ≤ w i)
    (hray : ∀ t : ℝ, 0 ≤ t → 0 < (coordinateEval
      (B.val + (t : ℂ) • (1 : Matrix ι ι ℂ)) (pairPolynomial l r w)).re)
    (hQ : (matrixGradient B.val (pairPolynomial l r w)).PosDef) (z : ι → ℂ)
    (hv : D.v (pairPolynomial l r w) B.val = matrixGradient B.val (pairPolynomial l r w) *ᵥ z) :
    (star z ⬝ᵥ matrixGradient B.val (pairPolynomial l r w) *ᵥ z).re / (n+2:ℝ) ≤
      preparedSchurResidual D B l r w z := by
  have hS := ResidualRelabel.physical hContraction hcard B l r w hw hray D hQ
  change (D.S (pairPolynomial l r w) B.val).re ≤ (n+1:ℝ)/(n+2:ℝ) *
    (star (D.v (pairPolynomial l r w) B.val) ⬝ᵥ
      (matrixGradient B.val (pairPolynomial l r w))⁻¹ *ᵥ
      (D.v (pairPolynomial l r w) B.val)).re at hS
  rw [hv, prepared_inverse_energy _ hQ z] at hS
  exact prepared_contracted_residual D B l r w z n hv hS

/-- Exact low-dimensional identity and all-dimensional Schur residual bound. -/
theorem schurResidual {d : ℕ} (hd : Fintype.card ι = d)
    (D : SchurOperators ι Λ) (B : matrixModel ι)
    (l r : Λ → ι → ℂ) (w : Λ → ℝ) (hw : ∀ i, 0 ≤ w i)
    (hray : ∀ t : ℝ, 0 ≤ t → 0 < (coordinateEval
      (B.val + (t : ℂ) • (1 : Matrix ι ι ℂ)) (pairPolynomial l r w)).re)
    (hQ : (matrixGradient B.val (pairPolynomial l r w)).PosDef) (z : ι → ℂ)
    (hv : D.v (pairPolynomial l r w) B.val = matrixGradient B.val (pairPolynomial l r w) *ᵥ z) :
    (d ≤ 2 → preparedSchurResidual D B l r w z =
      (star z ⬝ᵥ matrixGradient B.val (pairPolynomial l r w) *ᵥ z).re) ∧
    (3 ≤ d → (star z ⬝ᵥ matrixGradient B.val (pairPolynomial l r w) *ᵥ z).re / (d-1:ℝ) ≤
      preparedSchurResidual D B l r w z) := by
  constructor
  · intro hd2
    exact prepared_low_residual D B l r w z (by omega) hv
  · intro hd3
    have hcard : 3 ≤ Fintype.card ι := by omega
    let n := Fintype.card ι - 3
    have hn : Fintype.card ι = n+3 := by dsimp [n]; omega
    have hContraction : ResidualRelabel.MixedDeterminantContractionStatement := by
      intro d n T hD hT C hC hdir X hX M
      exact contraction T hD hT C hC hdir X hX M
    have hh := prepared_high_residual hContraction hn D B l r w hw hray hQ z hv
    have hd' : (d:ℝ)-1 = (n:ℝ)+2 := by
      have hdn : d=n+3 := by omega
      rw [hdn]
      push_cast
      ring
    rw [hd']
    exact hh

/-- The compressed d=1 branch has a genuine positive-gradient polynomial ray. -/
theorem schurResidual_witness :
    ∃ (D : SchurOperators (Fin 1) (Fin 0)) (B : matrixModel (Fin 1))
      (l r : Fin 0 → Fin 1 → ℂ) (w : Fin 0 → ℝ) (z : Fin 1 → ℂ),
      (∀ t : ℝ, 0 ≤ t → 0 < (coordinateEval
        (B.val + (t : ℂ) • (1 : Matrix (Fin 1) (Fin 1) ℂ)) (pairPolynomial l r w)).re) ∧
      (matrixGradient B.val (pairPolynomial l r w)).PosDef ∧
      D.v (pairPolynomial l r w) B.val = matrixGradient B.val (pairPolynomial l r w) *ᵥ z ∧
      preparedSchurResidual D B l r w z =
        (star z ⬝ᵥ matrixGradient B.val (pairPolynomial l r w) *ᵥ z).re := by
  let D : SchurOperators (Fin 1) (Fin 0) := ⟨Fin.elim0,Fin.elim0,Fin.elim0,Fin.elim0,Fin.elim0⟩
  let B : matrixModel (Fin 1) := ⟨1, Matrix.isHermitian_one⟩
  let l : Fin 0 → Fin 1 → ℂ := Fin.elim0
  let r : Fin 0 → Fin 1 → ℂ := Fin.elim0
  let w : Fin 0 → ℝ := Fin.elim0
  let z : Fin 1 → ℂ := 0
  have hq : matrixGradient B.val (pairPolynomial l r w) = 1 := by
    rw [pairPolynomial_no_labels]
    ext i j
    fin_cases i
    fin_cases j
    simp [matrixGradient,coordinateDeterminant,Matrix.det_fin_one,Matrix.mvPolynomialX,coordinateEval]
  have hv : D.v (pairPolynomial l r w) B.val = matrixGradient B.val (pairPolynomial l r w) *ᵥ z := by
    ext i
    simp [D,z,SchurOperators.v,SchurOperators.M,directional]
  have hray : ∀ t : ℝ, 0 ≤ t → 0 < (coordinateEval
      (B.val + (t : ℂ) • (1 : Matrix (Fin 1) (Fin 1) ℂ)) (pairPolynomial l r w)).re := by
    intro t ht
    rw [pairPolynomial_no_labels, coordinateDeterminant_eval]
    simpa [B,Matrix.det_fin_one,Matrix.one_apply] using (show 0 < 1+t by linarith)
  exact ⟨D,B,l,r,w,z,hray,by rw [hq]; exact Matrix.PosDef.one,hv,
    prepared_low_residual D B l r w z (by decide) hv⟩

/-- The zero-dimensional compression has the exact identity with no division. -/
theorem schurResidual_zero (D : SchurOperators (Fin 0) Λ) (B : matrixModel (Fin 0))
    (l r : Λ → Fin 0 → ℂ) (w : Λ → ℝ) (z : Fin 0 → ℂ)
    (hv : D.v (pairPolynomial l r w) B.val = matrixGradient B.val (pairPolynomial l r w) *ᵥ z) :
    preparedSchurResidual D B l r w z =
      (star z ⬝ᵥ matrixGradient B.val (pairPolynomial l r w) *ᵥ z).re :=
  prepared_low_residual D B l r w z (by decide) hv

end
end AnisotropicBarriers
