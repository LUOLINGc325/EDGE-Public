import MatrixDiscrepancyFiniteOriginalSupportLawInterface
import MatrixDiscrepancyHermitianAffinePlaneSupport
import MatrixDiscrepancyProductLawExpectedCharacteristicPolynomial
import MatrixDiscrepancyRealRootednessAtEveryBackground

open Matrix
open scoped BigOperators ComplexOrder
namespace AnisotropicBarriers
noncomputable section
variable {ι Λ : Type*} [Fintype ι] [DecidableEq ι] [Fintype Λ]

/-- Real root data for any actual independent family satisfying the plane condition. -/
theorem independentCharpoly_realRoots (L : Λ → planeLaw ι) (A : matrixModel ι)
    (hL : ∀ i, planeCondition (L i)) :
    ∃ p : Polynomial ℝ, p.Monic ∧ p.natDegree = Fintype.card ι ∧ p.Splits ∧
      p.map Complex.ofRealHom = independentCharpoly L A.val ∧
      (Fintype.card ι = 0 → p = 1) := by
  classical
  obtain ⟨p, hm, hd, hs, he, hz⟩ := pairedRealRoot A
    (fun i => lawPlaneAxis (L i) 0) (fun i => lawPlaneAxis (L i) 1)
    (fun i => planeVarianceValue (L i)) (fun i => (planeVariance (L i) (hL i)).1)
  exact ⟨p, hm, hd, hs, he.trans (expectedPolynomial L A.val).1.symm, hz⟩

/-- Recentring the reweighted law shifts only the deterministic background. -/
theorem planeReweight_centered_shift (L : planeLaw ι)
    (q : finiteLaw ↥L.law.weights.support) (A : Matrix ι ι ℂ) (Y : matrixModel ι) :
    A - planeCentered L Y =
      (A + planeMean L - planeMean (planeReweight L q)) -
        planeCentered (planeReweight L q) Y := by
  simp only [planeCentered]
  abel

/-- The newly centered background is Hermitian even for nonzero affine means. -/
def reweightedBackground (L : planeLaw ι)
    (q : finiteLaw ↥L.law.weights.support) (A : matrixModel ι) : matrixModel ι :=
  ⟨A.val + planeMean L - planeMean (planeReweight L q),
    (A.property.add (planeMean_hermitian L)).sub (planeMean_hermitian (planeReweight L q))⟩

/-- The replacement simplex preserves both actual support and plane condition. -/
theorem reweight_condition_and_support (L : planeLaw ι) (hL : planeCondition L)
    (q : finiteLaw ↥L.law.weights.support) :
    planeCondition (planeReweight L q) ∧
      finiteLawSupport (planeReweight L q).law ⊆ finiteLawSupport L.law :=
  ⟨planeCondition_reweight L hL q, planeReweight_support_subset L q⟩
end
end AnisotropicBarriers
namespace AnisotropicBarriers
noncomputable section
open Matrix
open scoped BigOperators ComplexOrder

/-- The next coordinate is `none`; each untouched suffix coordinate keeps its own label. -/
def nodeCons {α κ : Type*} (head : α) (tail : κ → α) : Option κ → α
  | none => head
  | some j => tail j

/-- Disintegration of the actual independent finite law over one coordinate. -/
theorem finiteLawExpect_nodeCons {X κ M : Type*} [Fintype κ] [AddCommMonoid M] [Module ℝ M]
    (p : finiteLaw X) (s : κ → finiteLaw X) (f : (Option κ → X) → M) :
    finiteLawExpect (finiteLawProduct (fun _ => X) (nodeCons p s)) f =
      finiteLawExpect p (fun a =>
        finiteLawExpect (finiteLawProduct (fun _ => X) s) (fun b => f (nodeCons a b))) := by
  classical
  let μ := finiteLawProduct (fun _ => X) s
  let e : (Option κ → X) ≃ X × (κ → X) := Equiv.piOptionEquivProd
  have hj (y : Option κ → X) : nodeCons (e y).1 (e y).2 = y := by
    funext i
    cases i <;> rfl
  unfold finiteLawExpect
  calc
    _ = ∑ z ∈ finiteLawSupport p ×ˢ finiteLawSupport μ,
        (p.weights z.1 * μ.weights z.2) • f (nodeCons z.1 z.2) := by
      apply Finset.sum_equiv e
      · intro y
        simp only [finiteLawSupport, μ, finiteLawProduct_support, Fintype.mem_piFinset,
          Finset.mem_product, Option.forall, nodeCons, e, Equiv.piOptionEquivProd_apply]
      · intro y _
        rw [hj, finiteLawProduct_weights, Fintype.prod_option]
        rfl
    _ = _ := by simp only [Finset.sum_product, mul_smul, Finset.smul_sum, μ]

