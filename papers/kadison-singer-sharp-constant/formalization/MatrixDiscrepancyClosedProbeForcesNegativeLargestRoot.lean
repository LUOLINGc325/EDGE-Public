import MatrixDiscrepancyClosedMatrixComparison
import MatrixDiscrepancyLargestRootAtAnOriginalSupportLeaf
import MatrixDiscrepancyBasisFreePlaneCovariance
import MatrixDiscrepancyRealRootednessAtEveryBackground
import MatrixDiscrepancyProductLawExpectedCharacteristicPolynomial

open Matrix Polynomial
open scoped BigOperators ComplexOrder
namespace AnisotropicBarriers
noncomputable section
variable {ι Λ : Type*} [Fintype ι] [DecidableEq ι] [Fintype Λ]

 
def ClosedProbeValueInput (L : Λ → planeLaw ι) (G : matrixModel ι) : Prop :=
  ∀ A : matrixModel ι,
    (A.val - (G.val⁻¹ + planeCovarianceMap L G.val)).PosSemidef →
    0 < coordinateEval A.val (pairPolynomial (fun i => lawPlaneAxis (L i) 0)
      (fun i => lawPlaneAxis (L i) 1) (fun i => planeVarianceValue (L i)))



theorem strictRoot_of_comparison (L : Λ → planeLaw ι) (G A : matrixModel ι)
    (hL : ∀ i, planeCondition (L i)) (hd : 0 < Fintype.card ι)
    (hG : G.val.PosDef) (hbound : (A.val - (G.val⁻¹ + planeCovarianceMap L G.val)).PosSemidef)
    (hcomparison : ClosedProbeValueInput L G) :
    largestRealRoot (realNodePolynomial L A hL) < 0 := by
  let p := realNodePolynomial L A hL
  have hs := realNodePolynomial_spec L A hL
  have hr : p.IsRoot (largestRealRoot p) :=
    (largestRealRoot_spec hs.1 hs.2.2.1 (by rw [hs.2.1]; exact hd)).1
  by_contra hn
  have ht : 0 ≤ largestRealRoot p := le_of_not_gt hn
  let t := largestRealRoot p
  have hshift : ((t : ℂ) • (1 : Matrix ι ι ℂ)).PosSemidef :=
    Matrix.PosSemidef.one.smul (by exact_mod_cast ht)
  let T : matrixModel ι := ⟨A.val + (t : ℂ) • 1,
    A.property.add hshift.isHermitian⟩
  have hT : (T.val - (G.val⁻¹ + planeCovarianceMap L G.val)).PosSemidef := by
    have h := hbound.add hshift
    convert h using 1 <;> simp [T] <;> abel
  have hpos := hcomparison T hT
  have he := congrArg (Polynomial.eval (t : ℂ)) hs.2.2.2.1
  rw [Polynomial.eval_map, (expectedPolynomial L A.val).1, coordinateLine_eval] at he
  change Polynomial.eval₂ Complex.ofRealHom (Complex.ofRealHom t) p = _ at he
  rw [Polynomial.eval₂_at_apply] at he
  have hz : p.eval t = 0 := hr
  change (Complex.ofRealHom (p.eval t)) = _ at he
  rw [hz, map_zero] at he
  have hz' : coordinateEval T.val (pairPolynomial (fun i => lawPlaneAxis (L i) 0)
      (fun i => lawPlaneAxis (L i) 1) (fun i => planeVarianceValue (L i))) = 0 := by
    simpa [T] using he.symm
  rw [hz'] at hpos
  exact lt_irrefl _ hpos

/-- The determinant and covariance interfaces use the same actual plane axes. -/
theorem strictRoot_lawAxis_eq (L : planeLaw ι) (a : Fin 2) :
    lawPlaneAxis L a = planeAxis L a := by
  by_cases hd : L.dimension = 2
  · simp only [lawPlaneAxis, planeAxis, dif_pos hd]
    rfl
  · simp [lawPlaneAxis, planeAxis, hd]



theorem strictRoot_comparison_bridge (L : Λ → planeLaw ι) (G : matrixModel ι)
    (hvalue : ∀ A : matrixModel ι,
      (A.val - (G.val⁻¹ + pairCovariance (fun i => lawPlaneAxis (L i) 0)
        (fun i => lawPlaneAxis (L i) 1) (fun i => planeVarianceValue (L i)) G.val)).PosSemidef →
      0 < coordinateEval A.val (pairPolynomial (fun i => lawPlaneAxis (L i) 0)
        (fun i => lawPlaneAxis (L i) 1) (fun i => planeVarianceValue (L i)))) :
    ClosedProbeValueInput L G := by
  intro A hA
  apply hvalue A
  simpa [planeCovariance, strictRoot_lawAxis_eq] using hA

end
end AnisotropicBarriers

namespace AnisotropicBarriers
/-- At the closed equality probe A=G=1 with no pairs, the unique
expected root is exactly -1; the zero boundary is therefore excluded. -/
theorem strictRoot_closed_witness :
    let L : Empty → planeLaw (Fin 1) := fun i => nomatch i
    let A : matrixModel (Fin 1) := ⟨1,Matrix.isHermitian_one⟩
    ∃ hL : ∀ i, planeCondition (L i),
      largestRealRoot (realNodePolynomial L A hL) = -1 := by
  dsimp only
  let L : Empty → planeLaw (Fin 1) := fun i => nomatch i
  let A : matrixModel (Fin 1) := ⟨1,Matrix.isHermitian_one⟩
  let hL : ∀ i, planeCondition (L i) := fun i => nomatch i
  let p := realNodePolynomial L A hL
  have hp : p = Polynomial.X + 1 := by
    apply Polynomial.map_injective Complex.ofRealHom Complex.ofReal_injective
    rw [(realNodePolynomial_spec L A hL).2.2.2.1,independentCharpoly_empty_labels]
    simp only [Polynomial.map_add, Polynomial.map_X, Polynomial.map_one]
    apply Polynomial.funext
    intro z
    rw [Matrix.eval_charpoly]
    simp [A, Matrix.det_fin_one, Matrix.scalar_apply, Matrix.one_apply]
  refine ⟨hL, ?_⟩
  change largestRealRoot p = -1
  have hs := realNodePolynomial_spec L A hL
  have hroot := (largestRealRoot_spec hs.1 hs.2.2.1 (by rw [hs.2.1]; decide)).1
  change p.IsRoot (largestRealRoot p) at hroot
  rw [hp] at hroot
  rw [hp]
  simp only [Polynomial.IsRoot, Polynomial.eval_add, Polynomial.eval_X, Polynomial.eval_one] at hroot
  linarith
end AnisotropicBarriers

namespace AnisotropicBarriers
open Matrix
open scoped ComplexOrder
noncomputable section
variable {ι Λ : Type*} [Fintype ι] [DecidableEq ι] [Fintype Λ]

/-- The closed matrix probe forces a strictly negative largest real root. -/
theorem strictRoot (L : Λ → planeLaw ι) (G A : matrixModel ι)
    (hL : ∀ i, planeCondition (L i)) (hd : 0 < Fintype.card ι)
    (hG : G.val.PosDef) (hb : (A.val - (G.val⁻¹ + planeCovarianceMap L G.val)).PosSemidef) :
    largestRealRoot (realNodePolynomial L A hL) < 0 := by
  apply strictRoot_of_comparison L G A hL hd hG hb
  apply strictRoot_comparison_bridge L G
  intro T hT
  exact (matrixComparison G hG T (fun i => lawPlaneAxis (L i) 0)
    (fun i => lawPlaneAxis (L i) 1) (fun i => planeVarianceValue (L i))
    (fun i => (planeVariance (L i) (hL i)).1) hT).1
end
end AnisotropicBarriers
