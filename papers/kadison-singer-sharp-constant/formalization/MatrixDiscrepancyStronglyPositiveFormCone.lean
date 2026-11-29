import Mathlib.Topology.Algebra.Module.ModuleTopology
import Mathlib.Topology.Algebra.Module.FiniteDimensionBilinear
import Mathlib.LinearAlgebra.AffineSpace.FiniteDimensional
import Mathlib.Analysis.Convex.Caratheodory
import MatrixDiscrepancyBigradedExteriorFormInterface
import Mathlib.Analysis.Convex.Topology
import Mathlib.Analysis.InnerProductSpace.GramSchmidtOrtho

open scoped BigOperators Topology

namespace AnisotropicBarriers

noncomputable section

/-- A holomorphic covector in the actual exterior algebra. -/
def liHolomorphicForm {d : ℕ} (u : Fin d → ℂ) : FormAlgebra d :=
  ∑ i, u i • dz i

theorem liHolomorphicForm_mem {d : ℕ} (u : Fin d → ℂ) :
    liHolomorphicForm u ∈ forms d 1 0 := by
  exact Submodule.sum_mem _ fun i _ => Submodule.smul_mem _ _ (dz_mem_forms i)

theorem liConjHolomorphicForm_mem {d : ℕ} (u : Fin d → ℂ) :
    formConj d (liHolomorphicForm u) ∈ forms d 0 1 := by
  simp only [liHolomorphicForm, map_sum, formConj_smul, formConj_dz]
  exact Submodule.sum_mem _ fun i _ => Submodule.smul_mem _ _ (dbar_mem_forms i)

def liPositiveFactor {d : ℕ} (u : Fin d → ℂ) : FormAlgebra d :=
  Complex.I • (liHolomorphicForm u * formConj d (liHolomorphicForm u))

theorem liPositiveFactor_mem {d : ℕ} (u : Fin d → ℂ) :
    liPositiveFactor u ∈ forms d 1 1 := by
  apply Submodule.smul_mem
  simpa using wedge_mem_forms (liHolomorphicForm_mem u) (liConjHolomorphicForm_mem u)

/-- An ordered exterior product of the positive rank-one factors. -/
def liDecomposablePositive {d k : ℕ} (u : Fin k → Fin d → ℂ) : FormAlgebra d :=
  (List.ofFn fun j => liPositiveFactor (u j)).prod

private theorem one_mem_forms (d : ℕ) : (1 : FormAlgebra d) ∈ forms d 0 0 := by
  have he : exteriorFormBasis d (∅ : Finset (FormLabel d)) = 1 := by
    have h := ExteriorAlgebra.basis_apply_ofCard
      (Finsupp.basisSingleOne : Module.Basis (FormLabel d) ℂ (FormVectors d))
      (s := ∅) (n := 0) (by simp)
    rw [exteriorFormBasis, h, ExteriorAlgebra.ιMulti_family, ExteriorAlgebra.ιMulti_zero_apply]
  have h := exteriorFormBasis_mem_forms (∅ : Finset (FormLabel d))
  simpa [he, formHolomorphicDegree, formAntiholomorphicDegree] using h

private theorem liFactorProduct_mem {d : ℕ} (l : List (Fin d → ℂ)) :
    (l.map liPositiveFactor).prod ∈ forms d l.length l.length := by
  induction l with
  | nil => simpa using one_mem_forms d
  | cons u tail ih =>
    simpa [Nat.add_comm] using wedge_mem_forms (liPositiveFactor_mem u) ih

theorem liDecomposablePositive_mem {d k : ℕ} (u : Fin k → Fin d → ℂ) :
    liDecomposablePositive u ∈ forms d k k := by
  simpa [liDecomposablePositive, List.map_ofFn, Function.comp_def] using liFactorProduct_mem (List.ofFn u)

/-- The exact finite nonnegative sums of decomposable positive exterior forms. -/
def liPositiveSums (d k : ℕ) : Set (FormAlgebra d) :=
  {x | ∃ (n : ℕ) (w : Fin n → ℝ) (u : Fin n → Fin k → Fin d → ℂ),
    (∀ i, 0 ≤ w i) ∧ x = ∑ i, w i • liDecomposablePositive (u i)}

theorem zero_mem_liPositiveSums (d k : ℕ) : (0 : FormAlgebra d) ∈ liPositiveSums d k := by
  refine ⟨0, Fin.elim0, Fin.elim0, ?_, by simp⟩
  exact fun i => Fin.elim0 i

/-- Every sum in the positive cone has the prescribed bidegree. -/
theorem liPositiveSums_subset_forms (d k : ℕ) : liPositiveSums d k ⊆ forms d k k := by
  rintro x ⟨n, w, u, _, rfl⟩
  exact Submodule.sum_mem _ fun i _ =>
    Submodule.smul_mem _ (w i : ℂ) (liDecomposablePositive_mem (u i))

def liFormCoordinates (d : ℕ) : FormAlgebra d ≃ₗ[ℂ] (Finset (FormLabel d) → ℂ) :=
  (exteriorFormBasis d).repr.trans (Finsupp.linearEquivFunOnFinite ℂ ℂ _)

section CompactBase

variable {X : Type*} [NormedAddCommGroup X] [NormedSpace ℝ X]

private def normalizedRaySet (base : Set X) : Set X :=
  {x | ∃ (r : ℝ), 0 ≤ r ∧ ∃ y ∈ base, x = r • y}

