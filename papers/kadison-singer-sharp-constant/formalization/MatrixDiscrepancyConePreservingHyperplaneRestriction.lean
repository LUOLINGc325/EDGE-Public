import MatrixDiscrepancySequentialWedgePrefixDefinitions
import MatrixDiscrepancyClosedConeDirectionalDifferentiation
import MatrixDiscrepancyPerfectExteriorCoefficientPairing
import MatrixDiscrepancyAnnihilatorExteriorQuotient
import MatrixDiscrepancyDetectionOnGenericHyperplanes
import MatrixDiscrepancyUnitLineSplitAndProjectedPairs
import Mathlib.Algebra.Polynomial.Eval.Degree

open Matrix
open scoped BigOperators ComplexOrder MatrixOrder

namespace AnisotropicBarriers

noncomputable section

/-- An adapted unitary coframe, with its normal as the first column. -/
structure LiRestrictionFrame (n : ℕ) where
  matrix : Matrix (Fin (n+1)) (Fin (n+1)) ℂ
  left : matrixᴴ * matrix = 1
  right : matrix * matrixᴴ = 1

/-- Restriction of form coefficients to the complementary coframe. -/
def LiRestrictionFrame.compress {n : ℕ} (U : LiRestrictionFrame n) :
    Matrix (Fin (n+1)) (Fin (n+1)) ℂ →ₗ[ℂ] Matrix (Fin n) (Fin n) ℂ where
  toFun A := (U.matrixᴴ * A * U.matrix).submatrix Fin.succ Fin.succ
  map_add' A B := by
    rw [Matrix.mul_add, Matrix.add_mul]
    rfl
  map_smul' c A := by
    simp
    rfl

/-- The same restriction on Hermitian forms. -/
def LiRestrictionFrame.hermitian {n : ℕ} (U : LiRestrictionFrame n)
    (A : matrixModel (Fin (n+1))) : matrixModel (Fin n) :=
  ⟨U.compress A.val,
    (Matrix.isHermitian_conjTranspose_mul_mul U.matrix A.property).submatrix Fin.succ⟩

private def firstCoordinate {n : ℕ} : Matrix (Fin (n+1)) (Fin (n+1)) ℂ :=
  Matrix.single 0 0 1

private theorem firstCoordinate_psd (n : ℕ) : (firstCoordinate (n := n)).PosSemidef := by
  have he : firstCoordinate (n := n) =
      Matrix.diagonal (fun i : Fin (n+1) => if i = 0 then (1 : ℂ) else 0) := by
    ext i j
    by_cases hi : i = 0
    · subst i
      by_cases hj : j = 0
      · subst j; simp [firstCoordinate]
      · simp [firstCoordinate, Ne.symm hj]
    · by_cases hj : j = 0 <;>
        simp [firstCoordinate, Matrix.diagonal_apply, hi, hj, Ne.symm hi]
  rw [he]
  apply Matrix.PosSemidef.diagonal
  intro i
  change (0 : ℂ) ≤ if i = 0 then 1 else 0
  split_ifs <;> simp

/-- The rank-one normal form attached to an adapted unitary coframe. -/
def LiRestrictionFrame.normalForm {n : ℕ} (U : LiRestrictionFrame n) :
    matrixModel (Fin (n+1)) :=
  ⟨U.matrix * firstCoordinate * U.matrixᴴ,
    (by
      simpa using ((firstCoordinate_psd n).conjTranspose_mul_mul_same U.matrixᴴ).isHermitian)⟩

theorem LiRestrictionFrame.normalForm_psd {n : ℕ} (U : LiRestrictionFrame n) :
    U.normalForm.val.PosSemidef := by
  simpa [normalForm] using (firstCoordinate_psd n).conjTranspose_mul_mul_same U.matrixᴴ

theorem LiRestrictionFrame.normalForm_adapted {n : ℕ} (U : LiRestrictionFrame n) :
    U.matrixᴴ * U.normalForm.val * U.matrix = firstCoordinate := by
  change U.matrixᴴ * (U.matrix * firstCoordinate * U.matrixᴴ) * U.matrix = _
  calc
    _ = (U.matrixᴴ * U.matrix) * firstCoordinate * (U.matrixᴴ * U.matrix) := by
      simp only [mul_assoc]
    _ = _ := by rw [U.left, one_mul, mul_one]

private theorem adapted_det {n : ℕ} (U : LiRestrictionFrame n)
    (A : Matrix (Fin (n+1)) (Fin (n+1)) ℂ) :
    (U.matrixᴴ * A * U.matrix).det = A.det := by
  have h := congrArg Matrix.det U.left
  simp only [Matrix.det_mul, Matrix.det_one] at h
  rw [Matrix.det_mul, Matrix.det_mul, mul_right_comm, h, one_mul]

private theorem det_firstCoordinate_line {n : ℕ}
    (A : Matrix (Fin (n+1)) (Fin (n+1)) ℂ) (t : ℂ) :
    (A + t • firstCoordinate).det = A.det + t * (A.submatrix Fin.succ Fin.succ).det := by
  rw [Matrix.det_succ_row_zero, Matrix.det_succ_row_zero A]
  have he (j : Fin (n+1)) :
      (A+t • firstCoordinate).submatrix Fin.succ j.succAbove =
        A.submatrix Fin.succ j.succAbove := by
    ext i k
    simp [firstCoordinate, Ne.symm (Fin.succ_ne_zero i)]
  have hr (j : Fin (n+1)) : (A+t • firstCoordinate (n := n)) 0 j =
      A 0 j + if j = 0 then t else 0 := by
    by_cases h : j = 0
    · subst j; simp [firstCoordinate]
    · simp [firstCoordinate, h, Ne.symm h]
  simp_rw [he, hr, mul_add, add_mul, Finset.sum_add_distrib]
  congr 1
  rw [Finset.sum_eq_single 0]
  · simp [Fin.succAbove_zero]
  · intro j hj hn
    simp [hn]
  · simp

private theorem firstCoordinate_derivative {n : ℕ}
    (A : Matrix (Fin (n+1)) (Fin (n+1)) ℂ) :
    coordinateEval A (directional firstCoordinate coordinateDeterminant) =
      (A.submatrix Fin.succ Fin.succ).det := by
  rw [← directional_coeff_one]
  have he : coordinateLine A firstCoordinate coordinateDeterminant =
      Polynomial.C A.det +
        Polynomial.X * Polynomial.C (A.submatrix Fin.succ Fin.succ).det := by
    apply Polynomial.funext
    intro t
    simp only [coordinateLine_eval, coordinateDeterminant_eval, det_firstCoordinate_line,
      Polynomial.eval_add, Polynomial.eval_C, Polynomial.eval_mul, Polynomial.eval_X]
  rw [he]
  simp

