import MatrixDiscrepancyPairedDeterminantAndCovariance
import MatrixDiscrepancyUnitLineSplitAndProjectedPairs
import MatrixDiscrepancyCongruenceOfPairedPolynomials
import MatrixDiscrepancyMaximumGradientDirectionInASchurSplit

open Matrix
open scoped BigOperators ComplexOrder
namespace AnisotropicBarriers
noncomputable section
set_option maxHeartbeats 400000
variable {ι Λ : Type*} [Fintype ι] [DecidableEq ι] [Fintype Λ]

/-- Unit complex phases do not change a rank-one update. -/
theorem phaseRankOne (z : ℂ) (hz : z * star z = 1) (v : ι → ℂ) :
    rankOneMatrix (z • v) (z • v) = rankOneMatrix v v := by
  ext i j
  simp only [rankOneMatrix, Matrix.vecMulVec_apply, Pi.smul_apply, smul_eq_mul,
    Pi.star_apply, star_mul]
  calc
    (z * v i) * (star (v j) * star z) = (z * star z) * (v i * star (v j)) := by ring
    _ = _ := by rw [hz, one_mul]

/-- The paired operator itself is unchanged by independent unit phases. -/
theorem pairStep_phases (l r : ι → ℂ) (w : ℝ) (p : CoordinatePolynomial ι)
    (a b : ℂ) (ha : a * star a = 1) (hb : b * star b = 1) :
    pairStep (a • l) (b • r) w p = pairStep l r w p := by
  unfold pairStep
  rw [phaseRankOne a ha l, phaseRankOne b hb r]
end
end AnisotropicBarriers

open Matrix
open scoped BigOperators ComplexOrder
namespace AnisotropicBarriers
noncomputable section

/-- A list of paired factors is unchanged when its individual vector representatives
are multiplied by independent unit complex scalars. Labels may repeat. -/
theorem pairPolynomialOn_phases {ι Λ : Type*} [Fintype ι] [DecidableEq ι] (s : List Λ)
    (l r : Λ → ι → ℂ) (w : Λ → ℝ) (a b : Λ → ℂ)
    (ha : ∀ i, a i * star (a i) = 1) (hb : ∀ i, b i * star (b i) = 1) :
    pairPolynomialOn s (fun i => a i • l i) (fun i => b i • r i) w = pairPolynomialOn s l r w := by
  have h : (fun i => pairStep (a i • l i) (b i • r i) (w i)) =
      fun i => pairStep (l i) (r i) (w i) :=
    funext fun i => funext fun p => pairStep_phases (l i) (r i) (w i) p (a i) (b i) (ha i) (hb i)
  exact congrArg (fun f : Λ → CoordinatePolynomial ι → CoordinatePolynomial ι => s.foldr f coordinateDeterminant) h

namespace PhaseDilation
variable {E F Λ : Type*} [Fintype E] [DecidableEq E] [Fintype F] [DecidableEq F] [Fintype Λ]

def leftSupported (v : E ⊕ F → ℂ) : Prop := ∀ j : F, v (Sum.inr j) = 0
def rightSupported (v : E ⊕ F → ℂ) : Prop := ∀ i : E, v (Sum.inl i) = 0

/-- Each labelled pair has one member in each physical sector. Its order may vary. -/
def separated (l r : Λ → E ⊕ F → ℂ) : Prop := ∀ k,
  (leftSupported (l k) ∧ rightSupported (r k)) ∨ (rightSupported (l k) ∧ leftSupported (r k))

def rotation (E F : Type*) [DecidableEq E] [DecidableEq F] (a b : ℂ) : Matrix (E ⊕ F) (E ⊕ F) ℂ :=
  Matrix.diagonal (Sum.elim (fun _ => a) (fun _ => b))

def scalarPoint (E F : Type*) [DecidableEq E] [DecidableEq F] (x : ℝ) : matrixModel (E ⊕ F) :=
  ⟨(x:ℂ) • 1, Matrix.isHermitian_one.smul (by simp [IsSelfAdjoint])⟩

def gradient (x : ℝ) (l r : Λ → E ⊕ F → ℂ) (w : Λ → ℝ) : matrixModel (E ⊕ F) :=
  pairedGradientModel (scalarPoint E F x) l r w

