import MatrixDiscrepancyHyperbolicityAndPolarizationInterface
import MatrixDiscrepancyRealRootedDerivativePerturbationAndMultiplicities
import Mathlib.RingTheory.MvPolynomial.EulerIdentity

open Polynomial

namespace AnisotropicBarriers

/-- Apply the same directional derivative perturbation n times on one line. -/
noncomputable def iterateDerivativePerturbation (c : ℝ) : ℕ → ℝ[X] → ℝ[X]
  | 0, p => p
  | n+1, p => derivativePerturbation (iterateDerivativePerturbation c n p) c

/-- A split real polynomial has no root of multiplicity exceeding its degree. -/
theorem rootMultiplicity_le_degree_of_splits (p : ℝ[X]) (hs : p.Splits) (x : ℝ) :
    p.rootMultiplicity x ≤ p.natDegree := by
  classical
  rw [hs.natDegree_eq_card_roots, ← Polynomial.count_roots]
  exact Multiset.count_le_card x p.roots

/-- Each nonzero perturbation removes one layer of existing multiplicity;
new roots are simple, so the maximum multiplicity after n steps is bounded
by max(1, degree−n). -/
theorem iterateDerivativePerturbation_bound {p : ℝ[X]} (hp : p.Monic)
    (hd : 0 < p.natDegree) (hs : p.Splits) {c : ℝ} (hc : c ≠ 0) (n : ℕ) :
    (iterateDerivativePerturbation c n p).Monic ∧
    (iterateDerivativePerturbation c n p).Splits ∧
    (iterateDerivativePerturbation c n p).natDegree = p.natDegree ∧
    ∀ x : ℝ, (iterateDerivativePerturbation c n p).rootMultiplicity x ≤
      max 1 (p.natDegree - n) := by
  induction n with
  | zero =>
    refine ⟨hp, hs, rfl, ?_⟩
    intro x
    exact (rootMultiplicity_le_degree_of_splits p hs x).trans (Nat.le_max_right ..)
  | succ n ih =>
    obtain ⟨hm, hs', hdeg, hbound⟩ := ih
    have hpos : 0 < (iterateDerivativePerturbation c n p).natDegree := by omega
    have hstep := rootDerivativePerturbation hm hpos hs' hc
    refine ⟨hstep.1, hstep.2.1, hstep.2.2.1.trans hdeg, ?_⟩
    intro x
    change (derivativePerturbation (iterateDerivativePerturbation c n p) c).rootMultiplicity x ≤ _
    by_cases hx : (iterateDerivativePerturbation c n p).IsRoot x
    · rw [hstep.2.2.2.1 x hx]
      have hb := hbound x
      omega
    · by_cases hy : (derivativePerturbation (iterateDerivativePerturbation c n p) c).IsRoot x
      · rw [hstep.2.2.2.2 x hx hy]
        exact Nat.le_max_left ..
      · rw [Polynomial.rootMultiplicity_eq_zero hy]
        omega

/-- Degree-many iterations make every root simple while preserving degree and
real-rootedness. -/
theorem iterateDerivativePerturbation_simple {p : ℝ[X]} (hp : p.Monic)
    (hd : 0 < p.natDegree) (hs : p.Splits) {c : ℝ} (hc : c ≠ 0) :
    let q := iterateDerivativePerturbation c p.natDegree p
    q.Monic ∧ q.Splits ∧ q.natDegree = p.natDegree ∧
      ∀ x : ℝ, q.IsRoot x → q.rootMultiplicity x = 1 := by
  have h := iterateDerivativePerturbation_bound hp hd hs hc p.natDegree
  refine ⟨h.1, h.2.1, h.2.2.1, ?_⟩
  intro x hx
  have hm := h.2.2.2 x
  have hp' := (Polynomial.rootMultiplicity_pos h.1.ne_zero).mpr hx
  simp only [Nat.sub_self, max_eq_left (by omega : 0 ≤ 1)] at hm
  omega

