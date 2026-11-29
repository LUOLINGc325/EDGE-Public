import MatrixDiscrepancyGardingConeGeometry
import Mathlib.Analysis.Calculus.LocalExtr.Polynomial
import Mathlib.RingTheory.MvPolynomial.EulerIdentity

open Polynomial Filter
open scoped BigOperators
namespace AnisotropicBarriers
noncomputable section
variable {ι : Type*} [Fintype ι]

/-- A directional derivative of a homogeneous degree-(n+1) polynomial has degree n. -/
theorem interiorDerivative_homogeneous (p : CoordinatePolynomial ι) (n : ℕ)
    (hp : p.IsHomogeneous (n+1)) (V : Matrix ι ι ℂ) :
    (directional V p).IsHomogeneous n := by
  unfold directional
  apply MvPolynomial.IsHomogeneous.sum
  intro ij _
  simpa using (hp.pderiv (i := ij)).C_mul (V ij.1 ij.2)

/-- A Hermitian direction preserves the real restriction. -/
theorem interiorDerivative_real (h : coneModel ι) (V : matrixModel ι) :
    RealOnHermitian (directional V.val h.polynomial) := by
  intro A
  exact directional_real_of_hermitian A V h.polynomial h.realRestriction


private theorem interior_sum_positive {α : Type*} (s : Multiset α) (h : s ≠ 0)
    (f : α → ℝ) (hf : ∀ a ∈ s, 0 < f a) : 0 < (s.map f).sum := by
  induction s using Multiset.induction with
  | empty => exact (h rfl).elim
  | cons a s ih =>
    rw [Multiset.map_cons, Multiset.sum_cons]
    have ha := hf a (Multiset.mem_cons_self _ _)
    by_cases hs : s = 0
    · simpa [hs] using ha
    · exact add_pos ha (ih hs fun b hb => hf b (Multiset.mem_cons_of_mem hb))

/-- Every interior direction differentiates the polynomial positively at every
point of its cone, including degree one. -/
theorem interiorDerivative_positive (h : coneModel ι) (hd : 0 < h.degree)
    (V A : matrixModel ι) (hV : V ∈ hyperbolicOpenCone h)
    (hA : A ∈ hyperbolicOpenCone h) :
    0 < (coordinateEval A.val (directional V.val h.polynomial)).re := by
  let k := gardReorient h V hV
  have hkA : A ∈ hyperbolicOpenCone k := by
    change A ∈ hyperbolicOpenCone (gardReorient h V hV)
    rw [gardReorient_same]
    exact hA
  let p := realCoordinateLine k.polynomial A k.direction
  have hp : 0 < p.eval 0 := by
    have hp' := gardOpen_positive k A hkA
    have h0 : p.eval 0 = (coordinateEval A.val k.polynomial).re := by
      simpa [p, strictLinePoint] using congrArg Complex.re (strictLine_eval k A k.direction 0)
    rw [h0]
    exact hp'
  have hdeg : 0 < p.natDegree := by
    rw [(nuijLineDegree k A).1]
    exact hd
  have hroots : p.roots ≠ 0 := Multiset.card_pos.mp (by rw [← (k.line_splits A).natDegree_eq_card_roots]; exact hdeg)
  have hsum : 0 < (p.roots.map fun z => 1 / (0-z)).sum := by
    apply interior_sum_positive p.roots hroots
    intro z hz
    have hz' := (mem_hyperbolicOpenCone_iff k A).mp hkA z hz
    exact one_div_pos.mpr (by linarith)
  have hder := (k.line_splits A).eval_derivative_eq_eval_mul_sum hp.ne'
  have hpos : 0 < p.derivative.eval 0 := by rw [hder]; exact mul_pos hp hsum
  have hid : p.derivative.eval 0 = (coordinateEval A.val (directional V.val h.polynomial)).re := by
    rw [← Polynomial.coeff_zero_eq_eval_zero, Polynomial.coeff_derivative]
    simpa [p, k, gardReorient] using realCoordinateLine_coeff_one h.polynomial A V
  linarith

/-- Rolle's theorem, counting multiplicities, gives every root of the derivative. -/
private theorem interiorDerivative_splits {p : ℝ[X]} (hs : p.Splits) :
    p.derivative.Splits := by
  apply Polynomial.splits_iff_card_roots.mpr
  apply Nat.le_antisymm p.derivative.card_roots'
  have hcount := p.card_roots_le_derivative
  rw [← hs.natDegree_eq_card_roots] at hcount
  rw [Polynomial.natDegree_derivative]
  omega

/-- Differentiation in the line direction commutes with restriction to its real line. -/
theorem interiorDerivative_line (h : coneModel ι) (A V : matrixModel ι) :
    realCoordinateLine (directional V.val h.polynomial) A V =
      (realCoordinateLine h.polynomial A V).derivative := by
  apply Polynomial.map_injective Complex.ofRealHom Complex.ofReal_injective
  rw [realCoordinateLine_complexification _ (interiorDerivative_real h V),
    ← Polynomial.derivative_map, realCoordinateLine_complexification _ h.realRestriction,
    coordinateLine_directional]

