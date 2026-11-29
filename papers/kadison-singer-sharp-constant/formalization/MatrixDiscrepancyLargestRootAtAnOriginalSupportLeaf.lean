import MatrixDiscrepancyRealRootedConvexNodeMixtures
import MatrixDiscrepancyMSSLargestRootDescentAtOneNode
import MatrixDiscrepancyFiniteOriginalSupportLawInterface

open Matrix
open scoped BigOperators ComplexOrder
namespace AnisotropicBarriers
noncomputable section

variable {ι κ : Type*} [Fintype ι] [DecidableEq ι] [Fintype κ]

/-- A real representative of the actual expected characteristic polynomial. -/
def realNodePolynomial (S : κ → planeLaw ι) (B : matrixModel ι)
    (hS : ∀ j, planeCondition (S j)) : Polynomial ℝ :=
  Classical.choose (independentCharpoly_realRoots S B hS)

theorem realNodePolynomial_spec (S : κ → planeLaw ι) (B : matrixModel ι)
    (hS : ∀ j, planeCondition (S j)) :
    (realNodePolynomial S B hS).Monic ∧
    (realNodePolynomial S B hS).natDegree = Fintype.card ι ∧
    (realNodePolynomial S B hS).Splits ∧
    (realNodePolynomial S B hS).map Complex.ofRealHom = independentCharpoly S B.val ∧
    (Fintype.card ι = 0 → realNodePolynomial S B hS = 1) :=
  Classical.choose_spec (independentCharpoly_realRoots S B hS)

/-- Fixing an original atom retains an actual Hermitian background. -/
def childBackground (B : matrixModel ι) (L : planeLaw ι) (Y : matrixModel ι) :
    matrixModel ι :=
  ⟨B.val - planeCentered L Y, B.property.sub (planeCentered_hermitian L Y)⟩

/-- Complexification is injective, so a real node representative is canonical. -/
theorem realNodePolynomial_unique (p : Polynomial ℝ) (S : κ → planeLaw ι)
    (B : matrixModel ι) (hS : ∀ j, planeCondition (S j))
    (hp : p.map Complex.ofRealHom = independentCharpoly S B.val) :
    p = realNodePolynomial S B hS := by
  apply Polynomial.map_injective Complex.ofRealHom Complex.ofReal_injective
  rw [hp, (realNodePolynomial_spec S B hS).2.2.2.1]

/-- Scalar extension commutes with taking the finite expectation. -/
theorem map_real_expect {α : Type*} (μ : finiteLaw α) (f : α → Polynomial ℝ) :
    (finiteLawExpect μ f).map Complex.ofRealHom =
      finiteLawExpect μ (fun a => (f a).map Complex.ofRealHom) := by
  classical
  simp [finiteLawExpect, Polynomial.map_sum, Polynomial.map_smul]

/-- Every reweighted child mixture is the actual independent characteristic polynomial
of the recentered reweighted node. -/
theorem childMixture_realRoots (L : planeLaw ι) (S : κ → planeLaw ι)
    (B : matrixModel ι) (hL : planeCondition L) (hS : ∀ j, planeCondition (S j))
    (q : finiteLaw ↥L.law.weights.support) :
    (finiteLawExpect q (fun Y => realNodePolynomial S (childBackground B L Y.val) hS)).Splits := by
  let p := finiteLawExpect q (fun Y => realNodePolynomial S (childBackground B L Y.val) hS)
  have hp : p.map Complex.ofRealHom =
      finiteLawExpect q (fun Y => independentCharpoly S (B.val - planeCentered L Y.val)) := by
    rw [map_real_expect]
    congr 1
    funext Y
    exact (realNodePolynomial_spec S (childBackground B L Y.val) hS).2.2.2.1
  let P : Fin 0 → planeLaw ι := Fin.elim0
  let z : ∀ j, ↥(P j).law.weights.support := fun j => Fin.elim0 j
  obtain ⟨r, _, _, hr, he, _⟩ := (reweightNode B P z L S hL hS q).2.2
  have heq : p = r := by
    apply Polynomial.map_injective Complex.ofRealHom Complex.ofReal_injective
    exact hp.trans (by simpa [nodePrefixBackground] using he.symm)
  change p.Splits
  rw [heq]
  exact hr