/-- A subsequent perturbation, including the zero perturbation, cannot
reintroduce a repeated root. -/
theorem derivativePerturbation_preserves_simple {p : ℝ[X]} (hp : p.Monic)
    (hd : 0 < p.natDegree) (hs : p.Splits)
    (hSimple : ∀ x : ℝ, p.IsRoot x → p.rootMultiplicity x = 1) (c : ℝ) :
    (derivativePerturbation p c).Monic ∧ (derivativePerturbation p c).Splits ∧
    (derivativePerturbation p c).natDegree = p.natDegree ∧
    ∀ x : ℝ, (derivativePerturbation p c).IsRoot x →
      (derivativePerturbation p c).rootMultiplicity x = 1 := by
  by_cases hc : c = 0
  · subst c
    simp only [derivativePerturbation, Polynomial.C_0, zero_mul, add_zero]
    exact ⟨hp, hs, trivial, hSimple⟩
  · have h := rootDerivativePerturbation hp hd hs hc
    refine ⟨h.1, h.2.1, h.2.2.1, ?_⟩
    intro x hx
    by_cases hxp : p.IsRoot x
    · have hz := h.2.2.2.1 x hxp
      rw [hSimple x hxp] at hz
      have hpos := (Polynomial.rootMultiplicity_pos h.1.ne_zero).mpr hx
      omega
    · exact h.2.2.2.2 x hxp hx

/-- Directional differentiation along the line equals ordinary differentiation
of its coordinate polynomial. -/
theorem coordinateLine_directional {ι : Type*} [Fintype ι]
    (A E : Matrix ι ι ℂ) (p : CoordinatePolynomial ι) :
    coordinateLine A E (directional E p) = (coordinateLine A E p).derivative := by
  induction p using MvPolynomial.induction_on with
  | C a => simp [directional_C, coordinateLine]
  | add p q hp hq => simp only [directional_add, map_add, Polynomial.derivative_add, hp, hq]
  | mul_X p ij hp =>
    rw [directional_mul, directional_X, map_add, map_mul, map_mul,
      map_mul, Polynomial.derivative_mul, hp]
    simp [coordinateLine]

end AnisotropicBarriers


open Polynomial Filter
open scoped Topology ComplexConjugate
noncomputable section
namespace AnisotropicBarriers
variable {ι : Type*}

private theorem nuProd {α : Type*} (s : Finset α) (f : α → ℂ[X]) (d : α → ℕ)
    (hf : ∀ i ∈ s, (f i).natDegree ≤ d i) :
    (∏ i ∈ s, f i).natDegree ≤ ∑ i ∈ s, d i ∧
    (∏ i ∈ s, f i).coeff (∑ i ∈ s, d i) = ∏ i ∈ s, (f i).coeff (d i) := by
  classical
  induction s using Finset.induction_on with
  | empty => simp
  | insert i s hi ih =>
    obtain ⟨ha,hb⟩ := ih (fun j hj ↦ hf _ (Finset.mem_insert_of_mem hj))
    have hc := hf i (Finset.mem_insert_self ..)
    simp only [Finset.prod_insert hi, Finset.sum_insert hi]
    exact ⟨Polynomial.natDegree_mul_le.trans (Nat.add_le_add hc ha),
      (Polynomial.coeff_mul_add_eq_of_natDegree_le hc ha).trans (by rw [hb])⟩

/-- The top coefficient of an affine line through any base point is the homogeneous form
evaluated at its direction.  Vanishing direction entries are allowed. -/
theorem homogeneousCoordinateLineTop (p : CoordinatePolynomial ι) (d : ℕ) (hp : p.IsHomogeneous d)
    (A E : Matrix ι ι ℂ) :
    (coordinateLine A E p).natDegree ≤ d ∧
    (coordinateLine A E p).coeff d = coordinateEval E p := by
  classical
  induction hp using MvPolynomial.IsWeightedHomogeneous.induction_on with
  | zero => simp
  | add p q hp hq ip iq =>
    exact ⟨by simpa using (Polynomial.natDegree_add_le ..).trans (max_le ip.1 iq.1),
      by simp [ip.2, iq.2]⟩
  | monomial v a hv =>
    let f (i : ι × ι) : ℂ[X] := C (A i.1 i.2) + C (E i.1 i.2) * X
    have hf (i) : (f i).natDegree ≤ 1 := (Polynomial.natDegree_add_le ..).trans
      (max_le (by simp) ((Polynomial.natDegree_C_mul_le _ _).trans (le_of_eq Polynomial.natDegree_X)))
    have hf1 (i) : (f i).coeff 1 = E i.1 i.2 := by simp [f]
    have hd : ∑ i ∈ v.support, v i = d := by
      simpa [Finsupp.weight_apply, Finsupp.sum] using hv
    obtain ⟨hn,hc⟩ := nuProd v.support (fun i ↦ f i ^ v i) v
      (fun i _ ↦ (Polynomial.natDegree_pow_le ..).trans (by simpa using Nat.mul_le_mul_left (v i) (hf i)))
    rw [hd] at hn hc
    have hpc (i) : (f i ^ v i).coeff (v i) = (E i.1 i.2) ^ v i := by
      simpa [hf1] using (Polynomial.coeff_pow_of_natDegree_le (m := v i) (hf i))
    simp only [coordinateLine, MvPolynomial.eval₂Hom_monomial, coordinateEval,
      MvPolynomial.eval_monomial, Finsupp.prod]
    change (C a * ∏ i ∈ v.support, f i ^ v i).natDegree ≤ d ∧
      (C a * ∏ i ∈ v.support, f i ^ v i).coeff d = _
    exact ⟨(Polynomial.natDegree_C_mul_le _ _).trans hn,
      by rw [Polynomial.coeff_C_mul, hc]; simp_rw [hpc]⟩

