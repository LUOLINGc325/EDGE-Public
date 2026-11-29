import MatrixDiscrepancyFiniteOriginalSupportLawInterface
import MatrixDiscrepancyHermitianAffinePlaneSupport

open Matrix
open scoped BigOperators

namespace AnisotropicBarriers

noncomputable section

/-- The three Pauli matrices paired with real coordinates. -/
def pauliMatrix (x y z : ℝ) : Matrix (Fin 2) (Fin 2) ℂ :=
  !![(z : ℂ), (x : ℂ) - Complex.I * (y : ℂ);
     (x : ℂ) + Complex.I * (y : ℂ), -(z : ℂ)]

theorem pauliMatrix_hermitian (x y z : ℝ) : (pauliMatrix x y z).IsHermitian := by
  apply Matrix.IsHermitian.ext
  intro i j
  fin_cases i <;> fin_cases j <;> simp [pauliMatrix, Matrix.cons_val_zero, Matrix.cons_val_one] <;> ring

theorem pauliMatrix_trace (x y z : ℝ) : (pauliMatrix x y z).trace = 0 := by
  simp [Matrix.trace, Matrix.diag_apply, Fin.sum_univ_two, pauliMatrix]

/-- The Pauli determinant identity for arbitrary real coefficients. -/
theorem pauliMatrix_det (x y z : ℝ) :
    (pauliMatrix x y z).det = -((x : ℂ)^2 + (y : ℂ)^2 + (z : ℂ)^2) := by
  simp [Matrix.det_fin_two, pauliMatrix]
  ring_nf
  simp [Complex.I_sq]
  ring

/-- The four sign triples with product +1, each occurring once. -/
def tetraSigns : Fin 4 → Fin 3 → ℝ :=
  ![![1, 1, 1], ![1, -1, -1], ![-1, 1, -1], ![-1, -1, 1]]

def tetraScale : ℝ := (Real.sqrt 3)⁻¹

def tetraVector (i : Fin 4) (j : Fin 3) : ℝ := tetraScale * tetraSigns i j

def pauliVertex (i : Fin 4) : matrixModel (Fin 2) :=
  ⟨pauliMatrix (tetraVector i 0) (tetraVector i 1) (tetraVector i 2),
    pauliMatrix_hermitian _ _ _⟩

theorem tetraScale_pos : 0 < tetraScale := by
  unfold tetraScale
  positivity

theorem tetraScale_sq : tetraScale ^ 2 = 1 / 3 := by
  have h : (Real.sqrt 3) ^ 2 = 3 := Real.sq_sqrt (by norm_num)
  have hp : 0 < Real.sqrt 3 := by positivity
  unfold tetraScale
  field_simp
  nlinarith

theorem tetraSigns_product (i : Fin 4) :
    tetraSigns i 0 * tetraSigns i 1 * tetraSigns i 2 = 1 := by
  fin_cases i <;> norm_num [tetraSigns]

theorem tetraVector_unit (i : Fin 4) :
    tetraVector i 0 ^ 2 + tetraVector i 1 ^ 2 + tetraVector i 2 ^ 2 = 1 := by
  fin_cases i <;> simp [tetraVector, tetraSigns] <;> nlinarith [tetraScale_sq]

theorem pauliVertex_trace (i : Fin 4) : (pauliVertex i).val.trace = 0 :=
  pauliMatrix_trace _ _ _

/-- Subtraction stays in the real Pauli span. -/
theorem pauliMatrix_sub (x y z x' y' z' : ℝ) :
    pauliMatrix x y z - pauliMatrix x' y' z' = pauliMatrix (x-x') (y-y') (z-z') := by
  ext i j
  fin_cases i <;> fin_cases j <;> simp [pauliMatrix] <;> ring

