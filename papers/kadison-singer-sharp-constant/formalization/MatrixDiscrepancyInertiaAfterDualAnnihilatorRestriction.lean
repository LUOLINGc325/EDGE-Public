import MatrixDiscrepancyHermitianSpacesAndLoewnerOrder
import Mathlib.Analysis.Matrix.Spectrum
import Mathlib.Analysis.InnerProductSpace.Dual
import Mathlib.Analysis.Matrix.Hermitian
import Mathlib.LinearAlgebra.Dual.Lemmas
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.NormNum

open scoped InnerProductSpace ComplexConjugate Matrix
open Module Submodule
noncomputable section
namespace AnisotropicBarriers
namespace DualInertia

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℂ E] [FiniteDimensional ℂ E]
variable {T : E →ₗ[ℂ] E}
local notation "dims" => finrank ℂ E

def compress (T : E →ₗ[ℂ] E) (M : Submodule ℂ E) : M →ₗ[ℂ] M :=
  M.orthogonalProjectionOnto.toLinearMap ∘ₗ T ∘ₗ M.subtype

theorem symm_compress (h : T.IsSymmetric) (M : Submodule ℂ E) :
    (compress T M).IsSymmetric := by
  intro x y
  simpa [compress] using h (x : E) (y : E)

theorem expansion (h : T.IsSymmetric) (x : E) :
    (inner ℂ x (T x)).re =
      ∑ i, h.eigenvalues rfl i * Complex.normSq ((h.eigenvectorBasis (n := dims) rfl).repr x i) := by
  let b := h.eigenvectorBasis (n := dims) rfl
  rw [← b.repr.inner_map_map x (T x), PiLp.inner_apply, Complex.re_sum]
  apply Finset.sum_congr rfl
  intro i _
  change (inner ℂ (b.repr x i) (b.repr (T x) i)).re = _
  rw [RCLike.inner_apply, h.eigenvectorBasis_apply_self_apply (n := dims) rfl]
  change (((h.eigenvalues (n := dims) rfl i : ℂ) * b.repr x i) * conj (b.repr x i)).re = _
  rw [mul_assoc, Complex.mul_conj, ← Complex.ofReal_mul, Complex.ofReal_re]

def coord (h : T.IsSymmetric) : E ≃ₗ[ℂ] (Fin dims → ℂ) :=
  (h.eigenvectorBasis rfl).toBasis.equivFun

def espace (h : T.IsSymmetric) (s : Set (Fin dims)) : Submodule ℂ E :=
  (Pi.spanSubset ℂ s).map (coord h).symm.toLinearMap

theorem dimspace (h : T.IsSymmetric) (s : Set (Fin dims)) :
    finrank ℂ (espace h s) = s.ncard := by
  rw [espace, LinearEquiv.finrank_map_eq, Pi.dim_spanSubset]

theorem memspace (h : T.IsSymmetric) (s : Set (Fin dims)) (x : E) :
    x ∈ espace h s ↔ ∀ i ∉ s, (h.eigenvectorBasis (n := dims) rfl).repr x i = 0 := by
  rw [espace, Submodule.mem_map_equiv, Pi.mem_spanSubset_iff]
  simp only [LinearEquiv.symm_symm, coord, Module.Basis.equivFun_apply,
    OrthonormalBasis.coe_toBasis_repr_apply]

def sel (h : T.IsSymmetric) (σ : ℝ) : Set (Fin dims) :=
  {i | 0 < σ * h.eigenvalues rfl i}

def idx (h : T.IsSymmetric) (σ : ℝ) : ℕ := (sel h σ).ncard

theorem strict (h : T.IsSymmetric) (σ : ℝ) {x : E}
    (hx : x ∈ espace h (sel h σ)) (hn : x ≠ 0) : 0 < σ * (inner ℂ x (T x)).re := by
  classical
  let b := h.eigenvectorBasis (n := dims) rfl
  have hc := (memspace h (sel h σ) x).mp hx
  have he : ∃ i, b.repr x i ≠ 0 := by
    by_contra! hz
    apply hn
    apply b.repr.injective
    ext i
    simpa using hz i
  obtain ⟨i, hi⟩ := he
  have hi' : i ∈ sel h σ := by_contra fun n ↦ hi (hc i n)
  rw [expansion h, Finset.mul_sum]
  simp_rw [← mul_assoc]
  apply Finset.sum_pos'
  · intro j _
    by_cases hj : j ∈ sel h σ
    · exact mul_nonneg (le_of_lt hj) (Complex.normSq_nonneg _)
    · simp [hc j hj]
  · exact ⟨i, Finset.mem_univ _, mul_pos hi' (Complex.normSq_pos.mpr hi)⟩

