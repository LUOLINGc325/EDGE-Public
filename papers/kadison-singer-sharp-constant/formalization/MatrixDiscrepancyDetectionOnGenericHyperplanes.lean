import MatrixDiscrepancyPerfectExteriorCoefficientPairing
import Mathlib.LinearAlgebra.CliffordAlgebra.Contraction
import Mathlib.Topology.Maps.Basic
import Mathlib.LinearAlgebra.Dual.Lemmas

open scoped BigOperators
open Set
namespace AnisotropicBarriers
noncomputable section

/-- The normal (1,1)-form i α ∧ bar α for the specified holomorphic covector. -/
def hyperplaneRankOne {d : ℕ} (u : Fin d → ℂ) : FormAlgebra d :=
  Complex.I • (formAlpha u * formConj d (formAlpha u))

private theorem hyper_anti {V : Type*} [AddCommGroup V] [Module ℂ V] (v w : V) :
    ExteriorAlgebra.ι ℂ v * ExteriorAlgebra.ι ℂ w = -(ExteriorAlgebra.ι ℂ w * ExteriorAlgebra.ι ℂ v) :=
  eq_neg_of_add_eq_zero_left (ExteriorAlgebra.ι_add_mul_swap v w)

private theorem hyper_two_comm {V : Type*} [AddCommGroup V] [Module ℂ V] (a b v : V) :
    (ExteriorAlgebra.ι ℂ a * ExteriorAlgebra.ι ℂ b) * ExteriorAlgebra.ι ℂ v =
    ExteriorAlgebra.ι ℂ v * (ExteriorAlgebra.ι ℂ a * ExteriorAlgebra.ι ℂ b) := by
  rw [mul_assoc, hyper_anti b v, mul_neg, ← mul_assoc, hyper_anti a v, neg_mul, neg_neg, mul_assoc]

/-- Two independent conormal generators cut out precisely the kernel of the induced restriction. -/
theorem hyperplane_map_zero_iff {V W : Type*} [AddCommGroup V] [Module ℂ V]
    [AddCommGroup W] [Module ℂ W] (a b : V) (f g : Module.Dual ℂ V)
    (r : V →ₗ[ℂ] W) (s : W →ₗ[ℂ] V)
    (ha : r a = 0) (hb : r b = 0) (hfa : f a = 1) (hga : g a = 0) (hgb : g b = 1)
    (hdec : ∀ v, s (r v) = v - f v • a - g v • b) (x : ExteriorAlgebra ℂ V) :
    ExteriorAlgebra.map r x = 0 ↔ (ExteriorAlgebra.ι ℂ a * ExteriorAlgebra.ι ℂ b) * x = 0 := by
  let P := (ExteriorAlgebra.map s).comp (ExteriorAlgebra.map r)
  let T := ExteriorAlgebra.ι ℂ a * ExteriorAlgebra.ι ℂ b
  have hta : T * ExteriorAlgebra.ι ℂ a = 0 := by
    dsimp only [T]
    rw [mul_assoc, hyper_anti b a, mul_neg, ← mul_assoc, ExteriorAlgebra.ι_sq_zero, zero_mul, neg_zero]
  have htb : T * ExteriorAlgebra.ι ℂ b = 0 := by
    simp [T, mul_assoc]
  have hgen (v : V) : T * P (ExteriorAlgebra.ι ℂ v) = T * ExteriorAlgebra.ι ℂ v := by
    simp only [P, AlgHom.comp_apply, ExteriorAlgebra.map_apply_ι, hdec, map_sub, map_smul,
      mul_sub, mul_smul_comm, hta, htb, smul_zero, sub_zero]
  have hcomp (y : ExteriorAlgebra ℂ V) : T * P y = T * y := by
    induction y using CliffordAlgebra.left_induction with
    | algebraMap t => rw [AlgHom.commutes]
    | add u v hu hv => rw [map_add, mul_add, mul_add, hu, hv]
    | ι_mul y v ih =>
      change T * P (ExteriorAlgebra.ι ℂ v * y) = T * (ExteriorAlgebra.ι ℂ v * y)
      have hc : T * ExteriorAlgebra.ι ℂ v = ExteriorAlgebra.ι ℂ v * T := hyper_two_comm a b v
      rw [map_mul, ← mul_assoc, hgen, hc, mul_assoc, ih, ← mul_assoc, ← hc, mul_assoc]
  constructor
  · intro h
    simpa only [P, AlgHom.comp_apply, h, map_zero, mul_zero, T] using (hcomp x).symm
  · intro h
    rw [mul_assoc] at h
    let D : Module.Dual ℂ V →ₗ[ℂ] ExteriorAlgebra ℂ V →ₗ[ℂ] ExteriorAlgebra ℂ V :=
      CliffordAlgebra.contractLeft (Q := 0)
    have hh := congrArg (fun y : ExteriorAlgebra ℂ V => ExteriorAlgebra.map r (D g (D f y))) h
    simp only [D, ExteriorAlgebra.ι, CliffordAlgebra.contractLeft_ι_mul, map_zero,
      map_sub, map_smul, hfa, one_smul, hga, zero_smul, hgb, map_mul] at hh
    simpa only [ExteriorAlgebra.map_apply_ι, ha, hb, map_zero,
      zero_mul, sub_zero, add_zero, zero_sub, neg_zero] using hh