theorem rotation_unitary (a b : ℂ) (ha : a*star a = 1) (hb : b*star b=1) :
    rotation E F a b * (rotation E F a b)ᴴ = 1 := by
  unfold rotation
  rw [Matrix.diagonal_conjTranspose,Matrix.diagonal_mul_diagonal,← Matrix.diagonal_one]
  apply congrArg Matrix.diagonal
  funext k
  cases k with
  | inl _ => exact ha
  | inr _ => exact hb

theorem rotates (a b : ℂ) (ha : a*star a=1) (hb : b*star b=1) (v : E ⊕ F → ℂ)
    (hv : leftSupported v ∨ rightSupported v) :
    ∃ z : ℂ, z*star z=1 ∧ (rotation E F a b) *ᵥ v = z • v := by
  rcases hv with h | h
  · refine ⟨a,ha,?_⟩
    funext j
    cases j with
    | inl i => simp [rotation,Matrix.mulVec_diagonal]
    | inr i => simp [rotation,Matrix.mulVec_diagonal,h i]
  · refine ⟨b,hb,?_⟩
    funext j
    cases j with
    | inl i => simp [rotation,Matrix.mulVec_diagonal,h i]
    | inr i => simp [rotation,Matrix.mulVec_diagonal]

theorem polynomial (a b : ℂ) (ha : a*star a=1) (hb : b*star b=1)
    (l r : Λ → E ⊕ F → ℂ) (w : Λ → ℝ) (h : separated l r) :
    pairPolynomial (fun k => rotation E F a b *ᵥ l k) (fun k => rotation E F a b *ᵥ r k) w =
      pairPolynomial l r w := by
  choose c hc hcl using fun k => rotates a b ha hb (l k) ((h k).elim (fun e => Or.inl e.1) (fun e => Or.inr e.1))
  choose d hd hdr using fun k => rotates a b ha hb (r k) ((h k).elim (fun e => Or.inr e.2) (fun e => Or.inl e.2))
  rw [funext hcl,funext hdr]
  exact pairPolynomialOn_phases _ l r w c d hc hd

 
theorem commute (x : ℝ) (l r : Λ → E ⊕ F → ℂ) (w : Λ → ℝ) (h : separated l r)
    (a b : ℂ) (ha : a*star a=1) (hb : b*star b=1) :
    Commute (rotation E F a b) (gradient x l r w).val := by
  let U := rotation E F a b
  have hU : U * Uᴴ = 1 := rotation_unitary a b ha hb
  have hdet : U.det * Uᴴ.det = 1 := by rw [← Matrix.det_mul,hU,Matrix.det_one]
  let A := scalarPoint E F x
  have hA : congruenceMatrix U A.val = A.val := by
    change U * ((x:ℂ) • 1) * Uᴴ = _
    rw [Matrix.mul_smul,Matrix.mul_one,Matrix.smul_mul,hU]
    rfl
  have hG := (congruenceDet U l r w A.val).2.1
  rw [polynomial a b ha hb l r w h,hA,hdet,one_smul] at hG
  change Uᴴ * (gradient x l r w).val * U = (gradient x l r w).val at hG
  change U * (gradient x l r w).val = (gradient x l r w).val * U
  calc
    _ = U * (Uᴴ * (gradient x l r w).val * U) := congrArg (U * ·) hG.symm
    _ = _ := by simp only [← Matrix.mul_assoc,hU,Matrix.one_mul]

theorem offBlocks (x : ℝ) (l r : Λ → E ⊕ F → ℂ) (w : Λ → ℝ) (h : separated l r) :
    (∀ i : E, ∀ j : F, (gradient x l r w).val (Sum.inl i) (Sum.inr j) = 0) ∧
    (∀ j : F, ∀ i : E, (gradient x l r w).val (Sum.inr j) (Sum.inl i) = 0) := by
  have hi := (commute x l r w h 1 (-1) (by simp) (by simp)).eq
  constructor
  · intro i j
    have he := congrFun (congrFun hi (Sum.inl i)) (Sum.inr j)
    simp [rotation] at he
    linear_combination (norm := ring) (1/2:ℂ) * he
  · intro j i
    have he := congrFun (congrFun hi (Sum.inr j)) (Sum.inl i)
    simp [rotation] at he
    linear_combination (norm := ring) (-1/2:ℂ) * he