variable [Fintype ι]

theorem nuijLineDegree (h : coneModel ι) (A : matrixModel ι) :
    (realCoordinateLine h.polynomial A h.direction).natDegree = h.degree ∧
    (realCoordinateLine h.polynomial A h.direction).leadingCoeff =
      (coordinateEval h.direction.val h.polynomial).re := by
  have hc := homogeneousCoordinateLineTop _ _ h.homogeneous A.val h.direction.val
  have hr : (realCoordinateLine h.polynomial A h.direction).coeff h.degree =
      (coordinateEval h.direction.val h.polynomial).re := by rw [realCoordinateLine_coeff, hc.2]
  have hd : (realCoordinateLine h.polynomial A h.direction).natDegree = h.degree := by
    apply Polynomial.natDegree_eq_of_le_of_coeff_ne_zero _ (hr.trans_ne h.direction_positive.ne')
    rw [← Polynomial.natDegree_map (p := realCoordinateLine h.polynomial A h.direction)
      (f := Complex.ofRealHom),
      realCoordinateLine_complexification _ h.realRestriction]
    exact hc.1
  exact ⟨hd, by rwa [Polynomial.leadingCoeff, hd]⟩

private abbrev NuKey (ι : Type*) := (ι × ι) × Bool
private def nuValue (k : NuKey ι) (A : matrixModel ι) : ℝ :=
  if k.2 then (A.val k.1.1 k.1.2).im else (A.val k.1.1 k.1.2).re

private def nuCoord (k : NuKey ι) : CoordinatePolynomial ι :=
  if k.2 then MvPolynomial.C (-Complex.I / 2) * (MvPolynomial.X k.1 - MvPolynomial.X k.1.swap)
  else MvPolynomial.C (1 / 2 : ℂ) * (MvPolynomial.X k.1 + MvPolynomial.X k.1.swap)

omit [Fintype ι] in
private theorem nuCoord_hom (k : NuKey ι) : (nuCoord k).IsHomogeneous 1 := by
  cases k with | mk ij b =>
    cases b
    · exact ((MvPolynomial.isHomogeneous_X ℂ ij).add (MvPolynomial.isHomogeneous_X ℂ ij.swap)).C_mul _
    · exact ((MvPolynomial.isHomogeneous_X ℂ ij).sub (MvPolynomial.isHomogeneous_X ℂ ij.swap)).C_mul _

omit [Fintype ι] in
private theorem nuCoord_eval (k : NuKey ι) (A : matrixModel ι) :
    coordinateEval A.val (nuCoord k) = (nuValue k A : ℂ) := by
  obtain ⟨⟨i,j⟩,b⟩ := k
  have ha : A.val j i = conj (A.val i j) := (A.property.apply j i).symm
  cases b <;> simp [nuCoord, nuValue, coordinateEval, ha] <;> apply Complex.ext <;>
    simp [Complex.mul_re, Complex.mul_im, Complex.normSq_ofNat] <;> ring

omit [Fintype ι] in
private theorem nuValue_ext (A E : matrixModel ι) (r : ℝ)
    (hb : ∀ k, nuValue k A = r * nuValue k E) : A.val = (r : ℂ) • E.val := by
  ext i j
  apply Complex.ext
  · simpa [nuValue, Complex.mul_re] using hb ((i,j),false)
  · simpa [nuValue, Complex.mul_im] using hb ((i,j),true)

private def NuAdmiss (E : matrixModel ι) (l : CoordinatePolynomial ι) : Prop :=
  l.IsHomogeneous 1 ∧ RealOnHermitian l ∧ coordinateEval E.val l = 0

private theorem nuSeparating (E : matrixModel ι) :
    ∃ ls : List (CoordinatePolynomial ι), (∀ l ∈ ls, NuAdmiss E l) ∧
      ∀ A : matrixModel ι, (¬ ∃ r : ℝ, A.val = (r : ℂ) • E.val) →
        ∃ l ∈ ls, (coordinateEval A.val l).re ≠ 0 := by
  classical
  let K := (Finset.univ : Finset (NuKey ι)).toList
  have hmem (k : NuKey ι) : k ∈ K := by simp [K]
  by_cases he : ∃ j, nuValue j E ≠ 0
  · obtain ⟨j,hj⟩ := he
    let L (k : NuKey ι) : CoordinatePolynomial ι :=
      MvPolynomial.C (nuValue j E : ℂ) * nuCoord k - MvPolynomial.C (nuValue k E : ℂ) * nuCoord j
    have hval k (A : matrixModel ι) : coordinateEval A.val (L k) =
        ((nuValue j E * nuValue k A - nuValue k E * nuValue j A : ℝ) : ℂ) := by
      have hC (r : ℂ) : coordinateEval A.val (MvPolynomial.C r) = r := by simp [coordinateEval]
      simp only [L, map_sub, map_mul, hC, nuCoord_eval, Complex.ofReal_sub, Complex.ofReal_mul]
    refine ⟨K.map L, ?_, ?_⟩
    · intro l hl
      obtain ⟨k,hk,rfl⟩ := List.mem_map.mp hl
      exact ⟨((nuCoord_hom k).C_mul _).sub ((nuCoord_hom j).C_mul _),
        fun A ↦ by rw [hval]; simp, by rw [hval, mul_comm]; simp⟩
    · intro A hA
      by_contra! hn
      apply hA
      refine ⟨nuValue j A / nuValue j E, nuValue_ext A E _ (fun k ↦ ?_)⟩
      have hh := hn (L k) (List.mem_map.mpr ⟨k,hmem k,rfl⟩)
      rw [hval, Complex.ofReal_re, sub_eq_zero] at hh
      field_simp [hj]
      linear_combination hh
  · push Not at he
    refine ⟨K.map nuCoord, ?_, ?_⟩
    · intro l hl
      obtain ⟨k,hk,rfl⟩ := List.mem_map.mp hl
      exact ⟨nuCoord_hom k, fun A ↦ by rw [nuCoord_eval]; simp, by rw [nuCoord_eval, he]; simp⟩
    · intro A hA
      by_contra! hn
      apply hA
      refine ⟨0,nuValue_ext A E _ (fun k ↦ ?_)⟩
      simpa [nuCoord_eval] using hn (nuCoord k) (List.mem_map.mpr ⟨k,hmem k,rfl⟩)


private def nuStep (E : matrixModel ι) (s : ℝ) (l p : CoordinatePolynomial ι) :
    CoordinatePolynomial ι := p + MvPolynomial.C (s : ℂ) * (l * directional E.val p)

private theorem nuStep_hom {E : matrixModel ι} {s : ℝ} {l p : CoordinatePolynomial ι}
    {d : ℕ} (hd : 0 < d) (hp : p.IsHomogeneous d) (hl : NuAdmiss E l) :
    (nuStep E s l p).IsHomogeneous d := by
  have hh : (directional E.val p).IsHomogeneous (d - 1) := by
    unfold directional
    apply MvPolynomial.IsHomogeneous.sum
    intro ij _
    exact hp.pderiv.C_mul _
  apply hp.add
  simpa only [show 1 + (d-1) = d by omega] using (hl.1.mul hh).C_mul (s : ℂ)

private theorem nuStep_real {E : matrixModel ι} {s : ℝ} {l p : CoordinatePolynomial ι}
    (hp : RealOnHermitian p) (hl : NuAdmiss E l) : RealOnHermitian (nuStep E s l p) := by
  intro A
  have hC (r : ℂ) : coordinateEval A.val (MvPolynomial.C r) = r := by simp [coordinateEval]
  simp only [nuStep, map_add, map_mul, hC, star_add, star_mul', hp A,
    hl.2.1 A, directional_real_of_hermitian A E p hp, Complex.star_def, Complex.conj_ofReal]

private theorem nuStep_value {E : matrixModel ι} {s : ℝ} {l p : CoordinatePolynomial ι}
    (hl : NuAdmiss E l) : coordinateEval E.val (nuStep E s l p) = coordinateEval E.val p := by
  simp [nuStep, hl.2.2]

private theorem nuStep_line {E : matrixModel ι} {s : ℝ} {l p : CoordinatePolynomial ι}
    (hp : RealOnHermitian p) (hl : NuAdmiss E l) (A : matrixModel ι) :
    realCoordinateLine (nuStep E s l p) A E = derivativePerturbation (realCoordinateLine p A E)
      (s * (coordinateEval A.val l).re) := by
  have hh := homogeneousCoordinateLineTop l 1 hl.1 A.val E.val
  have hc : coordinateLine A.val E.val l = C (coordinateEval A.val l) := by
    simpa only [hh.2, hl.2.2, Polynomial.C_0, zero_mul, zero_add, coordinateLine_coeff_zero]
      using Polynomial.eq_X_add_C_of_natDegree_le_one hh.1
  have hR := Complex.conj_eq_iff_re.mp (hl.2.1 A)
  apply Polynomial.map_injective Complex.ofRealHom Complex.ofReal_injective
  rw [realCoordinateLine_complexification _ (nuStep_real hp hl)]
  simp only [nuStep, map_add, map_mul, hc, coordinateLine_directional, derivativePerturbation,
    Polynomial.map_add, Polynomial.map_mul, Polynomial.map_C, ← Polynomial.derivative_map,
    realCoordinateLine_complexification _ hp]
  have hC (r : ℂ) : coordinateLine A.val E.val (MvPolynomial.C r) = C r := by simp [coordinateLine]
  rw [hC]
  simp only [Complex.ofRealHom_eq_coe, hR, mul_assoc]

private abbrev nuPolyWord (E : matrixModel ι) (s : ℝ) (w : List (CoordinatePolynomial ι))
    (p : CoordinatePolynomial ι) := w.foldr (nuStep E s) p

private abbrev nuScalarWord {α : Type*} (v : α → ℝ) (w : List α) (p : ℝ[X]) :=
  w.foldr (fun l q ↦ derivativePerturbation q (v l)) p

private theorem nuWord_valid (E : matrixModel ι) (s : ℝ) (w : List (CoordinatePolynomial ι))
    (p : CoordinatePolynomial ι) {d : ℕ} (hd : 0 < d) (hp : p.IsHomogeneous d)
    (hr : RealOnHermitian p) (hw : ∀ l ∈ w, NuAdmiss E l) :
    let q := nuPolyWord E s w p
    q.IsHomogeneous d ∧ RealOnHermitian q ∧ coordinateEval E.val q = coordinateEval E.val p ∧
    ∀ A : matrixModel ι, realCoordinateLine q A E =
      nuScalarWord (fun l ↦ s * (coordinateEval A.val l).re) w (realCoordinateLine p A E) := by
  induction w with
  | nil => exact ⟨hp, hr, rfl, fun _ ↦ rfl⟩
  | cons l w ih =>
    have hl := hw l List.mem_cons_self
    obtain ⟨ihH,ihR,ihE,ihL⟩ := ih (fun x hx ↦ hw x (List.mem_cons_of_mem l hx))
    refine ⟨nuStep_hom hd ihH hl, nuStep_real ihR hl, (nuStep_value hl).trans ihE, ?_⟩
    intro A
    exact (nuStep_line ihR hl A).trans (by rw [ihL]; rfl)

private def nuBlocks {α : Type*} (d : ℕ) (ls : List α) : List α := ls.flatMap (List.replicate d)

private theorem nuBlocks_mem {α : Type*} {d : ℕ} {ls : List α} {l : α}
    (hl : l ∈ nuBlocks d ls) : l ∈ ls := by
  obtain ⟨x,hx,hr⟩ := List.mem_flatMap.mp hl
  simpa [(List.mem_replicate.mp hr).2] using hx

private theorem nuScalar_replicate {α : Type*} (v : α → ℝ) (x : α) (n : ℕ) (p : ℝ[X]) :
    nuScalarWord v (List.replicate n x) p = iterateDerivativePerturbation (v x) n p := by
  induction n with
  | zero => rfl
  | succ n ih => simp only [List.replicate_succ, nuScalarWord, List.foldr_cons,
      iterateDerivativePerturbation] at *; rw [ih]

private theorem nuIterZero (n : ℕ) (p : ℝ[X]) : iterateDerivativePerturbation 0 n p = p := by
  induction n with
  | zero => rfl
  | succ n ih => simp [iterateDerivativePerturbation, ih, derivativePerturbation]

private theorem nuScalar_monic {α : Type*} (v : α → ℝ) (ls : List α) (p : ℝ[X]) (d : ℕ)
    (hp : p.Monic) (hs : p.Splits) (hd : 0 < d) (hdeg : p.natDegree = d) :
    let q := nuScalarWord v (nuBlocks d ls) p
    q.Monic ∧ q.Splits ∧ q.natDegree = d ∧
    ((∃ l ∈ ls, v l ≠ 0) → ∀ t, q.IsRoot t → q.rootMultiplicity t = 1) := by
  induction ls with
  | nil => exact ⟨hp,hs,hdeg,by simp⟩
  | cons l ls ih =>
    let Q := nuScalarWord v (nuBlocks d ls) p
    obtain ⟨hm',hs',hd',hh⟩ := ih
    change Q.Monic at hm'
    change Q.Splits at hs'
    change Q.natDegree = d at hd'
    have hword : nuScalarWord v (nuBlocks d (l::ls)) p = iterateDerivativePerturbation (v l) d Q := by
      simp only [nuBlocks, List.flatMap_cons, nuScalarWord, List.foldr_append]
      exact nuScalar_replicate v l d Q
    dsimp only
    rw [hword]
    by_cases hv : v l = 0
    · rw [hv, nuIterZero]
      refine ⟨hm',hs',hd',fun hw ↦ hh ?_⟩
      obtain ⟨j,hj,hjv⟩ := hw
      exact ⟨j,(List.mem_cons.mp hj).resolve_left (fun heq ↦ hjv (heq ▸ hv)),hjv⟩
    · have ht := iterateDerivativePerturbation_simple hm' (by omega) hs' hv
      rw [hd'] at ht
      exact ⟨ht.1, ht.2.1, ht.2.2.1, fun _ ↦ ht.2.2.2⟩

private theorem nuScalar_scale {α : Type*} (v : α → ℝ) (w : List α) (a : ℝ) (p : ℝ[X]) :
    nuScalarWord v w (C a * p) = C a * nuScalarWord v w p := by
  induction w with
  | nil => rfl
  | cons l w ih =>
    change derivativePerturbation (nuScalarWord v w (C a * p)) (v l) =
      C a * derivativePerturbation (nuScalarWord v w p) (v l)
    rw [ih]
    simp only [derivativePerturbation, Polynomial.derivative_C_mul, mul_add]
    ring

private theorem nuScalar_result {α : Type*} (v : α → ℝ) (ls : List α) (p : ℝ[X]) (d : ℕ)
    (hs : p.Splits) (hd : 0 < d) (hdeg : p.natDegree = d) :
    let q := nuScalarWord v (nuBlocks d ls) p
    q.Splits ∧ ((∃ l ∈ ls, v l ≠ 0) → ∀ t, q.IsRoot t → q.rootMultiplicity t = 1) := by
  let a := p.leadingCoeff
  have hn : p ≠ 0 := by intro he; simp [he] at hdeg; omega
  have ha : a ≠ 0 := Polynomial.leadingCoeff_ne_zero.mpr hn
  let P := C a⁻¹ * p
  have hP : P.Monic := Polynomial.monic_C_mul_of_mul_leadingCoeff_eq_one (inv_mul_cancel₀ ha)
  have hps : P.Splits := hs.C_mul _
  have dP : P.natDegree = d := (Polynomial.natDegree_C_mul (inv_ne_zero ha)).trans hdeg
  let Q := nuScalarWord v (nuBlocks d ls) P
  obtain ⟨hM, hS, _, hsimple⟩ := nuScalar_monic v ls P d hP hps hd dP
  change Q.Monic at hM
  change Q.Splits at hS
  have hrep : C a * P = p := by simp [P, ← mul_assoc, ← Polynomial.C_mul, ha]
  have hrep' : nuScalarWord v (nuBlocks d ls) p = C a * Q := by
    conv_lhs => rw [← hrep]
    exact nuScalar_scale .. 
  dsimp only
  rw [hrep']
  refine ⟨hS.C_mul _, fun hw t ht ↦ ?_⟩
  rw [Polynomial.rootMultiplicity_mul (mul_ne_zero (C_ne_zero.mpr ha) hM.ne_zero),
    Polynomial.rootMultiplicity_C, zero_add]
  apply hsimple hw t
  change (C a * Q).eval t = 0 at ht
  simpa [ha] using ht

private theorem nuStep_cont (E : matrixModel ι) (l : CoordinatePolynomial ι)
    (P : ℝ → CoordinatePolynomial ι) (hP : ∀ m, Continuous (fun s ↦ (P s).coeff m)) (m) :
    Continuous (fun s ↦ (nuStep E s l (P s)).coeff m) := by
  classical
  have hD (k) : Continuous (fun s ↦ (directional E.val (P s)).coeff k) := by
    simp only [directional, MvPolynomial.coeff_sum, MvPolynomial.coeff_C_mul, MvPolynomial.coeff_pderiv]
    apply continuous_finsetSum
    intro i _
    exact continuous_const.mul ((hP _).mul continuous_const)
  simp only [nuStep, AddMonoidAlgebra.coeff_add, Finsupp.add_apply, MvPolynomial.coeff_C_mul]
  simp only [MvPolynomial.coeff_mul]
  apply (hP m).add
  apply Complex.continuous_ofReal.mul
  apply continuous_finsetSum
  intro i _
  exact continuous_const.mul (hD i.2)

private theorem nuWord_cont (E : matrixModel ι) (w : List (CoordinatePolynomial ι))
    (p : CoordinatePolynomial ι) : ∀ m, Continuous (fun s ↦ (nuPolyWord E s w p).coeff m) := by
  induction w with
  | nil => intro m; change Continuous (fun _ : ℝ ↦ p.coeff m); exact continuous_const
  | cons l w ih => exact fun m ↦ nuStep_cont E l (fun s ↦ nuPolyWord E s w p) ih m

private theorem nuWord_zero (E : matrixModel ι) (w : List (CoordinatePolynomial ι))
    (p : CoordinatePolynomial ι) : nuPolyWord E 0 w p = p := by
  induction w with
  | nil => rfl
  | cons l w ih => simpa [nuPolyWord, nuStep] using ih

/-- Nuij's coefficientwise strict hyperbolic approximation with fixed degree,
fixed direction and fixed positive normalization. -/
theorem nuij (h : coneModel ι) :
    ∃ H : ℝ → coneModel ι, (H 0).polynomial = h.polynomial ∧
      (∀ s, (H s).degree = h.degree ∧ (H s).direction = h.direction ∧
        coordinateEval h.direction.val (H s).polynomial = coordinateEval h.direction.val h.polynomial) ∧
      (∀ m, Tendsto (fun s ↦ ((H s).polynomial).coeff m) (𝓝 (0 : ℝ)) (𝓝 (h.polynomial.coeff m))) ∧
      (∀ s ≠ 0, ∀ A : matrixModel ι, (¬ ∃ r : ℝ, A.val = (r : ℂ) • h.direction.val) →
        ∀ t : ℝ, (realCoordinateLine (H s).polynomial A h.direction).IsRoot t →
          (realCoordinateLine (H s).polynomial A h.direction).rootMultiplicity t = 1) := by
  classical
  by_cases hd0 : h.degree = 0
  · refine ⟨fun _ ↦ h, rfl, fun _ ↦ ⟨rfl,rfl,rfl⟩, fun _ ↦ tendsto_const_nhds, ?_⟩
    intro s hs A hA t ht
    have htop := nuijLineDegree h A
    let P := realCoordinateLine h.polynomial A h.direction
    have hd : P.natDegree = 0 := htop.1.trans hd0
    have hC : P = C P.leadingCoeff := by
      rw [Polynomial.leadingCoeff, hd]
      exact Polynomial.eq_C_of_natDegree_le_zero hd.le
    change P.eval t = 0 at ht
    rw [hC, Polynomial.eval_C] at ht
    exact ((htop.2.trans_ne h.direction_positive.ne') ht).elim
  have hd : 0 < h.degree := Nat.pos_of_ne_zero hd0
  obtain ⟨ls,hgood,hsep⟩ := nuSeparating h.direction
  let w := nuBlocks h.degree ls
  let P := fun s ↦ nuPolyWord h.direction s w h.polynomial
  have hv (s : ℝ) := nuWord_valid h.direction s w h.polynomial hd h.homogeneous h.realRestriction
    (fun l hl ↦ hgood l (nuBlocks_mem hl))
  have hscalar (s : ℝ) (A : matrixModel ι) := nuScalar_result
    (fun l ↦ s * (coordinateEval A.val l).re) ls
    (realCoordinateLine h.polynomial A h.direction) h.degree (h.line_splits A) hd (nuijLineDegree h A).1
  let H : ℝ → coneModel ι := fun s ↦ {
    polynomial := P s
    degree := h.degree
    direction := h.direction
    realRestriction := (hv s).2.1
    homogeneous := (hv s).1
    direction_positive := by rw [(hv s).2.2.1]; exact h.direction_positive
    line_splits := fun A ↦ ((hv s).2.2.2 A) ▸ (hscalar s A).1 }
  have h0 : P 0 = h.polynomial := nuWord_zero .. 
  refine ⟨H, h0, fun s ↦ ⟨rfl,rfl,(hv s).2.2.1⟩, ?_, ?_⟩
  · intro m
    simpa only [h0] using (show Continuous (fun s ↦ (P s).coeff m) from nuWord_cont ..).tendsto 0
  · intro s hs A hA t ht
    obtain ⟨l,hl,hn⟩ := hsep A hA
    change (realCoordinateLine (P s) A h.direction).IsRoot t at ht
    change (realCoordinateLine (P s) A h.direction).rootMultiplicity t = 1
    have heq := (hv s).2.2.2 A
    change realCoordinateLine (P s) A h.direction = _ at heq
    rw [heq] at ht ⊢
    exact (hscalar s A).2 ⟨l,hl,mul_ne_zero hs hn⟩ t ht

#print axioms nuij


open Polynomial in
/-- An off-axis Hermitian base point whose unperturbed line has a double zero.
Every root of the normalized parameter-one approximant is simple. -/
private theorem nuijRepeatedZeroWitness : ∃ (h k : coneModel (Fin 2)) (A : matrixModel (Fin 2)),
    (¬ ∃ r : ℝ, A.val = (r : ℂ) • h.direction.val) ∧
    realCoordinateLine h.polynomial A h.direction = (X : ℝ[X]) ^ 2 ∧
    k.degree = 2 ∧ k.direction = h.direction ∧
    coordinateEval h.direction.val k.polynomial = coordinateEval h.direction.val h.polynomial ∧
    (∀ t, (realCoordinateLine k.polynomial A k.direction).IsRoot t →
      (realCoordinateLine k.polynomial A k.direction).rootMultiplicity t = 1) := by
  classical
  let h := diagonalDeterminantCone (ι := Fin 2)
  let A : matrixModel (Fin 2) := ⟨!![0,1;1,0], by
    change Matrix.conjTranspose (!![0,1;1,0] : Matrix (Fin 2) (Fin 2) ℂ) = _
    ext i j
    fin_cases i <;> fin_cases j <;> norm_num [Matrix.conjTranspose_apply]⟩
  have hoff : ¬∃ r : ℝ, A.val = (r : ℂ) • h.direction.val := by
    rintro ⟨r,he⟩
    have hh := congrArg (fun B : Matrix (Fin 2) (Fin 2) ℂ ↦ B 0 1) he
    simp [A,h,diagonalDeterminantCone,determinantDirection,Matrix.one_apply] at hh
  have hline : realCoordinateLine h.polynomial A h.direction = (X : ℝ[X]) ^ 2 := by
    change realCoordinateLine diagonalCoordinateDeterminant A determinantDirection = _
    rw [realCoordinateLine_diagonal]
    simp [A, Fin.prod_univ_two, pow_two]
  obtain ⟨H,_,hnorm,_,hs⟩ := nuij h
  refine ⟨h,H 1,A,hoff,hline,?_,(hnorm 1).2.1,(hnorm 1).2.2,?_⟩
  · simpa [h,diagonalDeterminantCone] using (hnorm 1).1
  · rw [(hnorm 1).2.1]
    exact hs 1 one_ne_zero A hoff

end AnisotropicBarriers
