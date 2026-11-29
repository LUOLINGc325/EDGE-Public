import MatrixDiscrepancyWedgePowerAndDeterminant
import MatrixDiscrepancyHyperbolicityAndPolarizationInterface
import Mathlib.LinearAlgebra.Matrix.Charpoly.Coeff
import Mathlib.Analysis.Matrix.PosDef
import Mathlib.Topology.Algebra.MvPolynomial
open scoped ComplexOrder

namespace AnisotropicBarriers
noncomputable section

/-- The actual mixed determinant polynomial corresponding to a list of real (1,1) forms. -/
def liPrefixPolynomial {d : ℕ} (T : List (matrixModel (Fin d))) : CoordinatePolynomial (Fin d) :=
  iteratedDirectional (T.map Subtype.val) coordinateDeterminant

/-- Its normalized exterior value; defined also at the terminal degree. -/
def liPrefixValue {d : ℕ} (T : List (matrixModel (Fin d))) (A : matrixModel (Fin d)) : ℂ :=
  wedgeValue (wedgePrefix (T.map Subtype.val)) (d - T.length) A.val

theorem liPrefixPolynomial_value {d : ℕ} (T : List (matrixModel (Fin d)))
    (h : T.length ≤ d) (A : matrixModel (Fin d)) :
    coordinateEval A.val (liPrefixPolynomial T) = liPrefixValue T A := by
  apply formMixedDeterminant
  simp only [List.length_map]
  omega

theorem liPrefixPolynomial_eq_zero_iff {d : ℕ} (T : List (matrixModel (Fin d)))
    (h : T.length ≤ d) : liPrefixPolynomial T = 0 ↔
      wedgePrefix (T.map Subtype.val) = 0 := by
  apply formMixedDeterminant_eq_zero_iff (D := d - T.length)
  simp only [List.length_map]
  omega


def liWedgeLine {d : ℕ} (Θ : FormAlgebra d) (n : ℕ)
    (A H : Matrix (Fin d) (Fin d) ℂ) : Polynomial ℂ :=
  ∑ j ∈ Finset.range (n + 1),
    Polynomial.C ((n.choose j : ℂ) *
      (formTopCoefficient d (Θ * (matrixForm H ^ j * matrixForm A ^ (n-j))) /
        (n.factorial : ℂ))) * Polynomial.X ^ j

theorem liWedgeLine_eval {d : ℕ} (Θ : FormAlgebra d) (n : ℕ)
    (A H : Matrix (Fin d) (Fin d) ℂ) (t : ℂ) :
    (liWedgeLine Θ n A H).eval t = wedgeValue Θ n (A + t • H) := by
  rw [liWedgeLine, Polynomial.eval_finsetSum, wedgeValue, matrixForm_add, matrixForm_smul,
    add_comm (matrixForm A), ((matrixForms_commute H A).smul_left t).add_pow,
    Finset.mul_sum, map_sum, Finset.sum_div]
  apply Finset.sum_congr rfl
  intro j _
  rw [Polynomial.eval_mul, Polynomial.eval_C, Polynomial.eval_pow, Polynomial.eval_X,
    smul_pow, smul_mul_assoc, smul_mul_assoc, mul_smul_comm, map_smul]
  rw [← map_natCast (algebraMap ℂ (FormAlgebra d)) (n.choose j),
    ← Algebra.commutes, ← Algebra.smul_def, mul_smul_comm, map_smul]
  simp only [smul_eq_mul]
  ring


theorem liPrefixLine_eq_wedge {d : ℕ} (T : List (matrixModel (Fin d))) (h : T.length ≤ d)
    (A E : matrixModel (Fin d)) :
    coordinateLine A.val E.val (liPrefixPolynomial T) =
      liWedgeLine (wedgePrefix (T.map Subtype.val)) (d - T.length) A.val E.val := by
  apply Polynomial.funext
  intro t
  rw [coordinateLine_eval, liWedgeLine_eval]
  apply formMixedDeterminant
  simp only [List.length_map]
  omega

theorem liPrefixLine_coeff {d : ℕ} (T : List (matrixModel (Fin d))) (h : T.length ≤ d)
    (A E : matrixModel (Fin d)) (k : ℕ) :
    (realCoordinateLine (liPrefixPolynomial T) A E).coeff k =
      if k ≤ d - T.length then
        (((d - T.length).choose k : ℂ) *
          (formTopCoefficient d (wedgePrefix (T.map Subtype.val) *
            (matrixForm E.val ^ k * matrixForm A.val ^ (d - T.length - k))) /
          ((d - T.length).factorial : ℂ))).re else 0 := by
  rw [realCoordinateLine_coeff, liPrefixLine_eq_wedge T h, liWedgeLine,
    Polynomial.finsetSum_coeff]
  simp only [Polynomial.coeff_C_mul_X_pow, Finset.sum_ite_eq, Finset.mem_range,
    Nat.lt_succ_iff]
  split_ifs <;> rfl

theorem liPrefix_real {d : ℕ} (T : List (matrixModel (Fin d))) :
    RealOnHermitian (liPrefixPolynomial T) := by
  induction T with
  | nil =>
    intro A
    change star (coordinateEval A.val coordinateDeterminant) = _
    rw [coordinateDeterminant_eval]
    change star A.val.det = coordinateEval A.val coordinateDeterminant
    rw [coordinateDeterminant_eval, ← Matrix.det_conjTranspose, A.property.eq]
  | cons H T ih =>
    intro A
    exact directional_real_of_hermitian A H _ ih

/-- Li's coefficient inequalities along the actual mixed determinant line.  The leading
coefficient records positivity at the reference.  For degree zero the single test is exactly
positivity of the constant. -/
def liPrefixCone {d : ℕ} (E : matrixModel (Fin d)) (T : List (matrixModel (Fin d))) :
    Set (matrixModel (Fin d)) :=
  {A | T.length ≤ d ∧ ∀ k ≤ d - T.length,
    0 < (realCoordinateLine (liPrefixPolynomial T) A E).coeff k}