/-- Every difference is traceless and has nonpositive plane determinant. -/
theorem pauliDifferences (i j : Fin 4) :
    ((pauliVertex i).val - (pauliVertex j).val).trace = 0 ∧
    (((pauliVertex i).val - (pauliVertex j).val).det).re ≤ 0 := by
  have h : (pauliVertex i).val - (pauliVertex j).val =
      pauliMatrix (tetraVector i 0 - tetraVector j 0)
        (tetraVector i 1 - tetraVector j 1) (tetraVector i 2 - tetraVector j 2) := by
    exact pauliMatrix_sub _ _ _ _ _ _
  rw [h, pauliMatrix_trace, pauliMatrix_det]
  simp only [true_and, Complex.neg_re, Complex.add_re, ← Complex.ofReal_pow, Complex.ofReal_re]
  nlinarith [sq_nonneg (tetraVector i 0 - tetraVector j 0),
    sq_nonneg (tetraVector i 1 - tetraVector j 1), sq_nonneg (tetraVector i 2 - tetraVector j 2)]

/-- Every distinct pair has the same strictly negative determinant. -/
theorem pauliDifferences_strict (i j : Fin 4) (hij : i ≠ j) :
    (((pauliVertex i).val - (pauliVertex j).val).det).re = -(8 / 3 : ℝ) := by
  have h : (pauliVertex i).val - (pauliVertex j).val =
      pauliMatrix (tetraVector i 0 - tetraVector j 0)
        (tetraVector i 1 - tetraVector j 1) (tetraVector i 2 - tetraVector j 2) := by
    exact pauliMatrix_sub _ _ _ _ _ _
  rw [h, pauliMatrix_det]
  simp only [Complex.neg_re, Complex.add_re, ← Complex.ofReal_pow, Complex.ofReal_re]
  fin_cases i <;> fin_cases j <;> simp_all [tetraVector, tetraSigns] <;> nlinarith [tetraScale_sq]

/-- All four support values are genuinely distinct. -/
theorem pauliVertex_injective : Function.Injective pauliVertex := by
  intro i j h
  by_contra hij
  have hd := pauliDifferences_strict i j hij
  have hv := congrArg Subtype.val h
  rw [hv, sub_self, Matrix.det_zero] at hd
  norm_num at hd

/-- Uniform probability on the four sign triples. -/
def tetraIndexLaw : finiteLaw (Fin 4) :=
  finiteLawFromWeights (fun _ => 1 / 4) (by intro i; norm_num)
    (by norm_num [Fin.sum_univ_succ])

/-- Push forward the four equally weighted vertices to the genuine support law. -/
def pauliLaw : finiteLaw (matrixModel (Fin 2)) := tetraIndexLaw.map pauliVertex

@[simp] theorem tetraIndexLaw_weights (i : Fin 4) : tetraIndexLaw.weights i = 1 / 4 := by
  simp [tetraIndexLaw, finiteLawFromWeights]

/-- Every original Pauli vertex has precisely one quarter of the mass. -/
theorem pauliLaw_weights (i : Fin 4) : pauliLaw.weights (pauliVertex i) = 1 / 4 := by
  change (Finsupp.mapDomain pauliVertex tetraIndexLaw.weights) (pauliVertex i) = _
  rw [Finsupp.mapDomain_apply_of_injective pauliVertex_injective, tetraIndexLaw_weights]

/-- No new values are introduced by pushing forward the original uniform law. -/
theorem pauliLaw_support : finiteLawSupport pauliLaw = Finset.univ.image pauliVertex := by
  classical
  change (Finsupp.mapDomain pauliVertex tetraIndexLaw.weights).support = _
  let f : Fin 4 ↪ matrixModel (Fin 2) := ⟨pauliVertex, pauliVertex_injective⟩
  rw [show pauliVertex = f from rfl, Finsupp.support_mapDomain_embedding]
  have hu : tetraIndexLaw.weights.support = Finset.univ := by
    ext i
    simp [Finsupp.mem_support_iff, tetraIndexLaw_weights]
  rw [hu]
  simp [Finset.map_eq_image, f]