/-- If a compact base has a fixed positive normalization, a convergent net in
its positive rays can be restricted to a compact set of bounded rays. -/
private theorem isClosed_normalizedRaySet (base : Set X) (τ : X →L[ℝ] ℝ)
    (hbase : IsCompact base) (hτ : ∀ y ∈ base, τ y = 1) :
    IsClosed (normalizedRaySet base) := by
  apply closure_subset_iff_isClosed.mp
  intro x hx
  let R : ℝ := τ x + 1
  let U := τ ⁻¹' (Set.Iio R)
  have hOpen : IsOpen U := isOpen_Iio.preimage τ.continuous
  have hU : U ∈ 𝓝 x := hOpen.mem_nhds (show τ x < τ x + 1 from lt_add_one _)
  have hxU : x ∈ closure (normalizedRaySet base ∩ U) := by
    rw [mem_closure_iff_nhds] at hx ⊢
    intro V hV
    obtain ⟨y, hy, hcone⟩ := hx (V ∩ U) (Filter.inter_mem hV hU)
    exact ⟨y, hy.1, hcone, hy.2⟩
  let K := (fun p : ℝ × X => p.1 • p.2) '' (Set.Icc 0 R ×ˢ base)
  have hK : IsCompact K := (isCompact_Icc.prod hbase).image (continuous_fst.smul continuous_snd)
  have hsubset : normalizedRaySet base ∩ U ⊆ K := by
    rintro _ ⟨⟨r, hr, y, hy, rfl⟩, hU'⟩
    have ht : τ (r • y) < R := hU'
    rw [map_smul, hτ y hy, smul_eq_mul, mul_one] at ht
    exact ⟨(r,y), ⟨⟨hr, ht.le⟩, hy⟩, rfl⟩
  obtain ⟨⟨r,y⟩, hmem, rfl⟩ := closure_minimal hsubset hK.isClosed hxU
  exact ⟨r, hmem.1.1, y, hmem.2, rfl⟩

end CompactBase

/-- The orthonormal frames of the given length in the actual complex Euclidean space. -/
def liFrameSet (d k : ℕ) : Set (Fin k → EuclideanSpace ℂ (Fin d)) :=
  {v | Orthonormal ℂ v}

theorem liFrameSet_isCompact (d k : ℕ) : IsCompact (liFrameSet d k) := by
  let T : Fin k → Fin k → Set (Fin k → EuclideanSpace ℂ (Fin d)) :=
    fun i j => {v | inner ℂ (v i) (v j) = if i = j then 1 else 0}
  have hEq : liFrameSet d k = ⋂ i, ⋂ j, T i j := by
    ext v
    simp only [liFrameSet, Set.mem_ofPred_eq, Set.mem_iInter, T, orthonormal_iff_ite]
  have hClosed : IsClosed (liFrameSet d k) := by
    rw [hEq]
    exact isClosed_iInter fun i => isClosed_iInter fun j =>
      isClosed_eq ((continuous_apply i).inner (continuous_apply j)) continuous_const
  have hBound : IsCompact
      (Set.pi Set.univ (fun _ : Fin k => Metric.sphere (0 : EuclideanSpace ℂ (Fin d)) 1)) :=
    isCompact_univ_pi fun _ => isCompact_sphere _ _
  apply hBound.of_isClosed_subset hClosed
  intro v hv
  apply Set.mem_pi.mpr
  intro i _
  simpa [Metric.mem_sphere, dist_zero_right] using hv.norm_eq_one i

theorem liFrameSet_nonempty {d k : ℕ} (h : k ≤ d) : (liFrameSet d k).Nonempty := by
  let e : Fin k ↪ Fin d := Fin.castLEEmb h
  refine ⟨fun i => EuclideanSpace.basisFun (Fin d) ℂ (e i), ?_⟩
  exact (EuclideanSpace.basisFun (Fin d) ℂ).orthonormal.comp e e.injective

@[simp] theorem liDecomposablePositive_empty {d : ℕ} (u : Fin 0 → Fin d → ℂ) :
    liDecomposablePositive u = 1 := by
  simp [liDecomposablePositive]

@[simp] theorem liPositiveFactor_zero (d : ℕ) :
    liPositiveFactor (0 : Fin d → ℂ) = 0 := by
  simp [liPositiveFactor, liHolomorphicForm]

theorem liDecomposablePositive_zero_of_factor {d k : ℕ} (u : Fin k → Fin d → ℂ)
    (j : Fin k) (hj : u j = 0) : liDecomposablePositive u = 0 := by
  unfold liDecomposablePositive
  apply List.prod_eq_zero
  rw [List.mem_ofFn]
  exact ⟨j, by simp [hj]⟩

open Set

private def vecOf {d : ℕ} (lbl : Fin d → FormLabel d) : (Fin d → ℂ) →ₗ[ℂ] FormVectors d where
  toFun u := ∑ i, u i • Finsupp.single (lbl i) 1
  map_add' u v := by simp [add_smul, Finset.sum_add_distrib]
  map_smul' c u := by simp [Finset.smul_sum]

private def holWedge (d k : ℕ) : (Fin d → ℂ) [⋀^Fin k]→ₗ[ℂ] FormAlgebra d :=
  (ExteriorAlgebra.ιMulti ℂ k).compLinearMap (vecOf dzLabel)

private theorem liH_eq {d : ℕ} (u : Fin d → ℂ) :
    liHolomorphicForm u = ExteriorAlgebra.ι ℂ (vecOf dzLabel u) := by
  simp only [liHolomorphicForm, vecOf, dz, LinearMap.coe_mk, AddHom.coe_mk, map_sum, map_smul]

private theorem liBar_eq {d : ℕ} (u : Fin d → ℂ) :
    formConj d (liHolomorphicForm u) =
      ExteriorAlgebra.ι ℂ (vecOf dbarLabel (fun i => star (u i))) := by
  simp only [liHolomorphicForm, vecOf, LinearMap.coe_mk, AddHom.coe_mk, map_sum, formConj_smul, formConj_dz, dbar, map_smul]

