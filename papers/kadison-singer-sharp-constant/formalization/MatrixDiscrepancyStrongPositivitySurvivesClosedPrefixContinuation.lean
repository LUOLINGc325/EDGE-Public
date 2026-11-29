import MatrixDiscrepancyStrongPositivityOfAdmissibleProducts
import MatrixDiscrepancyStronglyPositiveFormCone
import MatrixDiscrepancySequentialWedgePrefixDefinitions
import MatrixDiscrepancyContinuityOfLargestRealRoot
import MatrixDiscrepancyLastBoundaryFactorBecomesStrictUnderPerturbation

open Matrix Filter
open scoped BigOperators ComplexOrder Topology
namespace AnisotropicBarriers
noncomputable section

/-- The zero terminal wedge is strongly positive, independently of the prefix. -/
theorem closedPrefix_zero {d : ℕ} (B : List (matrixModel (Fin d)))
    (hz : wedgePrefix (B.map Subtype.val) = 0) :
    wedgePrefix (B.map Subtype.val) ∈ liPositiveSums d B.length := by
  rw [hz]
  exact zero_mem_liPositiveSums d B.length

/-- Once the genuine wedge is in the closure of strict prefixes of equal length,
strong positivity follows from the closed exterior cone. -/
theorem closedPrefix_of_strict_closure {d : ℕ} (E : matrixModel (Fin d)) (hE : E.val.PosDef)
    (B : List (matrixModel (Fin d))) :
    let _ : TopologicalSpace (FormAlgebra d) := moduleTopology ℂ (FormAlgebra d)
    wedgePrefix (B.map Subtype.val) ∈
      closure {x : FormAlgebra d | ∃ S : List (matrixModel (Fin d)), S.length = B.length ∧
        liStrictContinuation E [] S ∧ x = wedgePrefix (S.map Subtype.val)} →
    wedgePrefix (B.map Subtype.val) ∈ liPositiveSums d B.length := by
  intro _ h
  exact (liStrongPositive_closure (k := B.length) E hE) h

/-- Every nonzero almost-good partial product has a genuine hyperbolic cone model. -/
theorem closedPrefix_cone_model {d : ℕ} (E : matrixModel (Fin d)) (hE : E.val.PosDef)
    (B : List (matrixModel (Fin d))) (hB : liAlmostGoodPrefix E B)
    (j : ℕ) (hj : j ≤ B.length) (hn : wedgePrefix ((B.take j).map Subtype.val) ≠ 0) :
    ∃ C : coneModel (Fin d), C.polynomial = liPrefixPolynomial (B.take j) ∧
      C.degree = d - (B.take j).length ∧ C.direction = E ∧
      ∀ V : matrixModel (Fin d), V.val.PosDef → V ∈ hyperbolicOpenCone C :=
  boundaryPrefixModel_of_almostGood E hE B hB j hj hn

/-- Entries of a fixed-length prefix in their actual finite product topology. -/
def closedPrefixTuple {d : ℕ} (k : ℕ) (B : List (matrixModel (Fin d))) :
    Fin k → matrixModel (Fin d) := fun i => B[i.val]?.getD determinantDirection

private theorem closedPrefixTuple_shift_continuous {d k : ℕ} (E A : matrixModel (Fin d))
    (P S : List (matrixModel (Fin d))) :
    Continuous (fun r : ℝ => closedPrefixTuple k (P ++ [strictLinePoint A E r] ++ S)) := by
  apply continuous_pi
  intro i
  suffices h : ∀ j : ℕ, Continuous (fun r : ℝ =>
      ((P ++ [strictLinePoint A E r] ++ S)[j]?).getD determinantDirection) from h i.val
  induction P with
  | nil =>
    intro j
    cases j with
    | zero => exact gardLinePoint_continuous A E
    | succ j =>
      change Continuous (fun _ : ℝ => (S[j]?).getD determinantDirection)
      exact continuous_const
  | cons X P ih =>
    intro j
    cases j with
    | zero =>
      change Continuous (fun _ : ℝ => X)
      exact continuous_const
    | succ j => exact ih j

