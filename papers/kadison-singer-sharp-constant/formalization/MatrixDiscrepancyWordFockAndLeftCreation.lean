import MatrixDiscrepancyTypedLocallyFiniteWordTree
import Mathlib.Analysis.InnerProductSpace.l2Space
import Mathlib.Analysis.InnerProductSpace.Adjoint

open scoped BigOperators
namespace AnisotropicBarriers
noncomputable section
local instance (α : Type*) : DecidableEq α := Classical.decEq α

/-- Two distinct letters for every original generator. -/
abbrev FockLetter (ι : Type*) := ι × Fin 2

/-- All finite words, including the empty word. -/
abbrev FockWord (ι : Type*) := List (FockLetter ι)

/-- The full (not finite-section) complex word Fock space. -/
abbrev fockModel (ι : Type*) := lp (fun _ : FockWord ι => ℂ) 2

/-- The canonical point mass at a word. -/
def fockDelta {ι : Type*} (w : FockWord ι) : fockModel ι := lp.single 2 w 1

def fockVacuum {ι : Type*} : fockModel ι := fockDelta []

/-- The Hilbert basis consists of the point masses of all finite words. -/
def fockBasis (ι : Type*) : HilbertBasis (FockWord ι) ℂ (fockModel ι) :=
  HilbertBasis.ofRepr (LinearIsometryEquiv.refl ℂ (fockModel ι))

@[simp] theorem fockBasis_apply {ι : Type*} (w : FockWord ι) :
    fockBasis ι w = fockDelta w := by
  calc
    fockBasis ι w = (fockBasis ι).repr.symm (lp.single 2 w 1) :=
      ((fockBasis ι).repr_symm_single w).symm
    _ = fockDelta w := by
      change (LinearIsometryEquiv.refl ℂ (fockModel ι)).symm (lp.single 2 w 1) = lp.single 2 w 1
      exact (LinearIsometryEquiv.refl ℂ (fockModel ι)).symm_apply_apply _

/-- Prefixing by a fixed letter is injective. -/
theorem fockPrefix_injective {ι : Type*} (a : FockLetter ι) :
    Function.Injective (List.cons a : FockWord ι → FockWord ι) := by
  intro x y h
  exact (List.cons.inj h).2

/-- Extend prefixing of the canonical basis isometrically to all of ℓ². -/
def fockCreationIsometry {ι : Type*} (a : FockLetter ι) : fockModel ι →ₗᵢ[ℂ] fockModel ι :=
  ((fockBasis ι).orthonormal.comp (List.cons a) (fockPrefix_injective a)).orthogonalFamily.linearIsometry

def fockCreation {ι : Type*} (a : FockLetter ι) : fockModel ι →L[ℂ] fockModel ι :=
  (fockCreationIsometry a).toContinuousLinearMap

@[simp] theorem fockCreation_delta {ι : Type*} (a : FockLetter ι) (w : FockWord ι) :
    fockCreation a (fockDelta w) = fockDelta (a :: w) := by
  change ((fockBasis ι).orthonormal.comp (List.cons a) (fockPrefix_injective a)).orthogonalFamily.linearIsometry
      (lp.single 2 w 1) = _
  rw [OrthogonalFamily.linearIsometry_apply_single]
  simp [LinearIsometry.toSpanSingleton_apply, fockDelta]

@[simp] theorem fockCreation_norm {ι : Type*} (a : FockLetter ι) (x : fockModel ι) :
    ‖fockCreation a x‖ = ‖x‖ := (fockCreationIsometry a).norm_map x

/-- The adjoint removes the matching first letter from the coordinate. -/
theorem fockAdjoint_apply {ι : Type*} (a : FockLetter ι) (x : fockModel ι) (w : FockWord ι) :
    ((fockCreation a).adjoint x) w = x (a :: w) := by
  have h := ContinuousLinearMap.adjoint_inner_right (fockCreation a) (fockDelta w) x
  rw [fockCreation_delta] at h
  simpa [fockDelta, lp.inner_single_left] using h

@[simp] theorem fockAdjoint_vacuum {ι : Type*} (a : FockLetter ι) :
    (fockCreation a).adjoint (fockVacuum : fockModel ι) = 0 := by
  apply lp.ext
  funext w
  rw [fockAdjoint_apply]
  simp [fockVacuum, fockDelta, lp.single_apply]

