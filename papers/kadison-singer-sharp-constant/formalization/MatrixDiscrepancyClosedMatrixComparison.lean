import MatrixDiscrepancyClosedIdentityProbeInduction
import MatrixDiscrepancyCongruenceOfPairedPolynomials
import MatrixDiscrepancyCovarianceUnderAPositiveProbe
import MatrixDiscrepancyHermitianSpacesAndLoewnerOrder

open Matrix
open scoped BigOperators ComplexOrder MatrixOrder
namespace AnisotropicBarriers
noncomputable section
variable {ι Λ : Type*} [Fintype ι] [DecidableEq ι] [Fintype Λ]



theorem closedProbe_whitening (G : matrixModel ι) (hG : G.val.PosDef)
    (A : matrixModel ι) (l r : Λ → ι → ℂ) (w : Λ → ℝ)
    (hbound : (A.val - (G.val⁻¹ + pairCovariance l r w G.val)).PosSemidef) :
    let C := CFC.sqrt G.val
    (C * A.val * C - (1 + pairCovariance (fun i => C *ᵥ l i)
      (fun i => C *ᵥ r i) w 1)).PosSemidef := by
  let C := CFC.sqrt G.val
  obtain ⟨hC,hu,hsq,_,_⟩ := positiveSqrtCongruence G hG l r w A.val
  change C.IsHermitian at hC
  change IsUnit C at hu
  change C*C=G.val at hsq
  have hcd : IsUnit C.det := (Matrix.isUnit_iff_isUnit_det C).mp hu
  have hL : C * C⁻¹ = 1 := Matrix.mul_nonsing_inv C hcd
  have hR : C⁻¹ * C = 1 := Matrix.nonsing_inv_mul C hcd
  have hgi : C * G.val⁻¹ * C = 1 := by
    rw [← hsq, Matrix.mul_inv_rev]
    calc
      C * (C⁻¹ * C⁻¹) * C = (C*C⁻¹)*(C⁻¹*C) := by noncomm_ring
      _ = 1 := by rw [hL,hR]; simp
  have hc := congruenceCovariance l r w C hC
  rw [hsq] at hc
  have hs : (C * (A.val - (G.val⁻¹ + pairCovariance l r w G.val)) * C).PosSemidef := by
    simpa only [hC.eq] using hbound.conjTranspose_mul_mul_same C
  change (C * A.val * C - (1 + pairCovariance (fun i => C *ᵥ l i)
    (fun i => C *ᵥ r i) w 1)).PosSemidef
  rw [hc, ← hgi]
  convert hs using 1 <;> noncomm_ring



def IdentityProbeInput : Prop :=
  ∀ (A : matrixModel ι) (l r : Λ → ι → ℂ) (w : Λ → ℝ),
    (∀ i, 0 ≤ w i) →
    (A.val - (1 + pairCovariance l r w 1)).PosSemidef →
    0 < coordinateEval A.val (pairPolynomial l r w) ∧
      (0 < Fintype.card ι →
        (matrixGradient A.val (pairPolynomial l r w)).PosDef ∧
        ((coordinateEval A.val (pairPolynomial l r w)) • (1 : Matrix ι ι ℂ) -
          matrixGradient A.val (pairPolynomial l r w)).PosSemidef)



