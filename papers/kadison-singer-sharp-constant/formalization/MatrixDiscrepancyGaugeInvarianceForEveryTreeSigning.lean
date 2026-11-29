import MatrixDiscrepancyHilbertDilationEdgeEqualsRectangularNorm
import Mathlib.Combinatorics.SimpleGraph.Acyclic
import Mathlib.Analysis.CStarAlgebra.Matrix

open Matrix SimpleGraph
open scoped BigOperators Matrix.Norms.L2Operator

namespace AnisotropicBarriers

noncomputable section
variable {V : Type*} [Fintype V] [DecidableEq V]

/-- A concrete root chosen separately in every connected component. -/
def forestRoot (G : SimpleGraph V) (v : V) : V :=
  (G.connectedComponentMk v).nonempty_supp.some

theorem forestRoot_reachable (G : SimpleGraph V) (v : V) : G.Reachable (forestRoot G v) v := by
  apply SimpleGraph.ConnectedComponent.exact
  exact (G.connectedComponentMk v).nonempty_supp.some_mem

/-- The unique simple path from the component root to a vertex. -/
def forestRootPath (G : SimpleGraph V) (v : V) : G.Path (forestRoot G v) v :=
  (forestRoot_reachable G v).some.toPath

/-- Product of actual edge signs along a finite walk. -/
def walkSign (σ : Sym2 V → ℂ) {G : SimpleGraph V} {u v : V} (p : G.Walk u v) : ℂ :=
  (p.edges.map σ).prod

theorem walkSign_sq (G : SimpleGraph V) (σ : Sym2 V → ℂ)
    (hσ : ∀ e ∈ G.edgeSet, σ e = 1 ∨ σ e = -1)
    {u v : V} (p : G.Walk u v) : walkSign σ p * walkSign σ p = 1 := by
  unfold walkSign
  rw [← List.prod_map_mul]
  apply List.prod_eq_one
  intro z hz
  obtain ⟨e, he, rfl⟩ := List.mem_map.mp hz
  rcases hσ e (p.edges_subset_edgeSet he) with h | h <;> simp [h]

/-- Componentwise root-to-vertex path product. -/
def vertexGauge (G : SimpleGraph V) (σ : Sym2 V → ℂ) (v : V) : ℂ :=
  walkSign σ (forestRootPath G v).1

theorem vertexGauge_sq (G : SimpleGraph V) (σ : Sym2 V → ℂ)
    (hσ : ∀ e ∈ G.edgeSet, σ e = 1 ∨ σ e = -1) (v : V) :
    vertexGauge G σ v * vertexGauge G σ v = 1 :=
  walkSign_sq G σ hσ (forestRootPath G v).1

/-- In a forest, root-to-neighbor path products differ by that edge sign. -/
theorem forestPathSign_adj (G : SimpleGraph V) (hG : G.IsAcyclic)
    (σ : Sym2 V → ℂ) (hσ : ∀ e ∈ G.edgeSet, σ e = 1 ∨ σ e = -1)
    {root x y : V} (p : G.Path root x) (q : G.Path root y) (hxy : G.Adj x y) :
    walkSign σ q.1 = walkSign σ p.1 * σ s(x, y) := by
  have hs : σ s(x, y) * σ s(x, y) = 1 := by
    rcases hσ s(x, y) ((G.mem_edgeSet).2 hxy) with h | h <;> simp [h]
  by_cases hx : x ∈ q.1.support
  · have he := hG.path_concat p.2 q.2 hxy hx
    rw [he]
    simp [walkSign, List.map_append, List.prod_append]
  · have hy := hG.mem_support_of_ne_mem_support_of_adj_of_isPath p.2 q.2 hxy hx
    have he := hG.path_concat q.2 p.2 hxy.symm hy
    have hp : walkSign σ p.1 = walkSign σ q.1 * σ s(x, y) := by
      rw [he]
      simp [walkSign, List.map_append, List.prod_append, Sym2.eq_swap]
    rw [hp]
    calc
      walkSign σ q.1 = walkSign σ q.1 * 1 := by simp
      _ = (walkSign σ q.1 * σ s(x, y)) * σ s(x, y) := by rw [mul_assoc, hs]

/-- The constructed signs satisfy the required edge-by-edge gauge equation. -/
theorem vertexGauge_adj (G : SimpleGraph V) (hG : G.IsAcyclic)
    (σ : Sym2 V → ℂ) (hσ : ∀ e ∈ G.edgeSet, σ e = 1 ∨ σ e = -1)
    {x y : V} (hxy : G.Adj x y) :
    vertexGauge G σ y = vertexGauge G σ x * σ s(x, y) := by
  have hc := SimpleGraph.ConnectedComponent.sound hxy.reachable
  have hr : forestRoot G y = forestRoot G x := by simp [forestRoot, hc]
  let p := forestRootPath G x
  let q : G.Path (forestRoot G x) y :=
    ⟨(forestRootPath G y).1.copy hr rfl, by simpa only [SimpleGraph.Walk.isPath_copy] using (forestRootPath G y).2⟩
  have h := forestPathSign_adj G hG σ hσ p q hxy
  simpa [p, q, vertexGauge, walkSign] using h

