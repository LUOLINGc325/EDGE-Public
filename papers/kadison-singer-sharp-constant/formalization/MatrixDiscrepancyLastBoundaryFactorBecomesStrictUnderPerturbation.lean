import MatrixDiscrepancyConePreservingHyperplaneRestriction
import MatrixDiscrepancyGardingConeGeometry
import MatrixDiscrepancyContinuityOfLargestRealRoot

open Matrix Polynomial Filter
open scoped BigOperators ComplexOrder Topology

namespace AnisotropicBarriers
noncomputable section

theorem boundaryPrefixModel_step {d : ℕ} (E : matrixModel (Fin d))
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

theorem boundaryPrefixModel_of_almostGood {d : ℕ} (E : matrixModel (Fin d))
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
    obtain ⟨K,hK,hKd,hKe,hs⟩ := boundaryPrefixModel_step E _ hjtake C hp hd he _
      (hT.2 j hj').2 hn
    exact ⟨K,hK,hKd,hKe,fun V hv => hs (hpd V hv)⟩

/-- Adding a positive multiple of the reference makes any closed-cone point strict. -/
theorem boundaryShift_strict {d : ℕ} (C : coneModel (Fin d))
    (A : matrixModel (Fin d)) (hA : A ∈ hyperbolicClosedCone C)
    (ε : ℝ) (hε : 0 < ε) :
    strictLinePoint A C.direction ε ∈ hyperbolicOpenCone C := by
  rw [gardOpen_translate_iff]
  intro r hr
  have hh := ((gardCone C).2.2.2.2.2.1 ▸ hA) r hr
  linarith

/-- The actual reference deformation of the boundary factor. -/
theorem boundaryShift_prefix_strict {d : ℕ} (E η : matrixModel (Fin d))
    (T : List (matrixModel (Fin d))) (hT : T.length ≤ d)
    (C : coneModel (Fin d)) (hp : C.polynomial = liPrefixPolynomial T)
    (he : C.direction = E) (hη : η ∈ liPrefixClosedCone E T)
    (ε : ℝ) (hε : 0 < ε) :
    strictLinePoint η E ε ∈ liPrefixCone E T := by
  have hc := liPrefixCone_eq_hyperbolic E T hT C hp he
  have hη' : η ∈ hyperbolicClosedCone C := by
    simpa only [liPrefixClosedCone, hyperbolicClosedCone, hc] using hη
  rw [hc, ← he]
  exact boundaryShift_strict C η hη' ε hε

/-- At every suffix, the deformed wedge is exactly the original plus ε times the
wedge where the selected factor is the reference. -/
theorem boundaryShift_wedge {d : ℕ} (E η : matrixModel (Fin d))
    (T S : List (matrixModel (Fin d))) (ε : ℝ) :
    wedgePrefix (((T ++ [strictLinePoint η E ε] ++ S)).map Subtype.val) =
      wedgePrefix (((T ++ [η] ++ S)).map Subtype.val) +
        (ε : ℂ) • wedgePrefix (((T ++ [E] ++ S)).map Subtype.val) := by
  simp only [List.map_append, List.map_singleton, wedgePrefix, List.prod_append, List.map_map,
    List.prod_cons, List.prod_nil, mul_one, strictLinePoint, matrixForm_add, matrixForm_smul]
  simp only [mul_add, add_mul, smul_mul_assoc, mul_smul_comm]

/-- A nonzero limiting exterior product stays nonzero for small real perturbations. -/
theorem boundaryShift_wedge_nonzero {d : ℕ} (E η : matrixModel (Fin d))
    (T S : List (matrixModel (Fin d)))
    (h : wedgePrefix (((T ++ [η] ++ S)).map Subtype.val) ≠ 0) :
    ∃ δ : ℝ, 0 < δ ∧ ∀ ε : ℝ, |ε| < δ →
      wedgePrefix (((T ++ [strictLinePoint η E ε] ++ S)).map Subtype.val) ≠ 0 := by
  let θ := wedgePrefix (((T ++ [η] ++ S)).map Subtype.val)
  let θ₁ := wedgePrefix (((T ++ [E] ++ S)).map Subtype.val)
  let B := exteriorFormBasis d
  have hr : B.repr θ ≠ 0 := by
    intro hz
    apply h
    change θ = 0
    apply B.repr.injective
    simpa using hz
  obtain ⟨i, hi⟩ := Finsupp.ne_iff.mp hr
  simp only [Finsupp.zero_apply] at hi
  have hc : Continuous (fun ε : ℝ => B.repr θ i + (ε : ℂ) * B.repr θ₁ i) := by
    fun_prop
  have he : ∀ᶠ ε : ℝ in 𝓝 0, B.repr θ i + (ε : ℂ) * B.repr θ₁ i ≠ 0 :=
    hc.continuousAt.eventually_ne (by simpa using hi)
  obtain ⟨δ, hδ, hδ'⟩ := Metric.eventually_nhds_iff.mp he
  refine ⟨δ, hδ, fun ε hε hz => ?_⟩
  have hh := hδ' (show dist ε 0 < δ by simpa [Real.dist_eq] using hε)
  apply hh
  have hz' := congrArg (fun x : FormAlgebra d => B.repr x i) hz
  rw [boundaryShift_wedge] at hz'
  change B.repr (θ + (ε : ℂ) • θ₁) i = B.repr 0 i at hz'
  simpa only [map_add, map_smul, map_zero, Finsupp.add_apply, Finsupp.smul_apply,
    Finsupp.zero_apply, smul_eq_mul] using hz'

end
end AnisotropicBarriers
open Matrix Polynomial Filter
open scoped BigOperators ComplexOrder Topology
namespace AnisotropicBarriers
noncomputable section

/-- Each coefficient that defines the strict cone varies continuously when one retained factor moves. -/
theorem boundaryShift_lineCoeff_continuous {d : ℕ} (E η X : matrixModel (Fin d))
    (T S : List (matrixModel (Fin d))) (hL : (T ++ [η] ++ S).length ≤ d) (k : ℕ) :
    Continuous (fun r : ℝ => (realCoordinateLine (liPrefixPolynomial
      (T ++ [strictLinePoint η E r] ++ S)) X E).coeff k) := by
  have hL' (r : ℝ) : (T ++ [strictLinePoint η E r] ++ S).length ≤ d := by
    simpa only [List.length_append, List.length_singleton] using hL
  simp_rw [liPrefixLine_coeff _ (hL' _) X E k]
  simp only [List.length_append,List.length_singleton,boundaryShift_wedge,add_mul,
    smul_mul_assoc,map_add,map_smul,smul_eq_mul]
  split_ifs <;> fun_prop

/-- Every fixed strict tester remains in the cone for an entire neighborhood of zero. -/
theorem boundaryShift_eventuallyMem {d : ℕ} (E η X : matrixModel (Fin d))
    (T S : List (matrixModel (Fin d))) (hX : X ∈ liPrefixCone E (T ++ [η] ++ S)) :
    ∀ᶠ r : ℝ in 𝓝 0, X ∈ liPrefixCone E (T ++ [strictLinePoint η E r] ++ S) := by
  let m := d - (T.length+1+S.length)
  have hz : strictLinePoint η E 0 = η := by apply Subtype.ext; simp [strictLinePoint]
  have ev (k : Fin (m+1)) : ∀ᶠ r : ℝ in 𝓝 0,
      0 < (realCoordinateLine (liPrefixPolynomial (T ++ [strictLinePoint η E r] ++ S)) X E).coeff k := by
    apply (isOpen_lt continuous_const (boundaryShift_lineCoeff_continuous E η X T S hX.1 k)).mem_nhds
    change 0 < (realCoordinateLine (liPrefixPolynomial (T ++ [strictLinePoint η E 0] ++ S)) X E).coeff k
    rw [hz]
    apply hX.2
    have hk := k.isLt
    simpa only [List.length_append,List.length_singleton] using (Nat.lt_succ_iff.mp hk)
  filter_upwards [Filter.eventually_all.mpr ev] with r hr
  constructor
  · simpa only [List.length_append,List.length_singleton] using hX.1
  · intro j hj
    have hj' : j ≤ m := by simpa only [m,List.length_append,List.length_singleton] using hj
    exact hr ⟨j,Nat.lt_succ_of_le hj'⟩

/-- All the strict suffix factors, tested in their respective moving cones, persist together. -/
theorem boundaryShift_eventuallySuffix {d : ℕ} (E η : matrixModel (Fin d))
    (T S : List (matrixModel (Fin d))) (hS : liStrictContinuation E (T ++ [η]) S) :
    ∀ᶠ r : ℝ in 𝓝 0, liStrictContinuation E (T ++ [strictLinePoint η E r]) S := by
  have ev (j : Fin S.length) : ∀ᶠ r : ℝ in 𝓝 0,
    S[j.val] ∈ liPrefixCone E (T ++ [strictLinePoint η E r] ++ S.take j.val) :=
    boundaryShift_eventuallyMem E η _ T (S.take j.val) (hS.2 j.val j.isLt)
  filter_upwards [Filter.eventually_all.mpr ev] with r hr
  exact ⟨by simpa using hS.1,fun j hj => hr ⟨j,hj⟩⟩

set_option backward.isDefEq.respectTransparency false

/-- Splitting a strict continuation at its first step retains the exact earlier list. -/
theorem boundaryStrict_cons {d : ℕ} (E A : matrixModel (Fin d)) (P S : List (matrixModel (Fin d))) :
    liStrictContinuation E P (A :: S) ↔
      A ∈ liPrefixCone E P ∧ liStrictContinuation E (P ++ [A]) S := by
  constructor
  · intro hs
    refine ⟨by simpa using hs.2 0 (by simp), ?_, ?_⟩
    · have hl := hs.1
      simp only [List.length_cons,List.length_append,List.length_nil] at *
      omega
    · intro j hj
      have h := hs.2 (j+1) (by simpa using hj)
      rw [List.getElem_cons_succ] at h
      simpa [List.append_assoc] using h
  · rintro ⟨hA,hs⟩
    refine ⟨?_,?_⟩
    · have hl := hs.1
      simp only [List.length_cons,List.length_append,List.length_nil] at *
      omega
    · intro j hj
      cases j with
      | zero => simpa using hA
      | succ j =>
        have hj' : j < S.length := by simpa using hj
        simpa [List.append_assoc] using hs.2 j hj'

/-- The boundary count records nonstrict factors relative to their own earlier factors. -/
noncomputable def liBoundaryStepCount {d : ℕ} (E : matrixModel (Fin d))
    (P : List (matrixModel (Fin d))) : List (matrixModel (Fin d)) → ℕ
  | [] => 0
  | A :: S => (by classical exact if A ∈ liPrefixCone E P then 0 else 1) +
      liBoundaryStepCount E (P ++ [A]) S

theorem liBoundaryStepCount_append {d : ℕ} (E : matrixModel (Fin d))
    (P T S : List (matrixModel (Fin d))) :
    liBoundaryStepCount E P (T ++ S) = liBoundaryStepCount E P T + liBoundaryStepCount E (P ++ T) S := by
  induction T generalizing P with
  | nil => simp [liBoundaryStepCount]
  | cons A T ih =>
    rw [List.cons_append]
    simp only [liBoundaryStepCount]
    rw [ih]
    simp only [List.append_assoc,List.singleton_append,Nat.add_assoc]

theorem liBoundaryStepCount_of_strict {d : ℕ} (E : matrixModel (Fin d))
    (P S : List (matrixModel (Fin d))) (hs : liStrictContinuation E P S) :
    liBoundaryStepCount E P S = 0 := by
  induction S generalizing P with
  | nil => rfl
  | cons A S ih =>
    have h := (boundaryStrict_cons E A P S).mp hs
    simp only [liBoundaryStepCount,ite_eq_left h.1,zero_add,ih (P ++ [A]) h.2]

/-- With any already retained prefix P (in particular the initial semipositive head),
the count starting immediately after P drops by exactly one. -/
theorem boundaryShift_count_after {d : ℕ} (E η moved : matrixModel (Fin d))
    (P T S : List (matrixModel (Fin d))) (hb : η ∉ liPrefixCone E (P ++ T))
    (hs : liStrictContinuation E ((P ++ T) ++ [η]) S)
    (hnew : liStrictContinuation E (P ++ T) (moved :: S)) :
    liBoundaryStepCount E P (T ++ moved :: S) + 1 = liBoundaryStepCount E P (T ++ η :: S) := by
  have hcnt : liBoundaryStepCount E (P ++ T) (η :: S) = 1 := by
    simp only [liBoundaryStepCount,ite_eq_right hb,liBoundaryStepCount_of_strict E _ S hs,add_zero]
  rw [liBoundaryStepCount_append,liBoundaryStepCount_append E P T (η :: S)]
  simp only [liBoundaryStepCount_of_strict E _ _ hnew,hcnt,add_zero]

theorem boundaryPrefix_of_append {d : ℕ} (E : matrixModel (Fin d))
    (P S : List (matrixModel (Fin d))) (hg : liAlmostGoodPrefix E (P ++ S)) : liAlmostGoodPrefix E P := by
  refine ⟨?_,?_⟩
  · have h := hg.1
    rw [List.length_append] at h
    omega
  · intro j hj
    have h := hg.2 j (by rw [List.length_append]; omega)
    rw [List.getElem_append_left hj,List.take_append_of_le_length hj.le] at h
    exact h

theorem boundaryPrefix_append_strict {d : ℕ} (E : matrixModel (Fin d))
    (P S : List (matrixModel (Fin d))) (hg : liAlmostGoodPrefix E P)
    (hn : wedgePrefix (P.map Subtype.val) ≠ 0) (hs : liStrictContinuation E P S) :
    liAlmostGoodPrefix E (P ++ S) ∧
      ∀ j ≤ (P ++ S).length, wedgePrefix (((P ++ S).take j).map Subtype.val) ≠ 0 := by
  have ha : liAlmostGoodPrefix E (P ++ S) := by
    refine ⟨by simpa using hs.1,?_⟩
    intro j hj
    by_cases hjP : j < P.length
    · simpa only [List.getElem_append_left hjP,List.take_append_of_le_length hjP.le] using hg.2 j hjP
    · have hPj : P.length ≤ j := Nat.le_of_not_gt hjP
      have hjs : j-P.length < S.length := by rw [List.length_append] at hj; omega
      rw [List.take_append, (List.take_eq_self_iff _).mpr hPj,List.getElem_append_right (by omega)]
      exact ⟨liStrictContinuation_partial_ne_zero hs hn _ hjs.le, subset_closure (hs.2 _ hjs)⟩
  refine ⟨ha,fun j hj => ?_⟩
  rcases lt_or_eq_of_le hj with hlt | rfl
  · exact (ha.2 j hlt).1
  · rw [List.take_length]
    have hlast := liStrictContinuation_partial_ne_zero hs hn S.length le_rfl
    rwa [List.take_length] at hlast

/-- Perturb exactly the last boundary factor. The testers C and λ are fixed elements of the
original full cone, while the suffix factors are strict in their respective successive cones. -/
theorem liBoundaryAdmissible {d : ℕ} (E η lam : matrixModel (Fin d))
    (T S C : List (matrixModel (Fin d))) (hE : E.val.PosDef)
    (hg : liAlmostGoodPrefix E (T ++ [η] ++ S))
    (hn : wedgePrefix ((T ++ [η] ++ S).map Subtype.val) ≠ 0)
    (hb : η ∉ liPrefixCone E T) (hs : liStrictContinuation E (T ++ [η]) S)
    (hC : ∀ A ∈ C, A ∈ liPrefixCone E (T ++ [η] ++ S))
    (hLam : lam ∈ liPrefixCone E (T ++ [η] ++ S)) :
    ∃ δ : ℝ, 0 < δ ∧ ∀ ε : ℝ, 0 < ε → ε < δ →
      let moved := strictLinePoint η E ε
      let L := T ++ [moved] ++ S
      L.length = (T ++ [η] ++ S).length ∧ liAlmostGoodPrefix E L ∧
      (∀ j ≤ L.length, wedgePrefix ((L.take j).map Subtype.val) ≠ 0) ∧
      liStrictContinuation E T (moved :: S) ∧
      liBoundaryStepCount E [] L + 1 = liBoundaryStepCount E [] (T ++ [η] ++ S) ∧
      (∀ A ∈ C, A ∈ liPrefixCone E L) ∧ lam ∈ liPrefixCone E L ∧
      wedgePrefix (L.map Subtype.val) = wedgePrefix ((T ++ [η] ++ S).map Subtype.val) +
        (ε : ℂ) • wedgePrefix ((T ++ [E] ++ S).map Subtype.val) := by
  have hT : liAlmostGoodPrefix E T := boundaryPrefix_of_append E T (η :: S)
    (by simpa [List.append_assoc] using hg)
  have hTn : wedgePrefix (T.map Subtype.val) ≠ 0 := by
    intro hz
    apply hn
    change ((List.map matrixForm (List.map Subtype.val (T ++ [η] ++ S))).prod) = 0
    simp only [List.map_append,List.prod_append]
    change wedgePrefix (T.map Subtype.val) * _ * _ = 0
    rw [hz,zero_mul,zero_mul]
  have hj : T.length < (T ++ [η] ++ S).length := by simp
  have ht : (T ++ [η] ++ S).take T.length = T := by
    rw [List.append_assoc,List.take_append_of_le_length (le_refl _),List.take_length]
  have hη : η ∈ liPrefixClosedCone E T := by
    have h := (hg.2 T.length hj).2
    rw [ht] at h
    simpa [List.append_assoc,List.getElem_append_right] using h
  have hh := boundaryPrefixModel_of_almostGood E hE (T ++ [η] ++ S) hg T.length hj.le
    (by rwa [ht])
  rw [ht] at hh
  obtain ⟨K,hK,_,hdir,_⟩ := hh
  have eC (j : Fin C.length) : ∀ᶠ r : ℝ in 𝓝 0,
      C[j.val] ∈ liPrefixCone E (T ++ [strictLinePoint η E r] ++ S) :=
    boundaryShift_eventuallyMem E η _ T S (hC _ (List.getElem_mem j.isLt))
  have ev := ((Filter.eventually_all.mpr eC).and
    (boundaryShift_eventuallyMem E η lam T S hLam)).and (boundaryShift_eventuallySuffix E η T S hs)
  obtain ⟨δ,hδ,he⟩ := Metric.eventually_nhds_iff.mp ev
  refine ⟨δ,hδ,?_⟩
  intro ε hε hεδ
  let moved := strictLinePoint η E ε
  have hdist : dist ε 0 < δ := by simpa [Real.dist_eq,abs_of_pos hε] using hεδ
  obtain ⟨⟨hCt,hLamt⟩,hst⟩ := he hdist
  have hshift : moved ∈ liPrefixCone E T := boundaryShift_prefix_strict E η T hT.1 K hK hdir hη ε hε
  have hnew := (boundaryStrict_cons E moved T S).mpr ⟨hshift,hst⟩
  have hout := boundaryPrefix_append_strict E T (moved :: S) hT hTn hnew
  refine ⟨by simp,by simpa [List.append_assoc] using hout.1,
    by simpa [List.append_assoc] using hout.2,hnew,?_,?_,hLamt,boundaryShift_wedge E η T S ε⟩
  · change liBoundaryStepCount E [] (T ++ [moved] ++ S) + 1 =
      liBoundaryStepCount E [] (T ++ [η] ++ S)
    simp only [List.append_assoc,List.singleton_append]
    exact boundaryShift_count_after E η moved [] T S hb hs hnew
  · intro A hA
    obtain ⟨j,hj,heq⟩ := List.getElem_of_mem hA
    exact heq ▸ hCt ⟨j,hj⟩

/-- Each sufficiently small perturbation also satisfies the restriction lemma on a dense
open set of hyperplanes whenever its length permits a codimension-one restriction. -/
theorem liBoundaryAdmissible_restriction {n : ℕ} (E η lam : matrixModel (Fin (n+1)))
    (T S : List (matrixModel (Fin (n+1)))) (hE : E.val.PosDef)
    (hg : liAlmostGoodPrefix E (T ++ [η] ++ S))
    (hn : wedgePrefix ((T ++ [η] ++ S).map Subtype.val) ≠ 0)
    (hb : η ∉ liPrefixCone E T) (hs : liStrictContinuation E (T ++ [η]) S)
    (hlam : lam ∈ liPrefixCone E (T ++ [η] ++ S)) (hlen : (T ++ [η] ++ S).length ≤ n) :
    ∃ δ : ℝ, 0 < δ ∧ ∀ ε : ℝ, 0 < ε → ε < δ →
      let L := T ++ [strictLinePoint η E ε] ++ S
      ∃ Ω : Set (FormHyperplane (n+1)), IsOpen Ω ∧ Dense Ω ∧
        ∀ W ∈ Ω, ∃ U : LiRestrictionFrame n, U.adaptedTo W ∧
          liAlmostGoodPrefix (U.hermitian E) (L.map U.hermitian) ∧
          (∀ j ≤ L.length, wedgePrefix (((L.map U.hermitian).take j).map Subtype.val) ≠ 0) := by
  obtain ⟨δ,hd,h⟩ := liBoundaryAdmissible E η lam T S [] hE hg hn hb hs (by simp) hlam
  refine ⟨δ,hd,fun ε hε hεδ => ?_⟩
  let L := T ++ [strictLinePoint η E ε] ++ S
  have hL : L.length ≤ n := by simpa [L] using hlen
  let P : liPrefixModel (n+1) := ⟨E,hE,L,hL.trans (Nat.le_succ _)⟩
  obtain ⟨_,hgood,hpartial,_⟩ := h ε hε hεδ
  obtain ⟨Ω,hO,hD,hW⟩ := (liRestrict P hL).1 hgood
  refine ⟨Ω,hO,hD,fun W hw => ?_⟩
  obtain ⟨⟨U,hu⟩,hall⟩ := hW W hw
  obtain ⟨hU,hUj,_⟩ := hall U hu
  exact ⟨U,hu,hU,fun j hj => hUj j hj (hpartial j hj)⟩

/-- An indefinite tester in the cone of the singular coordinate form. -/
private def boundaryWitnessB : matrixModel (Fin 2) :=
  ⟨Matrix.diagonal ![-1,1], by
    ext i j
    fin_cases i <;> fin_cases j <;> simp [Matrix.conjTranspose_apply]⟩

private theorem boundaryWitness_not_psd : ¬ boundaryWitnessB.val.PosSemidef := by
  intro hp
  have hdiag : 0 ≤ boundaryWitnessB.val 0 0 := hp.diag_nonneg
  have hr := (Complex.nonneg_iff.mp hdiag).1
  norm_num [boundaryWitnessB] at hr

private theorem boundaryWitness_first :
    liAlmostGoodPrefix (determinantDirection (ι := Fin 2)) [liE11] ∧
    liE11 ∉ liPrefixCone determinantDirection [] := by
  let E := determinantDirection (ι := Fin 2)
  have hc := liPrefixCone_eq_hyperbolic E [] (Nat.zero_le _) (determinantCone (ι := Fin 2)) rfl rfl
  have closed : liE11 ∈ liPrefixClosedCone E [] := by
    change liE11 ∈ closure (liPrefixCone E [])
    rw [hc, ← hyperbolicClosedCone,determinant_closedCone]
    exact liE11_psd
  constructor
  · refine ⟨by decide,?_⟩
    intro j hj
    have hj0 : j=0 := by simpa using hj
    subst j
    exact ⟨by simp,closed⟩
  · change liE11 ∉ liPrefixCone E []
    rw [hc,determinant_openCone]
    intro hp
    exact hp.det_pos.ne' liE11_singular

private theorem boundaryWitness_suffix :
    liStrictContinuation determinantDirection [liE11] [boundaryWitnessB] ∧
    liPrefixCone determinantDirection [liE11,boundaryWitnessB] = Set.univ ∧
    wedgePrefix ([liE11,boundaryWitnessB].map Subtype.val) ≠ 0 := by
  let E := determinantDirection (ι := Fin 2)
  let B := boundaryWitnessB
  have hB : B ∈ liPrefixCone E [liE11] := by
    rw [liE11_actual_cone]
    change 0 < (B.val 1 1).re
    norm_num [B,boundaryWitnessB]
  have hs : liStrictContinuation E [liE11] [B] :=
    (boundaryStrict_cons E B [liE11] []).mpr ⟨hB,(liStrictContinuation_empty E [liE11,B]).2 (by decide)⟩
  have htop := liPrefix_last_strict_positive (T := [liE11]) (A := B) (E := E) (by decide) hB
  exact ⟨hs,liPrefixCone_terminal E [liE11,B] (by decide) htop,
    liPrefix_snoc_nonzero (T := [liE11]) (E := E) (A := B) (by decide) hB⟩

/-- The singular coordinate line is a boundary factor. Its indefinite successor, with
diagonal entries -1 and 1, remains strict throughout a positive interval. -/
theorem liBoundaryAdmissible_singular_witness :
    liE11.val.det = 0 ∧ ∃ B : matrixModel (Fin 2), ¬ B.val.PosSemidef ∧
      ∃ δ : ℝ, 0 < δ ∧ ∀ ε : ℝ, 0 < ε → ε < δ →
        let E := determinantDirection (ι := Fin 2)
        let moved := strictLinePoint liE11 E ε
        liStrictContinuation E [] [moved,B] ∧
        B ∈ liPrefixCone E [moved,B] ∧
        liBoundaryStepCount E [] [moved,B] + 1 = liBoundaryStepCount E [] [liE11,B] := by
  let E := determinantDirection (ι := Fin 2)
  let B := boundaryWitnessB
  have hE : E.val.PosDef := Matrix.PosDef.one
  have hη := liHeadWedge_ne_zero (by decide : 1 ≤ 2) liE11_psd liE11_ne_zero
  obtain ⟨hs,hU,hn⟩ := boundaryWitness_suffix
  have hgood := (boundaryPrefix_append_strict E [liE11] [B] boundaryWitness_first.1 hη hs).1
  have hf : B ∈ liPrefixCone E [liE11,B] := by rw [hU]; trivial
  have hC : ∀ A ∈ [B], A ∈ liPrefixCone E [liE11,B] := by
    intro A hA
    rw [List.mem_singleton] at hA
    subst A
    exact hf
  obtain ⟨δ,hd,ht⟩ := liBoundaryAdmissible E liE11 B [] [B] [B] hE hgood hn boundaryWitness_first.2 hs hC hf
  refine ⟨liE11_singular,B,boundaryWitness_not_psd,δ,hd,fun ε hε hεδ => ?_⟩
  obtain ⟨_,_,_,hstrict,hcount,_,hlam,_⟩ := ht ε hε hεδ
  exact ⟨hstrict,hlam,hcount⟩

end
end AnisotropicBarriers