theorem closedProbe_value (H : IdentityProbeInput (ι := ι) (Λ := Λ))
    (G : matrixModel ι) (hG : G.val.PosDef) (A : matrixModel ι)
    (l r : Λ → ι → ℂ) (w : Λ → ℝ) (hw : ∀ i, 0 ≤ w i)
    (hb : (A.val - (G.val⁻¹ + pairCovariance l r w G.val)).PosSemidef) :
    0 < coordinateEval A.val (pairPolynomial l r w) := by
  let C := CFC.sqrt G.val
  obtain ⟨hc,hu,hs,hd,hval⟩ := positiveSqrtCongruence G hG l r w A.val
  have hc' : C.IsHermitian := hc
  have hherm : (C * A.val * C).IsHermitian := by
    simpa only [hc'.eq] using Matrix.isHermitian_conjTranspose_mul_mul C A.property
  let A' : matrixModel ι := ⟨C * A.val * C,hherm⟩
  have hpos := (H A' (fun i => C *ᵥ l i) (fun i => C *ᵥ r i) w hw
    (closedProbe_whitening G hG A l r w hb)).1
  change 0 < coordinateEval (C*A.val*C)
    (pairPolynomial (fun i => C *ᵥ l i) (fun i => C *ᵥ r i) w) at hpos
  rw [hval] at hpos
  have hdet := Complex.pos_iff.mp hd
  have hp := Complex.pos_iff.mp hpos
  change 0 < G.val.det.re ∧ 0 = G.val.det.im at hdet
  change 0 < (G.val.det * coordinateEval A.val (pairPolynomial l r w)).re ∧ 0 = (G.val.det * coordinateEval A.val (pairPolynomial l r w)).im at hp
  apply Complex.pos_iff.mpr
  constructor
  · have hre : 0 < G.val.det.re * (coordinateEval A.val (pairPolynomial l r w)).re := by
      simpa [Complex.mul_re,hdet.2.symm] using hp.1
    exact (mul_pos_iff_of_pos_left hdet.1).mp hre
  · have him : G.val.det.re * (coordinateEval A.val (pairPolynomial l r w)).im = 0 := by
      simpa [Complex.mul_im,hdet.2.symm] using hp.2.symm
    exact ((mul_eq_zero.mp him).resolve_left (ne_of_gt hdet.1)).symm

/-- Transport the identity-probe gradient inequality along the exact logarithmic
trace-gradient congruence, retaining the closed equality case. -/
theorem closedProbe_gradient (H : IdentityProbeInput (ι := ι) (Λ := Λ))
    (G : matrixModel ι) (hG : G.val.PosDef) (A : matrixModel ι)
    (l r : Λ → ι → ℂ) (w : Λ → ℝ) (hw : ∀ i, 0 ≤ w i)
    (hb : (A.val - (G.val⁻¹ + pairCovariance l r w G.val)).PosSemidef)
    (hd : 0 < Fintype.card ι) :
    let J := (coordinateEval A.val (pairPolynomial l r w))⁻¹ •
      matrixGradient A.val (pairPolynomial l r w)
    J.PosDef ∧ (G.val - J).PosSemidef := by
  let C := CFC.sqrt G.val
  obtain ⟨hc,hu,hs,hdet,hval⟩ := positiveSqrtCongruence G hG l r w A.val
  have hc' : C.IsHermitian := hc
  have hu' : IsUnit C := hu
  have hs' : C*C=G.val := hs
  have hherm : (C * A.val * C).IsHermitian := by
    simpa only [hc'.eq] using Matrix.isHermitian_conjTranspose_mul_mul C A.property
  let A' : matrixModel ι := ⟨C*A.val*C,hherm⟩
  let q := coordinateEval A'.val (pairPolynomial (fun i => C *ᵥ l i) (fun i => C *ᵥ r i) w)
  let J := matrixGradient A'.val (pairPolynomial (fun i => C *ᵥ l i) (fun i => C *ᵥ r i) w)
  obtain ⟨hq,hgrad,hbound⟩ := H A' (fun i => C *ᵥ l i) (fun i => C *ᵥ r i) w hw
    (closedProbe_whitening G hG A l r w hb) |>.imp_right (fun h => h hd)
  change 0 < q at hq
  change J.PosDef at hgrad
  change (q • (1 : Matrix ι ι ℂ) - J).PosSemidef at hbound
  have hqi : 0 < q⁻¹ := inv_pos.mpr hq
  have hqne : q ≠ 0 := ne_of_gt hq
  have hgrad' : (q⁻¹ • J).PosDef := hgrad.smul hqi
  have hbound' : ((1 : Matrix ι ι ℂ) - q⁻¹ • J).PosSemidef := by
    have h := hbound.smul hqi.le
    simpa [smul_sub,smul_smul,inv_mul_cancel₀ hqne] using h
  have hp := closedProbe_value H G hG A l r w hw hb
  have hp' : 0 < (coordinateEval A.val (pairPolynomial l r w)).re := (Complex.pos_iff.mp hp).1
  have htransport := positiveSqrtLogGradient G hG l r w A hp'
  change C * (q⁻¹ • J) * C = _ at htransport
  change ((coordinateEval A.val (pairPolynomial l r w))⁻¹ •
      matrixGradient A.val (pairPolynomial l r w)).PosDef ∧
    (G.val - (coordinateEval A.val (pairPolynomial l r w))⁻¹ •
      matrixGradient A.val (pairPolynomial l r w)).PosSemidef
  rw [← htransport, ← hs']
  constructor
  · have hh := (hu'.posDef_star_right_conjugate_iff (x := q⁻¹ • J)).mpr hgrad'
    simpa only [Matrix.star_eq_conjTranspose,hc'.eq] using hh
  · have hh := hbound'.conjTranspose_mul_mul_same C
    simp only [hc'.eq] at hh
    convert hh using 1 <;> noncomm_ring

end
end AnisotropicBarriers

namespace AnisotropicBarriers
open Matrix
open scoped ComplexOrder MatrixOrder
/-- A positive, non-diagonal probe and one nonzero two-dimensional paired
term meet the closed comparison bound with equality. -/
theorem closedProbe_nondiagonal_equality_witness :
    ∃ (G A : matrixModel (Fin 2)) (l r : Unit → Fin 2 → ℂ) (w : Unit → ℝ),
      G.val.PosDef ∧ G.val 0 1 ≠ 0 ∧ 0 < w () ∧ l () ≠ 0 ∧ r () ≠ 0 ∧
      A.val = G.val⁻¹ + pairCovariance l r w G.val ∧
      (A.val - (G.val⁻¹ + pairCovariance l r w G.val)).PosSemidef := by
  let G : matrixModel (Fin 2) := ⟨1 + rankOneMatrix (fun _ => 1) (fun _ => 1), by
    apply Matrix.IsHermitian.add Matrix.isHermitian_one
    exact (Matrix.posSemidef_vecMulVec_self_star (fun _ : Fin 2 => (1 : ℂ))).isHermitian⟩
  let l : Unit → Fin 2 → ℂ := fun _ => Pi.single 0 1
  let r : Unit → Fin 2 → ℂ := fun _ => Pi.single 1 1
  let w : Unit → ℝ := fun _ => 1
  let A : matrixModel (Fin 2) := ⟨G.val⁻¹ + pairCovariance l r w G.val,
    G.property.inv.add (covarianceHermitian l r w G.val G.property)⟩
  refine ⟨G,A,l,r,w,?_,?_,?_,?_,?_,rfl,?_⟩
  · exact Matrix.PosDef.one.add_posSemidef (Matrix.posSemidef_vecMulVec_self_star (fun _ : Fin 2 => (1 : ℂ)))
  · norm_num [G,rankOneMatrix, Matrix.vecMulVec_apply, Matrix.one_apply]
  · norm_num [w]
  · intro h; have hh := congrFun h (0 : Fin 2); norm_num [l] at hh
  · intro h; have hh := congrFun h (1 : Fin 2); norm_num [r] at hh
  · simpa [A] using (Matrix.PosSemidef.zero : (0 : Matrix (Fin 2) (Fin 2) ℂ).PosSemidef)
end AnisotropicBarriers

namespace AnisotropicBarriers
open Matrix
open scoped ComplexOrder MatrixOrder
noncomputable section
variable {ι Λ : Type*} [Fintype ι] [DecidableEq ι] [Fintype Λ]

/-- Closed comparison in any positive definite matrix probe. -/
theorem matrixComparison (G : matrixModel ι) (hG : G.val.PosDef)
    (A : matrixModel ι) (l r : Λ → ι → ℂ) (w : Λ → ℝ) (hw : ∀ i, 0 ≤ w i)
    (hb : (A.val - (G.val⁻¹ + pairCovariance l r w G.val)).PosSemidef) :
    0 < coordinateEval A.val (pairPolynomial l r w) ∧
    (0 < Fintype.card ι →
      ((coordinateEval A.val (pairPolynomial l r w))⁻¹ • matrixGradient A.val (pairPolynomial l r w)).PosDef ∧
      (G.val - (coordinateEval A.val (pairPolynomial l r w))⁻¹ •
        matrixGradient A.val (pairPolynomial l r w)).PosSemidef) := by
  have hi : IdentityProbeInput (ι := ι) (Λ := Λ) := fun A l r w hw ha => identityProbe A l r w hw ha
  exact ⟨closedProbe_value hi G hG A l r w hw hb,
    fun hd => closedProbe_gradient hi G hG A l r w hw hb hd⟩

/-- In zero dimension the paired polynomial has value one. -/
theorem matrixComparison_empty (A : matrixModel (Fin 0)) (l r : Λ → Fin 0 → ℂ) (w : Λ → ℝ) :
    coordinateEval A.val (pairPolynomial l r w) = 1 := identityProbe_empty A l r w
end
end AnisotropicBarriers
