# Reproducibility materials / 复现材料

The Python programs below use the standard library for finite exact-arithmetic checks. They are supplementary to the general mathematical arguments, not replacements for the proofs.

| Manuscript | Code |
|---|---|
| #60 Perfect-tensor Rényi multi-entropy | [certificate_ame.py](perfect-tensor-renyi-multientropy/code/certificate_ame.py) |
| #2 Annealed frequency reduction | [check_exact.py](annealed-frequency-reduction/code/check_exact.py) |
| #16 Detailed-balance frequency reduction | [check_exact.py](detailed-balance-frequency-reduction/code/check_exact.py) |
| #6 Chern–Simons four-cycle | [certificate_cycle.py](chern-simons-four-cycle/code/certificate_cycle.py) |
| #7 Chern–Simons order three | [certificate_ternary.py](chern-simons-order-three/code/certificate_ternary.py) |

Run the selected script with Python 3.10 or newer, e.g. `python3 certificate_ame.py` in its code directory.

## Calculations accompanying the research manuscripts

- [#315 Two-class clearing-system reward threshold](two-class-clearing-reward-threshold/REPRODUCTION.md)
- [#314 Repeated majority cross-validation](repeated-majority-cross-validation/REPRODUCTION.md)
- [#313 First capacity transition of the Cauchy channel](cauchy-channel-capacity-transition/REPRODUCTION.md)

## Supplementary calculations and data

These files document finite exact-arithmetic checks and numerical examples. The imbalance calculation and the classifier reference implementation use NumPy. Run companion scripts from their code directory.

| Manuscript | Programs | Recorded outputs |
|---|---|---|
| #2 [annealed frequency reduction](annealed-frequency-reduction/paper.en.md) | — | [exact_certificate.txt](annealed-frequency-reduction/results/exact_certificate.txt) |
| #5 [cactus replica rationality](cactus-replica-rationality/paper.zh.md) | — | [exact_certificate.txt](cactus-replica-rationality/results/exact_certificate.txt) |
| #6 [chern simons four cycle](chern-simons-four-cycle/paper.zh.md) | — | [exact_certificate.txt](chern-simons-four-cycle/results/exact_certificate.txt) |
| #7 [chern simons order three](chern-simons-order-three/paper.zh.md) | — | [exact_certificate.txt](chern-simons-order-three/results/exact_certificate.txt) |
| #8 [chordal bipartite edge open packing](chordal-bipartite-edge-open-packing/paper.zh.md) | — | [exact_certificate.txt](chordal-bipartite-edge-open-packing/results/exact_certificate.txt) |
| #9 [chordal unique vertex cover preassignment](chordal-unique-vertex-cover-preassignment/paper.zh.md) | — | [exact_certificate.txt](chordal-unique-vertex-cover-preassignment/results/exact_certificate.txt), [interval_certificate.txt](chordal-unique-vertex-cover-preassignment/results/interval_certificate.txt) |
| #10 [class domination coloring cluster deletion](class-domination-coloring-cluster-deletion/paper.zh.md) | — | [exact_certificate.txt](class-domination-coloring-cluster-deletion/results/exact_certificate.txt) |
| #11 [class domination coloring treewidth](class-domination-coloring-treewidth/paper.zh.md) | — | [compressed_certificate.txt](class-domination-coloring-treewidth/results/compressed_certificate.txt), [exact_certificate.txt](class-domination-coloring-treewidth/results/exact_certificate.txt) |
| #12 [classifier accuracy augmented gof](classifier-accuracy-augmented-gof/paper.en.md) | — | [exact_certificate.txt](classifier-accuracy-augmented-gof/results/exact_certificate.txt) |
| #14 [complete bipartite tar rigidity](complete-bipartite-tar-rigidity/paper.zh.md) | — | [exact_certificate.txt](complete-bipartite-tar-rigidity/results/exact_certificate.txt) |
| #15 [composite sequential test induction](composite-sequential-test-induction/paper.en.md) | — | [exact_certificate.txt](composite-sequential-test-induction/results/exact_certificate.txt) |
| #16 [detailed balance frequency reduction](detailed-balance-frequency-reduction/paper.en.md) | — | [exact_certificate.txt](detailed-balance-frequency-reduction/results/exact_certificate.txt) |
| #17 [directed cycle two season witness](directed-cycle-two-season-witness/paper.en.md) | — | [exact_certificate.txt](directed-cycle-two-season-witness/results/exact_certificate.txt) |
| #50 [nonhermitian skin imbalance](nonhermitian-skin-imbalance/paper.zh.md) | [certificate.py](nonhermitian-skin-imbalance/code/certificate.py), [verify_imbalance.py](nonhermitian-skin-imbalance/code/verify_imbalance.py) | [exact_certificate.txt](nonhermitian-skin-imbalance/results/exact_certificate.txt), [numerical_check.csv](nonhermitian-skin-imbalance/results/numerical_check.csv) |
| #57 [online conformal parabolic evaluation](online-conformal-parabolic-evaluation/paper.zh.md) | [check_truncation.py](online-conformal-parabolic-evaluation/code/check_truncation.py) | [exact_certificate.txt](online-conformal-parabolic-evaluation/results/exact_certificate.txt) |
| #271 [original alphabet hard classifier](original-alphabet-hard-classifier/paper.en.md) | [check_protocol.py](original-alphabet-hard-classifier/code/check_protocol.py), [hard_classifier.py](original-alphabet-hard-classifier/code/hard_classifier.py), [verify_exact.py](original-alphabet-hard-classifier/code/verify_exact.py) | [exact_certificate.json](original-alphabet-hard-classifier/results/exact_certificate.json), [protocol_examples.txt](original-alphabet-hard-classifier/results/protocol_examples.txt) |
| #60 [perfect tensor renyi multientropy](perfect-tensor-renyi-multientropy/paper.zh.md) | — | [exact_certificate.txt](perfect-tensor-renyi-multientropy/results/exact_certificate.txt) |
| #284 [risk transfer and finite horizon](risk-transfer-and-finite-horizon/paper.en.md) | [independent_identity_check.py](risk-transfer-and-finite-horizon/code/independent_identity_check.py) | — |

## Complete formal proof packages

- [#405 Matrix discrepancy on two-dimensional subspaces and sharp variance-profile bounds](kadison-singer-sharp-constant/formalization/) — Complete Lean coverage of the manuscript, with a pinned build and full declaration axiom checks.

- [#13 clique-dually-conformal-induced-extension](clique-dually-conformal-induced-extension/formalization/) — The archived release records full coverage of the induced CDC extension theorem, maximal cliques, minimal transversals, dual clique characterization, and exact vertex count. Its 127 module declarations were reported to depend only on propext, Classical.choice and Quot.sound.
- [#139 deletion-intersection-counterexample](deletion-intersection-counterexample/formalization/) — The archived release records formal verification of both fixed-length deletion-ball counterexamples (length 13 and 15), including the deletion-ball definition, exact finite witnesses, and the contradiction to the proposed formula. This does not automatically cover later generalizations.
- [#104 ququart-swapping-fixed-resource-range](ququart-swapping-fixed-resource-range/formalization/) — The archived release records coverage of the explicit four-level Bell swapping protocol, normalized complex inputs, attainable interval, both endpoints, and all intermediate values for real resource parameters in [0,3].

- [#65 schmidt-reference-renyi-half-counterexample](schmidt-reference-renyi-half-counterexample/formalization/) — The archived formal proof covers normalized complex-state counterexamples, actual Pauli expectations, local unitary permutation, exact entropy decrease, and openness of the counterexample family.
- [#149 bell-chain-sharp-parity](bell-chain-sharp-parity/formalization/) — The archived release records complete coverage of the sharp parity coefficient and equality conditions for the specified cyclic Bell swapping chains.
- [#35 johnson-triangle-chain-parity](johnson-triangle-chain-parity/formalization/) — The archived release records exact parity classification of closed triangle chains and optimal representation rank; scope is limited to the archived formal theorems.

- [#176 triangular-windmill-proper-hat](triangular-windmill-proper-hat/formalization/) — Exact 5/6/7 classification for all positive numbers of triangular windmill blades, including unrestricted strategy upper bounds, explicit separation tables, decoding, monotonicity, and the final classification. The archived release reports a full local kernel and independent scope audit; a new public build has not been run.

- [#177 two-agent-sd-ef1-market](two-agent-sd-ef1-market/formalization/) — Two-agent subjective stochastic-dominance EF1 with a common market EF1, adjacent pairing, greedy exchanges, shortest complementary paths, padding removal, market choice, complexity bounds, and the six-good example. The archived release records full manuscript coverage and a successful prior CI replay.

- [#111 pauli-mub-phase-rigidity](pauli-mub-phase-rigidity/formalization/) — Odd-qubit Pauli MUB obstruction for odd n ≥ 5, fourth-root phase rigidity for equimodular even-qubit candidates, and a two-qubit witness. The even-qubit nonexistence question is not resolved. The archived release records complete coverage for this scope.
- [#114 three-qubit-pauli-mub-obstruction](three-qubit-pauli-mub-obstruction/formalization/) — Three-qubit tensor-Pauli orbit obstruction, with arbitrary normalized complex states, full orbit partitions and per-label unit-modulus phases. The archived release records complete coverage for this scope.

- [#37 lexicographic-swap-rounding-counterexample](lexicographic-swap-rounding-counterexample/formalization/) — The fixed lexicographic swap-rounding counterexample for all positive real parameters, including the uniform-matroid model, actual rounding definitions, and the parametric failure of one-negative association. The archived release reports complete coverage of the original manuscript.

- [#101 glauber-annealing-activity-counterexample](glauber-annealing-activity-counterexample/formalization/) — Ten-state counterexample to Glauber annealing activity, including finite regular Gibbs/Glauber models, bias identities and first-step bounds, total-variation estimates, three-temperature limits for regular bridge graphs, distinct-energy perturbations, and finite-parameter stability. The archived release records full coverage for this manuscript.

- [#96 glauber-activity-counterexample](glauber-activity-counterexample/formalization/) — The eight-state cubic Glauber activity counterexample, explicit graph families for each degree in the stated range, energies, cooling schedule, parameter interval, limits and first-step bound. The archived release records full coverage of the original mathematical manuscript. Its dependency has been relocated to a public commit containing the identical prerequisite source; a new compilation is still required.

- [#90 lueders-coarse-graining-tv](lueders-coarse-graining-tv/formalization/) — The coarse-graining counterexample for Lüders measurement order total-variation scores on complex qubit density matrices, including square-root uniqueness, exact normalized probabilities, complex trace semantics, and the exact optima 1/30 and 9/250. The archived release records full coverage of this mathematical manuscript.

- [#160 two-box-pure-search-conjecture21](two-box-pure-search-conjecture21/formalization/) — The optimal deterministic and mixed two-location search strategies of Conjecture 21, with geometric first-success expectation, conditional continuation cost, first-deviation bounds, almost-optimal prefixes, finite witnesses and asymptotics. The archived release records full mathematical manuscript coverage.

- [#94 variety-jump-subcubic-potential](variety-jump-subcubic-potential/formalization/) — Two-vacancy variety jump games on finite simple undirected subcubic graphs, including strict potential descent, labelled moves, reachable equilibrium, linear improvement-path bounds and a nonvacuity witness. The archived release records complete coverage of this stated subcubic result; general graphs are outside its scope.

- [#158 reciprocal-reward-counterexamples](reciprocal-reward-counterexamples/formalization/) — Reciprocal-reward search counterexamples and sharp graph guarantee, including four-vertex examples, continuous reward perturbations, graph and hypergraph families, fractional matchings, odd-cycle supports and the sharp 5/6 bound. The archived release records complete coverage of the original mathematical manuscript.

- [#118 independent-e-merging-beyond-martingales](independent-e-merging-beyond-martingales/formalization/) — Independent e-value merging beyond reordered martingales, including randomized input models, all-domain and three-point optimal capital, exact product capital for finite adaptive interleavings, and smooth strictly monotone separation. The archived release records complete coverage of the original mathematical manuscript.

- [#116 finite-n-prediction-scheduling](finite-n-prediction-scheduling/formalization/) — The exact optimal frontier for finite-job prediction scheduling, including the scheduling model, dimension and snapshot arguments, explicit frontier construction, guarantees, examples and rational complexity bounds. The archived release records full coverage of the frozen mathematical manuscript.

- [#140 efx-binary-partition-nullity](efx-binary-partition-nullity/formalization/) — Worst approximate EFX factor for two-class partition-matroid nullity chores, including the rank/nullity cost model, matching and allocation criteria, exact factor and capacity algorithms, finite and asymptotic probability bounds, and the 18-agent 53-chore instance. The archived release records complete coverage of the original mathematical manuscript.

The entries described as archived preserve their original Lean sources and dependencies. Their verification records refer to the original releases.

## Auxiliary Lean source

- [#137 Rényi product order phase](renyi-product-order-phase/formalization/) — 139 source files, including the asymptotic regime development; final matching-source full verification is not asserted.

- [#16 Detailed-balance frequency reduction](detailed-balance-frequency-reduction/formalization/): two auxiliary real-analysis lemmas, not a formalization of the entire paper.
- [#6 Chern–Simons four-cycle](chern-simons-four-cycle/formalization/): algebraic consequences of the partition-count formulas, not a formalization of the complete replica-matrix argument.

Each Lean directory contains a toolchain and a pinned mathlib dependency. Run `lake build` from the corresponding directory. No new execution or Lean compilation result is asserted by this page.

以上程序为有限精确算术校验；完整证明包与辅助引理包的数学范围见各项说明。迁移不代表在本仓库重新编译或重新完成公理核验。

## Partial formal proof packages

- [#161 Three-task pinwheel scheduling](finite-pinwheel-three-task/formalization/README.md) — Rank formula for positive integers excluding multiples of 3 and the three deadline inequalities for the (2, 3, c) family.

## Supplementary material by project

Each row links to a manuscript and the available programs, recorded results, or figures. Program dependencies vary by project. Archived numerical outputs and finite calculations illustrate or check specific claims. The manuscripts state the scope of the proofs.

| Research project | Programs | Data and results | Figures |
|---|---|---|---|
| #125 [adaptive erasure feedback law](adaptive-erasure-feedback-law/paper.en.md) | — | [results](adaptive-erasure-feedback-law/results/) | — |
| #1 [adaptive exponential kernel confidence](adaptive-exponential-kernel-confidence/paper.en.md) | — | [results](adaptive-exponential-kernel-confidence/results/) | — |
| #224 [all clique saturation](all-clique-saturation/paper.en.md) | [code](all-clique-saturation/code/) | [results](all-clique-saturation/results/) | — |
| #3 [approximate dp epower exponent](approximate-dp-epower-exponent/paper.en.md) | — | [results](approximate-dp-epower-exponent/results/) | — |
| #133 [approximate ldp blackwell structure](approximate-ldp-blackwell-structure/paper.en.md) | [code](approximate-ldp-blackwell-structure/code/) | [results](approximate-ldp-blackwell-structure/results/) | — |
| #149 [bell chain sharp parity](bell-chain-sharp-parity/paper.en.md) | [code](bell-chain-sharp-parity/code/) | [results](bell-chain-sharp-parity/results/) | — |
| #115 [binary markov gray dispersion](binary-markov-gray-dispersion/paper.en.md) | [code](binary-markov-gray-dispersion/code/) | [results](binary-markov-gray-dispersion/results/) | — |
| #138 [binary renyi order monotonicity](binary-renyi-order-monotonicity/paper.en.md) | [code](binary-renyi-order-monotonicity/code/) | [results](binary-renyi-order-monotonicity/results/) | [figures](binary-renyi-order-monotonicity/figures/) |
| #181 [binomial sign margin minimax](binomial-sign-margin-minimax/paper.zh.md) | [code](binomial-sign-margin-minimax/code/) | [results](binomial-sign-margin-minimax/results/) | — |
| #151 [boundary resetting global optimality](boundary-resetting-global-optimality/paper.en.md) | [code](boundary-resetting-global-optimality/code/) | [results](boundary-resetting-global-optimality/results/) | [figures](boundary-resetting-global-optimality/figures/) |
| #105 [bounded hop independent set approximation](bounded-hop-independent-set-approximation/paper.en.md) | [code](bounded-hop-independent-set-approximation/code/) | [results](bounded-hop-independent-set-approximation/results/) | — |
| #152 [cartesian algebraic squares](cartesian-algebraic-squares/paper.en.md) | [code](cartesian-algebraic-squares/code/) | [results](cartesian-algebraic-squares/results/) | [figures](cartesian-algebraic-squares/figures/) |
| #230 [certified symmetric corridor](certified-symmetric-corridor/paper.zh.md) | [code](certified-symmetric-corridor/code/) | [results](certified-symmetric-corridor/results/) | — |
| #123 [chained index uniform direct product](chained-index-uniform-direct-product/paper.en.md) | [code](chained-index-uniform-direct-product/code/) | [results](chained-index-uniform-direct-product/results/) | — |
| #8 [chordal bipartite edge open packing](chordal-bipartite-edge-open-packing/paper.zh.md) | [code](chordal-bipartite-edge-open-packing/code/) | — | — |
| #9 [chordal unique vertex cover preassignment](chordal-unique-vertex-cover-preassignment/paper.zh.md) | [code](chordal-unique-vertex-cover-preassignment/code/) | — | — |
| #182 [ci score quadratic rigidity](ci-score-quadratic-rigidity/paper.zh.md) | [code](ci-score-quadratic-rigidity/code/) | [results](ci-score-quadratic-rigidity/results/) | — |
| #10 [class domination coloring cluster deletion](class-domination-coloring-cluster-deletion/paper.zh.md) | [code](class-domination-coloring-cluster-deletion/code/) | — | — |
| #11 [class domination coloring treewidth](class-domination-coloring-treewidth/paper.zh.md) | [code](class-domination-coloring-treewidth/code/) | — | — |
| #12 [classifier accuracy augmented gof](classifier-accuracy-augmented-gof/paper.en.md) | [code](classifier-accuracy-augmented-gof/code/) | — | — |
| #13 [clique dually conformal induced extension](clique-dually-conformal-induced-extension/paper.en.md) | [code](clique-dually-conformal-induced-extension/code/) | [results](clique-dually-conformal-induced-extension/results/) | — |
| #183 [collapsing bandit global indexability](collapsing-bandit-global-indexability/paper.en.md) | [code](collapsing-bandit-global-indexability/code/) | [results](collapsing-bandit-global-indexability/results/) | — |
| #134 [common law lqr affine boundary](common-law-lqr-affine-boundary/paper.en.md) | [code](common-law-lqr-affine-boundary/code/) | [results](common-law-lqr-affine-boundary/results/) | — |
| #231 [commuting effect threshold](commuting-effect-threshold/paper.en.md) | [code](commuting-effect-threshold/code/) | [results](commuting-effect-threshold/results/) | — |
| #15 [composite sequential test induction](composite-sequential-test-induction/paper.en.md) | [code](composite-sequential-test-induction/code/) | — | — |
| #235 [conditional information power boundaries](conditional-information-power-boundaries/paper.en.md) | — | [results](conditional-information-power-boundaries/results/) | — |
| #124 [conjugate resetting global optimality](conjugate-resetting-global-optimality/paper.en.md) | [code](conjugate-resetting-global-optimality/code/) | [results](conjugate-resetting-global-optimality/results/) | [figures](conjugate-resetting-global-optimality/figures/) |
| #236 [continuous high risk prefactor](continuous-high-risk-prefactor/paper.en.md) | [code](continuous-high-risk-prefactor/code/) | [results](continuous-high-risk-prefactor/results/) | — |
| #184 [convex scenario compression transfer](convex-scenario-compression-transfer/paper.en.md) | [code](convex-scenario-compression-transfer/code/) | [results](convex-scenario-compression-transfer/results/) | — |
| #95 [cvar one max exact optimality](cvar-one-max-exact-optimality/paper.en.md) | [code](cvar-one-max-exact-optimality/code/) | [results](cvar-one-max-exact-optimality/results/) | [figures](cvar-one-max-exact-optimality/figures/) |
| #126 [dca sharp finite horizon](dca-sharp-finite-horizon/paper.en.md) | [code](dca-sharp-finite-horizon/code/) | [results](dca-sharp-finite-horizon/results/) | — |
| #185 [delayed newton cooling optimal preparation](delayed-newton-cooling-optimal-preparation/paper.en.md) | [code](delayed-newton-cooling-optimal-preparation/code/) | [results](delayed-newton-cooling-optimal-preparation/results/) | [figures](delayed-newton-cooling-optimal-preparation/figures/) |
| #139 [deletion intersection counterexample](deletion-intersection-counterexample/paper.en.md) | [code](deletion-intersection-counterexample/code/) | [results](deletion-intersection-counterexample/results/) | — |
| #17 [directed cycle two season witness](directed-cycle-two-season-witness/paper.en.md) | [code](directed-cycle-two-season-witness/code/) | — | — |
| #18 [domination packing split rectangle](domination-packing-split-rectangle/paper.zh.md) | [code](domination-packing-split-rectangle/code/) | [results](domination-packing-split-rectangle/results/) | — |
| #140 [efx binary partition nullity](efx-binary-partition-nullity/paper.en.md) | [code](efx-binary-partition-nullity/code/) | [results](efx-binary-partition-nullity/results/) | — |
| #169 [efx four agents eight goods](efx-four-agents-eight-goods/paper.zh.md) | [reproduction](efx-four-agents-eight-goods/reproduction/) | — | — |
| #141 [efx matroid rank chores](efx-matroid-rank-chores/paper.en.md) | [code](efx-matroid-rank-chores/code/) | — | — |
| #127 [euclidean median all p sharp](euclidean-median-all-p-sharp/paper.en.md) | [code](euclidean-median-all-p-sharp/code/) | [results](euclidean-median-all-p-sharp/results/) | — |
| #19 [even cycle replica branch separation](even-cycle-replica-branch-separation/paper.zh.md) | [code](even-cycle-replica-branch-separation/code/) | [results](even-cycle-replica-branch-separation/results/) | — |
| #241 [exact convex profile capital](exact-convex-profile-capital/paper.en.md) | [code](exact-convex-profile-capital/code/) | [results](exact-convex-profile-capital/results/) | — |
| #20 [exchangeable arithmetic merging improvement](exchangeable-arithmetic-merging-improvement/paper.zh.md) | [code](exchangeable-arithmetic-merging-improvement/code/) | [results](exchangeable-arithmetic-merging-improvement/results/) | — |
| #21 [faster edge open packing](faster-edge-open-packing/paper.zh.md) | [code](faster-edge-open-packing/code/) | [results](faster-edge-open-packing/results/) | — |
| #22 [faster isometric paths chain](faster-isometric-paths-chain/paper.zh.md) | [code](faster-isometric-paths-chain/code/) | [results](faster-isometric-paths-chain/results/) | — |
| #23 [faster isometric paths cographs](faster-isometric-paths-cographs/paper.zh.md) | [code](faster-isometric-paths-cographs/code/) | [results](faster-isometric-paths-cographs/results/) | — |
| #116 [finite n prediction scheduling](finite-n-prediction-scheduling/paper.en.md) | [code](finite-n-prediction-scheduling/code/) | [results](finite-n-prediction-scheduling/results/) | — |
| #24 [first passage kernel inverse realization](first-passage-kernel-inverse-realization/paper.zh.md) | [code](first-passage-kernel-inverse-realization/code/) | [results](first-passage-kernel-inverse-realization/results/) | — |
| #85 [fixed agent cumulative envy](fixed-agent-cumulative-envy/paper.en.md) | [code](fixed-agent-cumulative-envy/code/) | [results](fixed-agent-cumulative-envy/results/) | [figures](fixed-agent-cumulative-envy/figures/) |
| #25 [fixed angle mbqc unitary design](fixed-angle-mbqc-unitary-design/paper.zh.md) | [code](fixed-angle-mbqc-unitary-design/code/) | [results](fixed-angle-mbqc-unitary-design/results/) | — |
| #26 [floquet many frequency optima](floquet-many-frequency-optima/paper.en.md) | [code](floquet-many-frequency-optima/code/) | [results](floquet-many-frequency-optima/results/) | — |
| #117 [four qubit fredkin exact entangling power](four-qubit-fredkin-exact-entangling-power/paper.en.md) | [code](four-qubit-fredkin-exact-entangling-power/code/) | — | — |
| #186 [fractional advice paw transfer](fractional-advice-paw-transfer/paper.en.md) | [code](fractional-advice-paw-transfer/code/) | — | — |
| #27 [full cover unidomination chordal](full-cover-unidomination-chordal/paper.zh.md) | [code](full-cover-unidomination-chordal/code/) | [results](full-cover-unidomination-chordal/results/) | — |
| #251 [full domain capital tensorization](full-domain-capital-tensorization/paper.en.md) | [code](full-domain-capital-tensorization/code/) | [results](full-domain-capital-tensorization/results/) | — |
| #28 [gaffke bivariate interval inversion](gaffke-bivariate-interval-inversion/paper.en.md) | [code](gaffke-bivariate-interval-inversion/code/) | [results](gaffke-bivariate-interval-inversion/results/) | — |
| #29 [gaffke delta sharp bound](gaffke-delta-sharp-bound/paper.en.md) | [code](gaffke-delta-sharp-bound/code/) | [results](gaffke-delta-sharp-bound/results/) | — |
| #30 [gaffke ordered iid interval](gaffke-ordered-iid-interval/paper.en.md) | [code](gaffke-ordered-iid-interval/code/) | [results](gaffke-ordered-iid-interval/results/) | — |
| #31 [gamma calibration unknown dispersion](gamma-calibration-unknown-dispersion/paper.zh.md) | [code](gamma-calibration-unknown-dispersion/code/) | [results](gamma-calibration-unknown-dispersion/results/) | — |
| #86 [gaussian frequency gradient variance](gaussian-frequency-gradient-variance/paper.zh.md) | [code](gaussian-frequency-gradient-variance/code/) | [results](gaussian-frequency-gradient-variance/results/) | — |
| #109 [gaussian product privacy floor](gaussian-product-privacy-floor/paper.en.md) | [code](gaussian-product-privacy-floor/code/) | [results](gaussian-product-privacy-floor/results/) | [figures](gaussian-product-privacy-floor/figures/) |
| #110 [gaussian product sharp zcdp](gaussian-product-sharp-zcdp/paper.en.md) | [code](gaussian-product-sharp-zcdp/code/) | [results](gaussian-product-sharp-zcdp/results/) | — |
| #32 [gaussian simes high level trivariate](gaussian-simes-high-level-trivariate/paper.en.md) | [code](gaussian-simes-high-level-trivariate/code/) | [results](gaussian-simes-high-level-trivariate/results/) | — |
| #33 [ghz pauli readout depth](ghz-pauli-readout-depth/paper.zh.md) | [code](ghz-pauli-readout-depth/code/) | [results](ghz-pauli-readout-depth/results/) | — |
| #96 [glauber activity counterexample](glauber-activity-counterexample/paper.en.md) | [code](glauber-activity-counterexample/code/) | [results](glauber-activity-counterexample/results/) | — |
| #101 [glauber annealing activity counterexample](glauber-annealing-activity-counterexample/paper.en.md) | [code](glauber-annealing-activity-counterexample/code/) | [results](glauber-annealing-activity-counterexample/results/) | [figures](glauber-annealing-activity-counterexample/figures/) |
| #142 [graph burning long path forests](graph-burning-long-path-forests/paper.en.md) | [code](graph-burning-long-path-forests/code/) | [results](graph-burning-long-path-forests/results/) | — |
| #155 [high temperature gibbs weak noise](high-temperature-gibbs-weak-noise/paper.zh.md) | [code](high-temperature-gibbs-weak-noise/code/) | — | — |
| #118 [independent e merging beyond martingales](independent-e-merging-beyond-martingales/paper.en.md) | [code](independent-e-merging-beyond-martingales/code/) | [results](independent-e-merging-beyond-martingales/results/) | — |
| #143 [independent winners bias extremizers](independent-winners-bias-extremizers/paper.en.md) | [code](independent-winners-bias-extremizers/code/) | [results](independent-winners-bias-extremizers/results/) | — |
| #34 [isometric path cover split](isometric-path-cover-split/paper.zh.md) | [code](isometric-path-cover-split/code/) | [results](isometric-path-cover-split/results/) | — |
| #35 [johnson triangle chain parity](johnson-triangle-chain-parity/paper.zh.md) | [code](johnson-triangle-chain-parity/code/) | [results](johnson-triangle-chain-parity/results/) | — |
| #102 [krr exact zcdp](krr-exact-zcdp/paper.en.md) | [code](krr-exact-zcdp/code/) | [results](krr-exact-zcdp/results/) | [figures](krr-exact-zcdp/figures/) |
| #36 [leave one out mean strong duality](leave-one-out-mean-strong-duality/paper.en.md) | [code](leave-one-out-mean-strong-duality/code/) | [results](leave-one-out-mean-strong-duality/results/) | — |
| #37 [lexicographic swap rounding counterexample](lexicographic-swap-rounding-counterexample/paper.en.md) | [code](lexicographic-swap-rounding-counterexample/code/) | [results](lexicographic-swap-rounding-counterexample/results/) | — |
| #38 [loo continuous dual closure gap](loo-continuous-dual-closure-gap/paper.en.md) | [code](loo-continuous-dual-closure-gap/code/) | [results](loo-continuous-dual-closure-gap/results/) | — |
| #39 [loo countable measurable duality](loo-countable-measurable-duality/paper.en.md) | [code](loo-countable-measurable-duality/code/) | [results](loo-countable-measurable-duality/results/) | — |
| #90 [lueders coarse graining tv](lueders-coarse-graining-tv/paper.en.md) | [code](lueders-coarse-graining-tv/code/) | [results](lueders-coarse-graining-tv/results/) | — |
| #40 [maximum total transitivity split](maximum-total-transitivity-split/paper.zh.md) | [code](maximum-total-transitivity-split/code/) | [results](maximum-total-transitivity-split/results/) | — |
| #41 [mbqc nine measurement five design](mbqc-nine-measurement-five-design/paper.zh.md) | [code](mbqc-nine-measurement-five-design/code/) | [results](mbqc-nine-measurement-five-design/results/) | — |
| #261 [minimizer rigidity stability](minimizer-rigidity-stability/paper.en.md) | [code](minimizer-rigidity-stability/code/) | [results](minimizer-rigidity-stability/results/) | — |
| #42 [minimum fill in chordal bipartite](minimum-fill-in-chordal-bipartite/paper.zh.md) | [code](minimum-fill-in-chordal-bipartite/code/) | [results](minimum-fill-in-chordal-bipartite/results/) | — |
| #43 [minimum fill in perfect elimination bipartite](minimum-fill-in-perfect-elimination-bipartite/paper.zh.md) | [code](minimum-fill-in-perfect-elimination-bipartite/code/) | [results](minimum-fill-in-perfect-elimination-bipartite/results/) | — |
| #44 [minimum maximal acyclic matching chordal](minimum-maximal-acyclic-matching-chordal/paper.zh.md) | [code](minimum-maximal-acyclic-matching-chordal/code/) | [results](minimum-maximal-acyclic-matching-chordal/results/) | — |
| #45 [minimum maximal acyclic matching chordal bipartite](minimum-maximal-acyclic-matching-chordal-bipartite/paper.zh.md) | [code](minimum-maximal-acyclic-matching-chordal-bipartite/code/) | [results](minimum-maximal-acyclic-matching-chordal-bipartite/results/) | — |
| #192 [modular magnetization magic](modular-magnetization-magic/paper.en.md) | [code](modular-magnetization-magic/code/) | [results](modular-magnetization-magic/results/) | [figures](modular-magnetization-magic/figures/) |
| #46 [moment conformal misspecification](moment-conformal-misspecification/paper.zh.md) | [code](moment-conformal-misspecification/code/) | [results](moment-conformal-misspecification/results/) | — |
| #47 [near linear edge open packing](near-linear-edge-open-packing/paper.zh.md) | [code](near-linear-edge-open-packing/code/) | [results](near-linear-edge-open-packing/results/) | — |
| #150 [noiseless codes few binary measurements](noiseless-codes-few-binary-measurements/paper.en.md) | [code](noiseless-codes-few-binary-measurements/code/) | [results](noiseless-codes-few-binary-measurements/results/) | — |
| #48 [noisy qubit design parity](noisy-qubit-design-parity/paper.zh.md) | [code](noisy-qubit-design-parity/code/) | [results](noisy-qubit-design-parity/results/) | — |
| #91 [noisy smooth online sharp limit](noisy-smooth-online-sharp-limit/paper.en.md) | [code](noisy-smooth-online-sharp-limit/code/) | [results](noisy-smooth-online-sharp-limit/results/) | — |
| #49 [non overlapping unidomination threshold](non-overlapping-unidomination-threshold/paper.zh.md) | [code](non-overlapping-unidomination-threshold/code/) | [results](non-overlapping-unidomination-threshold/results/) | — |
| #131 [nonadaptive bernoulli moment characterization](nonadaptive-bernoulli-moment-characterization/paper.en.md) | [code](nonadaptive-bernoulli-moment-characterization/code/) | [results](nonadaptive-bernoulli-moment-characterization/results/) | — |
| #264 [noncommuting pell aliases](noncommuting-pell-aliases/paper.en.md) | [code](noncommuting-pell-aliases/code/) | [results](noncommuting-pell-aliases/results/) | — |
| #200 [odd cycle exact complexity](pauli-lindblad-pec-parity/continuations/odd-cycle-exact-complexity/paper.en.md) | — | [results](pauli-lindblad-pec-parity/continuations/odd-cycle-exact-complexity/results/) | — |
| #51 [odd qudit replica phase reflection](odd-qudit-replica-phase-reflection/paper.zh.md) | [code](odd-qudit-replica-phase-reflection/code/) | [results](odd-qudit-replica-phase-reflection/results/) | — |
| #52 [online conformal critical known oracle](online-conformal-critical-known-oracle/paper.zh.md) | [code](online-conformal-critical-known-oracle/code/) | [results](online-conformal-critical-known-oracle/results/) | — |
| #53 [online conformal critical variational limit](online-conformal-critical-variational-limit/paper.zh.md) | — | [results](online-conformal-critical-variational-limit/results/) | — |
| #54 [online conformal fixed corridor](online-conformal-fixed-corridor/paper.zh.md) | [code](online-conformal-fixed-corridor/code/) | [results](online-conformal-fixed-corridor/results/) | — |
| #55 [online conformal minimax dp](online-conformal-minimax-dp/paper.zh.md) | [code](online-conformal-minimax-dp/code/) | [results](online-conformal-minimax-dp/results/) | — |
| #58 [online conformal sharp constant](online-conformal-sharp-constant/paper.en.md) | [code](online-conformal-sharp-constant/code/) | [results](online-conformal-sharp-constant/results/) | — |
| #59 [online conformal wide corridor asymptotic](online-conformal-wide-corridor-asymptotic/paper.zh.md) | [code](online-conformal-wide-corridor-asymptotic/code/) | [results](online-conformal-wide-corridor-asymptotic/results/) | — |
| #153 [optimal resetting asymmetric](optimal-resetting-asymmetric/paper.en.md) | [code](optimal-resetting-asymmetric/code/) | — | — |
| #154 [optimal resetting logconcave](optimal-resetting-logconcave/paper.en.md) | [code](optimal-resetting-logconcave/code/) | [results](optimal-resetting-logconcave/results/) | — |
| #268 [order seven sharp erasure](order-seven-sharp-erasure/paper.en.md) | [code](order-seven-sharp-erasure/code/) | [results](order-seven-sharp-erasure/results/) | — |
| #269 [order six sharp erasure](order-six-sharp-erasure/paper.en.md) | [code](order-six-sharp-erasure/code/) | [results](order-six-sharp-erasure/results/) | — |
| #144 [ordinal causal benefit sharp bounds](ordinal-causal-benefit-sharp-bounds/paper.en.md) | [code](ordinal-causal-benefit-sharp-bounds/code/) | [results](ordinal-causal-benefit-sharp-bounds/results/) | — |
| #270 [ordinal only frontier](ordinal-only-frontier/paper.en.md) | — | [results](ordinal-only-frontier/results/) | — |
| #92 [ordinary ef1 three agent counterexample](ordinary-ef1-three-agent-counterexample/paper.en.md) | [code](ordinary-ef1-three-agent-counterexample/code/) | [results](ordinary-ef1-three-agent-counterexample/results/) | — |
| #97 [pairwise independent online crs sharp](pairwise-independent-online-crs-sharp/paper.en.md) | [code](pairwise-independent-online-crs-sharp/code/) | [results](pairwise-independent-online-crs-sharp/results/) | — |
| #200 [pauli lindblad pec parity](pauli-lindblad-pec-parity/paper.en.md) | [code](pauli-lindblad-pec-parity/code/) | [results](pauli-lindblad-pec-parity/results/) | [figures](pauli-lindblad-pec-parity/figures/) |
| #111 [pauli mub phase rigidity](pauli-mub-phase-rigidity/paper.en.md) | [code](pauli-mub-phase-rigidity/code/) | [results](pauli-mub-phase-rigidity/results/) | — |
| #274 [position matching cut width one](position-matching-cut-width-one/paper.zh.md) | [code](position-matching-cut-width-one/code/) | — | — |
| #61 [posthoc closed stake admissibility](posthoc-closed-stake-admissibility/paper.en.md) | [code](posthoc-closed-stake-admissibility/code/) | [results](posthoc-closed-stake-admissibility/results/) | — |
| #62 [posthoc finite stake admissibility](posthoc-finite-stake-admissibility/paper.en.md) | [code](posthoc-finite-stake-admissibility/code/) | [results](posthoc-finite-stake-admissibility/results/) | — |
| #63 [posthoc randomized admissibility](posthoc-randomized-admissibility/paper.en.md) | [code](posthoc-randomized-admissibility/code/) | [results](posthoc-randomized-admissibility/results/) | — |
| #145 [ppt squared toroidal mixing](ppt-squared-toroidal-mixing/paper.en.md) | [code](ppt-squared-toroidal-mixing/code/) | [results](ppt-squared-toroidal-mixing/results/) | — |
| #277 [precise mergers without symmetry](precise-mergers-without-symmetry/paper.en.md) | [code](precise-mergers-without-symmetry/code/) | [results](precise-mergers-without-symmetry/results/) | — |
| #132 [processing oracle two phase](processing-oracle-two-phase/paper.en.md) | [code](processing-oracle-two-phase/code/) | [results](processing-oracle-two-phase/results/) | — |
| #156 [prophet secretary stockout](prophet-secretary-stockout/paper.en.md) | [code](prophet-secretary-stockout/code/) | [results](prophet-secretary-stockout/results/) | [figures](prophet-secretary-stockout/figures/) |
| #157 [pspin curie weiss spinodal](pspin-curie-weiss-spinodal/paper.zh.md) | [code](pspin-curie-weiss-spinodal/code/) | [results](pspin-curie-weiss-spinodal/results/) | — |
| #106 [pure entanglement three measurement exclusion](pure-entanglement-three-measurement-exclusion/paper.en.md) | [code](pure-entanglement-three-measurement-exclusion/code/) | [results](pure-entanglement-three-measurement-exclusion/results/) | — |
| #98 [quantum battery separable initialization](quantum-battery-separable-initialization/paper.en.md) | [code](quantum-battery-separable-initialization/code/) | [results](quantum-battery-separable-initialization/results/) | [figures](quantum-battery-separable-initialization/figures/) |
| #103 [quantum renyi45 erasure bound](quantum-renyi45-erasure-bound/paper.en.md) | [code](quantum-renyi45-erasure-bound/code/) | [results](quantum-renyi45-erasure-bound/results/) | — |
| #107 [quantum transport polygon exactness](quantum-transport-polygon-exactness/paper.en.md) | [code](quantum-transport-polygon-exactness/code/) | [results](quantum-transport-polygon-exactness/results/) | — |
| #112 [qubit cooling arbitrary machine](qubit-cooling-arbitrary-machine/paper.zh.md) | [code](qubit-cooling-arbitrary-machine/code/) | [results](qubit-cooling-arbitrary-machine/results/) | — |
| #113 [qubit cooling bernstein certificate](qubit-cooling-bernstein-certificate/paper.en.md) | [code](qubit-cooling-bernstein-certificate/code/) | [results](qubit-cooling-bernstein-certificate/results/) | — |
| #112 [qubit cooling bounded degeneracy](qubit-cooling-arbitrary-machine/continuations/qubit-cooling-bounded-degeneracy/paper.en.md) | [code](qubit-cooling-arbitrary-machine/continuations/qubit-cooling-bounded-degeneracy/code/) | [results](qubit-cooling-arbitrary-machine/continuations/qubit-cooling-bounded-degeneracy/results/) | — |
| #104 [ququart swapping fixed resource range](ququart-swapping-fixed-resource-range/paper.zh.md) | [code](ququart-swapping-fixed-resource-range/code/) | [results](ququart-swapping-fixed-resource-range/results/) | — |
| #119 [qutrit ecqc sharp bound](qutrit-ecqc-sharp-bound/paper.en.md) | [code](qutrit-ecqc-sharp-bound/code/) | [results](qutrit-ecqc-sharp-bound/results/) | [figures](qutrit-ecqc-sharp-bound/figures/) |
| #280 [random occupancy threshold](random-occupancy-threshold/paper.en.md) | — | [results](random-occupancy-threshold/results/) | — |
| #281 [randomized weighted two job robustness](randomized-weighted-two-job-robustness/paper.en.md) | [code](randomized-weighted-two-job-robustness/code/) | [results](randomized-weighted-two-job-robustness/results/) | — |
| #130 [rank two permutation sharp constant](rank-two-permutation-sharp-constant/paper.en.md) | [code](rank-two-permutation-sharp-constant/code/) | [results](rank-two-permutation-sharp-constant/results/) | — |
| #282 [rank two scale classification](rank-two-scale-classification/paper.en.md) | — | [results](rank-two-scale-classification/results/) | — |
| #64 [rb all tensor contractivity](rb-all-tensor-contractivity/paper.zh.md) | [code](rb-all-tensor-contractivity/code/) | [results](rb-all-tensor-contractivity/results/) | — |
| #158 [reciprocal reward counterexamples](reciprocal-reward-counterexamples/paper.en.md) | [code](reciprocal-reward-counterexamples/code/) | [results](reciprocal-reward-counterexamples/results/) | [figures](reciprocal-reward-counterexamples/figures/) |
| #135 [record constrained prophet gap](record-constrained-prophet-gap/paper.en.md) | [code](record-constrained-prophet-gap/code/) | [results](record-constrained-prophet-gap/results/) | — |
| #87 [reflecting diffusion frequency classification](reflecting-diffusion-frequency-classification/paper.zh.md) | [code](reflecting-diffusion-frequency-classification/code/) | [results](reflecting-diffusion-frequency-classification/results/) | — |
| #137 [renyi product order phase](renyi-product-order-phase/paper.en.md) | [code](renyi-product-order-phase/code/) | [results](renyi-product-order-phase/results/) | — |
| #136 [renyi three channel frontier](renyi-three-channel-frontier/paper.en.md) | — | [results](renyi-three-channel-frontier/results/) | — |
| #146 [replicable conformal pilot ranks](replicable-conformal-pilot-ranks/paper.en.md) | [code](replicable-conformal-pilot-ranks/code/) | [results](replicable-conformal-pilot-ranks/results/) | — |
| #283 [reversible environment weak response](reversible-environment-weak-response/paper.en.md) | — | [results](reversible-environment-weak-response/results/) | — |
| #159 [risk sensitive ski rental](risk-sensitive-ski-rental/paper.en.md) | [code](risk-sensitive-ski-rental/code/) | [results](risk-sensitive-ski-rental/results/) | [figures](risk-sensitive-ski-rental/figures/) |
| #284 [risk transfer and finite horizon](risk-transfer-and-finite-horizon/paper.en.md) | [code](risk-transfer-and-finite-horizon/code/) | [results](risk-transfer-and-finite-horizon/results/) | [figures](risk-transfer-and-finite-horizon/figures/) |
| #203 [robust crt fixed channel exact design](robust-crt-fixed-channel-exact-design/paper.en.md) | [code](robust-crt-fixed-channel-exact-design/code/) | [results](robust-crt-fixed-channel-exact-design/results/) | — |
| #204 [robust secretary acceptance thinning](robust-secretary-acceptance-thinning/paper.zh.md) | [code](robust-secretary-acceptance-thinning/code/) | [results](robust-secretary-acceptance-thinning/results/) | — |
| #65 [schmidt reference renyi half counterexample](schmidt-reference-renyi-half-counterexample/paper.en.md) | [code](schmidt-reference-renyi-half-counterexample/code/) | [results](schmidt-reference-renyi-half-counterexample/results/) | — |
| #207 [selection audit information](selection-audit-information/paper.en.md) | [code](selection-audit-information/code/) | [results](selection-audit-information/results/) | [figures](selection-audit-information/figures/) |
| #93 [self deleting path derandomization](self-deleting-path-derandomization/paper.en.md) | [code](self-deleting-path-derandomization/code/) | [results](self-deleting-path-derandomization/results/) | — |
| #121 [sequential ldp autocovariance minimax](sequential-ldp-autocovariance-minimax/paper.en.md) | [code](sequential-ldp-autocovariance-minimax/code/) | [results](sequential-ldp-autocovariance-minimax/results/) | — |
| #147 [sequential target recalculation](sequential-target-recalculation/paper.en.md) | [code](sequential-target-recalculation/code/) | [results](sequential-target-recalculation/results/) | — |
| #288 [sharp minimal failures](sharp-minimal-failures/paper.en.md) | [code](sharp-minimal-failures/code/) | [results](sharp-minimal-failures/results/) | — |
| #88 [sharp nonmonotone correlation gap](sharp-nonmonotone-correlation-gap/paper.en.md) | [code](sharp-nonmonotone-correlation-gap/code/) | [results](sharp-nonmonotone-correlation-gap/results/) | [figures](sharp-nonmonotone-correlation-gap/figures/) |
| #96 [sharp two step activity](glauber-activity-counterexample/continuations/sharp-two-step-activity/paper.en.md) | [code](glauber-activity-counterexample/continuations/sharp-two-step-activity/code/) | [results](glauber-activity-counterexample/continuations/sharp-two-step-activity/results/) | — |
| #99 [sibuya quantum reset rate](sibuya-quantum-reset-rate/paper.en.md) | [code](sibuya-quantum-reset-rate/code/) | [results](sibuya-quantum-reset-rate/results/) | [figures](sibuya-quantum-reset-rate/figures/) |
| #66 [simes band curvature](simes-band-curvature/paper.zh.md) | [code](simes-band-curvature/code/) | [results](simes-band-curvature/results/) | — |
| #67 [single qubit fixed angle all orders](single-qubit-fixed-angle-all-orders/paper.zh.md) | [code](single-qubit-fixed-angle-all-orders/code/) | [results](single-qubit-fixed-angle-all-orders/results/) | — |
| #68 [single qubit marginal first passage ep3](single-qubit-marginal-first-passage-ep3/paper.zh.md) | [code](single-qubit-marginal-first-passage-ep3/code/) | [results](single-qubit-marginal-first-passage-ep3/results/) | — |
| #69 [six cycle even replica factorization](six-cycle-even-replica-factorization/paper.zh.md) | [code](six-cycle-even-replica-factorization/code/) | [results](six-cycle-even-replica-factorization/results/) | — |
| #70 [six cycle odd index entropy rises](six-cycle-odd-index-entropy-rises/paper.zh.md) | — | [results](six-cycle-odd-index-entropy-rises/results/) | — |
| #71 [six cycle replica arithmetic](six-cycle-replica-arithmetic/paper.zh.md) | [code](six-cycle-replica-arithmetic/code/) | [results](six-cycle-replica-arithmetic/results/) | — |
| #296 [slack null induction complexity](slack-null-induction-complexity/paper.en.md) | — | [results](slack-null-induction-complexity/results/) | — |
| #148 [speed limited harmonic equilibration](speed-limited-harmonic-equilibration/paper.en.md) | [code](speed-limited-harmonic-equilibration/code/) | [results](speed-limited-harmonic-equilibration/results/) | — |
| #120 [stroboscopic three state entropy range](stroboscopic-three-state-entropy-range/paper.en.md) | [code](stroboscopic-three-state-entropy-range/code/) | [results](stroboscopic-three-state-entropy-range/results/) | [figures](stroboscopic-three-state-entropy-range/figures/) |
| #72 [subsampled max power lqrt](subsampled-max-power-lqrt/paper.zh.md) | [code](subsampled-max-power-lqrt/code/) | [results](subsampled-max-power-lqrt/results/) | — |
| #215 [three qubit depolarizing majorization](three-qubit-depolarizing-majorization/paper.en.md) | [code](three-qubit-depolarizing-majorization/code/) | [results](three-qubit-depolarizing-majorization/results/) | — |
| #73 [three state mlsi certificate](three-state-mlsi-certificate/paper.zh.md) | — | [results](three-state-mlsi-certificate/results/) | — |
| #216 [topology constrained markov reconstruction](topology-constrained-markov-reconstruction/paper.en.md) | [code](topology-constrained-markov-reconstruction/code/) | [results](topology-constrained-markov-reconstruction/results/) | [figures](topology-constrained-markov-reconstruction/figures/) |
| #176 [triangular windmill proper hat](triangular-windmill-proper-hat/paper.en.md) | [code](triangular-windmill-proper-hat/code/) | [results](triangular-windmill-proper-hat/results/) | — |
| #89 [tripartite nearest spectral](tripartite-nearest-spectral/paper.zh.md) | [code](tripartite-nearest-spectral/code/) | [results](tripartite-nearest-spectral/results/) | — |
| #74 [tripartite spectral rank](tripartite-spectral-rank/paper.zh.md) | — | [results](tripartite-spectral-rank/results/) | — |
| #177 [two agent sd ef1 market](two-agent-sd-ef1-market/paper.en.md) | [code](two-agent-sd-ef1-market/code/) | [results](two-agent-sd-ef1-market/results/) | [figures](two-agent-sd-ef1-market/figures/) |
| #160 [two box pure search conjecture21](two-box-pure-search-conjecture21/paper.en.md) | [code](two-box-pure-search-conjecture21/code/) | [results](two-box-pure-search-conjecture21/results/) | [figures](two-box-pure-search-conjecture21/figures/) |
| #75 [two visits duplicate midpoint](two-visits-duplicate-midpoint/paper.zh.md) | [code](two-visits-duplicate-midpoint/code/) | [results](two-visits-duplicate-midpoint/results/) | — |
| #76 [unidomination thresholds planar bipartite](unidomination-thresholds-planar-bipartite/paper.zh.md) | [code](unidomination-thresholds-planar-bipartite/code/) | [results](unidomination-thresholds-planar-bipartite/results/) | — |
| #122 [unknown scale onebit mean minimax](unknown-scale-onebit-mean-minimax/paper.en.md) | [code](unknown-scale-onebit-mean-minimax/code/) | — | — |
| #77 [upper clique transversal helly circular arc](upper-clique-transversal-helly-circular-arc/paper.zh.md) | [code](upper-clique-transversal-helly-circular-arc/code/) | [results](upper-clique-transversal-helly-circular-arc/results/) | — |
| #78 [upper clique transversal incidence equality](upper-clique-transversal-incidence-equality/paper.zh.md) | [code](upper-clique-transversal-incidence-equality/code/) | [results](upper-clique-transversal-incidence-equality/results/) | — |
| #79 [upper clique transversal strongly chordal](upper-clique-transversal-strongly-chordal/paper.zh.md) | [code](upper-clique-transversal-strongly-chordal/code/) | [results](upper-clique-transversal-strongly-chordal/results/) | — |
| #94 [variety jump subcubic potential](variety-jump-subcubic-potential/paper.en.md) | [code](variety-jump-subcubic-potential/code/) | [results](variety-jump-subcubic-potential/results/) | [figures](variety-jump-subcubic-potential/figures/) |
| #100 [wasserstein barycenter threshold two](wasserstein-barycenter-threshold-two/paper.en.md) | [code](wasserstein-barycenter-threshold-two/code/) | [results](wasserstein-barycenter-threshold-two/results/) | — |
| #80 [weighted conformal explicit sample threshold](weighted-conformal-explicit-sample-threshold/paper.en.md) | [code](weighted-conformal-explicit-sample-threshold/code/) | [results](weighted-conformal-explicit-sample-threshold/results/) | — |
| #81 [weighted conformal fixed cap curvature](weighted-conformal-fixed-cap-curvature/paper.en.md) | [code](weighted-conformal-fixed-cap-curvature/code/) | [results](weighted-conformal-fixed-cap-curvature/results/) | — |
| #82 [weighted conformal global null linear fdr](weighted-conformal-global-null-linear-fdr/paper.en.md) | [code](weighted-conformal-global-null-linear-fdr/code/) | [results](weighted-conformal-global-null-linear-fdr/results/) | — |
| #83 [weighted conformal poisson transfer](weighted-conformal-poisson-transfer/paper.en.md) | [code](weighted-conformal-poisson-transfer/code/) | [results](weighted-conformal-poisson-transfer/results/) | — |
| #84 [weighted conformal spectral rkhs](weighted-conformal-spectral-rkhs/paper.zh.md) | [code](weighted-conformal-spectral-rkhs/code/) | [results](weighted-conformal-spectral-rkhs/results/) | — |

## Additional supplements

Each row links to a manuscript and the available programs, recorded results, or figures. Program dependencies vary by project. Archived numerical outputs and finite calculations illustrate or check specific claims. The manuscripts state the scope of the proofs.

| Research project | Programs | Data and results | Figures |
|---|---|---|---|
| #178 [anisotropic qubit fidelity composition](anisotropic-qubit-fidelity-composition/paper.en.md) | [code](anisotropic-qubit-fidelity-composition/code/) | — | — |
| #225 [announced fixed horizon](announced-fixed-horizon/paper.en.md) | [code](announced-fixed-horizon/code/) | — | — |
| #3 [approximate dp epower exponent](approximate-dp-epower-exponent/paper.en.md) | — | [results](approximate-dp-epower-exponent/results/) | — |
| #180 [bandit view table sharp conversion](bandit-view-table-sharp-conversion/paper.en.md) | [code](bandit-view-table-sharp-conversion/code/) | — | — |
| #130 [binary reliability exponents](rank-two-permutation-sharp-constant/continuations/binary-reliability-exponents/paper.en.md) | [code](rank-two-permutation-sharp-constant/continuations/binary-reliability-exponents/code/) | [results](rank-two-permutation-sharp-constant/continuations/binary-reliability-exponents/results/) | — |
| #228 [bottleneck spectral neighbor](bottleneck-spectral-neighbor/paper.en.md) | [code](bottleneck-spectral-neighbor/code/) | [results](bottleneck-spectral-neighbor/results/) | — |
| #229 [bounded edge deleters](bounded-edge-deleters/paper.en.md) | [code](bounded-edge-deleters/code/) | — | — |
| #232 [complete fixed count classification](complete-fixed-count-classification/paper.en.md) | [code](complete-fixed-count-classification/code/) | [results](complete-fixed-count-classification/results/) | — |
| #233 [complete multipartite potentials and weighted cycles](complete-multipartite-potentials-and-weighted-cycles/paper.zh.md) | [code](complete-multipartite-potentials-and-weighted-cycles/code/) | — | — |
| #234 [composition multiple orders](composition-multiple-orders/paper.en.md) | — | [results](composition-multiple-orders/results/) | — |
| #168 [continuous star partition optimality](continuous-star-partition-optimality/paper.en.md) | [code](continuous-star-partition-optimality/code/) | — | — |
| #125 [counted feedback additive frontier](adaptive-erasure-feedback-law/continuations/counted-feedback-additive-frontier/paper.en.md) | — | [results](adaptive-erasure-feedback-law/continuations/counted-feedback-additive-frontier/results/) | — |
| #239 [critical sparse audit stopping limits](critical-sparse-audit-stopping-limits/paper.en.md) | [code](critical-sparse-audit-stopping-limits/code/) | — | — |
| #240 [dominant jordan order limit](dominant-jordan-order-limit/paper.en.md) | [code](dominant-jordan-order-limit/code/) | [results](dominant-jordan-order-limit/results/) | — |
| #242 [exact coverage and risk transitions](exact-coverage-and-risk-transitions/paper.en.md) | [code](exact-coverage-and-risk-transitions/code/) | [results](exact-coverage-and-risk-transitions/results/) | — |
| #243 [exact finite power plateau](exact-finite-power-plateau/paper.en.md) | [code](exact-finite-power-plateau/code/) | [results](exact-finite-power-plateau/results/) | — |
| #244 [exact principal entropy endpoint](exact-principal-entropy-endpoint/paper.en.md) | [code](exact-principal-entropy-endpoint/code/) | [results](exact-principal-entropy-endpoint/results/) | — |
| #245 [finite cardinality profile](finite-cardinality-profile/paper.en.md) | [code](finite-cardinality-profile/code/) | [results](finite-cardinality-profile/results/) | — |
| #246 [finite common preparation](finite-common-preparation/paper.en.md) | — | [results](finite-common-preparation/results/) | — |
| #247 [finite reversible certificates and spectral criteria](finite-reversible-certificates-and-spectral-criteria/paper.zh.md) | [code](finite-reversible-certificates-and-spectral-criteria/code/) | — | — |
| #170 [finite worst models transient learning](finite-worst-models-transient-learning/paper.en.md) | [code](finite-worst-models-transient-learning/code/) | [results](finite-worst-models-transient-learning/results/) | — |
| #248 [first count tomography](first-count-tomography/paper.en.md) | [code](first-count-tomography/code/) | [results](first-count-tomography/results/) | — |
| #127 [fixed population sharp deficit](euclidean-median-all-p-sharp/continuations/fixed-population-sharp-deficit/paper.en.md) | — | [results](euclidean-median-all-p-sharp/continuations/fixed-population-sharp-deficit/results/) | — |
| #250 [fixed statistic sensitivity envelope](fixed-statistic-sensitivity-envelope/paper.en.md) | [code](fixed-statistic-sensitivity-envelope/code/) | [results](fixed-statistic-sensitivity-envelope/results/) | — |
| #108 [four qubit pauli mub obstruction and robustness](four-qubit-pauli-mub-obstruction-and-robustness/paper.en.md) | [code](four-qubit-pauli-mub-obstruction-and-robustness/code/) | — | — |
| #253 [general qutrit cooling](general-qutrit-cooling/paper.zh.md) | [code](general-qutrit-cooling/code/) | — | — |
| #115 [gray critical endpoint](binary-markov-gray-dispersion/continuations/gray-critical-endpoint/paper.en.md) | — | [results](binary-markov-gray-dispersion/continuations/gray-critical-endpoint/results/) | — |
| #125 [growing round blocklength](adaptive-erasure-feedback-law/continuations/growing-round-blocklength/paper.en.md) | — | [results](adaptive-erasure-feedback-law/continuations/growing-round-blocklength/results/) | — |
| #162 [haar schmidt magic](haar-schmidt-magic/paper.zh.md) | [code](haar-schmidt-magic/code/) | — | — |
| #188 [heavy ball planar cycle domain](heavy-ball-planar-cycle-domain/paper.zh.md) | [code](heavy-ball-planar-cycle-domain/code/) | [results](heavy-ball-planar-cycle-domain/results/) | — |
| #256 [high order parity gap](high-order-parity-gap/paper.en.md) | — | [results](high-order-parity-gap/results/) | — |
| #258 [integer order projection law](integer-order-projection-law/paper.en.md) | — | [results](integer-order-projection-law/results/) | — |
| #189 [kcbs rank one all dimensions](kcbs-rank-one-all-dimensions/paper.en.md) | [code](kcbs-rank-one-all-dimensions/code/) | — | — |
| #259 [linear threshold path forest burning](linear-threshold-path-forest-burning/paper.en.md) | [code](linear-threshold-path-forest-burning/code/) | — | — |
| #190 [logconcave band smooth minimax](logconcave-band-smooth-minimax/paper.en.md) | [code](logconcave-band-smooth-minimax/code/) | — | — |
| #260 [low order failure and minimal permutation dimension](low-order-failure-and-minimal-permutation-dimension/paper.zh.md) | [code](low-order-failure-and-minimal-permutation-dimension/code/) | — | — |
| #191 [markov missing mass minimax](markov-missing-mass-minimax/paper.zh.md) | [code](markov-missing-mass-minimax/code/) | — | — |
| #262 [mixed null square root boundary](mixed-null-square-root-boundary/paper.en.md) | — | [results](mixed-null-square-root-boundary/results/) | — |
| #193 [moment bayes minimax geometry](moment-bayes-minimax-geometry/paper.zh.md) | [code](moment-bayes-minimax-geometry/code/) | — | — |
| #57 [narrow corridor expansion](online-conformal-parabolic-evaluation/continuations/narrow-corridor-expansion/paper.en.md) | [code](online-conformal-parabolic-evaluation/continuations/narrow-corridor-expansion/code/) | [results](online-conformal-parabolic-evaluation/continuations/narrow-corridor-expansion/results/) | — |
| #97 [nongreedy exchangeable rank optimality](pairwise-independent-online-crs-sharp/continuations/nongreedy-exchangeable-rank-optimality/paper.en.md) | — | [results](pairwise-independent-online-crs-sharp/continuations/nongreedy-exchangeable-rank-optimality/results/) | — |
| #195 [one fast many slow threshold](one-fast-many-slow-threshold/paper.en.md) | [code](one-fast-many-slow-threshold/code/) | [results](one-fast-many-slow-threshold/results/) | — |
| #196 [online unbounded knapsack minimax](online-unbounded-knapsack-minimax/paper.en.md) | [code](online-unbounded-knapsack-minimax/code/) | — | — |
| #267 [optimal charging entanglement](optimal-charging-entanglement/paper.en.md) | [code](optimal-charging-entanglement/code/) | [results](optimal-charging-entanglement/results/) | — |
| #197 [ordinal query secretary upper bound](ordinal-query-secretary-upper-bound/paper.en.md) | [code](ordinal-query-secretary-upper-bound/code/) | [results](ordinal-query-secretary-upper-bound/results/) | — |
| #199 [path drift switch budget](path-drift-switch-budget/paper.en.md) | [code](path-drift-switch-budget/code/) | [results](path-drift-switch-budget/results/) | — |
| #273 [polynomial exact phase sweep](polynomial-exact-phase-sweep/paper.en.md) | [code](polynomial-exact-phase-sweep/code/) | [results](polynomial-exact-phase-sweep/results/) | — |
| #276 [post conjugation anisotropic parity](post-conjugation-anisotropic-parity/paper.en.md) | — | [results](post-conjugation-anisotropic-parity/results/) | — |
| #123 [private slot coalescence](chained-index-uniform-direct-product/continuations/private-slot-coalescence/paper.en.md) | [code](chained-index-uniform-direct-product/continuations/private-slot-coalescence/code/) | — | — |
| #279 [proper interval linear weighted](proper-interval-linear-weighted/paper.en.md) | [code](proper-interval-linear-weighted/code/) | [results](proper-interval-linear-weighted/results/) | — |
| #171 [quantum channel product bound universality](quantum-channel-product-bound-universality/paper.en.md) | [code](quantum-channel-product-bound-universality/code/) | — | — |
| #201 [quantum chi2 tensorization regions](quantum-chi2-tensorization-regions/paper.en.md) | [code](quantum-chi2-tensorization-regions/code/) | — | — |
| #175 [quantum code n23 m3 b2](quantum-code-n23-m3-b2/paper.zh.md) | — | [data](quantum-code-n23-m3-b2/data/) | — |
| #172 [quaternary sum entropy](quaternary-sum-entropy/paper.en.md) | [code](quaternary-sum-entropy/code/) | — | — |
| #202 [queue routing logarithmic regret](queue-routing-logarithmic-regret/paper.en.md) | [code](queue-routing-logarithmic-regret/code/) | — | — |
| #205 [scalar lq global learning bifurcations](scalar-lq-global-learning-bifurcations/paper.en.md) | [code](scalar-lq-global-learning-bifurcations/code/) | [results](scalar-lq-global-learning-bifurcations/results/) | — |
| #285 [serial service frontier](serial-service-frontier/paper.en.md) | — | [results](serial-service-frontier/results/) | — |
| #286 [sharp amplification and pointwise monotonicity](sharp-amplification-and-pointwise-monotonicity/paper.en.md) | [code](sharp-amplification-and-pointwise-monotonicity/code/) | — | — |
| #287 [sharp conditional ranks under tilts](sharp-conditional-ranks-under-tilts/paper.en.md) | [code](sharp-conditional-ranks-under-tilts/code/) | — | — |
| #289 [sharp peripheral jordan order](sharp-peripheral-jordan-order/paper.en.md) | [code](sharp-peripheral-jordan-order/code/) | [results](sharp-peripheral-jordan-order/results/) | — |
| #208 [sharp poisson binomial density ratio](sharp-poisson-binomial-density-ratio/paper.en.md) | — | — | [figures](sharp-poisson-binomial-density-ratio/figures/) |
| #290 [sharp qubit separable gap](sharp-qubit-separable-gap/paper.en.md) | [code](sharp-qubit-separable-gap/code/) | [results](sharp-qubit-separable-gap/results/) | — |
| #209 [shuffle rr hamming extremality](shuffle-rr-hamming-extremality/paper.en.md) | [code](shuffle-rr-hamming-extremality/code/) | — | — |
| #294 [sibuya reset error certificates](sibuya-reset-error-certificates/paper.en.md) | [code](sibuya-reset-error-certificates/code/) | [results](sibuya-reset-error-certificates/results/) | — |
| #295 [single frequency inverse identification](single-frequency-inverse-identification/paper.en.md) | — | [results](single-frequency-inverse-identification/results/) | — |
| #210 [smooth gibbs oracle minimax](smooth-gibbs-oracle-minimax/paper.zh.md) | [code](smooth-gibbs-oracle-minimax/code/) | [results](smooth-gibbs-oracle-minimax/results/) | — |
| #297 [stabilizer logical pauli visibility](stabilizer-logical-pauli-visibility/paper.en.md) | [code](stabilizer-logical-pauli-visibility/code/) | [results](stabilizer-logical-pauli-visibility/results/) | — |
| #213 [strong product algebraic squares](strong-product-algebraic-squares/paper.en.md) | [code](strong-product-algebraic-squares/code/) | — | — |
| #214 [temporal ef1 nine chores threshold](temporal-ef1-nine-chores-threshold/paper.en.md) | [code](temporal-ef1-nine-chores-threshold/code/) | [results](temporal-ef1-nine-chores-threshold/results/) | — |
| #298 [thermodynamic boundary charge](thermodynamic-boundary-charge/paper.en.md) | — | [results](thermodynamic-boundary-charge/results/) | — |
| #299 [three coordinate extension frontier](three-coordinate-extension-frontier/paper.en.md) | [code](three-coordinate-extension-frontier/code/) | [results](three-coordinate-extension-frontier/results/) | — |
| #217 [transitive composition lift complexity](transitive-composition-lift-complexity/paper.en.md) | [code](transitive-composition-lift-complexity/code/) | [results](transitive-composition-lift-complexity/results/) | — |
| #176 [triangular windmill proper hat](triangular-windmill-proper-hat/paper.en.md) | — | — | [figures](triangular-windmill-proper-hat/figures/) |
| #301 [two quadrant complexity](two-quadrant-complexity/paper.en.md) | — | [results](two-quadrant-complexity/results/) | — |
| #302 [two three agent complexity](two-three-agent-complexity/paper.en.md) | [code](two-three-agent-complexity/code/) | [results](two-three-agent-complexity/results/) | — |
| #303 [two weight qutrit sharp cooling](two-weight-qutrit-sharp-cooling/paper.en.md) | [code](two-weight-qutrit-sharp-cooling/code/) | — | — |
| #135 [uniform bin minimum rate](record-constrained-prophet-gap/continuations/uniform-bin-minimum-rate/paper.en.md) | [code](record-constrained-prophet-gap/continuations/uniform-bin-minimum-rate/code/) | [results](record-constrained-prophet-gap/continuations/uniform-bin-minimum-rate/results/) | — |
| #305 [uniform endpoint singular correlations](uniform-endpoint-singular-correlations/paper.en.md) | [code](uniform-endpoint-singular-correlations/code/) | [results](uniform-endpoint-singular-correlations/results/) | — |
| #306 [universal fixed degree positivity](universal-fixed-degree-positivity/paper.en.md) | — | [results](universal-fixed-degree-positivity/results/) | — |
| #218 [unknown budget robust pricing](unknown-budget-robust-pricing/paper.zh.md) | [code](unknown-budget-robust-pricing/code/) | [results](unknown-budget-robust-pricing/results/) | — |
| #219 [unknown gap adaptation boundary](unknown-gap-adaptation-boundary/paper.en.md) | [code](unknown-gap-adaptation-boundary/code/) | — | — |
| #307 [unknown reference hard sign classifier](unknown-reference-hard-sign-classifier/paper.en.md) | [code](unknown-reference-hard-sign-classifier/code/) | [results](unknown-reference-hard-sign-classifier/results/) | — |
| #308 [unrestricted correlation boundary](unrestricted-correlation-boundary/paper.en.md) | — | [results](unrestricted-correlation-boundary/results/) | — |
| #173 [upper clique transversal simultaneous xp](upper-clique-transversal-simultaneous-xp/paper.en.md) | [code](upper-clique-transversal-simultaneous-xp/code/) | — | — |
| #3 [vanishing epsilon two scales](approximate-dp-epower-exponent/continuations/vanishing-epsilon-two-scales/paper.en.md) | — | [results](approximate-dp-epower-exponent/continuations/vanishing-epsilon-two-scales/results/) | — |
| #311 [weighted bivariate tail](weighted-bivariate-tail/paper.en.md) | [code](weighted-bivariate-tail/code/) | [results](weighted-bivariate-tail/results/) | — |
| #312 [weighted interval inapproximability](weighted-interval-inapproximability/paper.en.md) | — | [results](weighted-interval-inapproximability/results/) | — |
| #221 [weighted maxcut feedback](weighted-maxcut-feedback/paper.zh.md) | [code](weighted-maxcut-feedback/code/) | [results](weighted-maxcut-feedback/results/) | — |
| #222 [weighted regression selection frontier](weighted-regression-selection-frontier/paper.en.md) | [code](weighted-regression-selection-frontier/code/) | [results](weighted-regression-selection-frontier/results/) | — |

## Additional mathematical data

| Research project | Data files |
|---|---|
| #229 [bounded edge deleters](bounded-edge-deleters/paper.en.md) | [exact_checks.json](bounded-edge-deleters/results/exact_checks.json) |
| #13 [clique dually conformal induced extension](clique-dually-conformal-induced-extension/paper.en.md) | [hostile_boundary_checks.json](clique-dually-conformal-induced-extension/results/hostile_boundary_checks.json) |
| #126 [dca sharp finite horizon](dca-sharp-finite-horizon/paper.en.md) | [dca_pepit_N2.json](dca-sharp-finite-horizon/results/entry_rerun/dca_pepit_N2.json), [N2_eta0.8_rho-0.6_pepit.json](dca-sharp-finite-horizon/results/pep_initial/N2_eta0.8_rho-0.6_pepit.json) |
| #185 [delayed newton cooling optimal preparation](delayed-newton-cooling-optimal-preparation/paper.en.md) | [optima.json](delayed-newton-cooling-optimal-preparation/results/optima.json) |
| #169 [efx four agents eight goods](efx-four-agents-eight-goods/paper.zh.md) | [common_dominant_example.json](efx-four-agents-eight-goods/reproduction/common_dominant_example.json), [pair_shortcut_obstruction.json](efx-four-agents-eight-goods/reproduction/pair_shortcut_obstruction.json), [partition_counts.json](efx-four-agents-eight-goods/reproduction/partition_counts.json), [quartet_sharpness.json](efx-four-agents-eight-goods/reproduction/quartet_sharpness.json) |
| #242 [exact coverage and risk transitions](exact-coverage-and-risk-transitions/paper.en.md) | [comparisons.json](exact-coverage-and-risk-transitions/results/comparisons.json) |
| #243 [exact finite power plateau](exact-finite-power-plateau/paper.en.md) | [trajectory_certificate.json](exact-finite-power-plateau/results/trajectory_certificate.json) |
| #116 [finite n prediction scheduling](finite-n-prediction-scheduling/paper.en.md) | [snapshot_certificate.py](finite-n-prediction-scheduling/code/snapshot_certificate.py), [unit_profiles.py](finite-n-prediction-scheduling/code/unit_profiles.py) |
| #117 [four qubit fredkin exact entangling power](four-qubit-fredkin-exact-entangling-power/paper.en.md) | [independent_statevector_check.json](four-qubit-fredkin-exact-entangling-power/results/independent_statevector_check.json) |
| #186 [fractional advice paw transfer](fractional-advice-paw-transfer/paper.en.md) | [implementation_equivalence.json](fractional-advice-paw-transfer/results/implementation_equivalence.json) |
| #187 [hard budget covariance fourth moment](hard-budget-covariance-fourth-moment/paper.en.md) | [hard_budget_covariance.py](hard-budget-covariance-fourth-moment/code/hard_budget_covariance.py), [rank_one_scalar_check.py](hard-budget-covariance-fourth-moment/code/rank_one_scalar_check.py) |
| #259 [linear threshold path forest burning](linear-threshold-path-forest-burning/paper.en.md) | [exact_certificate.json](linear-threshold-path-forest-burning/results/exact_certificate.json) |
| #91 [noisy smooth online sharp limit](noisy-smooth-online-sharp-limit/paper.en.md) | [exact_certificate.json](noisy-smooth-online-sharp-limit/results/exact_certificate.json) |
| #154 [optimal resetting logconcave](optimal-resetting-logconcave/paper.en.md) | [discrete_optimization.py](optimal-resetting-logconcave/code/discrete_optimization.py), [independent_review.py](optimal-resetting-logconcave/code/independent_review.py) |
| #97 [pairwise independent online crs sharp](pairwise-independent-online-crs-sharp/paper.en.md) | [upper_checks.json](pairwise-independent-online-crs-sharp/results/upper_checks.json) |
| #123 [private slot coalescence](chained-index-uniform-direct-product/continuations/private-slot-coalescence/paper.en.md) | [exact_checks.json](chained-index-uniform-direct-product/continuations/private-slot-coalescence/results/exact_checks.json) |
| #132 [processing oracle two phase](processing-oracle-two-phase/paper.en.md) | [physical_subsolution_check.json](processing-oracle-two-phase/results/physical_subsolution_check.json) |
| #103 [quantum renyi45 erasure bound](quantum-renyi45-erasure-bound/paper.en.md) | [numerical_checks.json](quantum-renyi45-erasure-bound/results/numerical_checks.json) |
| #119 [qutrit ecqc sharp bound](qutrit-ecqc-sharp-bound/paper.en.md) | [noise_certificate.json](qutrit-ecqc-sharp-bound/results/noise_certificate.json) |
| #137 [renyi product order phase](renyi-product-order-phase/paper.en.md) | [endpoint_diagnostics.json](renyi-product-order-phase/results/endpoint_diagnostics.json), [independent_probe.json](renyi-product-order-phase/results/independent_probe.json) |
| #73 [three state mlsi certificate](three-state-mlsi-certificate/paper.zh.md) | [certify.py](three-state-mlsi-certificate/code/certify.py), [check_uniqueness.py](three-state-mlsi-certificate/code/check_uniqueness.py) |
| #217 [transitive composition lift complexity](transitive-composition-lift-complexity/paper.en.md) | [compressed_counter_k3_slp.json](transitive-composition-lift-complexity/code/instances/compressed_counter_k3_slp.json), [forced_prefix_nonempty.json](transitive-composition-lift-complexity/code/instances/forced_prefix_nonempty.json) |
| #220 [weighted bernoulli entropy curvature](weighted-bernoulli-entropy-curvature/paper.en.md) | [center_hessian.py](weighted-bernoulli-entropy-curvature/code/center_hessian.py), [collision_diagnostics.py](weighted-bernoulli-entropy-curvature/code/collision_diagnostics.py), [entropy_search.py](weighted-bernoulli-entropy-curvature/code/entropy_search.py), [exact_curvature_certificate.py](weighted-bernoulli-entropy-curvature/code/exact_curvature_certificate.py) |
| #222 [weighted regression selection frontier](weighted-regression-selection-frontier/paper.en.md) | [check_gap_reduction.py](weighted-regression-selection-frontier/code/hardness/check_gap_reduction.py) |

## Lean source from the archive

The table gives the local check status of each supplement. Compiled entries cover the listed Lean declarations. The manuscripts state the scope of the mathematical results.

| Research project | Source | Local verification |
|---|---|---|
| #125 [adaptive erasure feedback law](adaptive-erasure-feedback-law/paper.en.md) | [Modules](adaptive-erasure-feedback-law/formalization/README.md) | Compiled and checked |
| #1 [adaptive exponential kernel confidence](adaptive-exponential-kernel-confidence/paper.en.md) | [Modules](adaptive-exponential-kernel-confidence/formalization/README.md) | Compiled and checked |
| #224 [all clique saturation](all-clique-saturation/paper.en.md) | [Modules](all-clique-saturation/formalization/README.md) | Compiled and checked |
| #179 [aoj general service indexability](aoj-general-service-indexability/paper.en.md) | [Modules](aoj-general-service-indexability/formalization/README.md) | Compiled and checked |
| #180 [bandit view table sharp conversion](bandit-view-table-sharp-conversion/paper.en.md) | [Modules](bandit-view-table-sharp-conversion/formalization/README.md) | Compiled and checked |
| #115 [binary markov gray dispersion](binary-markov-gray-dispersion/paper.en.md) | [Modules](binary-markov-gray-dispersion/formalization/README.md) | Compiled and checked |
| #138 [binary renyi order monotonicity](binary-renyi-order-monotonicity/paper.en.md) | [Modules](binary-renyi-order-monotonicity/formalization/README.md) | Compiled and checked |
| #181 [binomial sign margin minimax](binomial-sign-margin-minimax/paper.zh.md) | [Modules](binomial-sign-margin-minimax/formalization/README.md) | Compiled and checked |
| #151 [boundary resetting global optimality](boundary-resetting-global-optimality/paper.en.md) | [Modules](boundary-resetting-global-optimality/formalization/README.md) | Compiled and checked |
| #123 [chained index uniform direct product](chained-index-uniform-direct-product/paper.en.md) | [Modules](chained-index-uniform-direct-product/formalization/README.md) | Compiled and checked |
| #182 [ci score quadratic rigidity](ci-score-quadratic-rigidity/paper.zh.md) | [Modules](ci-score-quadratic-rigidity/formalization/README.md) | Compiled and checked |
| #183 [collapsing bandit global indexability](collapsing-bandit-global-indexability/paper.en.md) | [Modules](collapsing-bandit-global-indexability/formalization/README.md) | Compiled and checked |
| #134 [common law lqr affine boundary](common-law-lqr-affine-boundary/paper.en.md) | [Modules](common-law-lqr-affine-boundary/formalization/README.md) | Compiled and checked |
| #231 [commuting effect threshold](commuting-effect-threshold/paper.en.md) | [Modules](commuting-effect-threshold/formalization/README.md) | Compiled and checked |
| #15 [composite sequential test induction](composite-sequential-test-induction/paper.en.md) | [Modules](composite-sequential-test-induction/formalization/README.md) | Compiled and checked |
| #235 [conditional information power boundaries](conditional-information-power-boundaries/paper.en.md) | [Modules](conditional-information-power-boundaries/formalization/README.md) | Compiled and checked |
| #124 [conjugate resetting global optimality](conjugate-resetting-global-optimality/paper.en.md) | [Modules](conjugate-resetting-global-optimality/formalization/README.md) | Compiled and checked |
| #95 [cvar one max exact optimality](cvar-one-max-exact-optimality/paper.en.md) | [Modules](cvar-one-max-exact-optimality/formalization/README.md) | Compiled and checked |
| #126 [dca sharp finite horizon](dca-sharp-finite-horizon/paper.en.md) | [Modules](dca-sharp-finite-horizon/formalization/README.md) | Compiled and checked |
| #185 [delayed newton cooling optimal preparation](delayed-newton-cooling-optimal-preparation/paper.en.md) | [Modules](delayed-newton-cooling-optimal-preparation/formalization/README.md) | Compiled and checked |
| #17 [directed cycle two season witness](directed-cycle-two-season-witness/paper.en.md) | [Modules](directed-cycle-two-season-witness/formalization/README.md) | Compiled and checked |
| #169 [efx four agents eight goods](efx-four-agents-eight-goods/paper.zh.md) | [Modules](efx-four-agents-eight-goods/formalization/README.md) | Compiled and checked |
| #141 [efx matroid rank chores](efx-matroid-rank-chores/paper.en.md) | [Modules](efx-matroid-rank-chores/formalization/README.md) | Compiled and checked |
| #127 [euclidean median all p sharp](euclidean-median-all-p-sharp/paper.en.md) | [Modules](euclidean-median-all-p-sharp/formalization/README.md) | Compiled and checked |
| #19 [even cycle replica branch separation](even-cycle-replica-branch-separation/paper.zh.md) | [Modules](even-cycle-replica-branch-separation/formalization/README.md) | Compiled and checked |
| #241 [exact convex profile capital](exact-convex-profile-capital/paper.en.md) | [Modules](exact-convex-profile-capital/formalization/README.md) | Compiled and checked |
| #20 [exchangeable arithmetic merging improvement](exchangeable-arithmetic-merging-improvement/paper.zh.md) | [Modules](exchangeable-arithmetic-merging-improvement/formalization/README.md) | Compiled and checked |
| #25 [fixed angle mbqc unitary design](fixed-angle-mbqc-unitary-design/paper.zh.md) | [Modules](fixed-angle-mbqc-unitary-design/formalization/README.md) | Compiled and checked |
| #251 [full domain capital tensorization](full-domain-capital-tensorization/paper.en.md) | [Modules](full-domain-capital-tensorization/formalization/README.md) | Compiled and checked |
| #29 [gaffke delta sharp bound](gaffke-delta-sharp-bound/paper.en.md) | [Modules](gaffke-delta-sharp-bound/formalization/README.md) | Compiled and checked |
| #30 [gaffke ordered iid interval](gaffke-ordered-iid-interval/paper.en.md) | [Modules](gaffke-ordered-iid-interval/formalization/README.md) | Compiled and checked |
| #31 [gamma calibration unknown dispersion](gamma-calibration-unknown-dispersion/paper.zh.md) | [Modules](gamma-calibration-unknown-dispersion/formalization/README.md) | Compiled and checked |
| #86 [gaussian frequency gradient variance](gaussian-frequency-gradient-variance/paper.zh.md) | [Modules](gaussian-frequency-gradient-variance/formalization/README.md) | Compiled and checked |
| #110 [gaussian product sharp zcdp](gaussian-product-sharp-zcdp/paper.en.md) | [Modules](gaussian-product-sharp-zcdp/formalization/README.md) | Compiled and checked |
| #253 [general qutrit cooling](general-qutrit-cooling/paper.zh.md) | [Modules](general-qutrit-cooling/formalization/README.md) | Compiled and checked |
| #142 [graph burning long path forests](graph-burning-long-path-forests/paper.en.md) | [Modules](graph-burning-long-path-forests/formalization/README.md) | Compiled and checked |
| #162 [haar schmidt magic](haar-schmidt-magic/paper.zh.md) | [Modules](haar-schmidt-magic/formalization/README.md) | Compiled and checked |
| #187 [hard budget covariance fourth moment](hard-budget-covariance-fourth-moment/paper.en.md) | [Modules](hard-budget-covariance-fourth-moment/formalization/README.md) | Compiled and checked |
| #143 [independent winners bias extremizers](independent-winners-bias-extremizers/paper.en.md) | [Modules](independent-winners-bias-extremizers/formalization/README.md) | Compiled and checked |
| #102 [krr exact zcdp](krr-exact-zcdp/paper.en.md) | [Modules](krr-exact-zcdp/formalization/README.md) | Compiled and checked |
| #38 [loo continuous dual closure gap](loo-continuous-dual-closure-gap/paper.en.md) | [Modules](loo-continuous-dual-closure-gap/formalization/README.md) | Compiled and checked |
| #261 [minimizer rigidity stability](minimizer-rigidity-stability/paper.en.md) | [Modules](minimizer-rigidity-stability/formalization/README.md) | Compiled and checked |
| #192 [modular magnetization magic](modular-magnetization-magic/paper.en.md) | [Modules](modular-magnetization-magic/formalization/README.md) | Compiled and checked |
| #193 [moment bayes minimax geometry](moment-bayes-minimax-geometry/paper.zh.md) | [Modules](moment-bayes-minimax-geometry/formalization/README.md) | Compiled and checked |
| #150 [noiseless codes few binary measurements](noiseless-codes-few-binary-measurements/paper.en.md) | [Modules](noiseless-codes-few-binary-measurements/formalization/README.md) | Compiled and checked |
| #48 [noisy qubit design parity](noisy-qubit-design-parity/paper.zh.md) | [Modules](noisy-qubit-design-parity/formalization/README.md) | Compiled and checked |
| #131 [nonadaptive bernoulli moment characterization](nonadaptive-bernoulli-moment-characterization/paper.en.md) | [Modules](nonadaptive-bernoulli-moment-characterization/formalization/README.md) | Compiled and checked |
| #264 [noncommuting pell aliases](noncommuting-pell-aliases/paper.en.md) | [Modules](noncommuting-pell-aliases/formalization/README.md) | Compiled and checked |
| #200 [odd cycle exact complexity](pauli-lindblad-pec-parity/continuations/odd-cycle-exact-complexity/paper.en.md) | [Modules](pauli-lindblad-pec-parity/continuations/odd-cycle-exact-complexity/formalization/README.md) | Compiled and checked |
| #51 [odd qudit replica phase reflection](odd-qudit-replica-phase-reflection/paper.zh.md) | [Modules](odd-qudit-replica-phase-reflection/formalization/README.md) | Compiled and checked |
| #57 [online conformal parabolic evaluation](online-conformal-parabolic-evaluation/paper.zh.md) | [Modules](online-conformal-parabolic-evaluation/formalization/README.md) | Compiled and checked |
| #196 [online unbounded knapsack minimax](online-unbounded-knapsack-minimax/paper.en.md) | [Modules](online-unbounded-knapsack-minimax/formalization/README.md) | Compiled and checked |
| #153 [optimal resetting asymmetric](optimal-resetting-asymmetric/paper.en.md) | [Modules](optimal-resetting-asymmetric/formalization/README.md) | Compiled and checked |
| #268 [order seven sharp erasure](order-seven-sharp-erasure/paper.en.md) | [Modules](order-seven-sharp-erasure/formalization/README.md) | Compiled and checked |
| #269 [order six sharp erasure](order-six-sharp-erasure/paper.en.md) | [Modules](order-six-sharp-erasure/formalization/README.md) | Compiled and checked |
| #144 [ordinal causal benefit sharp bounds](ordinal-causal-benefit-sharp-bounds/paper.en.md) | [Modules](ordinal-causal-benefit-sharp-bounds/formalization/README.md) | Compiled and checked |
| #270 [ordinal only frontier](ordinal-only-frontier/paper.en.md) | [Modules](ordinal-only-frontier/formalization/README.md) | Compiled and checked |
| #92 [ordinary ef1 three agent counterexample (extended source)](ordinary-ef1-three-agent-counterexample/paper.en.md) | [Modules](ordinary-ef1-three-agent-counterexample/lean/extended/README.md) | Compiled and checked |
| #97 [pairwise independent online crs sharp](pairwise-independent-online-crs-sharp/paper.en.md) | [Modules](pairwise-independent-online-crs-sharp/formalization/README.md) | Compiled and checked |
| #199 [path drift switch budget](path-drift-switch-budget/paper.en.md) | [Modules](path-drift-switch-budget/formalization/README.md) | Compiled and checked |
| #200 [pauli lindblad pec parity](pauli-lindblad-pec-parity/paper.en.md) | [Modules](pauli-lindblad-pec-parity/formalization/README.md) | Compiled and checked |
| #62 [posthoc finite stake admissibility](posthoc-finite-stake-admissibility/paper.en.md) | [Modules](posthoc-finite-stake-admissibility/formalization/README.md) | Compiled and checked |
| #145 [ppt squared toroidal mixing](ppt-squared-toroidal-mixing/paper.en.md) | [Modules](ppt-squared-toroidal-mixing/formalization/README.md) | Compiled and checked |
| #277 [precise mergers without symmetry](precise-mergers-without-symmetry/paper.en.md) | [Modules](precise-mergers-without-symmetry/formalization/README.md) | Compiled and checked |
| #132 [processing oracle two phase](processing-oracle-two-phase/paper.en.md) | [Modules](processing-oracle-two-phase/formalization/README.md) | Compiled and checked |
| #156 [prophet secretary stockout](prophet-secretary-stockout/paper.en.md) | [Modules](prophet-secretary-stockout/formalization/README.md) | Compiled and checked |
| #171 [quantum channel product bound universality](quantum-channel-product-bound-universality/paper.en.md) | [Modules](quantum-channel-product-bound-universality/formalization/README.md) | Compiled and checked |
| #175 [quantum code n23 m3 b2](quantum-code-n23-m3-b2/paper.zh.md) | [Modules](quantum-code-n23-m3-b2/formalization/README.md) | Compiled and checked |
| #107 [quantum transport polygon exactness](quantum-transport-polygon-exactness/paper.en.md) | [Modules](quantum-transport-polygon-exactness/formalization/README.md) | Compiled and checked |
| #113 [qubit cooling bernstein certificate](qubit-cooling-bernstein-certificate/paper.en.md) | [Modules](qubit-cooling-bernstein-certificate/formalization/README.md) | Compiled and checked |
| #280 [random occupancy threshold](random-occupancy-threshold/paper.en.md) | [Modules](random-occupancy-threshold/formalization/README.md) | Compiled and checked |
| #280 [random occupancy threshold (extended source)](random-occupancy-threshold/paper.en.md) | [Modules](random-occupancy-threshold/lean/extended/README.md) | Compiled and checked |
| #281 [randomized weighted two job robustness](randomized-weighted-two-job-robustness/paper.en.md) | [Modules](randomized-weighted-two-job-robustness/formalization/README.md) | Compiled and checked |
| #282 [rank two scale classification](rank-two-scale-classification/paper.en.md) | [Modules](rank-two-scale-classification/formalization/README.md) | Compiled and checked |
| #135 [record constrained prophet gap](record-constrained-prophet-gap/paper.en.md) | [Modules](record-constrained-prophet-gap/formalization/README.md) | Compiled and checked |
| #146 [replicable conformal pilot ranks](replicable-conformal-pilot-ranks/paper.en.md) | [Modules](replicable-conformal-pilot-ranks/formalization/README.md) | Compiled and checked |
| #283 [reversible environment weak response](reversible-environment-weak-response/paper.en.md) | [Modules](reversible-environment-weak-response/formalization/README.md) | Compiled and checked |
| #159 [risk sensitive ski rental](risk-sensitive-ski-rental/paper.en.md) | [Modules](risk-sensitive-ski-rental/formalization/README.md) | Compiled and checked |
| #207 [selection audit information](selection-audit-information/paper.en.md) | [Modules](selection-audit-information/formalization/README.md) | Compiled and checked |
| #121 [sequential ldp autocovariance minimax](sequential-ldp-autocovariance-minimax/paper.en.md) | [Modules](sequential-ldp-autocovariance-minimax/formalization/README.md) | Compiled and checked |
| #147 [sequential target recalculation](sequential-target-recalculation/paper.en.md) | [Modules](sequential-target-recalculation/formalization/README.md) | Compiled and checked |
| #286 [sharp amplification and pointwise monotonicity](sharp-amplification-and-pointwise-monotonicity/paper.en.md) | [Modules](sharp-amplification-and-pointwise-monotonicity/formalization/README.md) | Compiled and checked |
| #287 [sharp conditional ranks under tilts](sharp-conditional-ranks-under-tilts/paper.en.md) | [Modules](sharp-conditional-ranks-under-tilts/formalization/README.md) | Compiled and checked |
| #288 [sharp minimal failures](sharp-minimal-failures/paper.en.md) | [Modules](sharp-minimal-failures/formalization/README.md) | Compiled and checked |
| #96 [sharp two step activity](glauber-activity-counterexample/continuations/sharp-two-step-activity/paper.en.md) | [Modules](glauber-activity-counterexample/continuations/sharp-two-step-activity/formalization/README.md) | Compiled and checked |
| #293 [shifted coefficient boundary](shifted-coefficient-boundary/paper.zh.md) | [Modules](shifted-coefficient-boundary/formalization/README.md) | Compiled and checked |
| #69 [six cycle even replica factorization](six-cycle-even-replica-factorization/paper.zh.md) | [Modules](six-cycle-even-replica-factorization/formalization/README.md) | Compiled and checked |
| #71 [six cycle replica arithmetic](six-cycle-replica-arithmetic/paper.zh.md) | [Modules](six-cycle-replica-arithmetic/formalization/README.md) | Compiled and checked |
| #296 [slack null induction complexity](slack-null-induction-complexity/paper.en.md) | [Modules](slack-null-induction-complexity/formalization/README.md) | Compiled and checked |
| #148 [speed limited harmonic equilibration](speed-limited-harmonic-equilibration/paper.en.md) | [Modules](speed-limited-harmonic-equilibration/formalization/README.md) | Compiled and checked |
| #120 [stroboscopic three state entropy range](stroboscopic-three-state-entropy-range/paper.en.md) | [Modules](stroboscopic-three-state-entropy-range/formalization/README.md) | Compiled and checked |
| #213 [strong product algebraic squares](strong-product-algebraic-squares/paper.en.md) | [Modules](strong-product-algebraic-squares/formalization/README.md) | Compiled and checked |
| #72 [subsampled max power lqrt](subsampled-max-power-lqrt/paper.zh.md) | [Modules](subsampled-max-power-lqrt/formalization/README.md) | Compiled and checked |
| #165 [ternary pairwise moment](ternary-pairwise-moment/paper.zh.md) | [Modules](ternary-pairwise-moment/formalization/README.md) | Compiled and checked |
| #216 [topology constrained markov reconstruction](topology-constrained-markov-reconstruction/paper.en.md) | [Modules](topology-constrained-markov-reconstruction/formalization/README.md) | Compiled and checked |
| #217 [transitive composition lift complexity](transitive-composition-lift-complexity/paper.en.md) | [Modules](transitive-composition-lift-complexity/formalization/README.md) | Compiled and checked |
| #75 [two visits duplicate midpoint](two-visits-duplicate-midpoint/paper.zh.md) | [Modules](two-visits-duplicate-midpoint/formalization/README.md) | Compiled and checked |
| #303 [two weight qutrit sharp cooling](two-weight-qutrit-sharp-cooling/paper.en.md) | [Modules](two-weight-qutrit-sharp-cooling/formalization/README.md) | Compiled and checked |
| #219 [unknown gap adaptation boundary](unknown-gap-adaptation-boundary/paper.en.md) | [Modules](unknown-gap-adaptation-boundary/formalization/README.md) | Compiled and checked |
| #220 [weighted bernoulli entropy curvature](weighted-bernoulli-entropy-curvature/paper.en.md) | [Modules](weighted-bernoulli-entropy-curvature/formalization/README.md) | Compiled and checked |
| #80 [weighted conformal explicit sample threshold](weighted-conformal-explicit-sample-threshold/paper.en.md) | [Modules](weighted-conformal-explicit-sample-threshold/formalization/README.md) | Compiled and checked |
| #81 [weighted conformal fixed cap curvature](weighted-conformal-fixed-cap-curvature/paper.en.md) | [Modules](weighted-conformal-fixed-cap-curvature/formalization/README.md) | Compiled and checked |
| #83 [weighted conformal poisson transfer](weighted-conformal-poisson-transfer/paper.en.md) | [Modules](weighted-conformal-poisson-transfer/formalization/README.md) | Compiled and checked |
| #221 [weighted maxcut feedback](weighted-maxcut-feedback/paper.zh.md) | [Modules](weighted-maxcut-feedback/formalization/README.md) | Compiled and checked |
| #222 [weighted regression selection frontier](weighted-regression-selection-frontier/paper.en.md) | [Modules](weighted-regression-selection-frontier/formalization/README.md) | Compiled and checked |

## Additional archived examples

| Research project | Files |
|---|---|
| #124 [conjugate resetting global optimality](conjugate-resetting-global-optimality/paper.en.md) | [radial_resolvent_check.json](conjugate-resetting-global-optimality/results/radial_resolvent_check.json) |
| #127 [euclidean median all p sharp](euclidean-median-all-p-sharp/paper.en.md) | [verify_contact_algebra.py](euclidean-median-all-p-sharp/code/verify_contact_algebra.py) |
| #85 [fixed agent cumulative envy](fixed-agent-cumulative-envy/paper.en.md) | [verify_exact.py](fixed-agent-cumulative-envy/code/verify_exact.py) |
| #117 [four qubit fredkin exact entangling power](four-qubit-fredkin-exact-entangling-power/paper.en.md) | [independent_statevector_check.py](four-qubit-fredkin-exact-entangling-power/code/independent_statevector_check.py), [exact_certificate.json](four-qubit-fredkin-exact-entangling-power/results/exact_certificate.json) |
| #188 [heavy ball planar cycle domain](heavy-ball-planar-cycle-domain/paper.zh.md) | [fan7_certificate.py](heavy-ball-planar-cycle-domain/code/fan7_certificate.py), [fan7_certificate.json](heavy-ball-planar-cycle-domain/results/fan7_certificate.json) |
| #191 [markov missing mass minimax](markov-missing-mass-minimax/paper.zh.md) | [general_counterexample_checks.py](markov-missing-mass-minimax/code/general_counterexample_checks.py) |
| #195 [one fast many slow threshold](one-fast-many-slow-threshold/paper.en.md) | [tail_bound_certificate.json](one-fast-many-slow-threshold/results/tail_bound_certificate.json) |
| #132 [processing oracle two phase](processing-oracle-two-phase/paper.en.md) | [verify_physical_subsolution.py](processing-oracle-two-phase/code/verify_physical_subsolution.py) |
| #106 [pure entanglement three measurement exclusion](pure-entanglement-three-measurement-exclusion/paper.en.md) | [numerical_checks.json](pure-entanglement-three-measurement-exclusion/results/numerical_checks.json) |
| #175 [quantum code n23 m3 b2](quantum-code-n23-m3-b2/paper.zh.md) | [b2_hxrx_reference6_result.json](quantum-code-n23-m3-b2/data/b2_hxrx_reference6_result.json), [comparison_summary.json](quantum-code-n23-m3-b2/data/comparison_summary.json) |
| #103 [quantum renyi45 erasure bound](quantum-renyi45-erasure-bound/paper.en.md) | [verify_numerical.py](quantum-renyi45-erasure-bound/code/verify_numerical.py) |
| #113 [qubit cooling bernstein certificate](qubit-cooling-bernstein-certificate/paper.en.md) | [exact_certificate.py](qubit-cooling-bernstein-certificate/code/exact_certificate.py) |
| #202 [queue routing logarithmic regret](queue-routing-logarithmic-regret/paper.en.md) | [check_counterexample_bases.py](queue-routing-logarithmic-regret/code/check_counterexample_bases.py) |
| #135 [record constrained prophet gap](record-constrained-prophet-gap/paper.en.md) | [sparse_policy_input.json](record-constrained-prophet-gap/results/sparse_policy_input.json) |
| #136 [renyi three channel frontier](renyi-three-channel-frontier/paper.en.md) | [hessian_polynomial_cloud.json](renyi-three-channel-frontier/results/hessian_polynomial_cloud.json) |
| #65 [schmidt reference renyi half counterexample](schmidt-reference-renyi-half-counterexample/paper.en.md) | [full_pauli_certificate.json](schmidt-reference-renyi-half-counterexample/results/full_pauli_certificate.json) |
| #214 [temporal ef1 nine chores threshold](temporal-ef1-nine-chores-threshold/paper.en.md) | [teh_nine.json](temporal-ef1-nine-chores-threshold/results/teh_nine.json) |
| #303 [two weight qutrit sharp cooling](two-weight-qutrit-sharp-cooling/paper.en.md) | [verify_product.py](two-weight-qutrit-sharp-cooling/code/verify_product.py) |

## Additional verification and reproducibility files

| Research project | Files |
|---|---|
| #5 [cactus replica rationality](cactus-replica-rationality/paper.zh.md) | [certificate_cactus.py](cactus-replica-rationality/code/certificate_cactus.py) |
| #13 [clique dually conformal induced extension](clique-dually-conformal-induced-extension/paper.en.md) | [archived-lean-verification.json](clique-dually-conformal-induced-extension/results/archived-lean-verification.json) |
| #14 [complete bipartite tar rigidity](complete-bipartite-tar-rigidity/paper.zh.md) | [verify_boundary.py](complete-bipartite-tar-rigidity/code/verify_boundary.py) |
| #186 [fractional advice paw transfer](fractional-advice-paw-transfer/paper.en.md) | [verify_independent.py](fractional-advice-paw-transfer/code/verify_independent.py) |
| #188 [heavy ball planar cycle domain](heavy-ball-planar-cycle-domain/paper.zh.md) | [reproduce_certificates.py](heavy-ball-planar-cycle-domain/code/reproduce_certificates.py) |
| #102 [krr exact zcdp](krr-exact-zcdp/paper.en.md) | [verify_all.py](krr-exact-zcdp/code/verify_all.py) |
| #192 [modular magnetization magic](modular-magnetization-magic/paper.en.md) | [verify_primary.py](modular-magnetization-magic/code/verify_primary.py) |
| #53 [online conformal critical variational limit](online-conformal-critical-variational-limit/paper.zh.md) | [dp_crosscheck.py](online-conformal-critical-variational-limit/code/dp_crosscheck.py) |
| #111 [pauli mub phase rigidity](pauli-mub-phase-rigidity/paper.en.md) | [archived-lean-verification.json](pauli-mub-phase-rigidity/results/archived-lean-verification.json) |
| #201 [quantum chi2 tensorization regions](quantum-chi2-tensorization-regions/paper.en.md) | [reproduce.py](quantum-chi2-tensorization-regions/code/reproduce.py) |
| #175 [quantum code n23 m3 b2](quantum-code-n23-m3-b2/paper.zh.md) | [run_b2_hxrx_reference6.py](quantum-code-n23-m3-b2/code/run_b2_hxrx_reference6.py), [run_b2_reference6.py](quantum-code-n23-m3-b2/code/run_b2_reference6.py), [scale_hxrx_diagnostic.py](quantum-code-n23-m3-b2/code/scale_hxrx_diagnostic.py), [comparison.md](quantum-code-n23-m3-b2/reproduction/comparison.md) |
| #107 [quantum transport polygon exactness](quantum-transport-polygon-exactness/paper.en.md) | [run_checks.py](quantum-transport-polygon-exactness/code/run_checks.py) |
| #112 [qubit cooling arbitrary machine](qubit-cooling-arbitrary-machine/paper.zh.md) | [check_staircase_independent.py](qubit-cooling-arbitrary-machine/code/check_staircase_independent.py) |
| #130 [rank two permutation sharp constant](rank-two-permutation-sharp-constant/paper.en.md) | [rank2_codec.py](rank-two-permutation-sharp-constant/code/rank2_codec.py) |
| #137 [renyi product order phase](renyi-product-order-phase/paper.en.md) | [runtime_versions.json](renyi-product-order-phase/results/runtime_versions.json) |
| #284 [risk transfer and finite horizon](risk-transfer-and-finite-horizon/paper.en.md) | [make_figures.py](risk-transfer-and-finite-horizon/code/make_figures.py) |
| #203 [robust crt fixed channel exact design](robust-crt-fixed-channel-exact-design/paper.en.md) | [compare.py](robust-crt-fixed-channel-exact-design/code/compare.py), [independent_reference.json](robust-crt-fixed-channel-exact-design/results/independent_reference.json) |
| #205 [scalar lq global learning bifurcations](scalar-lq-global-learning-bifurcations/paper.en.md) | [experiment-design.json](scalar-lq-global-learning-bifurcations/results/experiment-design.json) |
| #207 [selection audit information](selection-audit-information/paper.en.md) | [generate_certificates.py](selection-audit-information/code/generate_certificates.py) |
| #70 [six cycle odd index entropy rises](six-cycle-odd-index-entropy-rises/paper.zh.md) | [certificate_odd_rises.py](six-cycle-odd-index-entropy-rises/code/certificate_odd_rises.py) |
| #214 [temporal ef1 nine chores threshold](temporal-ef1-nine-chores-threshold/paper.en.md) | [REPRODUCTION.md](temporal-ef1-nine-chores-threshold/REPRODUCTION.md), [verify_exact_certificate.py](temporal-ef1-nine-chores-threshold/code/verify_exact_certificate.py), [exact-certificate-problem.txt](temporal-ef1-nine-chores-threshold/results/exact-certificate-problem.txt), [exact-proof-certificate.json](temporal-ef1-nine-chores-threshold/results/exact-proof-certificate.json) |

## Supplementary files for additional manuscripts

The project pages link to the available scientific code, data, or figures.

- [#356 A Common Revenue Threshold for Regular Proportional Choice](rank-cutoff-common-threshold-half/README.md)
- [#334 A sharp privacy–communication frontier for Gaussian Fisher information](gaussian-ldp-information-frontier/README.md)
- [#364 A universal boundary kernel for cross-validation after two-model selection](two-model-cv-boundary-universality/README.md)
- [#357 A Vanishing Second Spike in a Real Haar Interaction Graph](real-haar-mst-singular-regularization/README.md)
- [#318 Exact Affinity Tensorization for Fully Interactive Testing under Local Bit Budgets](blackboard-testing-affinity-tensorization/README.md)
- [#316 Exact Geometry and Uniform Recovery of Congestion Monotonicity on AC Lines](ac-line-congestion-geometry/README.md)
- [#351 Exact minimax one-bit quantization and the cost of shared randomness](onebit-minimax-shared-randomness/README.md)
- [#348 Exact power thresholds for noncyclic Gaussian sources and their discontinuity at pole coalescence](noncyclic-mimo-power-elimination/README.md)
- [#322 Finite-resource response of reversible covalent switches](covalent-switch-finite-resource-response/README.md)
- [#321 Global and Stable Recovery of Compositional Lotka–Volterra Dynamics](compositional-glv-convex-recovery/README.md)
- [#350 Gradual stability transitions for nonregular median estimation](nonregular-median-stability-frontier/README.md)
- [#346 Hard Communication Budgets for Heavy-Tailed Mean Estimation](moment-hard-communication/README.md)
- [#338 Hawkes Processes with Missed and Spurious Events](hawkes-missed-spurious-recovery/README.md)
- [#320 Hitting and cover-time robustness separate on bounded-degree graphs](bounded-degree-cover-hitting-separation/README.md)
- [#354 Minimum-distinct couplings: a sharp support threshold](pair-supported-leakage-coupling/README.md)
- [#343 One versus two long-time queries for affine Hamiltonian encoding](long-time-hamiltonian-affine-state/README.md)
- [#353 Optimizer rigidity and a sharp tree resource boundary for optimal Clifford shadows](optimal-shadow-cnot-rigidity/README.md)
- [#331 Quantitative gains from refunds under finite valuation uncertainty](finite-value-robust-refund-gain/README.md)
- [#352 Sharp contamination and inference frontiers for the optimal sub-Gaussian variance proxy](optimal-proxy-tail-envelope-minimax/README.md)
- [#325 Sharp demand-shape and information boundaries in random-capacity inventory control](discount-replenishment-full-capacity/README.md)
- [#366 Sharp Rare-Erasure Asymptotics for Remote Estimation with Distinguishable Silence](visible-erasure-sharp-reliability/README.md)
- [#358 Sharp recovery limits for renewal waiting times from spatial count snapshots](renewal-snapshot-wasserstein-minimax/README.md)
- [#326 Stability boundaries of divisive-normalization circuits: norm-one counterexamples and sharp spectral repairs](divisive-normalization-stability-boundary/README.md)
- [#328 Strict Priority in Nonpreemptive Clearing Systems with Common Exponential Patience](equal-patience-priority-classification/README.md)
- [#345 The Exact Statistical Price of a Robust-Regret Certificate in LQR](lqr-certificate-efficiency-frontier/README.md)
- [#359 The statistical price of robust LQR depends on its comparator](robust-lqr-regret-efficiency/README.md)
- [#327 Truthful reports break the optimal report-independent envy-ratio barrier](envy-ratio-truthful-report-separation/README.md)
- [#323 Wideband Capacity of Dead-Time Detector Channels](dead-time-poisson-wideband-capacity/README.md)

## Additional material accompanying the manuscripts

- [#406 Sharp Universal Moment Costs for Common-Population Order Constraints](arbitrary-rank-order-envelope/README.md)
- [#418 Sharp Conditional Fidelity Laws for Entanglement Swapping in Qubit Chains](certified-entanglement-swapping-frontiers/README.md)
- [#419 Replication instability of quantum states over time](coherent-erasure-temporal-amplification/README.md)
- [#398 Quantitative Time Inconsistency: Certified Tree Discrepancies, Optimal-Decision Loss, and Conditional Risk Structure](coherent-risk-binary-tower-rigidity/README.md)
- [#322 Exact Response and Sharp Flux Frontiers in Conserved Reversible Covalent Switches](covalent-switch-finite-resource-response/README.md)
- [#444 Spectral Counts and Learning in Heterogeneously Discounted Scalar Linear–Quadratic Models](heterogeneous-discount-lq-spectral-count/README.md)
- [#451 Finite-feedback stabilizability and optimal allocation in a discrete growth–fragmentation network](molecule-blind-fragmentation-reentrance/README.md)
- [#63 Post-hoc power admissibility under stopping, repetition and nondomination](posthoc-randomized-admissibility/README.md)
- [#460 Spectral control and exact attainment of nonlocal stabilizer entropy in odd Weyl systems](prime-seven-schmidt-attainment/README.md)
- [#463 Clock-scale crossover for high-fidelity quantum repeater chains](quantum-repeater-clock-crossover/README.md)
- [#469 Coherence ordering in quantum repeater chains with stored endpoints](repeater-retained-endpoint-laplace/README.md)
- [#471 Global Optimality of Two-Atom Spatial Resetting for Brownian Search in a Finite Interval](spatial-resetting-two-atom-globality/README.md)
- [#217 Finite representations and complete quadratic implication rules for transitive composition lifts](transitive-composition-lift-complexity/README.md)
- [#476 Global allocation in sparse two-sided matching](two-sided-flexibility-optimal-allocation/README.md)

## Additional material accompanying the manuscripts

- [#482 Sharp observation costs for randomly missed reaction events](blackout-laplace-sensor-boundary/README.md)
- [#497 Sharp two-moment envelopes for fast neutrino flavor growth](neutrino-two-moment-growth-frontier/README.md)
- [#489 Calibration and computational limits of Gaussian source irreversibility](gaussian-filter-irreversibility-frontier/README.md)
- [#491 A sharp cell-type coverage boundary for identifying inhibition stabilization](isn-hidden-type-coverage/README.md)
- [#483 Geometry of jointly attainable chemical steady states](chemical-probe-attainability-gap/README.md)
- [#399 Sharp graph guarantees and actual-risk failures of covariance intersection](covariance-intersection-sharp-loss/README.md)
- [#492 Graph topology and log-convex kinetic steady-state spaces](kinetic-steady-state-cactus/README.md)
- [#488 The strain cost of forgetting a finite cloud in planar linear flows](finite-cloud-mixing-cost/README.md)
- [#506 Binary diffusion design and an unbounded wave–stationary threshold gap](ternary-diffusion-wave-gap/README.md)
- [#502 Reflection symmetry and sharp entanglement lifetimes in forward-reverse quantum switches](reverse-order-switch-eb/README.md)
- [#490 Observation noise and startup information in the stimulation cost of hidden dissipation](hidden-dissipation-stimulation-frontier/README.md)
- [#495 Safe transfer geometry in lossy trees: a terminal topology classification and sharp weak-link margins](lossy-path-transfer-margin/README.md)
- [#218 Confidence Saturation and Clean-Risk Tradeoffs in Corruption-Robust Pricing](unknown-budget-robust-pricing/README.md)
- [#199 Path variation and expected switching in online convex optimization](path-drift-switch-budget/README.md)
- [#504 Exact strip classification and sharp rectangle bounds in square combinatorial metamaterials](square-strip-signed-path-classification/README.md)
- [#500 Sharp Block Decoupling and Idle-Time Costs in Gaussian Dephasing Channels](quantum-gaussian-block-forgetting/README.md)
- [#484 Pairwise noise bounds for heterogeneous cyclic biochemical feedback](cyclic-feedback-pairwise-noise/README.md)
- [#219 Exact diagnostic costs of unknown-gap adaptation](unknown-gap-adaptation-boundary/README.md)
- [#486 Distribution uncertainty in polydisperse dust settling](dust-settling-size-edge/README.md)
- [#503 Relaxation constraints on entropy skewness in reversible-gated diffusion](reversible-gate-entropy-skewness/README.md)
- [#493 Sharp heterogeneity thresholds for passive branches after Kron reduction](kron-rl-sharp-passivity-threshold/README.md)
- [#499 Optimal passive exceptional points with prescribed complete loss spectra](passive-fragmented-ep-response/README.md)
- [#508 Predictive Placement with Additive Portfolio Complexity](uniform-metric-prediction-portfolio/README.md)
- [#485 Finite-Scenario Obstructions and Exact Certificates for Robust DC Power-Flow Feasibility](dc-robust-feasibility-scenario-obstruction/README.md)
- [#494 The sharp dissipation cost of information mixing in arbitrary linear incompressible flows](linear-flow-mixing-dissipation/README.md)
- [#507 Thermodynamic completeness and retention limits of one-species chemical memories](thermodynamic-drift-noise-lattice/README.md)
- [#496 Strong Mpemba design under finite kinetic resources and independent rate errors](mpemba-root-budget-design/README.md)
- [#487 Seed completeness in dephasing-limited repeater control](endpoint-triggered-repeater-gap/README.md)
- [#498 Snapshot precision, hidden fluctuations and time-average noise in nonreciprocal sensors](nonreciprocal-sensor-resource-region/README.md)
- [#501 Topology determines thermal observability in calibrated passive RC networks](rc-thermal-observability/README.md)
- [#505 Flat photometry and resonant astrometric motion: positive stellar-surface realizations under linear limb darkening](stellar-jitter-positive-realization/README.md)

## 近期新增的计算材料 / Additional calculations

- [#554 Effective extremal laws for iid multiselection prophet inequalities](iid-multiselection-prophet-minimax/REPRODUCTION.md)
- [#561 Exact Capacity and Finite Signaling for Peak-Constrained Uniform-Noise Channels](uniform-noise-convex-cost-capacity/REPRODUCTION.md)
- [#551 Exact body-centered recovery prefactors and finite Jensen certification for lattice Gaussian and Poisson laws](discrete-gaussian-convolution-boundary/REPRODUCTION.md)
- [#555 Finite-copy Gaussian metrology: exact rank-one optimization, complete gain criteria and collective-block costs](mixed-gaussian-finite-copy/REPRODUCTION.md)
- [#556 Fixed modal budgets for negative inertia: attainable bandwidth regions and exact noncommuting resource savings](negative-inertia-bandwidth-region/REPRODUCTION.md)
- [#557 Observation channels and graph-dependent resource laws for entropy production](nonuniform-three-state-entropy-fiber/REPRODUCTION.md)
- [#560 Sharp constitutive limits and exact architecture design for passive thermal rectifiers](thermal-library-global-design/REPRODUCTION.md)
- [#558 Sharp finite-budget power rebound in passive nonreciprocal systems](odd-viscous-obstacle-power/REPRODUCTION.md)
- [#553 Sharp observation precision for stability decisions in positive friction memory](friction-memory-two-moment-stability/REPRODUCTION.md)
- [#559 The cubic-root consistency–robustness trade-off for randomized non-clairvoyant scheduling](randomized-scheduling-near-consistency/REPRODUCTION.md)

- [#562 能否从超流刚度反推出相干温度？](superfluid-stiffness-coherence-rank/REPRODUCTION.md)

- [#563 条纹序与超导共存](stripe-order-superconductivity/REPRODUCTION.md)

- [#564 Causal comparison and critical information in quantum erasure simulation](correlated-erasure-postprocessing/REPRODUCTION.md)
- [#96 Near-unit dynamical activity under strictly cooling single-spin Ising dynamics](glauber-activity-counterexample/continuations/strictly-cooling-activity/REPRODUCTION.md)
- [#447 Harmonic, inductive and finite-device resource frontiers for Josephson diodes](josephson-diode-resource-frontier/continuations/harmonic-and-inductive-limits/REPRODUCTION.md)
- [#526 Calibration, internal stability, and resource limits in Josephson arrays](josephson-array-stable-envelope/continuations/calibration-and-noise/REPRODUCTION.md)
- [#501 Multiport thermometry of calibrated RC networks: passive obstructions and a sharp sensor–tuner frontier](rc-thermal-observability/continuations/multiport-thermometry/REPRODUCTION.md)
- [#556 Negative effective inertia with coupled viscous damping: sharp extinction boundaries, frequency envelopes, and the complete bandwidth region](negative-inertia-bandwidth-region/continuations/coupled-damping/REPRODUCTION.md)
- [#566 Sharp spectral-atom recovery and the cost of inferring boundary memory](optical-atom-matsubara-minimax/REPRODUCTION.md)
- [#534 Finite useful-current certificates and phase-control limits for positive Josephson arrays](phase-averaged-josephson-spectral-cost/continuations/finite-current-certificates/REPRODUCTION.md)
- [#567 Complete chemical-probe data and the limits of kinetic inference](probe-convexification-kinetic-realizability/REPRODUCTION.md)
- [#570 Calibrated hidden dynamics and resource-limited tipping](slew-limited-fold-tipping/REPRODUCTION.md)
- [#571 What stationary data can determine in thermodynamic networks](thermodynamic-probe-realizability/REPRODUCTION.md)
- [#572 未知强度噪声探针的精确实验复杂度与线性网络识别](two-probe-network-functional-ranges/REPRODUCTION.md)
- [#573 Curvature and noise in nonlinear wave-optics lens certification](wave-lens-finite-track-nonuniqueness/REPRODUCTION.md)

- [#574 Optimal induced Johnson and Hamming representations: diameter, rigidity, and rank](johnson-induced-diameter/reproduction/README.md)
- [#575 Exact fixed-clock network composition and lossless convexification of dynamical families](rrf-local-budget-composition/reproduction/README.md)
- [#592 量子输运成本的精确逼近与最优观测量的刚性](quantum-transport-cost-rigidity/README.md)
- [#596 Memory and feedback in spatial resetting with a hidden target](spatial-resetting-memory-feedback/README.md)
- [#595 Sharp prediction and identification from a single tunable network port](single-port-prediction-identification/README.md)
- [#587 只知最大值分布的最优停时与尖锐矩界](maximum-law-optimal-stopping/README.md)
- [#579 宽频带耗散的最优松弛谱与两相材料配方](broadband-dissipation-relaxation-spectra/README.md)
- [#400 复合原假设下随时有效的代价：得分失配、监测日程与临界增长](finite-mixture-e-calibration/continuations/anytime-evidence-costs/README.md)
- [#591 三相平面导体的霍尔曲线合成与有限观测的精确非唯一性](planar-hall-response-synthesis/README.md)
- [#590 Pauli 保真度认证的正性增益：双比特全支撑定理与典型目标的最优测量阶](pauli-fidelity-positivity/README.md)
- [#598 How much forward current can an equilibrium superconducting diode retain?](superconducting-diode-forward-current/README.md)
- [#496 热主序 Mpemba 反转的最短时间与可见信号](mpemba-root-budget-design/continuations/thermomajorization-time-signal/README.md)
- [#353 双侧局域随机 Clifford 阴影的近极值刚性与线性链精确门数](optimal-shadow-cnot-rigidity/continuations/near-extremizers-linear-chains/README.md)
- [#588 Maxwellian moment data and the sharp scale of hidden Vlasov–Poisson instability](maxwellian-moment-instability/README.md)
- [#584 Sharp two-layer extension and length sequences of Fibonacci growth for q-ary fix-free codes](fix-free-codes-two-layer-extension/README.md)
- [#578 Layer balance, the full pair spectrum and zero-source charge stripes in electron bilayers](bilayer-layer-balance-charge-stripes/README.md)
- [#580 Charge fluctuations from the boundary scale to saturation and a joint test of striped pair order](charge-fluctuations-striped-pair-order/README.md)
- [#597 Stochastic Kron reduction across complete resource budgets](stochastic-kron-resource-budgets/README.md)
- [#594 Connected visible spectra and critical preparation robustness](reversible-thermalization-preparation-precision/README.md)
- [#593 Exact mode suppression and preparation costs in reversible networks](reversible-network-mode-suppression/README.md)
- [#599 零边际投影、共享模数与素数间隔 168（候选证明）](prime-gaps-168/README.md)

## Spin-chain calculations / 自旋链计算

- [#601 Thermal traces and the 120-site variational bound](spin-one-bulk-uniqueness/reproduction/README.md) · C++20, OpenMP, Python 3 and python-flint

## Cubic Hubbard arithmetic / 立方 Hubbard 模型算术复算

- [#602 Four finite rational-arithmetic checks](neel-temperature-cubic-hubbard/reproduction/README.md) · Python 3 standard library

## Local factors / 局部因子的有限复算

- [#604 第二册附录戊](function-field-ramanujan-and-reciprocity/02-local-parameters/paper.md) · [graded_factors.py](function-field-ramanujan-and-reciprocity/02-local-parameters/reproduction/graded_factors.py) · Python 3.11+ standard library

## Exceptional root systems / 例外根系的有限复算

- [#605 第二册](harish-chandra-characters/02-local-expansions/paper.md) · [root_pairings.py](harish-chandra-characters/02-local-expansions/reproduction/root_pairings.py) · Python 3.11+ standard library
- [#605 第三册](harish-chandra-characters/03-discriminants/paper.md) · [weylHC.py](harish-chandra-characters/03-discriminants/reproduction/weylHC.py) · Python 3.11+ standard library
- [#606 第十二卷](spherical-energy-and-magnetic-vortices/V12/paper.md) · [涡旋排与壁层常数的有限计算](spherical-energy-and-magnetic-vortices/V12/reproduction/README.md)
