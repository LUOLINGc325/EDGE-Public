import MatrixDiscrepancyBigradedExteriorFormInterface
import MatrixDiscrepancyPerfectExteriorCoefficientPairing
import Mathlib.LinearAlgebra.Quotient.Bilinear

open scoped BigOperators

namespace AnisotropicBarriers

noncomputable section

/-- Multiplication on the left by the actual exterior form Θ, restricted to
one genuine bidegree. -/
def thetaWedge (d p q : ℕ) (Θ : FormAlgebra d) : forms d p q →ₗ[ℂ] FormAlgebra d where
  toFun x := Θ * x.val
  map_add' x y := by simp [mul_add]
  map_smul' c x := by simp [mul_smul_comm]

/-- The homogeneous annihilator is the kernel of exterior multiplication by Θ. -/
def thetaAnnihilator (d p q : ℕ) (Θ : FormAlgebra d) : Submodule ℂ (forms d p q) :=
  (thetaWedge d p q Θ).ker

/-- The actual Li quotient in bidegree (p,q), retaining the original exterior algebra. -/
abbrev quotientHR (d p q : ℕ) (Θ : FormAlgebra d) :=
  (forms d p q) ⧸ thetaAnnihilator d p q Θ

@[simp] theorem thetaAnnihilator_mem (d p q : ℕ) (Θ : FormAlgebra d) (x : forms d p q) :
    x ∈ thetaAnnihilator d p q Θ ↔ Θ * x.val = 0 := Iff.rfl

/-- Right exterior multiplication by a homogeneous form. -/
def formWedgeRight {d p q r s : ℕ} (ω : forms d r s) :
    forms d p q →ₗ[ℂ] forms d (p + r) (q + s) where
  toFun x := ⟨x.val * ω.val, wedge_mem_forms x.property ω.property⟩
  map_add' x y := by apply Subtype.ext; simp [add_mul]
  map_smul' c x := by apply Subtype.ext; simp [smul_mul_assoc]

/-- Wedge multiplication descends to the quotient without adding assumptions
on the representative or replacing Θ by a hypothesis. -/
def quotientWedgeRight {d p q r s : ℕ} (Θ : FormAlgebra d) (ω : forms d r s) :
    quotientHR d p q Θ →ₗ[ℂ] quotientHR d (p + r) (q + s) Θ :=
  (thetaAnnihilator d p q Θ).mapQ (thetaAnnihilator d (p + r) (q + s) Θ)
    (formWedgeRight ω) (by
      intro x hx
      change Θ * (x.val * ω.val) = 0
      rw [← mul_assoc, (thetaAnnihilator_mem d p q Θ x).mp hx, zero_mul])

@[simp] theorem quotientWedgeRight_mk {d p q r s : ℕ} (Θ : FormAlgebra d)
    (ω : forms d r s) (x : forms d p q) :
    quotientWedgeRight Θ ω (Submodule.Quotient.mk x) =
      Submodule.Quotient.mk (formWedgeRight ω x) := rfl



theorem thetaAnnihilator_iff_topTests {d p q a b : ℕ}
    (Θ : FormAlgebra d) (hΘ : Θ ∈ forms d a b) (x : forms d p q) :
    x ∈ thetaAnnihilator d p q Θ ↔
      ∀ y ∈ forms d (d - (a + p)) (d - (b + q)),
        formTopCoefficient d ((Θ * x.val) * y) = 0 := by
  rw [thetaAnnihilator_mem]
  constructor
  · intro h y hy; simp [h]
  · exact formDual_left (wedge_mem_forms hΘ x.property)



theorem thetaAnnihilator_iff_formDualTests {d p q : ℕ} (hd : 0 < d)
    (Θ : FormAlgebra d) (x : forms d p q)
    (hdegree : Θ * x.val ∈ forms d d (d - 1)) :
    x ∈ thetaAnnihilator d p q Θ ↔
      ∀ y ∈ forms d 0 1, formTopCoefficient d ((Θ * x.val) * y) = 0 := by
  rw [thetaAnnihilator_mem]
  exact formDual hd hdegree