def liPrefixClosedCone {d : ℕ} (E : matrixModel (Fin d)) (T : List (matrixModel (Fin d))) :
    Set (matrixModel (Fin d)) := closure (liPrefixCone E T)

private theorem li_factor_coeff (s : Multiset ℝ) (hs : ∀ x ∈ s, x < 0) (k : ℕ) :
    let f := (s.map (fun x => Polynomial.X - Polynomial.C x)).prod
    0 ≤ f.coeff k ∧ (k ≤ s.card → 0 < f.coeff k) := by
  induction s using Multiset.induction_on generalizing k with
  | empty =>
    cases k <;> simp [Polynomial.coeff_one]
  | cons a s ih =>
    have ha : 0 < -a := neg_pos.mpr (hs a (by simp))
    have ht : ∀ x ∈ s, x < 0 := fun x hx => hs x (by simp [hx])
    simp only [Multiset.map_cons, Multiset.prod_cons, Multiset.card_cons]
    rw [sub_eq_add_neg (Polynomial.X : Polynomial ℝ) (Polynomial.C a), ← Polynomial.C_neg]
    simp only [add_mul, Polynomial.coeff_add, Polynomial.coeff_C_mul]
    cases k with
    | zero =>
      simp only [Polynomial.coeff_X_mul_zero, zero_add]
      exact ⟨mul_nonneg ha.le (ih ht 0).1, fun _ => mul_pos ha ((ih ht 0).2 (Nat.zero_le _))⟩
    | succ k =>
      rw [Polynomial.coeff_X_mul]
      exact ⟨add_nonneg (ih ht k).1 (mul_nonneg ha.le (ih ht (k+1)).1),
        fun hk => add_pos_of_pos_of_nonneg ((ih ht k).2 (by omega))
          (mul_nonneg ha.le (ih ht (k+1)).1)⟩