/-- The rank-one derivative of the ambient determinant is the determinant of the restriction. -/
theorem LiRestrictionFrame.determinant_derivative {n : ℕ} (U : LiRestrictionFrame n)
    (A : Matrix (Fin (n+1)) (Fin (n+1)) ℂ) :
    coordinateEval A (directional U.normalForm.val coordinateDeterminant) =
      coordinateEval (U.compress A) coordinateDeterminant := by
  rw [← directional_coeff_one, coordinateDeterminant_eval]
  have he : coordinateLine A U.normalForm.val coordinateDeterminant =
      coordinateLine (U.matrixᴴ * A * U.matrix) firstCoordinate coordinateDeterminant := by
    apply Polynomial.funext
    intro t
    simp only [coordinateLine_eval, coordinateDeterminant_eval]
    rw [← adapted_det U (A+t • U.normalForm.val), Matrix.mul_add, Matrix.add_mul,
      Matrix.mul_smul, Matrix.smul_mul, U.normalForm_adapted]
  rw [he, directional_coeff_one, firstCoordinate_derivative]
  rfl

private theorem compress_directional {n : ℕ} (U : LiRestrictionFrame n)
    (p : CoordinatePolynomial (Fin (n+1))) (q : CoordinatePolynomial (Fin n))
    (he : ∀ A, coordinateEval A p = coordinateEval (U.compress A) q)
    (H A : Matrix (Fin (n+1)) (Fin (n+1)) ℂ) :
    coordinateEval A (directional H p) =
      coordinateEval (U.compress A) (directional (U.compress H) q) := by
  simp only [← directional_coeff_one]
  have hh : coordinateLine A H p = coordinateLine (U.compress A) (U.compress H) q := by
    apply Polynomial.funext
    intro t
    rw [coordinateLine_eval, coordinateLine_eval, he, map_add, map_smul]
  rw [hh]

/-- All of the actual prefix derivatives commute with rank-one restriction. -/
theorem LiRestrictionFrame.prefix_derivative {n : ℕ} (U : LiRestrictionFrame n)
    (T : List (matrixModel (Fin (n+1)))) (A : Matrix (Fin (n+1)) (Fin (n+1)) ℂ) :
    coordinateEval A (directional U.normalForm.val (liPrefixPolynomial T)) =
      coordinateEval (U.compress A) (liPrefixPolynomial (T.map U.hermitian)) := by
  induction T using List.reverseRecOn generalizing A with
  | nil => exact U.determinant_derivative A
  | append_singleton T H ih =>
    rw [liPrefixPolynomial_snoc, List.map_append, List.map_singleton, liPrefixPolynomial_snoc,
      directional_comm]
    exact compress_directional U _ _ ih H.val A

/-- The complementary columns of an adapted coframe. -/
def LiRestrictionFrame.tail {n : ℕ} (U : LiRestrictionFrame n) :
    Matrix (Fin (n+1)) (Fin n) ℂ :=
  U.matrix.submatrix id Fin.succ

theorem LiRestrictionFrame.compress_eq {n : ℕ} (U : LiRestrictionFrame n)
    (A : Matrix (Fin (n+1)) (Fin (n+1)) ℂ) :
    U.compress A = U.tailᴴ * A * U.tail := rfl

theorem LiRestrictionFrame.tail_isometry {n : ℕ} (U : LiRestrictionFrame n) :
    U.tailᴴ * U.tail = 1 := by
  change (U.matrixᴴ * U.matrix).submatrix Fin.succ Fin.succ = 1
  rw [U.left, Matrix.submatrix_one _ (Fin.succ_injective n)]

private theorem LiRestrictionFrame.tail_injective {n : ℕ} (U : LiRestrictionFrame n) :
    Function.Injective U.tail.mulVec := by
  intro a b hab
  have e := congrArg U.tailᴴ.mulVec hab
  simpa only [Matrix.mulVec_mulVec, U.tail_isometry, Matrix.one_mulVec] using e

theorem LiRestrictionFrame.compress_posSemidef {n : ℕ} (U : LiRestrictionFrame n)
    {A : Matrix (Fin (n+1)) (Fin (n+1)) ℂ} (hA : A.PosSemidef) :
    (U.compress A).PosSemidef := by
  rw [U.compress_eq]
  exact hA.conjTranspose_mul_mul_same U.tail

theorem LiRestrictionFrame.compress_posDef {n : ℕ} (U : LiRestrictionFrame n)
    {A : Matrix (Fin (n+1)) (Fin (n+1)) ℂ} (hA : A.PosDef) :
    (U.compress A).PosDef := by
  rw [U.compress_eq]
  exact hA.conjTranspose_mul_mul_same U.tail_injective

private def LiRestrictionFrame.embed {n : ℕ} (U : LiRestrictionFrame n)
    (A : matrixModel (Fin n)) : matrixModel (Fin (n+1)) :=
  ⟨U.tail * A.val * U.tailᴴ, by
    simpa using Matrix.isHermitian_conjTranspose_mul_mul U.tailᴴ A.property⟩

private theorem LiRestrictionFrame.hermitian_embed {n : ℕ} (U : LiRestrictionFrame n)
    (A : matrixModel (Fin n)) : U.hermitian (U.embed A) = A := by
  apply Subtype.ext
  change U.compress (U.tail*A.val*U.tailᴴ) = A.val
  rw [U.compress_eq]
  calc
    _ = (U.tailᴴ * U.tail) * A.val * (U.tailᴴ * U.tail) := by simp only [Matrix.mul_assoc]
    _ = _ := by rw [U.tail_isometry, one_mul, mul_one]

private theorem liPrefix_homogeneous {n : ℕ} (T : List (matrixModel (Fin n)))
    (hT : T.length ≤ n) : (liPrefixPolynomial T).IsHomogeneous (n-T.length) := by
  induction T using List.reverseRecOn with
  | nil => simpa [determinantPolynomial, coordinateDeterminant, Matrix.mvPolynomialX]
    using determinantPolynomial_homogeneous (ι := Fin n)
  | append_singleton T H ih =>
    have hn : T.length < n := by simpa using hT
    have hdeg : n-T.length = (n-(T.length+1))+1 := by omega
    have he := ih hn.le
    rw [hdeg] at he
    rw [liPrefixPolynomial_snoc]
    simpa using interiorDerivative_homogeneous _ (n-(T.length+1)) he H.val

private theorem LiRestrictionFrame.prefix_line {n : ℕ} (U : LiRestrictionFrame n)
    (T : List (matrixModel (Fin (n+1)))) (A E : matrixModel (Fin (n+1))) :
    realCoordinateLine (directional U.normalForm.val (liPrefixPolynomial T)) A E =
      realCoordinateLine (liPrefixPolynomial (T.map U.hermitian)) (U.hermitian A) (U.hermitian E) := by
  have he : coordinateLine A.val E.val (directional U.normalForm.val (liPrefixPolynomial T)) =
      coordinateLine (U.compress A.val) (U.compress E.val)
        (liPrefixPolynomial (T.map U.hermitian)) := by
    apply Polynomial.funext
    intro t
    rw [coordinateLine_eval, coordinateLine_eval, U.prefix_derivative, map_add, map_smul]
  ext k
  simp only [realCoordinateLine_coeff]
  change ((coordinateLine A.val E.val _).coeff k).re =
    ((coordinateLine (U.compress A.val) (U.compress E.val) _).coeff k).re
  rw [he]

