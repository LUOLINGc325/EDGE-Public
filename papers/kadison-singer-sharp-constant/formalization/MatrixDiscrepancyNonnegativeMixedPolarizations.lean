import Mathlib.Topology.Algebra.MvPolynomial
import MatrixDiscrepancyGardingConeGeometry
import MatrixDiscrepancyClosedConeDirectionalDifferentiation

open Matrix Polynomial Filter
open scoped BigOperators Topology ComplexOrder

namespace AnisotropicBarriers

variable {ι : Type*} [Fintype ι]

/-- Polynomial evaluation and real part vary continuously on the Hermitian
matrix space. -/
theorem gardPolar_eval_continuous (p : CoordinatePolynomial ι) :
    Continuous (fun A : matrixModel ι => (coordinateEval A.val p).re) := by
  apply Complex.continuous_re.comp
  apply (MvPolynomial.continuous_eval _).comp
  exact continuous_pi (fun ij => (continuous_apply ij.2).comp
    ((continuous_apply ij.1).comp continuous_subtype_val))

/-- A hyperbolic polynomial is nonnegative on its actual closed cone. -/
theorem gardPolar_closed_eval_nonneg (h : coneModel ι) (A : matrixModel ι)
    (hA : A ∈ hyperbolicClosedCone h) : 0 ≤ (coordinateEval A.val h.polynomial).re := by
  have hc := gardPolar_eval_continuous h.polynomial
  exact closure_minimal (fun B hB => (gardOpen_positive h B hB).le)
    (isClosed_le continuous_const hc) hA

/-- Actual iterated derivatives in closed-cone directions are nonnegative
on the closed cone, with no assumption excluding zero intermediate terms. -/
theorem gardIteratedClosed_nonneg (h : coneModel ι) (T : List (Matrix ι ι ℂ))
    (hT : ∀ H ∈ T, ∃ V : matrixModel ι, V.val = H ∧ V ∈ hyperbolicClosedCone h)
    (A : matrixModel ι) (hA : A ∈ hyperbolicClosedCone h) :
    0 ≤ (coordinateEval A.val (iteratedDirectional T h.polynomial)).re := by
  by_cases hz : iteratedDirectional T h.polynomial = 0
  · simp [hz]
  · obtain ⟨k, hpoly, _, _, hsub, _⟩ := gardDerivative_iterated h T hT hz
    have hAk : A ∈ hyperbolicClosedCone k := closure_mono hsub hA
    simpa only [hpoly] using gardPolar_closed_eval_nonneg k A hAk

/-- Every nonzero iterated derivative is strictly positive in the original
open cone, including all intermediate branches. -/
theorem gardIteratedInterior_pos (h : coneModel ι) (T : List (Matrix ι ι ℂ))
    (hT : ∀ H ∈ T, ∃ V : matrixModel ι, V.val = H ∧ V ∈ hyperbolicClosedCone h)
    (hz : iteratedDirectional T h.polynomial ≠ 0)
    (A : matrixModel ι) (hA : A ∈ hyperbolicOpenCone h) :
    0 < (coordinateEval A.val (iteratedDirectional T h.polynomial)).re := by
  obtain ⟨k, hpoly, _, _, hsub, _⟩ := gardDerivative_iterated h T hT hz
  simpa only [hpoly] using gardOpen_positive k A (hsub hA)

/-- The single-derivative alternative includes the zero branch. -/
theorem gardSingleDerivative_branch [DecidableEq ι] (h : coneModel ι) (V : matrixModel ι)
    (hV : V ∈ hyperbolicClosedCone h) :
    directional V.val h.polynomial = 0 ∨ ∃ k : coneModel ι,
      k.polynomial = directional V.val h.polynomial ∧ k.degree = h.degree-1 ∧
      k.direction = h.direction ∧ hyperbolicOpenCone h ⊆ hyperbolicOpenCone k ∧
      (h.degree = 1 → ∃ c : ℝ, 0 < c ∧ k.polynomial = MvPolynomial.C (c : ℂ) ∧
        hyperbolicOpenCone k = Set.univ) :=
  (gardDerivative (ι := ι)).1 h V hV