/-- Pushforward of a simplex from the original support, preserving its zero weights. -/
theorem finiteLawExpect_nodeReweight {X M : Type*} [AddCommMonoid M] [Module ℝ M]
    (p : finiteLaw X) (q : finiteLaw ↥p.weights.support) (f : X → M) :
    finiteLawExpect (finiteLawReweight p q) f = finiteLawExpect q (fun y => f y.val) := by
  classical
  simp only [finiteLawExpect, finiteLawSupport, finiteLawReweight_support, Finset.sum_map,
    Function.Embedding.subtype_apply, finiteLawReweight_weights]

variable {ι κ : Type*} [Fintype ι] [DecidableEq ι] [Fintype κ]

/-- Fixing the next atom leaves the original means in the children's backgrounds. -/
theorem independentCharpoly_nodeCons (L : planeLaw ι) (S : κ → planeLaw ι) (A : Matrix ι ι ℂ) :
    independentCharpoly (nodeCons L S) A =
      finiteLawExpect L.law (fun Y => independentCharpoly S (A - planeCentered L Y)) := by
  unfold independentCharpoly planeIndependentLaw
  have hl : (fun i => (nodeCons L S i).law) = nodeCons L.law (fun j => (S j).law) := by
    funext i
    cases i <;> rfl
  rw [hl, finiteLawExpect_nodeCons]
  congr 1
  funext Y
  congr 1
  funext y
  rw [Fintype.sum_option]
  apply congrArg Matrix.charpoly
  change planeCentered L Y + (∑ i, planeCentered (S i) (y i)) - A =
    (∑ i, planeCentered (S i) (y i)) - (A - planeCentered L Y)
  abel

/-- Conditioning on any fixed positive-mass prefix subtracts exactly its centered sum. -/
def nodePrefixBackground {π : Type*} [Fintype π] (A : matrixModel ι) (P : π → planeLaw ι)
    (z : ∀ i, ↥(P i).law.weights.support) : matrixModel ι :=
  ⟨A.val - ∑ i, planeCentered (P i) (z i).val,
    A.property.sub (isSelfAdjoint_sum _ (fun i _ => planeCentered_hermitian (P i) (z i).val))⟩

/-- Equality of the simplex mixture of original children with the independent reweighted
node, after the compensating shift of the deterministic background. -/
theorem nodeMixture_eq_reweighted (L : planeLaw ι) (S : κ → planeLaw ι)
    (q : finiteLaw ↥L.law.weights.support) (A : matrixModel ι) :
    finiteLawExpect q (fun Y => independentCharpoly S (A.val - planeCentered L Y.val)) =
      independentCharpoly (nodeCons (planeReweight L q) S) (reweightedBackground L q A).val := by
  rw [independentCharpoly_nodeCons]
  change _ = finiteLawExpect (finiteLawReweight L.law q) _
  rw [finiteLawExpect_nodeReweight]
  congr 1
  funext Y
  exact congrArg (independentCharpoly S) (planeReweight_centered_shift L q A.val Y.val)