/-- Weighted adjacency, with an arbitrary real weight on each unoriented edge. -/
def forestAdjacency (G : SimpleGraph V) (weight : Sym2 V → ℝ) : Matrix V V ℂ := by
  classical
  exact Matrix.of fun x y => if G.Adj x y then (weight s(x, y) : ℂ) else 0

/-- The actual signed weighted adjacency. -/
def signedForestAdjacency (G : SimpleGraph V) (weight : Sym2 V → ℝ)
    (σ : Sym2 V → ℂ) : Matrix V V ℂ := by
  classical
  exact Matrix.of fun x y => if G.Adj x y then σ s(x, y) * (weight s(x, y) : ℂ) else 0

/-- Vertex signs, constructed from component-rooted path products, remove every
edge sign by actual diagonal conjugation. This includes an empty forest. -/
theorem treeSignGauge (G : SimpleGraph V) (hG : G.IsAcyclic)
    (weight : Sym2 V → ℝ) (σ : Sym2 V → ℂ)
    (hσ : ∀ e ∈ G.edgeSet, σ e = 1 ∨ σ e = -1) :
    ∃ d : V → ℂ, (∀ v, d v = 1 ∨ d v = -1) ∧
      Matrix.diagonal d * signedForestAdjacency G weight σ * Matrix.diagonal d =
        forestAdjacency G weight := by
  classical
  refine ⟨vertexGauge G σ, fun v => mul_self_eq_one_iff.mp (vertexGauge_sq G σ hσ v), ?_⟩
  ext x y
  rw [Matrix.mul_diagonal, Matrix.diagonal_mul]
  by_cases hxy : G.Adj x y
  · simp only [signedForestAdjacency, forestAdjacency, Matrix.of_apply, if_pos hxy]
    have hy := vertexGauge_adj G hG σ hσ hxy
    have hx2 := vertexGauge_sq G σ hσ x
    have hs2 : σ s(x, y) * σ s(x, y) = 1 := by
      rcases hσ s(x, y) ((G.mem_edgeSet).2 hxy) with h | h <;> simp [h]
    rw [hy]
    calc
      vertexGauge G σ x * (σ s(x, y) * ↑(weight s(x, y))) *
          (vertexGauge G σ x * σ s(x, y)) =
        (vertexGauge G σ x * vertexGauge G σ x) *
          (σ s(x, y) * σ s(x, y)) * ↑(weight s(x, y)) := by ring
      _ = ↑(weight s(x, y)) := by rw [hx2, hs2]; ring
  · simp [signedForestAdjacency, forestAdjacency, hxy]

/-- The unsigned real weighted adjacency is Hermitian. -/
theorem forestAdjacency_hermitian (G : SimpleGraph V) (weight : Sym2 V → ℝ) :
    (forestAdjacency G weight).IsHermitian := by
  classical
  apply Matrix.IsHermitian.ext
  intro x y
  by_cases h : G.Adj x y
  · have hs := h.symm
    simp [forestAdjacency, h, hs, Sym2.eq_swap]
  · have hs : ¬ G.Adj y x := fun h' => h h'.symm
    simp [forestAdjacency, h, hs]

/-- Signed adjacency is Hermitian whenever edge signs are real signs. -/
theorem signedForestAdjacency_hermitian (G : SimpleGraph V) (weight : Sym2 V → ℝ)
    (σ : Sym2 V → ℂ) (hσ : ∀ e ∈ G.edgeSet, σ e = 1 ∨ σ e = -1) :
    (signedForestAdjacency G weight σ).IsHermitian := by
  classical
  apply Matrix.IsHermitian.ext
  intro x y
  by_cases h : G.Adj x y
  · have hs := h.symm
    rcases hσ s(x, y) ((G.mem_edgeSet).2 h) with he | he
    · simp [signedForestAdjacency, h, hs, Sym2.eq_swap, he]
    · simp [signedForestAdjacency, h, hs, Sym2.eq_swap, he]
  · have hs : ¬ G.Adj y x := fun h' => h h'.symm
    simp [signedForestAdjacency, h, hs]