/-- One actual marginal step: the selected atom has positive original mass, and its
conditional expected polynomial has no larger largest root than its parent. -/
theorem supportTree_oneStep (L : planeLaw ι) (S : κ → planeLaw ι)
    (B : matrixModel ι) (hL : planeCondition L) (hS : ∀ j, planeCondition (S j))
    (hd : 0 < Fintype.card ι) :
    ∃ Y ∈ finiteLawSupport L.law,
      largestRealRoot (realNodePolynomial S (childBackground B L Y) hS) ≤
      largestRealRoot (realNodePolynomial (nodeCons L S) B (fun i => by
        cases i with | none => exact hL | some j => exact hS j)) := by
  let hnode : ∀ i, planeCondition (nodeCons L S i) := fun i => by
    cases i with | none => exact hL | some j => exact hS j
  let f := fun Y => realNodePolynomial S (childBackground B L Y) hS
  obtain ⟨Y,hY,hbound⟩ := mixtureRootDescent L.law f (Fintype.card ι) hd
    (fun Y _ => (realNodePolynomial_spec S (childBackground B L Y) hS).1)
    (fun Y _ => (realNodePolynomial_spec S (childBackground B L Y) hS).2.1)
    (fun q => by
      rw [finiteLawExpect_nodeReweight]
      exact childMixture_realRoots L S B hL hS q)
  have he : finiteLawExpect L.law f = realNodePolynomial (nodeCons L S) B hnode := by
    apply realNodePolynomial_unique
    rw [map_real_expect, independentCharpoly_nodeCons]
    congr 1
    funext Y
    exact (realNodePolynomial_spec S (childBackground B L Y) hS).2.2.2.1
  exact ⟨Y,hY, by simpa [he, hnode, f] using hbound⟩

/-- At a fixed supported prefix the full simplex of child mixtures is the original
reweighted node, including its Hermitian recentering. -/
theorem prefixMixture_realRoots {π : Type*} [Fintype π]
    (A : matrixModel ι) (P : π → planeLaw ι)
    (z : ∀ i, ↥(P i).law.weights.support) (L : planeLaw ι) (S : κ → planeLaw ι)
    (hL : planeCondition L) (hS : ∀ j, planeCondition (S j))
    (q : finiteLaw ↥L.law.weights.support) :
    ∃ p : Polynomial ℝ, p.Monic ∧ p.natDegree = Fintype.card ι ∧ p.Splits ∧
      p.map Complex.ofRealHom = finiteLawExpect q (fun Y =>
        independentCharpoly S ((nodePrefixBackground A P z).val - planeCentered L Y.val)) ∧
      (Fintype.card ι = 0 → p = 1) :=
  (reweightNode A P z L S hL hS q).2.2

/-- The real characteristic polynomial of the actual Hermitian matrix. -/
def supportRealCharpoly (M : matrixModel ι) : Polynomial ℝ :=
  ∏ i, (Polynomial.X - Polynomial.C (M.property.eigenvalues i))

theorem supportRealCharpoly_map (M : matrixModel ι) :
    (supportRealCharpoly M).map Complex.ofRealHom = M.val.charpoly := by
  rw [M.property.charpoly_eq]
  simp [supportRealCharpoly, Polynomial.map_prod]

theorem supportRealCharpoly_spec (M : matrixModel ι) :
    (supportRealCharpoly M).Monic ∧ (supportRealCharpoly M).natDegree = Fintype.card ι ∧
      (supportRealCharpoly M).Splits := by
  refine ⟨Polynomial.monic_prod_of_monic _ _ (fun i _ => Polynomial.monic_X_sub_C _), ?_,
    Polynomial.Splits.prod (fun i _ => Polynomial.Splits.X_sub_C _)⟩
  have he := congrArg Polynomial.natDegree (supportRealCharpoly_map M)
  simpa only [Polynomial.natDegree_map_eq_of_injective (f := Complex.ofRealHom) Complex.ofReal_injective,
    Matrix.charpoly_natDegree_eq_dim] using he