/-- Every simplex of child polynomials at any actual prefix has its exact reweighted
product-law representation and is monic and real-rooted of the physical dimension. -/
theorem reweightNode {π : Type*} [Fintype π] (A : matrixModel ι) (P : π → planeLaw ι)
    (z : ∀ i, ↥(P i).law.weights.support) (L : planeLaw ι) (S : κ → planeLaw ι)
    (hL : planeCondition L) (hS : ∀ j, planeCondition (S j)) (q : finiteLaw ↥L.law.weights.support) :
    let B := nodePrefixBackground A P z
    let m := finiteLawExpect q (fun Y => independentCharpoly S (B.val - planeCentered L Y.val))
    m = independentCharpoly (nodeCons (planeReweight L q) S) (reweightedBackground L q B).val ∧
      (∀ Y : ↥L.law.weights.support,
        Y.val ∈ finiteLawSupport (planeReweight L q).law ↔ 0 < q.weights Y) ∧
      ∃ p : Polynomial ℝ, p.Monic ∧ p.natDegree = Fintype.card ι ∧ p.Splits ∧
        p.map Complex.ofRealHom = m ∧ (Fintype.card ι = 0 → p = 1) := by
  let B := nodePrefixBackground A P z
  have he := nodeMixture_eq_reweighted L S q B
  refine ⟨he, ?_, ?_⟩
  · intro Y
    rw [finiteLawSupport_iff]
    change 0 < (finiteLawReweight L.law q).weights Y.val ↔ _
    rw [finiteLawReweight_weights]
  · obtain ⟨p,hm,hd,hs,hp,hz⟩ := independentCharpoly_realRoots (nodeCons (planeReweight L q) S)
      (reweightedBackground L q B) (fun i => by
        cases i with
        | none => exact planeCondition_reweight L hL q
        | some j => exact hS j)
    exact ⟨p,hm,hd,hs,hp.trans he.symm,hz⟩

end
end AnisotropicBarriers
namespace AnisotropicBarriers
noncomputable section
open Matrix
open scoped BigOperators ComplexOrder
variable {ι π κ : Type*} [Fintype ι] [DecidableEq ι] [Fintype π] [Fintype κ]

/-- Positive-mass assignments in the full product that agree with the selected prefix. -/
def nodePrefixEvent (P : π → planeLaw ι) (S : κ → planeLaw ι)
    (z : ∀ i, ↥(P i).law.weights.support) : Finset (π ⊕ κ → matrixModel ι) := by
  classical
  exact (finiteLawSupport (planeIndependentLaw (Sum.elim P S))).filter
    (fun y => ∀ i, y (.inl i) = (z i).val)

private theorem nodeProductSupport {α : Type*} [Fintype α] (L : α → planeLaw ι)
    (y : α → matrixModel ι) :
    y ∈ finiteLawSupport (planeIndependentLaw L) ↔ ∀ i, y i ∈ (L i).law.weights.support := by
  classical
  simp only [finiteLawSupport, planeIndependentLaw, finiteLawProduct_support, Fintype.mem_piFinset]

/-- Relabeling any original finite index family into prefix, next, and suffix coordinates
preserves the actual product expectation. -/
theorem independentCharpoly_reindex (e : π ≃ κ) (L : κ → planeLaw ι) (A : Matrix ι ι ℂ) :
    independentCharpoly (L ∘ e) A = independentCharpoly L A := by
  classical
  let E := e.arrowCongr (Equiv.refl (matrixModel ι))
  have he (y : π → matrixModel ι) (i : π) : E y (e i) = y i := by simp [E]
  unfold independentCharpoly finiteLawExpect
  apply Finset.sum_equiv E
  · intro y
    rw [nodeProductSupport,nodeProductSupport]
    constructor
    · intro h j
      obtain ⟨i,rfl⟩ := e.surjective j
      simpa only [he,Function.comp_apply] using h i
    · intro h i
      simpa only [he,Function.comp_apply] using h (e i)
  · intro y _
    have hw : (planeIndependentLaw (L ∘ e)).weights y = (planeIndependentLaw L).weights (E y) :=
      Fintype.prod_equiv e _ _ (fun i => by simp [he])
    have hs : (∑ i, planeCentered ((L ∘ e) i) (y i)) = ∑ j, planeCentered (L j) (E y j) :=
      Fintype.sum_equiv e _ _ (fun i => by simp [he])
    exact congrArg₂ (fun (t : ℝ) (B : Matrix ι ι ℂ) => t • (B-A).charpoly) hw hs

 