/-- A vertex-sign diagonal is self-adjoint and involutive. -/
theorem signDiagonal_properties (d : V → ℂ) (hd : ∀ v, d v = 1 ∨ d v = -1) :
    (Matrix.diagonal d : Matrix V V ℂ)ᴴ = Matrix.diagonal d ∧
      Matrix.diagonal d * Matrix.diagonal d = 1 := by
  constructor
  · apply (Matrix.isHermitian_diagonal_iff.mpr ?_).eq
    intro v
    rcases hd v with h | h <;> simp [h, IsSelfAdjoint]
  · rw [Matrix.diagonal_mul_diagonal, ← Matrix.diagonal_one]
    congr 1
    funext v
    rcases hd v with h | h <;> simp [h]

/-- Any finite diagonal sign matrix has operator norm at most one; the
empty-dimensional case is included. -/
theorem signDiagonal_norm_le (d : V → ℂ) (hd : ∀ v, d v = 1 ∨ d v = -1) :
    ‖(Matrix.diagonal d : Matrix V V ℂ)‖ ≤ 1 := by
  rw [Matrix.l2_opNorm_diagonal]
  apply (pi_norm_le_iff_of_nonneg (by norm_num)).mpr
  intro v
  rcases hd v with h | h <;> simp [h]

/-- Multiplication of a rectangular operator by vertex sign matrices on the
left and right preserves its exact Euclidean operator norm. -/
theorem rectangular_sign_norm {L R : Type*} [Fintype L] [Fintype R]
    [DecidableEq L] [DecidableEq R] (d : L → ℂ) (e : R → ℂ)
    (hd : ∀ v, d v = 1 ∨ d v = -1) (he : ∀ v, e v = 1 ∨ e v = -1)
    (A : Matrix L R ℂ) :
    ‖Matrix.diagonal d * A * Matrix.diagonal e‖ = ‖A‖ := by
  let D : Matrix L L ℂ := Matrix.diagonal d
  let E : Matrix R R ℂ := Matrix.diagonal e
  have hD : ‖D‖ ≤ 1 := signDiagonal_norm_le d hd
  have hE : ‖E‖ ≤ 1 := signDiagonal_norm_le e he
  have hD2 : D * D = 1 := by
    rw [show D = Matrix.diagonal d from rfl, Matrix.diagonal_mul_diagonal, ← Matrix.diagonal_one]
    congr 1
    funext x
    rcases hd x with h | h <;> simp [h]
  have hE2 : E * E = 1 := by
    rw [show E = Matrix.diagonal e from rfl, Matrix.diagonal_mul_diagonal, ← Matrix.diagonal_one]
    congr 1
    funext x
    rcases he x with h | h <;> simp [h]
  have bound (B : Matrix L R ℂ) : ‖D * B * E‖ ≤ ‖B‖ := by
    calc
      ‖D * B * E‖ ≤ ‖D * B‖ * ‖E‖ := Matrix.l2_opNorm_mul _ _
      _ ≤ (‖D‖ * ‖B‖) * ‖E‖ := by gcongr; exact Matrix.l2_opNorm_mul _ _
      _ ≤ (1 * ‖B‖) * 1 := by gcongr
      _ = ‖B‖ := by ring
  apply le_antisymm (bound A)
  have hh := bound (D * A * E)
  have heq : D * (D * A * E) * E = A := by
    calc
      D * (D * A * E) * E = (D * D) * A * (E * E) := by simp [Matrix.mul_assoc]
      _ = A := by rw [hD2, hE2]; simp
  rw [heq] at hh
  exact hh

/-- Off-diagonal rectangular block, retaining the original vertex indices. -/
def forestRectangle {L R : Type*} [Fintype L] [Fintype R] [DecidableEq L] [DecidableEq R]
    (G : SimpleGraph (L ⊕ R)) (weight : Sym2 (L ⊕ R) → ℝ)
    (σ : Sym2 (L ⊕ R) → ℂ) : Matrix L R ℂ :=
  Matrix.of fun x y => signedForestAdjacency G weight σ (Sum.inl x) (Sum.inr y)

/-- The unsigned rectangular block. -/
def unsignedForestRectangle {L R : Type*} [Fintype L] [Fintype R] [DecidableEq L] [DecidableEq R]
    (G : SimpleGraph (L ⊕ R)) (weight : Sym2 (L ⊕ R) → ℝ) : Matrix L R ℂ :=
  Matrix.of fun x y => forestAdjacency G weight (Sum.inl x) (Sum.inr y)

