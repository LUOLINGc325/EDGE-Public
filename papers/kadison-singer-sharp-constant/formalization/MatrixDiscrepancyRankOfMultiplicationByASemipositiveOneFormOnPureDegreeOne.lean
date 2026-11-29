import MatrixDiscrepancyBigradedExteriorFormInterface
import MatrixDiscrepancyAnnihilatorExteriorQuotient
import Mathlib.LinearAlgebra.ExteriorAlgebra.OfAlternating
import Mathlib.LinearAlgebra.Matrix.Rank

open Matrix
open scoped BigOperators ComplexOrder

namespace AnisotropicBarriers

noncomputable section

private def holVectors (d : ℕ) : (Fin d → ℂ) →ₗ[ℂ] FormVectors d where
  toFun v := ∑ i, v i • Finsupp.single (dzLabel i) 1
  map_add' v w := by
    simp [Pi.add_apply, add_smul, Finset.sum_add_distrib]
  map_smul' c v := by
    simp [Pi.smul_apply, Finset.smul_sum, smul_smul, smul_eq_mul]

private theorem dzLabel_injective (d : ℕ) : Function.Injective (dzLabel (d := d)) := by
  intro i j h
  apply Fin.ext
  have h' := congrArg Fin.val h
  simp only [dzLabel] at h'
  omega

