import MatrixDiscrepancyAuxiliaryCoordinateDeterminantLift
import MatrixDiscrepancyGardingConeGeometry
import MatrixDiscrepancyClosedConeDirectionalDifferentiation

open Matrix
open scoped BigOperators ComplexOrder
namespace AnisotropicBarriers
noncomputable section
variable {ι Λ : Type*} [Fintype ι] [DecidableEq ι] [Fintype Λ] [DecidableEq Λ]
open AuxLiftCore

omit [Fintype ι] [DecidableEq ι] [Fintype Λ] in
/-- At a zero auxiliary coordinate the new diagonal entry on the mixed line is t. -/
private theorem physicalAuxLine (A : Matrix ι ι ℂ) (B : Λ → Matrix ι ι ℂ) (z : Λ → ℂ)
    (i : Λ) (hz : z i = 0) (t : ℂ) :
    blockAt A z + t • lifted B i =
      blockAt (A + t • B i) (fun j => if j = i then t else z j) := by
  ext u v
  rcases u with u | u <;> rcases v with v | v
  · rfl
  · simp [blockAt, lifted]
  · simp [blockAt, lifted]
  · by_cases huv : u = v
    · subst v
      by_cases hui : u = i
      · subst u
        simp [blockAt, lifted, hz]
      · simp [blockAt, lifted, hui, Ne.symm hui]
    · simp [blockAt, lifted, Matrix.single_apply, huv]
      exact fun hu hv => (huv (hu.symm.trans hv)).elim

/-- Each differentiated label starts at auxiliary coordinate zero. Its derivative
must pick its own auxiliary factor. Exactly the undifferentiated entries remain. -/
theorem physicalAuxCoefficient (B : Λ → Matrix ι ι ℂ) (s : List Λ) (hs : s.Nodup)
    (A : Matrix ι ι ℂ) (z : Λ → ℂ) (hz : ∀ i ∈ s, z i = 0) :
    coordinateEval (blockAt A z) (iteratedDirectional (s.map (lifted B)) coordinateDeterminant) =
      A.det * ∏ j, (if j ∈ s then 1 else z j) := by
  induction s generalizing A z with
  | nil => simp [blockAt, coordinateDeterminant_eval, Matrix.det_fromBlocks_zero₂₁, Matrix.det_diagonal]
  | cons i s ih =>
    obtain ⟨hi, hs'⟩ := List.nodup_cons.mp hs
    let P : CoordinatePolynomial (ι ⊕ Λ) := iteratedDirectional (s.map (lifted B)) coordinateDeterminant
    let c : ℂ := ∏ j, (if j ∈ i :: s then 1 else z j)
    have hprod (t : ℂ) :
        (∏ j, (if j ∈ s then 1 else (if j = i then t else z j))) = t * c := by
      calc
        _ = ∏ j, ((if j = i then t else 1) * (if j ∈ i :: s then 1 else z j)) := by
          apply Finset.prod_congr rfl
          intro j _
          by_cases hji : j = i
          · subst j
            simp [hi]
          · simp [List.mem_cons, hji]
        _ = _ := by rw [Finset.prod_mul_distrib]; simp [c]
    have hline : coordinateLine (blockAt A z) (lifted B i) P =
        (coordinateLine A (B i) coordinateDeterminant * Polynomial.X) * Polynomial.C c := by
      apply Polynomial.funext
      intro t
      rw [coordinateLine_eval, physicalAuxLine A B z i (hz i (by simp)) t]
      have htail := ih hs' (A + t • B i) (fun j => if j = i then t else z j) (by
        intro j hj
        have hji : j ≠ i := fun h => hi (h ▸ hj)
        simp [hji, hz j (List.mem_cons_of_mem _ hj)])
      change coordinateEval _ (iteratedDirectional (s.map (lifted B)) coordinateDeterminant) = _
      rw [htail, hprod]
      simp only [Polynomial.eval_mul, Polynomial.eval_X, Polynomial.eval_C,
        coordinateLine_eval, coordinateDeterminant_eval]
      ring
    change coordinateEval (blockAt A z) (directional (lifted B i) P) = A.det * c
    rw [← directional_coeff_one, hline, Polynomial.coeff_mul_C, Polynomial.coeff_mul_X _ 0,
      coordinateLine_coeff_zero, coordinateDeterminant_eval]