private def LiRestrictionFrame.restrictedCone {n : ℕ} (U : LiRestrictionFrame n)
    (T : List (matrixModel (Fin (n+1)))) (hT : T.length ≤ n)
    (K : coneModel (Fin (n+1)))
    (hK : K.polynomial = directional U.normalForm.val (liPrefixPolynomial T)) :
    coneModel (Fin n) where
  polynomial := liPrefixPolynomial (T.map U.hermitian)
  degree := n-T.length
  direction := U.hermitian K.direction
  realRestriction := liPrefix_real _
  homogeneous := by
    simpa using liPrefix_homogeneous (T.map U.hermitian) (by simpa)
  direction_positive := by
    have he := U.prefix_derivative T K.direction.val
    rw [← hK] at he
    change _ = coordinateEval (U.hermitian K.direction).val _ at he
    rw [← he]
    exact K.direction_positive
  line_splits B := by
    have h := U.prefix_line T (U.embed B) K.direction
    rw [← hK, U.hermitian_embed] at h
    rw [← h]
    exact K.line_splits _

private theorem LiRestrictionFrame.restricted_open {n : ℕ} (U : LiRestrictionFrame n)
    (T : List (matrixModel (Fin (n+1)))) (hT : T.length ≤ n)
    (K : coneModel (Fin (n+1)))
    (hK : K.polynomial = directional U.normalForm.val (liPrefixPolynomial T))
    (A : matrixModel (Fin (n+1))) :
    U.hermitian A ∈ hyperbolicOpenCone (U.restrictedCone T hT K hK) ↔
      A ∈ hyperbolicOpenCone K := by
  rw [mem_hyperbolicOpenCone_iff, mem_hyperbolicOpenCone_iff]
  change (∀ t ∈ (realCoordinateLine (liPrefixPolynomial (T.map U.hermitian))
    (U.hermitian A) (U.hermitian K.direction)).roots, t < 0) ↔ _
  rw [← U.prefix_line, hK]

private theorem LiRestrictionFrame.restricted_closed {n : ℕ} (U : LiRestrictionFrame n)
    (T : List (matrixModel (Fin (n+1)))) (hT : T.length ≤ n)
    (K : coneModel (Fin (n+1)))
    (hK : K.polynomial = directional U.normalForm.val (liPrefixPolynomial T))
    (A : matrixModel (Fin (n+1))) :
    U.hermitian A ∈ hyperbolicClosedCone (U.restrictedCone T hT K hK) ↔
      A ∈ hyperbolicClosedCone K := by
  rw [gardClosedCone_eq_nonnegative, gardClosedCone_eq_nonnegative]
  have h := U.prefix_line T A K.direction
  rw [← hK] at h
  change (∀ r, (realCoordinateLine (liPrefixPolynomial (T.map U.hermitian))
    (U.hermitian A) (U.hermitian K.direction)).IsRoot r → r ≤ 0) ↔
      ∀ r, (realCoordinateLine K.polynomial A K.direction).IsRoot r → r ≤ 0
  rw [h]

private theorem liPrefixModel_step {d : ℕ} (E : matrixModel (Fin d))
    (T : List (matrixModel (Fin d))) (hT : T.length < d)
    (C : coneModel (Fin d)) (hp : C.polynomial = liPrefixPolynomial T)
    (hd : C.degree = d-T.length) (he : C.direction = E)
    (V : matrixModel (Fin d)) (hv : V ∈ liPrefixClosedCone E T)
    (hn : wedgePrefix ((T ++ [V]).map Subtype.val) ≠ 0) :
    ∃ K : coneModel (Fin d), K.polynomial = liPrefixPolynomial (T ++ [V]) ∧
      K.degree = d-(T++[V]).length ∧ K.direction = E ∧
      hyperbolicOpenCone C ⊆ hyperbolicOpenCone K := by
  have ho := liPrefixCone_eq_hyperbolic E T hT.le C hp he
  have hv' : V ∈ hyperbolicClosedCone C := by
    simpa only [liPrefixClosedCone, hyperbolicClosedCone, ho] using hv
  have hpn : liPrefixPolynomial (T++[V]) ≠ 0 := by
    exact fun h => hn ((liPrefixPolynomial_eq_zero_iff _ (by simp; omega)).mp h)
  have hdn : directional V.val C.polynomial ≠ 0 := by
    rw [hp, ← liPrefixPolynomial_snoc]
    exact hpn
  rcases (gardDerivative (ι := Fin d)).1 C V hv' with hz | ⟨K,hK,hKd,hKe,hs,_⟩
  · exact (hdn hz).elim
  refine ⟨K, ?_, ?_, hKe.trans he, hs⟩
  · simpa only [hp, liPrefixPolynomial_snoc] using hK
  · rw [hKd, hd]
    simp
    omega

