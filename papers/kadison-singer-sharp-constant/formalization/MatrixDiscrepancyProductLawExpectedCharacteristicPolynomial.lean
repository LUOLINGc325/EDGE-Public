import MatrixDiscrepancyExpectedDeterminantForPointsAndLines
import MatrixDiscrepancyQuadraticDeterminantTermOfAPlaneLaw
import MatrixDiscrepancyPairedDeterminantAndCovariance
import MatrixDiscrepancyFiniteOriginalSupportLawInterface
import Mathlib.Algebra.MonoidAlgebra.Basic
import Mathlib.LinearAlgebra.Matrix.Charpoly.Coeff
import Mathlib.Algebra.Polynomial.Degree.IsMonicOfDegree

open Matrix
open scoped BigOperators

namespace AnisotropicBarriers

variable {ι : Type*} [Fintype ι] [DecidableEq ι]

/-- A two-plane basis column, with arbitrary zero vectors in lower dimensions. -/
noncomputable def lawPlaneAxis (L : planeLaw ι) (a : Fin 2) : ι → ℂ :=
  if hd : L.dimension = 2 then planeDetAxis L hd a else 0

/-- Average the translated determinant as a multivariate polynomial. -/
noncomputable def lawExpectedDetPolynomial (L : planeLaw ι) : CoordinatePolynomial ι :=
  ∑ Y ∈ finiteLawSupport L.law, MvPolynomial.C (L.law.weights Y : ℂ) *
    coordinateShift (-planeCentered L Y) coordinateDeterminant

theorem lawExpectedDetPolynomial_eval (L : planeLaw ι) (X : Matrix ι ι ℂ) :
    coordinateEval X (lawExpectedDetPolynomial L) =
      finiteLawExpect L.law (fun Y => (X - planeCentered L Y).det) := by
  simp only [lawExpectedDetPolynomial, finiteLawExpect, map_sum, map_mul,
    coordinateShift_eval, coordinateDeterminant_eval, sub_eq_add_neg]
  apply Finset.sum_congr rfl
  intro Y hY
  simp [coordinateEval, Complex.real_smul]

theorem lawLowDimensionNamed {ι : Type*} [Fintype ι] [DecidableEq ι] (L : planeLaw ι)
    (hlo : L.dimension ≤ 1) (X : Matrix ι ι ℂ) :
    finiteLawExpect L.law (fun Y => (X-planeCentered L Y).det) = X.det := by
  by_cases hX : X.IsHermitian
  · have hq : L.law ∈ Set.range (Convexity.StdSimplex.map (Subtype.val : ↥L.law.weights.support → matrixModel ι)) := by
      apply (Convexity.StdSimplex.mem_range_map_iff _ _).2
      intro v hv
      apply Finsupp.notMem_support_iff.mp
      intro hmem
      exact hv ⟨⟨v,hmem⟩,rfl⟩
    obtain ⟨q,hq⟩ := hq
    have h := planeDetZeroOne L hlo q ⟨X,hX⟩
    change finiteLawExpect (q.map Subtype.val)
      (fun Y => (X-(Y.val-finiteLawExpect (q.map Subtype.val) (fun Z => Z.val))).det) = X.det at h
    rw [hq] at h
    exact h
  · exact planeExpectedDetZeroOne L hlo X

/-- One actual marginal corresponds exactly to one paired operator. -/
theorem lawExpectedDetPolynomial_eq_pairStep (L : planeLaw ι) :
    lawExpectedDetPolynomial L = pairStep (lawPlaneAxis L 0) (lawPlaneAxis L 1)
      (planeVarianceValue L) coordinateDeterminant := by
  classical
  apply MvPolynomial.funext
  intro x
  let X : Matrix ι ι ℂ := fun i j => x (i,j)
  change coordinateEval X (lawExpectedDetPolynomial L) =
    coordinateEval X (pairStep (lawPlaneAxis L 0) (lawPlaneAxis L 1)
      (planeVarianceValue L) coordinateDeterminant)
  rw [lawExpectedDetPolynomial_eval]
  by_cases hd : L.dimension = 2
  · rw [planeDetTwo L hd X]
    simp only [pairStep, map_sub, map_mul]
    have hc : coordinateEval X (MvPolynomial.C (planeVarianceValue L : ℂ)) =
        (planeVarianceValue L : ℂ) := by simp [coordinateEval]
    rw [hc, coordinateDeterminant_eval]
    simp only [lawPlaneAxis, dif_pos hd, rankOneMatrix, planeMixedCofactor]
    rfl
  · have hlo : L.dimension ≤ 1 := by have := L.dimension_le_two; omega
    rw [lawLowDimensionNamed L hlo X, planeVariance_low_dimension L (by omega)]
    simp [pairStep, coordinateDeterminant_eval]