/-- The law is supported on the full two-dimensional plane. -/
def pauliPlaneLaw : planeLaw (Fin 2) where
  law := pauliLaw
  dimension := 2
  dimension_le_two := by decide
  frame := 1
  frame_orthonormal := by simp
  affine_support := by intros; simp

/-- The genuine uniform four-vertex law satisfies condition (7). -/
theorem pauliPlaneLaw_condition : planeCondition pauliPlaneLaw := by
  classical
  intro hdim Y hY Y' hY'
  change Y ∈ finiteLawSupport pauliLaw at hY
  change Y' ∈ finiteLawSupport pauliLaw at hY'
  rw [pauliLaw_support] at hY hY'
  obtain ⟨i, _, rfl⟩ := Finset.mem_image.mp hY
  obtain ⟨j, _, rfl⟩ := Finset.mem_image.mp hY'
  change (((1 : Matrix (Fin 2) (Fin 2) ℂ)ᴴ *
    ((pauliVertex i).val - (pauliVertex j).val) * (1 : Matrix (Fin 2) (Fin 2) ℂ)).det).re ≤ 0
  simpa only [Matrix.conjTranspose_one, Matrix.one_mul, Matrix.mul_one] using (pauliDifferences i j).2

/-- The characteristic determinant of a Pauli vector. -/
theorem pauliMatrix_characteristic (x y z : ℝ) (t : ℂ) :
    ((t • (1 : Matrix (Fin 2) (Fin 2) ℂ)) - pauliMatrix x y z).det =
      t ^ 2 - ((x : ℂ)^2 + (y : ℂ)^2 + (z : ℂ)^2) := by
  simp [Matrix.det_fin_two, pauliMatrix]
  ring_nf
  simp [Complex.I_sq]
  ring

/-- Every support point has unit Bloch length and characteristic t²−1. -/
theorem pauliVertex_characteristic (i : Fin 4) (t : ℂ) :
    ((t • (1 : Matrix (Fin 2) (Fin 2) ℂ)) - (pauliVertex i).val).det = t ^ 2 - 1 := by
  change ((t • (1 : Matrix (Fin 2) (Fin 2) ℂ)) -
    pauliMatrix (tetraVector i 0) (tetraVector i 1) (tetraVector i 2)).det = _
  rw [pauliMatrix_characteristic]
  have hu : ((tetraVector i 0 : ℂ) ^ 2 + (tetraVector i 1 : ℂ) ^ 2 +
      (tetraVector i 2 : ℂ) ^ 2) = 1 := by
    exact_mod_cast tetraVector_unit i
  rw [hu]

/-- Since the original law is uniform, its expected characteristic is t²−1. -/
theorem pauliLaw_expected_characteristic (t : ℂ) :
    finiteLawExpect pauliLaw (fun Y => ((t • (1 : Matrix (Fin 2) (Fin 2) ℂ)) - Y.val).det) =
      t ^ 2 - 1 := by
  classical
  unfold finiteLawExpect
  have hconst : ∀ Y ∈ finiteLawSupport pauliLaw,
      ((t • (1 : Matrix (Fin 2) (Fin 2) ℂ)) - Y.val).det = t ^ 2 - 1 := by
    intro Y hY
    rw [pauliLaw_support] at hY
    obtain ⟨i, _, rfl⟩ := Finset.mem_image.mp hY
    exact pauliVertex_characteristic i t
  calc
    _ = ∑ Y ∈ finiteLawSupport pauliLaw, pauliLaw.weights Y • (t ^ 2 - 1) := by
      apply Finset.sum_congr rfl
      intro Y hY
      simpa only using congrArg (fun z : ℂ => pauliLaw.weights Y • z) (hconst Y hY)
    _ = (∑ Y ∈ finiteLawSupport pauliLaw, pauliLaw.weights Y) • (t ^ 2 - 1) := by
      rw [Finset.sum_smul]
    _ = t ^ 2 - 1 := by
      have ht : ∑ Y ∈ finiteLawSupport pauliLaw, pauliLaw.weights Y = 1 := by
        simpa [finiteLawSupport, Finsupp.sum] using pauliLaw.total
      simp [ht]