/-- Li, equation (2.12): the phase i^(p−q) times the Koszul sign. -/
def liHRSign (p q : ℕ) : ℂ :=
  Complex.I ^ ((p : ℤ) - (q : ℤ)) * (-1 : ℂ) ^ ((p + q) * (p + q - 1) / 2)

/-- The actual top coefficient used before passing to the quotient. -/
def liHRRaw (d p q : ℕ) (Ω x y : FormAlgebra d) : ℂ :=
  liHRSign p q * formTopCoefficient d (Ω * x * formConj d y)

@[simp] theorem liHRSign_two_one : liHRSign 2 1 = -Complex.I := by
  norm_num [liHRSign, Complex.I_sq]

/-- In bidegree (2,1), the convention is exactly the negative i pairing. -/
theorem liHRRaw_two_one (d : ℕ) (Ω x y : FormAlgebra d) :
    liHRRaw d 2 1 Ω x y = -Complex.I * formTopCoefficient d (Ω * x * formConj d y) := by
  simp [liHRRaw]

/-- Powers of a (1,1)-form have the expected bidegree. -/
theorem formPower11_mem {d : ℕ} (ω : forms d 1 1) (k : ℕ) :
    ω.val ^ k ∈ forms d k k := by
  induction k with
  | zero =>
    rw [pow_zero]
    have hb : exteriorFormBasis d ∅ = 1 := by
      rw [exteriorFormBasis, ExteriorAlgebra.basis_apply_ofCard _ (n := 0) (by simp)]
      simp [ExteriorAlgebra.ιMulti_family, ExteriorAlgebra.ιMulti_zero_apply]
    have h := exteriorFormBasis_mem_forms (d := d) ∅
    simpa [formHolomorphicDegree, formAntiholomorphicDegree, hb] using h
  | succ k ih =>
    rw [pow_succ]
    simpa using wedge_mem_forms ih ω.property

/-- The primitive submodule is the genuine kernel of the descended wedge
by the prescribed power of the real (1,1) form. -/
def quotientPrimitive {d p q : ℕ} (Θ : FormAlgebra d) (ω : forms d 1 1) (k : ℕ) :
    Submodule ℂ (quotientHR d p q Θ) :=
  (quotientWedgeRight Θ (⟨ω.val ^ k, formPower11_mem ω k⟩ : forms d k k)).ker

@[simp] theorem quotientPrimitive_mem {d p q : ℕ} (Θ : FormAlgebra d)
    (ω : forms d 1 1) (k : ℕ) (x : quotientHR d p q Θ) :
    x ∈ quotientPrimitive Θ ω k ↔
      quotientWedgeRight Θ (⟨ω.val ^ k, formPower11_mem ω k⟩ : forms d k k) x = 0 := Iff.rfl