/-- Every signing has exactly the same rectangular operator norm. -/
theorem forestRectangle_norm {L R : Type*} [Fintype L] [Fintype R] [DecidableEq L] [DecidableEq R]
    (G : SimpleGraph (L ⊕ R)) (hG : G.IsAcyclic) (weight : Sym2 (L ⊕ R) → ℝ)
    (σ : Sym2 (L ⊕ R) → ℂ) (hσ : ∀ e ∈ G.edgeSet, σ e = 1 ∨ σ e = -1) :
    ‖forestRectangle G weight σ‖ = ‖unsignedForestRectangle G weight‖ := by
  obtain ⟨d, hd, hmatrix⟩ := treeSignGauge G hG weight σ hσ
  let dl := fun x : L => d (Sum.inl x)
  let dr := fun y : R => d (Sum.inr y)
  have hb : Matrix.diagonal dl * forestRectangle G weight σ * Matrix.diagonal dr =
      unsignedForestRectangle G weight := by
    ext x y
    have h := congrArg (fun M : Matrix (L ⊕ R) (L ⊕ R) ℂ => M (Sum.inl x) (Sum.inr y)) hmatrix
    simpa [Matrix.mul_diagonal, Matrix.diagonal_mul, forestRectangle, unsignedForestRectangle, dl, dr] using h
  rw [← hb]
  exact (rectangular_sign_norm dl dr (fun x => hd (Sum.inl x)) (fun y => hd (Sum.inr y)) _).symm

/-- The unsigned rectangular matrix as a genuine Hilbert-space operator. -/
def forestRectangleOperator {L R : Type*} [Fintype L] [Fintype R] [DecidableEq L] [DecidableEq R]
    (G : SimpleGraph (L ⊕ R)) (weight : Sym2 (L ⊕ R) → ℝ) :
    EuclideanSpace ℂ R →L[ℂ] EuclideanSpace ℂ L :=
  (Matrix.toEuclideanLin.trans LinearMap.toContinuousLinearMap) (unsignedForestRectangle G weight)

/-- The common signed rectangular norm equals the true upper spectral edge of
the unsigned Hermitian dilation, including the empty case. -/
theorem forestRectangle_edge {L R : Type*} [Fintype L] [Fintype R] [DecidableEq L] [DecidableEq R]
    (G : SimpleGraph (L ⊕ R)) (hG : G.IsAcyclic) (weight : Sym2 (L ⊕ R) → ℝ)
    (σ : Sym2 (L ⊕ R) → ℂ) (hσ : ∀ e ∈ G.edgeSet, σ e = 1 ∨ σ e = -1) :
    ‖forestRectangle G weight σ‖ =
      sSup (spectrum ℝ (hilbertDilation (forestRectangleOperator G weight))) := by
  rw [forestRectangle_norm G hG weight σ hσ, dilationNorm]
  rfl

/-- The two supplied parts form a bipartition of the actual forest. -/
def RespectsBipartition {L R : Type*} (G : SimpleGraph (L ⊕ R)) : Prop :=
  (∀ x y, ¬G.Adj (Sum.inl x) (Sum.inl y)) ∧
  (∀ x y, ¬G.Adj (Sum.inr x) (Sum.inr y))

/-- In a bipartite forest, the original unsigned adjacency has precisely the
zero diagonal blocks and adjoint off-diagonal blocks of the dilation. -/
theorem forestAdjacency_block {L R : Type*} [Fintype L] [Fintype R]
    [DecidableEq L] [DecidableEq R] (G : SimpleGraph (L ⊕ R))
    (weight : Sym2 (L ⊕ R) → ℝ) (hbi : RespectsBipartition G) :
    forestAdjacency G weight = Matrix.fromBlocks 0 (unsignedForestRectangle G weight)
      (unsignedForestRectangle G weight)ᴴ 0 := by
  classical
  ext (x | x) (y | y)
  · simp [forestAdjacency, hbi.1]
  · rfl
  · have h := (forestAdjacency_hermitian G weight).apply (Sum.inr x) (Sum.inl y)
    simpa [unsignedForestRectangle] using h.symm
  · simp [forestAdjacency, hbi.2]

/-- The signed original adjacency has the corresponding signed off-diagonal block. -/
theorem signedForestAdjacency_block {L R : Type*} [Fintype L] [Fintype R]
    [DecidableEq L] [DecidableEq R] (G : SimpleGraph (L ⊕ R))
    (weight : Sym2 (L ⊕ R) → ℝ) (σ : Sym2 (L ⊕ R) → ℂ)
    (hσ : ∀ e ∈ G.edgeSet, σ e = 1 ∨ σ e = -1) (hbi : RespectsBipartition G) :
    signedForestAdjacency G weight σ = Matrix.fromBlocks 0 (forestRectangle G weight σ)
      (forestRectangle G weight σ)ᴴ 0 := by
  classical
  ext (x | x) (y | y)
  · simp [signedForestAdjacency, hbi.1]
  · rfl
  · have h := (signedForestAdjacency_hermitian G weight σ hσ).apply (Sum.inr x) (Sum.inl y)
    simpa [forestRectangle] using h.symm
  · simp [signedForestAdjacency, hbi.2]

end
end AnisotropicBarriers