/-- On a basis word the adjoint deletes its first letter if it matches. -/
theorem fockAdjoint_delta {ι : Type*} (a b : FockLetter ι) (w : FockWord ι) :
    (fockCreation a).adjoint (fockDelta (b :: w)) =
      if a = b then fockDelta w else 0 := by
  by_cases h : a = b
  · subst b
    simp only [if_pos rfl]
    apply lp.ext
    funext z
    rw [fockAdjoint_apply]
    simp [fockDelta, lp.single_apply, Pi.single_apply]
  · simp only [if_neg h]
    apply lp.ext
    funext z
    rw [fockAdjoint_apply]
    simp [fockDelta, lp.single_apply, h, Ne.symm h]

/-- The coefficient of a created word is the coefficient of its tail. -/
theorem fockCreation_prefix_apply {ι : Type*} (a : FockLetter ι)
    (x : fockModel ι) (w : FockWord ι) : (fockCreation a x) (a :: w) = x w := by
  have h := (fockCreationIsometry a).inner_map_map (fockDelta w) x
  change inner ℂ (fockCreation a (fockDelta w)) (fockCreation a x) =
    inner ℂ (fockDelta w) x at h
  rw [fockCreation_delta] at h
  simpa [fockDelta, lp.inner_single_left] using h

/-- A created vector has no coefficients under a different first letter. -/
theorem fockCreation_other_apply {ι : Type*} (a b : FockLetter ι) (h : a ≠ b)
    (x : fockModel ι) (w : FockWord ι) : (fockCreation b x) (a :: w) = 0 := by
  have hdel : (fockCreation b).adjoint (fockDelta (a :: w)) = 0 := by
    rw [fockAdjoint_delta]
    simp [h, Ne.symm h]
  have hh := ContinuousLinearMap.adjoint_inner_left (fockCreation b) x (fockDelta (a :: w))
  rw [hdel] at hh
  simpa [fockDelta, lp.inner_single_left] using hh.symm

@[simp] theorem fockCreation_vacuum_coefficient {ι : Type*} (a : FockLetter ι)
    (x : fockModel ι) : (fockCreation a x) [] = 0 := by
  have h := ContinuousLinearMap.adjoint_inner_left (fockCreation a) x (fockVacuum : fockModel ι)
  rw [fockAdjoint_vacuum] at h
  simpa [fockVacuum, fockDelta, lp.inner_single_left] using h.symm

/-- The created vector is zero off its prefix cylinder and keeps all tail
coefficients on that cylinder. -/
theorem fockCreation_apply {ι : Type*} (a : FockLetter ι) (x : fockModel ι)
    (w : FockWord ι) : (fockCreation a x) w =
      match w with
      | [] => 0
      | b :: tail => if b = a then x tail else 0 := by
  cases w with
  | nil => exact fockCreation_vacuum_coefficient a x
  | cons b tail =>
    by_cases h : b = a
    · subst b
      simpa using fockCreation_prefix_apply a x tail
    · simpa [h] using fockCreation_other_apply b a h x tail

/-- Creation is killed by a different annihilation operator, and reversed by
the matching one. -/
theorem fockCreation_relations {ι : Type*} (a b : FockLetter ι) (x : fockModel ι) :
    (fockCreation a).adjoint (fockCreation b x) = if a = b then x else 0 := by
  by_cases h : a = b
  · subst b
    simp only [if_pos rfl]
    apply lp.ext
    funext w
    rw [fockAdjoint_apply, fockCreation_prefix_apply]
    simp
  · simp only [if_neg h]
    apply lp.ext
    funext w
    rw [fockAdjoint_apply, fockCreation_other_apply a b h]
    rfl

/-- Operator form of the creation–annihilation relations. -/
theorem fockCreation_adjoint_comp {ι : Type*} (a b : FockLetter ι) :
    (fockCreation a).adjoint ∘L fockCreation b =
      if a = b then ContinuousLinearMap.id ℂ (fockModel ι) else 0 := by
  apply ContinuousLinearMap.ext
  intro x
  by_cases h : a = b
  · simpa [h] using fockCreation_relations a b x
  · simpa [h] using fockCreation_relations a b x

/-- Distinct letters have orthogonal creation ranges. -/
theorem fockCreation_orthogonal {ι : Type*} {a b : FockLetter ι} (h : a ≠ b)
    (x y : fockModel ι) : inner ℂ (fockCreation a x) (fockCreation b y) = 0 := by
  rw [← ContinuousLinearMap.adjoint_inner_right, fockCreation_relations]
  simp [h]

@[simp] theorem fockVacuum_norm {ι : Type*} : ‖(fockVacuum : fockModel ι)‖ = 1 := by
  simpa [fockVacuum, fockDelta] using
    (lp.norm_single (E := fun _ : FockWord ι => ℂ) (by norm_num) [] (1 : ℂ))

/-- With no generators the empty word is the only word. -/
theorem fockWord_empty_alphabet (w : FockWord (Fin 0)) : w = [] := by
  cases w with
  | nil => rfl
  | cons a w => exact Fin.elim0 a.1