/-- Constant directional derivatives commute with arbitrary translations. -/
theorem directional_coordinateShift (H K : Matrix ι ι ℂ) (p : CoordinatePolynomial ι) :
    directional H (coordinateShift K p) = coordinateShift K (directional H p) := by
  induction p using MvPolynomial.induction_on with
  | C c => simp [coordinateShift, directional_C]
  | add p q hp hq => simp [directional_add, hp, hq]
  | mul_X p ij hp =>
    simp only [map_mul, directional_mul, directional_X, map_add, hp]
    simp [coordinateShift, directional_add, directional_X, directional_C]

/-- Consequently every pair operator commutes with every translation. -/
theorem pairStep_coordinateShift (l r : ι → ℂ) (w : ℝ)
    (K : Matrix ι ι ℂ) (p : CoordinatePolynomial ι) :
    pairStep l r w (coordinateShift K p) = coordinateShift K (pairStep l r w p) := by
  simp only [pairStep, map_sub, map_mul, directional_coordinateShift]
  simp [coordinateShift]

/-- Averaging an arbitrary coordinate polynomial after centered translation. -/
noncomputable def lawAverage (L : planeLaw ι) (p : CoordinatePolynomial ι) : CoordinatePolynomial ι :=
  ∑ Y ∈ finiteLawSupport L.law, MvPolynomial.C (L.law.weights Y : ℂ) *
    coordinateShift (-planeCentered L Y) p

theorem lawAverage_det (L : planeLaw ι) :
    lawAverage L coordinateDeterminant = lawExpectedDetPolynomial L := rfl

theorem pairStep_additive (l r : ι → ℂ) (w : ℝ) (p q : CoordinatePolynomial ι) :
    pairStep l r w (p+q) = pairStep l r w p + pairStep l r w q := by
  simp only [pairStep, directional_add, mul_add]
  abel

theorem pairStep_sum {α : Type*} (s : Finset α) (l r : ι → ℂ) (w : ℝ)
    (f : α → CoordinatePolynomial ι) :
    pairStep l r w (∑ a ∈ s, f a) = ∑ a ∈ s, pairStep l r w (f a) := by
  classical
  induction s using Finset.induction_on with
  | empty => simp [pairStep, directional_zero_polynomial]
  | @insert a s ha ih => simp [ha, pairStep_additive, ih]

/-- The constant-coefficient paired operator commutes with averaging the
actual translated finite law. -/
theorem lawAverage_pairStep (L : planeLaw ι) (l r : ι → ℂ) (w : ℝ)
    (p : CoordinatePolynomial ι) :
    lawAverage L (pairStep l r w p) = pairStep l r w (lawAverage L p) := by
  unfold lawAverage
  rw [pairStep_sum]
  apply Finset.sum_congr rfl
  intro Y hY
  rw [pairStep_C_mul, pairStep_coordinateShift]

/-- Integrating one additional actual law acts by its paired factor, even
after arbitrary earlier factors; no commutation of random variables is assumed. -/
theorem lawAverage_pairPolynomialOn {Λ : Type*} (L : Λ → planeLaw ι)
    (labels : List Λ) (a : Λ) :
    lawAverage (L a) (pairPolynomialOn labels (fun b => lawPlaneAxis (L b) 0)
      (fun b => lawPlaneAxis (L b) 1) (fun b => planeVarianceValue (L b))) =
    pairStep (lawPlaneAxis (L a) 0) (lawPlaneAxis (L a) 1) (planeVarianceValue (L a))
      (pairPolynomialOn labels (fun b => lawPlaneAxis (L b) 0)
        (fun b => lawPlaneAxis (L b) 1) (fun b => planeVarianceValue (L b))) := by
  induction labels with
  | nil => exact lawAverage_det (L a) |>.trans (lawExpectedDetPolynomial_eq_pairStep (L a))
  | cons b bs ih =>
    simp only [pairPolynomialOn, List.foldr_cons] at ih ⊢
    rw [lawAverage_pairStep, ih, pairStep_comm]