private theorem holWedge_succ {d k : ℕ} (u : Fin (k+1) → Fin d → ℂ) :
    holWedge d (k+1) u = liHolomorphicForm (u 0) * holWedge d k (fun i => u i.succ) := by
  change ExteriorAlgebra.ιMulti ℂ (k+1) _ = _
  rw [ExteriorAlgebra.ιMulti_succ_apply, liH_eq]
  rfl

private theorem holWedge_zero {d : ℕ} (u : Fin 0 → Fin d → ℂ) : holWedge d 0 u = 1 :=
  ExteriorAlgebra.ιMulti_zero_apply ..

private theorem anticomm {d k : ℕ} (z : FormVectors d) (v : Fin k → Fin d → ℂ) :
    ExteriorAlgebra.ι ℂ z * holWedge d k v =
      (-1:ℂ)^k • (holWedge d k v * ExteriorAlgebra.ι ℂ z) := by
  induction k with
  | zero => simp [holWedge_zero]
  | succ n ih =>
      rw [holWedge_succ, liH_eq, ← mul_assoc,
        eq_neg_of_add_eq_zero_left (ExteriorAlgebra.ι_add_mul_swap z (vecOf dzLabel (v 0))),
        neg_mul, mul_assoc, ih, mul_smul_comm, pow_succ, mul_smul, neg_one_smul,
        smul_neg, mul_assoc]

private def phase : ℕ → ℂ
  | 0 => 1
  | n+1 => Complex.I * phase n * (-1)^n

/-- Group the holomorphic factors to the left. The scalar phase depends only on degree. -/
private theorem pair_factor {d k : ℕ} (u : Fin k → Fin d → ℂ) :
    liDecomposablePositive u =
      phase k • (holWedge d k u * formConj d (holWedge d k u)) := by
  induction k with
  | zero => simp [liDecomposablePositive, phase, holWedge_zero]
  | succ k ih =>
    let v := fun i : Fin k => u i.succ
    rw [show liDecomposablePositive u = liPositiveFactor (u 0) * liDecomposablePositive v by
      simp only [liDecomposablePositive, List.ofFn_succ, List.prod_cons, v]]
    rw [ih, holWedge_succ, map_mul]
    let a := liHolomorphicForm (u 0)
    let b := formConj d a
    let x := holWedge d k v
    let y := formConj d x
    change (Complex.I • (a * b)) * (phase k • (x*y)) =
      phase (k+1) • ((a*x) * (b*y))
    have hb : b*x = (-1:ℂ)^k • (x*b) := by
      dsimp only [b, a, x]
      rw [liBar_eq]
      exact anticomm _ _
    calc
      _ = (Complex.I * phase k) • (a * ((b*x) * y)) := by
        simp only [smul_mul_assoc, mul_smul_comm, smul_smul, mul_assoc]
        rw [mul_comm (phase k) Complex.I]
      _ = _ := by rw [hb]; simp only [smul_mul_assoc, mul_smul_comm, smul_smul, phase, mul_assoc]

private theorem p_of_w_smul {d k : ℕ} (u v : Fin k → Fin d → ℂ) (c : ℂ)
    (h : holWedge d k u = c • holWedge d k v) :
    liDecomposablePositive u = Complex.normSq c • liDecomposablePositive v := by
  rw [pair_factor, h, formConj_smul, pair_factor, smul_mul_assoc, mul_smul_comm]
  change _ = (Complex.normSq c : ℂ) • (phase k • (holWedge d k v * formConj d (holWedge d k v)))
  rw [Complex.normSq_eq_conj_mul_self]
  simp only [smul_smul]
  congr 1
  change _ = (star c * c) * phase k
  ring

/-- A top alternating map with values in any module scales by the basis determinant. -/
private theorem top_alt_apply {ι V X : Type*} [Fintype ι] [DecidableEq ι]
    [AddCommGroup V] [Module ℂ V] [AddCommGroup X] [Module ℂ X]
    (b : Module.Basis ι ℂ V) (a : V [⋀^ι]→ₗ[ℂ] X) (v : ι → V) :
    a v = b.det v • a b := by
  have h : a = b.det.smulRight (a b) := by
    refine b.ext_alternating fun f hf => ?_
    let σ : Equiv.Perm ι := Equiv.ofBijective f (Finite.injective_iff_bijective.1 hf)
    change a (b ∘ σ) = b.det (b ∘ σ) • a b
    rw [a.map_perm, b.det.map_perm, b.det_self, smul_assoc, one_smul]
  exact congrArg (fun g : V [⋀^ι]→ₗ[ℂ] X => g v) h

private abbrev CS (d : ℕ) := EuclideanSpace ℂ (Fin d)