private theorem liPrefixModel_of_almostGood {d : ℕ} (E : matrixModel (Fin d))
    (hE : E.val.PosDef) (T : List (matrixModel (Fin d))) (hT : liAlmostGoodPrefix E T)
    (j : ℕ) (hj : j ≤ T.length)
    (hn : wedgePrefix ((T.take j).map Subtype.val) ≠ 0) :
    ∃ C : coneModel (Fin d), C.polynomial = liPrefixPolynomial (T.take j) ∧
      C.degree = d-(T.take j).length ∧ C.direction = E ∧
      ∀ V : matrixModel (Fin d), V.val.PosDef → V ∈ hyperbolicOpenCone C := by
  induction j with
  | zero =>
    have he : E ∈ hyperbolicOpenCone (determinantCone (ι := Fin d)) := by
      rw [determinant_openCone (ι := Fin d)]
      exact hE
    let C := gardReorient _ E he
    refine ⟨C, ?_, ?_, rfl, ?_⟩
    · simp [C, gardReorient, determinantCone, determinantPolynomial, coordinateDeterminant, Matrix.mvPolynomialX]
    · simp [C, gardReorient, determinantCone]
    · intro V hV
      rw [gardReorient_same, determinant_openCone]
      exact hV
  | succ j ih =>
    have hj' : j < T.length := by omega
    have hjtake : (T.take j).length < d := by
      rw [List.length_take, min_eq_left (Nat.le_of_lt hj')]
      exact hj'.trans_le hT.1
    rw [List.take_succ_eq_append_getElem hj'] at hn ⊢
    obtain ⟨C,hp,hd,he,hpd⟩ := ih (Nat.le_of_lt hj') (hT.2 j hj').1
    obtain ⟨K,hK,hKd,hKe,hs⟩ := liPrefixModel_step E _ hjtake C hp hd he _
      (hT.2 j hj').2 hn
    exact ⟨K,hK,hKd,hKe,fun V hv => hs (hpd V hv)⟩

/-- Whenever the rank-one derivative is nonzero, the restriction preserves both
the open hyperbolicity cone and its closure. -/
theorem LiRestrictionFrame.coneComparison {n : ℕ} (U : LiRestrictionFrame n)
    (E : matrixModel (Fin (n+1))) (T : List (matrixModel (Fin (n+1)))) (hT : T.length ≤ n)
    (C : coneModel (Fin (n+1))) (hC : C.polynomial = liPrefixPolynomial T) (he : C.direction = E)
    (hR : U.normalForm ∈ hyperbolicClosedCone C)
    (hn : directional U.normalForm.val (liPrefixPolynomial T) ≠ 0) :
    Set.MapsTo U.hermitian (liPrefixCone E T)
      (liPrefixCone (U.hermitian E) (T.map U.hermitian)) ∧
    Set.MapsTo U.hermitian (liPrefixClosedCone E T)
      (liPrefixClosedCone (U.hermitian E) (T.map U.hermitian)) ∧
    wedgePrefix ((T.map U.hermitian).map Subtype.val) ≠ 0 := by
  rcases (gardDerivative (ι := Fin (n+1))).1 C U.normalForm hR with hz | ⟨K,hK,_,hKe,hsub,_⟩
  · exact False.elim (hn (hC ▸ hz))
  have hpol : K.polynomial = directional U.normalForm.val (liPrefixPolynomial T) := hK.trans (by rw [hC])
  let R := U.restrictedCone T hT K hpol
  have heR : R.direction = U.hermitian E := by
    change U.hermitian K.direction = U.hermitian E
    rw [hKe,he]
  have hE := liPrefixCone_eq_hyperbolic E T (by omega) C hC he
  have hcut := liPrefixCone_eq_hyperbolic (U.hermitian E) (T.map U.hermitian)
    (by simpa) R rfl heR
  refine ⟨?_, ?_, ?_⟩
  · rw [hE, hcut]
    intro A hA
    exact (U.restricted_open T hT K hpol A).mpr (hsub hA)
  · simp only [liPrefixClosedCone,hE,hcut]
    intro A hA
    exact (U.restricted_closed T hT K hpol A).mpr (closure_mono hsub hA)
  · intro hz
    have heval : R.polynomial = 0 :=
      (liPrefixPolynomial_eq_zero_iff _ (by simpa using hT)).mpr hz
    have hp := R.direction_positive
    simp [heval] at hp

/-- The first column is the normal holomorphic covector in the original coordinates. -/
def LiRestrictionFrame.normal {n : ℕ} (U : LiRestrictionFrame n) : Fin (n+1) → ℂ :=
  fun i => U.matrix i 0

private theorem LiRestrictionFrame.normal_rankOne {n : ℕ} (U : LiRestrictionFrame n) :
    U.normalForm.val = rankOneMatrix U.normal U.normal := by
  ext i j
  change (U.matrix * firstCoordinate (n := n) * U.matrixᴴ) i j = _
  rw [Matrix.mul_apply]
  have h (k : Fin (n+1)) : (U.matrix * firstCoordinate (n := n)) i k =
      if k = 0 then U.matrix i 0 else 0 := by
    by_cases hk : k = 0
    · subst k
      simp [firstCoordinate, Matrix.mul_single_apply_same]
    · rw [firstCoordinate, Matrix.mul_single_apply_of_ne (1 : ℂ) (0 : Fin (n+1)) 0 i k hk U.matrix, ite_eq_right hk]
  simp_rw [h, ite_mul, zero_mul]
  simp [rankOneMatrix, Matrix.vecMulVec_apply, LiRestrictionFrame.normal,
    Matrix.conjTranspose_apply, Finset.sum_ite_eq']

private theorem hyperplaneRankOne_matrix {n : ℕ} (u : Fin n → ℂ) :
    hyperplaneRankOne u = matrixForm (rankOneMatrix u u) := by
  rw [hyperplaneRankOne, formAlpha_conj]
  simp only [formAlpha, Finset.sum_mul, Finset.mul_sum, smul_mul_smul_comm,
    matrixForm, rankOneMatrix, Matrix.vecMulVec_apply, Pi.star_apply]
  exact congrArg (fun y : FormAlgebra n => Complex.I • y) Finset.sum_comm

private theorem LiRestrictionFrame.normal_ne_zero {n : ℕ} (U : LiRestrictionFrame n) :
    U.normal ≠ 0 := by
  intro hz
  have he := congrFun (congrFun U.left (0 : Fin (n+1))) (0 : Fin (n+1))
  have h (i : Fin (n+1)) : U.matrix i 0 = 0 := congrFun hz i
  change (U.matrixᴴ * U.matrix) 0 0 = (1 : Matrix (Fin (n+1)) (Fin (n+1)) ℂ) 0 0 at he
  simp [Matrix.mul_apply, Matrix.conjTranspose_apply, h] at he

private theorem exists_restrictionFrame {n : ℕ} (u : Fin (n+1) → ℂ) (hu : u ≠ 0) :
    ∃ U : LiRestrictionFrame n, ∃ c : ℂ, c ≠ 0 ∧ U.normal = c • u := by
  let x : EuclideanSpace ℂ (Fin (n+1)) := WithLp.toLp 2 u
  have hx : x ≠ 0 := by
    intro h
    apply hu
    simpa [x] using congrArg (WithLp.ofLp : EuclideanSpace ℂ (Fin (n+1)) → (Fin (n+1) → ℂ)) h
  let c : ℂ := ((‖x‖ : ℝ)⁻¹ : ℂ)
  let v := c • x
  have hv : ‖v‖ = 1 := by
    rw [show v = c • x from rfl, norm_smul, show ‖c‖ = ‖x‖⁻¹ by
      simp [c, Complex.norm_real]]
    exact inv_mul_cancel₀ (norm_ne_zero_iff.mpr hx)
  let S := unitSplit v hv
  have hCard : Fintype.card S.indices = n+1 := by
    rw [← Module.finrank_eq_card_basis S.basis.toBasis, finrank_euclideanSpace, Fintype.card_fin]
  have hRest : Fintype.card S.Rest = n := by
    have he := Fintype.card_congr S.splitIndex
    rw [Fintype.card_sum, Fintype.card_unit, hCard] at he
    omega
  let b : Fin n ≃ S.Rest := Fintype.equivOfCardEq (by simp [hRest])
  let a : Fin (n+1) ≃ Unit ⊕ Fin n :=
    (finSuccEquiv n).trans ((Equiv.optionEquivSumPUnit (Fin n)).trans (Equiv.sumComm _ _))
  let e : Fin (n+1) ≃ S.indices :=
    a.trans ((Equiv.sumCongr (Equiv.refl Unit) b).trans S.splitIndex)
  have he0 : e 0 = S.first := by
    simp [e, a, finSuccEquiv_zero, UnitSplit.splitIndex]
    rfl
  let C : Matrix (Fin (n+1)) (Fin (n+1)) ℂ := S.changeOfBasis.submatrix id e
  have hl : Cᴴ * C = 1 := by
    change (S.changeOfBasisᴴ * S.changeOfBasis).submatrix e e = 1
    rw [S.changeOfBasis_unitary_left, Matrix.submatrix_one e e.injective]
  let U : LiRestrictionFrame n := ⟨C, hl, mul_eq_one_comm.mp hl⟩
  refine ⟨U, c, ?_, ?_⟩
  · change (↑‖x‖ : ℂ)⁻¹ ≠ 0
    exact inv_ne_zero (by exact_mod_cast (norm_ne_zero_iff.mpr hx))
  · funext i
    change S.changeOfBasis i (e 0) = _
    rw [he0, S.changeOfBasis_first]
    rfl

private theorem hyperplaneSpace_smul {n : ℕ} (u : Fin n → ℂ) {c : ℂ} (hc : c ≠ 0) :
    hyperplaneSpace (c • u) = hyperplaneSpace u := by
  ext v
  change (∑ i, (c • u) i * v i) = 0 ↔ (∑ i, u i * v i) = 0
  simp only [Pi.smul_apply, smul_eq_mul, mul_assoc, ← Finset.mul_sum, mul_eq_zero, hc, false_or]

/-- Every actual complex hyperplane admits a unitary coframe with this exact normal kernel. -/
theorem exists_hyperplane_restrictionFrame {n : ℕ} (W : FormHyperplane (n+1)) :
    ∃ U : LiRestrictionFrame n, hyperplaneSpace U.normal = W.carrier := by
  obtain ⟨u,hu,he⟩ := W.isNormalKernel
  obtain ⟨U,c,hc,hU⟩ := exists_restrictionFrame u hu
  refine ⟨U,?_⟩
  rw [hU, hyperplaneSpace_smul u hc]
  exact he

private theorem normal_alpha_add {d : ℕ} (u v : Fin d → ℂ) :
    formAlpha (u+v) = formAlpha u + formAlpha v := by
  simp [formAlpha, add_smul, Finset.sum_add_distrib]

private theorem normal_alpha_smul {d : ℕ} (c : ℂ) (u : Fin d → ℂ) :
    formAlpha (c • u) = c • formAlpha u := by
  simp [formAlpha, Finset.smul_sum, smul_smul]

private theorem rankOne_symmetric {d : ℕ} (u v : Fin d → ℂ) (t : ℝ) :
    hyperplaneRankOne (u+(t:ℂ) • v) + hyperplaneRankOne (u+(-(t:ℂ)) • v) =
      (2 : ℂ) • hyperplaneRankOne u + (2 * (t:ℂ)^2) • hyperplaneRankOne v := by
  have ht : star (t : ℂ) = t := Complex.conj_ofReal t
  simp only [hyperplaneRankOne, normal_alpha_add, normal_alpha_smul, map_add, formConj_smul,
    star_neg, ht, add_mul, mul_add, smul_mul_assoc,
    mul_smul_comm, smul_add, smul_smul]
  module

private theorem nonzero_rankOne_test {d p q : ℕ} {x : FormAlgebra d}
    (hx : x ∈ forms d p q) (hp : p < d) (hq : q < d) (hn : x ≠ 0) :
    ∃ v : Fin d → ℂ, hyperplaneRankOne v * x ≠ 0 := by
  by_contra! h
  exact hn (hyperplane_units_detect hx hp hq (hyperplane_rankOne_polarize x h))

private theorem dense_rankOne_test {d p q : ℕ} {x : FormAlgebra d}
    (hx : x ∈ forms d p q) (hp : p < d) (hq : q < d) (hn : x ≠ 0) :
    Dense {u : Fin d → ℂ | hyperplaneRankOne u * x ≠ 0} := by
  obtain ⟨v,hv⟩ := nonzero_rankOne_test hx hp hq hn
  have hvn : v ≠ 0 := by
    intro hz
    apply hv
    simp [hz, hyperplaneRankOne, formAlpha]
  intro u
  apply Metric.mem_closure_iff.mpr
  intro ε hε
  by_cases hu : hyperplaneRankOne u * x ≠ 0
  · exact ⟨u,hu,by simpa using hε⟩
  let t : ℝ := ε / (2*‖v‖)
  have hvpos : 0 < ‖v‖ := norm_pos_iff.mpr hvn
  have hpos : 0 < t := by dsimp [t]; positivity
  have hscale : t * ‖v‖ = ε / 2 := by
    dsimp [t]
    field_simp
  have hd₁ : dist (u+(t:ℂ) • v) u < ε := by
    rw [dist_eq_norm, add_sub_cancel_left, norm_smul, Complex.norm_real, Real.norm_eq_abs,
      abs_of_pos hpos, hscale]
    linarith
  have hd₂ : dist (u+(-(t:ℂ)) • v) u < ε := by
    rw [dist_eq_norm, add_sub_cancel_left, norm_smul, norm_neg, Complex.norm_real, Real.norm_eq_abs,
      abs_of_pos hpos, hscale]
    linarith
  by_cases h₁ : hyperplaneRankOne (u+(t:ℂ) • v) * x ≠ 0
  · exact ⟨_,h₁,by simpa [dist_comm] using hd₁⟩
  by_cases h₂ : hyperplaneRankOne (u+(-(t:ℂ)) • v) * x ≠ 0
  · exact ⟨_,h₂,by simpa [dist_comm] using hd₂⟩
  exfalso
  have h := congrArg (fun y : FormAlgebra d => y*x) (rankOne_symmetric u v t)
  simp only [add_mul, smul_mul_assoc, not_not.mp hu, not_not.mp h₁, not_not.mp h₂,
    add_zero, smul_zero, zero_add] at h
  have ht : (t : ℂ) ≠ 0 := by exact_mod_cast hpos.ne'
  exact hv ((smul_eq_zero.mp h.symm).resolve_left (mul_ne_zero (by norm_num) (pow_ne_zero _ ht)))

private def liGoodRestriction {d : ℕ} (x : FormAlgebra d) : Set (FormHyperplane d) :=
  {W | hyperplaneRestriction W.carrier x ≠ 0}

private theorem liGoodRestriction_preimage {d : ℕ} (x : FormAlgebra d) :
    formHyperplaneOfNormal ⁻¹' liGoodRestriction x =
      (Subtype.val : {u : Fin d → ℂ // u ≠ 0} → Fin d → ℂ) ⁻¹'
        {u | hyperplaneRankOne u * x ≠ 0} := by
  ext u
  exact not_congr (hyperplaneRestriction_zero_iff u.val u.property x)

private theorem liGoodRestriction_isOpen {d : ℕ} (x : FormAlgebra d) :
    IsOpen (liGoodRestriction x) := by
  apply isOpen_coinduced.mpr
  rw [liGoodRestriction_preimage]
  exact (hyperplane_wedge_closed x).isOpen_compl.preimage continuous_subtype_val

private theorem liGoodRestriction_dense {d p q : ℕ} {x : FormAlgebra d}
    (hx : x ∈ forms d p q) (hp : p < d) (hq : q < d) (hn : x ≠ 0) :
    Dense (liGoodRestriction x) := by
  let f := @formHyperplaneOfNormal d
  have hm := formHyperplaneOfNormal_isQuotientMap d
  have hd : Dense (f ⁻¹' liGoodRestriction x) := by
    change Dense (formHyperplaneOfNormal ⁻¹' liGoodRestriction x)
    rw [liGoodRestriction_preimage]
    apply (dense_rankOne_test hx hp hq hn).preimage
    exact (isClosed_singleton.isOpen_compl (s := ({0} : Set (Fin d → ℂ)))).isOpenMap_subtype_val
  apply dense_iff_inter_open.mpr
  intro O ho hne
  obtain ⟨W, hW⟩ := hne
  obtain ⟨u, rfl⟩ := hm.surjective W
  obtain ⟨z,hz⟩ := hd.inter_open_nonempty (f ⁻¹' O) (ho.preimage hm.continuous) ⟨u,hW⟩
  exact ⟨f z,hz⟩

/-- The normal covector of the frame cuts out the specified tangent hyperplane. -/
def LiRestrictionFrame.adaptedTo {n : ℕ} (U : LiRestrictionFrame n)
    (W : FormHyperplane (n+1)) : Prop :=
  hyperplaneSpace U.normal = W.carrier

theorem LiRestrictionFrame.restriction_ne_zero_iff {n : ℕ} (U : LiRestrictionFrame n)
    (W : FormHyperplane (n+1)) (hW : U.adaptedTo W)
    (T : List (matrixModel (Fin (n+1)))) (hT : T.length ≤ n) :
    hyperplaneRestriction W.carrier (wedgePrefix (T.map Subtype.val)) ≠ 0 ↔
      directional U.normalForm.val (liPrefixPolynomial T) ≠ 0 := by
  let Θ := wedgePrefix (T.map Subtype.val)
  rw [show W.carrier = hyperplaneSpace U.normal from hW.symm]
  apply not_congr
  rw [hyperplaneRestriction_zero_iff U.normal U.normal_ne_zero Θ, hyperplaneRankOne_matrix,
    ← U.normal_rankOne, ← liPrefixPolynomial_snoc,
    liPrefixPolynomial_eq_zero_iff (T ++ [U.normalForm]) (by simp; omega)]
  suffices h : matrixForm U.normalForm.val * Θ = Θ * matrixForm U.normalForm.val by
    rw [h]
    simp [Θ, wedgePrefix, List.prod_append]
  have ht : Θ ∈ forms (n+1) T.length T.length := by
    simpa [Θ] using wedgePrefix_mem (T.map Subtype.val)
  have hc := forms_graded_comm (matrixForm_mem_forms U.normalForm.val) ht
  have hev : Even ((T.length+T.length)*(1+1)) := ⟨T.length+T.length, by ring⟩
  simpa only [hev.neg_one_pow, one_smul] using hc

private theorem LiRestrictionFrame.normal_mem_closed {n : ℕ} (U : LiRestrictionFrame n)
    (C : coneModel (Fin (n+1)))
    (hpd : ∀ V : matrixModel (Fin (n+1)), V.val.PosDef → V ∈ hyperbolicOpenCone C) :
    U.normalForm ∈ hyperbolicClosedCone C := by
  have hsub : hyperbolicOpenCone (determinantCone (ι := Fin (n+1))) ⊆ hyperbolicOpenCone C := by
    rw [determinant_openCone]
    exact fun V hV => hpd V hV
  apply closure_mono hsub
  rw [← hyperbolicClosedCone, determinant_closedCone]
  exact U.normalForm_psd

private theorem almostGood_restrict_at {n : ℕ} (E : matrixModel (Fin (n+1)))
    (hE : E.val.PosDef) (T : List (matrixModel (Fin (n+1)))) (hT : T.length ≤ n)
    (hG : liAlmostGoodPrefix E T) (W : FormHyperplane (n+1))
    (hw : ∀ j ≤ T.length, wedgePrefix ((T.take j).map Subtype.val) ≠ 0 →
      W ∈ liGoodRestriction (wedgePrefix ((T.take j).map Subtype.val)))
    (U : LiRestrictionFrame n) (hu : U.adaptedTo W) :
    liAlmostGoodPrefix (U.hermitian E) (T.map U.hermitian) ∧
      (∀ j ≤ T.length, wedgePrefix ((T.take j).map Subtype.val) ≠ 0 →
        wedgePrefix (((T.map U.hermitian).take j).map Subtype.val) ≠ 0) ∧
      (∀ j (hj : j < T.length), T[j] ∈ liPrefixCone E (T.take j) →
        U.hermitian T[j] ∈ liPrefixCone (U.hermitian E) ((T.map U.hermitian).take j)) := by
  have compare (j : ℕ) (hj : j ≤ T.length) (hn : wedgePrefix ((T.take j).map Subtype.val) ≠ 0) :
      Set.MapsTo U.hermitian (liPrefixCone E (T.take j))
        (liPrefixCone (U.hermitian E) ((T.take j).map U.hermitian)) ∧
      Set.MapsTo U.hermitian (liPrefixClosedCone E (T.take j))
        (liPrefixClosedCone (U.hermitian E) ((T.take j).map U.hermitian)) ∧
      wedgePrefix (((T.take j).map U.hermitian).map Subtype.val) ≠ 0 := by
      obtain ⟨C, hC, hd, hdir, hpd⟩ := liPrefixModel_of_almostGood E hE T hG j hj hn
      have hr := U.normal_mem_closed C hpd
      have hlen : (T.take j).length ≤ n := (List.length_take_le _ _).trans (hj.trans hT)
      exact U.coneComparison E (T.take j) hlen C hC hdir hr
        ((U.restriction_ne_zero_iff W hu _ hlen).mp (hw j hj hn))
  refine ⟨⟨by simpa using hT, ?_⟩, ?_, ?_⟩
  · intro j hj
    have hj' : j < T.length := by simpa using hj
    have h := compare j hj'.le (hG.2 j hj').1
    rw [← List.map_take]
    refine ⟨h.2.2, ?_⟩
    rw [List.getElem_map]
    exact h.2.1 (hG.2 j hj').2
  · intro j hj hn
    rw [← List.map_take]
    exact (compare j hj hn).2.2
  · intro j hj ho
    rw [← List.map_take]
    exact (compare j hj.le (hG.2 j hj).1).1 ho

/-- Preserving every strict step can only reduce the number of boundary factors. -/
theorem liRestrict_boundary_count {n : ℕ} (E : matrixModel (Fin (n+1)))
    (T : List (matrixModel (Fin (n+1)))) (U : LiRestrictionFrame n)
    (h : ∀ j (hj : j < T.length), T[j] ∈ liPrefixCone E (T.take j) →
      U.hermitian T[j] ∈ liPrefixCone (U.hermitian E) ((T.map U.hermitian).take j)) :
    (by
      classical
      exact
        ((Finset.univ : Finset (Fin T.length)).filter (fun j => U.hermitian T[j.val] ∉
          liPrefixCone (U.hermitian E) ((T.map U.hermitian).take j.val))).card ≤
        ((Finset.univ : Finset (Fin T.length)).filter (fun j =>
          T[j.val] ∉ liPrefixCone E (T.take j.val))).card) := by
  classical
  apply Finset.card_le_card
  intro j hj
  rw [Finset.mem_filter] at hj ⊢
  exact ⟨hj.1, fun ho => hj.2 (h j.val j.isLt ho)⟩

/-- For an almost-good prefix, all nonzero partial products restrict on one dense open set.
Every strict factor is still strict on that set. -/
theorem liRestrict_almostGood {n : ℕ} (E : matrixModel (Fin (n+1))) (hE : E.val.PosDef)
    (T : List (matrixModel (Fin (n+1)))) (hT : T.length ≤ n) (hG : liAlmostGoodPrefix E T) :
    ∃ Ω : Set (FormHyperplane (n+1)), IsOpen Ω ∧ Dense Ω ∧
      ∀ W ∈ Ω, ∀ U : LiRestrictionFrame n, U.adaptedTo W →
        liAlmostGoodPrefix (U.hermitian E) (T.map U.hermitian) ∧
        (∀ j ≤ T.length, wedgePrefix ((T.take j).map Subtype.val) ≠ 0 →
          wedgePrefix (((T.map U.hermitian).take j).map Subtype.val) ≠ 0) ∧
        (∀ j (hj : j < T.length), T[j] ∈ liPrefixCone E (T.take j) →
          U.hermitian T[j] ∈ liPrefixCone (U.hermitian E) ((T.map U.hermitian).take j)) := by
  classical
  let J := Fin (T.length+1)
  let θ (j : J) := wedgePrefix ((T.take j.val).map Subtype.val)
  let G (j : J) := if θ j = 0 then Set.univ else liGoodRestriction (θ j)
  have hO (j : J) : IsOpen (G j) := by
    by_cases hz : θ j = 0
    · simp [G,hz]
    · simpa [G,hz] using liGoodRestriction_isOpen (θ j)
  have hD (j : J) : Dense (G j) := by
    by_cases hz : θ j = 0
    · simp [G,hz]
    · have ht : ((T.take j.val).map Subtype.val).length < n+1 := by
        simp only [List.length_map]
        have hj : j.val ≤ T.length := by have := j.isLt; omega
        exact Nat.lt_succ_of_le ((List.length_take_le _ _).trans (hj.trans hT))
      have hx : θ j ∈ forms (n+1) ((T.take j.val).map Subtype.val).length
          ((T.take j.val).map Subtype.val).length := wedgePrefix_mem _
      change Dense (if θ j = 0 then Set.univ else liGoodRestriction (θ j))
      rw [ite_eq_right hz]
      exact liGoodRestriction_dense hx ht ht hz
  let Ω := ⋂ j : J, G j
  have hΩO : IsOpen Ω := isOpen_iInter_of_finite hO
  have hΩD : Dense Ω := by
    have hd (s : Finset J) : Dense {W | ∀ j ∈ s, W ∈ G j} := by
      induction s using Finset.induction_on with
      | empty => simp
      | insert a s ha ih =>
        rw [show {W | ∀ j ∈ insert a s, W ∈ G j} = G a ∩ {W | ∀ j ∈ s, W ∈ G j} by
          ext W; simp]
        exact (hD a).inter_of_isOpen_left ih (hO a)
    have hΩ : Ω = {W | ∀ j : J, W ∈ G j} := by
      ext W
      simp [Ω]
    rw [hΩ]
    simpa using hd Finset.univ
  refine ⟨Ω,hΩO,hΩD,?_⟩
  intro W hW U hu
  apply almostGood_restrict_at E hE T hT hG W ?_ U hu
  intro j hj hn
  let k : J := ⟨j, by omega⟩
  have hw := Set.mem_iInter.mp hW k
  have hn' : θ k ≠ 0 := hn
  change W ∈ G k at hw
  rw [show G k = liGoodRestriction (θ k) from ite_eq_right hn'] at hw
  exact hw

private theorem relativeGood_prefix {d : ℕ} (E H : matrixModel (Fin d))
    (hE : E.val.PosDef) (B : List (matrixModel (Fin d))) (h : liRelativeGood E H B) :
    liAlmostGoodPrefix E (H :: B) := by
  refine ⟨by simpa [Nat.add_comm] using h.1, ?_⟩
  intro j hj
  cases j with
  | zero =>
    have he : E ∈ hyperbolicOpenCone (determinantCone (ι := Fin d)) := by
      rw [determinant_openCone]
      exact hE
    let C := gardReorient _ E he
    have hc : C.polynomial = liPrefixPolynomial [] := by
      change determinantPolynomial = liPrefixPolynomial []
      simp [determinantPolynomial, coordinateDeterminant, Matrix.mvPolynomialX]
    have hd : C.direction = E := rfl
    refine ⟨by simp, ?_⟩
    change H ∈ closure (liPrefixCone E [])
    rw [liPrefixCone_eq_hyperbolic E [] (Nat.zero_le d) C hc hd, gardReorient_same,
      ← hyperbolicClosedCone, determinant_closedCone]
    exact h.2.1
  | succ j =>
    have hj' : j < B.length := by simp at hj; omega
    change wedgePrefix ((H :: B.take j).map Subtype.val) ≠ 0 ∧
      B[j] ∈ liPrefixClosedCone E (H :: B.take j)
    exact ⟨liRelativeGood_partial_ne_zero h j hj'.le, subset_closure (h.2.2.2 j hj')⟩

/-- A relatively good tuple restricts along every adapted coframe for which the first
factor has nonzero restriction. The fixed normal derivative is nonzero at every step. -/
theorem liRestrict_relative {n : ℕ} (E H : matrixModel (Fin (n+1))) (hE : E.val.PosDef)
    (B : List (matrixModel (Fin (n+1)))) (hB : B.length + 1 ≤ n) (h : liRelativeGood E H B)
    (W : FormHyperplane (n+1)) (U : LiRestrictionFrame n) (hu : U.adaptedTo W)
    (hw : hyperplaneRestriction W.carrier (matrixForm H.val) ≠ 0) :
    liRelativeGood (U.hermitian E) (U.hermitian H) (B.map U.hermitian) := by
  have hG := relativeGood_prefix E H hE B h
  have hlen (j : ℕ) (hj : j ≤ B.length) : (H :: B.take j).length ≤ n := by
    simp [List.length_take, min_eq_left hj]
    omega
  have model (j : ℕ) (hj : j ≤ B.length) :
      ∃ C : coneModel (Fin (n+1)), C.polynomial = liPrefixPolynomial (H :: B.take j) ∧
        C.degree = n + 1 - (H :: B.take j).length ∧ C.direction = E ∧
        ∀ V : matrixModel (Fin (n+1)), V.val.PosDef → V ∈ hyperbolicOpenCone C := by
    have hp := liRelativeGood_partial_ne_zero h j hj
    exact liPrefixModel_of_almostGood E hE (H :: B) hG (j+1) (by simpa using hj) hp
  have hN (j : ℕ) (hj : j ≤ B.length) :
      directional U.normalForm.val (liPrefixPolynomial (H :: B.take j)) ≠ 0 := by
    induction j with
    | zero =>
      apply (U.restriction_ne_zero_iff W hu _ (hlen 0 hj)).mp
      simpa [liGoodRestriction, wedgePrefix] using hw
    | succ j ih =>
      have hj' : j < B.length := by omega
      obtain ⟨C,hC,hCd,hCe,hpd⟩ := model j hj'.le
      rcases (gardDerivative (ι := Fin (n+1))).1 C U.normalForm (U.normal_mem_closed C hpd) with
        hz | ⟨K,hK,hKd,_,hsub,_⟩
      · exact False.elim (ih hj'.le (hC ▸ hz))
      have hkdeg : 0 < K.degree := by
        rw [hKd,hCd,List.length_cons,List.length_take,min_eq_left hj'.le]
        omega
      have hstrict : B[j] ∈ hyperbolicOpenCone K := by
        apply hsub
        rw [← liPrefixCone_eq_hyperbolic E (H :: B.take j) (by have := hlen j hj'.le; omega) C hC hCe]
        exact h.2.2.2 j hj'
      have hpos := (interiorDerivativeHyperbolic K hkdeg B[j] hstrict).1 K.direction
        (gardDirection_mem K)
      rw [hK,hC] at hpos
      rw [List.take_succ_eq_append_getElem hj', ← List.cons_append, liPrefixPolynomial_snoc,
        directional_comm U.normalForm.val B[j].val]
      exact fun hz => by simp [hz, coordinateEval] at hpos
  have compare (j : ℕ) (hj : j ≤ B.length) :
      Set.MapsTo U.hermitian (liPrefixCone E (H :: B.take j))
        (liPrefixCone (U.hermitian E) ((H :: B.take j).map U.hermitian)) ∧
      wedgePrefix (((H :: B.take j).map U.hermitian).map Subtype.val) ≠ 0 := by
    obtain ⟨C,hC,_,hCe,hpd⟩ := model j hj
    have hc := U.coneComparison E _ (hlen j hj) C hC hCe (U.normal_mem_closed C hpd) (hN j hj)
    exact ⟨hc.1,hc.2.2⟩
  refine ⟨by simpa using hB, U.compress_posSemidef h.2.1, ?_, ?_⟩
  · intro hzero
    exact (compare 0 (Nat.zero_le _)).2 (by simp [wedgePrefix,hzero,matrixForm])
  · intro j hj
    have hj' : j < B.length := by simpa using hj
    rw [List.getElem_map, ← List.map_take]
    exact (compare j hj'.le).1 (h.2.2.2 j hj')

/-- Li's restriction lemma for ordinary almost-good prefixes and relatively good tuples. -/
theorem liRestrict {n : ℕ} (P : liPrefixModel (n+1)) (hp : P.factors.length ≤ n) :
    (liAlmostGoodPrefix P.reference P.factors →
      ∃ Ω : Set (FormHyperplane (n+1)), IsOpen Ω ∧ Dense Ω ∧
      ∀ W ∈ Ω, (∃ U : LiRestrictionFrame n, U.adaptedTo W) ∧
      ∀ U : LiRestrictionFrame n, U.adaptedTo W →
        liAlmostGoodPrefix (U.hermitian P.reference) (P.factors.map U.hermitian) ∧
        (∀ j ≤ P.factors.length, wedgePrefix ((P.factors.take j).map Subtype.val) ≠ 0 →
          wedgePrefix (((P.factors.map U.hermitian).take j).map Subtype.val) ≠ 0) ∧
        (∀ j (hj : j < P.factors.length), P.factors[j] ∈ liPrefixCone P.reference (P.factors.take j) →
          U.hermitian P.factors[j] ∈
            liPrefixCone (U.hermitian P.reference) ((P.factors.map U.hermitian).take j))) ∧
    (∀ H B, B.length + 1 ≤ n → liRelativeGood P.reference H B →
      ∀ W : FormHyperplane (n+1), hyperplaneRestriction W.carrier (matrixForm H.val) ≠ 0 →
        ∃ U : LiRestrictionFrame n, U.adaptedTo W ∧
          liRelativeGood (U.hermitian P.reference) (U.hermitian H) (B.map U.hermitian)) := by
  constructor
  · intro hG
    obtain ⟨Ω,ho,hd,hw⟩ := liRestrict_almostGood P.reference P.reference_positive P.factors hp hG
    exact ⟨Ω,ho,hd,fun W hW => ⟨exists_hyperplane_restrictionFrame W, hw W hW⟩⟩
  · intro H B hB h W hw
    obtain ⟨U,hu⟩ := exists_hyperplane_restrictionFrame W
    exact ⟨U,hu,liRestrict_relative P.reference H P.reference_positive B hB h W U hu hw⟩

/-- Complementary hyperplanes give an exceptional zero and a nonzero terminal restriction
of the same rank-one form. -/
theorem liRestrict_exceptional_witness :
    ∃ W₀ W₁ : FormHyperplane 2,
      hyperplaneRestriction W₀.carrier (matrixForm liE11.val) = 0 ∧
      hyperplaneRestriction W₁.carrier (matrixForm liE11.val) ≠ 0 ∧
      ∃ U : LiRestrictionFrame 1, U.adaptedTo W₁ ∧
        liRelativeGood (U.hermitian (determinantDirection (ι := Fin 2)))
          (U.hermitian liE11) [] := by
  let U : LiRestrictionFrame 1 := ⟨1,by simp,by simp⟩
  let J : Matrix (Fin 2) (Fin 2) ℂ := ![![0,1], ![1,0]]
  have hJ : J * J = 1 := by
    apply Matrix.ext
    intro i j
    rw [Matrix.mul_apply]
    fin_cases i <;> fin_cases j <;> simp [J, Fin.sum_univ_two]
  have hJ' : Jᴴ = J := by
    apply Matrix.ext
    intro i j
    rw [Matrix.conjTranspose_apply]
    fin_cases i <;> fin_cases j <;> simp [J]
  let V : LiRestrictionFrame 1 := ⟨J,by rw [hJ',hJ],by rw [hJ',hJ]⟩
  let W₀ := formHyperplaneOfNormal ⟨U.normal,U.normal_ne_zero⟩
  let W₁ := formHyperplaneOfNormal ⟨V.normal,V.normal_ne_zero⟩
  have hU : U.normalForm.val = Matrix.diagonal (![1,0] : Fin 2 → ℂ) := by
    rw [U.normal_rankOne]
    ext i j
    fin_cases i <;> fin_cases j <;>
      simp [U, LiRestrictionFrame.normal, rankOneMatrix, Matrix.vecMulVec_apply]
  have hV : V.normalForm.val = Matrix.diagonal (![0,1] : Fin 2 → ℂ) := by
    rw [V.normal_rankOne]
    ext i j
    fin_cases i <;> fin_cases j <;>
      simp [V, J, LiRestrictionFrame.normal, rankOneMatrix, Matrix.vecMulVec_apply]
  have hH : liE11.val = Matrix.diagonal (![1,0] : Fin 2 → ℂ) := by
    apply congrArg Matrix.diagonal
    funext i
    fin_cases i <;> simp
  have bad : ¬ hyperplaneRestriction W₀.carrier (wedgePrefix ([liE11].map Subtype.val)) ≠ 0 := by
    rw [U.restriction_ne_zero_iff W₀ rfl [liE11] (by simp)]
    have hd := gardDerivative_singularPSD_example.2.2.2.1
    simpa [liPrefixPolynomial, hU, hH, determinantPolynomial, coordinateDeterminant,
      Matrix.mvPolynomialX] using hd
  have good : hyperplaneRestriction W₁.carrier (matrixForm liE11.val) ≠ 0 := by
    have hm := (V.restriction_ne_zero_iff W₁ rfl [liE11] (by simp)).mpr
    have hd := gardDerivative_singularPSD_example.2.2.2.2
    exact by
      have hh := hm (by
        have hD : directional V.normalForm.val (liPrefixPolynomial [liE11]) = 1 := by
          simpa [liPrefixPolynomial, hV, hH, determinantPolynomial, coordinateDeterminant,
            Matrix.mvPolynomialX] using hd
        simp [hD])
      simpa [wedgePrefix] using hh
  refine ⟨W₀,W₁,by simpa [wedgePrefix] using bad,good,V,rfl,?_⟩
  have hE : (determinantDirection (ι := Fin 2)).val.PosDef := by
    change (1 : Matrix (Fin 2) (Fin 2) ℂ).PosDef
    exact Matrix.PosDef.one
  have hrel : liRelativeGood determinantDirection liE11 [] := by
    exact ⟨by simp, liE11_psd, liE11_ne_zero, by simp⟩
  exact liRestrict_relative determinantDirection liE11 hE [] (by simp) hrel W₁ V rfl good

end

end AnisotropicBarriers
