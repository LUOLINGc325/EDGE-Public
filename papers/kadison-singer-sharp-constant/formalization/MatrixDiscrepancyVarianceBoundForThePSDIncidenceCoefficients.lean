import MatrixDiscrepancyIncidenceMatricesAndTheirThreeCovarianceParts
import MatrixDiscrepancyNormOfTheGroupedTreeChildShift
import Mathlib.Combinatorics.SimpleGraph.LapMatrix

open Matrix
open scoped BigOperators Matrix.Norms.L2Operator

namespace AnisotropicBarriers
noncomputable section
local instance (α : Type*) : DecidableEq α := Classical.decEq α

/-- The square-sum of the actual PSD endpoint incidence matrices. -/
def endpointVarianceMatrix (m k h : ℕ) :
    Matrix (endpointVertices m k h) (endpointVertices m k h) ℝ :=
  ∑ g : EndpointGroupIndex m k h, endpointIncidenceMatrix g * endpointIncidenceMatrix g

def endpointVarianceSquared (m k h : ℕ) : ℝ := ‖endpointVarianceMatrix m k h‖

def endpointVarianceValue (m k h : ℕ) : ℝ := Real.sqrt (endpointVarianceSquared m k h)

/-- The square sum is exactly k times the original incidence sum. -/
theorem endpointVarianceMatrix_eq (m k h : ℕ) (hk : 2 ≤ k) :
    endpointVarianceMatrix m k h = (k : ℝ) • endpointIncidenceSum m k h := by
  simp only [endpointVarianceMatrix, endpointIncidenceMatrix_square _ hk,
    endpointIncidenceSum, Finset.smul_sum]

/-- Exact variance, without a bound or asymptotic approximation. -/
theorem endpointVarianceSquared_eq (m k h : ℕ) (hk : 2 ≤ k) :
    endpointVarianceSquared m k h = (k : ℝ) * ‖endpointIncidenceSum m k h‖ := by
  rw [endpointVarianceSquared, endpointVarianceMatrix_eq m k h hk, norm_smul]
  simp [Real.norm_eq_abs, abs_of_nonneg (show (0 : ℝ) ≤ k by positivity)]

/-- For a positive number of groups and positive depth, H has a positive root diagonal. -/
theorem endpointIncidenceSum_ne_zero (m k h : ℕ) (hm : 0 < m) (hh : 0 < h) :
    endpointIncidenceSum m k h ≠ 0 := by
  intro hz
  have hd := endpointIncidenceSum_diagonal (endpointRoot m k h)
  rw [endpointIncidenceCount_root m k h hh] at hd
  rw [hz] at hd
  simp only [Matrix.zero_apply] at hd
  have hm' : (0 : ℝ) < m := by exact_mod_cast hm
  linarith

/-- The unnormalised variance is strictly positive for every nondegenerate tree. -/
theorem endpointVarianceSquared_pos (m k h : ℕ) (hm : 0 < m) (hk : 2 ≤ k) (hh : 0 < h) :
    0 < endpointVarianceSquared m k h := by
  rw [endpointVarianceSquared_eq m k h hk]
  apply mul_pos
  · exact_mod_cast (show 0 < k by omega)
  · exact norm_pos_iff.mpr (endpointIncidenceSum_ne_zero m k h hm hh)

/-- The covariance's diagonal is uniformly bounded by m+1, including root and leaves. -/
theorem endpointIncidence_diagonal_le (m k h : ℕ) (x : endpointVertices m k h) :
    endpointIncidenceSum m k h x x ≤ (m : ℝ) + 1 := by
  rw [endpointIncidenceSum_diagonal]
  have hh := endpointIncidenceCount_le x
  exact_mod_cast hh

/-- The diagonal contribution itself obeys the matrix Loewner bound. -/
theorem endpointIncidence_diagonal_loewner (m k h : ℕ) :
    (((m : ℝ) + 1) • (1 : Matrix (endpointVertices m k h) (endpointVertices m k h) ℝ) -
      Matrix.diagonal (fun x => (endpointIncidenceCount x : ℝ))).PosSemidef := by
  have heq : ((m : ℝ) + 1) • (1 : Matrix (endpointVertices m k h) (endpointVertices m k h) ℝ) -
      Matrix.diagonal (fun x => (endpointIncidenceCount x : ℝ)) =
      Matrix.diagonal (fun x => ((m : ℝ) + 1) - (endpointIncidenceCount x : ℝ)) := by
    ext i j
    by_cases hij : i = j <;> simp [Matrix.diagonal_apply, Matrix.one_apply, hij]
  rw [heq]
  apply Matrix.PosSemidef.diagonal
  intro x
  have hb := endpointIncidenceCount_le x
  have hb' : (endpointIncidenceCount x : ℝ) ≤ (m : ℝ) + 1 := by exact_mod_cast hb
  exact sub_nonneg.mpr hb'