/-- Successive averaging of centered plane laws, in any specified order. -/
noncomputable def lawAverageOn {Λ : Type*} (L : Λ → planeLaw ι) (labels : List Λ) :
    CoordinatePolynomial ι := labels.foldr (fun a p => lawAverage (L a) p) coordinateDeterminant

theorem lawAverageOn_eq_pairPolynomialOn {Λ : Type*} (L : Λ → planeLaw ι) (labels : List Λ) :
    lawAverageOn L labels = pairPolynomialOn labels (fun a => lawPlaneAxis (L a) 0)
      (fun a => lawPlaneAxis (L a) 1) (fun a => planeVarianceValue (L a)) := by
  induction labels with
  | nil => rfl
  | cons a as ih =>
    change lawAverage (L a) (lawAverageOn L as) = _
    rw [ih, lawAverage_pairPolynomialOn]
    rfl

 
noncomputable def planeIndependentLaw {Λ : Type*} [Fintype Λ]
    (L : Λ → planeLaw ι) : finiteLaw (Λ → matrixModel ι) :=
  finiteLawProduct (fun _ => matrixModel ι) (fun a => (L a).law)

/-- Expected determinant polynomial under the actual independent product law. -/
noncomputable def productExpectedDetPolynomial {Λ : Type*} [Fintype Λ]
    (L : Λ → planeLaw ι) : CoordinatePolynomial ι :=
  ∑ Y ∈ finiteLawSupport (planeIndependentLaw L),
    MvPolynomial.C ((planeIndependentLaw L).weights Y : ℂ) *
      coordinateShift (-(∑ a, planeCentered (L a) (Y a))) coordinateDeterminant

theorem productExpectedDetPolynomial_eval {Λ : Type*} [Fintype Λ]
    (L : Λ → planeLaw ι) (X : Matrix ι ι ℂ) :
    coordinateEval X (productExpectedDetPolynomial L) =
      finiteLawExpect (planeIndependentLaw L)
        (fun Y => (X - ∑ a, planeCentered (L a) (Y a)).det) := by
  simp only [productExpectedDetPolynomial, finiteLawExpect, map_sum, map_mul,
    coordinateShift_eval, coordinateDeterminant_eval, sub_eq_add_neg]
  apply Finset.sum_congr rfl
  intro Y hY
  simp [coordinateEval, Complex.real_smul]

/-- The sequential average is the full paired polynomial, including an empty family. -/
theorem lawAverageOn_eq_pairPolynomial {Λ : Type*} [Fintype Λ]
    (L : Λ → planeLaw ι) :
    lawAverageOn L Finset.univ.toList = pairPolynomial (fun a => lawPlaneAxis (L a) 0)
      (fun a => lawPlaneAxis (L a) 1) (fun a => planeVarianceValue (L a)) :=
  lawAverageOn_eq_pairPolynomialOn L _

end AnisotropicBarriers


open Matrix
open scoped BigOperators

namespace AnisotropicBarriers
namespace ProductAverageCore
noncomputable section

variable {V : Type*} [AddCommGroup V]