end PhaseDilation
end
end AnisotropicBarriers

open Matrix
open scoped BigOperators ComplexOrder
namespace AnisotropicBarriers.PhaseDilation
noncomputable section
variable {E F Λ : Type*} [Fintype E] [DecidableEq E] [Fintype F] [DecidableEq F] [Fintype Λ]

/-- The zero off-block entries also give commutation with both sector projections. -/
theorem diagonal_commute {G : Matrix (E ⊕ F) (E ⊕ F) ℂ}
    (hl : ∀ i : E, ∀ j : F, G (Sum.inl i) (Sum.inr j) = 0)
    (hr : ∀ j : F, ∀ i : E, G (Sum.inr j) (Sum.inl i) = 0) (a b : ℂ) :
    Commute (rotation E F a b) G := by
  show rotation E F a b * G = G * rotation E F a b
  ext i j
  cases i <;> cases j <;> simp [rotation,hl,hr,mul_comm]

omit [DecidableEq E] [DecidableEq F] in
private theorem project_eigen {G D : Matrix (E ⊕ F) (E ⊕ F) ℂ} {v : E ⊕ F → ℂ} {μ : ℝ}
    (hc : Commute D G) (hv : G *ᵥ v = μ • v) : G *ᵥ (D *ᵥ v) = μ • (D *ᵥ v) := by
  rw [Matrix.mulVec_mulVec,← hc.eq,← Matrix.mulVec_mulVec,hv,Matrix.mulVec_smul]

/-- Normalize a nonzero projected vector while retaining every zero coordinate. -/
private theorem normalize_eigen {I : Type*} [Fintype I] (G : Matrix I I ℂ) (μ : ℝ)
    (v : I → ℂ) (k : I) (hk : v k ≠ 0) (he : G *ᵥ v = μ • v) :
    ∃ u : EuclideanSpace ℂ I, ‖u‖=1 ∧ G *ᵥ WithLp.ofLp u = μ • WithLp.ofLp u ∧
      ∀ i, v i = 0 → u i = 0 := by
  let y : EuclideanSpace ℂ I := WithLp.toLp 2 v
  have hy : y ≠ 0 := by
    intro h
    exact hk (congrArg (fun z : EuclideanSpace ℂ I => z k) h)
  let c : ℝ := ‖y‖⁻¹
  refine ⟨c • y,?_,?_,?_⟩
  · simp [c,norm_smul,norm_ne_zero_iff.mpr hy]
  · change G *ᵥ (c • v) = μ • (c • v)
    rw [Matrix.mulVec_smul,he,smul_comm c μ]
  · intro i hi
    change c • v i = 0
    rw [hi,smul_zero]