/-- Every nonnegative scalar normalization preserves the mixed-derivative sign. -/
theorem gardIteratedClosed_scaled (h : coneModel ι) (T : List (Matrix ι ι ℂ))
 (hT : ∀ H ∈ T, ∃ V : matrixModel ι, V.val = H ∧ V ∈ hyperbolicClosedCone h)
 (A : matrixModel ι) (hA : A ∈ hyperbolicClosedCone h) (c : ℝ) (hc : 0 ≤ c) :
 0 ≤ c * (coordinateEval A.val (iteratedDirectional T h.polynomial)).re :=
 mul_nonneg hc (gardIteratedClosed_nonneg h T hT A hA)

theorem gardIterated_overdegree (h : coneModel ι) (T : List (Matrix ι ι ℂ))
 (hT : ∀ H ∈ T, ∃ V : matrixModel ι, V.val = H ∧ V ∈ hyperbolicClosedCone h)
 (hdegree : h.degree < T.length) : iteratedDirectional T h.polynomial = 0 := by
 by_contra hn
 obtain ⟨_, _, _, _, _, hlen⟩ := gardDerivative_iterated h T hT hn
 omega

theorem gardIterated_symmetric (h : coneModel ι) (T U : List (Matrix ι ι ℂ))
 (hperm : T.Perm U) : iteratedDirectional T h.polynomial =
    iteratedDirectional U h.polynomial := iteratedDirectional_perm hperm _

theorem gardDeterminantPSD_nonneg [DecidableEq ι] (T : List (Matrix ι ι ℂ))
 (hT : ∀ H ∈ T, H.PosSemidef) (A : matrixModel ι) (hA : A.val.PosSemidef) :
 0 ≤ (coordinateEval A.val (iteratedDirectional T determinantPolynomial)).re := by
 obtain ⟨_, _, _, _, _, hclosed⟩ := detHyperbolic (ι := ι)
 have ht (H : Matrix ι ι ℂ) (hm : H ∈ T) : ∃ V : matrixModel ι, V.val = H ∧
     V ∈ hyperbolicClosedCone determinantCone := by
   refine ⟨⟨H, (hT H hm).isHermitian⟩, rfl, ?_⟩
   rw [hclosed]
   exact hT H hm
 have ha : A ∈ hyperbolicClosedCone determinantCone := by
   rw [hclosed]
   exact hA
 exact gardIteratedClosed_nonneg determinantCone T ht A ha

end AnisotropicBarriers

open Matrix Polynomial
open scoped BigOperators
namespace AnisotropicBarriers
noncomputable section
variable {ι : Type*} [Fintype ι]

/-- Differentiate the substituted polynomial with respect to one independent parameter. -/
private theorem polar_pderiv {D : ℕ} (v : Fin D → matrixModel ι) (j : Fin D)
    (p : CoordinatePolynomial ι) :
    MvPolynomial.pderiv j (mixedPolarizationPolynomial p v) =
      mixedPolarizationPolynomial (directional (v j).val p) v := by
  classical
  let L (ij : ι × ι) : MvPolynomial (Fin D) ℂ :=
    ∑ k, MvPolynomial.C ((v k).val ij.1 ij.2) * MvPolynomial.X k
  let H := MvPolynomial.eval₂Hom (MvPolynomial.C : ℂ →+* MvPolynomial (Fin D) ℂ) L
  have hL (ij : ι × ι) : MvPolynomial.pderiv j (L ij) = MvPolynomial.C ((v j).val ij.1 ij.2) := by
    simp [L, MvPolynomial.pderiv_X, Pi.single_apply, mul_ite]
  change MvPolynomial.pderiv j (H p) = H (directional (v j).val p)
  induction p using MvPolynomial.induction_on with
  | C c => simp [H, directional_C]
  | add p q hp hq => simp only [map_add, directional_add, hp, hq]
  | mul_X p ij hp =>
    rw [map_mul, MvPolynomial.pderiv_mul, hp, directional_mul, directional_X, map_add, map_mul, map_mul]
    simp [H, hL]

