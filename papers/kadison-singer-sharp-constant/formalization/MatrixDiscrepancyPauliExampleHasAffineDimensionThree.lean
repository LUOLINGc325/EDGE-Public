import MatrixDiscrepancyPauliTetrahedronDeterminantTest
import Mathlib.LinearAlgebra.AffineSpace.FiniteDimensional
import Mathlib.LinearAlgebra.Complex.FiniteDimensional
import Mathlib.LinearAlgebra.Matrix.Determinant.Basic

open scoped BigOperators
open Matrix

namespace AnisotropicBarriers


lemma tetraRawDifferences_independent :
    LinearIndependent ℝ (fun i : Fin 3 => tetraSigns i.succ - tetraSigns 0) := by
  let M : Matrix (Fin 3) (Fin 3) ℝ :=
    !![(0 : ℝ), -2, -2; -2, 0, -2; -2, -2, 0]
  have hrows :
      (fun i : Fin 3 => tetraSigns i.succ - tetraSigns 0) =
        (fun i : Fin 3 => M i) := by
    funext i
    fin_cases i <;>
      ext j <;>
      fin_cases j <;>
      norm_num [M, tetraSigns]
  rw [hrows]
  apply Matrix.linearIndependent_rows_of_det_ne_zero
  rw [Matrix.det_fin_three]
  norm_num [M]

noncomputable section

private def pauliCoordinate : (Fin 3 → ℝ) →ₗ[ℝ] Matrix (Fin 2) (Fin 2) ℂ where
  toFun x := pauliMatrix (x 0) (x 1) (x 2)
  map_add' x y := by
    ext i j
    fin_cases i <;> fin_cases j <;> simp [pauliMatrix, Matrix.add_apply, Pi.add_apply] <;> ring
  map_smul' r x := by
    ext i j
    fin_cases i <;> fin_cases j <;>
      simp [pauliMatrix, Matrix.smul_apply, Pi.smul_apply, Complex.real_smul, smul_eq_mul] <;> ring

private theorem pauliCoordinate_injective : Function.Injective pauliCoordinate := by
  intro x y h
  have hx := congrArg Complex.re (congrFun (congrFun h (1 : Fin 2)) (0 : Fin 2))
  have hy := congrArg Complex.im (congrFun (congrFun h (1 : Fin 2)) (0 : Fin 2))
  have hz := congrArg Complex.re (congrFun (congrFun h (0 : Fin 2)) (0 : Fin 2))
  funext i
  fin_cases i
  · simpa [pauliCoordinate, pauliMatrix, Complex.mul_re] using hx
  · simpa [pauliCoordinate, pauliMatrix, Complex.mul_im] using hy
  · simpa [pauliCoordinate, pauliMatrix] using hz

private theorem vectorSpan_affineRange_le {V W : Type*} [AddCommGroup V] [AddCommGroup W]
    [Module ℝ V] [Module ℝ W] (a : W) (f : V →ₗ[ℝ] W) :
    vectorSpan ℝ (Set.range (fun v => a + f v)) ≤ f.range := by
  rw [vectorSpan_def]
  apply Submodule.span_le.mpr
  rintro _ ⟨_, ⟨u, rfl⟩, _, ⟨v, rfl⟩, rfl⟩
  refine ⟨u - v, ?_⟩
  change f (u - v) = (a + f u) - (a + f v)
  rw [map_sub]
  abel

