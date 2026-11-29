import Mathlib.Geometry.Convex.ConvexSpace.Defs
import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.Module.BigOperators
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.GroupWithZero.Finset

open scoped BigOperators

namespace AnisotropicBarriers

abbrev finiteLaw (α : Type*) := Convexity.StdSimplex ℝ α

def finiteLawSupport {α : Type*} (p : finiteLaw α) : Finset α :=
  p.weights.support

theorem finiteLawSupport_iff {α : Type*} (p : finiteLaw α) (x : α) :
    x ∈ finiteLawSupport p ↔ 0 < p.weights x := by
  rw [finiteLawSupport, Finsupp.mem_support_iff]
  constructor
  · intro h
    exact lt_of_le_of_ne (p.nonneg x) (Ne.symm h)
  · intro h
    exact ne_of_gt h

def finiteLawExpect {α M : Type*} [AddCommMonoid M] [Module ℝ M]
    (p : finiteLaw α) (f : α → M) : M :=
  ∑ x ∈ finiteLawSupport p, p.weights x • f x

def finiteLawMean {α : Type*} [AddCommMonoid α] [Module ℝ α]
    (p : finiteLaw α) : α :=
  finiteLawExpect p id

def finiteLawCentered {α M : Type*} [AddCommGroup M] [Module ℝ M]
    (p : finiteLaw α) (f : α → M) (x : α) : M :=
  f x - finiteLawExpect p f

theorem finiteLawExpect_centered {α M : Type*} [AddCommGroup M] [Module ℝ M]
    (p : finiteLaw α) (f : α → M) :
    finiteLawExpect p (finiteLawCentered p f) = 0 := by
  let s := finiteLawSupport p
  let μ := finiteLawExpect p f
  calc
    finiteLawExpect p (finiteLawCentered p f)
        = ∑ x ∈ s, p.weights x • (f x - μ) := by rfl
    _ = ∑ x ∈ s, (p.weights x • f x - p.weights x • μ) := by
          simp_rw [smul_sub]
    _ = (∑ x ∈ s, p.weights x • f x) - (∑ x ∈ s, p.weights x • μ) := by
          rw [Finset.sum_sub_distrib]
    _ = μ - (∑ x ∈ s, p.weights x • μ) := by rfl
    _ = μ - ((∑ x ∈ s, p.weights x) • μ) := by
          rw [← Finset.sum_smul]
    _ = μ - ((1 : ℝ) • μ) := by
          have htotal : (∑ x ∈ s, p.weights x) = 1 := by
            simpa [s, finiteLawSupport, Finsupp.sum] using p.total
          rw [htotal]
    _ = μ - μ := by simp
    _ = 0 := sub_self μ

noncomputable def finiteLawProduct {ι : Type*} [Fintype ι] (α : ι → Type*)
    (P : ∀ i, finiteLaw (α i)) : finiteLaw (∀ i, α i) := by
  classical
  let w : (∀ i, α i) →₀ ℝ :=
    { support := Fintype.piFinset (fun i => (P i).weights.support)
      toFun := fun x => ∏ i, (P i).weights (x i)
      mem_support_toFun := by
        intro x
        simp [Fintype.mem_piFinset, Finsupp.mem_support_iff,
          Finset.prod_ne_zero_iff] }
  refine ⟨w, ?_, ?_⟩
  · intro x
    exact Finset.prod_nonneg (fun i _ => (P i).nonneg (x i))
  · change (∑ x ∈ Fintype.piFinset (fun i => (P i).weights.support),
        ∏ i, (P i).weights (x i)) = 1
    rw [← Finset.prod_univ_sum]
    exact Finset.prod_eq_one (fun i _ => by
      simpa [Finsupp.sum] using (P i).total)

@[simp] theorem finiteLawProduct_weights {ι : Type*} [Fintype ι] {α : ι → Type*}
    (P : ∀ i, finiteLaw (α i)) (x : ∀ i, α i) :
    (finiteLawProduct α P).weights x = ∏ i, (P i).weights (x i) := rfl

