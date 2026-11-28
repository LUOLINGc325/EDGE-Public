# Executable composition certificates

The scripts require only Python's standard library. Run the following commands from the case directory.

```sh
python3 code/certificate_solver.py --self-test --output results/automaton_checks.json
python3 code/forced_prefix.py --self-test --output results/forced_prefix_checks.json
python3 code/hardness_gadgets.py --output results/hardness_checks.json
python3 code/crosscheck_automaton_hardness.py --output results/automaton_hardness_crosschecks.json
```

`certificate_solver.py` decides arbitrary finite labelled instances by the synchronous automaton described in `manuscript/automatic_certificate.md`. Its practical implementation uses explicit breadth-first search, which can consume exponential memory. It returns a minimum-depth certificate when it finishes positively. A resource limit gives `unknown_resource_limit`, not `unsat`. The theoretical PSPACE algorithm is described in the manuscript; the implementation does not claim polynomial space.

`forced_prefix.py` uses the stronger polynomial candidate construction for strongly connected path-complete targets over at least two labels. Its exact list-CSP search can still take exponential time. By default, it validates path completeness through a separate subset search, which can also be exponential. The option `--assume-path-complete` skips that validation and marks the decision conditional on the supplied promise. It continues to check strong connectivity. A violated promise produces `promise_unsatisfied`.

`verify_certificate.py` is an independent positive-certificate checker. It checks every source-path edge and the literal word equations; it imports neither search implementation. It does not independently certify minimum depth or negative answers.

## Input format

```json
{
  "alphabet_size": 2,
  "source": {"nodes": 2, "edges": [[0, 0, 0], [0, 1, 1], [1, 0, 0], [1, 1, 1]]},
  "target": {"nodes": 2, "edges": [[0, 1, 0]]},
  "anchors": {"0": 0}
}
```

Each edge is `[initial_vertex, final_vertex, label]`. Vertex indices and label indices start at zero. Anchors are optional; alternatively provide a list of source indices or `null`, one entry per target vertex. Duplicate identical edges are removed. The complexity statements use explicitly represented graphs, rather than a succinct binary declaration of an exponentially large unnamed vertex set.

For each target edge `(a,b,i)`, the output records a source path labelled `p` from `source_assignment[a]` to `source_assignment[b]` and requires the chronological equality

```text
words[a] + p == [i] + words[b].
```

The input hash binds certificates to the normalized edge sets and anchors. Empty words and zero-length source paths are supported. A zero-length source path has one recorded vertex.

## Nonempty-word example

`instances/forced_prefix_nonempty.json` has a two-state source that resets to state 0 under label 0 and state 1 under label 1. Its strongly connected path-complete target contains this two-state core and a chain of three extra vertices. The last extra vertex has incoming edges bearing both labels, so no depth-zero certificate exists. A depth-one certificate exists; the forced-prefix words along the chain have lengths one, two, and three.

```sh
python3 code/forced_prefix.py code/instances/forced_prefix_nonempty.json \
  --output results/forced_prefix_nonempty_certificate.json \
  --finite-graph results/forced_prefix_finite_graph.json
python3 code/verify_certificate.py code/instances/forced_prefix_nonempty.json \
  results/forced_prefix_nonempty_certificate.json
```

The exported graph is the actual induced graph on `S × P_H`. Its `terms` array identifies each vertex by its source state and word. This example has eight such vertices. The graph depends on the target.

## What the checks establish

The general-automaton checks compare 2,448 finite instances with direct bounded enumeration of the original equations. Every positive witness is also checked independently. The bounded comparison is not a proof of unbounded unsatisfiability.

The forced-prefix checks compare 1,681 promised inputs against the unrestricted synchronous solver and check all positive witnesses directly. They include the fixed-source coloring reduction on the triangle and the four-clique, nonempty-word examples, and incompatible anchors. The cross-check script separately tests three hardness gadgets, including a positive instance of exact minimum depth four and a negative instance decided without a word-depth cutoff. The mathematical proofs remain separate from these finite tests.

## Secondary-round representation checks

```sh
python3 code/compressed_witnesses.py --output results/compressed_witness_checks.json
python3 code/slp_representation.py --output results/slp_checks.json \
  --write-example code/instances/compressed_counter_k3_slp.json
```

`compressed_witnesses.py` constructs the binary counter-trace automata and applies the existing unanchored four-letter graph gadget. For `k=2,...,10`, it explores the entire reachable product component, checks exact state/edge counts and partial determinism, and independently verifies the explicit positive graph paths. It also checks all 131,071 binary words of length at most 16 for `k=2`, and all 8,191 binary words of length at most 12 for `k=3`, plus recorded mutated words. The universal all-certificate theorem is proved in the manuscript; these tests do not establish it by enumeration.

`slp_representation.py` validates the explicitly displayed grammar and factor injection for `k=2,...,12`. It checks exactly `3*2^k+2` rules and the expanded word `c(C_k)$`, with an expansion cap of 200,000 letters. Its 400 seeded small-grammar cases include empty words and shared roots, check the classical factor-counting bound against explicit factors, and compare Boolean graph-relation evaluation directly on the grammar with independent path simulation on graphs of zero through five vertices. The JSON example contains only word roots and rules; it is not a complete graph certificate.

SLP rules have one of the exact shapes `{"kind":"epsilon"}`, `{"kind":"letter","letter":"0"}`, or `{"kind":"concat","left":1,"right":2}`. Concatenation indices refer to earlier rules, beginning at zero. Grammar size is the number of rules; multiple target words can reuse a root. The Boolean relation evaluator uses identity for epsilon and chronological Boolean matrix multiplication for concatenation. The finite tests perform explicit expansion where stated. They do not implement Plandowski's equality algorithm and are not an executable polynomial-time compressed certificate checker.
