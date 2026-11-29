import MatrixDiscrepancyDirectedProfileAndFeasibleInstances
import MatrixDiscrepancyZeroPSDSumImpliesEveryWeightedVectorZero
import MatrixDiscrepancyRawDirectedVarianceCapsAndThePrunedScalarObjective
import Mathlib.Analysis.Matrix.Order

open Matrix
open scoped BigOperators NNReal ComplexOrder

namespace AnisotropicBarriers

variable {L R ι : Type*} [Fintype L] [Fintype R] [Fintype ι]

/-- Pruning never increases either of the raw directed caps. -/
theorem profilePrune_lr_le (s : ProfileCaps L R) (u : L) (v : R) :
    s.prune.lr u v ≤ s.lr u v := by
  classical
  by_cases h : 0 < s.lr u v ∧ 0 < s.rl v u <;> simp [ProfileCaps.prune, h]

theorem profilePrune_rl_le (s : ProfileCaps L R) (u : L) (v : R) :
    s.prune.rl v u ≤ s.rl v u := by
  classical
  by_cases h : 0 < s.lr u v ∧ 0 < s.rl v u <;> simp [ProfileCaps.prune, h]

/-- Feasibility for any smaller pruned cap implies feasibility for the
original cap, using the original unmodified matrix law. -/
theorem profilePrune_feasible_to_raw {nL : L → ℕ} {nR : R → ℕ}
    (s : ProfileCaps L R)
    (M : rectangleModel ι (profileFiberIndex nL) (profileFiberIndex nR))
    (h : profileFeasible s.prune M) : profileFeasible s M := by
  classical
  constructor
  · intro v
    have hp : (∑ u : L, (((s.lr u v : ℝ) - (s.prune.lr u v : ℝ)) •
        profileTypeProjection nL u)).PosSemidef := by
      apply Matrix.posSemidef_sum
      intro u hu
      apply (profileTypeProjection_psd nL u).smul
      exact sub_nonneg.mpr (by exact_mod_cast profilePrune_lr_le s u v)
    have hh := (h.1 v).add hp
    convert hh using 1
    simp only [sub_smul, Finset.sum_sub_distrib]
    abel
  · intro u
    have hp : (∑ v : R, (((s.rl v u : ℝ) - (s.prune.rl v u : ℝ)) •
        profileTypeProjection nR v)).PosSemidef := by
      apply Matrix.posSemidef_sum
      intro v hv
      apply (profileTypeProjection_psd nR v).smul
      exact sub_nonneg.mpr (by exact_mod_cast profilePrune_rl_le s u v)
    have hh := (h.2 u).add hp
    convert hh using 1
    simp only [sub_smul, Finset.sum_sub_distrib]
    abel

/-- Compressing a block-diagonal cap isolates exactly the selected coefficient. -/
theorem profileCap_compression {α : Type*} [Fintype α] (n : α → ℕ)
    (a : α → ℝ) (u : α) :
    profileTypeProjection n u * (∑ v : α, a v • profileTypeProjection n v) *
      profileTypeProjection n u = a u • profileTypeProjection n u := by
  classical
  simp only [Matrix.mul_sum, Matrix.sum_mul, Matrix.mul_smul, Matrix.smul_mul]
  rw [Finset.sum_eq_single u]
  · rw [profileTypeProjection_mul_self, profileTypeProjection_mul_self]
  · intro v hv hne
    rw [profileTypeProjection_mul_of_ne n hne.symm, Matrix.zero_mul, smul_zero]
  · simp