private theorem li_positive_coeff_iff_negative_roots {p : Polynomial ℝ} {n : ℕ}
    (hn : p.natDegree = n) (hl : 0 < p.leadingCoeff) (hs : p.Splits) :
    (∀ k ≤ n, 0 < p.coeff k) ↔ ∀ t ∈ p.roots, t < 0 := by
  constructor
  · intro h t ht
    by_contra! hnonneg
    have hv : p.eval t = 0 := (Polynomial.mem_roots (by
      intro hz
      simp [hz] at hl)).mp ht
    have hp : 0 < p.eval t := by
      rw [Polynomial.eval_eq_sum_range' (n := n+1) (by omega)]
      apply Finset.sum_pos'
      · intro i hi
        exact mul_nonneg (h i (by simpa using hi)).le (pow_nonneg hnonneg i)
      · exact ⟨0, by simp, by simpa using h 0 (Nat.zero_le _)⟩
    exact hp.ne' hv
  · intro hr k hk
    have hcard : p.roots.card = n := hs.natDegree_eq_card_roots.symm.trans hn
    conv_rhs => rw [hs.eq_prod_roots, Polynomial.coeff_C_mul]
    exact mul_pos hl ((li_factor_coeff _ hr k).2 (hcard ▸ hk))

theorem liPrefixCone_eq_hyperbolic {d : ℕ} (E : matrixModel (Fin d))
    (T : List (matrixModel (Fin d))) (h : T.length ≤ d) (C : coneModel (Fin d))
    (hp : C.polynomial = liPrefixPolynomial T) (he : C.direction = E) :
    liPrefixCone E T = hyperbolicOpenCone C := by
  ext A
  let n := d - T.length
  let p := realCoordinateLine (liPrefixPolynomial T) A E
  have ht : p.coeff n = (liPrefixValue T E).re := by
    simp [p, n, liPrefixLine_coeff T h, liPrefixValue, wedgeValue]
  have hnpos : 0 < p.coeff n := by
    rw [ht, ← liPrefixPolynomial_value T h E, ← hp, ← he]
    exact C.direction_positive
  have hd : p.natDegree = n := Polynomial.natDegree_eq_of_le_of_coeff_ne_zero
    (Polynomial.natDegree_le_iff_coeff_eq_zero.mpr (fun i hi => by
      rw [show p.coeff i = _ from liPrefixLine_coeff T h A E i, ite_eq_right (by omega : ¬ i ≤ d-T.length)])) hnpos.ne'
  have hlead : 0 < p.leadingCoeff := by simpa [Polynomial.leadingCoeff, hd] using hnpos
  have hsplit : p.Splits := by simpa [hp, he, p] using C.line_splits A
  rw [mem_hyperbolicOpenCone_iff, hp, he]
  change (_ ∧ _) ↔ _
  rw [and_iff_right h]
  exact li_positive_coeff_iff_negative_roots hd hlead hsplit

theorem liPrefixCone_value_pos {d : ℕ} {E A : matrixModel (Fin d)}
    {T : List (matrixModel (Fin d))} (ha : A ∈ liPrefixCone E T) :
    0 < (liPrefixValue T A).re := by
  have h := ha.2 0 (Nat.zero_le _)
  simpa only [realCoordinateLine_coeff, coordinateLine_coeff_zero,
    liPrefixPolynomial_value T ha.1] using h

theorem liPrefixClosedCone_value_nonneg {d : ℕ} {E A : matrixModel (Fin d)}
    {T : List (matrixModel (Fin d))} (h : T.length ≤ d) (ha : A ∈ liPrefixClosedCone E T) :
    0 ≤ (liPrefixValue T A).re := by
  have hc : Continuous (fun B : matrixModel (Fin d) => (liPrefixValue T B).re) := by
    simp_rw [← liPrefixPolynomial_value T h]
    apply Complex.continuous_re.comp
    apply (MvPolynomial.continuous_eval _).comp
    exact continuous_pi (fun ij => (continuous_apply ij.2).comp
      ((continuous_apply ij.1).comp continuous_subtype_val))
  exact closure_minimal (fun B hB => (liPrefixCone_value_pos hB).le)
    (isClosed_le continuous_const hc) ha

theorem liPrefixPolynomial_eq_constant {d : ℕ} (T : List (matrixModel (Fin d)))
    (h : T.length = d) : liPrefixPolynomial T =
      MvPolynomial.C (formTopCoefficient d (wedgePrefix (T.map Subtype.val))) := by
  apply MvPolynomial.funext
  intro x
  let A : Matrix (Fin d) (Fin d) ℂ := fun i j => x (i,j)
  change coordinateEval A (liPrefixPolynomial T) = coordinateEval A (MvPolynomial.C _)
  change coordinateEval A (iteratedDirectional _ coordinateDeterminant) = _
  rw [formMixedDeterminant _ 0 (by simp [h]), wedgeValue]
  simp [coordinateEval]

theorem liPrefixCone_terminal_iff {d : ℕ} (E A : matrixModel (Fin d))
    (T : List (matrixModel (Fin d))) (h : T.length = d) :
    A ∈ liPrefixCone E T ↔ 0 < (formTopCoefficient d (wedgePrefix (T.map Subtype.val))).re := by
  simp [liPrefixCone, h, realCoordinateLine_coeff, coordinateLine_coeff_zero,
    liPrefixPolynomial_eq_constant T h, coordinateEval]

theorem liPrefixCone_terminal {d : ℕ} (E : matrixModel (Fin d))
    (T : List (matrixModel (Fin d))) (h : T.length = d)
    (hp : 0 < (formTopCoefficient d (wedgePrefix (T.map Subtype.val))).re) :
    liPrefixCone E T = Set.univ := by
  exact Set.eq_univ_of_forall (fun A => (liPrefixCone_terminal_iff E A T h).mpr hp)

theorem liPrefixWitnessTrace {d : ℕ} (H : matrixModel (Fin d)) :
    coordinateEval 1 (liPrefixPolynomial [H]) = H.val.trace := by
  change coordinateEval 1 (directional H.val coordinateDeterminant) = _
  rw [← directional_coeff_one, coordinateDeterminant, RingHom.map_det]
  convert Matrix.coeff_det_one_add_X_smul_one H.val using 4
  ext i j
  by_cases hij : i = j <;> simp [coordinateLine, Matrix.one_apply, hij]

theorem liHeadWedge_ne_zero {d : ℕ} {H : matrixModel (Fin d)} (hd : 1 ≤ d)
    (hh : H.val.PosSemidef) (h₀ : H.val ≠ 0) : wedgePrefix ([H].map Subtype.val) ≠ 0 := by
  intro hz
  have he := (liPrefixPolynomial_eq_zero_iff [H] (by simpa)).mpr hz
  have ht := liPrefixWitnessTrace H
  rw [he, map_zero] at ht
  exact h₀ (hh.trace_eq_zero_iff.mp ht.symm)

/-- A succession of strict directions after an arbitrary retained prefix. -/
def liStrictContinuation {d : ℕ} (E : matrixModel (Fin d))
    (T B : List (matrixModel (Fin d))) : Prop :=
  T.length + B.length ≤ d ∧
  ∀ j (hj : j < B.length), B[j] ∈ liPrefixCone E (T ++ B.take j)

/-- In an ordinary almost-good prefix only the product *before* each direction is required
to be nonzero.  The last product can vanish. -/
def liAlmostGoodPrefix {d : ℕ} (E : matrixModel (Fin d)) (B : List (matrixModel (Fin d))) : Prop :=
  B.length ≤ d ∧ ∀ j (hj : j < B.length),
    wedgePrefix ((B.take j).map Subtype.val) ≠ 0 ∧ B[j] ∈ liPrefixClosedCone E (B.take j)

/-- Each step retains the previous exterior product and selects a strict continuation. -/
def liRelativeGood {d : ℕ} (E H : matrixModel (Fin d)) (B : List (matrixModel (Fin d))) : Prop :=
  B.length + 1 ≤ d ∧ H.val.PosSemidef ∧ H.val ≠ 0 ∧
  ∀ j (hj : j < B.length), B[j] ∈ liPrefixCone E (H :: B.take j)

/-- Boundary continuations additionally require every partial wedge to be nonzero. -/
def liAlmostGood {d : ℕ} (E H : matrixModel (Fin d)) (B : List (matrixModel (Fin d))) : Prop :=
  B.length + 1 ≤ d ∧ H.val.PosSemidef ∧ H.val ≠ 0 ∧
  ∀ j (hj : j < B.length), B[j] ∈ liPrefixClosedCone E (H :: B.take j) ∧
    wedgePrefix ((H :: B.take (j+1)).map Subtype.val) ≠ 0

/-- The prefix package retains the original exterior factors and its reference. -/
structure liPrefixModel (d : ℕ) where
  reference : matrixModel (Fin d)
  reference_positive : reference.val.PosDef
  factors : List (matrixModel (Fin d))
  length_le : factors.length ≤ d

@[simp] theorem liPrefixPolynomial_empty (d : ℕ) :
    liPrefixPolynomial ([] : List (matrixModel (Fin d))) = coordinateDeterminant := rfl

@[simp] theorem liPrefixValue_empty {d : ℕ} (A : matrixModel (Fin d)) :
    liPrefixValue [] A = A.val.det := by
  rw [← liPrefixPolynomial_value [] (Nat.zero_le d) A]
  simp [coordinateDeterminant_eval]


@[simp] theorem liWedgePrefix_empty (d : ℕ) :
    wedgePrefix ([] : List (Matrix (Fin d) (Fin d) ℂ)) = 1 := rfl

@[simp] theorem liStrictContinuation_empty {d : ℕ} (E : matrixModel (Fin d))
    (T : List (matrixModel (Fin d))) : liStrictContinuation E T [] ↔ T.length ≤ d := by
  simp [liStrictContinuation]

@[simp] theorem liAlmostGoodPrefix_empty {d : ℕ} (E : matrixModel (Fin d)) :
    liAlmostGoodPrefix E [] := by simp [liAlmostGoodPrefix]

theorem liRelativeGood_iff_continuation {d : ℕ} (E H : matrixModel (Fin d))
    (B : List (matrixModel (Fin d))) : liRelativeGood E H B ↔
      H.val.PosSemidef ∧ H.val ≠ 0 ∧ liStrictContinuation E [H] B := by
  simp only [liRelativeGood, liStrictContinuation, List.length_cons, List.length_nil,
    zero_add, List.cons_append, List.nil_append, Nat.add_comm 1 B.length]
  tauto

theorem liStrictContinuation_snoc {d : ℕ} (E : matrixModel (Fin d))
    (T B : List (matrixModel (Fin d))) (A : matrixModel (Fin d)) :
    liStrictContinuation E T (B ++ [A]) ↔ liStrictContinuation E T B ∧
      T.length + B.length < d ∧ A ∈ liPrefixCone E (T ++ B) := by
  constructor
  · rintro ⟨hl, h⟩
    have hn : T.length + B.length < d := by simp at hl; omega
    refine ⟨⟨hn.le, fun j hj => ?_⟩, hn, ?_⟩
    · have hj' : j < (B ++ [A]).length := by simp; omega
      simpa only [List.getElem_append_left hj, List.take_append_of_le_length hj.le] using h j hj'
    · simpa [List.getElem_append_right, List.take_append_of_le_length] using h B.length (by simp)
  · rintro ⟨⟨_,h⟩, hn, ha⟩
    refine ⟨by simp; omega, fun j hj => ?_⟩
    by_cases hlt : j < B.length
    · simpa only [List.getElem_append_left hlt, List.take_append_of_le_length hlt.le] using h j hlt
    · have he : j = B.length := by simp at hj; omega
      subst j
      simpa [List.getElem_append_right, List.take_append_of_le_length] using ha

theorem liPrefix_snoc_nonzero {d : ℕ} {E A : matrixModel (Fin d)}
    {T : List (matrixModel (Fin d))} (h : T.length < d) (hA : A ∈ liPrefixCone E T) :
    wedgePrefix ((T ++ [A]).map Subtype.val) ≠ 0 := by
  intro hz
  have hv := liPrefixCone_value_pos hA
  have hd : d-T.length = d-(T.length+1)+1 := by omega
  have hp : wedgePrefix (T.map Subtype.val) * matrixForm A.val = 0 := by
    simpa [wedgePrefix, List.prod_append] using hz
  rw [liPrefixValue, wedgeValue, hd, pow_succ', ← mul_assoc, hp, zero_mul, map_zero,
    zero_div, Complex.zero_re] at hv
  exact lt_irrefl _ hv

theorem liRelativeGood_partial_ne_zero {d : ℕ} {E H : matrixModel (Fin d)}
    {B : List (matrixModel (Fin d))} (h : liRelativeGood E H B) (j : ℕ) (hj : j ≤ B.length) :
    wedgePrefix ((H :: B.take j).map Subtype.val) ≠ 0 := by
  obtain ⟨hl, hh, h0, hB⟩ := h
  cases j with
  | zero => exact liHeadWedge_ne_zero (by omega) hh h0
  | succ j =>
    have hj' : j < B.length := by omega
    rw [List.take_succ_eq_append_getElem hj']
    apply liPrefix_snoc_nonzero (T := H :: B.take j) _ (hB j hj')
    simp
    omega

theorem liAlmostGood_partial_ne_zero {d : ℕ} {E H : matrixModel (Fin d)}
    {B : List (matrixModel (Fin d))} (h : liAlmostGood E H B) (j : ℕ) (hj : j ≤ B.length) :
    wedgePrefix ((H :: B.take j).map Subtype.val) ≠ 0 := by
  obtain ⟨hl, hh, h0, hB⟩ := h
  cases j with
  | zero => exact liHeadWedge_ne_zero (by omega) hh h0
  | succ j => exact (hB j (by omega)).2

theorem liRelativeGood_almostGood {d : ℕ} {E H : matrixModel (Fin d)}
    {B : List (matrixModel (Fin d))} (h : liRelativeGood E H B) : liAlmostGood E H B :=
  ⟨h.1, h.2.1, h.2.2.1, fun j hj => ⟨subset_closure (h.2.2.2 j hj),
    liRelativeGood_partial_ne_zero h (j+1) (by omega)⟩⟩

theorem liPrefix_top_real {d : ℕ} (T : List (matrixModel (Fin d))) (h : T.length = d) :
    (((formTopCoefficient d (wedgePrefix (T.map Subtype.val))).re : ℝ) : ℂ) =
       formTopCoefficient d (wedgePrefix (T.map Subtype.val)) := by
  have hr := liPrefix_real T (determinantDirection : matrixModel (Fin d))
  rw [liPrefixPolynomial_eq_constant T h] at hr
  simp only [coordinateEval, MvPolynomial.eval_C] at hr
  exact Complex.ext (by simp) (by simpa using (Complex.conj_eq_iff_im.mp hr).symm)

theorem liPrefixValue_last {d : ℕ} (T : List (matrixModel (Fin d))) (B : matrixModel (Fin d))
    (h : T.length + 1 = d) : liPrefixValue T B =
      formTopCoefficient d (wedgePrefix ((T ++ [B]).map Subtype.val)) := by
  have hn : d - T.length = 1 := by omega
  simp [liPrefixValue, wedgeValue, hn, wedgePrefix, List.prod_append]

theorem liPrefix_last_closed_positive {d : ℕ} {E A : matrixModel (Fin d)}
    {T : List (matrixModel (Fin d))} (h : T.length+1 = d)
    (hA : A ∈ liPrefixClosedCone E T) (hne : wedgePrefix ((T ++ [A]).map Subtype.val) ≠ 0) :
    0 < (formTopCoefficient d (wedgePrefix ((T ++ [A]).map Subtype.val))).re := by
  let U := T ++ [A]
  have hU : U.length = d := by simpa [U] using h
  have hr := liPrefixClosedCone_value_nonneg (by omega) hA
  rw [liPrefixValue_last T A h] at hr
  refine lt_of_le_of_ne hr (fun hz => ?_)
  have htop := liPrefix_top_real U hU
  change 0 = (formTopCoefficient d (wedgePrefix (U.map Subtype.val))).re at hz
  rw [← hz, Complex.ofReal_zero] at htop
  apply hne
  apply (liPrefixPolynomial_eq_zero_iff U hU.le).mp
  simp only [liPrefixPolynomial_eq_constant U hU, ← htop, map_zero]

theorem liAlmostGood_terminal_positive {d : ℕ} {E H : matrixModel (Fin d)}
    {B : List (matrixModel (Fin d))} (h : liAlmostGood E H B) (hl : B.length+1=d) :
    0 < (formTopCoefficient d (wedgePrefix ((H::B).map Subtype.val))).re := by
  induction B using List.reverseRecOn with
  | nil =>
    have ht := liPrefixWitnessTrace H
    rw [liPrefixPolynomial_eq_constant [H] (by simpa using hl)] at ht
    simp only [coordinateEval, MvPolynomial.eval_C] at ht
    rw [ht]
    exact (RCLike.pos_iff.mp (lt_of_le_of_ne h.2.1.trace_nonneg
      (fun hz => h.2.2.1 (h.2.1.trace_eq_zero_iff.mp hz.symm)))).1
  | append_singleton B A _ =>
    have hs := h.2.2.2 B.length (by simp)
    have hx : A ∈ liPrefixClosedCone E (H :: B) := by
      simpa [List.getElem_append_right, List.take_append_of_le_length] using hs.1
    have hn : wedgePrefix (((H :: B) ++ [A]).map Subtype.val) ≠ 0 := by
      have ht : (B ++ [A]).take (B.length+1) = B ++ [A] := (List.take_eq_self_iff _).mpr (by simp)
      simpa only [ht, List.cons_append] using hs.2
    exact liPrefix_last_closed_positive (T := H :: B) (by simpa using hl) hx hn

theorem liRelativeGood_terminal_positive {d : ℕ} {E H : matrixModel (Fin d)}
    {B : List (matrixModel (Fin d))} (h : liRelativeGood E H B) (hl : B.length+1=d) :
    0 < (formTopCoefficient d (wedgePrefix ((H::B).map Subtype.val))).re :=
  liAlmostGood_terminal_positive (liRelativeGood_almostGood h) hl

theorem liTerminalPositiveConstantCone {d : ℕ} (E : matrixModel (Fin d))
    (T : List (matrixModel (Fin d))) (h : T.length=d)
    (hp : 0 < (formTopCoefficient d (wedgePrefix (T.map Subtype.val))).re) :
    ∃ c : ℝ, ∃ hc : 0 < c,
      liPrefixPolynomial T = (positiveConstantCone E c hc).polynomial ∧
      liPrefixCone E T = hyperbolicOpenCone (positiveConstantCone E c hc) ∧
      liPrefixClosedCone E T = hyperbolicClosedCone (positiveConstantCone E c hc) := by
  refine ⟨_, hp, ?_, ?_, ?_⟩
  · change liPrefixPolynomial T = MvPolynomial.C _
    rw [liPrefix_top_real T h, liPrefixPolynomial_eq_constant T h]
  · rw [liPrefixCone_terminal E T h hp, positiveConstant_openCone]
  · rw [liPrefixClosedCone, liPrefixCone_terminal E T h hp, closure_univ, positiveConstant_closedCone]

namespace liPrefixModel

def polynomial {d : ℕ} (P : liPrefixModel d) := liPrefixPolynomial P.factors
def normalizedValue {d : ℕ} (P : liPrefixModel d) := liPrefixValue P.factors
def cone {d : ℕ} (P : liPrefixModel d) := liPrefixCone P.reference P.factors
def closedCone {d : ℕ} (P : liPrefixModel d) := liPrefixClosedCone P.reference P.factors
def theta {d : ℕ} (P : liPrefixModel d) := wedgePrefix (P.factors.map Subtype.val)
def good {d : ℕ} (P : liPrefixModel d) := liStrictContinuation P.reference [] P.factors
def strictContinuation {d : ℕ} (P : liPrefixModel d) := liStrictContinuation P.reference P.factors
def relativelyGood {d : ℕ} (P : liPrefixModel d) : Prop :=
  match P.factors with | [] => True | H :: B => liRelativeGood P.reference H B
def almostGood {d : ℕ} (P : liPrefixModel d) : Prop :=
  match P.factors with | [] => True | H :: B => liAlmostGood P.reference H B
def almostGoodPrefix {d : ℕ} (P : liPrefixModel d) := liAlmostGoodPrefix P.reference P.factors

end liPrefixModel

/-- The normalized polynomial and the unnormalized exterior polynomial induce exactly
the same signs in all of Li's inequalities, including the reference coefficient. -/
theorem liPrefixCone_mem_iff_wedge {d : ℕ} (E A : matrixModel (Fin d))
    (T : List (matrixModel (Fin d))) (h : T.length ≤ d) :
    A ∈ liPrefixCone E T ↔ ∀ k ≤ d - T.length,
      0 < (formTopCoefficient d (wedgePrefix (T.map Subtype.val) *
        (matrixForm E.val ^ k * matrixForm A.val ^ (d-T.length-k)))).re := by
  change (_ ∧ _) ↔ _
  rw [and_iff_right h]
  apply forall_congr'
  intro k
  apply forall_congr'
  intro hk
  rw [liPrefixLine_coeff T h A E k, ite_eq_left hk]
  simp only [Complex.mul_re, Complex.natCast_re, Complex.natCast_im, zero_mul, sub_zero]
  rw [← Complex.ofReal_natCast ((d-T.length).factorial), Complex.div_ofReal_re]
  have hc : 0 < ((d-T.length).choose k : ℝ) := Nat.cast_pos.mpr (Nat.choose_pos hk)
  have hf : 0 < ((d-T.length).factorial : ℝ) := Nat.cast_pos.mpr (Nat.factorial_pos _)
  rw [mul_pos_iff_of_pos_left hc, div_pos_iff_of_pos_right hf]

theorem liPrefixPolynomial_snoc {d : ℕ} (T : List (matrixModel (Fin d))) (A : matrixModel (Fin d)) :
    liPrefixPolynomial (T++[A]) = directional A.val (liPrefixPolynomial T) := by
  change liPrefixPolynomial (T++[A]) = liPrefixPolynomial ([A]++T)
  exact iteratedDirectional_perm (List.perm_append_comm.map Subtype.val) coordinateDeterminant

theorem liE11_psd : (Matrix.diagonal (fun i : Fin 2 => (if i = 0 then 1 else 0 : ℂ))).PosSemidef :=
  Matrix.PosSemidef.diagonal (fun i => by split <;> simp)

def liE11 : matrixModel (Fin 2) := ⟨_, liE11_psd.isHermitian⟩

theorem liE11_ne_zero : liE11.val ≠ 0 := by
  intro hz
  have h := congrArg (fun M : Matrix (Fin 2) (Fin 2) ℂ => M 0 0) hz
  simp [liE11] at h

theorem liE11_singular : liE11.val.det = 0 := by
  norm_num [liE11, Matrix.det_fin_two]

theorem liE11_polynomial : liPrefixPolynomial [liE11] = MvPolynomial.X (1,1) := by
  change directional liE11.val coordinateDeterminant = _
  rw [coordinateDeterminant, Matrix.det_fin_two]
  simp [directional_sub, directional_mul, directional_X, liE11]

theorem liE11_line (A : matrixModel (Fin 2)) :
    realCoordinateLine (liPrefixPolynomial [liE11]) A determinantDirection =
      Polynomial.X + Polynomial.C (A.val 1 1).re := by
  apply Polynomial.map_injective Complex.ofRealHom Complex.ofReal_injective
  rw [realCoordinateLine_complexification _ (liPrefix_real [liE11]), liE11_polynomial]
  have hr : ((A.val 1 1).re : ℂ) = A.val 1 1 := Complex.ext (by simp)
    (by simpa using (Complex.conj_eq_iff_im.mp (A.property.apply 1 1)).symm)
  simp [coordinateLine, determinantDirection, add_comm, hr]

def liE11_coneModel : coneModel (Fin 2) where
  polynomial := liPrefixPolynomial [liE11]
  degree := 1
  direction := determinantDirection
  realRestriction := liPrefix_real _
  homogeneous := by rw [liE11_polynomial]; exact MvPolynomial.isHomogeneous_X _ _
  direction_positive := by simp [liE11_polynomial, determinantDirection, coordinateEval]
  line_splits := fun A => by rw [liE11_line]; exact Polynomial.Splits.X_add_C _

theorem liE11_actual_cone :
    liPrefixCone determinantDirection [liE11] = {A : matrixModel (Fin 2) | 0 < (A.val 1 1).re} := by
  refine (liPrefixCone_eq_hyperbolic determinantDirection [liE11] (by decide) liE11_coneModel rfl rfl).trans ?_
  ext A
  rw [mem_hyperbolicOpenCone_iff]
  change (∀ t ∈ (realCoordinateLine (liPrefixPolynomial [liE11]) A determinantDirection).roots,
    t < 0) ↔ _
  simp [liE11_line, Polynomial.roots_X_add_C]

theorem liE11_relative : liRelativeGood determinantDirection liE11 [determinantDirection] := by
  refine ⟨by decide, liE11_psd, liE11_ne_zero, fun j hj => ?_⟩
  have h : j=0 := by simpa using hj
  subst j
  change determinantDirection ∈ liPrefixCone determinantDirection [liE11]
  rw [liE11_actual_cone]
  simp [determinantDirection]

theorem liE11_terminal :
    liAlmostGood determinantDirection liE11 [determinantDirection] ∧
    liPrefixPolynomial [liE11, determinantDirection] = 1 ∧
    liPrefixCone determinantDirection [liE11, determinantDirection] = Set.univ ∧
    liPrefixClosedCone determinantDirection [liE11, determinantDirection] = Set.univ := by
  have htop := liRelativeGood_terminal_positive liE11_relative (by decide)
  have hfull := liPrefixCone_terminal determinantDirection _ (by decide) htop
  refine ⟨liRelativeGood_almostGood liE11_relative, ?_, hfull, ?_⟩
  · change liPrefixPolynomial ([liE11] ++ [determinantDirection]) = 1
    rw [liPrefixPolynomial_snoc, liE11_polynomial, directional_X]
    simp [determinantDirection]
  · rw [liPrefixClosedCone, hfull, closure_univ]

theorem liStrictContinuation_partial_ne_zero {d : ℕ} {E : matrixModel (Fin d)}
    {T B : List (matrixModel (Fin d))} (h : liStrictContinuation E T B)
    (h₀ : wedgePrefix (T.map Subtype.val) ≠ 0) (j : ℕ) (hj : j ≤ B.length) :
    wedgePrefix ((T ++ B.take j).map Subtype.val) ≠ 0 := by
  cases j with
  | zero => simpa using h₀
  | succ j =>
    have hj' : j < B.length := by omega
    rw [List.take_succ_eq_append_getElem hj', ← List.append_assoc]
    have hl := h.1
    have hk : (T ++ B.take j).length < d := by
      simp only [List.length_append, List.length_take]
      omega
    exact liPrefix_snoc_nonzero hk (h.2 j hj')

theorem liAlmostGood_snoc {d : ℕ} (E H : matrixModel (Fin d)) (B : List (matrixModel (Fin d)))
    (A : matrixModel (Fin d)) :
    liAlmostGood E H (B ++ [A]) ↔ liAlmostGood E H B ∧ B.length+1 < d ∧
      A ∈ liPrefixClosedCone E (H::B) ∧
      wedgePrefix (((H::B)++[A]).map Subtype.val) ≠ 0 := by
  constructor
  · rintro ⟨hl,hh,h₀,hB⟩
    have hn : B.length + 1 < d := by simpa using hl
    have hs := hB B.length (by simp)
    have ht : (B++[A]).take (B.length+1) = B++[A] := (List.take_eq_self_iff _).mpr (by simp)
    refine ⟨⟨hn.le, hh, h₀, fun j hj => ?_⟩, hn, ?_, ?_⟩
    · have hj' : j<(B++[A]).length := by simp; omega
      simpa only [List.getElem_append_left hj, List.take_append_of_le_length hj.le,
        List.take_append_of_le_length (Nat.succ_le_of_lt hj)] using hB j hj'
    · simpa [List.getElem_append_right, List.take_append_of_le_length] using hs.1
    · simpa only [ht, List.cons_append] using hs.2
  · rintro ⟨⟨_, hh, h₀, hB⟩, hn, ha, hb⟩
    refine ⟨by simpa using hn, hh, h₀, fun j hj => ?_⟩
    by_cases hlt : j < B.length
    · simpa only [List.getElem_append_left hlt, List.take_append_of_le_length hlt.le,
        List.take_append_of_le_length (Nat.succ_le_of_lt hlt)] using hB j hlt
    · have he : j=B.length := by simp at hj; omega
      subst j
      have ht : (B++[A]).take (B.length+1) = B++[A] := (List.take_eq_self_iff _).mpr (by simp)
      exact ⟨by simpa [List.getElem_append_right, List.take_append_of_le_length] using ha,
        by simpa only [ht, List.cons_append] using hb⟩

theorem liPrefix_last_strict_positive {d : ℕ} {E A : matrixModel (Fin d)}
    {T : List (matrixModel (Fin d))} (h : T.length+1 = d) (ha : A ∈ liPrefixCone E T) :
    0 < (formTopCoefficient d (wedgePrefix ((T++[A]).map Subtype.val))).re := by
  rw [← liPrefixValue_last T A h]
  exact liPrefixCone_value_pos ha

private theorem liEmpty_terminal_positive {d : ℕ} (h : ([] : List (matrixModel (Fin d))).length=d) :
    0 < (formTopCoefficient d (wedgePrefix ([] : List (Matrix (Fin d) (Fin d) ℂ)))).re := by
  have hc := congrArg (coordinateEval (1 : Matrix (Fin d) (Fin d) ℂ)) (liPrefixPolynomial_eq_constant [] h)
  rw [liPrefixPolynomial_empty, coordinateDeterminant_eval, Matrix.det_one] at hc
  simp only [coordinateEval, MvPolynomial.eval_C, List.map_nil] at hc
  rw [← hc]
  norm_num

theorem liGoodPrefix_terminal_positive {d : ℕ} {E : matrixModel (Fin d)}
    {B : List (matrixModel (Fin d))} (h : liStrictContinuation E [] B) (hl : B.length=d) :
    0 < (formTopCoefficient d (wedgePrefix (B.map Subtype.val))).re := by
  induction B using List.reverseRecOn with
  | nil => exact liEmpty_terminal_positive hl
  | append_singleton B A _ =>
    obtain ⟨_, _, ha⟩ := (liStrictContinuation_snoc E [] B A).mp h
    exact liPrefix_last_strict_positive (T := B) (by simpa using hl) (by simpa using ha)

theorem liAlmostGoodPrefix_terminal_nonneg {d : ℕ} {E : matrixModel (Fin d)}
    {B : List (matrixModel (Fin d))} (h : liAlmostGoodPrefix E B) (hl : B.length=d) :
    0 ≤ (formTopCoefficient d (wedgePrefix (B.map Subtype.val))).re := by
  induction B using List.reverseRecOn with
  | nil => exact (liEmpty_terminal_positive hl).le
  | append_singleton B A _ =>
    have hdir := (h.2 B.length (by simp)).2
    have ha : A ∈ liPrefixClosedCone E B := by
      simpa [List.getElem_append_right, List.take_append_of_le_length] using hdir
    have hsum : B.length+1=d := by simpa using hl
    rw [← liPrefixValue_last B A hsum]
    exact liPrefixClosedCone_value_nonneg (by omega) ha

theorem liAlmostGoodPrefix_terminal_positive {d : ℕ} {E : matrixModel (Fin d)}
    {B : List (matrixModel (Fin d))} (h : liAlmostGoodPrefix E B) (hl : B.length=d)
    (hθ : wedgePrefix (B.map Subtype.val) ≠ 0) :
    0 < (formTopCoefficient d (wedgePrefix (B.map Subtype.val))).re := by
  induction B using List.reverseRecOn with
  | nil => exact liEmpty_terminal_positive hl
  | append_singleton B A _ =>
    have hdir := (h.2 B.length (by simp)).2
    have ha : A ∈ liPrefixClosedCone E B := by
      simpa [List.getElem_append_right, List.take_append_of_le_length] using hdir
    exact liPrefix_last_closed_positive (T := B) (by simpa using hl) ha hθ

theorem liE11_actual_closedCone :
    liPrefixClosedCone determinantDirection [liE11] = {A : matrixModel (Fin 2) | 0 ≤ (A.val 1 1).re} := by
  rw [liPrefixClosedCone, liE11_actual_cone]
  apply Set.Subset.antisymm
  · apply closure_minimal
    · intro A hA
      change 0 < (A.val 1 1).re at hA
      exact hA.le
    · exact isClosed_le continuous_const (Complex.continuous_re.comp
        ((continuous_apply 1).comp ((continuous_apply 1).comp continuous_subtype_val)))
  · intro A hA
    have hherm (t : ℝ) : (t • (1 : Matrix (Fin 2) (Fin 2) ℂ) + A.val).IsHermitian :=
      (Matrix.isHermitian_one.smul (IsSelfAdjoint.all t)).add A.property
    let B (t : ℝ) : matrixModel (Fin 2) := ⟨_, hherm t⟩
    have hc : Continuous B := by apply Continuous.subtype_mk; fun_prop
    have h0 : B 0 = A := by apply Subtype.ext; simp [B]
    have hl := hc.continuousAt.tendsto.comp tendsto_one_div_add_atTop_nhds_zero_nat
    have hlim : Filter.Tendsto (fun n : ℕ => B (1 / ((n : ℝ)+1))) Filter.atTop (nhds A) := by
      simpa [h0, Function.comp_def] using hl
    apply mem_closure_of_tendsto hlim
    apply Filter.Eventually.of_forall
    intro n
    change 0 < (((1 / ((n : ℝ)+1)) • (1 : Matrix (Fin 2) (Fin 2) ℂ) + A.val) 1 1).re
    rw [Matrix.add_apply, Matrix.smul_apply, Matrix.one_apply_eq, Complex.add_re]
    rw [Complex.real_smul, mul_one, Complex.ofReal_re]
    exact add_pos_of_pos_of_nonneg (by positivity) hA

/-- Scalar density of the reference volume Ω^d/d! in the fixed exterior coordinates. -/
theorem liReferenceVolume_density {d : ℕ} (E : matrixModel (Fin d)) :
    formTopCoefficient d (matrixForm E.val ^ d) / (d.factorial : ℂ) = E.val.det := by
  rw [formDeterminant]
  have hn : (d.factorial : ℂ) ≠ 0 := Nat.cast_ne_zero.mpr (Nat.factorial_ne_zero d)
  field_simp

/-- Li's P_Θ, measured in the volume E^d/d!.  The mixed derivative in fixed coordinates
is first multiplied by the remaining factorial and then divided by the reference density. -/
def liReferencePrefixPolynomial {d : ℕ} (E : matrixModel (Fin d)) (T : List (matrixModel (Fin d))) :
    CoordinatePolynomial (Fin d) :=
  MvPolynomial.C (((((d-T.length).factorial : ℝ) / E.val.det.re) : ℝ) : ℂ) * liPrefixPolynomial T

theorem liReferencePrefixPolynomial_value {d : ℕ} (E A : matrixModel (Fin d)) (hE : E.val.PosDef)
    (T : List (matrixModel (Fin d))) (h : T.length ≤ d) :
    coordinateEval A.val (liReferencePrefixPolynomial E T) =
      formTopCoefficient d (wedgePrefix (T.map Subtype.val) * matrixForm A.val ^ (d - T.length)) /
        E.val.det := by
  have hrs : star E.val.det = E.val.det := by rw [← Matrix.det_conjTranspose, E.property.eq]
  have hrc : (E.val.det.re : ℂ) = E.val.det := Complex.ext (by simp)
    (by simpa using (Complex.conj_eq_iff_im.mp hrs).symm)
  rw [liReferencePrefixPolynomial, map_mul, liPrefixPolynomial_value T h A]
  have hc (c : ℂ) : coordinateEval A.val (MvPolynomial.C c) = c := by simp [coordinateEval]
  rw [hc]
  rw [Complex.ofReal_div, Complex.ofReal_natCast, hrc, liPrefixValue, wedgeValue]
  have hn : ((d-T.length).factorial : ℂ) ≠ 0 := Nat.cast_ne_zero.mpr (Nat.factorial_ne_zero _)
  field_simp [hn, hE.det_pos.ne']

theorem liRealCoordinateLine_scale {d : ℕ} (p : CoordinatePolynomial (Fin d)) (c : ℝ)
    (A E : matrixModel (Fin d)) :
    realCoordinateLine (MvPolynomial.C (c : ℂ) * p) A E = Polynomial.C c * realCoordinateLine p A E := by
  ext k
  simp [realCoordinateLine_coeff, coordinateLine, Polynomial.coeff_C_mul, Complex.mul_re]

theorem liPrefixCone_iff_reference_polynomial {d : ℕ} (E A : matrixModel (Fin d)) (hE : E.val.PosDef)
    (T : List (matrixModel (Fin d))) (h : T.length ≤ d) :
    A ∈ liPrefixCone E T ↔ ∀ k ≤ d - T.length,
      0 < (realCoordinateLine (liReferencePrefixPolynomial E T) A E).coeff k := by
  have hp : 0 < E.val.det.re := (RCLike.pos_iff.mp hE.det_pos).1
  have hc : 0 < ((d - T.length).factorial : ℝ) / E.val.det.re :=
    div_pos (Nat.cast_pos.mpr (Nat.factorial_pos _)) hp
  simp only [liPrefixCone, Set.mem_ofPred_eq, h, true_and, liReferencePrefixPolynomial,
    liRealCoordinateLine_scale, Polynomial.coeff_C_mul, mul_pos_iff_of_pos_left hc]

def liPrefixModel.referencePolynomial {d : ℕ} (P : liPrefixModel d) :=
  liReferencePrefixPolynomial P.reference P.factors

end
end AnisotropicBarriers
