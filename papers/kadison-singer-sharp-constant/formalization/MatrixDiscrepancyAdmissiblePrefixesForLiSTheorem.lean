import MatrixDiscrepancySequentialWedgePrefixDefinitions
import MatrixDiscrepancyClosedConeDirectionalDifferentiation

open Matrix
open scoped BigOperators ComplexOrder
namespace AnisotropicBarriers
noncomputable section

/-- A nonzero exterior product has nonzero initial partial products. -/
theorem liPSD_partial_nonzero {d : ℕ} (T : List (matrixModel (Fin d)))
    (h : wedgePrefix (T.map Subtype.val) ≠ 0) (j : ℕ) :
    wedgePrefix ((T.take j).map Subtype.val) ≠ 0 := by
  intro hz
  apply h
  have ha : wedgePrefix (T.map Subtype.val) =
      wedgePrefix ((T.take j).map Subtype.val) * wedgePrefix ((T.drop j).map Subtype.val) := by
    calc
      _ = wedgePrefix (((T.take j) ++ (T.drop j)).map Subtype.val) := by rw [List.take_append_drop]
      _ = _ := by simp only [List.map_append, wedgePrefix, List.prod_append]
  rw [ha, hz, zero_mul]

/-- Every nonvanishing semipositive prefix carries its actual mixed-determinant
hyperbolicity model, reoriented to any positive definite reference. -/
theorem liPSD_prefix_model {d : ℕ} (T : List (matrixModel (Fin d)))
    (hlen : T.length ≤ d) (hT : ∀ A ∈ T, A.val.PosSemidef)
    (hn : wedgePrefix (T.map Subtype.val) ≠ 0)
    (E : matrixModel (Fin d)) (hE : E.val.PosDef) :
    ∃ k : coneModel (Fin d), k.polynomial = liPrefixPolynomial T ∧ k.direction = E ∧
      (∀ V : matrixModel (Fin d), V.val.PosSemidef → V ∈ hyperbolicClosedCone k) := by
  have hpoly : liPrefixPolynomial T ≠ 0 := fun hz => hn ((liPrefixPolynomial_eq_zero_iff T hlen).mp hz)
  have hpsd : ∀ A ∈ T.map Subtype.val, A.PosSemidef := by
    intro A hA
    obtain ⟨B,hB,rfl⟩ := List.mem_map.mp hA
    exact hT B hB
  have hdet : determinantPolynomial (ι := Fin d) = coordinateDeterminant := by rfl
  have hh := (gardDerivative (ι := Fin d)).2 (T.map Subtype.val) hpsd
  rw [hdet] at hh
  rcases hh with hz | ⟨k,hk,_,_,hpos,hclosed,_,_⟩
  · exact (hpoly hz).elim
  · have hEin : E ∈ hyperbolicOpenCone k := hpos E hE
    refine ⟨gardReorient k E hEin, hk, rfl, ?_⟩
    intro V hv
    change V ∈ hyperbolicClosedCone (gardReorient k E hEin)
    simp only [hyperbolicClosedCone, gardReorient_same]
    exact hclosed V hv


/-- A semipositive list with nonzero total product is an actual Li almost-good
prefix, for any positive definite reference. Every partial wedge is nonzero. -/
theorem liPrefix {d : ℕ} (T : List (matrixModel (Fin d)))
    (hlen : T.length ≤ d) (hT : ∀ A ∈ T, A.val.PosSemidef)
    (hn : wedgePrefix (T.map Subtype.val) ≠ 0)
    (E : matrixModel (Fin d)) (hE : E.val.PosDef) :
    liAlmostGoodPrefix E T ∧
      (∀ j ≤ T.length, wedgePrefix ((T.take j).map Subtype.val) ≠ 0) ∧
      (∀ j (hj : j < T.length), T[j] ∈ liPrefixClosedCone E (T.take j)) := by
  have hall : ∀ j, wedgePrefix ((T.take j).map Subtype.val) ≠ 0 := liPSD_partial_nonzero T hn
  have hclosed : ∀ j (hj : j < T.length), T[j] ∈ liPrefixClosedCone E (T.take j) := by
    intro j hj
    have hlen' : (T.take j).length ≤ d := by simp only [List.length_take]; omega
    have hT' : ∀ A ∈ T.take j, A.val.PosSemidef := by
      intro A hA
      exact hT A (List.mem_of_mem_take hA)
    obtain ⟨k,hk,he,hpsd⟩ := liPSD_prefix_model (T.take j) hlen' hT' (hall j) E hE
    have hcone := liPrefixCone_eq_hyperbolic E (T.take j) hlen' k hk he
    change T[j] ∈ closure (liPrefixCone E (T.take j))
    rw [hcone]
    exact hpsd T[j] (hT T[j] (List.getElem_mem hj))
  exact ⟨⟨hlen,fun j hj => ⟨hall j,hclosed j hj⟩⟩,fun j _ => hall j,hclosed⟩

