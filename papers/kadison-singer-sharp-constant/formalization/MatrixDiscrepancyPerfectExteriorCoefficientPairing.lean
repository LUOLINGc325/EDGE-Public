import MatrixDiscrepancyBigradedExteriorFormInterface
import Mathlib.LinearAlgebra.ExteriorPower.WedgePairing

open scoped BigOperators

namespace AnisotropicBarriers

/-- The ordered complementary basis vector that tests a coefficient. -/
def formComplement {d : ℕ} (s : Finset (FormLabel d)) : Finset (FormLabel d) :=
  Finset.univ \ s

/-- The signed top coefficient obtained from a basis vector and its complement. -/
noncomputable def formComplementSign {d : ℕ} (s : Finset (FormLabel d)) : ℂ :=
  formTopCoefficient d (exteriorFormBasis d s * exteriorFormBasis d (formComplement s))

theorem formComplement_disjoint {d : ℕ} (s : Finset (FormLabel d)) :
    Disjoint s (formComplement s) := by
  simp [formComplement, Finset.disjoint_sdiff]

theorem formComplement_union {d : ℕ} (s : Finset (FormLabel d)) :
    s ∪ formComplement s = Finset.univ := by
  ext i
  simp [formComplement]

theorem formComplementSign_ne_zero {d : ℕ} (s : Finset (FormLabel d)) :
    formComplementSign s ≠ 0 := by
  let S : Set.powersetCard (FormLabel d) s.card := ⟨s, rfl⟩
  let T : Set.powersetCard (FormLabel d) (formComplement s).card := ⟨formComplement s, rfl⟩
  have hd : Disjoint S.val T.val := formComplement_disjoint s
  have h := ExteriorAlgebra.basis_mul_of_disjoint
    (Finsupp.basisSingleOne : Module.Basis (FormLabel d) ℂ (FormVectors d)) S T hd
  have hu : (Set.powersetCard.disjUnion hd).val = Finset.univ := by
    rw [Set.powersetCard.coe_disjUnion, Finset.disjUnion_eq_union]
    exact formComplement_union s
  change exteriorFormBasis d s * exteriorFormBasis d (formComplement s) = _ at h
  rw [hu] at h
  change exteriorFormBasis d s * exteriorFormBasis d (formComplement s) =
    ((Set.powersetCard.permOfDisjoint hd).sign) • exteriorFormBasis d Finset.univ at h
  unfold formComplementSign
  rw [h]
  obtain hs | hs := Int.units_eq_one_or ((Set.powersetCard.permOfDisjoint hd).sign)
  · simp [hs, formTopCoefficient, formTopVolume_coordinate, Complex.I_ne_zero]
  · simp [hs, formTopCoefficient, formTopVolume_coordinate, Complex.I_ne_zero]

