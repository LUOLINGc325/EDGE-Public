import MatrixDiscrepancySequentialWedgePrefixDefinitions
import MatrixDiscrepancyPerfectExteriorCoefficientPairing
import MatrixDiscrepancyConePreservingHyperplaneRestriction
import MatrixDiscrepancyClassicalHermitianLefschetzSign

open Matrix
open scoped BigOperators ComplexOrder

namespace AnisotropicBarriers

/-- The shifted mixed determinant for a positive multiple of the normal rank-one form
is the corresponding lower-dimensional mixed determinant, with the same factor. -/
theorem rankOnePrefixPolynomial_value {n : ℕ} (U : LiRestrictionFrame n)
    (T : List (matrixModel (Fin (n+1)))) (H : matrixModel (Fin (n+1)))
    (c : ℝ) (hH : H.val = (c : ℂ) • U.normalForm.val)
    (A : Matrix (Fin (n+1)) (Fin (n+1)) ℂ) :
    coordinateEval A (liPrefixPolynomial (T ++ [H])) =
      (c : ℂ) * coordinateEval (U.compress A) (liPrefixPolynomial (T.map U.hermitian)) := by
  rw [liPrefixPolynomial_snoc, hH, directional_smul_direction]
  simp only [coordinateEval, map_mul, MvPolynomial.eval_C]
  exact congrArg ((c : ℂ) * ·) (U.prefix_derivative T A)

/-- The exterior-normalized prefix values agree with the precise same positive factor. -/
theorem rankOnePrefixValue {n : ℕ} (U : LiRestrictionFrame n)
    (T : List (matrixModel (Fin (n+1)))) (hT : T.length ≤ n)
    (H : matrixModel (Fin (n+1))) (c : ℝ)
    (hH : H.val = (c : ℂ) • U.normalForm.val)
    (A : matrixModel (Fin (n+1))) :
    liPrefixValue (T ++ [H]) A = (c : ℂ) * liPrefixValue (T.map U.hermitian) (U.hermitian A) := by
  have hp := rankOnePrefixPolynomial_value U T H c hH A.val
  change coordinateEval A.val (liPrefixPolynomial (T ++ [H])) =
    (c : ℂ) * coordinateEval (U.hermitian A).val (liPrefixPolynomial (T.map U.hermitian)) at hp
  rw [liPrefixPolynomial_value _ (by simp; omega),
    liPrefixPolynomial_value _ (by simpa using hT)] at hp
  exact hp

/-- The normal form restricts to zero on its own complementary hyperplane. -/
theorem rankOneNormal_compress_zero {n : ℕ} (U : LiRestrictionFrame n) :
    U.compress U.normalForm.val = 0 := by
  change (U.matrixᴴ * U.normalForm.val * U.matrix).submatrix Fin.succ Fin.succ = 0
  rw [U.normalForm_adapted]
  change (Matrix.single 0 0 (1 : ℂ)).submatrix Fin.succ Fin.succ = 0
  ext i j
  simp [Ne.symm (Fin.succ_ne_zero i)]

end AnisotropicBarriers

open Matrix
open scoped BigOperators
namespace AnisotropicBarriers.RankOneRestriction
noncomputable section
def formLabelSplit (d : ℕ) : FormLabel d ≃ Fin d ⊕ Fin d where
  toFun a :=
    if a.val % 2 = 0 then Sum.inl ⟨a.val/2, by omega⟩
    else Sum.inr ⟨a.val/2, by omega⟩
  invFun := Sum.elim dzLabel dbarLabel
  left_inv a := by
    by_cases ha : a.val % 2 = 0 <;> simp only [ha, ite_true, ite_false, Sum.elim_inl, Sum.elim_inr]
    all_goals apply Fin.ext; simp only [dzLabel, dbarLabel]; omega
  right_inv a := by
    cases a with
    | inl i =>
      have h : (2*i.val)%2 = 0 := by omega
      simp only [Sum.elim_inl, dzLabel, h, ite_true, Sum.inl.injEq]
      apply Fin.ext
      simp only
      omega
    | inr i =>
      have h : ¬ (2*i.val+1)%2 = 0 := by omega
      simp only [Sum.elim_inr, dbarLabel, h, ite_false, Sum.inr.injEq]
      apply Fin.ext
      simp only
      omega

theorem formLabelSplit_dz {d : ℕ} (i : Fin d) : formLabelSplit d (dzLabel i) = Sum.inl i :=
  (formLabelSplit d).apply_symm_apply (Sum.inl i)

theorem formLabelSplit_dbar {d : ℕ} (i : Fin d) : formLabelSplit d (dbarLabel i) = Sum.inr i :=
  (formLabelSplit d).apply_symm_apply (Sum.inr i)

def holVector {d : ℕ} (i : Fin d) : FormVectors d := Finsupp.single (dzLabel i) 1
def antiVector {d : ℕ} (i : Fin d) : FormVectors d := Finsupp.single (dbarLabel i) 1

def onVectors {d e : ℕ} (C : Matrix (Fin e) (Fin d) ℂ) :
    FormVectors d →ₗ[ℂ] FormVectors e :=
  (Finsupp.basisSingleOne : Module.Basis (FormLabel d) ℂ (FormVectors d)).constr ℂ fun j =>
    Sum.elim (fun i => ∑ a, C a i • holVector a)
      (fun i => ∑ a, star (C a i) • antiVector a) (formLabelSplit d j)

theorem onVectors_hol {d e : ℕ} (C : Matrix (Fin e) (Fin d) ℂ) (i : Fin d) :
    onVectors C (holVector i) = ∑ a, C a i • holVector a := by
  change onVectors C ((Finsupp.basisSingleOne : Module.Basis (FormLabel d) ℂ
    (FormVectors d)) (dzLabel i)) = _
  simp only [onVectors, Module.Basis.constr_basis, formLabelSplit_dz, Sum.elim_inl]

theorem onVectors_anti {d e : ℕ} (C : Matrix (Fin e) (Fin d) ℂ) (i : Fin d) :
    onVectors C (antiVector i) = ∑ a, star (C a i) • antiVector a := by
  change onVectors C ((Finsupp.basisSingleOne : Module.Basis (FormLabel d) ℂ
    (FormVectors d)) (dbarLabel i)) = _
  simp only [onVectors, Module.Basis.constr_basis, formLabelSplit_dbar, Sum.elim_inr]

theorem onVectors_ext {d e : ℕ} {F G : FormVectors d →ₗ[ℂ] FormVectors e}
    (hH : ∀ i, F (holVector i) = G (holVector i))
    (hA : ∀ i, F (antiVector i) = G (antiVector i)) : F = G := by
  apply (Finsupp.basisSingleOne : Module.Basis (FormLabel d) ℂ (FormVectors d)).ext
  intro j
  obtain ⟨s, rfl⟩ := (formLabelSplit d).symm.surjective j
  cases s with
  | inl i => exact hH i
  | inr i => exact hA i

theorem onVectors_one (d : ℕ) :
    onVectors (1 : Matrix (Fin d) (Fin d) ℂ) = LinearMap.id := by
  apply onVectors_ext
  · intro i
    rw [onVectors_hol]
    simp [Matrix.one_apply]
  · intro i
    rw [onVectors_anti]
    simp [Matrix.one_apply, apply_ite]

theorem onVectors_comp {d e f : ℕ} (C : Matrix (Fin f) (Fin e) ℂ) (D : Matrix (Fin e) (Fin d) ℂ) :
    (onVectors C).comp (onVectors D) = onVectors (C*D) := by
  apply onVectors_ext
  · intro i
    simp only [LinearMap.comp_apply, onVectors_hol, map_sum, map_smul, Finset.smul_sum,
      smul_smul, Matrix.mul_apply, Finset.sum_smul]
    rw [Finset.sum_comm]
    exact Finset.sum_congr rfl fun a _ =>
      Finset.sum_congr rfl fun b _ => by rw [mul_comm]
  · intro i
    simp only [LinearMap.comp_apply, onVectors_anti, map_sum, map_smul, Finset.smul_sum,
      smul_smul, Matrix.mul_apply, star_sum, star_mul, Finset.sum_smul]
    rw [Finset.sum_comm]

/-- The algebra map for the complex coframe change and its conjugate. -/
def pull {d e : ℕ} (C : Matrix (Fin e) (Fin d) ℂ) :
    FormAlgebra d →ₐ[ℂ] FormAlgebra e := ExteriorAlgebra.map (onVectors C)

theorem pull_dz {d e : ℕ} (C : Matrix (Fin e) (Fin d) ℂ) (i : Fin d) :
    pull C (dz i) = ∑ a, C a i • dz a := by
  change ExteriorAlgebra.map _ (ExteriorAlgebra.ι ℂ (holVector i)) = _
  rw [ExteriorAlgebra.map_apply_ι, onVectors_hol, map_sum]
  simp only [map_smul, holVector, dz]

theorem pull_dbar {d e : ℕ} (C : Matrix (Fin e) (Fin d) ℂ) (i : Fin d) :
    pull C (dbar i) = ∑ a, star (C a i) • dbar a := by
  change ExteriorAlgebra.map _ (ExteriorAlgebra.ι ℂ (antiVector i)) = _
  rw [ExteriorAlgebra.map_apply_ι, onVectors_anti, map_sum]
  simp only [map_smul, antiVector, dbar]

theorem pull_leftInverse {d e : ℕ} {C : Matrix (Fin e) (Fin d) ℂ} {D : Matrix (Fin d) (Fin e) ℂ}
    (h : D*C = 1) : Function.LeftInverse (pull D) (pull C) := by
  apply ExteriorAlgebra.leftInverse_map_iff.mpr
  have he : (onVectors D).comp (onVectors C) = LinearMap.id := by
    rw [onVectors_comp, h, onVectors_one]
  exact DFunLike.congr_fun he

theorem pull_label_mem {d e : ℕ} (C : Matrix (Fin e) (Fin d) ℂ) (j : FormLabel d) :
    pull C (labelGenerator j) ∈
      forms e (if j.val % 2 = 0 then 1 else 0) (if j.val % 2 = 1 then 1 else 0) := by
  obtain ⟨s, rfl⟩ := (formLabelSplit d).symm.surjective j
  cases s with
  | inl i =>
    change pull C (dz i) ∈
      forms e (if (dzLabel i).val % 2 = 0 then 1 else 0)
        (if (dzLabel i).val % 2 = 1 then 1 else 0)
    rw [pull_dz]
    have h : (dzLabel i).val % 2 = 0 := by simp [dzLabel]
    simp only [h, ite_true, Nat.zero_ne_one, ite_false]
    exact Submodule.sum_mem _ fun a _ => Submodule.smul_mem _ _ (dz_mem_forms a)
  | inr i =>
    change pull C (dbar i) ∈
      forms e (if (dbarLabel i).val % 2 = 0 then 1 else 0)
        (if (dbarLabel i).val % 2 = 1 then 1 else 0)
    rw [pull_dbar]
    have h : (dbarLabel i).val % 2 = 1 := by simp [dbarLabel, Nat.add_mod]
    simp only [h, Nat.one_ne_zero, ite_false, ite_true]
    exact Submodule.sum_mem _ fun a _ => Submodule.smul_mem _ _ (dbar_mem_forms a)

