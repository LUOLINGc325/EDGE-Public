"""Physical rows on the twice-covered curvature line with one simple shear pole at zero."""
from flint import fmpq_mpoly_ctx
from planar_axis_certificate import names
from spatial_contact_certificate import physical_strain_rows, torsion_index


def equations(want="D"):
    labels = ("p", "z", "iz", "e", "g", *names[9:torsion_index])
    ring = fmpq_mpoly_ctx.get(labels)
    p, z, iz, e, g, *profiles = ring.gens()
    A = profiles[0]
    zero, one = ring.constant(0), ring.constant(1)
    B = -z*z + e*z - A + g*iz

    def reduce(poly):
        return (poly % (p*p - B)) % (z*iz-1)

    def flow(poly):
        return reduce(2*p*(z*poly.derivative("z")-iz*poly.derivative("iz")) +
                      (-2*z*z + e*z - g*iz)*poly.derivative("p"))

    jets = []
    for f in (-2*p, 2*z-e):
        cols = [f]
        for j in range(3):
            cols.append(flow(cols[-1]))
        jets.extend(cols)
    images = -p, *jets[:4], zero, zero, *profiles, *jets[4:]
    saved = {}
    for name, row in zip("DFT", physical_strain_rows()):
        if name not in want:
            continue
        total = zero
        for mon, c in row.to_dict().items():
            assert (mon[0]-mon[1]) % 2 == 0
            k = (mon[0]-mon[1])//2
            term = (z if k > 0 else iz)**abs(k)
            for r, f in zip(mon[2:], images):
                if r:
                    term = reduce(term*f**int(r))
            total += c*term
        bands = {}
        for mon, c in reduce(total).to_dict().items():
            key = int(mon[0]), int(mon[1]-mon[2])
            bands.setdefault(key, {})[(0,0,0,*mon[3:])] = c
        saved[name] = {key:ring.from_dict(coeffs) for key, coeffs in bands.items()}
    return saved

if __name__ == "__main__":
    import sys
    for n, bands in equations(sys.argv[1] if len(sys.argv)>1 else "D").items():
        print(n, sorted(bands), flush=True)
        for k, f in sorted(bands.items()):
            print(n,k,f,flush=True)