/-- Approximate an almost-good left prefix while retaining a strict right suffix.
The final closed condition may track the full tuple, its exterior product, or both. -/
private theorem closedPrefix_deform {d k : ℕ} {X : Type*} [TopologicalSpace X]
    (E : matrixModel (Fin d)) (hE : E.val.PosDef) (f : List (matrixModel (Fin d)) → X)
    (hf : ∀ (P : List (matrixModel (Fin d))) (A : matrixModel (Fin d))
      (S : List (matrixModel (Fin d))), Continuous (fun r : ℝ => f (P ++ [strictLinePoint A E r] ++ S)))
    (Q : Set X) (hQ : IsClosed Q)
    (hq : ∀ B : List (matrixModel (Fin d)), B.length = k → liStrictContinuation E [] B → f B ∈ Q)
    (T S : List (matrixModel (Fin d))) (hT : liAlmostGoodPrefix E T)
    (hS : liStrictContinuation E T S) (hlen : (T ++ S).length = k) : f (T ++ S) ∈ Q := by
  induction T using List.reverseRecOn generalizing S with
  | nil => simpa using hq S (by simpa using hlen) hS
  | append_singleton P A ih =>
    have hP := boundaryPrefix_of_append E P [A] hT
    have hlast := hT.2 P.length (by simp)
    have htake : (P ++ [A]).take P.length = P := by simp
    have hA : A ∈ liPrefixClosedCone E P := by
      simpa [List.getElem_append_right,htake] using hlast.2
    obtain ⟨C, hp, _, hdir, _⟩ := boundaryPrefixModel_of_almostGood E hE P hP
      P.length le_rfl (by simpa [htake] using hlast.1)
    simp only [List.take_length] at hp
    have hstrict (r : ℝ) (hr : 0 < r) : strictLinePoint A E r ∈ liPrefixCone E P :=
      boundaryShift_prefix_strict E A P hP.1 C hp hdir hA r hr
    have hsuf := boundaryShift_eventuallySuffix E A P S hS
    have hz : strictLinePoint A E 0 = A := by apply Subtype.ext; simp [strictLinePoint]
    have hlim := ((hf P A S).continuousAt (x := 0)).tendsto.mono_left
      (nhdsWithin_le_nhds (s := Set.Ioi 0))
    rw [hz] at hlim
    apply hQ.mem_of_tendsto hlim
    filter_upwards [self_mem_nhdsWithin, hsuf.filter_mono nhdsWithin_le_nhds] with r hr hs
    have hgood := (boundaryStrict_cons E (strictLinePoint A E r) P S).2 ⟨hstrict r hr,hs⟩
    have hl : (P ++ strictLinePoint A E r :: S).length = k := by simpa using hlen
    simpa only [List.append_assoc, List.singleton_append] using ih (strictLinePoint A E r :: S) hP hgood hl

private theorem closedPrefix_test_closure {d : ℕ} {X : Type*} [TopologicalSpace X]
    (E : matrixModel (Fin d)) (hE : E.val.PosDef) (B : List (matrixModel (Fin d)))
    (hB : liAlmostGoodPrefix E B) (f : List (matrixModel (Fin d)) → X)
    (hf : ∀ (P : List (matrixModel (Fin d))) (A : matrixModel (Fin d)) (S : List (matrixModel (Fin d))),
      Continuous (fun r : ℝ => f (P ++ [strictLinePoint A E r] ++ S))) :
    f B ∈ closure {x : X | ∃ L : List (matrixModel (Fin d)), L.length = B.length ∧
      liStrictContinuation E [] L ∧ x = f L} := by
  have hs : liStrictContinuation E B [] := ⟨by simpa using hB.1, by simp⟩
  let W : Set X := {x | ∃ L : List (matrixModel (Fin d)), L.length = B.length ∧
    liStrictContinuation E [] L ∧ x = f L}
  change f B ∈ closure W
  simpa using closedPrefix_deform (k := B.length) E hE f hf (closure W) isClosed_closure
    (fun L hl hg => subset_closure ⟨L,hl,hg,rfl⟩) B [] hB hs (by simp)

