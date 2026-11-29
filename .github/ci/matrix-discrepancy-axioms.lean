import Result
import Lean.Util.CollectAxioms

open Lean Elab Command

private def isProjectModule (name : Name) : Bool :=
  name == `Result || name.toString.startsWith "MatrixDiscrepancy"

run_cmd do
  let env := (← getEnv).setExporting false
  let modules := env.header.moduleNames.filter isProjectModule
  let mut declarations := #[]
  for (name, info) in env.checked.get.constants.toList do
    let some owner := env.getModuleIdxFor? name | continue
    unless isProjectModule env.header.moduleNames[owner.toNat]! do continue
    if info.isUnsafe || (info matches .axiomInfo _) then
      throwError "Unexpected unsafe declaration or axiom: {name}"
    let mut axioms : NameSet := .ofList (← liftCoreM <| collectAxioms name).toList
    -- Include constants referenced by the checked type and body, including
    -- dependencies of inductive constructors.
    for reference in info.getUsedConstantsAsSet do
      for axiomName in ← liftCoreM <| collectAxioms reference do
        axioms := axioms.insert axiomName
    declarations := declarations.push <| Json.mkObj [
      ("name", toJson name.toString), ("axioms", toJson (axioms.toArray.map Name.toString))]
  let some output ← IO.getEnv "MATRIX_DISCREPANCY_AUDIT_JSON"
    | throwError "Set MATRIX_DISCREPANCY_AUDIT_JSON to the audit output path."
  IO.FS.writeFile output <| (Json.mkObj [
    ("modules", toJson (modules.map Name.toString)), ("declarations", toJson declarations)]).compress
