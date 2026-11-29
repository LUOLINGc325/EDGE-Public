"""Verify the public proof inputs and compare a fresh Lean axiom audit."""

import argparse
from hashlib import sha256
import json
from pathlib import Path
import subprocess


ROOT = Path(__file__).resolve().parents[2]
PAPER = Path("papers/kadison-singer-sharp-constant/paper.md")
PROOF = PAPER.parent / "formalization"
ALLOWED_AXIOMS = {"Classical.choice", "Quot.sound", "propext"}


def load(path):
    return json.loads(path.read_text())


def require(condition, message):
    if not condition:
        raise SystemExit(message)


def digest(path):
    require(path.is_file() and not path.is_symlink(), f"Invalid proof input: {path.name}")
    return sha256(path.read_bytes()).hexdigest()


def declaration_axioms(rows):
    result = {row["name"]: set(row["axioms"]) for row in rows}
    require(len(result) == len(rows), "Duplicate declaration in axiom record")
    require(all(axioms <= ALLOWED_AXIOMS for axioms in result.values()), "Unexpected axiom")
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("audit", type=Path, nargs="?")
    args = parser.parse_args()
    record = load(ROOT / PROOF / "verification.json")
    sources = {path.relative_to(ROOT) for path in (ROOT / PROOF).glob("*.lean")}
    inputs = sources | {PROOF / name for name in (
        "README.md", "lean-toolchain", "lakefile.toml", "lake-manifest.json"
    )}
    hashes = record["file_sha256"]
    require(set(hashes) == {path.as_posix() for path in inputs}, "Proof input inventory differs")
    for path in sorted(inputs):
        require(digest(ROOT / path) == hashes[path.as_posix()], f"Checksum differs: {path}")
    require(digest(ROOT / PAPER) == record["manuscript_sha256"], "Manuscript checksum differs")
    require(hashes[(PROOF / "Result.lean").as_posix()] == record["source_sha256"],
            "Entry point checksum differs")
    require((ROOT / PROOF / "lean-toolchain").read_text().strip() == record["lean_version"],
            "Lean toolchain differs")
    lock = load(ROOT / PROOF / "lake-manifest.json")
    revisions = {package["name"]: package["rev"] for package in lock["packages"]}
    require(revisions == record["dependency_versions"], "Locked dependency revisions differ")
    require(revisions["mathlib"] == record["mathlib_revision"], "Mathlib revision differs")
    print(f"Verified the manuscript and {len(inputs)} proof inputs.")

    if args.audit is None:
        return
    for name, revision in revisions.items():
        checkout = ROOT / PROOF / ".lake/packages" / name
        actual = subprocess.check_output(["git", "-C", checkout, "rev-parse", "HEAD"], text=True).strip()
        require(actual == revision, f"Checked-out dependency differs: {name}")
    checked = load(args.audit)
    require(set(checked["modules"]) == {path.stem for path in sources}, "Compiled module inventory differs")
    expected = declaration_axioms(record["declarations"])
    actual = declaration_axioms(checked["declarations"])
    require(set(actual) == set(expected), "Compiled declaration inventory differs")
    for name, axioms in expected.items():
        require(actual[name] == axioms, f"Axiom closure differs: {name}")
    require(set(record["verified_theorems"]) <= actual.keys(), "An indexed theorem is missing")
    print(f"Verified {len(actual)} declaration axiom closures in {len(sources)} compiled modules.")


if __name__ == "__main__":
    main()