theorem nodePrefixFactor {M : Type*} [AddCommMonoid M] [Module ℝ M]
    (P : π → planeLaw ι) (S : κ → planeLaw ι)
    (z : ∀ i, ↥(P i).law.weights.support) (f : (π ⊕ κ → matrixModel ι) → M) :
    ∑ y ∈ nodePrefixEvent P S z, (planeIndependentLaw (Sum.elim P S)).weights y • f y =
      (planeIndependentLaw P).weights (fun i => (z i).val) •
        finiteLawExpect (planeIndependentLaw S) (fun y => f (Sum.elim (fun i => (z i).val) y)) := by
  classical
  rw [finiteLawExpect, Finset.smul_sum]
  symm
  apply Finset.sum_bij (fun b _ => Sum.elim (fun i => (z i).val) b)
  · intro b hb
    have hb' : ∀ j, b j ∈ (S j).law.weights.support := (nodeProductSupport S b).mp hb
    apply Finset.mem_filter.mpr
    refine ⟨?_,fun _ => rfl⟩
    apply (nodeProductSupport (Sum.elim P S) _).mpr
    rintro (i | j)
    · exact (z i).property
    · exact hb' j
  · intro b _ c _ he
    exact funext fun j => congrFun he (.inr j)
  · intro y hy
    obtain ⟨hsup,hz⟩ := Finset.mem_filter.mp hy
    have hh := (nodeProductSupport (Sum.elim P S) _).mp hsup
    refine ⟨fun j => y (.inr j), (nodeProductSupport S _).mpr (fun j => hh (.inr j)), ?_⟩
    funext i
    cases i with
    | inl i => exact (hz i).symm
    | inr j => rfl
  · intro b _
    rw [← mul_smul]
    apply congrArg (fun t : ℝ => t • f (Sum.elim (fun i => (z i).val) b))
    simp only [planeIndependentLaw,finiteLawProduct_weights,Fintype.prod_sum_type,Sum.elim_inl,Sum.elim_inr]