/-- A nonzero homogeneous Θ can have a nontrivial annihilator while the
quotient in another bidegree is nonzero. -/
theorem quotientSingular_example :
    ∃ (Θ : FormAlgebra 1) (x : forms 1 1 0) (y : forms 1 0 0),
      Θ ∈ forms 1 1 1 ∧ Θ ≠ 0 ∧ x ≠ 0 ∧ x ∈ thetaAnnihilator 1 1 0 Θ ∧
      (Submodule.Quotient.mk y : quotientHR 1 0 0 Θ) ≠ 0 := by
  let z : Fin 1 := 0
  let Θ : FormAlgebra 1 := dz z * dbar z
  let x : forms 1 1 0 := ⟨dz z, dz_mem_forms z⟩
  let ω : forms 1 1 1 := ⟨matrixForm (1 : Matrix (Fin 1) (Fin 1) ℂ), matrixForm_mem_forms _⟩
  let y : forms 1 0 0 := ⟨1, by simpa using formPower11_mem ω 0⟩
  have hΘmem : Θ ∈ forms 1 1 1 := by
    simpa [Θ] using wedge_mem_forms (dz_mem_forms z) (dbar_mem_forms z)
  have hΘne : Θ ≠ 0 := by
    have hv : formTopVolume 1 = Complex.I • Θ := by
      simp [formTopVolume, List.ofFn_succ, Θ, z]
    have hn := formTopVolume_ne_zero 1
    rw [hv] at hn
    intro h
    simp [h] at hn
  have hxne : x ≠ 0 := by
    intro h
    have hh := congrArg Subtype.val h
    change dz z = 0 at hh
    have hb := (exteriorFormBasis 1).ne_zero {dzLabel z}
    rw [exteriorFormBasis_singleton] at hb
    exact hb hh
  have hxann : x ∈ thetaAnnihilator 1 1 0 Θ := by
    change Θ * dz z = 0
    have hc : dbar z * dz z = -(dz z * dbar z) := by
      apply eq_neg_of_add_eq_zero_left
      exact ExteriorAlgebra.ι_add_mul_swap _ _
    change (dz z * dbar z) * dz z = 0
    rw [mul_assoc, hc, mul_neg, ← mul_assoc, dz_square_zero, zero_mul, neg_zero]
  refine ⟨Θ, x, y, hΘmem, hΘne, hxne, hxann, ?_⟩
  intro hh
  have h := (Submodule.Quotient.mk_eq_zero (thetaAnnihilator 1 0 0 Θ)).mp hh
  change Θ * 1 = 0 at h
  exact hΘne (by simpa using h)


private theorem form_degree_sum {d : ℕ} (s : Finset (FormLabel d)) :
    formHolomorphicDegree s + formAntiholomorphicDegree s = s.card := by
  have he (i : FormLabel d) : (i.val % 2 ≠ 0) ↔ i.val % 2 = 1 := by omega
  simpa only [formHolomorphicDegree, formAntiholomorphicDegree, he] using
    s.card_filter_add_card_filter_not (fun i => i.val % 2 = 0)

private theorem signed_unit_smul {d : ℕ} (n : ℕ) (z : FormAlgebra d) :
    ((-1:ℤˣ)^n) • z = (-1:ℂ)^n • z := by
  induction n generalizing z with
  | zero => simp
  | succ n ih => simp only [pow_succ, mul_smul, Units.neg_smul, one_smul, neg_one_smul, ih]

private theorem basis_graded_comm {d : ℕ} (s t : Finset (FormLabel d)) :
    exteriorFormBasis d s * exteriorFormBasis d t =
      (-1:ℂ)^(t.card*s.card) • (exteriorFormBasis d t * exteriorFormBasis d s) := by
  rw [exteriorFormBasis,
    ExteriorAlgebra.basis_apply_ofCard _ (s := s) (n := s.card) rfl,
    ExteriorAlgebra.basis_apply_ofCard _ (s := t) (n := t.card) rfl,
    ExteriorAlgebra.ιMulti_family, ExteriorAlgebra.ιMulti_family]
  exact (ExteriorAlgebra.ιMulti_mul_ιMulti_anticomm ℂ _ _).trans (signed_unit_smul _ _)

/-- Koszul commutation for two genuine homogeneous bidegrees. -/
theorem forms_graded_comm {d p q r s : ℕ} {x y : FormAlgebra d}
    (hx : x ∈ forms d p q) (hy : y ∈ forms d r s) :
    x*y = (-1:ℂ)^((r+s)*(p+q)) • (y*x) := by
  induction hx using Submodule.span_induction with
  | mem x hx =>
    obtain ⟨⟨i, hi, hi'⟩, rfl⟩ := hx
    induction hy using Submodule.span_induction with
    | mem y hy =>
      obtain ⟨⟨j, hj, hj'⟩, rfl⟩ := hy
      simpa only [← form_degree_sum, hi, hi', hj, hj'] using basis_graded_comm i j
    | zero => simp
    | add a b ha hb iha ihb => rw [mul_add _ a b, add_mul a b _, smul_add, iha, ihb]
    | smul c a ha ih => rw [mul_smul_comm, smul_mul_assoc, ih, smul_comm c]
  | zero => simp
  | add a b ha hb iha ihb => rw [add_mul a b y, mul_add y a b, smul_add, iha, ihb]
  | smul c a ha ih => rw [smul_mul_assoc, mul_smul_comm, ih, smul_comm c]