theorem pull_prod_mem {d e : ℕ} (C : Matrix (Fin e) (Fin d) ℂ)
    (s : List (FormLabel d)) :
    (s.map fun i => pull C (labelGenerator i)).prod ∈
      forms e (s.countP fun i => decide (i.val % 2 = 0))
        (s.countP fun i => decide (i.val % 2 = 1)) := by
  induction s with
  | nil =>
    let ω : forms e 1 1 := ⟨0,Submodule.zero_mem _⟩
    simpa using formPower11_mem ω 0
  | cons i s ih =>
    have h := wedge_mem_forms (pull_label_mem C i) ih
    simp only [List.map_cons, List.prod_cons, List.countP_cons]
    by_cases h0 : i.val % 2 = 0 <;> by_cases h1 : i.val % 2 = 1 <;>
      simpa [h0, h1, Nat.add_comm] using h

theorem countP_sort {d : ℕ} (s : Finset (FormLabel d))
    (f : FormLabel d → Prop) [DecidablePred f] :
    (s.sort (· ≤ ·)).countP (fun j => decide (f j)) = (s.filter f).card := by
  rw [List.countP_eq_length_filter, ← Finset.length_sort (r := (· ≤ ·))]
  apply List.Perm.length_eq
  apply (List.perm_ext_iff_of_nodup ((s.sort_nodup (· ≤ ·)).filter _)
    ((s.filter f).sort_nodup (· ≤ ·))).mpr
  simp

theorem pull_basis {d e : ℕ} (C : Matrix (Fin e) (Fin d) ℂ)
    (s : Finset (FormLabel d)) :
    pull C (exteriorFormBasis d s) ∈
      forms e (formHolomorphicDegree s) (formAntiholomorphicDegree s) := by
  have he : exteriorFormBasis d s = ((s.sort (· ≤ ·)).map labelGenerator).prod := by
    rw [exteriorFormBasis, ExteriorAlgebra.basis_apply_ofCard _ (n := s.card) rfl,
      ExteriorAlgebra.ιMulti_family, ExteriorAlgebra.ιMulti_apply, List.ofFn_eq_map,
      Set.powersetCard.ofFinEmbEquiv_symm_apply]
    rw [← Finset.listMap_orderEmbOfFin_finRange s rfl, List.map_map]
    rfl
  rw [he, map_list_prod, List.map_map]
  simpa only [Function.comp_def, countP_sort, formHolomorphicDegree, formAntiholomorphicDegree]
    using pull_prod_mem C (s.sort (· ≤ ·))

theorem pull_mem {d e p q : ℕ} (C : Matrix (Fin e) (Fin d) ℂ) {x : FormAlgebra d}
    (hx : x ∈ forms d p q) : pull C x ∈ forms e p q := by
  induction hx using Submodule.span_induction with
  | mem x hx =>
    obtain ⟨⟨s, hs, ht⟩, rfl⟩ := hx
    simpa only [hs, ht] using pull_basis C s
  | zero => simp
  | add u v hu hv ihu ihv => rw [map_add]; exact Submodule.add_mem _ ihu ihv
  | smul a u hu ih => rw [map_smul]; exact Submodule.smul_mem _ a ih


theorem pull_comp {d e f : ℕ} (C : Matrix (Fin f) (Fin e) ℂ) (D : Matrix (Fin e) (Fin d) ℂ)
    (x : FormAlgebra d) : pull C (pull D x) = pull (C * D) x := by
  change ((ExteriorAlgebra.map (onVectors C)).comp (ExteriorAlgebra.map (onVectors D))) x = _
  rw [ExteriorAlgebra.map_comp_map, onVectors_comp]
  rfl

theorem pull_conj {d e : ℕ} (C : Matrix (Fin e) (Fin d) ℂ) (x : FormAlgebra d) :
    pull C (formConj d x) = formConj e (pull C x) := by
  have h (j : FormLabel d) : pull C (formConj d (labelGenerator j)) = formConj e (pull C (labelGenerator j)) := by
    obtain ⟨k,rfl⟩ := (formLabelSplit d).symm.surjective j
    cases k with
    | inl i =>
      change pull C (formConj d (dz i)) = formConj e (pull C (dz i))
      simp [formConj_dz,pull_dz,pull_dbar,formConj_smul]
    | inr i =>
      change pull C (formConj d (dbar i)) = formConj e (pull C (dbar i))
      simp [formConj_dbar,pull_dz,pull_dbar,formConj_smul]
  rw [← (exteriorFormBasis d).sum_repr x]
  simp only [map_sum,map_smul,formConj_smul]
  apply Finset.sum_congr rfl
  intro s _
  congr 1
  rw [← maskedLabels_product]
  simp only [map_list_prod,List.map_ofFn]
  congr 1
  apply congrArg List.ofFn
  funext i
  by_cases hi : i ∈ s <;> simp [Function.comp_def,maskedLabel,hi,h]

theorem pull_matrix {d e : ℕ} (C : Matrix (Fin e) (Fin d) ℂ) (M : Matrix (Fin d) (Fin d) ℂ) :
    pull C (matrixForm M) = matrixForm (C * M * Cᴴ) := by
  simp only [matrixForm,map_smul,map_sum,map_mul,pull_dz,pull_dbar,
    Finset.sum_mul, Finset.mul_sum, smul_mul_smul_comm, Matrix.mul_apply,
    Matrix.conjTranspose_apply, Finset.sum_smul, Finset.smul_sum, smul_smul]
  let G (a b : Fin d) (t u : Fin e) := (Complex.I * M a b * (C t a * star (C u b))) • (dz t * dbar u)
  change (∑ a, ∑ b, ∑ u, ∑ t, G a b t u) = _
  calc
    _ = ∑ a, ∑ b, ∑ t, ∑ u, G a b t u := Finset.sum_congr rfl fun a _ => Finset.sum_congr rfl fun b _ => Finset.sum_comm
    _ = ∑ a, ∑ t, ∑ b, ∑ u, G a b t u := Finset.sum_congr rfl fun a _ => Finset.sum_comm
    _ = ∑ t, ∑ a, ∑ b, ∑ u, G a b t u := Finset.sum_comm
    _ = ∑ t, ∑ a, ∑ u, ∑ b, G a b t u := Finset.sum_congr rfl fun t _ => Finset.sum_congr rfl fun a _ => Finset.sum_comm
    _ = ∑ t, ∑ u, ∑ a, ∑ b, G a b t u := Finset.sum_congr rfl fun t _ => Finset.sum_comm
    _ = ∑ t, ∑ u, ∑ b, ∑ a, G a b t u := Finset.sum_congr rfl fun t _ => Finset.sum_congr rfl fun u _ => Finset.sum_comm
    _ = _ := by simp [G,mul_left_comm,mul_assoc]

end
end AnisotropicBarriers.RankOneRestriction

open Matrix
open scoped BigOperators ComplexOrder
namespace AnisotropicBarriers.RankOneRestriction
noncomputable section
private def drop (n : ℕ) : Matrix (Fin n) (Fin (n+1)) ℂ :=
  (1 : Matrix (Fin (n+1)) (Fin (n+1)) ℂ).submatrix Fin.succ id

private theorem dropHol0 (n : ℕ) : onVectors (drop n) (holVector 0) = 0 := by
  simp [onVectors_hol,drop]
private theorem dropAnti0 (n : ℕ) : onVectors (drop n) (antiVector 0) = 0 := by
  simp [onVectors_anti,drop]
private theorem dropHolSucc {n : ℕ} (i : Fin n) :
    onVectors (drop n) (holVector i.succ) = holVector i := by
  simp [onVectors_hol,drop,Matrix.one_apply]
private theorem dropAntiSucc {n : ℕ} (i : Fin n) :
    onVectors (drop n) (antiVector i.succ) = antiVector i := by
  simp [onVectors_anti,drop,Matrix.one_apply,apply_ite]
private theorem liftHol {n : ℕ} (i : Fin n) :
    onVectors (drop n)ᴴ (holVector i) = holVector i.succ := by
  simp [onVectors_hol,drop,Matrix.one_apply]
private theorem liftAnti {n : ℕ} (i : Fin n) :
    onVectors (drop n)ᴴ (antiVector i) = antiVector i.succ := by
  simp [onVectors_anti,drop,Matrix.one_apply]

private theorem holoeq {d : ℕ} (i j : Fin d) : dzLabel i = dzLabel j ↔ i = j :=
  ⟨fun h => by have := congrArg (formLabelSplit d) h; simpa only [formLabelSplit_dz,Sum.inl.injEq] using this, congrArg _⟩
private theorem antieq {d : ℕ} (i j : Fin d) : dbarLabel i = dbarLabel j ↔ i = j :=
  ⟨fun h => by have := congrArg (formLabelSplit d) h; simpa only [formLabelSplit_dbar,Sum.inr.injEq] using this, congrArg _⟩
private theorem holAnti {d : ℕ} (i j : Fin d) : dzLabel i ≠ dbarLabel j := by
  intro h
  have := congrArg (formLabelSplit d) h
  simp only [formLabelSplit_dz,formLabelSplit_dbar,reduceCtorEq] at this

private theorem drop_kernel {n : ℕ} (x : FormAlgebra (n+1)) :
    pull (drop n) x = 0 ↔ (dz 0 * dbar 0) * x = 0 := by
  let a := holVector (0 : Fin (n+1))
  let b := antiVector (0 : Fin (n+1))
  let f : Module.Dual ℂ (FormVectors (n+1)) := Finsupp.lapply (dzLabel 0)
  let g : Module.Dual ℂ (FormVectors (n+1)) := Finsupp.lapply (dbarLabel 0)
  have dec : (onVectors (drop n)ᴴ).comp (onVectors (drop n)) =
      LinearMap.id - f.smulRight a - g.smulRight b := by
    apply onVectors_ext
    · intro i
      cases i using Fin.cases with
      | zero =>
        rw [LinearMap.comp_apply,dropHol0,map_zero]
        simp [f,g,a,b,holVector,antiVector,holAnti]
      | succ j =>
        rw [LinearMap.comp_apply,dropHolSucc,liftHol]
        simp [f,g,a,b,holVector,antiVector,holoeq,holAnti]
    · intro i
      cases i using Fin.cases with
      | zero =>
        rw [LinearMap.comp_apply,dropAnti0,map_zero]
        simp [f,g,a,b,holVector,antiVector, holAnti]
      | succ j =>
        rw [LinearMap.comp_apply,dropAntiSucc,liftAnti]
        simp [f,g,a,b,holVector,antiVector,antieq,fun i j => Ne.symm (holAnti i j)]
  apply hyperplane_map_zero_iff a b f g (onVectors (drop n)) (onVectors (drop n)ᴴ)
    (dropHol0 n) (dropAnti0 n) (by simp [a,f,holVector]) (by simp [a,g,holVector,holAnti])
    (by simp [b,g,antiVector]) (fun v => LinearMap.congr_fun dec v)

private theorem drop_adapted {n : ℕ} (U : LiRestrictionFrame n) :
    drop n * U.matrixᴴ = U.tailᴴ := by
  ext i j
  simp [drop, LiRestrictionFrame.tail, Matrix.mul_apply,Matrix.one_apply,ite_mul,Matrix.conjTranspose_apply]