/-- The child expectation is literally the normalized characteristic-polynomial sum on
its product-support event, for every finite prefix and every finite suffix. -/
theorem independentCharpoly_prefix_condition (A : matrixModel ι) (P : π → planeLaw ι)
    (S : κ → planeLaw ι) (z : ∀ i, ↥(P i).law.weights.support) :
    let m := (planeIndependentLaw P).weights (fun i => (z i).val)
    0 < m ∧
    m⁻¹ • (∑ y ∈ nodePrefixEvent P S z, (planeIndependentLaw (Sum.elim P S)).weights y •
      ((∑ i, planeCentered ((Sum.elim P S) i) (y i)) - A.val).charpoly) =
      independentCharpoly S (nodePrefixBackground A P z).val := by
  have hm : 0 < (planeIndependentLaw P).weights (fun i => (z i).val) :=
    Finset.prod_pos (fun i _ => (finiteLawSupport_iff _ _).mp (z i).property)
  refine ⟨hm, ?_⟩
  rw [nodePrefixFactor, inv_smul_smul₀ hm.ne']
  unfold independentCharpoly
  congr 1
  funext y
  apply congrArg Matrix.charpoly
  simp only [Fintype.sum_sum_type, Sum.elim_inl, Sum.elim_inr, nodePrefixBackground]
  abel

/-- Adjoining one fixed original-support atom gives the actual child prefix. -/
def nodeExtendPrefix (P : π → planeLaw ι) (z : ∀ i, ↥(P i).law.weights.support)
    (L : planeLaw ι) (Y : ↥L.law.weights.support) : ∀ i, ↥((nodeCons L P) i).law.weights.support
  | none => Y
  | some j => z j

theorem nodePrefixBackground_extend (A : matrixModel ι) (P : π → planeLaw ι)
    (z : ∀ i, ↥(P i).law.weights.support) (L : planeLaw ι) (Y : ↥L.law.weights.support) :
    (nodePrefixBackground A (nodeCons L P) (nodeExtendPrefix P z L Y)).val =
      (nodePrefixBackground A P z).val - planeCentered L Y.val := by
  simp only [nodePrefixBackground, Fintype.sum_option, nodeCons, nodeExtendPrefix]
  abel

/-- Each polynomial mixed at the node equals the normalized restriction to the
original full-product event fixing both its prefix and its chosen child. -/
theorem nodeChild_condition (A : matrixModel ι) (P : π → planeLaw ι)
    (z : ∀ i, ↥(P i).law.weights.support) (L : planeLaw ι) (Y : ↥L.law.weights.support)
    (S : κ → planeLaw ι) :
    let T := nodeCons L P
    let u := nodeExtendPrefix P z L Y
    let m := (planeIndependentLaw T).weights (fun i => (u i).val)
    m⁻¹ • (∑ y ∈ nodePrefixEvent T S u, (planeIndependentLaw (Sum.elim T S)).weights y •
      ((∑ i, planeCentered ((Sum.elim T S) i) (y i)) - A.val).charpoly) =
      independentCharpoly S ((nodePrefixBackground A P z).val - planeCentered L Y.val) := by
  simpa only [nodePrefixBackground_extend] using
    (independentCharpoly_prefix_condition A (nodeCons L P) S (nodeExtendPrefix P z L Y)).2

/-- A simplex endpoint removes every other atom and recovers exactly the chosen child. -/
theorem nodeEndpoint (L : planeLaw ι) (S : κ → planeLaw ι) (A : matrixModel ι)
    (Y : ↥L.law.weights.support) :
    let q := Convexity.StdSimplex.single Y
    finiteLawSupport (planeReweight L q).law = {Y.val} ∧
    independentCharpoly (nodeCons (planeReweight L q) S) (reweightedBackground L q A).val =
      independentCharpoly S (A.val - planeCentered L Y.val) := by
  classical
  constructor
  · change finiteLawSupport (finiteLawReweight L.law (Convexity.StdSimplex.single Y)) = _
    rw [finiteLawReweight_single]
    simp [finiteLawSupport, Convexity.StdSimplex.single]
  · rw [← nodeMixture_eq_reweighted,finiteLawExpect_single]

/-- Two successive changes of law retain both old centerings in the grandchildren. -/
theorem nodeNestedMixture (A : matrixModel ι) (L K : planeLaw ι) (S : κ → planeLaw ι)
    (q : finiteLaw ↥L.law.weights.support) (r : finiteLaw ↥K.law.weights.support) :
    finiteLawExpect q (fun x => finiteLawExpect r (fun y =>
      independentCharpoly S (A.val - planeCentered L x.val - planeCentered K y.val))) =
    independentCharpoly (nodeCons (planeReweight L q) (nodeCons (planeReweight K r) S))
      (reweightedBackground L q (reweightedBackground K r A)).val := by
  rw [← nodeMixture_eq_reweighted]
  congr 1
  funext x
  let B : matrixModel ι := ⟨A.val - planeCentered L x.val, A.property.sub (planeCentered_hermitian L x.val)⟩
  have h := nodeMixture_eq_reweighted K S r B
  refine h.trans (congrArg (independentCharpoly (nodeCons (planeReweight K r) S)) ?_)
  change (A.val - planeCentered L x.val) + planeMean K - planeMean (planeReweight K r) =
    (A.val + planeMean K - planeMean (planeReweight K r)) - planeCentered L x.val
  abel

end
end AnisotropicBarriers
namespace AnisotropicBarriers
noncomputable section
open Matrix
open scoped BigOperators ComplexOrder

/-- Endpoint conditionings in all three plane dimensions. The two-dimensional
law has two distinct original atoms. Fixing each in succession removes the
other atom and gives the unshifted grandchildren with both original means. -/
theorem reweightNode_dimension_witness {κ : Type*} [Fintype κ]
    (A : matrixModel (Fin 2)) (S : κ → planeLaw (Fin 2)) (hS : ∀ j, planeCondition (S j)) :
    ∃ (L : Fin 3 → planeLaw (Fin 2)) (x : ∀ i, ↥(L i).law.weights.support)
      (y : ↥(L 2).law.weights.support),
      (∀ i, (planeReweight (L i) (Convexity.StdSimplex.single (x i))).dimension = i.val ∧
        planeCondition (L i) ∧
        ∃ p : Polynomial ℝ, p.Monic ∧ p.natDegree = 2 ∧ p.Splits ∧
          p.map Complex.ofRealHom = independentCharpoly
            (nodeCons (planeReweight (L i) (Convexity.StdSimplex.single (x i))) S)
            (reweightedBackground (L i) (Convexity.StdSimplex.single (x i)) A).val ∧
          p.map Complex.ofRealHom = independentCharpoly S (A.val - planeCentered (L i) (x i).val)) ∧
      y.val ∉ finiteLawSupport (planeReweight (L 2) (Convexity.StdSimplex.single (x 2))).law ∧
      (let q := Convexity.StdSimplex.single (x 2)
       let r := Convexity.StdSimplex.single y
       independentCharpoly (nodeCons (planeReweight (L 2) q) (nodeCons (planeReweight (L 2) r) S))
         (reweightedBackground (L 2) q (reweightedBackground (L 2) r A)).val =
       independentCharpoly S (A.val - planeCentered (L 2) (x 2).val - planeCentered (L 2) y.val)) := by
  classical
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
  let D0 := planeDirac O 0 (by decide) 0 h0
  let D1 := planeDirac O 1 (by decide) J h1
  obtain ⟨D2,Y,Z,hZ,hY,hne,hd,hC,_,_⟩ := planeVariance_zero_rankOne_witness
  let L : Fin 3 → planeLaw (Fin 2) := ![D0,D1,D2]
  have xd (i : Fin 3) : (L i).dimension = i.val := by
    fin_cases i
    · rfl
    · rfl
    · exact hd
  have hc (i : Fin 3) : planeCondition (L i) := by
    fin_cases i
    · exact fun h => (by omega : (0 : ℕ) ≠ 2) h |>.elim
    · exact fun h => (by omega : (1 : ℕ) ≠ 2) h |>.elim
    · exact hC
  have hD0 : O ∈ D0.law.weights.support := by
    simp [D0,planeDirac,Convexity.StdSimplex.single]
  have hD1 : O ∈ D1.law.weights.support := by
    simp [D1,planeDirac,Convexity.StdSimplex.single]
  let x : ∀ i, ↥(L i).law.weights.support := Fin.cases ⟨O,hD0⟩
    (Fin.cases ⟨O,hD1⟩ (Fin.cases ⟨Y,hY⟩ (fun i => Fin.elim0 i)))
  let y : ↥(L 2).law.weights.support := ⟨Z,hZ⟩
  refine ⟨L,x,y,?_,?_,?_⟩
  · intro i
    let q : finiteLaw ↥(L i).law.weights.support := Convexity.StdSimplex.single (x i)
    obtain ⟨p,hm,hdeg,hs,hp,_⟩ := independentCharpoly_realRoots
      (nodeCons (planeReweight (L i) q) S) (reweightedBackground (L i) q A) (fun a => by
        cases a with
        | none => exact planeCondition_reweight (L i) (hc i) q
        | some j => exact hS j)
    exact ⟨xd i,hc i,p,hm,by simpa using hdeg,hs,hp, hp.trans (nodeEndpoint (L i) S A (x i)).2⟩
  · rw [(nodeEndpoint (L 2) S A (x 2)).1,Finset.mem_singleton]
    exact hne.symm
  · simpa only [finiteLawExpect_single] using
      (nodeNestedMixture A (L 2) (L 2) S
        (Convexity.StdSimplex.single (x 2)) (Convexity.StdSimplex.single y)).symm

end
end AnisotropicBarriers