private theorem basis_empty_Q (d:ℕ) : exteriorFormBasis d ∅ = 1 := by
  rw [exteriorFormBasis, ExteriorAlgebra.basis_apply_ofCard _ (n := 0) (by simp)]
  simp [ExteriorAlgebra.ιMulti_family, ExteriorAlgebra.ιMulti_zero_apply]

private theorem conj_single_mem {d : ℕ} (i : FormLabel d) :
    formConj d (exteriorFormBasis d {i}) ∈ forms d
      (formAntiholomorphicDegree {i}) (formHolomorphicDegree {i}) := by
  have h := exteriorFormBasis_mem_forms {swapFormLabel i}
  rw [exteriorFormBasis_singleton] at h ⊢
  rw [formConj_ι, conjugateFormVector_single, star_one]
  by_cases he : i.val % 2 = 0
  · have hi : (swapFormLabel i).val % 2 = 1 := by simp [swapFormLabel, he]; omega
    simp [formHolomorphicDegree, formAntiholomorphicDegree, Finset.filter_singleton, hi, he] at h ⊢
    exact h
  · have ho : i.val % 2 = 1 := by omega
    have hi : (swapFormLabel i).val % 2 = 0 := by simp [swapFormLabel, he]; omega
    simp [formHolomorphicDegree, formAntiholomorphicDegree, Finset.filter_singleton, hi, ho] at h ⊢
    exact h

private theorem basis_insert_signed {d : ℕ} (i : FormLabel d) (s : Finset (FormLabel d)) (hi : i ∉ s) :
    exteriorFormBasis d (insert i s) = exteriorFormBasis d {i} * exteriorFormBasis d s ∨
    exteriorFormBasis d (insert i s) = -(exteriorFormBasis d {i} * exteriorFormBasis d s) := by
  let S : Set.powersetCard (FormLabel d) 1 := ⟨{i}, by simp⟩
  let T : Set.powersetCard (FormLabel d) s.card := ⟨s, rfl⟩
  have hd : Disjoint S.val T.val := by simpa [S,T] using hi
  have hp := ExteriorAlgebra.basis_mul_of_disjoint
    (Finsupp.basisSingleOne : Module.Basis (FormLabel d) ℂ (FormVectors d)) S T hd
  have hu : (Set.powersetCard.disjUnion hd).val = insert i s := by
    rw [Set.powersetCard.coe_disjUnion, Finset.disjUnion_eq_union]
    simp [S,T]
  change exteriorFormBasis d {i} * exteriorFormBasis d s =
    (Set.powersetCard.permOfDisjoint hd).sign • exteriorFormBasis d (Set.powersetCard.disjUnion hd).val at hp
  rw [hu] at hp
  rcases Int.units_eq_one_or ((Set.powersetCard.permOfDisjoint hd).sign) with h | h
  · left; simpa [h] using hp.symm
  · right; simp [hp, h]

private theorem count_single_insert {α : Type*} [DecidableEq α] (P : α → Prop) [DecidablePred P]
    (i : α) (s : Finset α) (hi : i ∉ s) :
    ((insert i s).filter P).card = (({i}:Finset α).filter P).card + (s.filter P).card := by
  by_cases h : P i <;> simp [Finset.filter_insert, Finset.filter_singleton, h, hi, Nat.add_comm]