/-- The root is isolated in the actual sibling graph. -/
theorem endpointSibling_root (m k h : ℕ) (x : endpointVertices m k h) :
    endpointSiblingMatrix m k h (endpointRoot m k h) x = 0 := by
  unfold endpointSiblingMatrix
  split_ifs with hs
  · rcases hs with ⟨_, g, hne, _, hmem, _⟩
    rw [endpointGroup] at hmem
    rcases Finset.mem_insert.mp hmem with heq | hc
    · exact (hne heq).elim
    · rcases Finset.mem_image.mp hc with ⟨j, _, hj⟩
      have hl := congrArg (fun v : endpointVertices m k h =>
        (endpointTree m k).level v.val) hj
      simp [endpointChild, treeModel.level_child, endpointRoot] at hl
  · rfl

open scoped MatrixOrder
variable {m k h : ℕ}

 
def endpointSiblingGraph (m k h : ℕ) : SimpleGraph (endpointVertices m k h) where
  Adj x y := x ≠ y ∧ ∃ g : EndpointGroupIndex m k h,
    x ≠ g.1.val ∧ y ≠ g.1.val ∧ x ∈ endpointGroup g.1.val g.1.property g.2 ∧
      y ∈ endpointGroup g.1.val g.1.property g.2
  symm := ⟨fun _ _ ⟨hne,g,hx,hy,hxm,hym⟩ => ⟨hne.symm,g,hy,hx,hym,hxm⟩⟩
  loopless := ⟨fun _ ha => ha.1 rfl⟩

noncomputable instance endpointSiblingDecidable (m k h : ℕ) :
    DecidableRel (endpointSiblingGraph m k h).Adj := Classical.decRel _

theorem endpointSiblingGraph_matrix (m k h : ℕ) :
    (endpointSiblingGraph m k h).adjMatrix ℝ = endpointSiblingMatrix m k h := by
  ext x y
  change (if (endpointSiblingGraph m k h).Adj x y then (1:ℝ) else 0) = _
  unfold endpointSiblingMatrix
  simp only [endpointSiblingGraph]
  split_ifs <;> simp_all

/-- A nonroot vertex sees exactly the other child vertices in its unique parent
group. The two deleted vertices are the parent and the vertex itself. -/
theorem endpointSibling_neighbors (x : endpointVertices m k h) (hx : x ≠ endpointRoot m k h) :
    ∃ g : EndpointGroupIndex m k h, x ≠ g.1.val ∧ x ∈ endpointGroup g.1.val g.1.property g.2 ∧
      (endpointSiblingGraph m k h).neighborFinset x =
        ((endpointGroup g.1.val g.1.property g.2).erase g.1.val).erase x := by
  obtain ⟨g,⟨hn,hmem⟩,hu⟩ := endpointParentGroup_unique x hx
  refine ⟨g,hn,hmem,?_⟩
  ext y
  rw [SimpleGraph.mem_neighborFinset]
  simp only [Finset.mem_erase]
  constructor
  · rintro ⟨hne,t,hxt,hyt,htx,hty⟩
    have ht : t = g := hu t ⟨hxt,htx⟩
    subst t
    exact ⟨hne.symm,hyt,hty⟩
  · rintro ⟨hne,hny,hmy⟩
    exact ⟨hne.symm,g,hn,hny,hmem,hmy⟩