/-- At least one sector component of any maximal eigenvector is a nonzero eigenvector
of the same eigenvalue. No simplicity of the maximum or nonemptiness of both sectors is used. -/
theorem sectorEigen [Nonempty (E ⊕ F)] (x : ℝ) (l r : Λ → E ⊕ F → ℂ) (w : Λ → ℝ)
    (hs : separated l r) :
    let G := gradient x l r w
    ∃ (u : EuclideanSpace ℂ (E ⊕ F)) (hu : ‖u‖=1),
      G.val *ᵥ WithLp.ofLp u = matrixLargestEigenvalue G • WithLp.ofLp u ∧
      ((Nonempty E ∧ leftSupported (WithLp.ofLp u)) ∨ (Nonempty F ∧ rightSupported (WithLp.ofLp u))) ∧
      IsGreatest (spectrum ℝ G.val) (matrixLargestEigenvalue G) ∧
      let S := unitSplit u hu
      S.adapted G.val S.first S.first = (matrixLargestEigenvalue G : ℂ) ∧
        ∀ i : S.Rest, S.adapted G.val i.val S.first = 0 := by
  let G := gradient x l r w
  obtain ⟨v,hv,he,hgreat⟩ := pairedGradient_maximal_eigenvector (scalarPoint E F x) l r w
  change G.val *ᵥ WithLp.ofLp v = matrixLargestEigenvalue G • WithLp.ofLp v at he
  have hblocks := offBlocks x l r w hs
  obtain ⟨k,hk⟩ : ∃ k, v k ≠ 0 := by
    by_contra! hz
    have hv0 : v = 0 := by ext i; exact hz i
    simp [hv0] at hv
  have select (a b : ℂ) (k : E ⊕ F) (hn : (rotation E F a b *ᵥ WithLp.ofLp v) k ≠ 0) :=
    normalize_eigen G.val (matrixLargestEigenvalue G) (rotation E F a b *ᵥ WithLp.ofLp v) k hn
      (project_eigen (diagonal_commute hblocks.1 hblocks.2 a b) he)
  cases k with
  | inl i =>
    have hn : (rotation E F 1 0 *ᵥ WithLp.ofLp v) (.inl i) ≠ 0 := by
      simpa [rotation,Matrix.mulVec_diagonal] using hk
    obtain ⟨u,hu,he',hz⟩ := select 1 0 (.inl i) hn
    refine ⟨u,hu,he',Or.inl ⟨⟨i⟩,?_⟩,hgreat,splitEigen_coordinates (unitSplit u hu) G.val _ he'⟩
    intro j
    exact hz (.inr j) (by simp [rotation,Matrix.mulVec_diagonal])
  | inr j =>
    have hn : (rotation E F 0 1 *ᵥ WithLp.ofLp v) (.inr j) ≠ 0 := by
      simpa [rotation,Matrix.mulVec_diagonal] using hk
    obtain ⟨u,hu,he',hz⟩ := select 0 1 (.inr j) hn
    refine ⟨u,hu,he',Or.inr ⟨⟨j⟩,?_⟩,hgreat,splitEigen_coordinates (unitSplit u hu) G.val _ he'⟩
    intro i
    exact hz (.inl i) (by simp [rotation,Matrix.mulVec_diagonal])

end
end AnisotropicBarriers.PhaseDilation

open Matrix
open scoped BigOperators ComplexOrder
namespace AnisotropicBarriers
noncomputable section
namespace PhaseDilation
variable {E F Λ : Type*} [Fintype E] [DecidableEq E] [Fintype F] [DecidableEq F] [Fintype Λ]

def leftVector (F : Type*) (v : E → ℂ) : E ⊕ F → ℂ := Sum.elim v (fun _ => 0)
def rightVector (E : Type*) (v : F → ℂ) : E ⊕ F → ℂ := Sum.elim (fun _ => 0) v

omit [Fintype E] [DecidableEq E] [Fintype F] [DecidableEq F] [Fintype Λ] in
theorem padded (l : Λ → E → ℂ) (r : Λ → F → ℂ) :
    separated (fun k => leftVector F (l k)) (fun k => rightVector E (r k)) :=
  fun _ => Or.inl ⟨fun _ => rfl,fun _ => rfl⟩

theorem fixed_rankOne (a b : ℂ) (ha : a*star a=1) (hb : b*star b=1)
    (v : E ⊕ F → ℂ) (hv : leftSupported v ∨ rightSupported v) :
    congruenceMatrix (rotation E F a b) (rankOneMatrix v v) = rankOneMatrix v v := by
  obtain ⟨z,hz,he⟩ := rotates a b ha hb v hv
  rw [congruenceRankOne,he,phaseRankOne z hz]

/-- The ordered pair of zero off-blocks is equivalent to the literal block-diagonal matrix. -/
theorem gradient_blocks (x : ℝ) (l r : Λ → E ⊕ F → ℂ) (w : Λ → ℝ) (h : separated l r) :
    let G := (gradient x l r w).val
    G = Matrix.fromBlocks (G.submatrix Sum.inl Sum.inl) 0 0 (G.submatrix Sum.inr Sum.inr) := by
  obtain ⟨hl,hr⟩ := offBlocks x l r w h
  ext i j
  cases i <;> cases j
  · rfl
  · apply hl
  · apply hr
  · rfl

end PhaseDilation
open PhaseDilation




