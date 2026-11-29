# Complete Lean formalization

The Lean project covers the mathematical statements and examples in §§1–7 of the [manuscript](../paper.md). It includes the closed matrix comparison and sharp mixed-determinant contraction, original-support selection and reweighting, the circular norm identity, the exact directed variance-profile values, and the sharp scalar constant two.

[Result.lean](Result.lean) imports the development and indexes its main declarations by manuscript section. [Verification details](verification.json) give the manuscript and source checksums, pinned dependencies, compilation result, and axiom audit.

Run the complete build from this directory with Lean and Lake available through Elan. The toolchain and Mathlib revision are pinned by the project files.

```sh
lake build
```