theorem endpointSibling_degree (x : endpointVertices m k h) (hk : 2 ≤ k) :
    (endpointSiblingGraph m k h).degree x = if x = endpointRoot m k h then 0 else k-2 := by
  by_cases hx : x = endpointRoot m k h
  · subst x
    rw [ite_eq_left rfl, ← SimpleGraph.card_neighborFinset_eq_degree]
    apply Finset.card_eq_zero.mpr
    apply Finset.eq_empty_iff_forall_notMem.mpr
    intro y hy
    have ha := (SimpleGraph.mem_neighborFinset _ _ _).mp hy
    have he := congrArg (fun A : Matrix (endpointVertices m k h) (endpointVertices m k h) ℝ =>
      A (endpointRoot m k h) y) (endpointSiblingGraph_matrix m k h)
    change (if (endpointSiblingGraph m k h).Adj _ y then (1:ℝ) else 0) = _ at he
    rw [ite_eq_left ha,endpointSibling_root] at he
    exact one_ne_zero he
  · rw [ite_eq_right hx, ← SimpleGraph.card_neighborFinset_eq_degree]
    obtain ⟨g,hn,hm,he⟩ := endpointSibling_neighbors x hx
    have hp : g.1.val ∈ endpointGroup g.1.val g.1.property g.2 := by simp [endpointGroup]
    rw [he,Finset.card_erase_of_mem (Finset.mem_erase.mpr ⟨hn,hm⟩),Finset.card_erase_of_mem hp,
      endpointGroup_card _ _ _ hk]
    omega

/-- The sibling adjacency is bounded above by (k−2)I, including singleton cliques.
The graph Laplacian is positive by its quadratic form, a sum of squared differences. -/
theorem endpointSibling_loewner (m k h : ℕ) (hk : 2 ≤ k) :
    (((k-2 : ℕ) : ℝ) • (1 : Matrix (endpointVertices m k h) (endpointVertices m k h) ℝ) -
      endpointSiblingMatrix m k h).PosSemidef := by
  let G := endpointSiblingGraph m k h
  let c : ℝ := ((k-2 : ℕ) : ℝ)
  have hd : (Matrix.diagonal (fun x => c - (G.degree x : ℝ))).PosSemidef := by
    apply Matrix.PosSemidef.diagonal
    intro x
    apply sub_nonneg.mpr
    change ((endpointSiblingGraph m k h).degree x : ℝ) ≤ ((k-2 : ℕ) : ℝ)
    rw [endpointSibling_degree x hk]
    split_ifs <;> simp
  have he : Matrix.diagonal (fun x => c - (G.degree x : ℝ)) + G.lapMatrix ℝ =
      c • (1 : Matrix _ _ ℝ) - endpointSiblingMatrix m k h := by
    rw [SimpleGraph.lapMatrix,endpointSiblingGraph_matrix,SimpleGraph.degMatrix]
    ext i j
    by_cases hij : i=j <;> simp [hij,smul_eq_mul]
  rw [← he]
  exact hd.add (G.posSemidef_lapMatrix ℝ)

/-- At k=2 all sibling cliques are singletons. -/
theorem endpointSibling_two (m h : ℕ) : endpointSiblingMatrix m 2 h = 0 := by
  rw [← endpointSiblingGraph_matrix]
  ext x y
  rw [SimpleGraph.adjMatrix_apply]
  have hd : (endpointSiblingGraph m 2 h).degree x = 0 := by
    simpa using endpointSibling_degree x (by decide)
  have he : (endpointSiblingGraph m 2 h).neighborFinset x = ∅ := Finset.card_eq_zero.mp hd
  have hn : ¬ (endpointSiblingGraph m 2 h).Adj x y := by
    intro ha
    have hm := (SimpleGraph.mem_neighborFinset _ x y).mpr ha
    rw [he] at hm
    exact Finset.notMem_empty _ hm
  simp [hn]

private theorem endpoint_psd_norm_le {ι : Type*} [Fintype ι] [DecidableEq ι] [Nonempty ι]
    (A : Matrix ι ι ℝ) (hA : A.PosSemidef) (c : ℝ) (hc : 0 ≤ c)
    (hbound : (c • 1 - A).PosSemidef) : ‖A‖ ≤ c := by
  have hle : A ≤ algebraMap ℝ (Matrix ι ι ℝ) c := by
    rw [Algebra.algebraMap_eq_smul_one]
    exact Matrix.le_iff.mpr hbound
  have heig := (le_algebraMap_iff_spectrum_le hA.isHermitian.isSelfAdjoint).mp hle
  have hnorm : ‖A‖ = ‖hA.isHermitian.eigenvalues‖ := by
    conv_lhs => rw [hA.isHermitian.spectral_theorem]
    simp only [Unitary.conjStarAlgAut_apply, ← Unitary.coe_star, CStarRing.norm_mul_coe_unitary,
      CStarRing.norm_coe_unitary_mul,Matrix.l2_opNorm_diagonal]
    rfl
  rw [hnorm]
  apply (pi_norm_le_iff_of_nonneg hc).mpr
  intro i
  rw [Real.norm_eq_abs,abs_of_nonneg (hA.eigenvalues_nonneg i)]
  exact heig _ (hA.isHermitian.eigenvalues_mem_spectrum_real i)