/-- The actual hyperplane in the complex tangent space cut out by the covector u. -/
def hyperplaneNormal {d : ℕ} (u : Fin d → ℂ) : (Fin d → ℂ) →ₗ[ℂ] ℂ where
  toFun v := ∑ i, u i * v i
  map_add' v w := by simp [mul_add,Finset.sum_add_distrib]
  map_smul' c v := by simp [Finset.mul_sum,mul_left_comm]

def hyperplaneSpace {d : ℕ} (u : Fin d → ℂ) := (hyperplaneNormal u).ker

abbrev HyperplaneDual {d : ℕ} (H : Submodule ℂ (Fin d → ℂ)) :=
  Module.Dual ℂ H × (H →ₛₗ[starRingEnd ℂ] ℂ)

private def restHol {d : ℕ} (H : Submodule ℂ (Fin d → ℂ)) (i : Fin d) : Module.Dual ℂ H where
  toFun z := z.val i
  map_add' _ _ := rfl
  map_smul' _ _ := rfl
private def restBar {d : ℕ} (H : Submodule ℂ (Fin d → ℂ)) (i : Fin d) :
    H →ₛₗ[starRingEnd ℂ] ℂ where
  toFun z := star (z.val i)
  map_add' z w := by simp
  map_smul' c z := by simp [smul_eq_mul,star_mul']

/-- Pullback to H acts on holomorphic and antiholomorphic covectors by evaluation on the inclusion. -/
def hyperplaneCovectorPullback {d : ℕ} (H : Submodule ℂ (Fin d → ℂ)) :
    FormVectors d →ₗ[ℂ] HyperplaneDual H where
  toFun v := (∑i, v (dzLabel i) • restHol H i, ∑i, v (dbarLabel i) • restBar H i)
  map_add' v w := by simp [add_smul, Finset.sum_add_distrib]
  map_smul' c v := by simp [Finset.smul_sum, smul_smul]

def hyperplaneRestriction {d : ℕ} (H : Submodule ℂ (Fin d → ℂ)) :
    FormAlgebra d →ₐ[ℂ] ExteriorAlgebra ℂ (HyperplaneDual H) :=
  ExteriorAlgebra.map (hyperplaneCovectorPullback H)

private theorem restHol_eval {d : ℕ} (H : Submodule ℂ (Fin d → ℂ)) (v : FormVectors d) (w : H) :
    (hyperplaneCovectorPullback H v).1 w = ∑ i, v (dzLabel i)*w.val i := by
  simp [hyperplaneCovectorPullback, restHol, LinearMap.sum_apply, smul_eq_mul]
private theorem restBar_eval {d : ℕ} (H : Submodule ℂ (Fin d → ℂ)) (v : FormVectors d) (w : H) :
    (hyperplaneCovectorPullback H v).2 w = ∑ i, v (dbarLabel i)*star (w.val i) := by
  simp [hyperplaneCovectorPullback, restBar, LinearMap.sum_apply, smul_eq_mul]

private def patchVec {d : ℕ} (u v : Fin d → ℂ) : FormVectors d :=
  (∑i, u i • Finsupp.single (dzLabel i) 1) + ∑i, v i • Finsupp.single (dbarLabel i) 1

private theorem hp_dz_inj {d : ℕ} (i j : Fin d) : dzLabel i = dzLabel j ↔ i = j := by
  constructor
  · intro h; apply Fin.ext; have := congrArg Fin.val h; simp only [dzLabel] at this; omega
  · exact congrArg dzLabel
private theorem hp_db_inj {d : ℕ} (i j : Fin d) : dbarLabel i = dbarLabel j ↔ i = j := by
  constructor
  · intro h; apply Fin.ext; have := congrArg Fin.val h; simp only [dbarLabel] at this; omega
  · exact congrArg dbarLabel