/-- Orthogonal zero-cap compression of a feasible forward covariance is zero. -/
theorem profileForward_zero_compression {nL : L → ℕ} {nR : R → ℕ}
    (s : ProfileCaps L R)
    (M : rectangleModel ι (profileFiberIndex nL) (profileFiberIndex nR))
    (hfeas : profileFeasible s M) (u : L) (v : R) (hz : s.lr u v = 0) :
    profileTypeProjection nL u * rectanglePhi M (profileTypeProjection nR v) *
      profileTypeProjection nL u = 0 := by
  classical
  let P := profileTypeProjection nL u
  let C := rectanglePhi M (profileTypeProjection nR v)
  have hP : Pᴴ = P := (profileTypeProjection_hermitian nL u).eq
  have hC : C.PosSemidef := rectanglePhi_positive M (profileTypeProjection_psd nR v)
  have hpos : (P * C * P).PosSemidef := by
    simpa only [hP] using hC.mul_mul_conjTranspose_same P
  have hraw := (hfeas.1 v).mul_mul_conjTranspose_same P
  have hcap : P * (∑ x : L, (s.lr x v : ℝ) • profileTypeProjection nL x) * P = 0 := by
    rw [profileCap_compression]
    simp [hz, P]
  have hneg : (-(P * C * P)).PosSemidef := by
    have heq : P * ((∑ x : L, (s.lr x v : ℝ) • profileTypeProjection nL x) - C) * Pᴴ =
        -(P * C * P) := by
      rw [hP, Matrix.mul_sub, Matrix.sub_mul, hcap, zero_sub]
    rw [heq] at hraw
    exact hraw
  open scoped MatrixOrder in
  have he : P * C * P = 0 := by
    apply le_antisymm
    · have hh : 0 ≤ -(P * C * P) := hneg.nonneg
      exact neg_nonneg.mp hh
    · exact hpos.nonneg
  exact he

/-- The compressed forward covariance is the Gram sum of the doubly
projected rectangular matrices. -/
theorem profileForward_compressed_grams {nL : L → ℕ} {nR : R → ℕ}
    (M : rectangleModel ι (profileFiberIndex nL) (profileFiberIndex nR)) (u : L) (v : R) :
    profileTypeProjection nL u * rectanglePhi M (profileTypeProjection nR v) *
      profileTypeProjection nL u =
      ∑ i : ι, rectangleVariance M i •
        ((profileTypeProjection nL u * rectangleCoefficient M i * profileTypeProjection nR v) *
          (profileTypeProjection nL u * rectangleCoefficient M i * profileTypeProjection nR v)ᴴ) := by
  classical
  let P := profileTypeProjection nL u
  let Q := profileTypeProjection nR v
  have hp : Pᴴ = P := (profileTypeProjection_hermitian nL u).eq
  have hq : Qᴴ = Q := (profileTypeProjection_hermitian nR v).eq
  have hq2 : Q * Q = Q := profileTypeProjection_mul_self nR v
  simp only [rectanglePhi, Matrix.mul_sum, Matrix.sum_mul, Matrix.mul_smul, Matrix.smul_mul]
  apply Finset.sum_congr rfl
  intro i hi
  congr 1
  simp only [Matrix.conjTranspose_mul, (profileTypeProjection_hermitian nL u).eq,
    (profileTypeProjection_hermitian nR v).eq, Matrix.mul_assoc]
  rw [← Matrix.mul_assoc (profileTypeProjection nR v) (profileTypeProjection nR v),
    profileTypeProjection_mul_self]