private def polarPartials {σ : Type*} (s : List σ) (q : MvPolynomial σ ℂ) :=
  s.foldr (fun j r => MvPolynomial.pderiv j r) q

private def polarExponents {σ : Type*} : List σ → (σ →₀ ℕ)
  | [] => 0
  | i :: s => Finsupp.single i 1 + polarExponents s

private theorem polarExponents_apply {σ : Type*} [DecidableEq σ] (s : List σ) (hd : s.Nodup) (i : σ) :
    polarExponents s i = if i ∈ s then 1 else 0 := by
  induction s with
  | nil => simp [polarExponents]
  | cons j t ih =>
    obtain ⟨hj,ht⟩ := List.nodup_cons.mp hd
    by_cases hi : i = j
    · subst i
      simp [polarExponents, ih ht, hj]
    · simp [polarExponents, ih ht, hi]

private theorem polarPartials_coeff {σ : Type*} (s : List σ) (hs : s.Nodup)
    (m : σ →₀ ℕ) (hm : ∀ i ∈ s, m i = 0) (q : MvPolynomial σ ℂ) :
    (polarPartials s q).coeff m = q.coeff (m + polarExponents s) := by
  classical
  induction s generalizing m with
  | nil => simp [polarPartials,polarExponents]
  | cons j t ih =>
    obtain ⟨hj,ht⟩ := List.nodup_cons.mp hs
    have hmt (i : σ) (hi : i ∈ t) : (m + Finsupp.single j 1 : σ →₀ ℕ) i = 0 := by
      have hne : j ≠ i := fun h => hj (h ▸ hi)
      simp [hne,hm i (List.mem_cons_of_mem j hi)]
    change (MvPolynomial.pderiv j (polarPartials t q)).coeff m = _
    rw [MvPolynomial.coeff_pderiv, hm j (by simp)]
    simpa [polarExponents,add_assoc] using ih ht (m + Finsupp.single j 1) hmt

private theorem polarPartials_subst {D : ℕ} (v : Fin D → matrixModel ι) (s : List (Fin D))
    (p : CoordinatePolynomial ι) :
    polarPartials s (mixedPolarizationPolynomial p v) =
      mixedPolarizationPolynomial (iteratedDirectional (s.map (fun j => (v j).val)) p) v := by
  induction s with
  | nil => rfl
  | cons j s ih =>
    change MvPolynomial.pderiv j (polarPartials s _) = _
    rw [ih,polar_pderiv]
    rfl

omit [Fintype ι] in
private theorem polar_constant {D : ℕ} (v : Fin D → matrixModel ι) (p : CoordinatePolynomial ι) :
    (mixedPolarizationPolynomial p v).coeff 0 = coordinateEval 0 p := by
  rw [← MvPolynomial.constantCoeff_eq, ← MvPolynomial.eval_zero]
  let H := MvPolynomial.eval₂Hom (MvPolynomial.C : ℂ →+* MvPolynomial (Fin D) ℂ)
    (fun ij : ι × ι => ∑ j, MvPolynomial.C ((v j).val ij.1 ij.2) * MvPolynomial.X j)
  change MvPolynomial.eval 0 (H p) = coordinateEval 0 p
  induction p using MvPolynomial.induction_on with
  | C c => simp [H,coordinateEval]
  | add p q hp hq => simp only [map_add,hp,hq]
  | mul_X p ij hp => simp [map_mul,H,coordinateEval]