private theorem hp_cross {d : ℕ} (i j : Fin d) : dzLabel i ≠ dbarLabel j := by
  intro h; have := congrArg Fin.val h; simp only [dzLabel,dbarLabel] at this; omega
private theorem hp_cross' {d : ℕ} (i j : Fin d) : dbarLabel i ≠ dzLabel j := (hp_cross j i).symm

private theorem patchVec_hol {d : ℕ} (u v : Fin d → ℂ) (j : Fin d) :
    patchVec u v (dzLabel j) = u j := by
  classical
  simp [patchVec, Finsupp.single_apply, hp_dz_inj, hp_cross]
private theorem patchVec_bar {d : ℕ} (u v : Fin d → ℂ) (j : Fin d) :
    patchVec u v (dbarLabel j) = v j := by
  classical
  simp [patchVec, Finsupp.single_apply, hp_db_inj, hp_cross']

private def hNormal {d : ℕ} (u : Fin d → ℂ) := patchVec u 0
private def bNormal {d : ℕ} (u : Fin d → ℂ) := patchVec 0 (fun i => star (u i))

private theorem hNormal_form {d : ℕ} (u : Fin d → ℂ) :
    ExteriorAlgebra.ι ℂ (hNormal u) = formAlpha u := by
  simp only [hNormal,patchVec,Pi.zero_apply,zero_smul,Finset.sum_const_zero,add_zero,
    formAlpha,dz,map_sum,map_smul]
private theorem bNormal_form {d : ℕ} (u : Fin d → ℂ) :
    ExteriorAlgebra.ι ℂ (bNormal u) = formConj d (formAlpha u) := by
  simp only [bNormal,patchVec,Pi.zero_apply,zero_smul,Finset.sum_const_zero,zero_add,
    formAlpha,dbar,map_sum,map_smul,formConj_smul,formConj_dz]

private theorem hNormal_restrict {d : ℕ} (u : Fin d → ℂ) :
    hyperplaneCovectorPullback (hyperplaneSpace u) (hNormal u) = 0 := by
  apply Prod.ext
  · ext w
    rw [restHol_eval]
    change ∑ i, hNormal u (dzLabel i)*w.val i = 0
    simp only [hNormal,patchVec_hol]
    exact w.property
  · ext w
    simp [restBar_eval,hNormal,patchVec_bar]
private theorem bNormal_restrict {d : ℕ} (u : Fin d → ℂ) :
    hyperplaneCovectorPullback (hyperplaneSpace u) (bNormal u) = 0 := by
  apply Prod.ext
  · ext w
    simp [restHol_eval,bNormal,patchVec_hol]
  · ext w
    have hw : ∑i, u i * w.val i = 0 := w.property
    rw [restBar_eval]
    change ∑ i, bNormal u (dbarLabel i)*star (w.val i) = 0
    simpa only [bNormal,patchVec_bar, star_sum, star_mul', star_zero] using congrArg star hw

private theorem coord_ext {d : ℕ} {v w : FormVectors d}
    (h : ∀ i, v (dzLabel i) = w (dzLabel i)) (b : ∀ i, v (dbarLabel i) = w (dbarLabel i)) :
    v=w := by
  ext t
  let i : Fin d := ⟨t.val/2,by omega⟩
  rcases Nat.mod_two_eq_zero_or_one t.val with ht | ht
  · have he : dzLabel i = t := by ext; simp only [dzLabel,i]; omega
    simpa only [he] using h i
  · have he : dbarLabel i = t := by ext; simp only [dbarLabel,i]; omega
    simpa only [he] using b i

private def patchCol {d : ℕ} (u : Fin d → ℂ) (k : Fin d) (hk : u k ≠ 0) (j : Fin d) :
    hyperplaneSpace u :=
  ⟨Pi.single j 1 - (u j/u k) • Pi.single k 1, by
    change ∑ i, u i * (Pi.single j 1 - (u j/u k) • Pi.single k 1 : Fin d → ℂ) i = 0
    simp [Pi.single_apply, mul_sub, Finset.sum_sub_distrib, mul_ite, smul_eq_mul]
    field_simp; ring⟩

private def patchSection {d : ℕ} (u : Fin d → ℂ) (k : Fin d) (hk : u k ≠ 0) :
    HyperplaneDual (hyperplaneSpace u) →ₗ[ℂ] FormVectors d where
  toFun y := patchVec (fun j => y.1 (patchCol u k hk j)) (fun j => y.2 (patchCol u k hk j))
  map_add' y z := by apply coord_ext <;> intro j <;> simp [patchVec_hol,patchVec_bar]
  map_smul' c y := by apply coord_ext <;> intro j <;> simp [patchVec_hol,patchVec_bar]

private def patchEval {d : ℕ} (i : FormLabel d) (a : ℂ) : Module.Dual ℂ (FormVectors d) :=
  a⁻¹ • Finsupp.lapply i

private theorem patch_dec {d : ℕ} (u : Fin d → ℂ) (k : Fin d) (hk : u k ≠ 0) (v : FormVectors d) :
    patchSection u k hk (hyperplaneCovectorPullback (hyperplaneSpace u) v) =
      v - patchEval (dzLabel k) (u k) v • hNormal u -
        patchEval (dbarLabel k) (star (u k)) v • bNormal u := by
  apply coord_ext
  · intro j
    simp [patchSection,patchVec_hol,restHol_eval,patchCol,Pi.single_apply,mul_sub,
      Finset.sum_sub_distrib,mul_ite,smul_eq_mul,patchEval,hNormal,bNormal]
    ring
  · intro j
    simp [patchSection,patchVec_bar,restBar_eval,patchCol,Pi.single_apply,star_sub,
      Finset.sum_sub_distrib,mul_sub,mul_ite,smul_eq_mul,star_div₀,apply_ite star,
      patchEval,hNormal,bNormal]
    ring

theorem hyperplaneRestriction_zero_iff {d : ℕ} (u : Fin d → ℂ) (hu : u≠0) (x : FormAlgebra d) :
    hyperplaneRestriction (hyperplaneSpace u) x = 0 ↔ hyperplaneRankOne u * x = 0 := by
  obtain ⟨k,hk⟩ : ∃k,u k≠0 := by
    by_contra! h; exact hu (funext h)
  have hstar : (starRingEnd ℂ) (u k) ≠ 0 := by simpa using hk
  have h := hyperplane_map_zero_iff (hNormal u) (bNormal u)
    (patchEval (dzLabel k) (u k)) (patchEval (dbarLabel k) (star (u k)))
    (hyperplaneCovectorPullback (hyperplaneSpace u)) (patchSection u k hk)
    (hNormal_restrict u) (bNormal_restrict u)
    (by simp [patchEval,hNormal,patchVec_hol,hk])
    (by simp [patchEval,hNormal,patchVec_bar])
    (by simp [patchEval,bNormal,patchVec_bar,hstar]) (patch_dec u k hk) x
  simpa only [hyperplaneRestriction,hyperplaneRankOne,smul_mul_assoc,smul_eq_zero,
    Complex.I_ne_zero,false_or,hNormal_form,bNormal_form] using h
private def hypB {d : ℕ} (x : FormAlgebra d) (u v : Fin d → ℂ) :=
  (formAlpha u * formConj d (formAlpha v)) * x

private theorem hHol_add {d : ℕ} (u v : Fin d → ℂ) :
    formAlpha (u+v) = formAlpha u + formAlpha v := by
  simp [formAlpha, add_smul, Finset.sum_add_distrib]
private theorem hHol_smul {d : ℕ} (c : ℂ) (u : Fin d → ℂ) :
    formAlpha (c • u) = c • formAlpha u := by
  simp [formAlpha, Finset.smul_sum, smul_smul]
private theorem hHol_single {d : ℕ} (i : Fin d) :
    formAlpha (Pi.single i (1:ℂ)) = dz i := by
  classical
  simp [formAlpha, Pi.single_apply, ite_smul, Finset.sum_ite_eq']

private theorem hypB_addL {d : ℕ} (x : FormAlgebra d) (u v w : Fin d → ℂ) :
    hypB x (u+v) w = hypB x u w + hypB x v w := by simp [hypB,hHol_add,add_mul]
private theorem hypB_addR {d : ℕ} (x : FormAlgebra d) (u v w : Fin d → ℂ) :
    hypB x u (v+w) = hypB x u v + hypB x u w := by simp [hypB,hHol_add,mul_add,add_mul]
private theorem hypB_smulL {d : ℕ} (x : FormAlgebra d) (c : ℂ) (u v : Fin d → ℂ) :
    hypB x (c • u) v = c • hypB x u v := by simp [hypB,hHol_smul]
private theorem hypB_smulR {d : ℕ} (x : FormAlgebra d) (c : ℂ) (u v : Fin d → ℂ) :
    hypB x u (c • v) = star c • hypB x u v := by simp [hypB,hHol_smul,formConj_smul]

theorem hyperplane_rankOne_polarize {d : ℕ} (x : FormAlgebra d)
    (hz : ∀ u : Fin d → ℂ, hyperplaneRankOne u * x = 0) :
    ∀ i j : Fin d, (dz i * dbar j) * x = 0 := by
  have hdiag (u : Fin d → ℂ) : hypB x u u = 0 := by
    have h := hz u
    rw [hyperplaneRankOne, smul_mul_assoc] at h
    exact (smul_eq_zero.mp h).resolve_left Complex.I_ne_zero
  have hall (u v : Fin d → ℂ) : hypB x u v = 0 := by
    have h1 := hdiag (u+v)
    rw [hypB_addL,hypB_addR,hypB_addR,hdiag,hdiag,zero_add,add_zero] at h1
    have h2 := hdiag (Complex.I • u + v)
    rw [hypB_addL,hypB_addR,hypB_addR,hdiag,hdiag,zero_add,add_zero, hypB_smulL,hypB_smulR,
      Complex.star_def,Complex.conj_I,neg_smul] at h2
    have h2' : Complex.I • (hypB x u v - hypB x v u) = 0 := by
      rw [smul_sub,sub_eq_add_neg]; exact h2
    have he := sub_eq_zero.mp ((smul_eq_zero.mp h2').resolve_left Complex.I_ne_zero)
    rw [← he] at h1
    have h3 : (2:ℂ) • hypB x u v = 0 := by simpa only [two_smul] using h1
    exact (smul_eq_zero.mp h3).resolve_left (by norm_num)
  intro i j
  simpa [hypB,hHol_single,formConj_dz] using hall (Pi.single i 1) (Pi.single j 1)

private theorem hypB_eval {d : ℕ} (L : FormAlgebra d →ₗ[ℂ] ℂ) (x : FormAlgebra d)
    (u : Fin d → ℂ) :
    L (hyperplaneRankOne u * x) = Complex.I * ∑ i, ∑ j,
      u i * star (u j) * L ((dz i * dbar j) * x) := by
  simp only [hyperplaneRankOne, formAlpha, map_sum, formConj_smul, formConj_dz,
    Finset.sum_mul, Finset.mul_sum, smul_mul_assoc, mul_smul_comm, map_smul, smul_eq_mul,
    Finset.mul_sum, mul_assoc]
  rw [Finset.sum_comm]
  simp only [mul_left_comm]

theorem hyperplane_wedge_closed {d : ℕ} (x : FormAlgebra d) :
    IsClosed {u : Fin d → ℂ | hyperplaneRankOne u * x = 0} := by
  let e := (exteriorFormBasis d).equivFun
  have hcont : Continuous (fun u : Fin d → ℂ => e (hyperplaneRankOne u * x)) := by
    apply continuous_pi
    intro s
    let L := (LinearMap.proj s).comp e.toLinearMap
    change Continuous (fun u : Fin d → ℂ => L (hyperplaneRankOne u * x))
    simp_rw [hypB_eval]
    fun_prop
  have hset : {u : Fin d → ℂ | hyperplaneRankOne u * x = 0} =
      {u | e (hyperplaneRankOne u * x) = 0} := by ext u; simp
  rw [hset]
  exact isClosed_eq hcont continuous_const
private theorem basis_peel {d : ℕ} (s : Finset (FormLabel d)) (i : FormLabel d) (hi : i ∈ s) :
    ∃ c : ℂ, exteriorFormBasis d s =
      c • (exteriorFormBasis d (s.erase i) * exteriorFormBasis d {i}) := by
  let S : Set.powersetCard (FormLabel d) (s.erase i).card := ⟨s.erase i, rfl⟩
  let T : Set.powersetCard (FormLabel d) 1 := ⟨{i}, by simp⟩
  have hd : Disjoint S.val T.val := by simp [S,T]
  have h := ExteriorAlgebra.basis_mul_of_disjoint
    (Finsupp.basisSingleOne : Module.Basis (FormLabel d) ℂ (FormVectors d)) S T hd
  have hu : (Set.powersetCard.disjUnion (s:=S) (t:=T) hd).val = s := by
    rw [Set.powersetCard.coe_disjUnion, Finset.disjUnion_eq_union]
    change s.erase i ∪ {i} = s
    ext j
    by_cases he : j = i <;> simp [he, hi]
  change exteriorFormBasis d (s.erase i) * exteriorFormBasis d {i} =
    (Set.powersetCard.permOfDisjoint (s:=S) (t:=T) hd).sign • exteriorFormBasis d _ at h
  rw [hu] at h
  rcases Int.units_eq_one_or (Set.powersetCard.permOfDisjoint (s:=S) (t:=T) hd).sign with hf | hf
  · exact ⟨1, by simpa [hf] using h.symm⟩
  · exact ⟨-1, by simp [h, hf]⟩

private theorem hyper_pair_central {V : Type*} [AddCommGroup V] [Module ℂ V]
    (a b : V) (x : ExteriorAlgebra ℂ V) :
    (ExteriorAlgebra.ι ℂ a * ExteriorAlgebra.ι ℂ b) * x =
      x * (ExteriorAlgebra.ι ℂ a * ExteriorAlgebra.ι ℂ b) := by
  let T := ExteriorAlgebra.ι ℂ a * ExteriorAlgebra.ι ℂ b
  change T*x=x*T
  induction x using CliffordAlgebra.left_induction with
  | algebraMap c => exact (Algebra.commutes c T).symm
  | add y z hy hz => rw [mul_add,add_mul,hy,hz]
  | ι_mul y v ih =>
    change T*(ExteriorAlgebra.ι ℂ v*y)=(ExteriorAlgebra.ι ℂ v*y)*T
    rw [←mul_assoc,show T * ExteriorAlgebra.ι ℂ v = ExteriorAlgebra.ι ℂ v * T from
      hyper_two_comm a b v,mul_assoc,ih,mul_assoc]

/-- Missing one label of each type detects every form below top holomorphic and antiholomorphic degree. -/
theorem hyperplane_units_detect {d p q : ℕ} {x : FormAlgebra d} (hx : x ∈ forms d p q)
    (hp : p < d) (hq : q < d)
    (h : ∀ i j : Fin d, (dz i * dbar j) * x = 0) : x = 0 := by
  apply formDual_left hx
  intro y hy
  induction hy using Submodule.span_induction with
  | mem v hv =>
    obtain ⟨⟨s, he, ho⟩, rfl⟩ := hv
    have he' : (s.filter (fun i : FormLabel d => i.val%2=0)).Nonempty :=
      Finset.card_pos.mp (by change 0 < formHolomorphicDegree s; omega)
    have ho' : (s.filter (fun i : FormLabel d => i.val%2=1)).Nonempty :=
      Finset.card_pos.mp (by change 0 < formAntiholomorphicDegree s; omega)
    obtain ⟨a, ha⟩ := he'
    obtain ⟨b, hb⟩ := ho'
    obtain ⟨has, hap⟩ := Finset.mem_filter.mp ha
    obtain ⟨hbs, hbp⟩ := Finset.mem_filter.mp hb
    let i : Fin d := ⟨a.val / 2, by omega⟩
    let j : Fin d := ⟨b.val / 2, by omega⟩
    have hai : dzLabel i = a := by ext; simp only [dzLabel, i]; omega
    have hbj : dbarLabel j = b := by ext; simp only [dbarLabel, j]; omega
    have hab : a ≠ b := by
      intro hh
      have hh' := congrArg (fun z : FormLabel d => z.val%2) hh
      omega
    obtain ⟨t, ht⟩ := basis_peel s b hbs
    obtain ⟨r, hr⟩ := basis_peel (s.erase b) a (Finset.mem_erase.mpr ⟨hab,has⟩)
    have haz : exteriorFormBasis d {a} = dz i := by rw [←hai, exteriorFormBasis_singleton]; rfl
    have hbz : exteriorFormBasis d {b} = dbar j := by rw [←hbj, exteriorFormBasis_singleton]; rfl
    have hhol : (s.erase b).filter (fun t : FormLabel d => t.val % 2 = 0) =
        s.filter (fun t => t.val % 2 = 0) := by
      ext z
      by_cases hz : z = b <;> simp [hz,hbp]
    have hbar : (s.erase b).filter (fun t : FormLabel d => t.val % 2 = 1) =
        (s.filter (fun t => t.val % 2 = 1)).erase b := by
      ext z
      simp [and_assoc]
    have hmem : b ∈ s.filter (fun t : FormLabel d => t.val % 2 = 1) := Finset.mem_filter.mpr ⟨hbs,hbp⟩
    have hdeg := wedge_mem_forms hx (exteriorFormBasis_mem_forms (s.erase b))
    have h0 : p + formHolomorphicDegree (s.erase b) = d := by
      unfold formHolomorphicDegree; rw [hhol]; change p + formHolomorphicDegree s = d; omega
    have h1 : q + formAntiholomorphicDegree (s.erase b) = d-1 := by
      unfold formAntiholomorphicDegree
      rw [hbar,Finset.card_erase_of_mem hmem]
      change q + (formAntiholomorphicDegree s - 1) = d-1
      omega
    rw [h0,h1] at hdeg
    have test (k : Fin d) : (x * exteriorFormBasis d (s.erase b)) * dbar k = 0 := by
      rw [hr,haz,mul_smul_comm,smul_mul_assoc]
      have central : (dz i * dbar k) * (x * exteriorFormBasis d ((s.erase b).erase a)) =
          (x * exteriorFormBasis d ((s.erase b).erase a)) * (dz i * dbar k) :=
        hyper_pair_central _ _ _
      have prod : (x * (exteriorFormBasis d ((s.erase b).erase a) * dz i)) * dbar k =
          (x * exteriorFormBasis d ((s.erase b).erase a)) * (dz i * dbar k) := by
        simp only [mul_assoc]
      rw [prod,←central,←mul_assoc,h,zero_mul,smul_zero]
    have hz : x * exteriorFormBasis d (s.erase b) = 0 := by
      apply (formDual (by omega) hdeg).mpr
      intro y hy
      obtain ⟨z,rfl⟩ := formAlpha_conj_surjective hy
      rw [formAlpha_conj,Finset.mul_sum,map_sum]
      apply Finset.sum_eq_zero
      intro k hk
      rw [mul_smul_comm,test,smul_zero,map_zero]
    change formTopCoefficient d (x * exteriorFormBasis d s) = 0
    rw [ht,mul_smul_comm,←mul_assoc,hz,zero_mul,smul_zero,map_zero]
  | zero => simp
  | add u v hu hv ih1 ih2 => rw [mul_add, map_add, ih1, ih2, zero_add]
  | smul c a ha ih => rw [mul_smul_comm, map_smul, ih, smul_zero]

/-- A complex hyperplane, recorded as its actual tangent subspace. -/
@[ext] structure FormHyperplane (d : ℕ) where
  carrier : Submodule ℂ (Fin d → ℂ)
  codim_one : Module.finrank ℂ ((Fin d → ℂ) ⧸ carrier) = 1

private theorem hyperplaneNormal_ne_zero {d : ℕ} {u : Fin d → ℂ} (hu : u ≠ 0) :
    hyperplaneNormal u ≠ 0 := by
  intro hn
  apply hu
  funext i
  have h := LinearMap.congr_fun hn (Pi.single i 1)
  simpa [hyperplaneNormal,Pi.single_apply,mul_ite] using h

private theorem hyperplaneNormal_represent {d : ℕ} (L : Module.Dual ℂ (Fin d → ℂ))
    (hL : L ≠ 0) : ∃ u : Fin d → ℂ, u ≠ 0 ∧ hyperplaneNormal u = L := by
  let u := fun i => L (Pi.single i (1 : ℂ))
  have hn : hyperplaneNormal u = L := by
    apply LinearMap.ext
    intro v
    have hv : (∑i, v i • Pi.single i (1:ℂ) : Fin d → ℂ) = v := by
      ext j
      simp [Finset.sum_apply,Pi.single_apply,mul_ite]
    change ∑i, L (Pi.single i 1) * v i = L v
    conv_rhs => rw [←hv]
    simp [mul_comm]
  refine ⟨u,?_,hn⟩
  intro hz
  apply hL
  rw [←hn,hz]
  ext v
  simp [hyperplaneNormal]

theorem FormHyperplane.isNormalKernel {d : ℕ} (H : FormHyperplane d) :
    ∃ u : Fin d → ℂ, u ≠ 0 ∧ hyperplaneSpace u = H.carrier := by
  let e : ((Fin d → ℂ) ⧸ H.carrier) ≃ₗ[ℂ] ℂ :=
    LinearEquiv.ofFinrankEq _ _ (by rw [H.codim_one,Module.finrank_self])
  let L := e.toLinearMap.comp H.carrier.mkQ
  have hs : Function.Surjective L := e.surjective.comp H.carrier.mkQ_surjective
  have hL : L ≠ 0 := by
    intro hz
    obtain ⟨v,hv⟩ := hs 1
    simp [hz] at hv
  obtain ⟨u,hu,hn⟩ := hyperplaneNormal_represent L hL
  refine ⟨u,hu,?_⟩
  unfold hyperplaneSpace
  rw [hn]
  ext v
  change e (H.carrier.mkQ v) = 0 ↔ v ∈ H.carrier
  simp

def formHyperplaneOfNormal {d : ℕ} (u : {u : Fin d → ℂ // u ≠ 0}) : FormHyperplane d :=
  ⟨hyperplaneSpace u.val, by
    have e := (hyperplaneNormal u.val).quotKerEquivOfSurjective
      (LinearMap.surjective (hyperplaneNormal_ne_zero u.property))
    change Module.finrank ℂ ((Fin d → ℂ) ⧸ (hyperplaneNormal u.val).ker) = 1
    calc
      _ = Module.finrank ℂ ℂ := e.finrank_eq
      _ = 1 := Module.finrank_self ℂ⟩

theorem formHyperplaneOfNormal_surjective (d : ℕ) : Function.Surjective (@formHyperplaneOfNormal d) := by
  intro H
  obtain ⟨u,hu,hH⟩ := H.isNormalKernel
  exact ⟨⟨u,hu⟩, FormHyperplane.ext hH⟩

/-- The dual projective topology is the quotient topology from nonzero covectors. -/
instance (d : ℕ) : TopologicalSpace (FormHyperplane d) :=
  TopologicalSpace.coinduced (@formHyperplaneOfNormal d) inferInstance

theorem formHyperplaneOfNormal_isQuotientMap (d : ℕ) :
    Topology.IsQuotientMap (@formHyperplaneOfNormal d) :=
  ⟨⟨rfl⟩, formHyperplaneOfNormal_surjective d⟩

/-- Li's Lemma 5.2 for the exterior-algebra pullback to complex hyperplanes. -/
theorem formRestrictionDetect {d p q : ℕ} {x : FormAlgebra d} (hx : x ∈ forms d p q)
    (hp : p < d) (hq : q < d) {S : Set (FormHyperplane d)} (hS : Dense S)
    (hvan : ∀ H ∈ S, hyperplaneRestriction H.carrier x = 0) : x = 0 := by
  let Z : Set (FormHyperplane d) := {H | hyperplaneRestriction H.carrier x = 0}
  have hZ : IsClosed Z := by
    apply isClosed_coinduced.mpr
    have hpre : formHyperplaneOfNormal ⁻¹' Z =
        (fun u : {u : Fin d → ℂ // u ≠ 0} => u.val) ⁻¹' {v | hyperplaneRankOne v * x = 0} := by
      ext u
      exact hyperplaneRestriction_zero_iff u.val u.property x
    rw [hpre]
    exact (hyperplane_wedge_closed x).preimage continuous_subtype_val
  have hsub : S ⊆ Z := fun H hH => hvan H hH
  have hall (H : FormHyperplane d) : H ∈ Z := closure_minimal hsub hZ (hS H)
  apply hyperplane_units_detect hx hp hq (hyperplane_rankOne_polarize x ?_)
  intro u
  by_cases hu : u = 0
  · simp [hu,hyperplaneRankOne,formAlpha]
  · exact (hyperplaneRestriction_zero_iff u hu x).mp (hall (formHyperplaneOfNormal ⟨u,hu⟩))

/-- In dimension one the nonzero (1,0)-form dz restricts to zero on every hyperplane. -/
theorem formRestriction_top_counterexample :
    dz (0 : Fin 1) ≠ 0 ∧ dz (0 : Fin 1) ∈ forms 1 1 0 ∧
    ∀ H : FormHyperplane 1, hyperplaneRestriction H.carrier (dz 0) = 0 := by
  refine ⟨?_, dz_mem_forms _, ?_⟩
  · have h := (exteriorFormBasis 1).ne_zero {dzLabel (0 : Fin 1)}
    simpa only [exteriorFormBasis_singleton,dz] using h
  · intro H
    obtain ⟨u,hu,hH⟩ := H.isNormalKernel
    rw [←hH, hyperplaneRestriction_zero_iff u hu]
    have haz : (dz (0 : Fin 1) * dbar 0) * dz 0 = 0 := by
      change (ExteriorAlgebra.ι ℂ _ * ExteriorAlgebra.ι ℂ _) * ExteriorAlgebra.ι ℂ _ = _
      rw [mul_assoc,hyper_anti _ _,mul_neg,← mul_assoc,ExteriorAlgebra.ι_sq_zero,zero_mul,neg_zero]
    simp [hyperplaneRankOne,formAlpha,formConj_smul,formConj_dz,haz]
end
end AnisotropicBarriers