/-- The actual directional derivative, with its differentiating direction as base. -/
def interiorDerivativeCone (h : coneModel ι) (hd : 0 < h.degree)
    (V : matrixModel ι) (hV : V ∈ hyperbolicOpenCone h) : coneModel ι where
  polynomial := directional V.val h.polynomial
  degree := h.degree - 1
  direction := V
  realRestriction := interiorDerivative_real h V
  homogeneous := interiorDerivative_homogeneous _ _ (by
    rw [show h.degree - 1 + 1 = h.degree by omega]
    exact h.homogeneous) _
  direction_positive := interiorDerivative_positive h hd V V hV hV
  line_splits := fun A => by
    rw [interiorDerivative_line h A V]
    exact interiorDerivative_splits ((gardReorient h V hV).line_splits A)

/-- The original cone is connected, contains V, and is positive for the derivative. -/
theorem interiorDerivativeCone_contains (h : coneModel ι) (hd : 0 < h.degree)
    (V : matrixModel ι) (hV : V ∈ hyperbolicOpenCone h) :
    hyperbolicOpenCone h ⊆ hyperbolicOpenCone (interiorDerivativeCone h hd V hV) := by
  rw [(gardCone (interiorDerivativeCone h hd V hV)).1]
  exact (gardCone h).2.2.1.isPreconnected.subset_connectedComponentIn hV
    (fun A hA => interiorDerivative_positive h hd V A hV hA)

private theorem interiorDerivative_constant (k : coneModel ι) (hk : k.degree = 0) :
    ∃ c : ℝ, 0 < c ∧ k.polynomial = MvPolynomial.C (c : ℂ) ∧
      hyperbolicOpenCone k = Set.univ := by
  let z := k.polynomial.coeff 0
  have hom : k.polynomial.IsHomogeneous 0 := hk ▸ k.homogeneous
  have hconst : k.polynomial = MvPolynomial.C z :=
    MvPolynomial.totalDegree_eq_zero_iff_eq_C.mp
      (Nat.eq_zero_of_le_zero hom.totalDegree_le)
  have he : coordinateEval k.direction.val k.polynomial = z := by
    calc
      _ = coordinateEval k.direction.val (MvPolynomial.C z) :=
        congrArg (coordinateEval k.direction.val) hconst
      _ = z := by simp [coordinateEval]
  have him : z.im = 0 := by
    apply Complex.conj_eq_iff_im.mp
    rw [← he]
    exact k.realRestriction k.direction
  have hz : (z.re : ℂ) = z := by
    apply Complex.ext <;> simp [him]
  have hpos := k.direction_positive
  rw [he] at hpos
  exact ⟨z.re, hpos, hconst.trans (congrArg MvPolynomial.C hz.symm), gardOpen_zero_degree k hk⟩

/-- Differentiating in any interior direction preserves hyperbolicity and includes
the entire original open cone. For degree one the derivative is a positive real
constant and its open cone is the whole Hermitian space. -/
theorem interiorDerivativeHyperbolic (h : coneModel ι) (hd : 0 < h.degree)
    (V : matrixModel ι) (hV : V ∈ hyperbolicOpenCone h) :
    (∀ A ∈ hyperbolicOpenCone h, 0 < (coordinateEval A.val (directional V.val h.polynomial)).re) ∧
    ∃ k : coneModel ι, k.polynomial = directional V.val h.polynomial ∧
      k.degree = h.degree - 1 ∧ k.direction = V ∧
      hyperbolicOpenCone h ⊆ hyperbolicOpenCone k ∧
      (∀ E ∈ hyperbolicOpenCone h, E ∈ HyperbolicDirections k) ∧
      (h.degree = 1 → ∃ c : ℝ, 0 < c ∧ k.polynomial = MvPolynomial.C (c : ℂ) ∧
        hyperbolicOpenCone k = Set.univ) := by
  let k := interiorDerivativeCone h hd V hV
  have hsub := interiorDerivativeCone_contains h hd V hV
  refine ⟨fun A hA => interiorDerivative_positive h hd V A hV hA, k, rfl, rfl, rfl, hsub,
    fun E hE => gardInteriorDirection k E (hsub hE), fun hd1 => ?_⟩
  apply interiorDerivative_constant k
  change h.degree - 1 = 0
  omega

/-- In dimension one, differentiating the coordinate determinant gives a
positive constant with full cone. -/
example : let h := diagonalDeterminantCone (ι := Fin 1)
    ∃ c : ℝ, 0 < c ∧ directional h.direction.val h.polynomial = MvPolynomial.C (c : ℂ) := by
  dsimp only
  let h := diagonalDeterminantCone (ι := Fin 1)
  have hd : h.degree = 1 := by simp [h, diagonalDeterminantCone]
  obtain ⟨_, k, hpoly, _, _, _, _, hconst⟩ :=
    interiorDerivativeHyperbolic h (by omega) h.direction (gardDirection_mem h)
  obtain ⟨c, hc, heq, _⟩ := hconst hd
  exact ⟨c, hc, hpoly.symm.trans heq⟩

end
end AnisotropicBarriers