theorem pauliAffineDimension :
    Module.finrank ℝ (vectorSpan ℝ (Set.range (fun i => (pauliVertex i).val))) = 3 := by
  let S := Set.range (fun i => (pauliVertex i).val)
  have hS : S ⊆ Set.range (fun x => (0 : Matrix (Fin 2) (Fin 2) ℂ) + pauliCoordinate x) := by
    rintro _ ⟨i, rfl⟩
    exact ⟨tetraVector i, zero_add _⟩
  have hle := (Submodule.finrank_mono ((vectorSpan_mono ℝ hS).trans
    (vectorSpan_affineRange_le 0 pauliCoordinate))).trans pauliCoordinate.finrank_range_le
  rw [Module.finrank_pi, Fintype.card_fin] at hle
  have hli := tetraRawDifferences_independent.units_smul
    (fun _ => Units.mk0 tetraScale tetraScale_pos.ne')
  have hsub : LinearIndependent ℝ (fun i : Fin 3 => tetraVector i.succ - tetraVector 0) := by
    convert hli using 1
    funext i j
    simp [tetraVector, Pi.smul_apply, mul_sub]
  have hdiff : LinearIndependent ℝ
      (fun i : Fin 3 => (pauliVertex i.succ).val - (pauliVertex 0).val) := by
    have H := hsub.map' pauliCoordinate (LinearMap.ker_eq_bot.mpr pauliCoordinate_injective)
    have heq : (fun i : Fin 3 => (pauliVertex i.succ).val - (pauliVertex 0).val) =
        pauliCoordinate ∘ (fun i : Fin 3 => tetraVector i.succ - tetraVector 0) := by
      funext i
      rw [Function.comp_apply, map_sub]
      rfl
    rw [heq]
    exact H
  let B := Submodule.span ℝ (Set.range (fun i : Fin 3 => (pauliVertex i.succ).val - (pauliVertex 0).val))
  have hB : B ≤ vectorSpan ℝ S := by
    apply Submodule.span_le.mpr
    rintro _ ⟨i, rfl⟩
    exact vsub_mem_vectorSpan ℝ (Set.mem_range_self i.succ) (Set.mem_range_self 0)
  have hge := Submodule.finrank_mono hB
  change Module.finrank ℝ B ≤ _ at hge
  have hthree : Module.finrank ℝ B = 3 := by
    simpa [B] using finrank_span_eq_card hdiff
  rw [hthree] at hge
  exact le_antisymm hle hge

/-- A centered Hermitian dilation of a fixed complex coefficient depends real-linearly on one scalar. -/
def scalarDilationLinear {E F : Type*} (D : Matrix E F ℂ) :
    ℂ →ₗ[ℝ] Matrix (E ⊕ F) (E ⊕ F) ℂ where
  toFun z := Matrix.fromBlocks 0 (z • D) (z • D)ᴴ 0
  map_add' z w := by
    ext (i | i) (j | j) <;> simp [Matrix.add_apply, add_smul, Matrix.conjTranspose_add]
  map_smul' r z := by
    ext (i | i) (j | j) <;>
      simp [Matrix.smul_apply, Matrix.conjTranspose_apply, Complex.real_smul, smul_eq_mul,
        mul_assoc, mul_left_comm]

theorem scalarDilation_affineDimension_le_two {E F : Type*} [Fintype E] [Fintype F]
    (D : Matrix E F ℂ) (A : Matrix (E ⊕ F) (E ⊕ F) ℂ) (S : Set (Matrix (E ⊕ F) (E ⊕ F) ℂ))
    (hS : S ⊆ Set.range (fun z => A + scalarDilationLinear D z)) :
    Module.finrank ℝ (vectorSpan ℝ S) ≤ 2 := by
  have h := (Submodule.finrank_mono ((vectorSpan_mono ℝ hS).trans
    (vectorSpan_affineRange_le A (scalarDilationLinear D)))).trans
    (scalarDilationLinear D).finrank_range_le
  simpa [Complex.finrank_real_complex] using h

/-- The Pauli support has real affine dimension three, while a fixed scalar
dilation has real affine dimension at most two. -/
theorem pauliDimension.{u,v} :
    Module.finrank ℝ (vectorSpan ℝ (Set.range (fun i => (pauliVertex i).val))) = 3 ∧
    (∀ (E : Type u) (F : Type v) [Fintype E] [Fintype F]
      (D : Matrix E F ℂ) (A : Matrix (E ⊕ F) (E ⊕ F) ℂ)
      (S : Set (Matrix (E ⊕ F) (E ⊕ F) ℂ)),
      S ⊆ Set.range (fun z => A + scalarDilationLinear D z) →
        Module.finrank ℝ (vectorSpan ℝ S) ≤ 2) ∧
    ∀ i j, ((pauliVertex i).val - (pauliVertex j).val).det.re ≤ 0 := by
  refine ⟨pauliAffineDimension, ?_, fun i j => (pauliDifferences i j).2⟩
  intro E F instE instF D A S hS
  exact scalarDilation_affineDimension_le_two D A S hS

end

end AnisotropicBarriers