/-- The pullback in the complementary orthonormal coordinates. -/
def restrict {n : ℕ} (U : LiRestrictionFrame n) := pull U.tailᴴ

theorem restrict_matrix {n : ℕ} (U : LiRestrictionFrame n) (M : Matrix (Fin (n+1)) (Fin (n+1)) ℂ) :
    restrict U (matrixForm M) = matrixForm (U.compress M) := by
  rw [restrict,pull_matrix,Matrix.conjTranspose_conjTranspose,U.compress_eq]

theorem restrict_section {n : ℕ} (U : LiRestrictionFrame n) (x : FormAlgebra n) :
    restrict U (pull U.tail x) = x := pull_leftInverse U.tail_isometry x

private theorem matrixForm_single00 (n : ℕ) :
    matrixForm (Matrix.single (0:Fin (n+1)) 0 1) = Complex.I • (dz 0 * dbar 0) := by
  simp [matrixForm,Matrix.single_apply,ite_smul,Fin.sum_univ_succ,fun i => Ne.symm (Fin.succ_ne_zero i)]

theorem restrict_kernel {n : ℕ} (U : LiRestrictionFrame n) (H : matrixModel (Fin (n+1)))
    {c : ℝ} (hc : 0 < c) (hH : H.val = (c : ℂ) • U.normalForm.val) (x : FormAlgebra (n+1)) :
    restrict U x = 0 ↔ matrixForm H.val * x = 0 := by
  have he : U.matrixᴴ * U.normalForm.val * U.matrix = Matrix.single 0 0 1 := U.normalForm_adapted
  have hn : pull U.matrixᴴ (matrixForm U.normalForm.val) = Complex.I • (dz 0 * dbar 0) := by
    rw [pull_matrix,Matrix.conjTranspose_conjTranspose,he,matrixForm_single00]
  have hinj := (pull_leftInverse (show U.matrix * U.matrixᴴ = 1 from U.right)).injective
  have hzero (z : FormAlgebra (n+1)) : pull U.matrixᴴ z = 0 ↔ z = 0 := by
    simpa only [map_zero] using (show pull U.matrixᴴ z = pull U.matrixᴴ 0 ↔ z = 0 from hinj.eq_iff)
  rw [restrict,← drop_adapted,← pull_comp,drop_kernel,← hzero (matrixForm H.val * x),
    map_mul,hH,matrixForm_smul,map_smul,hn,smul_mul_assoc,smul_mul_assoc]
  simp [Complex.I_ne_zero,hc.ne']

end
end AnisotropicBarriers.RankOneRestriction

open Matrix
open scoped BigOperators ComplexOrder
namespace AnisotropicBarriers.RankOneRestriction
noncomputable section
private theorem top_separates {n : ℕ} {x : FormAlgebra n} (hx : x ∈ forms n n n)
    (hz : formTopCoefficient n x = 0) : x = 0 := by
  apply (exteriorFormBasis n).repr.injective
  ext s
  rw [map_zero, Finsupp.zero_apply]
  by_cases hs : s = Finset.univ
  · subst s
    simpa [formTopCoefficient,formTopVolume_coordinate,smul_eq_mul,Complex.I_ne_zero] using hz
  apply forms_coeff_zero hx
  by_contra! hb
  have hcount := s.card_filter_add_card_filter_not (fun i => i.val % 2 = 0)
  have he (i : FormLabel n) : (i.val % 2 ≠ 0) ↔ i.val % 2 = 1 := by omega
  simp only [he] at hcount
  change formHolomorphicDegree s + formAntiholomorphicDegree s = s.card at hcount
  apply hs
  apply Finset.eq_of_subset_of_card_le (Finset.subset_univ _)
  simp [FormLabel]
  omega

theorem restrict_top {n : ℕ} (U : LiRestrictionFrame n) (H : matrixModel (Fin (n+1))) {c : ℝ}
    (hc : 0 < c) (hH : H.val = (c : ℂ) • U.normalForm.val)
    (z : FormAlgebra (n+1)) (hz : z ∈ forms (n+1) n n) :
    formTopCoefficient (n+1) (matrixForm H.val * z) = (c : ℂ) * formTopCoefficient n (restrict U z) := by
  let A : matrixModel (Fin (n+1)) := ⟨1,Matrix.isHermitian_one⟩
  let P := matrixForm A.val ^ n
  have hP : P ∈ forms (n+1) n n := formPower11_mem ⟨matrixForm A.val,matrixForm_mem_forms _⟩ n
  have hI : U.compress A.val = 1 := by
    rw [U.compress_eq]
    change U.tailᴴ * 1 * U.tail = 1
    rw [Matrix.mul_one,U.tail_isometry]
  have hRP : restrict U P = matrixForm (1 : Matrix (Fin n) (Fin n) ℂ) ^ n := by
    change restrict U (matrixForm A.val ^ n) = _
    rw [map_pow,restrict_matrix,hI]
  have htop : formTopCoefficient n (restrict U P) = (n.factorial : ℂ) := by rw [hRP,formDeterminant]; simp
  have hn : (n.factorial : ℂ) ≠ 0 := Nat.cast_ne_zero.mpr (Nat.factorial_ne_zero n)
  have hcal : formTopCoefficient (n+1) (matrixForm H.val * P) = (c : ℂ) * n.factorial := by
    have h := rankOnePrefixValue U [] (Nat.zero_le _) H c hH A
    simp only [List.nil_append,List.map_nil,liPrefixValue_empty] at h
    change liPrefixValue [H] A = (c : ℂ) * (U.compress A.val).det at h
    rw [hI,Matrix.det_one,mul_one] at h
    have hratio : formTopCoefficient (n+1) (matrixForm H.val * P) / (n.factorial : ℂ) = c := by
      simpa [liPrefixValue,wedgeValue,wedgePrefix,P] using h
    exact (div_eq_iff hn).mp hratio
  let t := formTopCoefficient n (restrict U z) / (n.factorial : ℂ)
  have hzero : restrict U (z - t • P) = 0 := by
    apply top_separates (pull_mem _ (Submodule.sub_mem _ hz (Submodule.smul_mem _ t hP)))
    change formTopCoefficient n (restrict U (z - t • P)) = 0
    rw [map_sub,map_smul,map_sub,map_smul,htop,smul_eq_mul]
    simp [t,hn]
  have hs := (restrict_kernel U H hc hH _).mp hzero
  rw [mul_sub,mul_smul_comm,sub_eq_zero] at hs
  rw [hs,map_smul,hcal,smul_eq_mul]
  dsimp [t]
  field_simp

end
end AnisotropicBarriers.RankOneRestriction

open Matrix
open scoped BigOperators ComplexOrder
namespace AnisotropicBarriers.RankOneRestriction
noncomputable section
variable {n p q : ℕ}
def grade (U : LiRestrictionFrame n) (p q : ℕ) : forms (n+1) p q →ₗ[ℂ] forms n p q where
  toFun x := ⟨restrict U x.val,pull_mem U.tailᴴ x.property⟩
  map_add' _ _ := Subtype.ext (map_add _ _ _)
  map_smul' _ _ := Subtype.ext (map_smul _ _ _)

theorem grade_surjective (U : LiRestrictionFrame n) : Function.Surjective (grade U p q) := by
  intro x
  exact ⟨⟨pull U.tail x.val,pull_mem U.tail x.property⟩,Subtype.ext (restrict_section U x.val)⟩

variable (U : LiRestrictionFrame n) (H : matrixModel (Fin (n+1))) {c : ℝ} (hc : 0 < c)
  (hH : H.val = (c:ℂ) • U.normalForm.val) (Θ : FormAlgebra (n+1))

include hc hH

theorem ann_iff (x : forms (n+1) p q) :
    x ∈ thetaAnnihilator (n+1) p q (matrixForm H.val * Θ) ↔
      grade U p q x ∈ thetaAnnihilator n p q (restrict U Θ) := by
  change (matrixForm H.val * Θ) * x.val = 0 ↔ restrict U Θ * restrict U x.val = 0
  rw [mul_assoc,← map_mul,restrict_kernel U H hc hH]

def quotientMap : quotientHR (n+1) p q (matrixForm H.val * Θ) →ₗ[ℂ] quotientHR n p q (restrict U Θ) :=
  (thetaAnnihilator _ _ _ _).mapQ _ (grade U p q) (fun x hx => (ann_iff U H hc hH Θ x).mp hx)

def quotientEquiv : quotientHR (n+1) p q (matrixForm H.val * Θ) ≃ₗ[ℂ] quotientHR n p q (restrict U Θ) :=
  LinearEquiv.ofBijective (quotientMap U H hc hH Θ) (by
    constructor
    · apply LinearMap.ker_eq_bot.mp
      apply le_antisymm _ bot_le
      intro x
      induction x using Submodule.Quotient.induction_on with
      | _ x =>
        change Submodule.Quotient.mk (grade U p q x) = (0 : quotientHR n p q (restrict U Θ)) →
          (Submodule.Quotient.mk x : quotientHR (n+1) p q (matrixForm H.val * Θ)) = 0
        rw [Submodule.Quotient.mk_eq_zero,Submodule.Quotient.mk_eq_zero]
        exact (ann_iff U H hc hH Θ x).mpr
    · intro y
      induction y using Submodule.Quotient.induction_on with
      | _ y =>
        obtain ⟨x,rfl⟩ := grade_surjective U y
        exact ⟨Submodule.Quotient.mk x,rfl⟩)

@[simp] theorem quotientEquiv_mk (x : forms (n+1) p q) :
    quotientEquiv U H hc hH Θ (Submodule.Quotient.mk x) = Submodule.Quotient.mk (grade U p q x) := rfl

theorem primitive_iff {r : ℕ} (C : forms (n+1) r r) (w : forms (n+1) 1 1)
    (x : quotientHR (n+1) p q (matrixForm H.val * Θ)) :
    x ∈ quotientMixedPrimitive (matrixForm H.val * Θ) C w ↔
      quotientEquiv U H hc hH Θ x ∈ quotientMixedPrimitive (restrict U Θ) (grade U r r C) (grade U 1 1 w) := by
  induction x using Submodule.Quotient.induction_on with
  | _ x =>
    rw [quotientEquiv_mk, quotientMixedPrimitive_mk, quotientMixedPrimitive_mk]
    change matrixForm H.val * Θ * C.val * w.val * x.val = 0 ↔
      restrict U Θ * restrict U C.val * restrict U w.val * restrict U x.val = 0
    simp only [← map_mul,restrict_kernel U H hc hH, mul_assoc]

end
end AnisotropicBarriers.RankOneRestriction

open Matrix
open scoped BigOperators
namespace AnisotropicBarriers.RankOneRestriction
noncomputable section
variable {n p q a b : ℕ}

theorem real_restrict (U : LiRestrictionFrame n) {x : FormAlgebra (n+1)} (hx : formConj (n+1) x = x) :
    formConj n (restrict U x) = restrict U x := (pull_conj U.tailᴴ x).symm.trans (congrArg (restrict U) hx)

theorem pairing (U : LiRestrictionFrame n) (H : matrixModel (Fin (n+1))) {c : ℝ}
    (hc : 0 < c) (hH : H.val = (c:ℂ) • U.normalForm.val)
    (Θ : forms (n+1) a a) (C : forms (n+1) b b) (hd : a+b+p+q = n)
    (hΘ : formConj (n+1) Θ.val = Θ.val) (hC : formConj (n+1) C.val = C.val)
    (x y : quotientHR (n+1) p q (matrixForm H.val * Θ.val)) :
    quotientSignedPair (matrixForm H.val * Θ.val) C.val
      (by rw [map_mul,formConj_matrixForm_hermitian H,hΘ]) hC x y =
    (c:ℂ) * quotientSignedPair (restrict U Θ.val) (restrict U C.val)
      (real_restrict U hΘ) (real_restrict U hC) (quotientEquiv U H hc hH Θ.val x) (quotientEquiv U H hc hH Θ.val y) := by
  induction x using Submodule.Quotient.induction_on with
  | _ x =>
    induction y using Submodule.Quotient.induction_on with
    | _ y =>
      rw [quotientEquiv_mk,quotientEquiv_mk,quotientSignedPair_mk,quotientSignedPair_mk]
      let z := Θ.val * x.val * formConj (n+1) y.val * C.val
      have hz : z ∈ forms (n+1) n n := by
        have hz := wedge_mem_forms (wedge_mem_forms (wedge_mem_forms Θ.property x.property)
          (formConj_mem_forms y.property)) C.property
        convert hz using 1; congr 1 <;> omega
      have he := restrict_top U H hc hH z hz
      have ha : matrixForm H.val * Θ.val * x.val * formConj (n+1) y.val * C.val =
          matrixForm H.val * z := by simp only [z,mul_assoc]
      rw [ha,he]
      simp only [z,map_mul]
      change _ = (c:ℂ) * (liHRSign p q * formTopCoefficient n
        (restrict U Θ.val * restrict U x.val * formConj n (restrict U y.val) * restrict U C.val))
      have hcon : restrict U (formConj (n+1) y.val) = formConj n (restrict U y.val) := pull_conj U.tailᴴ y.val
      rw [hcon]
      ring

def factors {d : ℕ} (T : List (matrixModel (Fin d))) : forms d T.length T.length :=
  ⟨wedgePrefix (T.map Subtype.val),by simpa using wedgePrefix_mem (T.map Subtype.val)⟩

theorem factors_real {d : ℕ} (T : List (matrixModel (Fin d))) :
    formConj d (factors T).val = (factors T).val := by
  induction T with
  | nil => exact map_one _
  | cons A T ih => exact (map_mul (formConj d) _ _).trans (congrArg₂ (· * ·) (formConj_matrixForm_hermitian A) ih)

theorem restrict_factors (U : LiRestrictionFrame n) (T : List (matrixModel (Fin (n+1)))) :
    restrict U (factors T).val = (factors (T.map U.hermitian)).val := by
  induction T with
  | nil => exact map_one _
  | cons A T ih => exact (map_mul (restrict U) _ _).trans (congrArg₂ (· * ·) (restrict_matrix U A.val) ih)

/-- Positivity of the actual signed form on the actual mixed primitive kernel. -/
def positive {d p q b : ℕ} (Θ : FormAlgebra d) (C : forms d b b) (w : forms d 1 1)
    (hΘ : formConj d Θ = Θ) (hC : formConj d C.val = C.val) : Prop :=
  ∀ x : quotientHR d p q Θ, x ∈ quotientMixedPrimitive Θ C w → x ≠ 0 →
    0 < (quotientSignedPair Θ C.val hΘ hC x x).re

theorem positive_iff (U : LiRestrictionFrame n) (H : matrixModel (Fin (n+1))) {c : ℝ}
    (hc : 0 < c) (hH : H.val = (c:ℂ) • U.normalForm.val)
    (Θ : forms (n+1) a a) (C : forms (n+1) b b) (w : forms (n+1) 1 1) (hd : a+b+p+q=n)
    (hΘ : formConj (n+1) Θ.val = Θ.val) (hC : formConj (n+1) C.val = C.val) :
    positive (p:=p) (q:=q) (matrixForm H.val * Θ.val) C w (by rw [map_mul,formConj_matrixForm_hermitian H,hΘ]) hC ↔
    positive (p:=p) (q:=q) (restrict U Θ.val) (grade U b b C) (grade U 1 1 w)
      (real_restrict U hΘ) (real_restrict U hC) := by
  let e := quotientEquiv (p:=p) (q:=q) U H hc hH Θ.val
  have hpos (x : quotientHR (n+1) p q (matrixForm H.val * Θ.val)) :
      0 < (quotientSignedPair (matrixForm H.val * Θ.val) C.val (by rw [map_mul,formConj_matrixForm_hermitian H,hΘ]) hC x x).re ↔
      0 < (quotientSignedPair (restrict U Θ.val) (restrict U C.val) (real_restrict U hΘ) (real_restrict U hC) (e x) (e x)).re := by
    rw [pairing U H hc hH Θ C hd hΘ hC x x]
    simp [e,Complex.mul_re,hc]
  constructor
  · intro h y hy hn
    obtain ⟨x,rfl⟩ := e.surjective y
    exact (hpos x).mp (h x ((primitive_iff U H hc hH Θ.val C w x).mpr hy) (fun hx => hn (hx ▸ e.map_zero)))
  · intro h x hx hn
    exact (hpos x).mpr (h (e x) ((primitive_iff U H hc hH Θ.val C w x).mp hx) ((map_ne_zero_iff e e.injective).mpr hn))

end
end AnisotropicBarriers.RankOneRestriction

open Matrix Polynomial
open scoped BigOperators ComplexOrder
namespace AnisotropicBarriers
noncomputable section
variable {n : ℕ}

theorem rankOnePrefixPolynomial_head (U : LiRestrictionFrame n)
    (T : List (matrixModel (Fin (n+1)))) (H : matrixModel (Fin (n+1))) (c : ℝ)
    (hH : H.val = (c : ℂ) • U.normalForm.val) (A : Matrix (Fin (n+1)) (Fin (n+1)) ℂ) :
    coordinateEval A (liPrefixPolynomial (H::T)) =
      (c : ℂ) * coordinateEval (U.compress A) (liPrefixPolynomial (T.map U.hermitian)) := by
  have hp : liPrefixPolynomial (H::T) = liPrefixPolynomial (T++[H]) :=
    iteratedDirectional_perm ((List.perm_append_comm (l₁ := [H]) (l₂ := T)).map Subtype.val) _
  rw [hp,rankOnePrefixPolynomial_value U T H c hH]

theorem rankOnePrefixLine (U : LiRestrictionFrame n) (T : List (matrixModel (Fin (n+1))))
    (H A E : matrixModel (Fin (n+1))) (c : ℝ) (hH : H.val = (c : ℂ) • U.normalForm.val) :
    realCoordinateLine (liPrefixPolynomial (H::T)) A E =
      Polynomial.C c * realCoordinateLine (liPrefixPolynomial (T.map U.hermitian)) (U.hermitian A) (U.hermitian E) := by
  have hh : coordinateLine A.val E.val (liPrefixPolynomial (H::T)) =
      Polynomial.C (c:ℂ) * coordinateLine (U.compress A.val) (U.compress E.val)
        (liPrefixPolynomial (T.map U.hermitian)) := by
    apply Polynomial.funext
    intro t
    simp only [coordinateLine_eval,rankOnePrefixPolynomial_head U T H c hH, map_add,map_smul,
      Polynomial.eval_mul,Polynomial.eval_C]
  ext k
  simp only [realCoordinateLine_coeff, Polynomial.coeff_C_mul]
  rw [hh,Polynomial.coeff_C_mul]
  simp [LiRestrictionFrame.hermitian]

theorem rankOnePrefixCone (U : LiRestrictionFrame n) (T : List (matrixModel (Fin (n+1))))
    (H A E : matrixModel (Fin (n+1))) {c : ℝ} (hc : 0 < c) (hH : H.val = (c : ℂ) • U.normalForm.val) :
    A ∈ liPrefixCone E (H::T) ↔ U.hermitian A ∈ liPrefixCone (U.hermitian E) (T.map U.hermitian) := by
  simp only [liPrefixCone, Set.mem_ofPred_eq, List.length_cons, List.length_map, Nat.add_le_add_iff_right,
    Nat.add_sub_add_right,rankOnePrefixLine U T H A E c hH,Polynomial.coeff_C_mul,mul_pos_iff_of_pos_left hc]

theorem rankOnePrefix_continuation (U : LiRestrictionFrame n) (T B : List (matrixModel (Fin (n+1))))
    (H E : matrixModel (Fin (n+1))) {c : ℝ} (hc : 0 < c) (hH : H.val = (c:ℂ) • U.normalForm.val) :
    liStrictContinuation E (H::T) B ↔ liStrictContinuation (U.hermitian E) (T.map U.hermitian) (B.map U.hermitian) := by
  constructor
  · rintro ⟨hl,ht⟩
    refine ⟨by simp at hl ⊢; omega,?_⟩
    intro j hj
    have hj' : j < B.length := by simpa using hj
    have hh := (rankOnePrefixCone U (T ++ B.take j) H B[j] E hc hH).mp (ht j hj')
    simpa only [List.map_append,List.map_take,List.getElem_map] using hh
  · rintro ⟨hl,ht⟩
    refine ⟨by simp at hl ⊢; omega,?_⟩
    intro j hj
    apply (rankOnePrefixCone U (T ++ B.take j) H B[j] E hc hH).mpr
    have hj' : j < (B.map U.hermitian).length := by simpa only [List.length_map] using hj
    have hh := ht j hj'
    rw [List.getElem_map] at hh
    rw [List.map_append,List.map_take]
    exact hh

theorem rankOnePrefixReference (U : LiRestrictionFrame n) (T : List (matrixModel (Fin (n+1))))
    (H E : matrixModel (Fin (n+1))) (hE : E.val.PosDef) {c : ℝ} (hc : 0 < c)
    (hH : H.val = (c:ℂ) • U.normalForm.val) :
    let b := c * (U.hermitian E).val.det.re / E.val.det.re
    0 < b ∧ ∀ A : Matrix (Fin (n+1)) (Fin (n+1)) ℂ,
    coordinateEval A (liReferencePrefixPolynomial E (H::T)) =
      (b:ℂ) * coordinateEval (U.compress A) (liReferencePrefixPolynomial (U.hermitian E) (T.map U.hermitian)) := by
  have ha : 0 < E.val.det.re := (RCLike.pos_iff.mp hE.det_pos).1
  have hb : 0 < (U.hermitian E).val.det.re := (RCLike.pos_iff.mp (U.compress_posDef hE).det_pos).1
  refine ⟨div_pos (mul_pos hc hb) ha,?_⟩
  intro A
  simp only [liReferencePrefixPolynomial, map_mul, coordinateEval, MvPolynomial.eval_C, List.length_cons,
    List.length_map, Nat.add_sub_add_right, Complex.ofReal_div, Complex.ofReal_mul]
  change _ * coordinateEval A (liPrefixPolynomial (H::T)) = _ * (_ * coordinateEval (U.compress A) _)
  rw [rankOnePrefixPolynomial_head U T H c hH]
  field_simp [Complex.ofReal_ne_zero.mpr ha.ne',Complex.ofReal_ne_zero.mpr hb.ne']

theorem rankOneEmptyCone {d : ℕ} (E A : matrixModel (Fin d)) (hE : E.val.PosDef) :
    A ∈ liPrefixCone E [] ↔ A.val.PosDef := by
  have he : E ∈ hyperbolicOpenCone (determinantCone (ι := Fin d)) := by rw [determinant_openCone]; exact hE
  let K := gardReorient determinantCone E he
  have hp : K.polynomial = liPrefixPolynomial [] := by
    simp [K,gardReorient,determinantCone,determinantPolynomial,coordinateDeterminant,Matrix.mvPolynomialX]
  rw [liPrefixCone_eq_hyperbolic E [] (Nat.zero_le d) K hp rfl,gardReorient_same,determinant_openCone]
  rfl

end
end AnisotropicBarriers

open Matrix
open scoped BigOperators ComplexOrder
namespace AnisotropicBarriers.RankOneRestriction
noncomputable section
theorem normal_rankOne {n : ℕ} (U : LiRestrictionFrame n) :
    U.normalForm.val = rankOneMatrix U.normal U.normal := by
  ext i j
  change (U.matrix * (Matrix.single (0:Fin (n+1)) (0:Fin (n+1)) (1:ℂ)) * U.matrixᴴ) i j = _
  rw [Matrix.mul_apply]
  have h (k : Fin (n+1)) : (U.matrix * (Matrix.single (0:Fin (n+1)) (0:Fin (n+1)) (1:ℂ))) i k =
      if k = 0 then U.matrix i 0 else 0 := by
    by_cases hk : k = 0
    · subst k
      simp [Matrix.mul_single_apply_same]
    · rw [Matrix.mul_single_apply_of_ne (1 : ℂ) (0 : Fin (n+1)) 0 i k hk U.matrix, ite_eq_right hk]
  simp_rw [h, ite_mul, zero_mul]
  simp [rankOneMatrix, Matrix.vecMulVec_apply, LiRestrictionFrame.normal,
    Matrix.conjTranspose_apply, Finset.sum_ite_eq']

theorem hyperplaneRankOne_matrix {n : ℕ} (u : Fin n → ℂ) :
    hyperplaneRankOne u = matrixForm (rankOneMatrix u u) := by
  rw [hyperplaneRankOne, formAlpha_conj]
  simp only [formAlpha, Finset.sum_mul, Finset.mul_sum, smul_mul_smul_comm,
    matrixForm, rankOneMatrix, Matrix.vecMulVec_apply, Pi.star_apply]
  exact congrArg (fun y : FormAlgebra n => Complex.I • y) Finset.sum_comm

theorem normal_ne_zero {n : ℕ} (U : LiRestrictionFrame n) :
    U.normal ≠ 0 := by
  intro hz
  have he := congrFun (congrFun U.left (0 : Fin (n+1))) (0 : Fin (n+1))
  have h (i : Fin (n+1)) : U.matrix i 0 = 0 := congrFun hz i
  change (U.matrixᴴ * U.matrix) 0 0 = (1 : Matrix (Fin (n+1)) (Fin (n+1)) ℂ) 0 0 at he
  simp [Matrix.mul_apply, Matrix.conjTranspose_apply, h] at he




theorem intrinsic {n : ℕ} (U : LiRestrictionFrame n) (W : FormHyperplane (n+1)) (hW : U.adaptedTo W)
    (H : matrixModel (Fin (n+1))) (c : ℝ) (hH : H.val = (c:ℂ) • U.normalForm.val) :
    (∀ x, hyperplaneRestriction W.carrier x = 0 ↔ restrict U x = 0) ∧
       hyperplaneRestriction W.carrier (matrixForm H.val) = 0 := by
  have he (x : FormAlgebra (n+1)) : hyperplaneRestriction W.carrier x = 0 ↔ restrict U x = 0 := by
    rw [show W.carrier = hyperplaneSpace U.normal from hW.symm,hyperplaneRestriction_zero_iff _ (normal_ne_zero U),
      hyperplaneRankOne_matrix,← normal_rankOne U,restrict_kernel U U.normalForm
        (by norm_num : 0 < (1:ℝ)) (by simp)]
  refine ⟨he,(he _).mpr ?_⟩
  rw [restrict_matrix,hH,map_smul,rankOneNormal_compress_zero,smul_zero]
  simp [matrixForm]

end
end AnisotropicBarriers.RankOneRestriction

open Matrix
open scoped BigOperators
namespace AnisotropicBarriers.RankOneRestriction
noncomputable section

private theorem hlabel {d : ℕ} (i j : Fin d) : dzLabel i = dzLabel j ↔ i = j :=
  ⟨fun h => by have hh := congrArg (formLabelSplit d) h; simpa using (show Sum.inl (β:=Fin d) i = Sum.inl j by simpa only [formLabelSplit_dz] using hh), congrArg _⟩
private theorem blabel {d : ℕ} (i j : Fin d) : dbarLabel i = dbarLabel j ↔ i = j :=
  ⟨fun h => by have hh := congrArg (formLabelSplit d) h; simpa using (show Sum.inr (α:=Fin d) i = Sum.inr j by simpa only [formLabelSplit_dbar] using hh), congrArg _⟩
private theorem hbne {d : ℕ} (i j : Fin d) : dzLabel i ≠ dbarLabel j := by
  intro h
  have := congrArg (formLabelSplit d) h
  simp only [formLabelSplit_dz,formLabelSplit_dbar,reduceCtorEq] at this

/-- The tangent basis on the kernel of the holomorphic normal covector. -/
def tangent {n : ℕ} (U : LiRestrictionFrame n) (a : Fin n) : hyperplaneSpace U.normal := by
  refine ⟨fun i => star (U.tail i a),?_⟩
  have h := congrFun (congrFun U.left a.succ) 0
  change ∑ i, U.normal i * star (U.tail i a) = 0
  simpa [LiRestrictionFrame.normal,LiRestrictionFrame.tail,Matrix.mul_apply,Matrix.conjTranspose_apply,
    Matrix.one_apply,mul_comm] using h

def chart {n : ℕ} (U : LiRestrictionFrame n) :
    HyperplaneDual (hyperplaneSpace U.normal) →ₗ[ℂ] FormVectors n where
  toFun z := (∑ a, z.1 (tangent U a) • holVector a) + ∑ a, z.2 (tangent U a) • antiVector a
  map_add' z v := by simp [add_smul,Finset.sum_add_distrib]; abel
  map_smul' c z := by simp [Finset.smul_sum,smul_add,smul_smul]

 
theorem chart_restriction {n : ℕ} (U : LiRestrictionFrame n) (x : FormAlgebra (n+1)) :
    ExteriorAlgebra.map (chart U) (hyperplaneRestriction (hyperplaneSpace U.normal) x) = restrict U x := by
  let V := hyperplaneSpace U.normal
  let f (i : Fin (n+1)) : Module.Dual ℂ V := ⟨⟨fun w => w.val i,fun _ _ => rfl⟩,fun _ _ => rfl⟩
  let g (i : Fin (n+1)) : V →ₛₗ[starRingEnd ℂ] ℂ :=
    ⟨⟨fun w => star (w.val i),by intro w v; simp⟩,by intro c w; simp [smul_eq_mul,star_mul']⟩
  have ev1 (v : FormVectors (n+1)) (w : V) : (hyperplaneCovectorPullback V v).1 w = ∑ i, v (dzLabel i) * w.val i := by
    change (∑ i, v (dzLabel i) • f i) w = _
    simp [LinearMap.sum_apply,smul_eq_mul,f]
  have ev2 (v : FormVectors (n+1)) (w : V) : (hyperplaneCovectorPullback V v).2 w = ∑ i, v (dbarLabel i) * star (w.val i) := by
    change (∑ i, v (dbarLabel i) • g i) w = _
    simp [LinearMap.sum_apply,smul_eq_mul,g]
  have he : (chart U).comp (hyperplaneCovectorPullback V) = onVectors U.tailᴴ := by
    apply onVectors_ext
    · intro i
      rw [LinearMap.comp_apply,onVectors_hol]
      change (∑ a, (hyperplaneCovectorPullback V (holVector i)).1 (tangent U a) • holVector a) +
        (∑ a, (hyperplaneCovectorPullback V (holVector i)).2 (tangent U a) • antiVector a) = _
      simp [ev1,ev2,holVector,Finsupp.single_apply,hlabel,hbne,ite_mul,tangent,Matrix.conjTranspose_apply]
    · intro i
      rw [LinearMap.comp_apply,onVectors_anti]
      change (∑ a, (hyperplaneCovectorPullback V (antiVector i)).1 (tangent U a) • holVector a) +
        (∑ a, (hyperplaneCovectorPullback V (antiVector i)).2 (tangent U a) • antiVector a) = _
      simp [ev1,ev2,antiVector,Finsupp.single_apply,blabel,fun i j => Ne.symm (hbne i j),ite_mul,tangent,Matrix.conjTranspose_apply]
  change ((ExteriorAlgebra.map (chart U)).comp (ExteriorAlgebra.map (hyperplaneCovectorPullback V))) x = _
  rw [ExteriorAlgebra.map_comp_map,he]
  rfl

end
end AnisotropicBarriers.RankOneRestriction

open Matrix Polynomial
open scoped BigOperators ComplexOrder
namespace AnisotropicBarriers.RankOneRestriction
noncomputable section

/-- The literal polynomial substitution for compression by the tangent columns of U. -/
def compressCoordinate {n : ℕ} (U : LiRestrictionFrame n) (ab : Fin n × Fin n) :
    CoordinatePolynomial (Fin (n+1)) :=
  ∑ j, (∑ i, MvPolynomial.C (U.tailᴴ ab.1 i) * MvPolynomial.X (i,j)) * MvPolynomial.C (U.tail j ab.2)

theorem compressCoordinate_eval {n : ℕ} (U : LiRestrictionFrame n)
    (A : Matrix (Fin (n+1)) (Fin (n+1)) ℂ) (ab : Fin n × Fin n) :
    coordinateEval A (compressCoordinate U ab) = U.compress A ab.1 ab.2 := by
  simp [coordinateEval,compressCoordinate,U.compress_eq,Matrix.mul_apply]

def polynomialPullback {n : ℕ} (U : LiRestrictionFrame n) :
    CoordinatePolynomial (Fin n) →ₐ[ℂ] CoordinatePolynomial (Fin (n+1)) :=
  MvPolynomial.bind₁ (compressCoordinate U)

theorem pullback_eval {n : ℕ} (U : LiRestrictionFrame n) (A : Matrix (Fin (n+1)) (Fin (n+1)) ℂ)
    (q : CoordinatePolynomial (Fin n)) : coordinateEval A (polynomialPullback U q) = coordinateEval (U.compress A) q := by
  change MvPolynomial.eval₂Hom (RingHom.id ℂ) _ (MvPolynomial.bind₁ _ q) = _
  rw [MvPolynomial.eval₂Hom_bind₁]
  change MvPolynomial.eval₂Hom (RingHom.id ℂ) (fun ab => coordinateEval A (compressCoordinate U ab)) q = _
  simp_rw [compressCoordinate_eval]
  rfl

theorem normalizedPolynomial {n : ℕ} (U : LiRestrictionFrame n) (H E : matrixModel (Fin (n+1)))
    (hE : E.val.PosDef) {c : ℝ} (hc : 0 < c) (hH : H.val = (c:ℂ) • U.normalForm.val)
    (T : List (matrixModel (Fin (n+1)))) :
    liReferencePrefixPolynomial E (H::T) =
      MvPolynomial.C ((c * (U.hermitian E).val.det.re / E.val.det.re : ℝ) : ℂ) *
        polynomialPullback U (liReferencePrefixPolynomial (U.hermitian E) (T.map U.hermitian)) := by
  apply MvPolynomial.funext
  intro v
  let A : Matrix (Fin (n+1)) (Fin (n+1)) ℂ := fun i j => v (i,j)
  change coordinateEval A _ = coordinateEval A (_ * _)
  rw [map_mul,pullback_eval]
  simpa only [coordinateEval,MvPolynomial.eval_C] using (rankOnePrefixReference U T H E hE hc hH).2 A

end
end AnisotropicBarriers.RankOneRestriction

open Matrix
open scoped BigOperators ComplexOrder
namespace AnisotropicBarriers.RankOneRestriction
noncomputable section
def matrix11 {d : ℕ} (w : matrixModel (Fin d)) : forms d 1 1 := ⟨matrixForm w.val,matrixForm_mem_forms _⟩

def rawPositive {d : ℕ} (p q : ℕ) (Θ C w : FormAlgebra d) : Prop :=
  ∀ x : forms d p q, (Θ*C*w)*x.val = 0 → Θ*x.val ≠ 0 → 0 < (liHRRaw d p q (Θ*C) x.val x.val).re

theorem positive_rep {d p q b : ℕ} (Θ : FormAlgebra d) (C : forms d b b) (w : forms d 1 1)
    (hΘ : formConj d Θ = Θ) (hC : formConj d C.val = C.val) :
    positive (p:=p) (q:=q) Θ C w hΘ hC ↔ rawPositive p q Θ C.val w.val := by
  have hn (x : forms d p q) : (Submodule.Quotient.mk x : quotientHR d p q Θ) ≠ 0 ↔ Θ*x.val ≠ 0 := by
    rw [ne_eq,Submodule.Quotient.mk_eq_zero,thetaAnnihilator_mem]
  constructor
  · intro h x hp hx
    have hh := h (Submodule.Quotient.mk x) ((quotientMixedPrimitive_mk Θ C w x).mpr hp) ((hn x).mpr hx)
    simpa only [quotientSignedPair_eq_liHRRaw hΘ hC C.property] using hh
  · intro h x
    induction x using Submodule.Quotient.induction_on with
    | _ x =>
      intro hp hx
      rw [quotientSignedPair_eq_liHRRaw hΘ hC C.property]
      exact h x ((quotientMixedPrimitive_mk Θ C w x).mp hp) ((hn x).mp hx)

def listPositive {d : ℕ} (p q : ℕ) (T C : List (matrixModel (Fin d))) (w : matrixModel (Fin d)) :=
  positive (p:=p) (q:=q) (factors T).val (factors C) (matrix11 w) (factors_real T) (factors_real C)

theorem list_rep {d : ℕ} (p q : ℕ) (T C : List (matrixModel (Fin d))) (w : matrixModel (Fin d)) :
    listPositive p q T C w ↔ rawPositive p q (factors T).val (factors C).val (matrixForm w.val) :=
  positive_rep _ _ _ _ _

theorem listPositive_iff {n p q : ℕ} (U : LiRestrictionFrame n) (H : matrixModel (Fin (n+1)))
    {c : ℝ} (hc : 0 < c) (hH : H.val = (c:ℂ) • U.normalForm.val)
    (T C : List (matrixModel (Fin (n+1)))) (w : matrixModel (Fin (n+1)))
    (hd : T.length+C.length+p+q=n) :
    listPositive p q (H::T) C w ↔ listPositive p q (T.map U.hermitian) (C.map U.hermitian) (U.hermitian w) := by
  have hh := positive_iff U H hc hH (factors T) (factors C) (matrix11 w) hd (factors_real T) (factors_real C)
  have hr := ((positive_rep (p:=p) (q:=q) (matrixForm H.val * (factors T).val) (factors C) (matrix11 w)
    (by rw [map_mul,formConj_matrixForm_hermitian H,factors_real]) (factors_real C)).symm.trans hh).trans
    (positive_rep (p:=p) (q:=q) (restrict U (factors T).val) (grade U _ _ (factors C)) (grade U _ _ (matrix11 w))
      (real_restrict U (factors_real T)) (real_restrict U (factors_real C)))
  rw [list_rep,list_rep]
  change rawPositive p q (matrixForm H.val * (factors T).val) (factors C).val (matrixForm w.val) ↔
    rawPositive p q (restrict U (factors T).val) (restrict U (factors C).val) (restrict U (matrixForm w.val)) at hr
  rw [restrict_factors,restrict_factors,restrict_matrix] at hr
  exact hr

theorem first_positive {d : ℕ} (E A : matrixModel (Fin d)) (hE : E.val.PosDef) (B : List (matrixModel (Fin d)))
    (h : liStrictContinuation E [] (A::B)) : A.val.PosDef ∧ liRelativeGood E A B := by
  have ha := h.2 0 (by simp)
  have hA : A.val.PosDef := (rankOneEmptyCone E A hE).mp (by simpa using ha)
  have hl : B.length+1 ≤ d := by simpa using h.1
  have : NeZero d := ⟨by omega⟩
  refine ⟨hA,hl,hA.posSemidef,?_,?_⟩
  · intro hz
    have hp := hA.det_pos
    rw [hz,Matrix.det_zero] at hp
    exact lt_irrefl _ hp
  · intro j hj
    have hj' : j+1 < (A::B).length := by simpa using hj
    simpa using h.2 (j+1) hj'

/-- Moving a positive first factor to the prefix leaves the lower-degree annihilator trivial. -/
theorem move_first {d p q : ℕ} (A : matrixModel (Fin d)) (hA : A.val.PosDef)
    (hd : p+q+1 ≤ d) (B : List (matrixModel (Fin d))) (w : matrixModel (Fin d)) :
    listPositive p q [A] B w → listPositive p q [] (A::B) w := by
  rw [list_rep,list_rep]
  have ha := (lefschetzOrdinary (p:=p) (q:=q) hA (by omega)).2.2.1 1 (by omega)
  rw [pow_one] at ha
  simp only [factors, wedgePrefix,List.map_cons,List.map_nil,List.prod_cons,List.prod_nil,one_mul,mul_one,rawPositive]
  intro h x hp hn
  apply h x hp
  intro hzero
  have hx : x ∈ thetaAnnihilator d p q (matrixForm A.val) := hzero
  rw [ha,Submodule.mem_bot] at hx
  exact hn (congrArg Subtype.val hx)

/-- Ordinary middle degree gives the terminal branch with its own positive reference. -/
theorem terminal {d p q : ℕ} (w : matrixModel (Fin d)) (hw : w.val.PosDef) (hd : p+q=d) :
    listPositive p q [] [] w := by
  rw [list_rep]
  simp only [rawPositive,factors,wedgePrefix,List.map_nil,List.prod_nil,one_mul]
  intro x hp hn
  have hk : lefschetzPrimitive w.val p q x.val := by
    unfold lefschetzPrimitive
    rw [lefschetzWedge_pow_apply]
    simpa [hd] using hp
  simpa [hd] using (lefschetzOrdinary (p:=p) (q:=q) hw hd.le).2.1 x.val x.property hk hn

end
end AnisotropicBarriers.RankOneRestriction

open Matrix
open scoped BigOperators ComplexOrder
namespace AnisotropicBarriers.RankOneRestriction
noncomputable section

/-- Reduction of the rank-one case at fixed bidegree to the genuine relative statement in
dimension n. A nonempty suffix supplies a positive first factor; the empty suffix uses
ordinary middle-degree Lefschetz with the compressed primitive reference. -/
theorem lower_induction {n p q : ℕ} (U : LiRestrictionFrame n)
    (E H w : matrixModel (Fin (n+1))) (hE : E.val.PosDef) {c : ℝ} (hc : 0 < c)
    (hH : H.val = (c:ℂ) • U.normalForm.val) (B : List (matrixModel (Fin (n+1))))
    (hd : B.length+p+q=n) (hB : liStrictContinuation E [H] B) (hw : w ∈ liPrefixCone E (H::B))
    (ih : ∀ (A : matrixModel (Fin n)) (C : List (matrixModel (Fin n))) (v : matrixModel (Fin n)),
      1+C.length+p+q=n → liRelativeGood (U.hermitian E) A C →
      v ∈ liPrefixCone (U.hermitian E) (A::C) → listPositive p q [A] C v) :
    listPositive p q [H] B w := by
  apply (listPositive_iff U H hc hH [] B w (by simpa using hd)).mpr
  have hE' : (U.hermitian E).val.PosDef := U.compress_posDef hE
  have hw' := (rankOnePrefixCone U B H w E hc hH).mp hw
  have hs := (rankOnePrefix_continuation U [] B H E hc hH).mp hB
  cases B with
  | nil =>
    exact terminal _ ((rankOneEmptyCone _ _ hE').mp hw') (by simpa using hd)
  | cons A C =>
    obtain ⟨hA,hG⟩ := first_positive _ _ hE' _ hs
    have hdeg : 1+(C.map U.hermitian).length+p+q=n := by simp at hd ⊢; omega
    have hp := ih _ _ _ hdeg hG hw'
    apply move_first _ hA (by omega)
    exact hp

end
end AnisotropicBarriers.RankOneRestriction

open Matrix
open scoped BigOperators ComplexOrder
namespace AnisotropicBarriers.RankOneRestriction
noncomputable section



theorem further_hyperplanes {m : ℕ} (hm : 0 < m) (U : LiRestrictionFrame (m+1))
    (E H A : matrixModel (Fin (m+1+1))) (hE : E.val.PosDef)
    {c : ℝ} (hc : 0 < c) (hH : H.val = (c:ℂ) • U.normalForm.val)
    (B : List (matrixModel (Fin (m+1+1)))) (hB : liStrictContinuation E [H] (A::B))
    (hl : B.length+1 ≤ m) (W : FormHyperplane (m+1)) :
    ∃ V : LiRestrictionFrame m, V.adaptedTo W ∧
      liRelativeGood (V.hermitian (U.hermitian E)) (V.hermitian (U.hermitian A))
        ((B.map U.hermitian).map V.hermitian) := by
  have hE' : (U.hermitian E).val.PosDef := U.compress_posDef hE
  have hs := (rankOnePrefix_continuation U [] (A::B) H E hc hH).mp hB
  have hA := first_positive (U.hermitian E) (U.hermitian A) hE' (B.map U.hermitian) hs
  let P : liPrefixModel (m+1) := ⟨U.hermitian E,hE',[],by simp⟩
  apply (liRestrict P (by simp [P])).2 (U.hermitian A) (B.map U.hermitian) (by simpa using hl) hA.2 W
  obtain ⟨V,hV⟩ := exists_hyperplane_restrictionFrame W
  intro hz
  have hzero := ((intrinsic V W hV V.normalForm 1 (by simp)).1 _).mp hz
  rw [restrict_matrix] at hzero
  let M := V.compress (U.hermitian A).val
  have hM : M.PosDef := V.compress_posDef hA.1
  have hv := formDeterminant M
  change matrixForm M = 0 at hzero
  rw [hzero,zero_pow (by omega : m ≠ 0),map_zero] at hv
  have hdet : M.det ≠ 0 := ne_of_gt hM.det_pos
  exact (mul_ne_zero (Nat.cast_ne_zero.mpr (Nat.factorial_ne_zero m)) hdet) hv.symm

end
end AnisotropicBarriers.RankOneRestriction

open Matrix Polynomial
open scoped BigOperators ComplexOrder
namespace AnisotropicBarriers.RankOneRestriction
noncomputable section
private theorem unit_normal {n : ℕ} (u : Fin (n+1) → ℂ) (hu : u ≠ 0) :
    ∃ U : LiRestrictionFrame n, U.normal = ((‖(WithLp.toLp 2 u : EuclideanSpace ℂ (Fin (n+1)))‖ : ℂ)⁻¹) • u := by
  let x : EuclideanSpace ℂ (Fin (n+1)) := WithLp.toLp 2 u
  have hx : x ≠ 0 := by
    intro h
    apply hu
    simpa [x] using congrArg (WithLp.ofLp : EuclideanSpace ℂ (Fin (n+1)) → (Fin (n+1) → ℂ)) h
  let c : ℂ := ((‖x‖ : ℝ)⁻¹ : ℂ)
  let v := c • x
  have hv : ‖v‖ = 1 := by
    rw [show v = c • x from rfl, norm_smul, show ‖c‖ = ‖x‖⁻¹ by
      simp [c, Complex.norm_real]]
    exact inv_mul_cancel₀ (norm_ne_zero_iff.mpr hx)
  let S := unitSplit v hv
  have hCard : Fintype.card S.indices = n+1 := by
    rw [← Module.finrank_eq_card_basis S.basis.toBasis, finrank_euclideanSpace, Fintype.card_fin]
  have hRest : Fintype.card S.Rest = n := by
    have he := Fintype.card_congr S.splitIndex
    rw [Fintype.card_sum, Fintype.card_unit, hCard] at he
    omega
  let b : Fin n ≃ S.Rest := Fintype.equivOfCardEq (by simp [hRest])
  let a : Fin (n+1) ≃ Unit ⊕ Fin n :=
    (finSuccEquiv n).trans ((Equiv.optionEquivSumPUnit (Fin n)).trans (Equiv.sumComm _ _))
  let e : Fin (n+1) ≃ S.indices :=
    a.trans ((Equiv.sumCongr (Equiv.refl Unit) b).trans S.splitIndex)
  have he0 : e 0 = S.first := by
    simp [e, a, finSuccEquiv_zero, UnitSplit.splitIndex]
    rfl
  let C : Matrix (Fin (n+1)) (Fin (n+1)) ℂ := S.changeOfBasis.submatrix id e
  have hl : Cᴴ * C = 1 := by
    change (S.changeOfBasisᴴ * S.changeOfBasis).submatrix e e = 1
    rw [S.changeOfBasis_unitary_left, Matrix.submatrix_one e e.injective]
  let U : LiRestrictionFrame n := ⟨C, hl, mul_eq_one_comm.mp hl⟩
  refine ⟨U, ?_⟩
  funext i
  change S.changeOfBasis i (e 0) = _
  rw [he0, S.changeOfBasis_first]
  rfl

private theorem normalSpace_smul {n : ℕ} (u : Fin n → ℂ) {c : ℂ} (hc : c ≠ 0) :
    hyperplaneSpace (c • u) = hyperplaneSpace u := by
  ext v
  change (∑ i, (c • u) i * v i) = 0 ↔ (∑ i, u i * v i) = 0
  simp only [Pi.smul_apply, smul_eq_mul, mul_assoc, ← Finset.mul_sum, mul_eq_zero, hc, false_or]

/-- Normalize an arbitrary nonzero conormal and retain the positive scalar in the form. -/
theorem adapted_rank_one {n : ℕ} (u : Fin (n+1) → ℂ) (hu : u ≠ 0)
    (H : matrixModel (Fin (n+1))) (c : ℝ) (hc : 0 < c)
    (hH : H.val = (c:ℂ) • rankOneMatrix u u) :
    ∃ (U : LiRestrictionFrame n) (b : ℝ), 0 < b ∧
      hyperplaneSpace U.normal = hyperplaneSpace u ∧ H.val = (b:ℂ) • U.normalForm.val ∧
      b = c * ‖(WithLp.toLp 2 u : EuclideanSpace ℂ (Fin (n+1)))‖^2 := by
  let x : EuclideanSpace ℂ (Fin (n+1)) := WithLp.toLp 2 u
  have hx : x ≠ 0 := by
    intro hz
    apply hu
    simpa [x] using congrArg (WithLp.ofLp : EuclideanSpace ℂ (Fin (n+1)) → (Fin (n+1) → ℂ)) hz
  obtain ⟨U,hU⟩ := unit_normal u hu
  change U.normal = ((‖x‖ : ℂ)⁻¹) • u at hU
  have hnorm : (‖x‖ : ℂ) ≠ 0 := by exact_mod_cast (norm_ne_zero_iff.mpr hx)
  refine ⟨U,c * ‖x‖^2,mul_pos hc (sq_pos_of_ne_zero (norm_ne_zero_iff.mpr hx)),?_,?_,rfl⟩
  · rw [hU,normalSpace_smul u (inv_ne_zero hnorm)]
  · rw [normal_rankOne,hU,hH]
    ext i j
    simp only [rankOneMatrix,Matrix.smul_apply,Matrix.vecMulVec_apply,Pi.star_apply,Pi.smul_apply,
      smul_eq_mul,star_mul',star_inv₀,Complex.star_def,Complex.conj_ofReal,Complex.ofReal_mul,Complex.ofReal_pow]
    field_simp

end
end AnisotropicBarriers.RankOneRestriction

open Matrix Polynomial
open scoped BigOperators ComplexOrder
namespace AnisotropicBarriers
noncomputable section
open RankOneRestriction

theorem rankOnePrefixDegree {n : ℕ} (U : LiRestrictionFrame n) (H E A : matrixModel (Fin (n+1)))
    (hE : E.val.PosDef) {c : ℝ} (hc : 0 < c) (hH : H.val = (c:ℂ) • U.normalForm.val) :
    (realCoordinateLine (liPrefixPolynomial [H]) A E).natDegree = n := by
  rw [rankOnePrefixLine U [] H A E c hH,Polynomial.natDegree_C_mul hc.ne']
  have he : U.hermitian E ∈ hyperbolicOpenCone (determinantCone (ι:=Fin n)) := by
    rw [determinant_openCone]
    exact U.compress_posDef hE
  have h := (nuijLineDegree (gardReorient determinantCone (U.hermitian E) he) (U.hermitian A)).1
  simpa [gardReorient,determinantCone,determinantPolynomial,coordinateDeterminant,
    Matrix.mvPolynomialX] using h

 
theorem rankOnePrefixDual {n : ℕ} (hn : 0 < n) (U : LiRestrictionFrame n) (H : matrixModel (Fin (n+1)))
    {c : ℝ} (hc : 0 < c) (hH : H.val = (c:ℂ) • U.normalForm.val) (z : FormAlgebra (n+1))
    (hz : restrict U z ∈ forms n n (n-1)) :
    matrixForm H.val * z = 0 ↔ ∀ y ∈ forms n 0 1, formTopCoefficient n (restrict U z*y) = 0 :=
  (restrict_kernel U H hc hH z).symm.trans (formDual hn hz)

/-- Normalized determinant, primitive quotient, signed pairing, and induction at one
fixed hyperplane. The factors T and B are the residual prefix and strict continuation. -/
structure RankOnePrefixReduction {n : ℕ} (U : LiRestrictionFrame n)
    (P : liPrefixModel (n+1)) (H : matrixModel (Fin (n+1))) (c : ℝ) : Prop where
  geometric : ∀ x, ExteriorAlgebra.map (chart U) (hyperplaneRestriction (hyperplaneSpace U.normal) x) = restrict U x
  exceptional : hyperplaneRestriction (hyperplaneSpace U.normal) (matrixForm H.val) = 0
  factors : ∀ T : List (matrixModel (Fin (n+1))), restrict U (RankOneRestriction.factors T).val =
    (RankOneRestriction.factors (T.map U.hermitian)).val
  exteriorValue : P.factors.length ≤ n → ∀ A, liPrefixValue (H::P.factors) A =
    (c:ℂ) * liPrefixValue (P.factors.map U.hermitian) (U.hermitian A)
  polynomial : liReferencePrefixPolynomial P.reference (H::P.factors) =
    MvPolynomial.C ((c * (U.hermitian P.reference).val.det.re / P.reference.val.det.re : ℝ) : ℂ) *
      polynomialPullback U (liReferencePrefixPolynomial (U.hermitian P.reference) (P.factors.map U.hermitian))
  normalized : let b := c * (U.hermitian P.reference).val.det.re / P.reference.val.det.re
    0 < b ∧ ∀ A, coordinateEval A (liReferencePrefixPolynomial P.reference (H::P.factors)) =
      (b:ℂ) * coordinateEval (U.compress A)
        (liReferencePrefixPolynomial (U.hermitian P.reference) (P.factors.map U.hermitian))
  line : ∀ T A, realCoordinateLine (liPrefixPolynomial (H::T)) A P.reference =
    Polynomial.C c * realCoordinateLine (liPrefixPolynomial (T.map U.hermitian))
      (U.hermitian A) (U.hermitian P.reference)
  roots : ∀ T A, (realCoordinateLine (liPrefixPolynomial (H::T)) A P.reference).roots =
    (realCoordinateLine (liPrefixPolynomial (T.map U.hermitian)) (U.hermitian A) (U.hermitian P.reference)).roots
  degree : ∀ A, (realCoordinateLine (liPrefixPolynomial [H]) A P.reference).natDegree = n
  cone : ∀ T A, A ∈ liPrefixCone P.reference (H::T) ↔ U.hermitian A ∈ liPrefixCone (U.hermitian P.reference) (T.map U.hermitian)
  strictContinuation : ∀ T B, liStrictContinuation P.reference (H::T) B ↔
    liStrictContinuation (U.hermitian P.reference) (T.map U.hermitian) (B.map U.hermitian)
  quotient : ∀ (p q a b : ℕ) (Θ : forms (n+1) a a) (C : forms (n+1) b b) (w : forms (n+1) 1 1),
    a+b+p+q=n → ∀ (hΘ : formConj (n+1) Θ.val = Θ.val) (hC : formConj (n+1) C.val = C.val),
    ∃ e : quotientHR (n+1) p q (matrixForm H.val * Θ.val) ≃ₗ[ℂ] quotientHR n p q (restrict U Θ.val),
      (∀ x : forms (n+1) p q, e (Submodule.Quotient.mk x) = Submodule.Quotient.mk (grade U p q x)) ∧
      (∀ x, x ∈ quotientMixedPrimitive (matrixForm H.val * Θ.val) C w ↔
        e x ∈ quotientMixedPrimitive (restrict U Θ.val) (grade U b b C) (grade U 1 1 w)) ∧
      ∀ x y, quotientSignedPair (matrixForm H.val * Θ.val) C.val
        (by rw [map_mul,formConj_matrixForm_hermitian H,hΘ]) hC x y =
        (c:ℂ) * quotientSignedPair (restrict U Θ.val) (restrict U C.val)
          (real_restrict U hΘ) (real_restrict U hC) (e x) (e y)
  primitivePositivity : ∀ p q (T B : List (matrixModel (Fin (n+1)))) w, T.length+B.length+p+q=n →
    (listPositive p q (H::T) B w ↔ listPositive p q (T.map U.hermitian) (B.map U.hermitian) (U.hermitian w))
  induction : ∀ p q (B : List (matrixModel (Fin (n+1)))) w, B.length+p+q=n →
    liStrictContinuation P.reference [H] B → w ∈ liPrefixCone P.reference (H::B) →
    (∀ (A : matrixModel (Fin n)) (C : List (matrixModel (Fin n))) (v : matrixModel (Fin n)),
      1+C.length+p+q=n → liRelativeGood (U.hermitian P.reference) A C →
      v ∈ liPrefixCone (U.hermitian P.reference) (A::C) → listPositive p q [A] C v) →
    listPositive p q [H] B w

theorem rankOnePrefixRestriction_inFrame {n : ℕ} (U : LiRestrictionFrame n)
    (P : liPrefixModel (n+1)) (H : matrixModel (Fin (n+1))) {c : ℝ}
    (hc : 0 < c) (hH : H.val = (c:ℂ) • U.normalForm.val) : RankOnePrefixReduction U P H c where
  geometric := chart_restriction U
  exceptional := (intrinsic U (formHyperplaneOfNormal ⟨U.normal,normal_ne_zero U⟩) rfl H c hH).2
  factors := restrict_factors U
  exteriorValue hl A := by
    have hv := rankOnePrefixPolynomial_head U P.factors H c hH A.val
    change coordinateEval A.val _ = (c:ℂ) * coordinateEval (U.hermitian A).val _ at hv
    simpa only [liPrefixPolynomial_value _ (by simp; omega : (H::P.factors).length ≤ n+1),
      liPrefixPolynomial_value _ (by simpa using hl : (P.factors.map U.hermitian).length ≤ n)] using hv
  polynomial := normalizedPolynomial U H P.reference P.reference_positive hc hH P.factors
  normalized := rankOnePrefixReference U P.factors H P.reference P.reference_positive hc hH
  line T A := rankOnePrefixLine U T H A P.reference c hH
  roots T A := by rw [rankOnePrefixLine U T H A P.reference c hH,Polynomial.roots_C_mul _ hc.ne']
  degree A := rankOnePrefixDegree U H P.reference A P.reference_positive hc hH
  cone T A := rankOnePrefixCone U T H A P.reference hc hH
  strictContinuation T B := rankOnePrefix_continuation U T B H P.reference hc hH
  quotient p q a b Θ C w hd hΘ hC := ⟨quotientEquiv U H hc hH Θ.val,quotientEquiv_mk U H hc hH Θ.val,
    primitive_iff U H hc hH Θ.val C w,pairing U H hc hH Θ C hd hΘ hC⟩
  primitivePositivity p q T B w := listPositive_iff (p:=p) (q:=q) U H hc hH T B w
  induction p q B w := lower_induction U P.reference H w P.reference_positive hc hH B

/-- In dimension two the first holomorphic generator is killed, the second survives,
and the rank-one matrix itself has zero compression. -/
theorem rankOnePrefixRestriction_witness :
    ∃ (U : LiRestrictionFrame 1) (H : matrixModel (Fin 2)), H.val ≠ 0 ∧ U.compress H.val = 0 ∧
      restrict U (dz (0:Fin 2)) = 0 ∧ restrict U (dz (1:Fin 2)) = dz (0:Fin 1) ∧ dz (0:Fin 1) ≠ 0 ∧
      ∃ P : liPrefixModel 2, RankOnePrefixReduction U P H 1 ∧ listPositive 1 0 [H] [] P.reference := by
  let U : LiRestrictionFrame 1 := ⟨1,by simp,by simp⟩
  refine ⟨U,U.normalForm,?_,rankOneNormal_compress_zero U,?_,?_,?_,?_⟩
  · intro hz
    have h := U.normalForm_adapted
    change _ = Matrix.single 0 0 (1:ℂ) at h
    rw [hz,Matrix.mul_zero,Matrix.zero_mul] at h
    have := congrFun (congrFun h 0) 0
    simp at this
  · change pull U.tailᴴ (dz 0) = 0
    rw [pull_dz]
    simp [U,LiRestrictionFrame.tail,Matrix.conjTranspose_apply,Matrix.one_apply]
  · change pull U.tailᴴ (dz 1) = _
    rw [pull_dz]
    simp [U,LiRestrictionFrame.tail,Matrix.conjTranspose_apply,Matrix.one_apply]
  · simp [dz]
  · let P : liPrefixModel 2 := ⟨⟨1,Matrix.isHermitian_one⟩,Matrix.PosDef.one,[],by simp⟩
    have red := rankOnePrefixRestriction_inFrame U P U.normalForm (by norm_num : 0 < (1:ℝ)) (by simp)
    refine ⟨P,red,?_⟩
    apply (red.primitivePositivity 1 0 [] [] P.reference (by decide)).mpr
    exact terminal _ (U.compress_posDef P.reference_positive) (by decide)

end
end AnisotropicBarriers

open Matrix
open scoped BigOperators ComplexOrder
namespace AnisotropicBarriers
noncomputable section
open RankOneRestriction

/-- Rank-one reduction for every nonzero conormal u. The unitary coframe is constructed
on W = ker u, and its positive rank-one multiplier is c times the squared norm of u. -/
theorem rankOnePrefixRestriction_matrix {n : ℕ} (P : liPrefixModel (n+1))
    (u : Fin (n+1) → ℂ) (hu : u ≠ 0) (H : matrixModel (Fin (n+1)))
    (c : ℝ) (hc : 0 < c) (hH : H.val = (c:ℂ) • rankOneMatrix u u) :
    ∃ (U : LiRestrictionFrame n) (b : ℝ), 0 < b ∧ hyperplaneSpace U.normal = hyperplaneSpace u ∧
      H.val = (b:ℂ) • U.normalForm.val ∧ b = c * ‖(WithLp.toLp 2 u : EuclideanSpace ℂ (Fin (n+1)))‖^2 ∧
      RankOnePrefixReduction U P H b := by
  obtain ⟨U,b,hb,hW,hN,hbval⟩ := adapted_rank_one u hu H c hc hH
  exact ⟨U,b,hb,hW,hN,hbval,rankOnePrefixRestriction_inFrame U P H hb hN⟩

end
end AnisotropicBarriers

open Matrix
open scoped BigOperators ComplexOrder
namespace AnisotropicBarriers.RankOneRestriction
noncomputable section

/-- Reading a coefficient by first contracting the holomorphic and then the
antiholomorphic generator shows that the matrix of a (1,1)-form is unique. -/
theorem matrixForm_injective {d : ℕ} : Function.Injective (@matrixForm d) := by
  intro A B he
  ext i j
  let f := Finsupp.lapply (M:=ℂ) (R:=ℂ) (dzLabel i)
  let g := Finsupp.lapply (M:=ℂ) (R:=ℂ) (dbarLabel j)
  let D : Module.Dual ℂ (FormVectors d) →ₗ[ℂ] FormAlgebra d →ₗ[ℂ] FormAlgebra d :=
    CliffordAlgebra.contractLeft (Q:=0)
  have hhol (a : Fin d) : f (holVector a) = if i = a then 1 else 0 := by
    simp [f,holVector,Finsupp.single_apply,formLabelSplit_dz,← (formLabelSplit d).apply_eq_iff_eq,eq_comm]
  have hbar (b : Fin d) : f (antiVector b) = 0 := by
    simp [f,antiVector,← (formLabelSplit d).apply_eq_iff_eq,formLabelSplit_dbar,formLabelSplit_dz]
  have hg (b : Fin d) : g (antiVector b) = if j = b then 1 else 0 := by
    simp [g,antiVector,Finsupp.single_apply,formLabelSplit_dbar,← (formLabelSplit d).apply_eq_iff_eq,eq_comm]
  have hpair (a b : Fin d) :
      D g (D f (dz a * dbar b)) = if i = a ∧ j = b then 1 else 0 := by
    change D g (D f (ExteriorAlgebra.ι ℂ (holVector a) * ExteriorAlgebra.ι ℂ (antiVector b))) = _
    simp only [D,ExteriorAlgebra.ι,CliffordAlgebra.contractLeft_ι_mul,CliffordAlgebra.contractLeft_ι,
      hhol,hbar,map_zero,mul_zero,sub_zero,map_smul,hg]
    by_cases ha : i = a <;> by_cases hb : j = b <;> simp [ha,hb]
  have read (M : Matrix (Fin d) (Fin d) ℂ) :
      D g (D f (matrixForm M)) = Complex.I • (M i j • (1 : FormAlgebra d)) := by
    simp [matrixForm,map_smul,map_sum,hpair,smul_ite,ite_and,Finset.sum_ite_eq]
  have h := congrArg (fun x => D g (D f x)) he
  simp only [read] at h
  apply (ExteriorAlgebra.algebraMap_inj (M:=FormVectors d) _ _).mp
  rw [Algebra.algebraMap_eq_smul_one,Algebra.algebraMap_eq_smul_one]
  exact (smul_right_injective _ Complex.I_ne_zero) h

end
end AnisotropicBarriers.RankOneRestriction

namespace AnisotropicBarriers
open RankOneRestriction

/-- Rank-one prefix reduction in the actual form model, with a constructed unitary chart
on the original kernel and the exact positive scale for an arbitrary nonzero normal. -/
theorem rankOnePrefixRestriction {n : ℕ} (P : liPrefixModel (n+1))
    (u : Fin (n+1) → ℂ) (hu : u ≠ 0) (H : matrixModel (Fin (n+1)))
    (c : ℝ) (hc : 0 < c) (hH : matrixForm H.val = (c:ℂ) • hyperplaneRankOne u) :
    ∃ (U : LiRestrictionFrame n) (b : ℝ), 0 < b ∧ hyperplaneSpace U.normal = hyperplaneSpace u ∧
      H.val = (b:ℂ) • U.normalForm.val ∧ b = c * ‖(WithLp.toLp 2 u : EuclideanSpace ℂ (Fin (n+1)))‖^2 ∧
      RankOnePrefixReduction U P H b := by
  apply rankOnePrefixRestriction_matrix P u hu H c hc
  apply matrixForm_injective
  rw [matrixForm_smul,← hyperplaneRankOne_matrix]
  exact hH

end AnisotropicBarriers