/-- A zero cap annihilates the actual doubly compressed coefficient of every
positive-variance atom; zero-variance atoms are left untouched. -/
theorem profileForward_zero_label {nL : L → ℕ} {nR : R → ℕ}
    (s : ProfileCaps L R)
    (M : rectangleModel ι (profileFiberIndex nL) (profileFiberIndex nR))
    (hfeas : profileFeasible s M) (u : L) (v : R) (hz : s.lr u v = 0)
    (i : ι) (hw : 0 < rectangleVariance M i) :
    profileTypeProjection nL u * rectangleCoefficient M i * profileTypeProjection nR v = 0 := by
  classical
  open scoped MatrixOrder in
  let T : ι → Matrix (profileFiberIndex nL) (profileFiberIndex nR) ℂ :=
    fun j => profileTypeProjection nL u * rectangleCoefficient M j * profileTypeProjection nR v
  have hs := profileForward_zero_compression s M hfeas u v hz
  rw [profileForward_compressed_grams M u v] at hs
  have hnonneg : ∀ j ∈ (Finset.univ : Finset ι),
      0 ≤ rectangleVariance M j • (T j * (T j)ᴴ) := by
    intro j hj
    exact (Matrix.posSemidef_self_mul_conjTranspose _).smul (rectangleVariance_nonneg M j) |>.nonneg
  have hzterm : rectangleVariance M i • (T i * (T i)ᴴ) = 0 :=
    (Finset.sum_eq_zero_iff_of_nonneg hnonneg).mp hs i (Finset.mem_univ i)
  have hzgram : T i * (T i)ᴴ = 0 := (smul_eq_zero.mp hzterm).resolve_left hw.ne'
  have hgram : weightedGramSum (fun _ : profileFiberIndex nR => (1 : ℝ))
      (fun j x => T i x j) = 0 := by
    rw [← hzgram]
    ext a b
    simp only [weightedGramSum, Matrix.sum_apply, Matrix.smul_apply, Matrix.vecMulVec_apply,
      Pi.star_apply, Complex.ofReal_one, one_smul, Matrix.mul_apply, Matrix.conjTranspose_apply]
  have hv := psdSummands (fun _ : profileFiberIndex nR => (1 : ℝ))
    (fun j x => T i x j) (fun _ => by norm_num) hgram
  ext x y
  exact congrFun (hv y (by norm_num)) x

/-- A zero forward cap makes the entire corresponding reverse covariance
annihilate the right type block, not just its diagonal compression. -/
theorem profileForward_zero_reverse_annihilate {nL : L → ℕ} {nR : R → ℕ}
    (s : ProfileCaps L R)
    (M : rectangleModel ι (profileFiberIndex nL) (profileFiberIndex nR))
    (hfeas : profileFeasible s M) (u : L) (v : R) (hz : s.lr u v = 0) :
    rectanglePhiAdjoint M (profileTypeProjection nL u) * profileTypeProjection nR v = 0 := by
  classical
  simp only [rectanglePhiAdjoint, Matrix.sum_mul, Matrix.smul_mul]
  apply Finset.sum_eq_zero
  intro i hi
  by_cases hw : rectangleVariance M i = 0
  · simp [hw]
  · have hp : 0 < rectangleVariance M i := lt_of_le_of_ne (rectangleVariance_nonneg M i) (Ne.symm hw)
    have ht := profileForward_zero_label s M hfeas u v hz i hp
    rw [show (rectangleCoefficient M i)ᴴ * profileTypeProjection nL u *
      rectangleCoefficient M i * profileTypeProjection nR v =
      (rectangleCoefficient M i)ᴴ *
        (profileTypeProjection nL u * rectangleCoefficient M i * profileTypeProjection nR v) by
          simp only [Matrix.mul_assoc]]
    rw [ht, Matrix.mul_zero, smul_zero]

/-- Exchange the two sides while preserving the original scalar laws. -/
def profileSwapCaps (s : ProfileCaps L R) : ProfileCaps R L := ⟨s.rl, s.lr⟩

def profileSwapRectangle {E F : Type*} (M : rectangleModel ι E F) : rectangleModel ι F E :=
  ⟨M.right, M.left, M.law⟩

theorem profileSwapCoefficient {E F : Type*} (M : rectangleModel ι E F) (i : ι) :
    rectangleCoefficient (profileSwapRectangle M) i = (rectangleCoefficient M i)ᴴ := by
  ext f e
  simp [profileSwapRectangle, rectangleCoefficient, Matrix.conjTranspose_apply, mul_comm]

theorem profileSwapVariance {E F : Type*} [Fintype E] [Fintype F]
    (M : rectangleModel ι E F) (i : ι) :
    rectangleVariance (profileSwapRectangle M) i = rectangleVariance M i := rfl