theorem scalarPhase {E F Λ : Type*} [Fintype E] [DecidableEq E] [Fintype F] [DecidableEq F] [Fintype Λ]
    (x : ℝ) (l r : Λ → E ⊕ F → ℂ) (w : Λ → ℝ) (hs : separated l r) :
    let G := gradient x l r w
    (∀ (a b : ℂ), a*star a=1 → b*star b=1 →
      (∀ k, congruenceMatrix (rotation E F a b) (rankOneMatrix (l k) (l k)) = rankOneMatrix (l k) (l k) ∧
            congruenceMatrix (rotation E F a b) (rankOneMatrix (r k) (r k)) = rankOneMatrix (r k) (r k)) ∧
      pairPolynomial (fun k => rotation E F a b *ᵥ l k) (fun k => rotation E F a b *ᵥ r k) w =
        pairPolynomial l r w ∧ Commute (rotation E F a b) G.val) ∧
    (G.val = Matrix.fromBlocks (G.val.submatrix Sum.inl Sum.inl) 0 0 (G.val.submatrix Sum.inr Sum.inr)) ∧
    ∀ [_hne : Nonempty (E ⊕ F)], ∃ (u : EuclideanSpace ℂ (E ⊕ F)) (hu : ‖u‖=1),
      G.val *ᵥ WithLp.ofLp u = matrixLargestEigenvalue G • WithLp.ofLp u ∧
      ((Nonempty E ∧ leftSupported (WithLp.ofLp u)) ∨ (Nonempty F ∧ rightSupported (WithLp.ofLp u))) ∧
      IsGreatest (spectrum ℝ G.val) (matrixLargestEigenvalue G) ∧
      let S := unitSplit u hu
      S.adapted G.val S.first S.first = (matrixLargestEigenvalue G : ℂ) ∧
        ∀ i : S.Rest, S.adapted G.val i.val S.first = 0 := by
  refine ⟨?_,gradient_blocks x l r w hs,fun [_hne : Nonempty (E ⊕ F)] => sectorEigen x l r w hs⟩
  intro a b ha hb
  refine ⟨?_,polynomial a b ha hb l r w hs,commute x l r w hs a b ha hb⟩
  intro k
  rcases hs k with h | h
  · exact ⟨fixed_rankOne a b ha hb _ (Or.inl h.1),fixed_rankOne a b ha hb _ (Or.inr h.2)⟩
  · exact ⟨fixed_rankOne a b ha hb _ (Or.inr h.1),fixed_rankOne a b ha hb _ (Or.inl h.2)⟩

end
end AnisotropicBarriers

open Matrix
open scoped BigOperators ComplexOrder
namespace AnisotropicBarriers
noncomputable section
open PhaseDilation

private theorem phase_gradient_step_two {I : Type*} [Fintype I] [DecidableEq I]
    (A : Matrix I I ℂ) (p : CoordinatePolynomial I) (hp : p.totalDegree ≤ 2)
    (u v : I → ℂ) (w : ℝ) : matrixGradient A (pairStep u v w p) = matrixGradient A p := by
  let q := directional (rankOneMatrix v v) p
  let z := directional (rankOneMatrix u u) q
  have hq : q.totalDegree ≤ p.totalDegree-1 := directional_totalDegree_le _ _
  have hz : z.totalDegree ≤ q.totalDegree-1 := directional_totalDegree_le _ _
  have hC := MvPolynomial.totalDegree_eq_zero_iff_eq_C.mp (show z.totalDegree=0 by omega)
  ext i j
  change coordinateEval A (MvPolynomial.pderiv (j,i) (p - MvPolynomial.C (w:ℂ)*z)) = _
  rw [hC,← MvPolynomial.C_mul]
  simp [matrixGradient]