/-- Only the complementary basis vector can contribute to top degree. -/
theorem formTopCoefficient_basis_mul_complement {d : ℕ}
    (s t : Finset (FormLabel d)) (hne : t ≠ s) :
    formTopCoefficient d (exteriorFormBasis d t * exteriorFormBasis d (formComplement s)) = 0 := by
  let T : Set.powersetCard (FormLabel d) t.card := ⟨t, rfl⟩
  let U : Set.powersetCard (FormLabel d) (formComplement s).card := ⟨formComplement s, rfl⟩
  by_cases hd : Disjoint T.val U.val
  · have h := ExteriorAlgebra.basis_mul_of_disjoint
      (Finsupp.basisSingleOne : Module.Basis (FormLabel d) ℂ (FormVectors d)) T U hd
    have hneuniv : (Set.powersetCard.disjUnion hd).val ≠ Finset.univ := by
      rw [Set.powersetCard.coe_disjUnion, Finset.disjUnion_eq_union]
      change t ∪ formComplement s ≠ Finset.univ
      intro hu
      apply hne
      ext i
      constructor
      · intro hi
        by_contra hi'
        have hiU : i ∈ formComplement s := by simp [formComplement, hi']
        exact (Finset.disjoint_left.mp hd hi hiU)
      · intro hi
        have hiunion : i ∈ t ∪ formComplement s := by rw [hu]; simp
        rcases Finset.mem_union.mp hiunion with hi' | hi'
        · exact hi'
        · simp [formComplement, hi] at hi'
    have hunion : t ∪ formComplement s ≠ Finset.univ := by
      simpa [Finset.disjUnion_eq_union] using hneuniv
    change exteriorFormBasis d t * exteriorFormBasis d (formComplement s) = _ at h
    rw [h]
    obtain hs | hs := Int.units_eq_one_or ((Set.powersetCard.permOfDisjoint hd).sign)
    · simp [hs, T, U, formTopCoefficient, formTopVolume_coordinate, exteriorFormBasis,
        Module.Basis.repr_self, Finsupp.single_apply, hneuniv, Ne.symm hneuniv, hunion, Ne.symm hunion]
    · simp [hs, T, U, formTopCoefficient, formTopVolume_coordinate, exteriorFormBasis,
        Module.Basis.repr_self, Finsupp.single_apply, hneuniv, Ne.symm hneuniv, hunion, Ne.symm hunion]
  · have h := ExteriorAlgebra.basis_mul_of_not_disjoint
      (Finsupp.basisSingleOne : Module.Basis (FormLabel d) ℂ (FormVectors d)) T U hd
    change exteriorFormBasis d t * exteriorFormBasis d (formComplement s) = 0 at h
    rw [h, map_zero]

/-- A complementary basis vector reads exactly one coefficient, with its
nonzero orientation sign retained. -/
theorem formTopCoefficient_read {d : ℕ} (x : FormAlgebra d) (s : Finset (FormLabel d)) :
    formTopCoefficient d (x * exteriorFormBasis d (formComplement s)) =
      (exteriorFormBasis d).repr x s * formComplementSign s := by
  conv_lhs => rw [← (exteriorFormBasis d).sum_repr x]
  simp only [Finset.sum_mul, smul_mul_assoc, map_sum, map_smul, smul_eq_mul]
  rw [Finset.sum_eq_single s]
  · rfl
  · intro t ht hne
    rw [formTopCoefficient_basis_mul_complement s t hne, mul_zero]
  · simp

/-- Each parity occurs exactly d times among the interleaved 2d labels. -/
theorem form_univ_parity_card (d : ℕ) (r : ℕ) (hr : r < 2) :
    ((Finset.univ : Finset (FormLabel d)).filter fun i => i.val % 2 = r).card = d := by
  have h : (Finset.univ : Finset (Fin d)).card =
      ((Finset.univ : Finset (FormLabel d)).filter fun i => i.val % 2 = r).card := by
    apply Finset.card_bij (fun i _ => ⟨2 * i.val + r, by omega⟩)
    · intro i hi
      simp [Nat.add_mod, Nat.mod_eq_of_lt hr]
    · intro i hi j hj hij
      apply Fin.ext
      have := congrArg Fin.val hij
      simp at this
      omega
    · intro j hj
      have hjmod : j.val % 2 = r := (Finset.mem_filter.mp hj).2
      let i : Fin d := ⟨j.val / 2, by have := j.isLt; omega⟩
      refine ⟨i, Finset.mem_univ _, ?_⟩
      apply Fin.ext
      simp only [i]
      omega
  simpa using h.symm

/-- Complementary index sets have complementary holomorphic and
antiholomorphic degrees. -/
theorem formComplement_degrees {d : ℕ} (s : Finset (FormLabel d)) :
    formHolomorphicDegree (formComplement s) = d - formHolomorphicDegree s ∧
    formAntiholomorphicDegree (formComplement s) = d - formAntiholomorphicDegree s := by
  have hcount (r : ℕ) (hr : r < 2) :
      ((formComplement s).filter fun i => i.val % 2 = r).card +
      (s.filter fun i => i.val % 2 = r).card = d := by
    have hset : (Finset.univ : Finset (FormLabel d)).filter (fun i => i.val % 2 = r) =
        (s.filter fun i => i.val % 2 = r) ∪
          ((formComplement s).filter fun i => i.val % 2 = r) := by
      ext i
      by_cases hi : i ∈ s <;> simp [formComplement, hi]
    have hdis : Disjoint (s.filter fun i => i.val % 2 = r)
        ((formComplement s).filter fun i => i.val % 2 = r) :=
      (formComplement_disjoint s).mono (Finset.filter_subset _ _) (Finset.filter_subset _ _)
    have h := form_univ_parity_card d r hr
    rw [hset, Finset.card_union_of_disjoint hdis] at h
    omega
  have h0 := hcount 0 (by decide)
  have h1 := hcount 1 (by decide)
  simp only [formHolomorphicDegree, formAntiholomorphicDegree]
  omega

/-- A bidegree component has no coefficients outside that bidegree. -/
theorem forms_coeff_zero {d p q : ℕ} {x : FormAlgebra d} (hx : x ∈ forms d p q)
    (s : Finset (FormLabel d))
    (hs : formHolomorphicDegree s ≠ p ∨ formAntiholomorphicDegree s ≠ q) :
    (exteriorFormBasis d).repr x s = 0 := by
  induction hx using Submodule.span_induction with
  | mem x hx =>
    obtain ⟨⟨t, ht, ht'⟩, rfl⟩ := hx
    have hne : t ≠ s := by
      intro h
      subst t
      rcases hs with hh | hh <;> contradiction
    simp [Module.Basis.repr_self, Finsupp.single_apply, hne]
  | zero => simp
  | add x y hx hy ihx ihy => simp [ihx, ihy]
  | smul c x hx ih => simp [ih]

/-- Pairing against all complementary-bidegree forms separates every form. -/
theorem formDual_left {d p q : ℕ} {x : FormAlgebra d} (hx : x ∈ forms d p q)
    (h : ∀ y ∈ forms d (d - p) (d - q), formTopCoefficient d (x * y) = 0) : x = 0 := by
  apply (exteriorFormBasis d).repr.injective
  ext s
  simp only [map_zero, Finsupp.zero_apply]
  by_cases hs : formHolomorphicDegree s = p ∧ formAntiholomorphicDegree s = q
  · have hy : exteriorFormBasis d (formComplement s) ∈ forms d (d - p) (d - q) := by
      have hm := exteriorFormBasis_mem_forms (formComplement s)
      have hd := formComplement_degrees s
      simpa [hd.1, hd.2, hs.1, hs.2] using hm
    have hread := h _ hy
    rw [formTopCoefficient_read] at hread
    exact (mul_eq_zero.mp hread).resolve_right (formComplementSign_ne_zero s)
  · exact forms_coeff_zero hx s (not_and_or.mp hs)

/-- The precise (d,d−1) test by all (0,1)-forms. -/
theorem formDual {d : ℕ} (hd : 0 < d) {x : FormAlgebra d}
    (hx : x ∈ forms d d (d - 1)) :
    x = 0 ↔ ∀ y ∈ forms d 0 1, formTopCoefficient d (x * y) = 0 := by
  constructor
  · intro h y hy
    simp [h]
  · intro h
    apply formDual_left hx
    have hsub : d - (d - 1) = 1 := by omega
    simpa [hsub] using h

/-- A basis vector of bidegree (0,1) is exactly one antiholomorphic generator. -/
theorem forms01_basis_index {d : ℕ} (s : Finset (FormLabel d))
    (h0 : formHolomorphicDegree s = 0) (h1 : formAntiholomorphicDegree s = 1) :
    ∃ i : Fin d, s = {dbarLabel i} := by
  have heven : (s.filter fun i => i.val % 2 = 0).card = 0 := h0
  have hodd : (s.filter fun i => i.val % 2 = 1).card = 1 := h1
  have hfilter : s.filter (fun i => i.val % 2 = 1) = s := by
    apply Finset.filter_eq_self.mpr
    intro i hi
    have hnot : i.val % 2 ≠ 0 := by
      intro h
      have hmem : i ∈ s.filter (fun j => j.val % 2 = 0) := Finset.mem_filter.mpr ⟨hi, h⟩
      have hempty := Finset.card_eq_zero.mp heven
      simp [hempty] at hmem
    have hlt := Nat.mod_lt i.val (by decide : 0 < 2)
    omega
  rw [hfilter] at hodd
  obtain ⟨i, hi⟩ := Finset.card_eq_one.mp hodd
  have himod : i.val % 2 = 1 := by
    apply (Finset.filter_eq_self.mp hfilter) i
    rw [hi]
    simp
  let j : Fin d := ⟨i.val / 2, by have := i.isLt; omega⟩
  refine ⟨j, ?_⟩
  rw [hi]
  congr 1
  apply Fin.ext
  simp [dbarLabel, j]
  omega

/-- The holomorphic test form α_z. -/
noncomputable def formAlpha {d : ℕ} (z : Fin d → ℂ) : FormAlgebra d :=
  ∑ i, z i • dz i

theorem formAlpha_conj {d : ℕ} (z : Fin d → ℂ) :
    formConj d (formAlpha z) = ∑ i, star (z i) • dbar i := by
  simp [formAlpha, formConj_smul, formConj_dz]

theorem formAlpha_conj_mem {d : ℕ} (z : Fin d → ℂ) :
    formConj d (formAlpha z) ∈ forms d 0 1 := by
  rw [formAlpha_conj]
  apply Submodule.sum_mem
  intro i hi
  exact Submodule.smul_mem _ _ (dbar_mem_forms i)

/-- Conjugated α_z parametrizes every (0,1) form. -/
theorem formAlpha_conj_surjective {d : ℕ} {y : FormAlgebra d}
    (hy : y ∈ forms d 0 1) : ∃ z : Fin d → ℂ, formConj d (formAlpha z) = y := by
  induction hy using Submodule.span_induction with
  | mem y hy =>
    obtain ⟨⟨s, hs0, hs1⟩, rfl⟩ := hy
    obtain ⟨i, rfl⟩ := forms01_basis_index s hs0 hs1
    refine ⟨Pi.single i 1, ?_⟩
    simp [formAlpha_conj, Pi.single_apply, exteriorFormBasis_singleton, dbar]
  | zero =>
    refine ⟨0, ?_⟩
    simp [formAlpha_conj]
  | add x y hx hy ihx ihy =>
    obtain ⟨z, hz⟩ := ihx
    obtain ⟨w, hw⟩ := ihy
    refine ⟨z + w, ?_⟩
    rw [formAlpha_conj] at *
    simp only [Pi.add_apply, star_add, add_smul, Finset.sum_add_distrib]
    rw [hz, hw]
  | smul c x hx ih =>
    obtain ⟨z, hz⟩ := ih
    refine ⟨star c • z, ?_⟩
    rw [formAlpha_conj] at *
    simp only [Pi.smul_apply, smul_eq_mul, star_mul, star_star, mul_smul]
    simp_rw [smul_comm (star (z _)) c]
    rw [← Finset.smul_sum, hz]

/-- Equivalently, it suffices to test all conjugated α_z. -/
theorem formDual_alpha {d : ℕ} (hd : 0 < d) {x : FormAlgebra d}
    (hx : x ∈ forms d d (d - 1)) :
    x = 0 ↔ ∀ z : Fin d → ℂ, formTopCoefficient d (x * formConj d (formAlpha z)) = 0 := by
  rw [formDual hd hx]
  constructor
  · intro h z
    exact h _ (formAlpha_conj_mem z)
  · intro h y hy
    obtain ⟨z, rfl⟩ := formAlpha_conj_surjective hy
    exact h z

@[simp] theorem formComplement_complement {d : ℕ} (s : Finset (FormLabel d)) :
    formComplement (formComplement s) = s := by
  ext i
  simp [formComplement]

theorem formComplement_injective {d : ℕ} :
    Function.Injective (@formComplement d) := by
  intro s t h
  have := congrArg formComplement h
  simpa using this

/-- The corresponding right-hand coefficient extraction. -/
theorem formTopCoefficient_read_right {d : ℕ} (y : FormAlgebra d) (s : Finset (FormLabel d)) :
    formTopCoefficient d (exteriorFormBasis d (formComplement s) * y) =
      (exteriorFormBasis d).repr y s * formComplementSign (formComplement s) := by
  conv_lhs => rw [← (exteriorFormBasis d).sum_repr y]
  simp only [Finset.mul_sum, mul_smul_comm, map_sum, map_smul, smul_eq_mul]
  rw [Finset.sum_eq_single s]
  · simp [formComplementSign]
  · intro t ht hne
    have hc : formComplement s ≠ formComplement t := by
      intro hh
      exact hne ((formComplement_injective hh).symm)
    have hz := formTopCoefficient_basis_mul_complement (formComplement t) (formComplement s) hc
    simp only [formComplement_complement] at hz
    rw [hz, mul_zero]
  · simp

/-- Pairing is nondegenerate in the right argument as well. -/
theorem formDual_right {d p q : ℕ} {y : FormAlgebra d} (hy : y ∈ forms d p q)
    (h : ∀ x ∈ forms d (d - p) (d - q), formTopCoefficient d (x * y) = 0) : y = 0 := by
  apply (exteriorFormBasis d).repr.injective
  ext s
  simp only [map_zero, Finsupp.zero_apply]
  by_cases hs : formHolomorphicDegree s = p ∧ formAntiholomorphicDegree s = q
  · have hx : exteriorFormBasis d (formComplement s) ∈ forms d (d - p) (d - q) := by
      have hm := exteriorFormBasis_mem_forms (formComplement s)
      have hd := formComplement_degrees s
      simpa [hd.1, hd.2, hs.1, hs.2] using hm
    have hread := h _ hx
    rw [formTopCoefficient_read_right] at hread
    exact (mul_eq_zero.mp hread).resolve_right (formComplementSign_ne_zero _)
  · exact forms_coeff_zero hy s (not_and_or.mp hs)

/-- The coefficient of the exterior product, restricted to complementary
bidegrees. -/
noncomputable def formComplementPair (d p q : ℕ) :
    forms d p q →ₗ[ℂ] forms d (d - p) (d - q) →ₗ[ℂ] ℂ :=
  LinearMap.mk₂ ℂ (fun x y => formTopCoefficient d (x.val * y.val))
    (by intro x x' y; simp [add_mul])
    (by intro c x y; simp [smul_mul_assoc])
    (by intro x y y'; simp [mul_add])
    (by intro c x y; simp [mul_smul_comm])

/-- Complementary bidegree pairing is perfect, giving linear duality on both sides. -/
theorem formComplementPair_perfect (d p q : ℕ) (hp : p ≤ d) (hq : q ≤ d) :
    (formComplementPair d p q).IsPerfPair := by
  letI : Module.Finite ℂ (FormAlgebra d) := Module.Finite.of_basis (exteriorFormBasis d)
  apply LinearMap.IsPerfPair.of_injective
  · apply LinearMap.ker_eq_bot.mp
    apply LinearMap.ker_eq_bot'.mpr
    intro x hx
    apply Subtype.ext
    apply formDual_left x.property
    intro y hy
    have hh := LinearMap.congr_fun hx (⟨y, hy⟩ : forms d (d - p) (d - q))
    simpa [formComplementPair] using hh
  · apply LinearMap.ker_eq_bot.mp
    apply LinearMap.ker_eq_bot'.mpr
    intro y hy
    apply Subtype.ext
    apply formDual_right y.property
    intro x hx
    have hp' : d - (d - p) = p := Nat.sub_sub_self hp
    have hq' : d - (d - q) = q := Nat.sub_sub_self hq
    have hx' : x ∈ forms d p q := by simpa [hp', hq'] using hx
    have hh := LinearMap.congr_fun hy (⟨x, hx'⟩ : forms d p q)
    simpa [formComplementPair] using hh

/-- Nonzero degree-(3,2) and (0,1) forms have a nonzero top pairing. -/
example : ∃ x y : FormAlgebra 3, x ∈ forms 3 3 2 ∧ y ∈ forms 3 0 1 ∧
    x ≠ 0 ∧ y ≠ 0 ∧ formTopCoefficient 3 (x * y) ≠ 0 := by
  let s : Finset (FormLabel 3) := {dbarLabel (0 : Fin 3)}
  let x := exteriorFormBasis 3 (formComplement s)
  let y := exteriorFormBasis 3 s
  have hs0 : formHolomorphicDegree s = 0 := by
    simp [s, formHolomorphicDegree, dbarLabel]
  have hs1 : formAntiholomorphicDegree s = 1 := by
    have he : (dbarLabel (0 : Fin 3)).val % 2 = 1 := by norm_num [dbarLabel]
    simp [s, formAntiholomorphicDegree, Finset.filter_singleton, he]
  have hx : x ∈ forms 3 3 2 := by
    have h := exteriorFormBasis_mem_forms (formComplement s)
    have hc := formComplement_degrees s
    simpa [x, hc.1, hc.2, hs0, hs1] using h
  have hy : y ∈ forms 3 0 1 := by
    have h := exteriorFormBasis_mem_forms s
    simpa [y, hs0, hs1] using h
  have hxy : formTopCoefficient 3 (x * y) ≠ 0 := by
    simpa [x, y, formComplementSign] using formComplementSign_ne_zero (formComplement s)
  exact ⟨x, y, hx, hy, (exteriorFormBasis 3).ne_zero _, (exteriorFormBasis 3).ne_zero _, hxy⟩

end AnisotropicBarriers
