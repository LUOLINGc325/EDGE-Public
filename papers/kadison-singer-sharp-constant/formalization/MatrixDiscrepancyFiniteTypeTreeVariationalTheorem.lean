import MatrixDiscrepancyTreeRayleighBoundFromFiniteProbes
import MatrixDiscrepancyHilbertBlockInverseSchurLemma
import MatrixDiscrepancyPositiveResolventAboveSpectralEdge
import MatrixDiscrepancyUpperSpectralEdgeAndFiniteBalls

open scoped BigOperators
open Matrix
open scoped MatrixOrder ComplexOrder

namespace AnisotropicBarriers

noncomputable def treeMaximumEdge (T : treeModel) : ℝ :=
  sSup (Set.range fun v : T.TypeLabel => (typeRootedTree T v).resolventEdge)

noncomputable def treeResolventProbes (T : treeModel) (t : ℝ)
    (ht : ∀ v, (typeRootedTree T v).resolventEdge < t) : treeTypeProbes T :=
  fun v =>
    ⟨⟨typeRootMatrix T t ht v, (rootInverseSchur T t ht v).1.isHermitian⟩,
      (rootInverseSchur T t ht v).1⟩

theorem treeResolventCost (T : treeModel) (t : ℝ)
    (ht : ∀ v, (typeRootedTree T v).resolventEdge < t) (v : T.TypeLabel) :
    (treeProbeCost T (treeResolventProbes T t ht) v).val =
      (t : ℂ) • (1 : Matrix (Fin (T.dim v)) (Fin (T.dim v)) ℂ) := by
  dsimp [treeProbeCost, treeResolventProbes]
  rw [(rootInverseSchur T t ht v).2.2.2]
  rw [sub_add_cancel]
  exact (RCLike.real_smul_eq_coe_smul (K:=ℂ) t _).symm

theorem treeResolventEigenvalue (T : treeModel) (t : ℝ)
    (ht : ∀ v, (typeRootedTree T v).resolventEdge < t) (v : T.TypeLabel) :
    treeProbeEigenvalue T (treeResolventProbes T t ht) v = t := by
  letI : Nonempty (Fin (T.dim v)) := ⟨⟨0, T.dim_pos v⟩⟩
  have hmem : treeProbeEigenvalue T (treeResolventProbes T t ht) v ∈
      spectrum ℝ (treeProbeCost T (treeResolventProbes T t ht) v).val :=
    (matrixLargestEigenvalue_isGreatest (treeProbeCost T (treeResolventProbes T t ht) v)).1
  have hspec : spectrum ℝ (treeProbeCost T (treeResolventProbes T t ht) v).val = {t} := by
    let I : Matrix (Fin (T.dim v)) (Fin (T.dim v)) ℂ := 1
    have he : algebraMap ℝ (Matrix (Fin (T.dim v)) (Fin (T.dim v)) ℂ) t = (t:ℂ) • I := by
      rw [Algebra.algebraMap_eq_smul_one]
      exact RCLike.real_smul_eq_coe_smul (K:=ℂ) t I
    have hc := (treeResolventCost T t ht v).trans he.symm
    rw [hc]
    exact spectrum.scalar_eq t
  rw [hspec] at hmem
  exact Set.mem_singleton_iff.mp hmem