/-- The actual support has exactly four values. -/
theorem pauliLaw_support_card : (finiteLawSupport pauliLaw).card = 4 := by
  classical
  rw [pauliLaw_support, Finset.card_image_of_injective _ pauliVertex_injective]
  simp

/-- The tetrahedral law is centered. -/
theorem pauliLaw_mean_zero : planeMean pauliPlaneLaw = 0 := by
  classical
  change finiteLawExpect pauliLaw (fun Y => Y.val) = 0
  unfold finiteLawExpect
  rw [pauliLaw_support, Finset.sum_image (pauliVertex_injective.injOn)]
  simp only [pauliLaw_weights]
  ext a b
  fin_cases a <;> fin_cases b <;>
    simp [Fin.sum_univ_succ, pauliVertex, pauliMatrix, tetraVector, tetraSigns, smul_eq_mul] <;> ring

/-- Every distinct original support pair has determinant exactly −8/3. -/
theorem pauliPlaneLaw_strict (Y Y' : matrixModel (Fin 2))
    (hY : Y ∈ finiteLawSupport pauliPlaneLaw.law)
    (hY' : Y' ∈ finiteLawSupport pauliPlaneLaw.law) (hne : Y ≠ Y') :
    ((planeRestrict pauliPlaneLaw (Y.val - Y'.val)).det).re = -(8 / 3 : ℝ) := by
  classical
  change Y ∈ finiteLawSupport pauliLaw at hY
  change Y' ∈ finiteLawSupport pauliLaw at hY'
  rw [pauliLaw_support] at hY hY'
  obtain ⟨i, _, rfl⟩ := Finset.mem_image.mp hY
  obtain ⟨j, _, rfl⟩ := Finset.mem_image.mp hY'
  have hij : i ≠ j := fun h => hne (congrArg pauliVertex h)
  change (((1 : Matrix (Fin 2) (Fin 2) ℂ)ᴴ *
    ((pauliVertex i).val - (pauliVertex j).val) * (1 : Matrix (Fin 2) (Fin 2) ℂ)).det).re = _
  simpa only [Matrix.conjTranspose_one, Matrix.one_mul, Matrix.mul_one] using pauliDifferences_strict i j hij

/-- An explicit strictly negative pair witnesses the nonvacuous plane test. -/
theorem pauliPlaneLaw_negativeWitness :
    ∃ Y ∈ finiteLawSupport pauliPlaneLaw.law, ∃ Y' ∈ finiteLawSupport pauliPlaneLaw.law,
      ((planeRestrict pauliPlaneLaw (Y.val - Y'.val)).det).re < 0 := by
  refine ⟨pauliVertex 0, ?_, pauliVertex 1, ?_, ?_⟩
  · change pauliVertex 0 ∈ finiteLawSupport pauliLaw
    rw [finiteLawSupport_iff, pauliLaw_weights]
    norm_num
  · change pauliVertex 1 ∈ finiteLawSupport pauliLaw
    rw [finiteLawSupport_iff, pauliLaw_weights]
    norm_num
  · have hne : pauliVertex 0 ≠ pauliVertex 1 := pauliVertex_injective.ne (by decide)
    have h0 : pauliVertex 0 ∈ finiteLawSupport pauliPlaneLaw.law := by
      change pauliVertex 0 ∈ finiteLawSupport pauliLaw
      rw [finiteLawSupport_iff, pauliLaw_weights]
      norm_num
    have h1 : pauliVertex 1 ∈ finiteLawSupport pauliPlaneLaw.law := by
      change pauliVertex 1 ∈ finiteLawSupport pauliLaw
      rw [finiteLawSupport_iff, pauliLaw_weights]
      norm_num
    rw [pauliPlaneLaw_strict _ _ h0 h1 hne]
    norm_num

end
end AnisotropicBarriers