def translation : Multiplicative V →* Module.End ℂ (V → ℂ) where
  toFun v := {
    toFun := fun f x => f (x - v.toAdd)
    map_add' := fun _ _ => rfl
    map_smul' := fun _ _ => rfl }
  map_one' := by
    ext f x
    change f (x - 0) = f x
    rw [sub_zero]
  map_mul' v w := by
    ext f x
    change f (x - (v.toAdd + w.toAdd)) = f (x - v.toAdd - w.toAdd)
    rw [sub_add_eq_sub_sub]

def action : AddMonoidAlgebra ℂ V →ₐ[ℂ] Module.End ℂ (V → ℂ) :=
  AddMonoidAlgebra.lift ℂ _ V translation

theorem action_single (v : V) (c : ℂ) (f : V → ℂ) (x : V) :
    action (AddMonoidAlgebra.single v c) f x = c * f (x - v) := by
  rw [action, AddMonoidAlgebra.lift_single]
  rfl

variable {ι Λ : Type*} [Fintype ι] [DecidableEq ι]

def marginal (L : planeLaw ι) : AddMonoidAlgebra ℂ (Matrix ι ι ℂ) :=
  ∑ y ∈ finiteLawSupport L.law,
    AddMonoidAlgebra.single (planeCentered L y) (L.law.weights y : ℂ)

theorem marginal_eval (L : planeLaw ι) (p : CoordinatePolynomial ι) (X : Matrix ι ι ℂ) :
    action (marginal L) (fun A => coordinateEval A p) X = coordinateEval X (lawAverage L p) := by
  simp only [marginal, lawAverage, map_sum, LinearMap.sum_apply, Finset.sum_apply, action_single,
    map_mul, coordinateShift_eval, sub_eq_add_neg]
  apply Finset.sum_congr rfl
  intro y _
  simp [coordinateEval]

theorem average_list (L : Λ → planeLaw ι) (s : List Λ) (X : Matrix ι ι ℂ) :
    coordinateEval X (lawAverageOn L s) =
      action ((s.map (fun a => marginal (L a))).prod) Matrix.det X := by
  induction s generalizing X with
  | nil => simpa [lawAverageOn] using coordinateDeterminant_eval X
  | cons a s ih =>
    change coordinateEval X (lawAverage (L a) (lawAverageOn L s)) = _
    rw [← marginal_eval, List.map_cons, List.prod_cons, map_mul, Module.End.mul_apply]
    exact congrArg (fun f => action (marginal (L a)) f X) (funext ih)

theorem marginal_expansion [Fintype Λ] [DecidableEq Λ] (L : Λ → planeLaw ι) :
    (Finset.univ.toList.map (fun a => marginal (L a))).prod =
      ∑ y ∈ Fintype.piFinset (fun a => finiteLawSupport (L a).law),
        AddMonoidAlgebra.single (∑ a, planeCentered (L a) (y a))
          (∏ a, ((L a).law.weights (y a) : ℂ)) := by
  classical
  rw [Finset.prod_map_toList]
  unfold marginal
  rw [Finset.prod_univ_sum]
  apply Finset.sum_congr rfl
  intro y _
  exact AddMonoidAlgebra.prod_single _ _ _

theorem product_eq_list [Fintype Λ] (L : Λ → planeLaw ι) :
    productExpectedDetPolynomial L = lawAverageOn L Finset.univ.toList := by
  classical
  apply MvPolynomial.funext
  intro x
  let X : Matrix ι ι ℂ := fun i j => x (i,j)
  change coordinateEval X (productExpectedDetPolynomial L) = coordinateEval X (lawAverageOn L _)
  rw [productExpectedDetPolynomial_eval, average_list, marginal_expansion]
  simp only [map_sum, LinearMap.sum_apply, Finset.sum_apply, action_single]
  unfold finiteLawExpect finiteLawSupport planeIndependentLaw
  rw [finiteLawProduct_support]
  apply Finset.sum_congr rfl
  intro y _
  rw [finiteLawProduct_weights]
  simp [Complex.real_smul]

end
end ProductAverageCore
end AnisotropicBarriers


namespace AnisotropicBarriers
noncomputable section
variable {ι Λ : Type*} [Fintype ι] [DecidableEq ι] [Fintype Λ]

/-- Expected characteristic polynomial of the independent centered sum at background A. -/
def independentCharpoly (L : Λ → planeLaw ι) (A : Matrix ι ι ℂ) : Polynomial ℂ :=
  finiteLawExpect (planeIndependentLaw L)
    (fun y => ((∑ a, planeCentered (L a) (y a)) - A).charpoly)

theorem line_productExpectedDet (L : Λ → planeLaw ι) (A : Matrix ι ι ℂ) :
    coordinateLine A 1 (productExpectedDetPolynomial L) = independentCharpoly L A := by
  classical
  apply Polynomial.funext
  intro t
  rw [coordinateLine_eval, productExpectedDetPolynomial_eval]
  unfold independentCharpoly finiteLawExpect
  rw [Polynomial.eval_finsetSum]
  apply Finset.sum_congr rfl
  intro y _
  rw [Polynomial.eval_smul, Matrix.eval_charpoly]
  have hm : A + t • (1 : Matrix ι ι ℂ) - ∑ a, planeCentered (L a) (y a) =
      Matrix.scalar ι t - ((∑ a, planeCentered (L a) (y a)) - A) := by
    rw [Matrix.scalar_apply, ← Matrix.smul_one_eq_diagonal]
    abel
  exact congrArg (fun B : Matrix ι ι ℂ => (planeIndependentLaw L).weights y • B.det) hm

theorem independentCharpoly_isMonicOfDegree (L : Λ → planeLaw ι) (A : Matrix ι ι ℂ) :
    (independentCharpoly L A).IsMonicOfDegree (Fintype.card ι) := by
  classical
  let μ := planeIndependentLaw L
  let M := fun y : Λ → matrixModel ι => (∑ a, planeCentered (L a) (y a)) - A
  change (finiteLawExpect μ (fun y => (M y).charpoly)).IsMonicOfDegree _
  apply (Polynomial.isMonicOfDegree_iff _ _).mpr
  constructor
  · apply Polynomial.natDegree_le_iff_coeff_eq_zero.mpr
    intro k hk
    simp only [finiteLawExpect, Polynomial.finsetSum_coeff, Polynomial.coeff_smul]
    apply Finset.sum_eq_zero
    intro y _
    rw [Polynomial.coeff_eq_zero_of_natDegree_lt (by rw [Matrix.charpoly_natDegree_eq_dim]; exact hk), smul_zero]
  · have hc (y) : (M y).charpoly.coeff (Fintype.card ι) = 1 := by
      rw [← (M y).charpoly_natDegree_eq_dim]
      exact (M y).charpoly_monic.coeff_natDegree
    have ht : (∑ y ∈ finiteLawSupport μ, μ.weights y) = 1 := μ.total
    simp only [finiteLawExpect, Polynomial.finsetSum_coeff, Polynomial.coeff_smul,
      hc, Complex.real_smul, mul_one, ← Complex.ofReal_sum, ht, Complex.ofReal_one]

/-- The independent-product expectation equals the paired polynomial on the full
identity line, and has its exact degree, including dimension zero. -/
theorem expectedPolynomial (L : Λ → planeLaw ι) (A : Matrix ι ι ℂ) :
    independentCharpoly L A =
      coordinateLine A 1 (pairPolynomial (fun a => lawPlaneAxis (L a) 0)
        (fun a => lawPlaneAxis (L a) 1) (fun a => planeVarianceValue (L a))) ∧
      (independentCharpoly L A).Monic ∧
      (independentCharpoly L A).natDegree = Fintype.card ι := by
  refine ⟨?_, (independentCharpoly_isMonicOfDegree L A).monic,
    (independentCharpoly_isMonicOfDegree L A).natDegree_eq⟩
  rw [← line_productExpectedDet, ProductAverageCore.product_eq_list, lawAverageOn_eq_pairPolynomial]

theorem expectedPolynomial_eval (L : Λ → planeLaw ι) (A : Matrix ι ι ℂ) (t : ℂ) :
    finiteLawExpect (planeIndependentLaw L)
      (fun y => (A + t • 1 - ∑ a, planeCentered (L a) (y a)).det) =
    coordinateEval (A + t • 1) (pairPolynomial (fun a => lawPlaneAxis (L a) 0)
      (fun a => lawPlaneAxis (L a) 1) (fun a => planeVarianceValue (L a))) := by
  rw [← productExpectedDetPolynomial_eval, ProductAverageCore.product_eq_list,
    lawAverageOn_eq_pairPolynomial]

theorem independentCharpoly_empty_physical [IsEmpty ι] (L : Λ → planeLaw ι) (A : Matrix ι ι ℂ) :
    independentCharpoly L A = 1 :=
  Polynomial.isMonicOfDegree_zero_iff.mp (by simpa using independentCharpoly_isMonicOfDegree L A)

theorem independentCharpoly_empty_labels [IsEmpty Λ] (L : Λ → planeLaw ι) (A : Matrix ι ι ℂ) :
    independentCharpoly L A = (-A).charpoly := by
  apply Polynomial.funext
  intro t
  rw [(expectedPolynomial L A).1, pairPolynomial_no_labels, coordinateLine_eval,
    coordinateDeterminant_eval, Matrix.eval_charpoly, Matrix.scalar_apply, ← Matrix.smul_one_eq_diagonal,
    sub_neg_eq_add, add_comm]

end
end AnisotropicBarriers

namespace AnisotropicBarriers
noncomputable section
open scoped BigOperators

/-- All three local dimensions can coexist, including at a singular background. -/
example : ∃ L : Fin 3 → planeLaw (Fin 2),
    (L 0).dimension = 0 ∧ (L 1).dimension = 1 ∧ (L 2).dimension = 2 ∧
    (independentCharpoly L (0 : Matrix (Fin 2) (Fin 2) ℂ)).Monic ∧
    (independentCharpoly L (0 : Matrix (Fin 2) (Fin 2) ℂ)).natDegree = 2 ∧
    ∀ t : ℂ, finiteLawExpect (planeIndependentLaw L)
      (fun y => ((0 : Matrix (Fin 2) (Fin 2) ℂ) + t • 1 -
        ∑ a, planeCentered (L a) (y a)).det) =
      coordinateEval ((0 : Matrix (Fin 2) (Fin 2) ℂ) + t • 1)
        (pairPolynomial (fun a => lawPlaneAxis (L a) 0)
          (fun a => lawPlaneAxis (L a) 1) (fun a => planeVarianceValue (L a))) := by
  let O : matrixModel (Fin 2) := ⟨1, Matrix.isHermitian_one⟩
  have h0 : (0 : Matrix (Fin 2) (Fin 0) ℂ)ᴴ * (0 : Matrix (Fin 2) (Fin 0) ℂ) = 1 := by
    ext i
    exact Fin.elim0 i
  let J : Matrix (Fin 2) (Fin 1) ℂ := Matrix.single 0 0 1
  have h1 : Jᴴ * J = 1 := by
    ext i j
    fin_cases i
    fin_cases j
    norm_num [J, Matrix.mul_apply, Matrix.conjTranspose_apply, Matrix.single_apply,
      Matrix.one_apply, Fin.sum_univ_two]
  let L0 := planeDirac O 0 (by decide) 0 h0
  let L1 := planeDirac O 1 (by decide) J h1
  let L2 := planeDirac O 2 (by decide) 1 (by simp)
  let L : Fin 3 → planeLaw (Fin 2) := ![L0, L1, L2]
  refine ⟨L, rfl, rfl, rfl, ?_, ?_, ?_⟩
  · exact (expectedPolynomial L 0).2.1
  · simpa using (expectedPolynomial L 0).2.2
  · intro t
    exact expectedPolynomial_eval L 0 t

/-- Empty physical space and empty law family both retain their exact degree. -/
example :
    let L : Fin 0 → planeLaw (Fin 0) := fun i => Fin.elim0 i
    independentCharpoly L (0 : Matrix (Fin 0) (Fin 0) ℂ) = 1 ∧
      (independentCharpoly L (0 : Matrix (Fin 0) (Fin 0) ℂ)).Monic ∧
      (independentCharpoly L (0 : Matrix (Fin 0) (Fin 0) ℂ)).natDegree = 0 := by
  dsimp only
  refine ⟨independentCharpoly_empty_physical _ _, (expectedPolynomial _ _).2.1, ?_⟩
  simpa using (expectedPolynomial (fun i : Fin 0 => Fin.elim0 i)
    (0 : Matrix (Fin 0) (Fin 0) ℂ)).2.2

end
end AnisotropicBarriers