theorem profileSwapPhi {E F : Type*} [Fintype E] [Fintype F]
    (M : rectangleModel ι E F) (P : Matrix E E ℂ) :
    rectanglePhi (profileSwapRectangle M) P = rectanglePhiAdjoint M P := by
  simp only [rectanglePhi, rectanglePhiAdjoint, profileSwapVariance, profileSwapCoefficient,
    Matrix.conjTranspose_conjTranspose]

theorem profileSwapPhiAdjoint {E F : Type*} [Fintype E] [Fintype F]
    (M : rectangleModel ι E F) (P : Matrix F F ℂ) :
    rectanglePhiAdjoint (profileSwapRectangle M) P = rectanglePhi M P := by
  simp only [rectanglePhi, rectanglePhiAdjoint, profileSwapVariance, profileSwapCoefficient,
    Matrix.conjTranspose_conjTranspose]

theorem profileSwap_feasible {nL : L → ℕ} {nR : R → ℕ} (s : ProfileCaps L R)
    (M : rectangleModel ι (profileFiberIndex nL) (profileFiberIndex nR)) :
    profileFeasible s M → profileFeasible (profileSwapCaps s) (profileSwapRectangle M) := by
  intro h
  constructor
  · intro u
    simpa only [profileSwapCaps, profileSwapPhi] using h.2 u
  · intro v
    simpa only [profileSwapCaps, profileSwapPhiAdjoint] using h.1 v

/-- A zero reverse cap annihilates the whole corresponding forward block. -/
theorem profileReverse_zero_forward_annihilate {nL : L → ℕ} {nR : R → ℕ}
    (s : ProfileCaps L R)
    (M : rectangleModel ι (profileFiberIndex nL) (profileFiberIndex nR))
    (hfeas : profileFeasible s M) (u : L) (v : R) (hz : s.rl v u = 0) :
    rectanglePhi M (profileTypeProjection nR v) * profileTypeProjection nL u = 0 := by
  simpa only [profileSwapCaps, profileSwapPhiAdjoint] using
    profileForward_zero_reverse_annihilate (profileSwapCaps s) (profileSwapRectangle M)
      (profileSwap_feasible s M hfeas) v u hz

/-- Remove any collection of diagonal cap blocks annihilated by a Hermitian
covariance; positivity is preserved by compression to the retained blocks. -/
theorem profilePrune_compress_psd {α : Type*} [Fintype α] (n : α → ℕ)
    (a : α → ℝ) (keep : α → Prop) [DecidablePred keep]
    (C : Matrix (profileFiberIndex n) (profileFiberIndex n) ℂ)
    (hC : C.IsHermitian)
    (hkill : ∀ u, ¬ keep u → C * profileTypeProjection n u = 0)
    (hpsd : ((∑ u : α, a u • profileTypeProjection n u) - C).PosSemidef) :
    ((∑ u : α, (if keep u then a u else 0) • profileTypeProjection n u) - C).PosSemidef := by
  classical
  let K : Matrix (profileFiberIndex n) (profileFiberIndex n) ℂ :=
    Matrix.diagonal (fun j => if keep j.1 then 1 else 0)
  have hK : Kᴴ = K := by
    have hh : K.IsHermitian := by
      apply Matrix.isHermitian_diagonal_iff.mpr
      intro i
      by_cases hi : keep i.1 <;> simp [hi, IsSelfAdjoint]
    exact hh.eq
  have hKproj (u : α) : K * profileTypeProjection n u * K =
      if keep u then profileTypeProjection n u else 0 := by
    unfold K profileTypeProjection
    rw [Matrix.diagonal_mul_diagonal, Matrix.diagonal_mul_diagonal]
    by_cases hu : keep u
    · simp only [if_pos hu]
      congr 1
      funext j
      by_cases hj : j.1 = u <;> simp [hj, hu]
    · simp only [if_neg hu]
      rw [← Matrix.diagonal_zero]
      congr 1
      funext j
      by_cases hj : j.1 = u <;> simp [hj, hu]
  have hright (i j : profileFiberIndex n) (hj : ¬ keep j.1) : C i j = 0 := by
    have hh := congrFun (congrFun (hkill j.1 hj) i) j
    simpa [profileTypeProjection, Matrix.mul_diagonal] using hh
  have hleft (i j : profileFiberIndex n) (hi : ¬ keep i.1) : C i j = 0 := by
    have hh := congrArg star (hright j i hi)
    simpa [hC.apply] using hh
  have hKC : K * C * K = C := by
    ext i j
    by_cases hi : keep i.1 <;> by_cases hj : keep j.1 <;>
      simp [K, Matrix.diagonal_mul, Matrix.mul_diagonal, hi, hj,
        hright i j, hleft i j]
  have hcap : K * (∑ u : α, a u • profileTypeProjection n u) * K =
      ∑ u : α, (if keep u then a u else 0) • profileTypeProjection n u := by
    simp only [Matrix.mul_sum, Matrix.sum_mul, Matrix.mul_smul, Matrix.smul_mul]
    apply Finset.sum_congr rfl
    intro u hu
    rw [hKproj]
    by_cases hk : keep u <;> simp [hk]
  have hp := hpsd.mul_mul_conjTranspose_same K
  rw [hK, Matrix.mul_sub, Matrix.sub_mul, hcap, hKC] at hp
  exact hp