theorem weak (h : T.IsSymmetric) (σ : ℝ) {x : E}
    (hx : x ∈ espace h (sel h σ)ᶜ) : σ * (inner ℂ x (T x)).re ≤ 0 := by
  classical
  have hc := (memspace h (sel h σ)ᶜ x).mp hx
  rw [expansion h, Finset.mul_sum]
  simp_rw [← mul_assoc]
  apply Finset.sum_nonpos
  intro i _
  by_cases hi : i ∈ sel h σ
  · simp [hc i (by simpa using hi)]
  · exact mul_nonpos_of_nonpos_of_nonneg (le_of_not_gt hi) (Complex.normSq_nonneg _)

theorem dimsplit (h : T.IsSymmetric) (σ : ℝ) :
    idx h σ + finrank ℂ (espace h (sel h σ)ᶜ) = dims := by
  rw [idx, dimspace, Set.ncard_add_ncard_compl]
  simp

theorem ambient_dim (h : T.IsSymmetric) (hi : Function.Injective T) :
    idx h 1 + idx h (-1) = dims := by
  have hn (i : Fin dims) : h.eigenvalues rfl i ≠ 0 := by
    intro hz
    apply (h.eigenvectorBasis rfl).orthonormal.ne_zero i
    apply hi
    simp [hz]
  have hc : (sel h 1)ᶜ = sel h (-1) := by
    ext i
    simp only [Set.mem_compl_iff, sel, Set.mem_ofPred_eq, one_mul, neg_one_mul, neg_pos, not_lt]
    exact ⟨fun hl ↦ lt_of_le_of_ne hl (hn i), le_of_lt⟩
  rw [idx, idx, ← hc, Set.ncard_add_ncard_compl]
  simp

theorem signbound {A B C : Type*} [AddCommGroup A] [Module ℂ A] [FiniteDimensional ℂ A]
    [AddCommGroup B] [Module ℂ B] [FiniteDimensional ℂ B]
    [AddCommGroup C] [Module ℂ C] [FiniteDimensional ℂ C]
    (a : A →ₗ[ℂ] E) (b : B →ₗ[ℂ] E) (c : C →ₗ[ℂ] E)
    (ha : Function.Injective a) (q : E → ℝ) (h0 : q 0 = 0)
    (hadd : ∀ x y, q (a x + b y) = q (a x) + q (b y))
    (hA : ∀ x, q (a x) ≤ 0) (hB : ∀ y ≠ 0, q (b y) < 0)
    (hC : ∀ z ≠ 0, 0 < q (c z)) :
    finrank ℂ A + finrank ℂ B + finrank ℂ C ≤ dims := by
  let L := (a.coprod b).coprod (-c)
  have hi : Function.Injective L := by
    apply (LinearMap.ker_eq_bot).mp
    apply LinearMap.ker_eq_bot'.mpr
    rintro ⟨⟨x,y⟩,z⟩ hz
    have he : a x + b y = c z := by
      exact sub_eq_zero.mp (by simpa [L, LinearMap.coprod_apply, sub_eq_add_neg] using hz)
    have heq := hadd x y
    rw [he] at heq
    have hb' : q (b y) ≤ 0 := by
      by_cases hy : y = 0
      · simp [hy, h0]
      · exact (hB y hy).le
    have hz0 : z = 0 := by
      by_contra hn
      linarith [hC z hn, hA x]
    subst z
    simp [h0] at heq
    have hy0 : y = 0 := by
      by_contra hn
      linarith [hB y hn, hA x]
    subst y
    have hx : x = 0 := ha (by simpa using he)
    simp [hx]
  simpa only [Module.finrank_prod] using (LinearMap.finrank_le_finrank_of_injective hi)

def qr (L : E →ₗ[ℂ] E) (x : E) : ℝ := (inner ℂ x (L x)).re

omit [FiniteDimensional ℂ E] in
@[simp] theorem qr0 (L : E →ₗ[ℂ] E) : qr L 0 = 0 := by simp [qr]