@[simp] theorem finiteLawProduct_support {ι : Type*} [Fintype ι] {α : ι → Type*}
    (P : ∀ i, finiteLaw (α i)) :
    (finiteLawProduct α P).weights.support =
      (by classical exact Fintype.piFinset (fun i => (P i).weights.support)) := rfl

theorem finiteLawProduct_fin_zero {α : Fin 0 → Type*}
    (P : ∀ i, finiteLaw (α i)) :
    finiteLawProduct α P =
      (by
        classical
        exact Convexity.StdSimplex.single (fun i => Fin.elim0 i)) := by
  classical
  haveI : Unique ((i : Fin 0) → α i) :=
    { default := fun i => Fin.elim0 i
      uniq := fun f => by
        funext i
        exact Fin.elim0 i }
  exact Subsingleton.elim _ _

noncomputable def finiteLawReweight {α : Type*} (p : finiteLaw α)
    (q : finiteLaw ↥p.weights.support) : finiteLaw α :=
  q.map Subtype.val

theorem finiteLawReweight_support {α : Type*} (p : finiteLaw α)
    (q : finiteLaw ↥p.weights.support) :
    (finiteLawReweight p q).weights.support =
      q.weights.support.map
        (Function.Embedding.subtype (fun x : α => x ∈ p.weights.support)) := by
  simpa [finiteLawReweight] using
    (Finsupp.support_mapDomain_embedding
      (Function.Embedding.subtype (fun x : α => x ∈ p.weights.support)) q.weights)

theorem finiteLawReweight_weights {α : Type*} (p : finiteLaw α)
    (q : finiteLaw ↥p.weights.support) (x : ↥p.weights.support) :
    (finiteLawReweight p q).weights (x : α) = q.weights x := by
  simpa [finiteLawReweight] using
    (Finsupp.mapDomain_apply_of_injective
      (Subtype.val_injective :
        Function.Injective (Subtype.val : ↥p.weights.support → α)) x)


/-- A normalized nonnegative collection on a finite type is a finite law. -/
noncomputable def finiteLawFromWeights {α : Type*} [Fintype α] (w : α → ℝ)
    (hn : ∀ x, 0 ≤ w x) (ht : ∑ x, w x = 1) : finiteLaw α where
  weights := Finsupp.equivFunOnFinite.symm w
  nonneg x := by simpa using hn x
  total := by
    classical
    simpa [Finsupp.sum_fintype] using ht

/-- Push the probability mass through the centered value map. -/
noncomputable def finiteLawCenteredLaw {α M : Type*} [AddCommGroup M] [Module ℝ M]
    (p : finiteLaw α) (f : α → M) : finiteLaw M :=
  p.map (finiteLawCentered p f)

/-- A two-point law with distinct support points and positive original masses. -/
theorem finiteLawDuple_support {α : Type*} [DecidableEq α] {x y : α}
    (hxy : x ≠ y) {a b : ℝ} (ha : 0 < a) (hb : 0 < b) (ht : a + b = 1) :
    finiteLawSupport (Convexity.StdSimplex.duple x y ha.le hb.le ht) = {x,y} := by
  ext z
  rw [finiteLawSupport_iff]
  change 0 < (Finsupp.single x a + Finsupp.single y b) z ↔ z ∈ ({x,y} : Finset α)
  by_cases hx : z = x
  · subst z
    simp [Finsupp.single_apply, hxy, hxy.symm, ha]
  by_cases hy : z = y
  · subst z
    simp [Finsupp.single_apply, hxy, hxy.symm, hb]
  simp [Finsupp.single_apply, hx, Ne.symm hx, hy, Ne.symm hy]

theorem finiteLawReweight_single {α : Type*} (p : finiteLaw α)
    (x : ↥p.weights.support) :
    finiteLawReweight p (Convexity.StdSimplex.single x) =
      Convexity.StdSimplex.single (x : α) := by
  simp [finiteLawReweight]

theorem finiteLawExpect_single {α M : Type*} [AddCommMonoid M] [Module ℝ M]
    (x : α) (f : α → M) :
    finiteLawExpect (Convexity.StdSimplex.single x) f = f x := by
  classical
  simp [finiteLawExpect, finiteLawSupport, Convexity.StdSimplex.single]

end AnisotropicBarriers