private theorem conj_basis_mem {d : ℕ} (s : Finset (FormLabel d)) :
    formConj d (exteriorFormBasis d s) ∈
      forms d (formAntiholomorphicDegree s) (formHolomorphicDegree s) := by
  induction s using Finset.induction_on with
  | empty =>
    rw [basis_empty_Q, map_one]
    simpa [basis_empty_Q, formAntiholomorphicDegree, formHolomorphicDegree] using
      exteriorFormBasis_mem_forms (d:=d) ∅
  | @insert i s hi ih =>
    have hm := wedge_mem_forms (conj_single_mem i) ih
    have ha : formAntiholomorphicDegree (insert i s) = formAntiholomorphicDegree {i} + formAntiholomorphicDegree s :=
      count_single_insert _ i s hi
    have hh : formHolomorphicDegree (insert i s) = formHolomorphicDegree {i} + formHolomorphicDegree s :=
      count_single_insert _ i s hi
    rw [ha,hh]
    rcases basis_insert_signed i s hi with he | he
    · rw [he,map_mul]; exact hm
    · rw [he,map_neg,map_mul]; exact Submodule.neg_mem _ hm

/-- Conjugating a form swaps its two degrees. -/
theorem formConj_mem_forms {d p q : ℕ} {x : FormAlgebra d} (hx : x ∈ forms d p q) :
    formConj d x ∈ forms d q p := by
  induction hx using Submodule.span_induction with
  | mem x hx =>
    obtain ⟨⟨s, hs, ht⟩, rfl⟩ := hx
    simpa only [hs, ht] using conj_basis_mem s
  | zero => simp
  | add x y hx hy h1 h2 => rw [map_add]; exact Submodule.add_mem _ h1 h2
  | smul c x hx h => rw [formConj_smul]; exact Submodule.smul_mem _ _ h

@[simp] theorem formConj_topVolume (d : ℕ) : formConj d (formTopVolume d) = formTopVolume d := by
  simp [formTopVolume, map_list_prod, List.map_ofFn, Function.comp_def, formConj_smul,
    formConj_dz_mul_dbar]

private theorem topConj_basis {d : ℕ} (s : Finset (FormLabel d)) :
    formTopCoefficient d (formConj d (exteriorFormBasis d s)) =
      star (formTopCoefficient d (exteriorFormBasis d s)) := by
  by_cases hs : s = Finset.univ
  · subst s
    have hV : exteriorFormBasis d Finset.univ = (Complex.I^d)⁻¹ • formTopVolume d := by
      rw [formTopVolume_eq_basis, inv_smul_smul₀ (pow_ne_zero _ Complex.I_ne_zero)]
    rw [hV, formConj_smul, formConj_topVolume]
    simp [formTopCoefficient_volume]
  · have hbad : formHolomorphicDegree (Finset.univ : Finset (FormLabel d)) ≠ formAntiholomorphicDegree s ∨
        formAntiholomorphicDegree (Finset.univ : Finset (FormLabel d)) ≠ formHolomorphicDegree s := by
      apply not_and_or.mp
      rintro ⟨h1,h2⟩
      apply hs
      apply Finset.eq_univ_of_card
      rw [← form_degree_sum s, ← h1, ← h2]
      simp [formHolomorphicDegree, formAntiholomorphicDegree, form_univ_parity_card d 0 (by decide),
        form_univ_parity_card d 1 (by decide), FormLabel, two_mul]
    have hz := forms_coeff_zero (conj_basis_mem s) _ hbad
    simp [formTopCoefficient, hz, Module.Basis.repr_self, hs]

/-- The top coefficient is real with respect to exterior conjugation and the chosen volume. -/
theorem formTopCoefficient_conj {d : ℕ} (x : FormAlgebra d) :
    formTopCoefficient d (formConj d x) = star (formTopCoefficient d x) := by
  conv_lhs => rw [← (exteriorFormBasis d).sum_repr x]
  conv_rhs => rw [← (exteriorFormBasis d).sum_repr x]
  simp only [map_sum, formConj_smul, map_smul, smul_eq_mul, star_sum, star_mul, topConj_basis]
  apply Finset.sum_congr rfl
  intro s _
  exact mul_comm _ _