theorem side {U V : Type*}
    [NormedAddCommGroup U] [InnerProductSpace ℂ U] [FiniteDimensional ℂ U]
    [NormedAddCommGroup V] [InnerProductSpace ℂ V] [FiniteDimensional ℂ V]
    {A : U →ₗ[ℂ] U} {B : V →ₗ[ℂ] V}
    (hT : T.IsSymmetric) (hA : A.IsSymmetric) (hB : B.IsSymmetric)
    (f : U →ₗ[ℂ] E) (g : V →ₗ[ℂ] E) (hf : Function.Injective f) (σ : ℝ)
    (hs : ∀ x y, qr T (f x + g y) = qr A x + qr B y) :
    finrank ℂ U + idx hB (-σ) + idx hT σ ≤ dims + idx hA σ := by
  let Z := espace hA (sel hA σ)ᶜ
  let N := espace hB (sel hB (-σ))
  let P := espace hT (sel hT σ)
  have hfx (x : U) : qr T (f x) = qr A x := by simpa using hs x 0
  have hgy (y : V) : qr T (g y) = qr B y := by simpa using hs 0 y
  have hbound := signbound (f.comp Z.subtype) (g.comp N.subtype) P.subtype
    (hf.comp Subtype.coe_injective) (fun x ↦ σ * qr T x) (by simp)
    (fun x y ↦ by simp only [LinearMap.comp_apply, Submodule.subtype_apply, hs, hfx, hgy, mul_add])
    (fun x ↦ by
      change σ * qr T (f (x : U)) ≤ 0
      rw [hfx]
      exact weak hA σ x.property)
    (fun y hy ↦ by
      change σ * qr T (g (y : V)) < 0
      rw [hgy]
      have hw := strict hB (-σ) y.property (by simpa using hy)
      change 0 < -σ * qr B y at hw
      linarith)
    (fun z hz ↦ strict hT σ z.property (by simpa using hz))
  have hdim := dimsplit hA σ
  rw [dimspace hB, dimspace hT] at hbound
  change finrank ℂ Z + idx hB (-σ) + idx hT σ ≤ dims at hbound
  change idx hA σ + finrank ℂ Z = finrank ℂ U at hdim
  omega

omit [FiniteDimensional ℂ E] in
theorem symm_inv (e : E ≃ₗ[ℂ] E) (he : e.toLinearMap.IsSymmetric) :
    e.symm.toLinearMap.IsSymmetric := by
  intro x y
  simpa using (he (e.symm x) (e.symm y)).symm

theorem perp (e : E ≃ₗ[ℂ] E) (he : e.toLinearMap.IsSymmetric) (M : Submodule ℂ E) :
    idx (symm_compress (symm_inv e he) Mᗮ) (-1) + finrank ℂ M =
      idx he (-1) + idx (symm_compress he M) 1 := by
  let f := M.subtype
  let g := e.symm.toLinearMap.comp Mᗮ.subtype
  have hfg (x : M) (y : Mᗮ) :
      qr e.toLinearMap (f x + g y) = qr (compress e.toLinearMap M) x +
        qr (compress e.symm.toLinearMap Mᗮ) y := by
    have hxy : inner ℂ (x : E) (y : E) = 0 :=
      Submodule.inner_right_of_mem_orthogonal x.property y.property
    have hyx : inner ℂ (e.symm (y : E)) (e (x : E)) = 0 := by
      simpa using ((he (e.symm (y : E)) (x : E)).symm.trans
        (by simpa using (Submodule.inner_left_of_mem_orthogonal x.property y.property)))
    have hyy : inner ℂ (e.symm (y : E)) (y : E) = inner ℂ (y : E) (e.symm (y : E)) :=
      symm_inv e he _ _
    simp [qr, f, g, compress, inner_add_left, inner_add_right, hxy, hyx, hyy]
  have hleft := side he (symm_compress he M) (symm_compress (symm_inv e he) Mᗮ)
    f g Subtype.coe_injective 1 hfg
  have hright := side he (symm_compress (symm_inv e he) Mᗮ) (symm_compress he M)
    g f (e.symm.injective.comp Subtype.coe_injective) (-1) (fun y x ↦ by
      simpa only [add_comm] using hfg x y)
  simp only [neg_neg] at hright
  have hsum := ambient_dim he e.injective
  have hdim := M.finrank_add_finrank_orthogonal
  omega

def riesz : E ≃ₗ⋆[ℂ] Module.Dual ℂ E := by
  letI := FiniteDimensional.complete ℂ E
  exact (InnerProductSpace.toDual ℂ E).toLinearEquiv.trans LinearMap.toContinuousLinearMap.symm

theorem riesz_comap_ann (M : Submodule ℂ E) :
    M.dualAnnihilator.comap (riesz (E := E)).toLinearMap = Mᗮ := by
  ext x
  rw [Submodule.mem_comap, Submodule.mem_dualAnnihilator, M.mem_orthogonal]
  change (∀ y ∈ M, inner ℂ x y = 0) ↔ (∀ y ∈ M, inner ℂ y x = 0)
  exact forall_congr' (fun _ ↦ forall_congr' (fun _ ↦ inner_eq_zero_symm))

def restIndex (h : T.IsSymmetric) (M : Submodule ℂ E) (σ : ℝ) : ℕ :=
  idx (symm_compress h M) σ

/-- The index of the Hermitian form on the given algebraic dual subspace, computed
in conjugate-linear Riesz coordinates. -/
def dualIndex (h : T.IsSymmetric) (S : Submodule ℂ (Module.Dual ℂ E)) (σ : ℝ) : ℕ :=
  restIndex h (S.comap (riesz (E := E)).toLinearMap) σ

