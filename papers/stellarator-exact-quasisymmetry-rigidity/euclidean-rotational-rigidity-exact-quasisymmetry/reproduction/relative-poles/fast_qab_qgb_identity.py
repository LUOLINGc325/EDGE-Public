"""Check the characteristic-zero qab and qgb ordinary-ideal multipliers."""

import json
from pathlib import Path

from qga_unit_identity import add_term, exponent_sum


def verify(directory):
    data = json.loads((directory / "fast_qab_qgb_templates.json").read_text(encoding="utf-8"))
    witness = json.loads((directory / "fast_qab_qgb_certificate.json").read_text(encoding="utf-8"))
    results = {}
    for face, (count, degree) in {"qab": (237, 21), "qgb": (137, 17)}.items():
        system = data["faces"][face]
        cert = witness["certificates"][face]
        denominator = int(cert["den"])
        assert cert["case"] == face and cert["weights"] == [2, 1, 2]
        assert len(cert["terms"]) == count and cert["degree"] == degree and denominator > 0
        assert len(system["basis"]) == 6
        residue = {tuple(m): -denominator * int(c) for m, c in system["target"]}
        for i, d, q, coefficient in cert["terms"]:
            assert 0 <= i < 6 and min(d, q) >= 0 and int(coefficient)
            basis = system["basis"][i]
            assert (basis["order"], basis["cPower"]) == (7 + i//2, i % 2)
            assert 2*q + d + basis["weight"] <= degree
            for m, c in basis["terms"]:
                assert m[0] in (0, 1)
                assert 2*m[0] + m[1] + 2*m[2] <= basis["weight"]
                add_term(residue, exponent_sum(m, (0, d, q)), int(coefficient) * int(c))
        assert not residue
        results[face] = {"cofactorTerms": count, "degreeBound": degree, "denominatorDigits": len(cert["den"])}
    return results


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with Python assertions enabled")
    print(json.dumps(verify(Path(__file__).resolve().parent)))
