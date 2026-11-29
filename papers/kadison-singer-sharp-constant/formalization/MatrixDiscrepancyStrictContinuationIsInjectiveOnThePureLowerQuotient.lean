import MatrixDiscrepancyPureTypePairingAndRadical
import MatrixDiscrepancySequentialWedgePrefixDefinitions
import MatrixDiscrepancyStrongPositivitySurvivesClosedPrefixContinuation

open scoped BigOperators
open Matrix
open scoped ComplexOrder

namespace AnisotropicBarriers

theorem pureContinuation_reference {d : ℕ} (E : matrixModel (Fin d)) (hE : E.val.PosDef)
    (P : List (matrixModel (Fin d))) (hP : liAlmostGoodPrefix E P)
    (hn : wedgePrefix (P.map Subtype.val) ≠ 0) : E ∈ liPrefixCone E P := by
  obtain ⟨C, hpol, _, hdir, hpd⟩ :=
    closedPrefix_cone_model E hE P hP P.length le_rfl
      (by simpa only [List.take_length] using hn)
  rw [List.take_length] at hpol
  rw [liPrefixCone_eq_hyperbolic E P hP.1 C hpol hdir]
  exact hpd E hE

theorem liStrictContinuation_append_replicate {d : ℕ}
    (E : matrixModel (Fin d)) (hE : E.val.PosDef)
    (T S : List (matrixModel (Fin d))) (j : ℕ)
    (hS : liStrictContinuation E T S)
    (hnS : wedgePrefix ((T ++ S).map Subtype.val) ≠ 0)
    (hT : liAlmostGoodPrefix E T)
    (hlen : T.length + S.length + j ≤ d) :
    liStrictContinuation E T (S ++ List.replicate j E) ∧
      wedgePrefix ((T ++ (S ++ List.replicate j E)).map Subtype.val) ≠ 0 := by
  revert hlen
  induction j with
  | zero =>
      intro hlen
      simpa using And.intro hS hnS
  | succ j ih =>
      intro hlen
      have hlen_j : T.length + S.length + j ≤ d := by omega
      obtain ⟨hB0, hnB0⟩ := ih hlen_j
      let B : List (matrixModel (Fin d)) := S ++ List.replicate j E
      have hB : liStrictContinuation E T B := by
        simpa [B] using hB0
      have hnB : wedgePrefix ((T ++ B).map Subtype.val) ≠ 0 := by
        simpa [B] using hnB0
      have hBlen : B.length = S.length + j := by
        simp [B]
      have hlt : T.length + B.length < d := by
        rw [hBlen]
        omega
      have hAg : liAlmostGoodPrefix E (T ++ B) := by
        apply liAlmostGoodPrefix_append_strict <;> assumption
      have hcone : E ∈ liPrefixCone E (T ++ B) :=
        pureContinuation_reference E hE (T ++ B) hAg hnB
      have hBE : liStrictContinuation E T (B ++ [E]) := by
        rw [liStrictContinuation_snoc E T B E]
        exact ⟨hB, hlt, hcone⟩
      have hnNew : wedgePrefix ((T ++ (B ++ [E])).map Subtype.val) ≠ 0 := by
        rw [← List.append_assoc]
        exact liPrefix_snoc_nonzero (by simpa only [List.length_append] using hlt) hcone
      have hrep : S ++ List.replicate (j + 1) E = B ++ [E] := by
        rw [List.replicate_add j 1, ← List.append_assoc]
        simp [B]
      rw [hrep]
      exact ⟨hBE, hnNew⟩


noncomputable section

open RankOneRestriction

private theorem pureContinuation_wedge_append {d : ℕ} (T S : List (matrixModel (Fin d))) :
    wedgePrefix ((T++S).map Subtype.val) =
      wedgePrefix (T.map Subtype.val)*wedgePrefix (S.map Subtype.val) := by
  simp [wedgePrefix,List.map_append,List.prod_append]

private theorem pureContinuation_nonzero {d : ℕ} (E : matrixModel (Fin d))
    (T S : List (matrixModel (Fin d))) (hΘ : wedgePrefix (T.map Subtype.val) ≠ 0)
    (hs : liStrictContinuation E T S) : wedgePrefix ((T++S).map Subtype.val) ≠ 0 := by
  induction S using List.reverseRecOn with
  | nil => simpa using hΘ
  | append_singleton S c _ =>
    obtain ⟨_,hdeg,hc⟩ := (liStrictContinuation_snoc E T S c).mp hs
    rw [← List.append_assoc]
    exact liPrefix_snoc_nonzero (by simpa only [List.length_append] using hdeg) hc

private theorem pureContinuation_ann_left {d p q r : ℕ} (Θ C : FormAlgebra d)
    (hC : C ∈ forms d r r) (x : forms d p q) (h : Θ*x.val=0) :
    (Θ*C)*x.val=0 := by
  have he : Even ((p+q)*(r+r)) := (show Even (r+r) from ⟨r,rfl⟩).mul_left _
  have hc : C*x.val=x.val*C := by
    simpa only [he.neg_one_pow,one_smul] using forms_graded_comm hC x.property
  rw [mul_assoc,hc,← mul_assoc,h,zero_mul]