end DualInertia

open DualInertia

/-- The inverse form on the dual annihilator has the stated negative index.
The additive formulation avoids truncated natural subtraction and allows isotropic restrictions. -/
theorem inertiaSchur {ι : Type*} [Fintype ι] [DecidableEq ι]
    (D : matrixModel ι) (hu : IsUnit D.val.det)
    (M : Submodule ℂ (EuclideanSpace ℂ ι)) :
    dualIndex (Matrix.isSymmetric_toEuclideanLin_iff.mpr D.property.inv)
      M.dualAnnihilator (-1) + finrank ℂ M =
    idx (Matrix.isSymmetric_toEuclideanLin_iff.mpr D.property) (-1) +
      idx (symm_compress (Matrix.isSymmetric_toEuclideanLin_iff.mpr D.property) M) 1 := by
  let e : EuclideanSpace ℂ ι ≃ₗ[ℂ] EuclideanSpace ℂ ι :=
    LinearEquiv.ofLinearMap D.val.toEuclideanLin D.val⁻¹.toEuclideanLin
      (by rw [← Matrix.toLpLin_mul_same, D.val.mul_nonsing_inv hu, Matrix.toLpLin_one])
      (by rw [← Matrix.toLpLin_mul_same, D.val.nonsing_inv_mul hu, Matrix.toLpLin_one])
  unfold dualIndex
  rw [riesz_comap_ann]
  exact perp e (Matrix.isSymmetric_toEuclideanLin_iff.mpr D.property) M

namespace InertiaSchurWitness

def testD : matrixModel (Fin 2) := ⟨!![(1 : ℂ), 0; 0, -1], by
  rw [Matrix.IsHermitian]
  ext i j
  fin_cases i <;> fin_cases j <;> simp [Matrix.conjTranspose_apply]⟩
def testv : EuclideanSpace ℂ (Fin 2) := WithLp.toLp 2 ![(1 : ℂ), 1]

theorem testv_ne : testv ≠ 0 := by
  intro h
  have h0 := congrArg (fun x : EuclideanSpace ℂ (Fin 2) => x 0) h
  norm_num [testv] at h0

theorem testiso : matrixQuadratic testD.val testv = 0 := by
  norm_num [matrixQuadratic, testD, testv, Matrix.mulVec, dotProduct, Fin.sum_univ_two]

theorem testunit : IsUnit testD.val.det := by
  norm_num [testD, Matrix.det_fin_two]

example := inertiaSchur testD testunit (Submodule.span ℂ {testv})

def singularD : Matrix (Fin 2) (Fin 2) ℂ := !![1, 0; 0, 0]
def firstCoord : (Fin 2 → ℂ) →ₗ[ℂ] ℂ := LinearMap.proj 0

theorem singular_radical (v : Fin 2 → ℂ) : singularD *ᵥ v = 0 ↔ firstCoord v = 0 := by
  simp only [firstCoord, LinearMap.proj_apply]
  constructor
  · intro h
    have hh := congrFun h 0
    simpa [singularD, Matrix.mulVec, dotProduct, Fin.sum_univ_two] using hh
  · intro h
    ext i
    fin_cases i <;> simp [singularD, Matrix.mulVec, dotProduct, Fin.sum_univ_two, h]

theorem quotientForm (v : Fin 2 → ℂ) :
    matrixQuadratic singularD (WithLp.toLp 2 v) =
      matrixQuadratic (1 : Matrix (Fin 1) (Fin 1) ℂ) (WithLp.toLp 2 (fun _ => firstCoord v)) := by
  simp [matrixQuadratic, singularD, firstCoord, Matrix.mulVec, dotProduct, Fin.sum_univ_two]

theorem firstCoord_surjective : Function.Surjective firstCoord := by
  intro z
  exact ⟨fun _ => z, rfl⟩

def radicalQuotient : ((Fin 2 → ℂ) ⧸ LinearMap.ker firstCoord) ≃ₗ[ℂ] ℂ :=
  firstCoord.quotKerEquivOfSurjective firstCoord_surjective

theorem quotientRep (v : Fin 2 → ℂ) :
    radicalQuotient (Submodule.Quotient.mk v) = firstCoord v :=
  firstCoord.quotKerEquivOfSurjective_apply_mk firstCoord_surjective v

def quotientD : matrixModel (Fin 1) := ⟨1, Matrix.isHermitian_one⟩
theorem quotientUnit : IsUnit quotientD.val.det := by simp [quotientD]
example := inertiaSchur quotientD quotientUnit (⊥ : Submodule ℂ (EuclideanSpace ℂ (Fin 1)))

end InertiaSchurWitness

end AnisotropicBarriers