/-- Add the diagonal count, parent–child adjacency and sibling bounds in the original
real matrix order, then use positivity of the incidence covariance to bound its norm. -/
theorem endpointIncidence_norm_bound (m k h : ℕ) (hk : 2 ≤ k) (hh : 0 < h) :
    ‖endpointIncidenceSum m k h‖ ≤ (Real.sqrt (m:ℝ) + Real.sqrt ((k-1:ℕ):ℝ))^2 := by
  let V := endpointVertices m k h
  have : Nonempty V := ⟨endpointRoot m k h⟩
  let A := endpointChildrenMatrix m k h + (endpointChildrenMatrix m k h)ᵀ
  let b : ℝ := 2 * Real.sqrt ((m*(k-1):ℕ):ℝ)
  let c : ℝ := ((k-2:ℕ):ℝ)
  obtain ⟨_, _, ha, hab, _⟩ := endpointChildNorm m k h hh
  have hA : A ≤ algebraMap ℝ (Matrix V V ℝ) b := by
    apply le_algebraMap_of_spectrum_le _ ha.isSelfAdjoint
    intro t ht
    exact (Real.le_norm_self _).trans ((spectrum.norm_le_norm_of_mem ht).trans hab)
  have hA' : (b • (1 : Matrix V V ℝ) - A).PosSemidef := by
    rw [Algebra.algebraMap_eq_smul_one] at hA
    exact Matrix.le_iff.mp hA
  obtain ⟨_, hH, hdecomp, _⟩ := endpointIncidence m k h hk hh
  have hbound := ((endpointIncidence_diagonal_loewner m k h).add hA').add (endpointSibling_loewner m k h hk)
  have he : (((m:ℝ)+1) • (1 : Matrix V V ℝ) - Matrix.diagonal (fun x => (endpointIncidenceCount x : ℝ))) +
      (b • 1 - A) + (c • 1 - endpointSiblingMatrix m k h) =
      (((m:ℝ)+1)+b+c) • 1 - endpointIncidenceSum m k h := by
    rw [hdecomp]
    simp only [add_smul,A]
    abel
  rw [he] at hbound
  have hcoeff : ((m:ℝ)+1)+b+c = (Real.sqrt (m:ℝ) + Real.sqrt ((k-1:ℕ):ℝ))^2 := by
    have hdiff : ((k-2:ℕ):ℝ) + 1 = ((k-1:ℕ):ℝ) := by
      exact_mod_cast (show (k-2)+1 = k-1 by omega)
    dsimp [b,c]
    rw [Nat.cast_mul,Real.sqrt_mul (by positivity)]
    nlinarith [Real.sq_sqrt (show 0 ≤ (m:ℝ) by positivity),
      Real.sq_sqrt (show 0 ≤ ((k-1:ℕ):ℝ) by positivity)]
  rw [hcoeff] at hbound
  exact endpoint_psd_norm_le _ hH _ (sq_nonneg _) hbound

theorem endpointVariance_bound (m k h : ℕ) (hk : 2 ≤ k) (hh : 0 < h) :
    endpointVarianceValue m k h ≤ Real.sqrt (k:ℝ) * (Real.sqrt (m:ℝ) + Real.sqrt ((k-1:ℕ):ℝ)) := by
  rw [endpointVarianceValue,endpointVarianceSquared_eq m k h hk,Real.sqrt_mul (by positivity)]
  apply mul_le_mul_of_nonneg_left _ (Real.sqrt_nonneg _)
  calc
    _ ≤ Real.sqrt ((Real.sqrt (m:ℝ) + Real.sqrt ((k-1:ℕ):ℝ))^2) :=
      Real.sqrt_le_sqrt (endpointIncidence_norm_bound m k h hk hh)
    _ = _ := Real.sqrt_sq (add_nonneg (Real.sqrt_nonneg _) (Real.sqrt_nonneg _))

/-- For the actual finite incidence coefficients, the variance is positive and its
square root has the stated sharp-scale upper estimate. -/
theorem endpointVariance (m k h : ℕ) (hm : 0 < m) (hk : 2 ≤ k) (hh : 0 < h) :
    (endpointVarianceValue m k h)^2 = ‖∑ g : EndpointGroupIndex m k h, endpointIncidenceMatrix g ^ 2‖ ∧
    ‖∑ g : EndpointGroupIndex m k h, endpointIncidenceMatrix g ^ 2‖ = (k:ℝ) * ‖endpointIncidenceSum m k h‖ ∧
    0 < endpointVarianceSquared m k h ∧
    endpointVarianceValue m k h ≤ Real.sqrt (k:ℝ) * (Real.sqrt (m:ℝ) + Real.sqrt ((k-1:ℕ):ℝ)) := by
  have hp := endpointVarianceSquared_pos m k h hm hk hh
  refine ⟨?_, ?_, hp, endpointVariance_bound m k h hk hh⟩
  · simpa only [endpointVarianceValue,endpointVarianceSquared,endpointVarianceMatrix,pow_two] using
      Real.sq_sqrt hp.le
  · simpa only [endpointVarianceSquared,endpointVarianceMatrix,pow_two] using endpointVarianceSquared_eq m k h hk
/-- The one-group, one-child tree has a single rank-one coefficient of norm two:
its variance squared is four and its sibling matrix vanishes. -/
theorem endpointVariance_witness :
    endpointSiblingMatrix 1 2 1 = 0 ∧ ‖endpointIncidenceSum 1 2 1‖ = 2 ∧
      endpointVarianceSquared 1 2 1 = 4 ∧ endpointVarianceValue 1 2 1 = 2 := by
  let root := endpointRoot 1 2 1
  let g : EndpointGroupIndex 1 2 1 := (⟨root,by decide⟩,0)
  have hall (e : EndpointGroupIndex 1 2 1) : e = g := by
    apply Prod.ext
    · apply Subtype.ext
      apply Subtype.ext
      apply ((endpointTree 1 2).level_eq_zero_iff _).mp
      have he := e.1.property
      omega
    · exact Subsingleton.elim _ _
  have hg : endpointIncidenceSum 1 2 1 = endpointIncidenceMatrix g := by
    unfold endpointIncidenceSum
    apply Finset.sum_eq_single g
    · intro t _ hne
      exact (hne (hall t)).elim
    · simp
  let H := endpointIncidenceSum 1 2 1
  have hsq : H * H = (2:ℝ) • H := by
    change endpointIncidenceSum 1 2 1 * endpointIncidenceSum 1 2 1 = (2:ℝ) • endpointIncidenceSum 1 2 1
    rw [hg]
    exact endpointIncidenceMatrix_square g (by decide)
  have hstar : Hᴴ = H := (endpointIncidenceSum_psd 1 2 1).isHermitian.eq
  have hn := CStarRing.norm_star_mul_self (x := H)
  change ‖Hᴴ * H‖ = ‖H‖ * ‖H‖ at hn
  rw [hstar,hsq,norm_smul] at hn
  have hpos : 0 < ‖H‖ := norm_pos_iff.mpr (endpointIncidenceSum_ne_zero 1 2 1 (by decide) (by decide))
  have hnorm : ‖H‖ = 2 := by
    norm_num at hn
    rcases hn with h | h
    · exact h.symm
    · exact (norm_pos_iff.mp hpos h).elim
  have hvar : endpointVarianceSquared 1 2 1 = 4 := by
    rw [endpointVarianceSquared_eq 1 2 1 (by decide),hnorm]
    norm_num
  refine ⟨endpointSibling_two 1 1,hnorm,hvar,?_⟩
  change Real.sqrt (endpointVarianceSquared 1 2 1) = 2
  calc
    _ = Real.sqrt ((2:ℝ)^2) := congrArg Real.sqrt (by rw [hvar]; norm_num)
    _ = 2 := Real.sqrt_sq (by norm_num)

end
end AnisotropicBarriers
