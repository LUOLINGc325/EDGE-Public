"""Eliminate physical profile jets from the only remaining two-sheeted curvature curve."""
from curve_elliptic_zero_pole import equations


def reduced_rows():
    raw = equations("DFT")
    ring = raw["D"][1, 0].context()
    names = list(ring.names())
    gen = dict(zip(names, ring.gens()))
    e, g = gen["e"], gen["g"]
    assert raw["D"][1, 0] == 24*e*gen["h03"]
    rows = {}
    for name, bands in raw.items():
        for key, f in bands.items():
            f = f.subs({"h03": 0})
            assert f.derivative("P2") == f.derivative("k2")
            rows[name, *key] = f.subs({"k2": 0})
    assert rows["T", 1, -2] == -18*g*gen["h13"]
    rows = {k: f.subs({"h13": 0}) for k, f in rows.items() if f}

    def remove_units():
        for key, row in list(rows.items()):
            if not row:
                del rows[key]
                continue
            ex, gx = (min(m[names.index(a)] for m in row.to_dict()) for a in ("e", "g"))
            rows[key] = row//(e**int(ex)*g**int(gx))

    pivots = [
        (("D", 0, -2), "h12"), (("D", 0, 0), "k1"), (("D", 0, -1), "h30"),
        (("F", 0, -2), "h04"), (("F", 0, -1), "h22"), (("F", 0, 0), "P2"),
        (("T", 0, -1), "h40"), (("D", 0, 1), "g")
    ]
    pivot_values = []
    for key, variable in pivots:
        remove_units()
        row = rows[key]
        c = row.derivative(variable)
        scalar = c.to_dict().get((0,)*len(names), 0)
        assert scalar and c == ring.constant(scalar)
        pivot_values.append(scalar)
        value = -row.subs({variable: 0})/scalar
        if variable == "g":
            expected = (8*e*(e+gen["m"])**2-32*gen["A"]*(e+2*gen["m"])-26)/960
            assert value == expected
        images = list(ring.gens())
        images[names.index(variable)] = value
        rows = {k: f.compose(*images) for k, f in rows.items()}
    remove_units()
    keys = [("T", 0, 1), ("T", 0, -2), ("T", 0, 0)]
    assert set(rows) == set(keys)
    for f in rows.values():
        assert all(not v or name in {"A", "e", "m"} for name, v in zip(names, f.degrees()))
    print("Eight constant pivots", [str(c) for c in pivot_values], flush=True)
    return [rows[k] for k in keys]