/-- A positive semidefinite covariance with zero compression annihilates
the whole projecting subspace. -/
theorem psd_zero_compression_annihilates {T : Type*} [Fintype T]
    (C P : Matrix T T ℂ) (hC : C.PosSemidef) (hP : P.IsHermitian)
    (hz : P * C * P = 0) : C * P = 0 := by
  classical
  ext i j
  have hquad : star (Pᵀ j) ⬝ᵥ C *ᵥ (Pᵀ j) = 0 := by
    have hh := congrFun (congrFun hz j) j
    rw [Matrix.mul_mul_apply] at hh
    have hr : star (Pᵀ j) = P j := by
      funext k
      simpa [Matrix.transpose_apply] using hP.apply j k
    simpa [hr] using hh
  have hv := hC.dotProduct_mulVec_zero_iff.mp hquad
  have hi := congrFun hv i
  simpa [Matrix.mulVec, dotProduct, Matrix.mul_apply, Matrix.transpose_apply] using hi

/-- A zero forward cap also annihilates the corresponding forward block. -/
theorem profileForward_zero_forward_annihilate {nL : L → ℕ} {nR : R → ℕ}
    (s : ProfileCaps L R)
    (M : rectangleModel ι (profileFiberIndex nL) (profileFiberIndex nR))
    (hfeas : profileFeasible s M) (u : L) (v : R) (hz : s.lr u v = 0) :
    rectanglePhi M (profileTypeProjection nR v) * profileTypeProjection nL u = 0 :=
  psd_zero_compression_annihilates _ _
    (rectanglePhi_positive M (profileTypeProjection_psd nR v))
    (profileTypeProjection_hermitian nL u) (profileForward_zero_compression s M hfeas u v hz)

/-- A zero reverse cap also annihilates its own reverse block. -/
theorem profileReverse_zero_reverse_annihilate {nL : L → ℕ} {nR : R → ℕ}
    (s : ProfileCaps L R)
    (M : rectangleModel ι (profileFiberIndex nL) (profileFiberIndex nR))
    (hfeas : profileFeasible s M) (u : L) (v : R) (hz : s.rl v u = 0) :
    rectanglePhiAdjoint M (profileTypeProjection nL u) * profileTypeProjection nR v = 0 := by
  simpa only [profileSwapCaps, profileSwapPhi] using
    profileForward_zero_forward_annihilate (profileSwapCaps s) (profileSwapRectangle M)
      (profileSwap_feasible s M hfeas) v u hz