/-- With one nonzero pair and positive weight at 2I, the two-dimensional gradient is 2I.
The same actual largest eigenvalue occurs in both physical sectors. -/
theorem scalarPhase_repeated_witness :
    let l := fun _ : Unit => leftVector Unit (fun _ : Unit => (1:ℂ))
    let r := fun _ : Unit => rightVector Unit (fun _ : Unit => (1:ℂ))
    let G := gradient 2 l r (fun _ => 1)
    G.val = (2:ℂ) • 1 ∧ matrixLargestEigenvalue G = 2 ∧
      ∃ u v : EuclideanSpace ℂ (Unit ⊕ Unit),
        ‖u‖=1 ∧ ‖v‖=1 ∧ leftSupported (WithLp.ofLp u) ∧ rightSupported (WithLp.ofLp v) ∧
        G.val *ᵥ WithLp.ofLp u = matrixLargestEigenvalue G • WithLp.ofLp u ∧
        G.val *ᵥ WithLp.ofLp v = matrixLargestEigenvalue G • WithLp.ofLp v := by
  let l := fun _ : Unit => leftVector Unit (fun _ : Unit => (1:ℂ))
  let r := fun _ : Unit => rightVector Unit (fun _ : Unit => (1:ℂ))
  let G := gradient 2 l r (fun _ => 1)
  have hp : pairPolynomial l r (fun _ => 1) = pairStep (l ()) (r ()) 1 coordinateDeterminant := by
    simp [pairPolynomial,pairPolynomialOn,Finset.univ_unique]
  have hG : G.val = (2:ℂ) • 1 := by
    change matrixGradient (scalarPoint Unit Unit 2).val (pairPolynomial l r (fun _ => 1)) = _
    rw [hp,phase_gradient_step_two _ _ (by simpa using (coordinateDeterminant_totalDegree (ι:=Unit ⊕ Unit))),detGradient]
    change ((2:ℂ) • (1 : Matrix (Unit ⊕ Unit) (Unit ⊕ Unit) ℂ)).adjugate = _
    simp [Matrix.adjugate_smul]
  have hmax : matrixLargestEigenvalue G = 2 := by
    have he := (matrixLargestEigenvalue_isGreatest G).1
    rw [hG] at he
    have h2 : (2:ℂ) • (1 : Matrix (Unit ⊕ Unit) (Unit ⊕ Unit) ℂ) =
        algebraMap ℝ _ (2:ℝ) := by simp [Algebra.algebraMap_eq_smul_one,← Complex.coe_smul]
    rw [h2,spectrum.scalar_eq] at he
    exact he
  let u := EuclideanSpace.basisFun (Unit ⊕ Unit) ℂ (Sum.inl ())
  let v := EuclideanSpace.basisFun (Unit ⊕ Unit) ℂ (Sum.inr ())
  have eig (z : EuclideanSpace ℂ (Unit ⊕ Unit)) :
      G.val *ᵥ WithLp.ofLp z = matrixLargestEigenvalue G • WithLp.ofLp z := by
    rw [hG,hmax, Matrix.smul_mulVec, Matrix.one_mulVec]
    exact (RCLike.real_smul_eq_coe_smul (K:=ℂ) 2 _).symm
  refine ⟨hG,hmax,u,v,(EuclideanSpace.basisFun _ ℂ).orthonormal.norm_eq_one _,
    (EuclideanSpace.basisFun _ ℂ).orthonormal.norm_eq_one _,?_,?_,eig u,eig v⟩
  · intro j
    simp [u,EuclideanSpace.basisFun_apply]
  · intro i
    simp [v,EuclideanSpace.basisFun_apply]

/-- A concrete surviving right sector and an empty left sector. -/
theorem scalarPhase_single_witness :
    let l := fun _ : Unit => leftVector Unit (fun i : Fin 0 => Fin.elim0 i)
    let r := fun _ : Unit => rightVector (Fin 0) (fun _ : Unit => (1:ℂ))
    let G := gradient 2 l r (fun _ => 1)
    ∃ u : EuclideanSpace ℂ (Fin 0 ⊕ Unit), ‖u‖=1 ∧ rightSupported (WithLp.ofLp u) ∧
      G.val *ᵥ WithLp.ofLp u = matrixLargestEigenvalue G • WithLp.ofLp u := by
  let l := fun _ : Unit => leftVector Unit (fun i : Fin 0 => Fin.elim0 i)
  let r := fun _ : Unit => rightVector (Fin 0) (fun _ : Unit => (1:ℂ))
  obtain ⟨u,hu,he,h,_⟩ := (scalarPhase 2 l r (fun _ => 1)
    (padded (fun _ : Unit => fun i : Fin 0 => Fin.elim0 i) (fun _ : Unit => fun _ : Unit => (1:ℂ)))).2.2
  rcases h with h | h
  · exact Fin.elim0 h.1.some
  · exact ⟨u,hu,h.2,he⟩

end
end AnisotropicBarriers