/-- The original centered sample sum, translated by the deterministic background. -/
def supportLeafMatrix (L : κ → planeLaw ι) (A : matrixModel ι) (y : κ → matrixModel ι) :
    matrixModel ι :=
  ⟨(∑ i, planeCentered (L i) (y i)) - A.val,
    (isSelfAdjoint_sum _ (fun i _ => planeCentered_hermitian (L i) (y i))).sub A.property⟩

theorem supportTreeProduct_iff (L : κ → planeLaw ι) (y : κ → matrixModel ι) :
    y ∈ finiteLawSupport (planeIndependentLaw L) ↔ ∀ i, y i ∈ finiteLawSupport (L i).law := by
  classical
  simp only [finiteLawSupport, planeIndependentLaw, finiteLawProduct_support, Fintype.mem_piFinset]

theorem supportTree_empty_leaf [IsEmpty κ] (L : κ → planeLaw ι) (A : matrixModel ι)
    (hL : ∀ j, planeCondition (L j)) (y : κ → matrixModel ι) :
    supportRealCharpoly (supportLeafMatrix L A y) = realNodePolynomial L A hL := by
  apply realNodePolynomial_unique
  rw [supportRealCharpoly_map, independentCharpoly_empty_labels]
  simp [supportLeafMatrix]

/-- A selected step is the corresponding simplex endpoint on the original support,
with its compensated mean and its actual conditional polynomial. -/
theorem supportTree_step_endpoint (L : planeLaw ι) (S : κ → planeLaw ι) (A : matrixModel ι)
    (hL : planeCondition L) (hS : ∀ j, planeCondition (S j)) (hd : 0 < Fintype.card ι) :
    ∃ Y : ↥L.law.weights.support, let q := Convexity.StdSimplex.single Y
      finiteLawSupport (planeReweight L q).law = {Y.val} ∧
      (realNodePolynomial S (childBackground A L Y.val) hS).map Complex.ofRealHom =
        independentCharpoly (nodeCons (planeReweight L q) S) (reweightedBackground L q A).val ∧
      largestRealRoot (realNodePolynomial S (childBackground A L Y.val) hS) ≤
        largestRealRoot (realNodePolynomial (nodeCons L S) A (fun j => by
          cases j with | none => exact hL | some i => exact hS i)) := by
  obtain ⟨a, ha, hh⟩ := supportTree_oneStep L S A hL hS hd
  let Y : ↥L.law.weights.support := ⟨a, ha⟩
  obtain ⟨hs, he⟩ := nodeEndpoint L S A Y
  exact ⟨Y, hs, (realNodePolynomial_spec S (childBackground A L a) hS).2.2.2.1.trans he.symm, hh⟩

theorem supportLeafMatrix_nodeCons (L : planeLaw ι) (S : κ → planeLaw ι) (A : matrixModel ι)
    (Y : matrixModel ι) (y : κ → matrixModel ι) :
    supportLeafMatrix (nodeCons L S) A (nodeCons Y y) = supportLeafMatrix S (childBackground A L Y) y := by
  apply Subtype.ext
  simp only [supportLeafMatrix, childBackground, Fintype.sum_option, nodeCons]
  abel

private def SupportTreeChoice (ι : Type*) [Fintype ι] [DecidableEq ι] (κ : Type*) [Fintype κ] : Prop :=
  ∀ (L : κ → planeLaw ι) (A : matrixModel ι) (hL : ∀ j, planeCondition (L j)),
    ∃ y : κ → matrixModel ι, (∀ j, y j ∈ finiteLawSupport (L j).law) ∧
      largestRealRoot (supportRealCharpoly (supportLeafMatrix L A y)) ≤
        largestRealRoot (realNodePolynomial L A hL)