theorem treeVariation (T : treeModel) :
    sInf (Set.range (treeProbeMaximum T)) = treeMaximumEdge T := by
  have hS_nonempty : (Set.range (treeProbeMaximum T)).Nonempty := by
    let G : treeTypeProbes T := fun v =>
      ⟨⟨1, Matrix.isHermitian_one⟩, Matrix.PosDef.one⟩
    exact ⟨treeProbeMaximum T G, ⟨G, rfl⟩⟩
  have hlower : treeMaximumEdge T ≤ sInf (Set.range (treeProbeMaximum T)) := by
    apply le_csInf hS_nonempty
    intro y hy
    rcases hy with ⟨G, rfl⟩
    exact treeUpper T G
  have hle : sInf (Set.range (treeProbeMaximum T)) ≤ treeMaximumEdge T := by
    by_contra hnot
    have hlt : treeMaximumEdge T < sInf (Set.range (treeProbeMaximum T)) :=
      not_le.mp hnot
    let t : ℝ := (treeMaximumEdge T + sInf (Set.range (treeProbeMaximum T))) / 2
    have hEt : treeMaximumEdge T < t := by
      dsimp [t]
      linarith
    have htinf : t < sInf (Set.range (treeProbeMaximum T)) := by
      dsimp [t]
      linarith
    have ht : ∀ v : T.TypeLabel, (typeRootedTree T v).resolventEdge < t := by
      intro v
      have hbdd : BddAbove
          (Set.range (fun w : T.TypeLabel => (typeRootedTree T w).resolventEdge)) :=
        (Set.finite_range (fun w : T.TypeLabel => (typeRootedTree T w).resolventEdge)).bddAbove
      have hleE : (typeRootedTree T v).resolventEdge ≤ treeMaximumEdge T := by
        change (typeRootedTree T v).resolventEdge ≤
          sSup (Set.range (fun w : T.TypeLabel => (typeRootedTree T w).resolventEdge))
        exact le_csSup hbdd ⟨v, rfl⟩
      exact lt_of_le_of_lt hleE hEt
    let G : treeTypeProbes T := treeResolventProbes T t ht
    have hGmax : treeProbeMaximum T G = t := by
      change sSup (Set.range (fun v : T.TypeLabel => treeProbeEigenvalue T G v)) = t
      have hconst :
          (fun v : T.TypeLabel => treeProbeEigenvalue T G v) =
            (fun _ : T.TypeLabel => t) := by
        funext v
        dsimp [G]
        exact treeResolventEigenvalue T t ht v
      rw [hconst]
      simp
    have hmem : t ∈ Set.range (treeProbeMaximum T) := by
      exact ⟨G, hGmax⟩
    have hbdd : BddBelow (Set.range (treeProbeMaximum T)) := by
      refine ⟨treeMaximumEdge T, ?_⟩
      intro y hy
      rcases hy with ⟨H, rfl⟩
      exact treeUpper T H
    have hle_t : sInf (Set.range (treeProbeMaximum T)) ≤ t :=
      csInf_le hbdd hmem
    linarith
  exact le_antisymm hle hlower

theorem treeVariation_isolated (T : treeModel)
    (h : ∀ v : T.TypeLabel, IsEmpty (T.Child v)) :
    sInf (Set.range (treeProbeMaximum T)) = 0 := by
  rw [treeVariation]
  dsimp [treeMaximumEdge]
  have hzero : ∀ v : T.TypeLabel, (typeRootedTree T v).resolventEdge = 0 := by
    intro v
    let H : treeHilbertModel := typeRootedTree T v
    have hH : sSup (spectrum ℝ H.treeAdjacency) = 0 :=
      treeHilbertModel.treeUpperEdge_isolated_root H (h v)
    change H.resolventEdge = 0
    change sSup (spectrum ℝ H.treeAdjacency) = 0
    exact hH
  have hrange :
      Set.range (fun v : T.TypeLabel => (typeRootedTree T v).resolventEdge) = {0} := by
    ext x
    simp [hzero]
  rw [hrange]
  exact csSup_singleton (0 : ℝ)

private def isolatedVariationModel : treeModel where
  TypeLabel := Unit
  Child := fun _ => PEmpty
  target := fun _ e => PEmpty.elim e
  dim := fun _ => 1
  dim_pos := fun _ => Nat.zero_lt_succ 0
  edge := fun _ e => PEmpty.elim e

theorem treeVariation_isolated_witness :
    sInf (Set.range (treeProbeMaximum isolatedVariationModel)) = 0 :=
  treeVariation_isolated isolatedVariationModel fun _ => inferInstanceAs (IsEmpty PEmpty)

end AnisotropicBarriers