/-- Pruning all one-way zero cap pairs simultaneously preserves the actual
forward and reverse Loewner bounds for the same finite rectangular law. -/
theorem profilePrune_feasible_from_raw {nL : L → ℕ} {nR : R → ℕ}
    (s : ProfileCaps L R)
    (M : rectangleModel ι (profileFiberIndex nL) (profileFiberIndex nR))
    (h : profileFeasible s M) : profileFeasible s.prune M := by
  classical
  constructor
  · intro v
    let keep : L → Prop := fun u => 0 < s.lr u v ∧ 0 < s.rl v u
    have hk (u : L) (hn : ¬ keep u) :
        rectanglePhi M (profileTypeProjection nR v) * profileTypeProjection nL u = 0 := by
      by_cases hl : s.lr u v = 0
      · exact profileForward_zero_forward_annihilate s M h u v hl
      · have hr : s.rl v u = 0 := by
          by_contra hnz
          exact hn ⟨pos_iff_ne_zero.mpr hl, pos_iff_ne_zero.mpr hnz⟩
        exact profileReverse_zero_forward_annihilate s M h u v hr
    have hC := rectanglePhi_hermitian M (profileTypeProjection_hermitian nR v)
    have hc := profilePrune_compress_psd nL (fun u => (s.lr u v : ℝ)) keep
      (rectanglePhi M (profileTypeProjection nR v)) hC hk (h.1 v)
    have he : (∑ u : L, (s.prune.lr u v : ℝ) • profileTypeProjection nL u) =
        ∑ u : L, (if keep u then (s.lr u v : ℝ) else 0) • profileTypeProjection nL u := by
      apply Finset.sum_congr rfl
      intro u hu
      by_cases hk : keep u <;> dsimp [keep] at hk ⊢ <;> simp [ProfileCaps.prune, hk]
    rw [he]
    exact hc
  · intro u
    let keep : R → Prop := fun v => 0 < s.lr u v ∧ 0 < s.rl v u
    have hk (v : R) (hn : ¬ keep v) :
        rectanglePhiAdjoint M (profileTypeProjection nL u) * profileTypeProjection nR v = 0 := by
      by_cases hr : s.rl v u = 0
      · exact profileReverse_zero_reverse_annihilate s M h u v hr
      · have hl : s.lr u v = 0 := by
          by_contra hnz
          exact hn ⟨pos_iff_ne_zero.mpr hnz, pos_iff_ne_zero.mpr hr⟩
        exact profileForward_zero_reverse_annihilate s M h u v hl
    have hC := rectanglePhiAdjoint_hermitian M (profileTypeProjection_hermitian nL u)
    have hc := profilePrune_compress_psd nR (fun v => (s.rl v u : ℝ)) keep
      (rectanglePhiAdjoint M (profileTypeProjection nL u)) hC hk (h.2 u)
    have he : (∑ v : R, (s.prune.rl v u : ℝ) • profileTypeProjection nR v) =
        ∑ v : R, (if keep v then (s.rl v u : ℝ) else 0) • profileTypeProjection nR v := by
      apply Finset.sum_congr rfl
      intro v hv
      by_cases hk : keep v <;> dsimp [keep] at hk ⊢ <;> simp [ProfileCaps.prune, hk]
    rw [he]
    exact hc

/-- Original and simultaneously pruned caps define exactly the same feasible
instances, without modifying any scalar law or support. -/
theorem profilePrune {nL : L → ℕ} {nR : R → ℕ} (s : ProfileCaps L R)
    (M : rectangleModel ι (profileFiberIndex nL) (profileFiberIndex nR)) :
    profileFeasible s M ↔ profileFeasible s.prune M :=
  ⟨profilePrune_feasible_from_raw s M, profilePrune_feasible_to_raw s M⟩