/-- Finite induction chooses original positive-mass atoms, retaining the old marginal
means in the physical sum at every step. -/
private theorem supportTree_choose (hd : 0 < Fintype.card ι) : SupportTreeChoice ι κ := by
  classical
  refine Fintype.induction_empty_option (P := fun k => SupportTreeChoice ι k) ?_ ?_ ?_ κ
  · intro α β hβ e ih L A hL
    let := Fintype.ofEquiv β e.symm
    obtain ⟨y, hy, hroot⟩ := ih (L ∘ e) A (fun i => hL (e i))
    let z := y ∘ e.symm
    have hm : supportLeafMatrix (L ∘ e) A y = supportLeafMatrix L A z := by
      apply Subtype.ext
      apply congrArg (fun T : Matrix ι ι ℂ => T - A.val)
      exact Fintype.sum_equiv e _ _ (fun i => by simp [z])
    have hn : realNodePolynomial (L ∘ e) A (fun j => hL (e j)) = realNodePolynomial L A hL := by
      apply realNodePolynomial_unique
      exact (realNodePolynomial_spec _ _ _).2.2.2.1.trans (independentCharpoly_reindex e L A.val)
    refine ⟨z, fun i => ?_, ?_⟩
    · simpa [z] using hy (e.symm i)
    · simpa only [hm, hn] using hroot
  · intro L A hL
    let y : PEmpty → matrixModel ι := fun i => i.elim
    exact ⟨y, fun i => i.elim, le_of_eq (congrArg largestRealRoot (supportTree_empty_leaf L A hL y))⟩
  · intro α _ ih F A hF
    let L := F none
    let S := fun i : α => F (some i)
    have hS : ∀ i, planeCondition (S i) := fun i => hF (some i)
    have hcons : nodeCons L S = F := by funext i; cases i <;> rfl
    obtain ⟨Y, _, _, hstep⟩ := supportTree_step_endpoint L S A (hF none) hS hd
    obtain ⟨y, hy, htail⟩ := ih S (childBackground A L Y.val) hS
    have hm : supportLeafMatrix S (childBackground A L Y.val) y = supportLeafMatrix F A (nodeCons Y.val y) := by
      simpa only [hcons] using (supportLeafMatrix_nodeCons L S A Y.val y).symm
    refine ⟨nodeCons Y.val y, ?_, ?_⟩
    · rintro (_ | i)
      · exact Y.property
      · exact hy i
    · simpa only [hm, hcons] using le_trans htail hstep

/-- A leaf in the support of the original product has largest real root at most
that of the actual initial expected characteristic polynomial. -/
theorem supportTreeDescent (L : κ → planeLaw ι) (A : matrixModel ι)
    (hL : ∀ j, planeCondition (L j)) (hd : 0 < Fintype.card ι) :
    ∃ y ∈ finiteLawSupport (planeIndependentLaw L),
      (∀ j, y j ∈ finiteLawSupport (L j).law) ∧
      largestRealRoot (supportRealCharpoly (supportLeafMatrix L A y)) ≤
        largestRealRoot (realNodePolynomial L A hL) := by
  obtain ⟨y, hy, hroot⟩ := supportTree_choose hd L A hL
  exact ⟨y, (supportTreeProduct_iff L y).2 hy, hy, hroot⟩

/-- For singleton original marginals the joint mass is one at the forced tuple,
and its real characteristic polynomial is exactly the parent. -/
theorem supportTree_singletons (L : κ → planeLaw ι) (A : matrixModel ι)
    (hL : ∀ j, planeCondition (L j)) (z : κ → matrixModel ι)
    (hz : ∀ j, finiteLawSupport (L j).law = {z j}) :
    (planeIndependentLaw L).weights z = 1 ∧
      supportRealCharpoly (supportLeafMatrix L A z) = realNodePolynomial L A hL := by
  classical
  have hs : finiteLawSupport (planeIndependentLaw L) = {z} := by
    ext y
    simp only [supportTreeProduct_iff, hz, Finset.mem_singleton]
    exact ⟨fun h => funext h, fun h i => congrFun h i⟩
  have ht : (∑ y ∈ finiteLawSupport (planeIndependentLaw L), (planeIndependentLaw L).weights y) = 1 :=
    (planeIndependentLaw L).total
  have hm : (planeIndependentLaw L).weights z = 1 := by simpa only [hs, Finset.sum_singleton] using ht
  refine ⟨hm, realNodePolynomial_unique _ _ _ _ ?_⟩
  rw [supportRealCharpoly_map, independentCharpoly, finiteLawExpect, hs, Finset.sum_singleton, hm, one_smul]
  rfl

