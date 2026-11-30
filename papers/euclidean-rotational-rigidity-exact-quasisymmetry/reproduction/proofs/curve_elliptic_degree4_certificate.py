"""Characteristic-zero certificate for actual degree-four elliptic shear curves."""
from curve_elliptic_quartic_global import R, actual, b, G, ib, pars, q, zero
from spatial_finite_characteristic.finite_singular import sg


def main():
    fields = actual("DFT", quiet=True)
    assert set(fields) == {"D", "F", "T"}
    h03 = pars["h03"]
    assert fields["D"][(1, 1)] == (-3 * ib**2 / 16 - 12*q)*h03
    assert fields["D"][(1, 0)] == (3 * ib**2 / 16 - 12*q)*G*h03

    equations = []
    counts = []
    allowed = set("h40 h22 h04 P2 h30 h12 k1 m G q b ib".split())
    for name in "DFT":
        count = 0
        for (v_power, _), row in sorted(fields[name].items()):
            assert v_power in (0, 1)
            if v_power:
                continue
            row = row.subs({"h03": 0})
            assert row.derivative("h13") == zero
            assert row.derivative("P2") == row.derivative("k2")
            row = row.subs({"k2": 0})
            assert all(e == 0 or gen in allowed for gen, e in zip(R.names(), row.degrees()))
            equations.append(str(row))
            count += 1
        counts.append(count)
    assert counts == [5, 9, 15], counts
    equations.extend(["b*ib-1", "q*iq-1"])
    source = """
ring R=0,(h40,h22,h04,P2,h30,h12,k1,m,G,q,b,ib,iq),dp;
option(redSB);
ideal I=""" + ",".join(equations) + """;
ideal J=slimgb(I);
size(J);
J[1];
dim(J);
quit;
"""
    print("Independent elliptic shape coefficients D,F,T", counts, flush=True)
    result = sg(source)
    invariants = [line.strip() for line in result.splitlines() if line.strip() and not line.startswith("//")]
    assert invariants == ["1", "1", "-1"], result
    print("Q-standard basis = [1], dimension -1", flush=True)


if __name__ == "__main__":
    main()