/-- A genuinely one-way positive cap preserves a nontrivial original scalar
support even though the corresponding coefficient vanishes. -/
theorem profilePrune_asymmetric_support_witness :
    ∃ M : rectangleModel Unit (profileFiberIndex (fun _ : Unit => 1))
        (profileFiberIndex (fun _ : Unit => 1)),
      (oneWayProfile 1).lr () () = 1 ∧ (oneWayProfile 1).rl () () = 0 ∧
      profileFeasible (oneWayProfile 1) M ∧ profileFeasible (oneWayProfile 1).prune M ∧
      0 < (M.law ()).weights 1 ∧ 0 < (M.law ()).weights Complex.I := by
  classical
  let p : finiteLaw ℂ := Convexity.StdSimplex.duple 1 Complex.I
    (by norm_num : (0:ℝ) ≤ 1/2) (by norm_num : (0:ℝ) ≤ 1/2) (by norm_num)
  let M : rectangleModel Unit (profileFiberIndex (fun _ : Unit => 1))
      (profileFiberIndex (fun _ : Unit => 1)) := ⟨fun _ _ => 0, fun _ _ => 1, fun _ => p⟩
  have hne : (1 : ℂ) ≠ Complex.I := by
    intro he
    have hi := congrArg Complex.im he
    norm_num at hi
  have hs : finiteLawSupport p = {1, Complex.I} :=
    finiteLawDuple_support hne (by norm_num) (by norm_num) (by norm_num)
  have hcoeff (i : Unit) : rectangleCoefficient M i = 0 := by
    ext x y
    simp [M, rectangleCoefficient]
  have hf : profileFeasible (oneWayProfile 1) M := by
    constructor
    · intro v
      rw [show rectanglePhi M (profileTypeProjection (fun _ : Unit => 1) v) = 0 by
        simp [rectanglePhi, hcoeff], sub_zero]
      exact Matrix.posSemidef_sum _ fun u _ =>
        (profileTypeProjection_psd (fun _ : Unit => 1) u).smul ((oneWayProfile 1).lr u v).2
    · intro u
      rw [show rectanglePhiAdjoint M (profileTypeProjection (fun _ : Unit => 1) u) = 0 by
        simp [rectanglePhiAdjoint, hcoeff], sub_zero]
      exact Matrix.posSemidef_sum _ fun v _ =>
        (profileTypeProjection_psd (fun _ : Unit => 1) v).smul ((oneWayProfile 1).rl v u).2
  refine ⟨M, rfl, rfl, hf, (profilePrune _ _).mp hf, ?_, ?_⟩
  · apply (finiteLawSupport_iff _ _).mp
    change (1 : ℂ) ∈ finiteLawSupport p
    rw [hs]
    simp
  · apply (finiteLawSupport_iff _ _).mp
    change Complex.I ∈ finiteLawSupport p
    rw [hs]
    simp

/-- The two-zero and zero-dimensional cases are inhabited without special
assumptions on the type indices. -/
theorem profilePrune_zero_dim_witness (s : ProfileCaps Unit Unit) :
    ∃ M : rectangleModel Unit (profileFiberIndex (fun _ : Unit => 0))
        (profileFiberIndex (fun _ : Unit => 0)),
      profileFeasible s M ∧ profileFeasible s.prune M := by
  let M := (profileZeroInstance s (fun _ => 0) (fun _ => 0)).val
  have hm : profileFeasible s M := (profileZeroInstance s (fun _ => 0) (fun _ => 0)).property
  exact ⟨M, hm, (profilePrune s M).mp hm⟩

/-- The feasible model spaces are canonically equivalent by the identity on
the original rectangular data, so every scalar support is literally unchanged. -/
noncomputable def profilePruneModelEquiv (s : ProfileCaps L R)
    (nL : L → ℕ) (nR : R → ℕ) : profileModel ι nL nR s ≃ profileModel ι nL nR s.prune where
  toFun M := ⟨M.val, (profilePrune s M.val).mp M.property⟩
  invFun M := ⟨M.val, (profilePrune s M.val).mpr M.property⟩
  left_inv M := Subtype.ext rfl
  right_inv M := Subtype.ext rfl

@[simp] theorem profilePruneModelEquiv_data (s : ProfileCaps L R)
    (nL : L → ℕ) (nR : R → ℕ) (M : profileModel ι nL nR s) :
    (profilePruneModelEquiv s nL nR M).val = M.val := rfl

end AnisotropicBarriers