private theorem holVectors_at_dz {d : ℕ} (v : Fin d → ℂ) (j : Fin d) :
    holVectors d v (dzLabel j) = v j := by
  classical
  change (∑ i, v i • (Finsupp.single (dzLabel i) 1 : FormVectors d)) (dzLabel j) = v j
  simp [Finsupp.finsetSum_apply, Finsupp.smul_apply, Finsupp.single_apply,
    (dzLabel_injective d).eq_iff, mul_ite, Finset.sum_ite_eq']

private theorem holVectors_at_dbar {d : ℕ} (v : Fin d → ℂ) (j : Fin d) :
    holVectors d v (dbarLabel j) = 0 := by
  classical
  change (∑ i, v i • (Finsupp.single (dzLabel i) 1 : FormVectors d)) (dbarLabel j) = 0
  have h (i : Fin d) : dzLabel i ≠ dbarLabel j := by
    intro he
    have h' := congrArg Fin.val he
    simp only [dzLabel, dbarLabel] at h'
    omega
  simp [Finsupp.finsetSum_apply, Finsupp.smul_apply, Finsupp.single_apply, h]

private theorem iota_holVectors {d : ℕ} (v : Fin d → ℂ) :
    ExteriorAlgebra.ι ℂ (holVectors d v) = formAlpha v := by
  change ExteriorAlgebra.ι ℂ (∑ i, v i • (Finsupp.single (dzLabel i) 1 : FormVectors d)) = _
  rw [map_sum]
  simp only [map_smul, formAlpha, dz]

private theorem formAlpha_mem10 {d : ℕ} (v : Fin d → ℂ) : formAlpha v ∈ forms d 1 0 :=
  Submodule.sum_mem _ fun i _ => Submodule.smul_mem _ _ (dz_mem_forms i)

private def holForms (d : ℕ) : (Fin d → ℂ) →ₗ[ℂ] forms d 1 0 :=
  ((ExteriorAlgebra.ι ℂ).comp (holVectors d)).codRestrict _ fun v => by
    simpa [iota_holVectors] using formAlpha_mem10 v

private theorem holForms_val {d : ℕ} (v : Fin d → ℂ) : (holForms d v).val = formAlpha v :=
  iota_holVectors v

private def holFormsEquiv (d : ℕ) : (Fin d → ℂ) ≃ₗ[ℂ] forms d 1 0 :=
  LinearEquiv.ofBijective (holForms d) ⟨by
    intro x y h
    have h' := (ExteriorAlgebra.ι_inj ℂ _ _).mp (congrArg Subtype.val h)
    funext i
    simpa [holVectors_at_dz] using congrFun (congrArg DFunLike.coe h') (dzLabel i)
    , by
      intro x
      obtain ⟨v, hv⟩ := formAlpha_conj_surjective (formConj_mem_forms x.property)
      refine ⟨v, Subtype.ext ?_⟩
      rw [holForms_val]
      exact (formConj_involutive d).injective hv⟩

/-- Evaluate one exterior degree by an actual determinant of generator coordinates. -/
private def degreeReader {d : ℕ} (k : ℕ) (L : FormVectors d →ₗ[ℂ] (Fin k → ℂ)) :
    FormAlgebra d →ₗ[ℂ] ℂ :=
  ExteriorAlgebra.liftAlternating (fun n =>
    if h : n = k then h.symm ▸ (Matrix.detRowAlternating.compLinearMap L) else 0)

private theorem degreeReader_wedge {d k : ℕ} (L : FormVectors d →ₗ[ℂ] (Fin k → ℂ))
    (v : Fin k → FormVectors d) :
    degreeReader k L (ExteriorAlgebra.ιMulti ℂ k v) = (Matrix.of fun i => L (v i)).det := by
  simp [degreeReader, Matrix.det]
  rfl


private theorem dbarLabel_injective (d : ℕ) : Function.Injective (dbarLabel (d := d)) := by
  intro i j h
  apply Fin.ext
  have h' := congrArg Fin.val h
  simp only [dbarLabel] at h'
  omega

private theorem dzLabel_ne_dbarLabel {d : ℕ} (i j : Fin d) : dzLabel i ≠ dbarLabel j := by
  intro h
  have h' := congrArg Fin.val h
  simp only [dzLabel, dbarLabel] at h'
  omega

private def minorReadMap {d : ℕ} (i j k : Fin d) : FormVectors d →ₗ[ℂ] Fin 3 → ℂ :=
  LinearMap.pi ![Finsupp.lapply (dzLabel i), Finsupp.lapply (dbarLabel j),
    Finsupp.lapply (dzLabel k)]

private theorem readTriple {d : ℕ} (i j k b : Fin d) (u v : Fin d → ℂ) :
    degreeReader 3 (minorReadMap i j k) (formAlpha u * dbar b * formAlpha v) =
      if b = j then u i * v k - u k * v i else 0 := by
  have hW : ExteriorAlgebra.ιMulti ℂ 3
      ![holVectors d u, Finsupp.single (dbarLabel b) 1, holVectors d v] =
        formAlpha u * dbar b * formAlpha v := by
    simp [ExteriorAlgebra.ιMulti_succ_apply, ExteriorAlgebra.ιMulti_zero_apply,
      Matrix.vecTail, iota_holVectors, dbar, mul_assoc]
  rw [← hW, degreeReader_wedge]
  have hM :
      (Matrix.of fun m =>
        minorReadMap i j k (![holVectors d u, Finsupp.single (dbarLabel b) 1,
          holVectors d v] m)) =
        !![u i, 0, u k; 0, (if b = j then 1 else 0), 0; v i, 0, v k] := by
    ext a c
    fin_cases a <;> fin_cases c <;>
      simp [minorReadMap, LinearMap.pi_apply, holVectors_at_dz, holVectors_at_dbar,
        Finsupp.single_apply, (dbarLabel_injective d).eq_iff, dzLabel_ne_dbarLabel,
        (dzLabel_ne_dbarLabel _ _).symm]
  rw [hM, Matrix.det_fin_three]
  split_ifs <;> simp <;> ring

private theorem matrixForm_eq_colSum {d : ℕ} (H : Matrix (Fin d) (Fin d) ℂ) :
    matrixForm H = ∑ j, Complex.I • (formAlpha (H.col j) * dbar j) := by
  calc
    matrixForm H = ∑ a, ∑ b, Complex.I • (H a b • (dz a * dbar b)) := by
      simp [matrixForm, Finset.smul_sum]
    _ = ∑ b, ∑ a, Complex.I • (H a b • (dz a * dbar b)) := Finset.sum_comm
    _ = _ := by simp [formAlpha, Finset.sum_mul, smul_mul_assoc, Finset.smul_sum]

private theorem annihilator_minors {d : ℕ} (H : Matrix (Fin d) (Fin d) ℂ) (v : Fin d → ℂ)
    (h : matrixForm H * formAlpha v = 0) (i j k : Fin d) :
    H i j * v k = H k j * v i := by
  have h' := congrArg (degreeReader 3 (minorReadMap i j k)) h
  rw [matrixForm_eq_colSum, Finset.sum_mul, map_sum, map_zero] at h'
  simp only [smul_mul_assoc, map_smul, readTriple, smul_eq_mul, mul_ite, mul_zero] at h'
  rw [Finset.sum_ite_eq', ite_eq_left (Finset.mem_univ j)] at h'
  exact sub_eq_zero.mp ((mul_eq_zero.mp h').resolve_left Complex.I_ne_zero)


private theorem formAlpha_smul {d : ℕ} (a : ℂ) (v : Fin d → ℂ) :
    formAlpha (a • v) = a • formAlpha v := by
  simp only [← iota_holVectors, map_smul]

private theorem alpha_sq_zero {d : ℕ} (v : Fin d → ℂ) :
    formAlpha v * formAlpha v = 0 := by
  rw [← iota_holVectors]
  exact ExteriorAlgebra.ι_sq_zero _

private theorem dbar_alpha_anticomm {d : ℕ} (j : Fin d) (v : Fin d → ℂ) :
    dbar j * formAlpha v = -(formAlpha v * dbar j) := by
  rw [dbar, ← iota_holVectors]
  exact eq_neg_of_add_eq_zero_left (ExteriorAlgebra.ι_add_mul_swap _ _)

private theorem annihilator_colSpan {d : ℕ} (H : Matrix (Fin d) (Fin d) ℂ)
    (v : Fin d → ℂ) (hv : v ≠ 0) :
    matrixForm H * formAlpha v = 0 ↔ ∀ j, H.col j ∈ ℂ ∙ v := by
  constructor
  · intro h j
    obtain ⟨k, hk⟩ : ∃ k, v k ≠ 0 := by
      contrapose! hv
      funext i
      exact hv i
    apply Submodule.mem_span_singleton.mpr
    refine ⟨H k j / v k, ?_⟩
    funext i
    change (H k j / v k) * v i = H i j
    rw [div_mul_eq_mul_div]
    exact (div_eq_iff hk).mpr (annihilator_minors H v h i j k).symm
  · intro h
    rw [matrixForm_eq_colSum, Finset.sum_mul]
    apply Finset.sum_eq_zero
    intro j _
    obtain ⟨a, ha⟩ := Submodule.mem_span_singleton.mp (h j)
    rw [← ha, formAlpha_smul, smul_mul_assoc, smul_mul_assoc, smul_mul_assoc,
      mul_assoc, dbar_alpha_anticomm, mul_neg, ← mul_assoc, alpha_sq_zero,
      zero_mul, neg_zero, smul_zero, smul_zero]

private def holAnnihilator {d : ℕ} (H : Matrix (Fin d) (Fin d) ℂ) :
    Submodule ℂ (Fin d → ℂ) :=
  (thetaAnnihilator d 1 0 (matrixForm H)).comap (holForms d)

private theorem mem_holAnnihilator {d : ℕ} (H : Matrix (Fin d) (Fin d) ℂ) (v : Fin d → ℂ) :
    v ∈ holAnnihilator H ↔ matrixForm H * formAlpha v = 0 := by
  change matrixForm H * (holForms d v).val = 0 ↔ _
  rw [holForms_val]

private theorem col_ne_zero_of_ne_zero {d : ℕ} {H : Matrix (Fin d) (Fin d) ℂ} (h : H ≠ 0) :
    ∃ j, H.col j ≠ 0 := by
  contrapose! h
  ext i j
  exact congrFun (h j) i

private theorem span_col_le_span_of_ann {d : ℕ} (H : Matrix (Fin d) (Fin d) ℂ)
    (v : Fin d → ℂ) (hv : v ≠ 0) (h : v ∈ holAnnihilator H) :
    Submodule.span ℂ (Set.range H.col) ≤ ℂ ∙ v := by
  apply Submodule.span_le.mpr
  rintro _ ⟨j, rfl⟩
  exact (annihilator_colSpan H v hv).mp ((mem_holAnnihilator H v).mp h) j

private theorem singleCol_le_colSpan {d : ℕ} (H : Matrix (Fin d) (Fin d) ℂ) (j : Fin d) :
    ℂ ∙ H.col j ≤ Submodule.span ℂ (Set.range H.col) :=
  Submodule.span_mono (Set.singleton_subset_iff.mpr ⟨j, rfl⟩)

private theorem holAnnihilator_rankOne {d : ℕ} (H : Matrix (Fin d) (Fin d) ℂ)
    (j : Fin d) (hj : H.col j ≠ 0) (hrank : H.rank = 1) :
    holAnnihilator H = ℂ ∙ H.col j := by
  have hspan : ℂ ∙ H.col j = Submodule.span ℂ (Set.range H.col) := by
    apply Submodule.eq_of_le_of_finrank_le (singleCol_le_colSpan H j)
    rw [← Matrix.rank_eq_finrank_span_cols, hrank, finrank_span_singleton hj]
  apply le_antisymm
  · intro v hv
    by_cases hv0 : v = 0
    · simp [hv0]
    have hcol := span_col_le_span_of_ann H v hv0 hv
      (Submodule.subset_span (Set.mem_range_self j))
    obtain ⟨a, ha⟩ := Submodule.mem_span_singleton.mp hcol
    have hane : a ≠ 0 := by
      intro h
      exact hj (by simpa [h] using ha.symm)
    exact Submodule.mem_span_singleton.mpr
      ⟨a⁻¹, by rw [← ha, smul_smul, inv_mul_cancel₀ hane, one_smul]⟩
  · apply Submodule.span_le.mpr
    intro v hv
    rw [Set.mem_singleton_iff.mp hv]
    change H.col j ∈ holAnnihilator H
    rw [mem_holAnnihilator]
    apply (annihilator_colSpan H _ hj).mpr
    intro k
    rw [hspan]
    exact Submodule.subset_span (Set.mem_range_self k)

private theorem holAnnihilator_rankAboveOne {d : ℕ} (H : Matrix (Fin d) (Fin d) ℂ)
    (h : 1 < H.rank) : holAnnihilator H = ⊥ := by
  apply bot_unique
  intro v hv
  rw [Submodule.mem_bot]
  by_contra hv0
  have hle := Submodule.finrank_mono (span_col_le_span_of_ann H v hv0 hv)
  rw [← Matrix.rank_eq_finrank_span_cols, finrank_span_singleton hv0] at hle
  omega

private theorem holAnnihilator_dim {d : ℕ} (H : Matrix (Fin d) (Fin d) ℂ) (h : H ≠ 0) :
    Module.finrank ℂ (thetaAnnihilator d 1 0 (matrixForm H)) = if H.rank = 1 then 1 else 0 := by
  let E := holFormsEquiv d
  let A := thetaAnnihilator d 1 0 (matrixForm H)
  have heq : (holAnnihilator H).map E.toLinearMap = A := by
    ext x
    change (∃ v ∈ holAnnihilator H, E v = x) ↔ x ∈ A
    constructor
    · rintro ⟨v, hv, rfl⟩
      exact hv
    · intro hx
      refine ⟨E.symm x, ?_, E.apply_symm_apply x⟩
      change E (E.symm x) ∈ A
      simpa using hx
  change Module.finrank ℂ A = _
  rw [← heq, E.finrank_map_eq]
  obtain ⟨j, hj⟩ := col_ne_zero_of_ne_zero h
  by_cases hr : H.rank = 1
  · rw [ite_eq_left hr, holAnnihilator_rankOne H j hj hr, finrank_span_singleton hj]
  · have hle := Submodule.finrank_mono (singleCol_le_colSpan H j)
    rw [finrank_span_singleton hj, ← Matrix.rank_eq_finrank_span_cols] at hle
    rw [ite_eq_right hr, holAnnihilator_rankAboveOne H (by omega), finrank_bot]


private def formsConjugation (d p q : ℕ) : forms d p q ≃+ forms d q p where
  toFun x := ⟨formConj d x.val, formConj_mem_forms x.property⟩
  invFun x := ⟨formConj d x.val, formConj_mem_forms x.property⟩
  left_inv x := Subtype.ext (formConj_involutive d x.val)
  right_inv x := Subtype.ext (formConj_involutive d x.val)
  map_add' x y := Subtype.ext (map_add (formConj d) x.val y.val)

private theorem mem_conj_annihilator {d p q : ℕ} (Θ : FormAlgebra d)
    (hΘ : formConj d Θ = Θ) (x : forms d p q)
    (hx : x ∈ thetaAnnihilator d p q Θ) :
    formsConjugation d p q x ∈ thetaAnnihilator d q p Θ := by
  rw [thetaAnnihilator_mem] at hx ⊢
  change Θ * formConj d x.val = 0
  simpa only [map_mul, hΘ, map_zero] using congrArg (formConj d) hx

private def annihilatorConjugation {d p q : ℕ} (Θ : FormAlgebra d) (hΘ : formConj d Θ = Θ) :
    thetaAnnihilator d p q Θ ≃+ thetaAnnihilator d q p Θ where
  toFun x := ⟨formsConjugation d p q x.val, mem_conj_annihilator Θ hΘ x.val x.property⟩
  invFun x := ⟨formsConjugation d q p x.val, mem_conj_annihilator Θ hΘ x.val x.property⟩
  left_inv x := Subtype.ext (Subtype.ext (formConj_involutive d x.val.val))
  right_inv x := Subtype.ext (Subtype.ext (formConj_involutive d x.val.val))
  map_add' x y := Subtype.ext (map_add (formsConjugation d p q) x.val y.val)

private theorem finrank_eq_of_conjugation {V W : Type}
    [AddCommGroup V] [AddCommGroup W] [Module ℂ V] [Module ℂ W]
    (e : V ≃+ W) (he : ∀ (c : ℂ) x, e (c • x) = star c • e x) :
    Module.finrank ℂ V = Module.finrank ℂ W := by
  have h := lift_rank_eq_of_equiv_equiv (star : ℂ → ℂ) e
    (show Function.Bijective (star : ℂ → ℂ) from star_involutive.bijective) he
  simpa only [Module.finrank, Cardinal.toNat_lift] using congrArg Cardinal.toNat h

private theorem holForms_finrank (d : ℕ) : Module.finrank ℂ (forms d 1 0) = d := by
  rw [← (holFormsEquiv d).finrank_eq, Module.finrank_pi, Fintype.card_fin]

private theorem antiForms_finrank (d : ℕ) : Module.finrank ℂ (forms d 0 1) = d := by
  rw [← finrank_eq_of_conjugation (formsConjugation d 1 0), holForms_finrank]
  intro c x
  exact Subtype.ext (formConj_smul c x.val)

private theorem antiAnnihilator_finrank {d : ℕ} (H : Matrix (Fin d) (Fin d) ℂ)
    (hH : H.IsHermitian) (hn : H ≠ 0) :
    Module.finrank ℂ (thetaAnnihilator d 0 1 (matrixForm H)) = if H.rank = 1 then 1 else 0 := by
  have hreal : formConj d (matrixForm H) = matrixForm H := by
    rw [formConj_matrixForm, hH.eq]
  let e : thetaAnnihilator d 1 0 (matrixForm H) ≃+
      thetaAnnihilator d 0 1 (matrixForm H) := annihilatorConjugation (matrixForm H) hreal
  have heq (c : ℂ) (x : thetaAnnihilator d 1 0 (matrixForm H)) :
      e (c • x) = star c • e x := by
    apply Subtype.ext
    apply Subtype.ext
    exact formConj_smul c x.val.val
  have he := finrank_eq_of_conjugation
    (V := ↥(thetaAnnihilator d 1 0 (matrixForm H)))
    (W := ↥(thetaAnnihilator d 0 1 (matrixForm H))) e heq
  exact he.symm.trans (holAnnihilator_dim H hn)

private def pairReadMap {d : ℕ} (i j : Fin d) : FormVectors d →ₗ[ℂ] Fin 2 → ℂ :=
  LinearMap.pi ![Finsupp.lapply (dzLabel i), Finsupp.lapply (dbarLabel j)]

private theorem readPair {d : ℕ} (i j b : Fin d) (u : Fin d → ℂ) :
    degreeReader 2 (pairReadMap i j) (formAlpha u * dbar b) =
      if b = j then u i else 0 := by
  have hW : ExteriorAlgebra.ιMulti ℂ 2
      ![holVectors d u, Finsupp.single (dbarLabel b) 1] = formAlpha u * dbar b := by
    simp [ExteriorAlgebra.ιMulti_succ_apply, ExteriorAlgebra.ιMulti_zero_apply,
      Matrix.vecTail, iota_holVectors, dbar]
  rw [← hW, degreeReader_wedge]
  have hM : (Matrix.of fun m =>
      pairReadMap i j (![holVectors d u, Finsupp.single (dbarLabel b) 1] m)) =
      !![u i, 0; 0, if b = j then 1 else 0] := by
    ext a c
    fin_cases a <;> fin_cases c <;>
      simp [pairReadMap, LinearMap.pi_apply, holVectors_at_dz, holVectors_at_dbar,
        Finsupp.single_apply, (dbarLabel_injective d).eq_iff, dzLabel_ne_dbarLabel]
  rw [hM, Matrix.det_fin_two]
  split_ifs <;> simp

private theorem matrixForm_ne_zero {d : ℕ} (H : Matrix (Fin d) (Fin d) ℂ) (hH : H ≠ 0) :
    matrixForm H ≠ 0 := by
  intro h
  apply hH
  ext i j
  have h' := congrArg (degreeReader 2 (pairReadMap i j)) h
  rw [matrixForm_eq_colSum, map_sum, map_zero] at h'
  simp only [map_smul, readPair, smul_eq_mul, mul_ite, mul_zero] at h'
  rw [Finset.sum_ite_eq', ite_eq_left (Finset.mem_univ j)] at h'
  exact (mul_eq_zero.mp h').resolve_left Complex.I_ne_zero

private theorem scalarForms_eq_span (d : ℕ) : forms d 0 0 = ℂ ∙ (1 : FormAlgebra d) := by
  have hE : exteriorFormBasis d ∅ = 1 := by
    rw [exteriorFormBasis, ExteriorAlgebra.basis_apply_ofCard _ (n := 0) (by simp),
      ExteriorAlgebra.ιMulti_family, ExteriorAlgebra.ιMulti_zero_apply]
  have hEmpty (s : Finset (FormLabel d)) (hp : formHolomorphicDegree s = 0)
      (hq : formAntiholomorphicDegree s = 0) : s = ∅ := by
    have hp' := Finset.card_eq_zero.mp hp
    have hq' := Finset.card_eq_zero.mp hq
    apply Finset.eq_empty_iff_forall_notMem.mpr
    intro i hi
    rcases Nat.mod_two_eq_zero_or_one i.val with he | ho
    · have hmem : i ∈ s.filter (fun x : FormLabel d => x.val % 2 = 0) :=
        Finset.mem_filter.mpr ⟨hi, he⟩
      simp [hp'] at hmem
    · have hmem : i ∈ s.filter (fun x : FormLabel d => x.val % 2 = 1) :=
        Finset.mem_filter.mpr ⟨hi, ho⟩
      simp [hq'] at hmem
  unfold forms
  congr 1
  ext x
  constructor
  · rintro ⟨⟨s, hp, hq⟩, rfl⟩
    change exteriorFormBasis d s ∈ {1}
    rw [hEmpty s hp hq, hE]
    exact Set.mem_singleton _
  · intro hx
    have h := Set.mem_singleton_iff.mp hx
    subst x
    exact ⟨⟨∅, by simp [formHolomorphicDegree], by simp [formAntiholomorphicDegree]⟩, hE⟩

private theorem scalarAnnihilator_bot {d : ℕ} (Θ : FormAlgebra d) (hΘ : Θ ≠ 0) :
    thetaAnnihilator d 0 0 Θ = ⊥ := by
  apply bot_unique
  intro v hv
  rw [thetaAnnihilator_mem] at hv
  rw [Submodule.mem_bot]
  have hm : v.val ∈ ℂ ∙ (1 : FormAlgebra d) := (scalarForms_eq_span d).le v.property
  obtain ⟨c, hc⟩ := Submodule.mem_span_singleton.mp hm
  rw [← hc, mul_smul_comm, mul_one] at hv
  have hz : c = 0 := (smul_eq_zero.mp hv).resolve_right hΘ
  apply Subtype.ext
  simp [← hc, hz]


/-- For a nonzero semipositive Hermitian form, the pure lower quotients lose
one line exactly at rank one, and the scalar quotient has dimension one. -/
theorem lowerPureRank {d : ℕ} (H : Matrix (Fin d) (Fin d) ℂ)
    (hH : H.PosSemidef) (hn : H ≠ 0) :
    Module.finrank ℂ (quotientHR d 1 0 (matrixForm H)) = (if H.rank = 1 then d - 1 else d) ∧
    Module.finrank ℂ (quotientHR d 0 1 (matrixForm H)) = (if H.rank = 1 then d - 1 else d) ∧
    Module.finrank ℂ (quotientHR d 0 0 (matrixForm H)) = 1 := by
  let : Module.Finite ℂ (FormAlgebra d) := Module.Finite.of_basis (exteriorFormBasis d)
  have hx := (thetaAnnihilator d 1 0 (matrixForm H)).finrank_quotient_add_finrank
  rw [holForms_finrank, holAnnihilator_dim H hn] at hx
  have hy := (thetaAnnihilator d 0 1 (matrixForm H)).finrank_quotient_add_finrank
  rw [antiForms_finrank, antiAnnihilator_finrank H hH.isHermitian hn] at hy
  have hz := (thetaAnnihilator d 0 0 (matrixForm H)).finrank_quotient_add_finrank
  have hscalar : Module.finrank ℂ (forms d 0 0) = 1 := by
    rw [scalarForms_eq_span, finrank_span_singleton one_ne_zero]
  rw [hscalar, scalarAnnihilator_bot (matrixForm H) (matrixForm_ne_zero H hn),
    finrank_bot, Nat.add_zero] at hz
  refine ⟨?_, ?_, ?_⟩
  · change Module.finrank ℂ ((forms d 1 0) ⧸ thetaAnnihilator d 1 0 (matrixForm H)) = _
    split_ifs at hx ⊢ <;> omega
  · change Module.finrank ℂ ((forms d 0 1) ⧸ thetaAnnihilator d 0 1 (matrixForm H)) = _
    split_ifs at hy ⊢ <;> omega
  · unfold quotientHR
    rw [scalarAnnihilator_bot (matrixForm H) (matrixForm_ne_zero H hn)]
    exact hz


example :
    Module.finrank ℂ (quotientHR 1 1 0 (matrixForm (1 : Matrix (Fin 1) (Fin 1) ℂ))) = 0 := by
  simpa [Matrix.rank_one] using (lowerPureRank (1 : Matrix (Fin 1) (Fin 1) ℂ)
    Matrix.PosSemidef.one one_ne_zero).1

example :
    Module.finrank ℂ (quotientHR 2 0 1 (matrixForm (1 : Matrix (Fin 2) (Fin 2) ℂ))) = 2 := by
  simpa [Matrix.rank_one] using (lowerPureRank (1 : Matrix (Fin 2) (Fin 2) ℂ)
    Matrix.PosSemidef.one one_ne_zero).2.1


example :
    let v : Fin 2 → ℂ := ![1, 0]
    let H := Matrix.vecMulVec v (star v)
    Module.finrank ℂ (quotientHR 2 1 0 (matrixForm H)) = 1 ∧
    Module.finrank ℂ (quotientHR 2 0 1 (matrixForm H)) = 1 := by
  intro v H
  have hn : H ≠ 0 := by
    intro h
    have hh := congrFun (congrFun h (0 : Fin 2)) (0 : Fin 2)
    simpa [H, v, Matrix.vecMulVec_apply] using hh
  obtain ⟨j, hj⟩ := col_ne_zero_of_ne_zero hn
  have hge := Submodule.finrank_mono (singleCol_le_colSpan H j)
  rw [finrank_span_singleton hj, ← Matrix.rank_eq_finrank_span_cols] at hge
  have hr : H.rank = 1 := le_antisymm (Matrix.rank_vecMulVec_le v (star v)) hge
  obtain ⟨h₁, h₂, _⟩ := lowerPureRank H (Matrix.posSemidef_vecMulVec_self_star v) hn
  exact ⟨by simpa [hr] using h₁, by simpa [hr] using h₂⟩

end

end AnisotropicBarriers