/-- In zero physical dimension both polynomials are one. Root selection is only
asserted in positive physical dimension. -/
theorem supportTree_degree_zero (L : κ → planeLaw ι) (A : matrixModel ι)
    (hL : ∀ j, planeCondition (L j)) (hd : Fintype.card ι = 0) (y : κ → matrixModel ι) :
    realNodePolynomial L A hL = 1 ∧ supportRealCharpoly (supportLeafMatrix L A y) = 1 := by
  have : IsEmpty ι := Fintype.card_eq_zero_iff.mp hd
  exact ⟨(realNodePolynomial_spec L A hL).2.2.2.2 hd, by simp [supportRealCharpoly]⟩

/-- With a fixed original prefix the comparison is against its normalized
conditional expectation and the chosen full tuple extends that prefix. -/
theorem supportTreeDescent_prefix {π : Type*} [Fintype π] (A : matrixModel ι)
    (P : π → planeLaw ι) (z : ∀ i, ↥(P i).law.weights.support) (S : κ → planeLaw ι)
    (hS : ∀ j, planeCondition (S j)) (hd : 0 < Fintype.card ι) :
    let B := nodePrefixBackground A P z
    let m := (planeIndependentLaw P).weights (fun i => (z i).val)
    0 < m ∧ (realNodePolynomial S B hS).map Complex.ofRealHom =
      m⁻¹ • (∑ y ∈ nodePrefixEvent P S z, (planeIndependentLaw (Sum.elim P S)).weights y •
        (supportLeafMatrix (Sum.elim P S) A y).val.charpoly) ∧
      ∃ y ∈ nodePrefixEvent P S z, (∀ j, y (.inl j) = (z j).val) ∧
        largestRealRoot (supportRealCharpoly (supportLeafMatrix (Sum.elim P S) A y)) ≤
          largestRealRoot (realNodePolynomial S B hS) := by
  classical
  obtain ⟨hm, hcond⟩ := independentCharpoly_prefix_condition A P S z
  obtain ⟨y, _, hy, hroot⟩ := supportTreeDescent S (nodePrefixBackground A P z) hS hd
  let t := Sum.elim (fun i => (z i).val) y
  have ht : t ∈ nodePrefixEvent P S z := by
    apply Finset.mem_filter.mpr
    refine ⟨(supportTreeProduct_iff _ _).mpr ?_, fun _ => rfl⟩
    rintro (i | j)
    · exact (z i).property
    · exact hy j
  have he : supportLeafMatrix (Sum.elim P S) A t = supportLeafMatrix S (nodePrefixBackground A P z) y := by
    apply Subtype.ext
    simp only [supportLeafMatrix, nodePrefixBackground, Fintype.sum_sum_type, t, Sum.elim_inl, Sum.elim_inr]
    abel
  exact ⟨hm, (realNodePolynomial_spec S _ hS).2.2.2.1.trans hcond.symm, t, ht, fun _ => rfl,
    by simpa only [he] using hroot⟩