/-- The original tuple itself belongs to the closure of equal-length strict tuples. -/
theorem closedPrefix_tuple_closure {d : ℕ} (E : matrixModel (Fin d)) (hE : E.val.PosDef)
    (B : List (matrixModel (Fin d))) (hB : liAlmostGoodPrefix E B) :
    closedPrefixTuple B.length B ∈ closure {x : Fin B.length → matrixModel (Fin d) |
      ∃ S : List (matrixModel (Fin d)), S.length = B.length ∧ liStrictContinuation E [] S ∧
        x = closedPrefixTuple B.length S} :=
  closedPrefix_test_closure E hE B hB _ (fun P A S => closedPrefixTuple_shift_continuous E A P S)

/-- All almost-good products lie in the closed strong-positive exterior cone. -/
theorem closedPrefixStrongPositive {d : ℕ} (E : matrixModel (Fin d)) (hE : E.val.PosDef)
    (B : List (matrixModel (Fin d))) (hB : liAlmostGoodPrefix E B) :
    wedgePrefix (B.map Subtype.val) ∈ liPositiveSums d B.length := by
  by_cases hzero : wedgePrefix (B.map Subtype.val) = 0
  · exact closedPrefix_zero B hzero
  let : TopologicalSpace (FormAlgebra d) := moduleTopology ℂ (FormAlgebra d)
  let : ContinuousAdd (FormAlgebra d) := ModuleTopology.continuousAdd ℂ _
  let : ContinuousSMul ℂ (FormAlgebra d) := ModuleTopology.continuousSMul ℂ _
  apply closedPrefix_of_strict_closure E hE B
  apply closedPrefix_test_closure E hE B hB (fun L => wedgePrefix (L.map Subtype.val))
  intro P A S
  simp_rw [boundaryShift_wedge]
  fun_prop


/-- On each nonzero partial prefix of positive residual degree the actual normalized
line is monic and split of that fixed degree, and its largest root is continuous. -/
theorem closedPrefix_normalized_roots {d : ℕ} (P : liPrefixModel d) (hP : P.almostGoodPrefix)
    (j : ℕ) (hj : j ≤ P.factors.length) (hj' : j < d)
    (hn : wedgePrefix ((P.factors.take j).map Subtype.val) ≠ 0) :
    ∃ C : coneModel (Fin d), C.polynomial = liPrefixPolynomial (P.factors.take j) ∧
      C.direction = P.reference ∧
      (∀ X : matrixModel (Fin d), (gardNormalizedLine C X).Monic ∧
        (gardNormalizedLine C X).natDegree = d-j ∧ (gardNormalizedLine C X).Splits) ∧
      Continuous (fun X : matrixModel (Fin d) => largestRealRoot (gardNormalizedLine C X)) := by
  obtain ⟨C,hc,hd,he,_⟩ := closedPrefix_cone_model P.reference P.reference_positive P.factors hP j hj hn
  rw [List.length_take, min_eq_left hj] at hd
  exact ⟨C,hc,he,fun X => ⟨gardNormalizedLine_monic C X, (gardNormalizedLine_degree C X).trans hd,
    gardNormalizedLine_splits C X⟩, gardLargestRoot_continuous C (by omega)⟩

theorem liPrefixModel.closedStrongPositive {d : ℕ} (P : liPrefixModel d)
    (hP : P.almostGoodPrefix) : P.theta ∈ liPositiveSums d P.factors.length :=
  closedPrefixStrongPositive P.reference P.reference_positive P.factors hP


example : liE11.val.det = 0 ∧
      wedgePrefix ([liE11,determinantDirection].map Subtype.val) ≠ 0 ∧
      wedgePrefix ([liE11,determinantDirection].map Subtype.val) ∈ liPositiveSums 2 2 :=
  liStrongPositive_singular_witness
end
end AnisotropicBarriers