/-- The squarefree complete coefficient is the actual iterated directional derivative at zero,
even for inhomogeneous input or an empty family. -/
theorem mixedPolarization_complete_coeff {D : ℕ} (p : CoordinatePolynomial ι) (v : Fin D → matrixModel ι) :
    (mixedPolarizationPolynomial p v).coeff (completeMixedIndex D) =
      coordinateEval 0 (iteratedDirectional (List.ofFn (fun j => (v j).val)) p) := by
  have he : polarExponents (List.finRange D) = completeMixedIndex D := by
    ext j
    simp [polarExponents_apply _ (List.nodup_finRange D),List.mem_finRange,completeMixedIndex]
  have h := polarPartials_coeff (List.finRange D) (List.nodup_finRange D) 0
    (by simp) (mixedPolarizationPolynomial p v)
  rw [zero_add,he,polarPartials_subst,polar_constant,← List.ofFn_eq_map] at h
  exact h.symm

end
end AnisotropicBarriers

open Matrix Polynomial
open scoped BigOperators
namespace AnisotropicBarriers
noncomputable section
variable {ι : Type*} [Fintype ι]

private theorem polarLine_replicate (n : ℕ) (A H : Matrix ι ι ℂ) (p : CoordinatePolynomial ι) :
    coordinateLine A H (iteratedDirectional (List.replicate n H) p) =
      (Polynomial.derivative^[n]) (coordinateLine A H p) := by
  induction n with
  | zero => rfl
  | succ n ih => rw [List.replicate_succ,iteratedDirectional_cons,coordinateLine_directional,ih,
      Function.iterate_succ_apply']

/-- Repeating the same vector produces the original homogeneous polynomial, including degree zero. -/
theorem mixedPolarization_homogeneous_diagonal {D : ℕ} (p : CoordinatePolynomial ι)
    (hp : p.IsHomogeneous D) (X : matrixModel ι) :
    mixedPolarization p (fun _ : Fin D => X) = (coordinateEval X.val p).re := by
  have hD : (D.factorial : ℝ) ≠ 0 := by exact_mod_cast Nat.factorial_ne_zero D
  rw [mixedPolarization,mixedPolarization_complete_coeff,List.ofFn_const,
    ← coordinateLine_coeff_zero 0 X.val,polarLine_replicate,Polynomial.coeff_iterate_derivative,
    zero_add,Nat.descFactorial_self,(homogeneousCoordinateLineTop p D hp 0 X.val).2,
    nsmul_eq_mul]
  apply (div_eq_iff hD).2
  simp [Complex.mul_re,mul_comm]

private def polarTail {D : ℕ} (p : CoordinatePolynomial ι) (v : Fin D → matrixModel ι) (j : Fin D) :=
  iteratedDirectional (((List.finRange D).erase j).map (fun k => (v k).val)) p

private theorem polar_update {D : ℕ} [DecidableEq (Fin D)] (p : CoordinatePolynomial ι)
    (v : Fin D → matrixModel ι) (j : Fin D) (x : matrixModel ι) :
    mixedPolarization p (Function.update v j x) =
      (coordinateEval 0 (directional x.val (polarTail p v j))).re / (D.factorial : ℝ) := by
  let f (k : Fin D) := (Function.update v j x k).val
  have hperm := (List.perm_cons_erase (List.mem_finRange j)).map f
  have htail : ((List.finRange D).erase j).map f =
      ((List.finRange D).erase j).map (fun k => (v k).val) := by
    apply List.map_congr_left
    intro k hk
    have hkj : k ≠ j := fun h => (List.nodup_finRange D).not_mem_erase (h ▸ hk)
    simp [f,Function.update_of_ne hkj]
  have hj : f j = x.val := by simp [f]
  rw [List.map_cons,hj,htail] at hperm
  rw [mixedPolarization,mixedPolarization_complete_coeff,List.ofFn_eq_map]
  exact congrArg (fun q => (coordinateEval 0 q).re / (D.factorial : ℝ)) (iteratedDirectional_perm hperm p)

 
def gardPolarMultilinear (D : ℕ) (p : CoordinatePolynomial ι) :
    MultilinearMap ℝ (fun _ : Fin D => selfAdjoint (Matrix ι ι ℂ)) ℝ where
  toFun v := mixedPolarization p v
  map_update_add' := by
    intro _ v j x y
    have hu (a : selfAdjoint (Matrix ι ι ℂ)) := polar_update p v j a
    refine (hu (x+y)).trans (Eq.trans ?_ (congrArg₂ (·+·) (hu x) (hu y)).symm)
    change (coordinateEval 0 (directional (x.val+y.val) (polarTail p v j))).re / _ = _
    rw [directional_add_direction,map_add,Complex.add_re,add_div]
  map_update_smul' := by
    intro _ v j c x
    have hu (a : selfAdjoint (Matrix ι ι ℂ)) := polar_update p v j a
    refine (hu (c • x)).trans (Eq.trans ?_ (congrArg (fun r : ℝ => c * r) (hu x)).symm)
    have hs : (c • x).val = (c : ℂ) • x.val := by ext i k; exact Complex.real_smul
    rw [hs,directional_smul_direction,map_mul]
    simp [coordinateEval,Complex.mul_re,div_eq_mul_inv,mul_assoc]

@[simp] theorem gardPolarMultilinear_apply {D : ℕ} (p : CoordinatePolynomial ι)
    (v : Fin D → matrixModel ι) : gardPolarMultilinear D p v = mixedPolarization p v := rfl

end
end AnisotropicBarriers

open Matrix Polynomial
open scoped BigOperators
namespace AnisotropicBarriers
noncomputable section
variable {ι : Type*} [Fintype ι]

theorem gardPolar_zero_mem (h : coneModel ι) :
    (⟨0,Matrix.isHermitian_zero⟩ : matrixModel ι) ∈ hyperbolicClosedCone h := by
  rw [(gardCone h).2.2.2.2.2.1]
  intro r hr
  rw [strictDirection_axis h _ _ 0 (by simp)] at hr
  have hz : (coordinateEval h.direction.val h.polynomial).re * r ^ h.degree = 0 := by
    simpa [Polynomial.IsRoot] using hr
  by_contra! hrpos
  exact (mul_pos h.direction_positive (pow_pos hrpos _)).ne' hz

theorem gardMixedPolarization_nonneg (h : coneModel ι) {D : ℕ} (v : Fin D → matrixModel ι)
    (hv : ∀ j, v j ∈ hyperbolicClosedCone h) : 0 ≤ mixedPolarization h.polynomial v := by
  rw [mixedPolarization,mixedPolarization_complete_coeff]
  apply div_nonneg _ (Nat.cast_nonneg _)
  apply gardIteratedClosed_nonneg h _ _ _ (gardPolar_zero_mem h)
  intro H hH
  obtain ⟨j,rfl⟩ := List.mem_ofFn.mp hH
  exact ⟨v j,rfl,hv j⟩

private theorem gardPolar_interior_derivative (h : coneModel ι) (hd : 0 < h.degree)
    (V : matrixModel ι) (hV : V ∈ hyperbolicOpenCone h) : directional V.val h.polynomial ≠ 0 := by
  intro hz
  let q := coordinateLine 0 V.val h.polynomial
  have hdq : q.derivative = 0 := by
    change (coordinateLine 0 V.val h.polynomial).derivative = _
    rw [← coordinateLine_directional,hz,map_zero]
  have htop := (homogeneousCoordinateLineTop _ _ h.homogeneous 0 V.val).2
  have hzero : q.coeff h.degree = 0 :=
    Polynomial.coeff_eq_zero_of_natDegree_lt (by rw [Polynomial.derivative_eq_zero.mp hdq]; exact hd)
  change q.coeff h.degree = _ at htop
  have hpos := gardOpen_positive h V hV
  rw [← htop, hzero] at hpos
  simp at hpos

private theorem gardPolar_interior_iterated (h : coneModel ι) (T : List (Matrix ι ι ℂ))
    (hlen : T.length ≤ h.degree)
    (hT : ∀ H ∈ T, ∃ V : matrixModel ι, V.val = H ∧ V ∈ hyperbolicOpenCone h) :
    iteratedDirectional T h.polynomial ≠ 0 := by
  induction T with
  | nil =>
    intro hz
    change h.polynomial = 0 at hz
    have hp := h.direction_positive
    simp [hz] at hp
  | cons H t ih =>
    obtain ⟨V,he,hv⟩ := hT H (by simp)
    have ht (A : Matrix ι ι ℂ) (hA : A ∈ t) := hT A (List.mem_cons_of_mem H hA)
    have hc (A : Matrix ι ι ℂ) (hA : A ∈ t) : ∃ W : matrixModel ι,
        W.val = A ∧ W ∈ hyperbolicClosedCone h := by
      obtain ⟨W,hW,hmem⟩ := ht A hA
      exact ⟨W,hW,subset_closure hmem⟩
    simp only [List.length_cons] at hlen
    obtain ⟨k,hpoly,hdeg,_,hsub,_⟩ := gardDerivative_iterated h t hc (ih (by omega) ht)
    rw [iteratedDirectional_cons,← hpoly,← he]
    exact gardPolar_interior_derivative k (by omega) V (hsub hv)

/-- Every full mixed value is positive when each argument is interior, including the
zero-degree case on an empty family. -/
theorem gardMixedPolarization_interior_pos (h : coneModel ι) (v : Fin h.degree → matrixModel ι)
    (hv : ∀ j, v j ∈ hyperbolicOpenCone h) : 0 < mixedPolarization h.polynomial v := by
  let T := List.ofFn (fun j => (v j).val)
  have hlen : T.length = h.degree := List.length_ofFn
  have ht (H : Matrix ι ι ℂ) (hH : H ∈ T) : ∃ V : matrixModel ι,
      V.val = H ∧ V ∈ hyperbolicOpenCone h := by
    obtain ⟨j,rfl⟩ := List.mem_ofFn.mp hH
    exact ⟨v j,rfl,hv j⟩
  have hc (H : Matrix ι ι ℂ) (hH : H ∈ T) : ∃ V : matrixModel ι,
      V.val = H ∧ V ∈ hyperbolicClosedCone h := by
    obtain ⟨V,he,hv⟩ := ht H hH
    exact ⟨V,he,subset_closure hv⟩
  obtain ⟨k,hp,hdeg,_,_,_⟩ := gardDerivative_iterated h T hc (gardPolar_interior_iterated h T hlen.le ht)
  let O : matrixModel ι := ⟨0,Matrix.isHermitian_zero⟩
  have hO : O ∈ hyperbolicOpenCone k := by
    rw [gardOpen_zero_degree k (by omega)]
    trivial
  rw [mixedPolarization,mixedPolarization_complete_coeff]
  apply div_pos _ (by exact_mod_cast Nat.factorial_pos h.degree)
  change 0 < (coordinateEval O.val (iteratedDirectional T h.polynomial)).re
  rw [← hp]
  exact gardOpen_positive k O hO

end
end AnisotropicBarriers

open Matrix Polynomial
open scoped BigOperators ComplexOrder
namespace AnisotropicBarriers
noncomputable section
variable {ι : Type*} [Fintype ι]

 
theorem mixedPolarization_factorial_formula {D : ℕ} (p : CoordinatePolynomial ι)
    (v : Fin D → matrixModel ι) :
    mixedPolarization p v * (D.factorial : ℝ) =
      (coordinateEval 0 (iteratedDirectional (List.ofFn (fun j => (v j).val)) p)).re :=
  (mixedPolarization_scale p v).trans (congrArg Complex.re (mixedPolarization_complete_coeff p v))

/-- The normalized real symmetric multilinear polarization of a homogeneous hyperbolic
polynomial is nonnegative on the closed cone, positive on the open cone, and has diagonal h. -/
theorem gardPolar (h : coneModel ι) :
    (∀ v : Fin h.degree → matrixModel ι, (∀ j, v j ∈ hyperbolicClosedCone h) →
      0 ≤ mixedPolarization h.polynomial v) ∧
    (∀ v : Fin h.degree → matrixModel ι, (∀ j, v j ∈ hyperbolicOpenCone h) →
      0 < mixedPolarization h.polynomial v) ∧
    (∀ X : matrixModel ι, mixedPolarization h.polynomial (fun _ : Fin h.degree => X) =
      (coordinateEval X.val h.polynomial).re) ∧
    (∀ X ∈ hyperbolicOpenCone h, 0 < mixedPolarization h.polynomial (fun _ : Fin h.degree => X)) ∧
    (∀ (v : Fin h.degree → matrixModel ι) (e : Equiv.Perm (Fin h.degree)),
      mixedPolarization h.polynomial (v ∘ e) = mixedPolarization h.polynomial v) ∧
    ∃ B : MultilinearMap ℝ (fun _ : Fin h.degree => selfAdjoint (Matrix ι ι ℂ)) ℝ,
      ∀ v : Fin h.degree → matrixModel ι, B v = mixedPolarization h.polynomial v := by
  refine ⟨gardMixedPolarization_nonneg h, gardMixedPolarization_interior_pos h,
    mixedPolarization_homogeneous_diagonal _ h.homogeneous, ?_, mixedPolarization_symmetric _,
    gardPolarMultilinear h.degree h.polynomial, fun _ => rfl⟩
  intro X hX
  rw [mixedPolarization_homogeneous_diagonal _ h.homogeneous]
  exact gardOpen_positive h X hX

theorem gardPolar_determinant_PSD [DecidableEq ι] {D : ℕ} (v : Fin D → matrixModel ι)
    (hv : ∀ i, (v i).val.PosSemidef) : 0 ≤ mixedPolarization determinantPolynomial v := by
  apply gardMixedPolarization_nonneg determinantCone v
  intro i
  rw [determinant_closedCone]
  exact hv i

/-- Repeating a rank-one boundary direction gives zero. The complementary boundary
direction makes the normalized degree-two mixed value one half. -/
theorem gardPolar_boundary_witness :
    ∃ A B : matrixModel (Fin 2),
      A ∈ frontier (hyperbolicOpenCone determinantCone) ∧
      B ∈ frontier (hyperbolicOpenCone determinantCone) ∧
      mixedPolarization determinantPolynomial (fun _ : Fin 2 => A) = 0 ∧
      mixedPolarization determinantPolynomial ![B,A] = (1/2:ℝ) := by
  let T : Matrix (Fin 2) (Fin 2) ℂ := Matrix.diagonal ![1,0]
  let U : Matrix (Fin 2) (Fin 2) ℂ := Matrix.diagonal ![0,1]
  obtain ⟨hT,hdet,_,hz,hu⟩ := gardDerivative_singularPSD_example
  have hU : U.PosSemidef := Matrix.PosSemidef.diagonal (by intro i; fin_cases i <;> norm_num)
  let A : matrixModel (Fin 2) := ⟨T,hT.isHermitian⟩
  let B : matrixModel (Fin 2) := ⟨U,hU.isHermitian⟩
  have hb (X : matrixModel (Fin 2)) (hs : X.val.PosSemidef) (hd : X.val.det = 0) :
      X ∈ frontier (hyperbolicOpenCone determinantCone) := by
    rw [frontier, (gardOpen_isOpen _).interior_eq]
    refine ⟨?_,?_⟩
    · change X ∈ hyperbolicClosedCone determinantCone
      rw [determinant_closedCone]
      exact hs
    · intro hm
      have hp := gardOpen_positive determinantCone X hm
      change 0 < (coordinateEval X.val determinantPolynomial).re at hp
      rw [determinantPolynomial_eval,hd] at hp
      simp at hp
  refine ⟨A,B,hb A hT hdet,hb B hU (by simp [B,U]),?_,?_⟩
  · rw [mixedPolarization,mixedPolarization_complete_coeff]
    change (coordinateEval 0 (iteratedDirectional [T,T] determinantPolynomial)).re / _ = _
    rw [hz]
    simp
  · rw [mixedPolarization,mixedPolarization_complete_coeff]
    change (coordinateEval 0 (iteratedDirectional [U,T] determinantPolynomial)).re / _ = _
    rw [hu]
    norm_num [Nat.factorial]

end
end AnisotropicBarriers