/-- The first chosen atom and the rest of the tuple give both inequalities along
the same branch of the original support tree. -/
theorem supportTreeDescent_node (L : planeLaw ι) (S : κ → planeLaw ι) (A : matrixModel ι)
    (hL : planeCondition L) (hS : ∀ j, planeCondition (S j)) (hd : 0 < Fintype.card ι) :
    ∃ Y : ↥L.law.weights.support, ∃ t ∈ finiteLawSupport (planeIndependentLaw (nodeCons L S)),
      t none = Y.val ∧
      largestRealRoot (supportRealCharpoly (supportLeafMatrix (nodeCons L S) A t)) ≤
        largestRealRoot (realNodePolynomial S (childBackground A L Y.val) hS) ∧
      largestRealRoot (realNodePolynomial S (childBackground A L Y.val) hS) ≤
        largestRealRoot (realNodePolynomial (nodeCons L S) A (fun j => by
          cases j with | none => exact hL | some i => exact hS i)) := by
  obtain ⟨Y, _, _, hstep⟩ := supportTree_step_endpoint L S A hL hS hd
  obtain ⟨y, _, hy, htail⟩ := supportTreeDescent S (childBackground A L Y.val) hS hd
  refine ⟨Y, nodeCons Y.val y, (supportTreeProduct_iff _ _).mpr ?_, rfl, ?_, hstep⟩
  · rintro (_ | i)
    · exact Y.property
    · exact hy i
  · simpa only [supportLeafMatrix_nodeCons] using htail

/-- Two successive original two-atom marginals with probabilities one third and
two thirds, and the selected leaf, child and root on a single branch. -/
theorem supportTree_nonuniform_witness (A : matrixModel (Fin 1)) :
    ∃ (L : planeLaw (Fin 1)) (hL : planeCondition L) (a b : matrixModel (Fin 1)),
      a ≠ b ∧ finiteLawSupport L.law = {a, b} ∧ L.law.weights a = 1/3 ∧ L.law.weights b = 2/3 ∧
      ∃ t ∈ finiteLawSupport (planeIndependentLaw (fun _ : Option Unit => L)),
        largestRealRoot (supportRealCharpoly (supportLeafMatrix (fun _ : Option Unit => L) A t)) ≤
          largestRealRoot (realNodePolynomial (fun _ : Unit => L) (childBackground A L (t none)) (fun _ => hL)) ∧
        largestRealRoot (realNodePolynomial (fun _ : Unit => L) (childBackground A L (t none)) (fun _ => hL)) ≤
          largestRealRoot (realNodePolynomial (fun _ : Option Unit => L) A (fun _ => hL)) := by
  classical
  let a : matrixModel (Fin 1) := ⟨0, Matrix.isHermitian_zero⟩
  let b : matrixModel (Fin 1) := ⟨1, Matrix.isHermitian_one⟩
  have hne : a ≠ b := by
    intro h
    have he := congrArg (fun T : matrixModel (Fin 1) => T.val 0 0) h
    norm_num [a, b] at he
  let p : finiteLaw (matrixModel (Fin 1)) := Convexity.StdSimplex.duple a b
    (s := 1/3) (t := 2/3) (by norm_num) (by norm_num) (by norm_num)
  let L : planeLaw (Fin 1) := {
    law := p, dimension := 1, dimension_le_two := by decide
    frame := 1, frame_orthonormal := by simp
    affine_support := by intros; simp }
  have hL : planeCondition L := by intro h; exact (by decide : (1 : ℕ) ≠ 2) h |>.elim
  have hs : finiteLawSupport p = {a,b} :=
    finiteLawDuple_support hne (by norm_num) (by norm_num) (by norm_num)
  have ha : p.weights a = 1/3 := by
    simp [p, Convexity.StdSimplex.duple, hne]
  have hb : p.weights b = 2/3 := by
    simp [p, Convexity.StdSimplex.duple, hne.symm]
  obtain ⟨Y, t, ht, hY, hlo, hhi⟩ := supportTreeDescent_node L (fun _ : Unit => L) A hL
    (fun _ => hL) (by simp)
  have hc : nodeCons L (fun _ : Unit => L) = (fun _ : Option Unit => L) := by
    funext i
    cases i <;> rfl
  refine ⟨L, hL, a, b, hne, hs, ha, hb, t, ?_, ?_, ?_⟩
  · simpa only [hc] using ht
  · simpa only [hc, hY] using hlo
  · simpa only [hc, hY] using hhi

end
end AnisotropicBarriers