/-- Strict continuation preserves the actual annihilator in both pure
bidegrees throughout their admissible range. -/
theorem pureContinuationInjective {d p : ℕ} (E : matrixModel (Fin d)) (hE : E.val.PosDef)
    (T S : List (matrixModel (Fin d))) (hT : liAlmostGoodPrefix E T)
    (hΘ : wedgePrefix (T.map Subtype.val) ≠ 0) (hS : liStrictContinuation E T S)
    (hdeg : T.length+S.length+p≤d) :
    (thetaAnnihilator d p 0 (wedgePrefix ((T++S).map Subtype.val)) =
      thetaAnnihilator d p 0 (wedgePrefix (T.map Subtype.val))) ∧
    (thetaAnnihilator d 0 p (wedgePrefix ((T++S).map Subtype.val)) =
      thetaAnnihilator d 0 p (wedgePrefix (T.map Subtype.val))) := by
  let k := d-(T.length+S.length+p)
  let R := List.replicate k E
  have hR : R.length=k := List.length_replicate
  have hn := pureContinuation_nonzero E T S hΘ hS
  have hlen : T.length+S.length+k≤d := by dsimp [k]; omega
  have hs' : liStrictContinuation E T (S++R) :=
    (liStrictContinuation_append_replicate E hE T S k hS hn hT hlen).1
  have hd : T.length+(S++R).length+p=d := by
    rw [List.length_append,hR]
    dsimp [k]
    omega
  let Θ := wedgePrefix (T.map Subtype.val)
  let G := wedgePrefix ((T++S).map Subtype.val)
  let Ω := wedgePrefix ((T++(S++R)).map Subtype.val)
  obtain ⟨hp,hq⟩ : LiPurePairing d p 0 Ω Θ ∧ LiPurePairing d 0 p Ω Θ :=
    (liPure E hE).2.1 T (S++R) hT hΘ hs' hd
  have hprod : Ω = G*wedgePrefix (R.map Subtype.val) := by
    dsimp [Ω,G]
    rw [← List.append_assoc,pureContinuation_wedge_append]
  have back {a b : ℕ} (h : LiPurePairing d a b Ω Θ) :
      thetaAnnihilator d a b G = thetaAnnihilator d a b Θ := by
    ext x
    simp only [thetaAnnihilator_mem]
    constructor
    · intro hx
      have hz : Ω*x.val=0 := hprod ▸
        pureContinuation_ann_left _ _ (factors R).property x hx
      exact (h x).2.1.mp (by simp [liHRRaw,hz])
    · intro hx
      change wedgePrefix ((T++S).map Subtype.val)*x.val=0
      rw [pureContinuation_wedge_append]
      exact pureContinuation_ann_left _ _ (factors S).property x hx
  exact ⟨back hp,back hq⟩

theorem pureContinuation_step {d p : ℕ} (E c : matrixModel (Fin d)) (hE : E.val.PosDef)
    (T : List (matrixModel (Fin d))) (hT : liAlmostGoodPrefix E T)
    (hΘ : wedgePrefix (T.map Subtype.val) ≠ 0) (hc : c ∈ liPrefixCone E T)
    (hdeg : T.length+1+p≤d) :
    (thetaAnnihilator d p 0 (wedgePrefix ((T++[c]).map Subtype.val)) =
      thetaAnnihilator d p 0 (wedgePrefix (T.map Subtype.val))) ∧
    (thetaAnnihilator d 0 p (wedgePrefix ((T++[c]).map Subtype.val)) =
      thetaAnnihilator d 0 p (wedgePrefix (T.map Subtype.val))) := by
  have hs : liStrictContinuation E T [c] := by
    apply (liStrictContinuation_snoc E T [] c).mpr
    exact ⟨(liStrictContinuation_empty E T).mpr (by omega),by simp; omega,by simpa using hc⟩
  exact pureContinuationInjective E hE T [c] hT hΘ hs (by simpa using hdeg)


 
theorem liPrefixModel.pureContinuation {d p : ℕ} (P : liPrefixModel d)
    (S : List (matrixModel (Fin d))) (hP : P.almostGoodPrefix) (hn : P.theta ≠ 0)
    (hS : P.strictContinuation S) (hd : P.factors.length+S.length+p≤d) :
    thetaAnnihilator d p 0 (wedgePrefix ((P.factors++S).map Subtype.val)) =
      thetaAnnihilator d p 0 P.theta ∧
    thetaAnnihilator d 0 p (wedgePrefix ((P.factors++S).map Subtype.val)) =
      thetaAnnihilator d 0 p P.theta :=
  pureContinuationInjective P.reference P.reference_positive P.factors S hP hn hS hd

theorem pureContinuation_witness :
    let E : matrixModel (Fin 2) := ⟨1,Matrix.isHermitian_one⟩
    thetaAnnihilator 2 0 0 (matrixForm E.val) = ⊥ ∧
      thetaAnnihilator 2 1 0 (matrixForm E.val) = ⊥ ∧
      thetaAnnihilator 2 0 1 (matrixForm E.val) = ⊥ := by
  let E : matrixModel (Fin 2) := ⟨1,Matrix.isHermitian_one⟩
  have hE : E.val.PosDef := Matrix.PosDef.one
  have hT := liAlmostGoodPrefix_empty E
  have hp : wedgePrefix (([] : List (matrixModel (Fin 2))).map Subtype.val) ≠ 0 := by simp
  have hc := pureContinuation_reference E hE [] hT hp
  have h₀ := (pureContinuation_step (p:=0) E E hE [] hT hp hc (by decide)).1
  have h₁ := pureContinuation_step (p:=1) E E hE [] hT hp hc (by decide)
  have hbot (p q : ℕ) : thetaAnnihilator 2 p q (1 : FormAlgebra 2) = ⊥ := by
    ext x
    simp only [thetaAnnihilator_mem,one_mul,Submodule.mem_bot]
    change x.val = (0 : forms 2 p q).val ↔ x = 0
    exact Subtype.ext_iff.symm
  simp only [List.nil_append,List.map_cons,List.map_nil,wedgePrefix,
    List.prod_cons,List.prod_nil,mul_one] at h₀ h₁
  exact ⟨h₀.trans (hbot 0 0),h₁.1.trans (hbot 1 0),h₁.2.trans (hbot 0 1)⟩

end

end AnisotropicBarriers