/-- No generators leaves precisely the one-dimensional vacuum space. -/
theorem fock_empty_alphabet (x : fockModel (Fin 0)) : x = x [] • fockVacuum := by
  apply lp.ext
  funext w
  rw [fockWord_empty_alphabet w]
  simp [fockVacuum, fockDelta, lp.single_apply]



def fockWordTree (ι : Type) [Fintype ι] [DecidableEq ι] : treeModel where
  TypeLabel := Unit
  Child := fun _ => FockLetter ι
  target := fun _ _ => ()
  dim := fun _ => 1
  dim_pos := fun _ => by decide
  edge := fun _ _ => 0

 
def fockWordToTree {ι : Type} [Fintype ι] [DecidableEq ι] (w : FockWord ι) :
    (fockWordTree ι).Word () :=
  ⟨w.map (fun a => ⟨(), a⟩), by
    induction w with
    | nil => trivial
    | cons a w ih => exact ⟨rfl, ih⟩⟩

def fockTreeToWord {ι : Type} [Fintype ι] [DecidableEq ι]
    (w : (fockWordTree ι).Word ()) : FockWord ι := w.val.map Sigma.snd

@[simp] theorem fockTreeToWord_wordToTree {ι : Type} [Fintype ι] [DecidableEq ι]
    (w : FockWord ι) : fockTreeToWord (fockWordToTree w) = w := by
  change (w.map (fun a => (⟨(), a⟩ : (fockWordTree ι).Step))).map Sigma.snd = w
  induction w with
  | nil => rfl
  | cons a w ih =>
    change a :: ((w.map (fun b => (⟨(), b⟩ : (fockWordTree ι).Step))).map Sigma.snd) = a :: w
    rw [ih]

@[simp] theorem fockWordToTree_treeToWord {ι : Type} [Fintype ι] [DecidableEq ι]
    (w : (fockWordTree ι).Word ()) : fockWordToTree (fockTreeToWord w) = w := by
  apply Subtype.ext
  change (w.val.map Sigma.snd).map (fun a => (⟨(), a⟩ : (fockWordTree ι).Step)) = w.val
  have h (xs : List (fockWordTree ι).Step) :
      (xs.map Sigma.snd).map (fun a => (⟨(), a⟩ : (fockWordTree ι).Step)) = xs := by
    induction xs with
    | nil => rfl
    | cons x xs ih =>
      rcases x with ⟨⟨⟩, a⟩
      change (⟨(), a⟩ : (fockWordTree ι).Step) ::
        ((xs.map Sigma.snd).map (fun b => (⟨(), b⟩ : (fockWordTree ι).Step))) = ⟨(), a⟩ :: xs
      rw [ih]
  exact h w.val

 
def fockWordTreeEquiv {ι : Type} [Fintype ι] [DecidableEq ι] :
    FockWord ι ≃ (fockWordTree ι).Word () where
  toFun := fockWordToTree
  invFun := fockTreeToWord
  left_inv := fockTreeToWord_wordToTree
  right_inv := fockWordToTree_treeToWord

 
theorem fockWordToTree_prefix {ι : Type} [Fintype ι] [DecidableEq ι]
    (a : FockLetter ι) (w : FockWord ι) :
    fockWordToTree (a :: w) = (fockWordTree ι).prepend a (fockWordToTree w) := by
  apply Subtype.ext
  rfl

/-- The two tags of one label have orthogonal creation ranges. -/
theorem fockTags_orthogonal {ι : Type*} (i : ι) (x y : fockModel ι) :
    inner ℂ (fockCreation (i, 0) x) (fockCreation (i, 1) y) = 0 := by
  apply fockCreation_orthogonal
  intro h
  have hh := congrArg Prod.snd h
  exact (by decide : (0 : Fin 2) ≠ 1) hh

/-- The two tags are distinct and repeated creations reach a non-vacuum word. -/
example : fockCreation ((0 : Fin 1), (0 : Fin 2))
    (fockCreation ((0 : Fin 1), (1 : Fin 2)) (fockVacuum : fockModel (Fin 1))) =
    fockDelta [((0 : Fin 1), (0 : Fin 2)), ((0 : Fin 1), (1 : Fin 2))] ∧
    (fockDelta [((0 : Fin 1), (0 : Fin 2)), ((0 : Fin 1), (1 : Fin 2))] : fockModel (Fin 1)) ≠ fockVacuum := by
  constructor
  · simp [fockVacuum]
  · intro h
    have he := congrArg (fun x : fockModel (Fin 1) => x []) h
    simp [fockDelta, fockVacuum, lp.single_apply] at he

end
end AnisotropicBarriers