private theorem liHRSign_conj_cancel (p q : ℕ) :
    star (liHRSign p q) * (-1:ℂ)^((p+q)*(p+q)) = liHRSign p q := by
  have hp : Even ((p:ℤ)-q) ↔ Even ((p+q)*(p+q)) := by
    simp [Int.even_sub, Nat.even_mul, Nat.even_add]
  have hI : star (Complex.I^((p:ℤ)-q)) = (-Complex.I)^((p:ℤ)-q) := by
    rw [Complex.star_def, map_zpow₀, Complex.conj_I]
  rw [liHRSign, star_mul', hI]
  simp only [star_pow, star_neg, star_one]
  by_cases h : Even ((p:ℤ)-q)
  · rw [h.neg_zpow, (hp.mp h).neg_one_pow, mul_one]
  · have h' : Odd ((p:ℤ)-q) := Int.not_even_iff_odd.mp h
    have h'' : Odd ((p+q)*(p+q)) := Nat.not_even_iff_odd.mp (fun he => h (hp.mpr he))
    rw [h'.neg_zpow, h''.neg_one_pow]
    ring

/-- The signed expression uses a linear first variable and a conjugate-linear second one. -/
def hrRepresentative {d p q : ℕ} (Θ C : FormAlgebra d) :
    forms d p q →ₗ[ℂ] forms d p q →ₗ⋆[ℂ] ℂ :=
  LinearMap.mk₂'ₛₗ (RingHom.id ℂ) (starRingEnd ℂ)
    (fun x y => liHRSign p q * formTopCoefficient d (Θ * x.val * formConj d y.val * C))
    (by intro x z y; simp [mul_add, add_mul, map_add])
    (by intro c x y; simp [mul_left_comm, mul_assoc])
    (by intro x y z; simp [map_add, mul_add, add_mul])
    (by intro c x y; simp [formConj_smul, mul_left_comm, mul_assoc])

theorem hrRepresentative_hermitian {d p q : ℕ} {Θ C : FormAlgebra d}
    (hΘ : formConj d Θ = Θ) (hC : formConj d C = C) (x y : forms d p q) :
    star (hrRepresentative Θ C x y) = hrRepresentative Θ C y x := by
  have hs : formConj d x.val * y.val =
      (-1:ℂ)^((p+q)*(p+q)) • (y.val * formConj d x.val) := by
    simpa only [Nat.add_comm q p] using forms_graded_comm (formConj_mem_forms x.property) y.property
  have hswap : Θ * formConj d x.val * y.val * C =
      (-1:ℂ)^((p+q)*(p+q)) • (Θ * y.val * formConj d x.val * C) := by
    rw [mul_assoc Θ (formConj d x.val) y.val, hs, mul_smul_comm, smul_mul_assoc, mul_assoc Θ y.val]
  change star (liHRSign p q * formTopCoefficient d (Θ * x.val * formConj d y.val * C)) = _
  rw [star_mul', ← formTopCoefficient_conj]
  simp only [map_mul, hΘ, hC, formConj_involutive d y.val]
  rw [hswap, map_smul, smul_eq_mul, ← mul_assoc, liHRSign_conj_cancel]
  rfl

private theorem hrRep_kernel {d p q : ℕ} (Θ C : FormAlgebra d) :
    thetaAnnihilator d p q Θ ≤ (hrRepresentative (p:=p) (q:=q) Θ C).ker := by
  intro x hx
  apply LinearMap.ext
  intro y
  change liHRSign p q * formTopCoefficient d (Θ * x.val * formConj d y.val * C) = 0
  rw [(thetaAnnihilator_mem d p q Θ x).mp hx]
  simp

/-- The actual Hermitian form descended through both copies of the exterior quotient. -/
def quotientSignedPair {d p q : ℕ} (Θ C : FormAlgebra d)
    (hΘ : formConj d Θ = Θ) (hC : formConj d C = C) :
    quotientHR d p q Θ →ₗ[ℂ] quotientHR d p q Θ →ₗ⋆[ℂ] ℂ :=
  (hrRepresentative Θ C).liftQ₂ _ _ (hrRep_kernel Θ C) (by
    intro y hy
    apply LinearMap.ext
    intro x
    change hrRepresentative Θ C x y = 0
    rw [← hrRepresentative_hermitian hΘ hC y x]
    have hz := LinearMap.congr_fun (hrRep_kernel Θ C hy) x
    change hrRepresentative Θ C y x = 0 at hz
    simp [hz])

@[simp] theorem quotientSignedPair_mk {d p q : ℕ} {Θ C : FormAlgebra d}
    (hΘ : formConj d Θ = Θ) (hC : formConj d C = C) (x y : forms d p q) :
    quotientSignedPair Θ C hΘ hC (Submodule.Quotient.mk x) (Submodule.Quotient.mk y) =
      liHRSign p q * formTopCoefficient d (Θ * x.val * formConj d y.val * C) := rfl

theorem quotientSignedPair_hermitian {d p q : ℕ} {Θ C : FormAlgebra d}
    (hΘ : formConj d Θ = Θ) (hC : formConj d C = C) (x y : quotientHR d p q Θ) :
    star (quotientSignedPair Θ C hΘ hC x y) = quotientSignedPair Θ C hΘ hC y x := by
  induction x using Submodule.Quotient.induction_on with
  | _ x =>
    induction y using Submodule.Quotient.induction_on with
    | _ y => exact hrRepresentative_hermitian hΘ hC x y

theorem quotientSignedPair_isSymm {d p q : ℕ} {Θ C : FormAlgebra d}
    (hΘ : formConj d Θ = Θ) (hC : formConj d C = C) :
    (quotientSignedPair (p:=p) (q:=q) Θ C hΘ hC).flip.IsSymm :=
  ⟨fun x y => quotientSignedPair_hermitian hΘ hC y x⟩

private theorem balanced_form_comm {d r p q : ℕ} {C x : FormAlgebra d}
    (hC : C ∈ forms d r r) (hx : x ∈ forms d p q) : C*x = x*C := by
  have h : Even ((p+q)*(r+r)) := (show Even (r+r) from ⟨r, rfl⟩).mul_left _
  simpa only [h.neg_one_pow, one_smul] using forms_graded_comm hC hx

/-- A balanced remaining factor gives Li's expression for Ω=ΘC on the representatives. -/
theorem quotientSignedPair_eq_liHRRaw {d p q r : ℕ} {Θ C : FormAlgebra d}
    (hΘ : formConj d Θ = Θ) (hC : formConj d C = C) (hCb : C ∈ forms d r r)
    (x y : forms d p q) :
    quotientSignedPair Θ C hΘ hC (Submodule.Quotient.mk x) (Submodule.Quotient.mk y) =
      liHRRaw d p q (Θ*C) x.val y.val := by
  rw [quotientSignedPair_mk, liHRRaw]
  have h1 := balanced_form_comm hCb x.property
  have h2 := balanced_form_comm hCb (formConj_mem_forms y.property)
  congr 2
  simp only [mul_assoc]
  rw [← h2, ← mul_assoc x.val C, ← h1, mul_assoc]

/-- At (2,1) with balanced Θ the signed diagonal is −i [γ γ̄ Θ C]. -/
theorem quotientSignedPair_two_one {d a : ℕ} {Θ C : FormAlgebra d}
    (hΘ : formConj d Θ = Θ) (hC : formConj d C = C) (hΘb : Θ ∈ forms d a a)
    (γ : forms d 2 1) :
    quotientSignedPair Θ C hΘ hC (Submodule.Quotient.mk γ) (Submodule.Quotient.mk γ) =
      -Complex.I * formTopCoefficient d (γ.val * formConj d γ.val * Θ * C) := by
  rw [quotientSignedPair_mk, liHRSign_two_one,
    mul_assoc Θ γ.val (formConj d γ.val),
    balanced_form_comm hΘb (wedge_mem_forms γ.property (formConj_mem_forms γ.property))]

/-- A real singular Θ kills a nonzero (1,0)-form, while its (0,0)-quotient pairing takes value one. -/
theorem quotientRealSingular_example :
    ∃ (Θ : forms 1 1 1) (hΘ : formConj 1 Θ.val = Θ.val) (x : forms 1 1 0) (y : forms 1 0 0),
       Θ ≠ 0 ∧ x ≠ 0 ∧ x ∈ thetaAnnihilator 1 1 0 Θ.val ∧
       quotientSignedPair Θ.val 1 hΘ (map_one _) (Submodule.Quotient.mk y) (Submodule.Quotient.mk y) = 1 := by
  let z : Fin 1 := 0
  have hV : formTopVolume 1 = Complex.I • (dz z * dbar z) := by
    simp [formTopVolume, List.ofFn_succ, z]
  let Θ : forms 1 1 1 := ⟨formTopVolume 1, by
    rw [hV]
    apply Submodule.smul_mem
    simpa using wedge_mem_forms (dz_mem_forms z) (dbar_mem_forms z)⟩
  let x : forms 1 1 0 := ⟨dz z, dz_mem_forms z⟩
  let y : forms 1 0 0 := ⟨1, by simpa using formPower11_mem Θ 0⟩
  refine ⟨Θ, formConj_topVolume 1, x, y, ?_, ?_, ?_, ?_⟩
  · intro h
    exact formTopVolume_ne_zero 1 (congrArg Subtype.val h)
  · intro h
    have hh := congrArg Subtype.val h
    change dz z = 0 at hh
    have hb := (exteriorFormBasis 1).ne_zero {dzLabel z}
    rw [exteriorFormBasis_singleton] at hb
    exact hb hh
  · change formTopVolume 1 * dz z = 0
    have hc : dbar z * dz z = -(dz z * dbar z) :=
      eq_neg_of_add_eq_zero_left (ExteriorAlgebra.ι_add_mul_swap _ _)
    rw [hV, smul_mul_assoc, mul_assoc, hc, mul_neg, ← mul_assoc, dz_square_zero,
      zero_mul, neg_zero, smul_zero]
  · rw [quotientSignedPair_mk]
    simp [Θ,y,liHRSign,formTopCoefficient_volume]

/-- The Li primitive space for a continuation C and an independent reference form ω. -/
def quotientMixedPrimitive {d p q r : ℕ} (Θ : FormAlgebra d)
    (C : forms d r r) (ω : forms d 1 1) : Submodule ℂ (quotientHR d p q Θ) :=
  (quotientWedgeRight Θ (formWedgeRight ω C)).ker

theorem quotientMixedPrimitive_mk {d p q r : ℕ} (Θ : FormAlgebra d)
    (C : forms d r r) (ω : forms d 1 1) (x : forms d p q) :
    (Submodule.Quotient.mk x : quotientHR d p q Θ) ∈ quotientMixedPrimitive Θ C ω ↔
      (Θ * C.val * ω.val) * x.val = 0 := by
  change Submodule.Quotient.mk (formWedgeRight (formWedgeRight ω C) x) = 0 ↔ _
  rw [Submodule.Quotient.mk_eq_zero, thetaAnnihilator_mem]
  change Θ * (x.val * (C.val * ω.val)) = 0 ↔ _
  have he : Even ((p+q)*((r+1)+(r+1))) := (show Even ((r+1)+(r+1)) from ⟨r+1,rfl⟩).mul_left _
  have h := forms_graded_comm (wedge_mem_forms C.property ω.property) x.property
  simp only [he.neg_one_pow, one_smul] at h
  rw [← h]
  simp only [mul_assoc]

end
end AnisotropicBarriers