/-- Gram–Schmidt in the span gives a full orthonormal basis with exactly k members. -/
private theorem general_to_orthonormal {d k : ℕ} (u : Fin k → CS d)
    (hu : LinearIndependent ℂ u) :
    ∃ (v : Fin k → CS d) (r : ℝ), Orthonormal ℂ v ∧ 0 < r ∧
      liDecomposablePositive (fun i j => u i j) = r • liDecomposablePositive (fun i j => v i j) := by
  let S := Submodule.span ℂ (range u)
  let bu : Module.Basis (Fin k) ℂ S := Module.Basis.span hu
  let b : OrthonormalBasis (Fin k) ℂ S :=
    InnerProductSpace.gramSchmidtOrthonormalBasis (Module.finrank_eq_card_basis bu) bu
  let l : S →ₗ[ℂ] (Fin d → ℂ) := (EuclideanSpace.equiv (Fin d) ℂ).toLinearMap.comp S.subtype
  let v := fun i : Fin k => (b i : CS d)
  let c := b.toBasis.det bu
  have hdet : c ≠ 0 := (b.toBasis.isUnit_det bu).ne_zero
  refine ⟨v, Complex.normSq c, ?_, Complex.normSq_pos.mpr hdet, ?_⟩
  · exact b.orthonormal.comp_linearIsometry S.subtypeₗᵢ
  · apply p_of_w_smul
    have h := top_alt_apply b.toBasis ((holWedge d k).compLinearMap l) bu
    have hu' : (fun i => l (bu i)) = fun i j => u i j := by
      funext i j
      change (((Module.Basis.span hu) i).val j) = _
      rw [Module.Basis.span_apply]
    change holWedge d k (fun i => l (bu i)) = c • holWedge d k (fun i => l (b i)) at h
    rw [hu'] at h
    exact h

private theorem inj_dz {d : ℕ} : Function.Injective (@dzLabel d) := by
  intro i j h
  have hv := congrArg Fin.val h
  apply Fin.ext
  simp only [dzLabel] at hv
  omega

private theorem inj_dbar {d : ℕ} : Function.Injective (@dbarLabel d) := by
  intro i j h
  have hv := congrArg Fin.val h
  apply Fin.ext
  simp only [dbarLabel] at hv
  omega

private theorem disj_labels {d : ℕ} (i j : Fin d) : dzLabel i ≠ dbarLabel j := by
  intro h
  have hv := congrArg Fin.val h
  simp only [dzLabel, dbarLabel] at hv
  omega

private theorem eval_vec_self {d : ℕ} (lbl : Fin d → FormLabel d) (hi : Function.Injective lbl)
    (u : Fin d → ℂ) (j : Fin d) : vecOf lbl u (lbl j) = u j := by
  simp [vecOf, Finsupp.finsetSum_apply, Finsupp.single_apply, hi.eq_iff]

private theorem eval_vec_disj {d : ℕ} (lbl : Fin d → FormLabel d) (p : FormLabel d)
    (hp : ∀ j, lbl j ≠ p) (u : Fin d → ℂ) : vecOf lbl u p = 0 := by
  simp [vecOf, Finsupp.finsetSum_apply, hp]

private def extract {d k : ℕ} (lbl : Fin d → FormLabel d) (f : Fin k → Fin d) :
    FormVectors d →ₗ[ℂ] (Fin k → ℂ) := LinearMap.pi (fun j => Finsupp.lapply (lbl (f j)))

/-- Restrict the two sorts of generators to the same ordered coordinate family. -/
private def projectV {d k : ℕ} (f : Fin k → Fin d) :
    FormVectors d →ₗ[ℂ] FormVectors k :=
  (vecOf dzLabel).comp (extract dzLabel f) + (vecOf dbarLabel).comp (extract dbarLabel f)

private theorem projectV_dz {d k : ℕ} (f : Fin k → Fin d) (u : Fin d → ℂ) :
    projectV f (vecOf dzLabel u) = vecOf dzLabel (u ∘ f) := by
  have h0 : extract dbarLabel f (vecOf dzLabel u) = 0 := by
    funext j
    exact eval_vec_disj dzLabel _ (fun i => disj_labels i _) u
  have h1 : extract dzLabel f (vecOf dzLabel u) = u ∘ f := by
    funext j
    exact eval_vec_self _ inj_dz _ _
  simp [projectV, h0, h1]

private theorem projectV_dbar {d k : ℕ} (f : Fin k → Fin d) (u : Fin d → ℂ) :
    projectV f (vecOf dbarLabel u) = vecOf dbarLabel (u ∘ f) := by
  have h0 : extract dzLabel f (vecOf dbarLabel u) = 0 := by
    funext j
    exact eval_vec_disj dbarLabel _ (fun i => (disj_labels _ i).symm) u
  have h1 : extract dbarLabel f (vecOf dbarLabel u) = u ∘ f := by
    funext j
    exact eval_vec_self _ inj_dbar _ _
  simp [projectV, h0, h1]

private theorem project_factor {d k : ℕ} (f : Fin k → Fin d) (u : Fin d → ℂ) :
    ExteriorAlgebra.map (projectV f) (liPositiveFactor u) = liPositiveFactor (u ∘ f) := by
  simp only [liPositiveFactor, map_smul, map_mul, liBar_eq]
  simp only [liH_eq, ExteriorAlgebra.map_apply_ι, projectV_dz, projectV_dbar]
  rfl

private theorem project_prod {d k : ℕ} (f : Fin k → Fin d) (u : Fin k → Fin d → ℂ) :
    ExteriorAlgebra.map (projectV f) (liDecomposablePositive u) =
      liDecomposablePositive (fun i => u i ∘ f) := by
  simp [liDecomposablePositive, map_list_prod, List.map_ofFn, Function.comp_def, project_factor]

/-- In square dimension the two determinant factors give the squared modulus. -/
private theorem square_prod_eq {k : ℕ} (u : Fin k → Fin k → ℂ) :
    liDecomposablePositive u = Complex.normSq (Matrix.of u).det • formTopVolume k := by
  have h := top_alt_apply (Pi.basisFun ℂ (Fin k)) (holWedge k k) u
  rw [Pi.basisFun_det_apply] at h
  rw [p_of_w_smul u _ _ h]
  congr 1
  simp [liDecomposablePositive, liPositiveFactor, liHolomorphicForm,
    Pi.basisFun_apply, Pi.single_apply, formConj_dz, formTopVolume]

private abbrev Minor (d k : ℕ) := Set.powersetCard (Fin d) k
private def restriction {d k : ℕ} (S : Minor d k) : Fin k → Fin d :=
  Set.powersetCard.ofFinEmbEquiv.symm S

/-- Sum the real top coefficients of all restrictions to coordinate complex k-planes. -/
def liPositiveFormTrace (d k : ℕ) : FormAlgebra d →ₗ[ℝ] ℝ :=
  ∑ S : Minor d k, Complex.reLm.comp
    (((formTopCoefficient k).comp (ExteriorAlgebra.map (projectV (restriction S))).toLinearMap).restrictScalars ℝ)

private theorem trace_formula {d k : ℕ} (u : Fin k → Fin d → ℂ) :
    liPositiveFormTrace d k (liDecomposablePositive u) =
      ∑ S : Minor d k, Complex.normSq (Matrix.of fun i => u i ∘ restriction S).det := by
  classical
  simp only [liPositiveFormTrace, LinearMap.sum_apply, LinearMap.comp_apply, LinearMap.restrictScalars_apply,
    AlgHom.toLinearMap_apply, project_prod, square_prod_eq]
  apply Finset.sum_congr rfl
  intro S _
  generalize Complex.normSq (Matrix.of fun i => u i ∘ restriction S).det = c
  change ((formTopCoefficient k) ((c:ℂ) • formTopVolume k)).re = c
  rw [map_smul, formTopCoefficient_volume, smul_eq_mul, mul_one, Complex.ofReal_re]

/-- An independent frame has a nonzero exterior coordinate in the standard basis. -/
private theorem exists_minor {d k : ℕ} (u : Fin k → Fin d → ℂ) (hu : LinearIndependent ℂ u) :
    ∃ S : Minor d k, (Matrix.of fun i => u i ∘ restriction S).det ≠ 0 := by
  classical
  let E := Fin d → ℂ
  let b := Pi.basisFun ℂ (Fin d)
  let w := exteriorPower.ιMulti ℂ k u
  have ht : (Finset.univ : Finset (Fin k)).card = k := by simp
  let t : Minor k k := Set.powersetCard.ofCard ht
  have htId : Set.powersetCard.ofFinEmbEquiv.symm t = (OrderIso.refl (Fin k)).toOrderEmbedding := by
    symm
    exact Finset.orderEmbOfFin_unique' ht (fun _ => Finset.mem_univ _)
  have hw : w ≠ 0 := by
    have hj := (exteriorPower.ιMulti_family_linearIndependent_field k hu).ne_zero t
    unfold exteriorPower.ιMulti_family at hj
    rw [htId] at hj
    exact hj
  by_contra! hz
  apply hw
  apply (b.exteriorPower k).ext_elem_iff.mpr
  intro S
  simp only [map_zero, Finsupp.zero_apply]
  rw [exteriorPower.basis_repr_apply, exteriorPower.ιMultiDual_apply_ιMulti]
  simpa [Module.Basis.coord_apply, b, restriction, Function.comp_def] using hz S

private theorem trace_pos {d k : ℕ} (u : Fin k → Fin d → ℂ) (hu : LinearIndependent ℂ u) :
    0 < liPositiveFormTrace d k (liDecomposablePositive u) := by
  rw [trace_formula]
  obtain ⟨S, hS⟩ := exists_minor u hu
  exact Finset.sum_pos' (fun _ _ => Complex.normSq_nonneg _) ⟨S, Finset.mem_univ _, Complex.normSq_pos.mpr hS⟩

private abbrev Coord (d : ℕ) := Finset (FormLabel d) → ℂ

private def multCoord (d : ℕ) : Coord d →L[ℂ] Coord d →L[ℂ] Coord d :=
  let e := liFormCoordinates d
  IsBilinearMap.toContinuousBilinearMap (f := fun x y => e (e.symm x * e.symm y))
    (by
      constructor
      · intros; simp [add_mul]
      · intros; simp
      · intros; simp [mul_add]
      · intros; simp)

private theorem multCoord_apply {d : ℕ} (x y : FormAlgebra d) :
    multCoord d (liFormCoordinates d x) (liFormCoordinates d y) = liFormCoordinates d (x*y) := by
  simp [multCoord]

private theorem continuous_factorCoord (d : ℕ) :
    Continuous (fun u : Fin d → ℂ => liFormCoordinates d (liPositiveFactor u)) := by
  let L (lbl : Fin d → FormLabel d) : (Fin d → ℂ) →ₗ[ℂ] Coord d :=
    (liFormCoordinates d).toLinearMap.comp ((ExteriorAlgebra.ι ℂ).comp (vecOf lbl))
  have hbar : Continuous (fun x : Fin d → ℂ => fun j => star (x j)) := by
    exact continuous_pi fun j => (continuous_apply j).star
  have hc := ((multCoord d).continuous.comp (L dzLabel).continuous_of_finiteDimensional).clm_apply
    ((L dbarLabel).continuous_of_finiteDimensional.comp hbar)
  apply (hc.const_smul Complex.I).congr
  intro u
  change Complex.I • multCoord d (liFormCoordinates d _) (liFormCoordinates d _) = _
  rw [multCoord_apply, liPositiveFactor, map_smul, liBar_eq, liH_eq]
  rfl

private theorem continuous_prodCoord (d k : ℕ) :
    Continuous (fun u : Fin k → Fin d → ℂ => liFormCoordinates d (liDecomposablePositive u)) := by
  induction k with
  | zero => simpa only [liDecomposablePositive, List.ofFn_zero, List.prod_nil] using
      (continuous_const : Continuous (fun _ : Fin 0 → Fin d → ℂ => liFormCoordinates d 1))
  | succ k ih =>
    have front : Continuous (fun u : Fin (k+1) → Fin d → ℂ => liFormCoordinates d (liPositiveFactor (u 0))) :=
      (continuous_factorCoord d).comp (continuous_apply (0 : Fin (k+1)))
    have tail : Continuous (fun u : Fin (k+1) → Fin d → ℂ => fun i : Fin k => u i.succ) :=
      continuous_pi fun i => continuous_apply _
    apply (((multCoord d).continuous.comp front).clm_apply (ih.comp tail)).congr
    intro u
    change multCoord d (liFormCoordinates d _) (liFormCoordinates d _) = _
    rw [multCoord_apply]
    simp only [liDecomposablePositive, List.ofFn_succ, List.prod_cons]

private def pCoord {d k : ℕ} (u : Fin k → CS d) := liFormCoordinates d (liDecomposablePositive (fun i j => u i j))

private theorem continuous_pCoord (d k : ℕ) :
    Continuous (pCoord : (Fin k → CS d) → Coord d) :=
  (continuous_prodCoord d k).comp (continuous_pi fun i =>
    (EuclideanSpace.equiv (Fin d) ℂ).continuous.comp (continuous_apply i))

private def traceCoord (d k : ℕ) : Coord d →L[ℝ] ℝ :=
  ((liPositiveFormTrace d k).comp ((liFormCoordinates d).symm.toLinearMap.restrictScalars ℝ)).toContinuousLinearMap

private theorem traceCoord_pos {d k : ℕ} (u : Fin k → CS d) (hu : Orthonormal ℂ u) :
    0 < traceCoord d k (pCoord u) := by
  have hli := hu.linearIndependent.map' (EuclideanSpace.equiv (Fin d) ℂ).toLinearMap
    (LinearMap.ker_eq_bot.mpr (EuclideanSpace.equiv (Fin d) ℂ).injective)
  have h := trace_pos (fun i j => u i j) hli
  simpa [traceCoord, pCoord] using h

private def normalizedProd {d k : ℕ} (u : Fin k → CS d) : Coord d :=
  (traceCoord d k (pCoord u))⁻¹ • pCoord u

private def normFamily (d k : ℕ) : Set (Coord d) := normalizedProd '' liFrameSet d k

private theorem normFamily_compact (d k : ℕ) : IsCompact (normFamily d k) :=
  (liFrameSet_isCompact d k).image_of_continuousOn <|
    ((traceCoord d k).continuous.comp (continuous_pCoord d k)).continuousOn.inv₀
      (fun u hu => (traceCoord_pos u hu).ne') |>.smul (continuous_pCoord d k).continuousOn

private theorem normFamily_trace {d k : ℕ} {x : Coord d} (hx : x ∈ normFamily d k) :
    traceCoord d k x = 1 := by
  obtain ⟨u, hu, rfl⟩ := hx
  simp only [normalizedProd, map_smul, smul_eq_mul, inv_mul_cancel₀ (traceCoord_pos u hu).ne']

private theorem zero_prod_of_dependent {d k : ℕ} {u : Fin k → Fin d → ℂ}
    (hu : ¬LinearIndependent ℂ u) : liDecomposablePositive u = 0 := by
  rw [pair_factor, (holWedge d k).map_linearDependent u hu]
  simp

private theorem compact_convexHull_real {X : Type*} [NormedAddCommGroup X] [NormedSpace ℝ X]
    [FiniteDimensional ℝ X] (K : Set X) (hK : IsCompact K) : IsCompact (convexHull ℝ K) := by
  classical
  let W (n : ℕ) : Set (Fin n → ℝ) := {w | (∀ i, 0 ≤ w i) ∧ ∑ i, w i = 1}
  have hW (n : ℕ) : IsCompact (W n) := by
    have he : W n = Set.range (fun t => t.weights : Convexity.StdSimplex ℝ (Fin n) → Fin n → ℝ) := by
      ext w
      simp only [W, Convexity.StdSimplex.range_toFun_comp_weights, Set.mem_inter_iff,
        Set.mem_iInter, Set.mem_ofPred_eq]
    rw [he]
    exact isCompact_range (Convexity.StdSimplex.isEmbedding_toFun_comp_weights ℝ (Fin n)).continuous
  let C (n : ℕ) : Set X := (fun p : (Fin n → ℝ) × (Fin n → X) => ∑ i, p.1 i • p.2 i) ''
    (W n ×ˢ (Set.univ.pi fun _ : Fin n => K))
  have hC (n : ℕ) : IsCompact (C n) := by
    apply ((hW n).prod (isCompact_univ_pi (fun _ => hK))).image
    exact continuous_finsetSum _ fun i _ => ((continuous_apply i).comp continuous_fst).smul
      ((continuous_apply i).comp continuous_snd)
  let D := Module.finrank ℝ X + 1
  have hEq : convexHull ℝ K = ⋃ n ∈ Set.Iic D, C n := by
    ext x
    constructor
    · intro hx
      obtain ⟨ι, hι, z, w, hz, ha, hw, hw1, hx'⟩ := eq_pos_convex_span_of_mem_convexHull hx
      let e := Fintype.equivFin ι
      have hcard : Fintype.card ι ≤ D :=
        ha.card_le_finrank_succ.trans (Nat.add_le_add_right (Submodule.finrank_le _) 1)
      simp only [Set.mem_iUnion]
      refine ⟨Fintype.card ι, hcard, ?_⟩
      refine ⟨(w ∘ e.symm, z ∘ e.symm), ⟨⟨fun i => (hw _).le, ?_⟩, ?_⟩, ?_⟩
      · simpa [Function.comp_def] using (e.symm.sum_comp w).trans hw1
      · intro j _
        exact hz ⟨_, rfl⟩
      · simpa [Function.comp_def] using (e.symm.sum_comp (fun i => w i • z i)).trans hx'
    · intro hx
      obtain ⟨n, hx⟩ := Set.mem_iUnion.1 hx
      obtain ⟨_, ⟨⟨w,z⟩, ⟨hw,hz⟩, rfl⟩⟩ := Set.mem_iUnion.1 hx
      exact mem_convexHull_of_exists_fintype w z hw.1 hw.2 (fun i => hz i (Set.mem_univ i)) rfl
  rw [hEq]
  exact (Set.finite_Iic D).isCompact_biUnion (fun n _ => hC n)

private def generatorSums {A X : Type*} [AddCommMonoid X] [Module ℝ X] (g : A → X) : Set X :=
  {x | ∃ (n : ℕ) (w : Fin n → ℝ) (u : Fin n → A), (∀ i, 0 ≤ w i) ∧ x = ∑ i, w i • g (u i)}

private theorem sums_eq_zero_union_rays {A X : Type*} [NormedAddCommGroup X] [NormedSpace ℝ X]
    (g : A → X) (K : Set X)
    (hg : ∀ a, g a = 0 ∨ ∃ (r : ℝ), 0 ≤ r ∧ ∃ y ∈ K, g a = r • y)
    (hK : ∀ y ∈ K, ∃ (c : ℝ), 0 ≤ c ∧ ∃ a, y = c • g a) :
    generatorSums g = {0} ∪ normalizedRaySet (convexHull ℝ K) := by
  classical
  ext x
  constructor
  · rintro ⟨n,w,a,hw,rfl⟩
    by_cases hne : K.Nonempty
    · obtain ⟨y0,hy0⟩ := hne
      have hre (i : Fin n) : ∃ (r : ℝ), 0 ≤ r ∧ ∃ y ∈ K, g (a i) = r • y := by
        rcases hg (a i) with h | h
        · exact ⟨0, le_rfl, y0, hy0, by simp [h]⟩
        · exact h
      choose r hr y hy hrep using hre
      let b (i : Fin n) := w i * r i
      have hb (i) : 0 ≤ b i := mul_nonneg (hw i) (hr i)
      have hx : (∑ i, w i • g (a i)) = ∑ i, b i • y i := by
        simp only [hrep, smul_smul, b]
      rw [hx]
      let t := ∑ i, b i
      by_cases ht : t = 0
      · left
        have hb0 (i) : b i = 0 := (Finset.sum_eq_zero_iff_of_nonneg (fun j _ => hb j)).mp ht i (Finset.mem_univ _)
        simp [hb0]
      · right
        have htpos : 0 < t := lt_of_le_of_ne (Finset.sum_nonneg (fun i _ => hb i)) (Ne.symm ht)
        refine ⟨t, htpos.le, ∑ i, (t⁻¹ * b i) • y i, ?_, ?_⟩
        · apply mem_convexHull_of_exists_fintype (fun i => t⁻¹ * b i) y (fun i => mul_nonneg (inv_nonneg.mpr htpos.le) (hb i)) _ hy rfl
          exact (Finset.mul_sum ..).symm.trans (inv_mul_cancel₀ ht)
        · simp [Finset.smul_sum, smul_smul, ← mul_assoc, mul_inv_cancel₀ ht]
    · left
      have hz (i : Fin n) : g (a i) = 0 := (hg _).resolve_right fun ⟨_,_,y,hy,_⟩ => hne ⟨y,hy⟩
      simp [hz]
  · rintro (hx | ⟨r,hr,y,hy,rfl⟩)
    · have hx' : x = 0 := hx
      refine ⟨0, Fin.elim0, Fin.elim0, fun i => Fin.elim0 i, ?_⟩
      simpa using hx'
    · obtain ⟨ι, _, w, z, hw, _, hz, hsum⟩ := mem_convexHull_iff_exists_fintype.mp hy
      choose c hc a ha using fun i => hK (z i) (hz i)
      let e := (Fintype.equivFin ι).symm
      refine ⟨Fintype.card ι, fun i => r*w (e i)*c (e i), fun i => a (e i),
        fun i => mul_nonneg (mul_nonneg hr (hw _)) (hc _), ?_⟩
      rw [← hsum, Finset.smul_sum]
      calc
        _ = ∑ i, (r*w i*c i) • g (a i) := by simp only [ha, smul_smul, mul_assoc]
        _ = _ := (e.sum_comp (fun i => (r*w i*c i) • g (a i))).symm

private theorem liPositiveCoordinates_closed (d k : ℕ) :
    IsClosed ((liFormCoordinates d) '' liPositiveSums d k) := by
  let e := (liFormCoordinates d).restrictScalars ℝ
  let g (u : Fin k → Fin d → ℂ) := e (liDecomposablePositive u)
  have img : (liFormCoordinates d) '' liPositiveSums d k = generatorSums g := by
    ext x
    constructor
    · rintro ⟨_, ⟨n, w, u, hw, rfl⟩, rfl⟩
      refine ⟨n, w, u, hw, ?_⟩
      change e (∑ i, w i • liDecomposablePositive (u i)) = _
      rw [map_sum]
      exact Finset.sum_congr rfl (fun i _ => e.map_smul (w i) (liDecomposablePositive (u i)))
    · rintro ⟨n,w,u,hw,rfl⟩
      refine ⟨∑ i, w i • liDecomposablePositive (u i), ⟨n,w,u,hw,rfl⟩, ?_⟩
      change e (∑ i, w i • liDecomposablePositive (u i)) = _
      rw [map_sum]
      exact Finset.sum_congr rfl (fun i _ => e.map_smul (w i) (liDecomposablePositive (u i)))
  have hg (a : Fin k → Fin d → ℂ) :
      g a = 0 ∨ ∃ (r : ℝ), 0 ≤ r ∧ ∃ y ∈ normFamily d k, g a = r • y := by
    let j := EuclideanSpace.equiv (Fin d) ℂ
    let u (i : Fin k) := j.symm (a i)
    by_cases hu : LinearIndependent ℂ u
    · obtain ⟨v,r,hv,hr,h⟩ := general_to_orthonormal u hu
      have ha : (fun i j' => u i j') = a := rfl
      rw [ha] at h
      have ht := traceCoord_pos v hv
      refine Or.inr ⟨r * traceCoord d k (pCoord v), mul_nonneg hr.le ht.le, normalizedProd v,
        ⟨v,hv,rfl⟩, ?_⟩
      change e (liDecomposablePositive a) = _
      rw [h, map_smul]
      change r • pCoord v = (r * traceCoord d k (pCoord v)) • ((traceCoord d k (pCoord v))⁻¹ • pCoord v)
      rw [smul_smul, mul_assoc, mul_inv_cancel₀ ht.ne', mul_one]
    · left
      have hn : ¬LinearIndependent ℂ a := fun h => hu (h.map' j.symm.toLinearMap
        (LinearMap.ker_eq_bot.mpr j.symm.injective))
      simp [g, zero_prod_of_dependent hn]
  have hK : ∀ y ∈ normFamily d k, ∃ (c : ℝ), 0 ≤ c ∧ ∃ a, y = c • g a := by
    rintro _ ⟨v, hv, rfl⟩
    exact ⟨(traceCoord d k (pCoord v))⁻¹, (inv_pos.mpr (traceCoord_pos v hv)).le,
      (fun i j => v i j), rfl⟩
  rw [img, sums_eq_zero_union_rays g _ hg hK]
  apply isClosed_singleton.union (isClosed_normalizedRaySet _ (traceCoord d k)
    (compact_convexHull_real _ (normFamily_compact d k)) _)
  intro x hx
  obtain ⟨ι, _, w, z, _, hw1, hz, hsum⟩ := mem_convexHull_iff_exists_fintype.mp hx
  rw [← hsum, map_sum]
  have hz' (i) := normFamily_trace (hz i)
  simpa only [map_smul, hz', smul_eq_mul, mul_one] using hw1

/-- The trace on the genuine exterior algebra is continuous in its complex module topology. -/
theorem continuous_liPositiveFormTrace (d k : ℕ) :
    @Continuous (FormAlgebra d) ℝ (moduleTopology ℂ (FormAlgebra d)) _ (liPositiveFormTrace d k) := by
  let : TopologicalSpace (FormAlgebra d) := moduleTopology ℂ (FormAlgebra d)
  have hc : Continuous (liFormCoordinates d) :=
    IsModuleTopology.continuous_of_linearMap (liFormCoordinates d).toLinearMap
  apply ((traceCoord d k).continuous.comp hc).congr
  intro x
  simp [traceCoord]

/-- The coordinate-plane trace is strictly positive on every nonzero element of the cone. -/
theorem liPositiveFormTrace_pos {d k : ℕ} {x : FormAlgebra d}
    (hx : x ∈ liPositiveSums d k) (hx0 : x ≠ 0) : 0 < liPositiveFormTrace d k x := by
  obtain ⟨n,w,u,hw,rfl⟩ := hx
  have hmap (i : Fin n) :
      liPositiveFormTrace d k (w i • liDecomposablePositive (u i)) =
        w i * liPositiveFormTrace d k (liDecomposablePositive (u i)) :=
    (liPositiveFormTrace d k).map_smul (w i) (liDecomposablePositive (u i))
  rw [map_sum]
  apply Finset.sum_pos'
  · intro i _
    rw [hmap, trace_formula]
    exact mul_nonneg (hw i) (Finset.sum_nonneg fun j _ => Complex.normSq_nonneg _)
  · have h : ∃ i, w i • liDecomposablePositive (u i) ≠ 0 := by
      by_contra! hz
      exact hx0 (by simp [hz])
    obtain ⟨i,hi⟩ := h
    have hwi : w i ≠ 0 := by
      intro he
      apply hi
      change (w i : ℂ) • liDecomposablePositive (u i) = 0
      rw [he, Complex.ofReal_zero, zero_smul]
    have hui : LinearIndependent ℂ (u i) := by
      by_contra hn
      apply hi
      change (w i : ℂ) • liDecomposablePositive (u i) = 0
      rw [zero_prod_of_dependent hn, smul_zero]
    refine ⟨i, Finset.mem_univ i, ?_⟩
    rw [hmap]
    exact mul_pos (lt_of_le_of_ne (hw i) (Ne.symm hwi)) (trace_pos _ hui)

/-- The cone of finite nonnegative sums of decomposable exterior products is closed
in the canonical complex module topology on the actual exterior algebra. -/
theorem liPositiveCone (d k : ℕ) :
    IsClosed[moduleTopology ℂ (FormAlgebra d)] (liPositiveSums d k) := by
  let : TopologicalSpace (FormAlgebra d) := moduleTopology ℂ (FormAlgebra d)
  have hc : Continuous (liFormCoordinates d) :=
    IsModuleTopology.continuous_of_linearMap (liFormCoordinates d).toLinearMap
  have h := (liPositiveCoordinates_closed d k).preimage hc
  rwa [Set.preimage_image_eq _ (liFormCoordinates d).injective] at h

end
end AnisotropicBarriers