/-- A subsequent strictly admissible factor remains a strict, not merely
closed, continuation of the original semipositive prefix. -/
theorem liPrefix_strict_next {d : ℕ} (T : List (matrixModel (Fin d)))
    (E X : matrixModel (Fin d)) (hlen : T.length < d)
    (hX : X ∈ liPrefixCone E T) : liStrictContinuation E T [X] := by
  constructor
  · simp only [List.length_singleton]; omega
  · intro j hj
    have hj0 : j = 0 := by simpa using hj
    subst j
    simpa using hX


 
theorem liPrefix_model {d : ℕ} (P : liPrefixModel d)
    (hT : ∀ A ∈ P.factors, A.val.PosSemidef)
    (hn : P.theta ≠ 0) : P.almostGoodPrefix ∧
      (∀ j ≤ P.factors.length, wedgePrefix ((P.factors.take j).map Subtype.val) ≠ 0) := by
  exact (liPrefix P.factors P.length_le hT hn P.reference P.reference_positive).imp_right And.left

/-- A genuine singular positive semidefinite prefix, with a separate strict
positive-definite continuation, illustrates the closed/strict distinction. -/
theorem liPrefix_singular_witness :
    liE11.val.PosSemidef ∧ liE11.val ≠ 0 ∧ liE11.val.det = 0 ∧
    liAlmostGoodPrefix determinantDirection [liE11] ∧
    liStrictContinuation determinantDirection [liE11] [determinantDirection] := by
  have hn : wedgePrefix ([liE11].map Subtype.val) ≠ 0 :=
    liHeadWedge_ne_zero (by decide) liE11_psd liE11_ne_zero
  have hpsd : ∀ A ∈ ([liE11] : List (matrixModel (Fin 2))), A.val.PosSemidef := by
    intro A hA
    simp only [List.mem_singleton] at hA
    subst A
    exact liE11_psd
  have hE : (determinantDirection (ι := Fin 2)).val.PosDef := by
    change (1 : Matrix (Fin 2) (Fin 2) ℂ).PosDef
    exact Matrix.PosDef.one
  have hgood := (liPrefix [liE11] (by decide) hpsd hn determinantDirection hE).1
  have hstrict : determinantDirection ∈ liPrefixCone determinantDirection [liE11] := by
    rw [liE11_actual_cone]
    simp [determinantDirection]
  exact ⟨liE11_psd,liE11_ne_zero,liE11_singular,hgood,
    liPrefix_strict_next [liE11] determinantDirection determinantDirection (by decide) hstrict⟩


/-- The same list, written as a head and tail, is almost-good in Li's
semipositive-first-factor convention. -/
theorem liPrefix_almostGood {d : ℕ} (H : matrixModel (Fin d))
    (B : List (matrixModel (Fin d))) (hlen : B.length + 1 ≤ d)
    (hT : ∀ A ∈ H :: B, A.val.PosSemidef)
    (hn : wedgePrefix ((H :: B).map Subtype.val) ≠ 0)
    (E : matrixModel (Fin d)) (hE : E.val.PosDef) : liAlmostGood E H B := by
  have hg := liPrefix (H :: B) (by simp; omega) hT hn E hE
  have hhead : H.val ≠ 0 := by
    intro hz
    have ht := liPSD_partial_nonzero (H :: B) hn 1
    apply ht
    simp [wedgePrefix, matrixForm, hz]
  refine ⟨hlen,hT H (by simp),hhead,?_⟩
  intro j hj
  have hj' : j+1 < (H :: B).length := by simp; omega
  have hc := hg.2.2 (j+1) hj'
  have hp := liPSD_partial_nonzero (H :: B) hn (j+2)
  constructor
  · simpa using hc
  · simpa [Nat.add_assoc] using hp

end
end AnisotropicBarriers