/-- Evaluation at A ⊕ 0 selects all auxiliary factors and returns det A. -/
theorem liftPhysical_evaluation (A : Matrix ι ι ℂ) (l r : Λ → ι → ℂ) (w : Λ → ℝ) :
    coordinateEval (Matrix.fromBlocks A 0 0 (0 : Matrix Λ Λ ℂ)) (liftPolynomial l r w) = A.det := by
  let B := fun i => Real.sqrt (w i) • (rankOneMatrix (l i) (l i) + rankOneMatrix (r i) (r i))
  have hd : liftDirection l r w = lifted B := funext (liftDirection_blocks l r w)
  unfold liftPolynomial
  rw [hd]
  simpa [blockAt] using physicalAuxCoefficient B Finset.univ.toList Finset.univ.nodup_toList
    A (fun _ => 0) (fun _ _ => rfl)

/-- The physical identity extended by zero on all auxiliary labels is PSD. -/
theorem physicalConePoint_psd :
    (Matrix.fromBlocks (1 : Matrix ι ι ℂ) 0 0 (0 : Matrix Λ Λ ℂ)).PosSemidef := by
  let E := Matrix.fromBlocks (1 : Matrix ι ι ℂ) 0 0 (0 : Matrix Λ Λ ℂ)
  have he : Eᴴ * E = E := by simp [E, Matrix.fromBlocks_conjTranspose, Matrix.fromBlocks_multiply]
  have h := Matrix.posSemidef_conjTranspose_mul_self E
  rw [he] at h
  exact h

def physicalConePoint : matrixModel (ι ⊕ Λ) :=
  ⟨Matrix.fromBlocks (1 : Matrix ι ι ℂ) 0 0 (0 : Matrix Λ Λ ℂ), physicalConePoint_psd.isHermitian⟩

/-- The physical identity direction is interior to the cone of the actual mixed
lift. Its value is one and the lift's degree is the physical dimension. -/
theorem physicalCone [Nonempty ι] (l r : Λ → ι → ℂ) (w : Λ → ℝ) :
    let E := physicalConePoint (ι := ι) (Λ := Λ)
    coordinateEval E.val (liftPolynomial l r w) = 1 ∧
      ∃ k : coneModel (ι ⊕ Λ), k.polynomial = liftPolynomial l r w ∧
        k.degree = Fintype.card ι ∧ k.direction = determinantDirection ∧ E ∈ hyperbolicOpenCone k := by
  let E := physicalConePoint (ι := ι) (Λ := Λ)
  have hv : coordinateEval E.val (liftPolynomial l r w) = 1 :=
    (liftPhysical_evaluation 1 l r w).trans Matrix.det_one
  refine ⟨hv, ?_⟩
  have hn : liftPolynomial l r w ≠ 0 := by
    intro h
    rw [h] at hv
    simp at hv
  have hp : ∀ H ∈ Finset.univ.toList.map (liftDirection l r w), H.PosSemidef := by
    intro H hH
    obtain ⟨i, _, rfl⟩ := List.mem_map.mp hH
    exact liftDirection_positive l r w i
  rcases (gardDerivative (ι := ι ⊕ Λ)).2 _ hp with hz | ⟨k, hk, hd, he, _, hc, _, _⟩
  · exact (hn hz).elim
  · change k.polynomial = liftPolynomial l r w at hk
    refine ⟨k, hk, ?_, he, gardClosed_positive_mem k E (hc E physicalConePoint_psd) ?_⟩
    · simpa [Fintype.card_sum] using hd
    · rw [hk, hv]
      norm_num

alias liftInterior := physicalCone

example : ∃ k : coneModel (Fin 1 ⊕ Fin 0), k.degree = 1 ∧
    physicalConePoint ∈ hyperbolicOpenCone k := by
  let v : Fin 0 → Fin 1 → ℂ := fun i => Fin.elim0 i
  obtain ⟨_, k, _, hd, _, he⟩ := physicalCone v v (fun _ => 0)
  exact ⟨k, by simpa using hd, he⟩

example : ∃ k : coneModel (Fin 2 ⊕ Fin 1),
    k.polynomial = liftPolynomial (fun _ : Fin 1 => Pi.single (0 : Fin 2) (1 : ℂ))
      (fun _ => Pi.single 1 1) (fun _ => 0) ∧ k.degree = 2 ∧
    physicalConePoint ∈ hyperbolicOpenCone k := by
  let l : Fin 1 → Fin 2 → ℂ := fun _ => Pi.single 0 1
  let r : Fin 1 → Fin 2 → ℂ := fun _ => Pi.single 1 1
  obtain ⟨_, k, hk, hd, _, he⟩ := physicalCone l r (fun _ => 0)
  exact ⟨k, hk, by simpa using hd, he⟩

end
end AnisotropicBarriers
#print axioms AnisotropicBarriers.physicalCone
#print axioms AnisotropicBarriers.liftInterior
